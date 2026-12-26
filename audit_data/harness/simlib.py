"""Shared harness: readable names, a per-season digest of the World and its log, and the run loop.
Reads engine state only; every perturbation is passed in by the caller and is stated in the output file."""
from __future__ import annotations

import os
import pickle
import re
import sys
import time
from collections import Counter

TREE = os.environ.get("VTREE", "/home/user/ttrpg")
if TREE not in sys.path:
    sys.path.insert(0, TREE)
sys.dont_write_bytecode = True

from engine.season.boot.realm import build_realm                      # noqa: E402
from engine.season.boot.chooser import chooser, dispatching_chooser   # noqa: E402
from engine.season.data.geography import geography                    # noqa: E402
from engine.season.data.rosters import settlement_rung_id, territory_rung_id  # noqa: E402
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token  # noqa: E402
from engine.season.queries import world_q                             # noqa: E402
from engine.season.state.carriers import subject_of                   # noqa: E402


# ------------------------------------------------------------------------------------------------ names
class Namer:
    ID_RE = re.compile(r"(?<![\w:])(prop:[0-9a-f]{8,}|rec:[\w:]+|claim:[\w:.-]+|fac_[\wöäü]+|off_\w+|p_npc_\w+|cohort_\w+|set_\w+|terr_\w+|duchy_\w+|b_s_\w+|q_s_\w+|r_valoria|works_\w+|(?<![\w_])[0-9a-f]{32}(?![\w])|(?<![\w_])[0-9a-f]{16}(?![\w]))")

    def __init__(self):
        g = geography()
        self.names = {}
        self.settle = {}
        for code, row in (g.get("settlements") or {}).items():
            self.settle[settlement_rung_id(code)] = row.get("name", code)
        self.terr = {territory_rung_id(t): row.get("name", t) for t, row in (g.get("provinces") or {}).items()}
        self.names.update(self.settle)
        self.names.update({k: f"{v} province" for k, v in self.terr.items()})
        self.names.update({"r_valoria": "the realm of Valoria", "duchy_varfell": "the Duchy of Varfell",
                           "duchy_hafenmark": "the Duchy of Hafenmark", "duchy_valorsmark": "the Duchy of Valorsmark",
                           "terr_ALT": "the Altonian territory", "set_alt_1": "the Altonian seat"})

    def refresh(self, w):
        N = self.names
        for o in w.offices.values():
            N[o.id] = self.office(o)
        for p in w.persons.values():
            if p.id.startswith("cohort_guard_"):
                o = w.offices.get(p.id[len("cohort_guard_"):])
                N[p.id] = ("the guard of " + N[o.id]) if o else p.name
            else:
                N[p.id] = p.name
        for rid, r in w.rungs.items():
            if rid in N:
                continue
            if rid.startswith("b_s_") or rid.startswith("q_s_"):
                m = re.match(r"[bq]_(s_\d+)_(.*)", rid)
                if m:
                    place = self.settle.get("set_" + m.group(1), m.group(1))
                    N[rid] = f"the {m.group(2).replace('_', ' ')} at {place}"
        for pid in w.propositions:
            if pid.startswith("fac_") and pid not in N:
                N[pid] = pid[4:].replace("_", " ").title()
        for pid, p in w.propositions.items():
            if pid not in N:
                N[pid] = self.proposition(p)
        for sid, s in w.sites.items():
            if sid not in N:
                kind = getattr(s, "kind", "site")
                at = getattr(s, "rung", None)
                N[sid] = f"the {kind} at {N.get(at, at)}"
        for rid, rec in w.records.items():
            if rid not in N:
                N[rid] = self.record(rec)
        for t in w.tenures:
            if t.id not in N:
                k = {"hold": "holding of", "contain": "place in", "commit": "pledge to", "oblige": "duty to", "reside": "residence at",
                     "kin": "kinship with", "detain": "detention at", "knot": "knot with"}.get(t.kind, t.kind + " tie to")
                N[t.id] = f"{self.n(t.subject)}'s {k} {self.n(t.object)}"

    def office(self, o):
        if o.id == "off_king":
            return "the King"
        if o.post in ("Duke", "Duchess"):
            return f"the {o.post} of {self.names.get(o.rung, o.rung).replace('the Duchy of ', '')}"
        if o.post == "Lord":
            return f"the Lord of {self.names.get(o.rung, o.rung)}"
        return f"the {o.post}" if not o.post.startswith("the ") else o.post

    def val(self, v, depth=0):
        if v is None or isinstance(v, (bool, int, float)):
            return str(v)
        if isinstance(v, str):
            return self.tr(v)
        if depth > 3:
            return "…"
        if hasattr(v, "_asdict"):
            v = v._asdict()
        if isinstance(v, dict):
            return "{" + ", ".join(f"{k}: {self.val(x, depth+1)}" for k, x in v.items() if x not in (None, "", (), [])) + "}"
        if isinstance(v, (list, tuple, set, frozenset)):
            return "[" + ", ".join(self.val(x, depth+1) for x in v) + "]"
        return self.tr(str(v))

    def proposition(self, p):
        if p.mood == "WAR":
            return f"the war declared by {self.n(p.subject)} on {self.n(p.value)}"
        val = self.val(p.value) if p.value is not None else ""
        s = f"the {p.mood} word '{self.n(p.subject)} {p.predicate} {val}'"
        return s if len(s) < 140 else s[:137] + "…'"

    def record(self, rec):
        sm = rec.subject_matter
        if isinstance(sm, dict):
            keep = {k: v for k, v in sm.items() if k in ("form", "terms", "to", "subject", "kind", "charge", "addressees", "by", "matter", "seat", "site", "faction", "amount")}
            body = ", ".join(f"{k} {self.val(v)}" for k, v in (keep or sm).items() if v not in (None, "", (), [], {}))
        else:
            body = self.val(sm) if sm is not None else ""
        body = body if len(body) < 130 else body[:127] + "…"
        return f"the {rec.kind} paper ({body})"

    def n(self, x):
        if x is None:
            return "nobody"
        if not isinstance(x, str):
            return self.val(x)
        got = self.names.get(x)
        if got:
            return got
        return self.tr(x)

    def tr(self, s):
        def sub(m):
            t = m.group(1)
            got = self.names.get(t)
            if got:
                return got
            if t.startswith("rec:"):
                return "a paper"
            if t.startswith("prop:"):
                return "a sworn word"
            if t.startswith("claim:"):
                return "a claim"
            if len(t) == 32:
                return "#" + t[:6]
            return t
        return self.ID_RE.sub(sub, s)


# ------------------------------------------------------------------------------------------------ run
class Run:
    def __init__(self, seed, world=None):
        t = time.time()
        self.seed = seed
        self.w = build_realm(seed) if world is None else world
        self.build_s = time.time() - t
        self.d = SeasonDriver(self.w)
        self.verbs = resolvable_verbs()
        self.offered = Counter()        # verb -> candidate rows ranked, this season
        self.offered_delib = Counter()  # verb -> deliberations in which it was on the list
        self.ndelib = 0
        self.auto = chooser(self.w, verbs=self.verbs, watch=self._watch)
        self.names = Namer()
        self.names.refresh(self.w)
        self.overrides = {}
        self.choose = dispatching_chooser(self.auto, self.overrides)
        self.k = 0
        self.scenes = []
        orig = self.d.deliberate

        def watched(choose, question, asked):
            scenes = orig(choose, question, asked)
            for sc in scenes.values():
                q = sc.occasion
                claim = None
                if q is not None and isinstance(q.about, str) and sc.actor in self.w.persons:
                    c = next((c for c in self.w.persons[sc.actor].ledger if c.id == q.about), None)
                    if c is not None:
                        claim = (c.subject, c.predicate, _plain(c.value), c.source, getattr(c, "doer", None))
                self.scenes.append({"q_claim": claim, "actor": sc.actor, "day": sc.day, "decided": sc.decided, "forgone": _plain(sc.forgone),
                                    "acts": [a.id for a in sc.acts],
                                    "q_source": None if q is None else q.source, "q_about": None if q is None else q.about,
                                    "q_refs": () if q is None else tuple(q.referents),
                                    "asked": None if sc.asked is None else (sc.asked.who, sc.asked.said)})
            return scenes
        self.d.deliberate = watched
        self.log_mark = 0
        self.act_seen = set()

    def _watch(self, p, q, ranked, terms, sampled):
        self.ndelib += 1
        vs = [c.verb for c in ranked]
        self.offered.update(vs)
        self.offered_delib.update(set(vs))

    def season(self):
        w = self.w
        self.scenes = []
        self.offered, self.offered_delib, self.ndelib = Counter(), Counter(), 0
        self.log_mark = len(w.log)
        self.names.refresh(w)
        alive_before = set(w.persons)
        t = time.time()
        res = self.d.season(self.choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        secs = time.time() - t
        self.k += 1
        self.names.refresh(w)
        return self.digest(res, secs, alive_before)

    # -------------------------------------------------------------------------------------------- digest
    def digest(self, res, secs, alive_before):
        w = self.w
        log = list(w.log)
        by_id = {e.id: e for e in log}
        new = log[self.log_mark:]
        acts_by_id = {a.id: a for a in w.acts}

        def act_of(e):
            for c in e.causes:
                a = acts_by_id.get(c)
                if a is not None:
                    return a
            return None

        def cause(c):
            a = acts_by_id.get(c)
            if a is not None:
                return ("act", c, a.actor, a.verb, subject_of(a))
            e = by_id.get(c)
            if e is not None:
                ca = act_of(e)
                return ("event", e.kind, None if ca is None else ca.actor, None if ca is None else ca.verb,
                        tuple(ch.subject for ch in e.changes)[:3], e.emitted_at)
            return ("root", str(c))

        def act_row(a, **extra):
            pay = a.payload if isinstance(a.payload, dict) else {}
            prompt = cause(a.prompt) if a.prompt and a.prompt in by_id else None
            row = {"actor": a.actor, "verb": a.verb, "subject": subject_of(a), "day": a.day, "form": a.form,
                   "via": a.via, "to": a.sent_to or pay.get("to"),
                   "operands": {k: _plain(v) for k, v in pay.items() if k not in ("subject",)},
                   "prompt": prompt}
            row.update(extra)
            return row

        events = []
        deposits = 0
        for e in new:
            if e.kind == "claim.deposited":
                deposits += 1
                continue
            a = act_of(e)
            obs = []
            for o in (e.observed or ())[:10]:
                if hasattr(o, "predicate"):
                    obs.append((o.subject, o.predicate, _plain(o.value)))
            events.append({"id": e.id, "kind": e.kind, "degree": e.degree, "day": e.day, "tick": e.emitted_at,
                           "act": None if a is None else a.id,
                           "changes": [(ch.subject, ch.field, ch.mode, _plain(ch.delta)) for ch in e.changes],
                           "causes": [cause(c) for c in e.causes[:6]],
                           "ncauses": len(e.causes),
                           "observed": obs,
                           "ending": _plain(e.ending)})
        acts = {}
        for a in w.acts:
            if a.id in self.act_seen:
                continue
            self.act_seen.add(a.id)
            acts[a.id] = act_row(a)
        for e in events:
            if e["act"] and e["act"] not in acts:
                acts[e["act"]] = act_row(acts_by_id[e["act"]], earlier=True)
        self.names.refresh(w)
        return {"seed": self.seed, "season": self.k, "seconds": secs, "res": {k: res[k] for k in ("acts", "events", "deposits")},
                "endings": _plain(res.get("endings")), "near": _plain(res.get("near")), "hash": res["hash"],
                "events": events, "acts": acts, "scenes": self.scenes, "deposits": deposits,
                "offered": dict(self.offered), "offered_delib": dict(self.offered_delib), "ndelib": self.ndelib,
                "state": self.snapshot(alive_before), "names": dict(self.names.names), "log_len": len(log)}

    def snapshot(self, alive_before=None):
        w = self.w
        persons = {}
        where, holds, contain_n = {}, {}, Counter()
        hold_obj = Counter()
        for t in w.tenures:
            if not t.live:
                continue
            if t.kind == "contain":
                where[t.subject] = t.object
                contain_n[t.subject] += 1
            elif t.kind == "hold":
                holds.setdefault(t.subject, []).append(t.object)
                hold_obj[t.object] += 1
        for p in w.persons.values():
            persons[p.id] = {"name": self.names.n(p.id), "body": p.body, "cohort": p.is_cohort, "weight": p.weight,
                             "where": where.get(p.id), "holds": holds.get(p.id, []),
                             "faction": world_q.faction_of(w, p.id), "ledger": len(p.ledger),
                             "commits": [t.object for t in p.tenures if t.kind == "commit" and t.live],
                             "custody": any(t.kind == "detain" and t.live for t in p.tenures),
                             "under_way": None if p.under_way is None else (p.under_way.origin, p.under_way.place, p.under_way.until)}
        offices = {}
        for oid in w.offices:
            t = world_q.hold_force(w, oid)
            offices[oid] = None if t is None else t.subject
        land = {}
        for rid, r in w.rungs.items():
            if r.kind in ("settlement", "territory", "duchy", "realm"):
                t = world_q.governing_hold(w, rid)
                own = world_q.hold_force(w, rid)
                land[rid] = {"kind": r.kind, "holder": None if t is None else t.subject,
                             "own_holder": None if own is None else own.subject,
                             "faction": world_q.holder_faction_of(w, rid),
                             "stores": dict(r.stores or {})}
        parent = {t.subject: t.object for t in w.tenures if t.live and t.kind == "contain"}
        hearth = Counter()
        for rid, r in w.rungs.items():
            if r.kind in ("hearth", "community", "person") and r.stores:
                cur = rid
                while cur is not None and w.rungs.get(cur) is not None and w.rungs[cur].kind != "settlement":
                    cur = parent.get(cur)
                if cur:
                    hearth[cur] += r.stores.get("grain", 0)
        draw = world_q.subsistence_draw(w)
        hunger = {}
        for rid, r in w.rungs.items():
            if r.kind == "settlement":
                band, cover, unmet = world_q.hunger(w, rid, draw)
                hunger[rid] = (band, float(cover), unmet)
        wars = []
        for p in w.propositions.values():
            if p.mood == "WAR":
                live = world_q.war_between(w, p.subject, p.value)
                wars.append((p.id, p.subject, p.value, live is not None and live.id == p.id, p.when))
        negative = [(rid, k, v) for rid, r in w.rungs.items() for k, v in (r.stores or {}).items() if v < 0]
        twice_held = [o for o, n in hold_obj.items() if n > 1]
        two_places = [s for s, n in contain_n.items() if n > 1]
        ghost = sorted({t.subject for t in w.tenures if t.live and t.kind in ("hold", "commit", "contain", "reside")
                        and (t.subject.startswith("p_") or t.subject.startswith("cohort_")) and t.subject not in w.persons})
        return {"persons": persons, "offices": offices, "land": land, "hearth_grain": dict(hearth), "hunger": hunger,
                "wars": wars, "records": dict(Counter(r.kind for r in w.records.values())),
                "negative_stores": negative, "twice_held": twice_held, "two_places": two_places, "ghost_edges": ghost,
                "gone": [] if alive_before is None else sorted(alive_before - set(w.persons)),
                "new_persons": [] if alive_before is None else sorted(set(w.persons) - alive_before),
                "booked": len(w.booked), "tick": w.tick,
                "sites": {sid: (getattr(s, "kind", None), getattr(s, "rung", None), _plain(getattr(s, "condition", None))) for sid, s in w.sites.items()}}


def _plain(v, depth=0):
    if v is None or isinstance(v, (str, int, float, bool)):
        return v
    if depth > 4:
        return str(v)[:80]
    if hasattr(v, "_asdict"):
        v = v._asdict()
    if isinstance(v, dict):
        return {str(k): _plain(x, depth+1) for k, x in v.items()}
    if isinstance(v, (list, tuple, set, frozenset)):
        return [_plain(x, depth+1) for x in v]
    d = getattr(v, "__dict__", None)
    if d:
        return {k: _plain(x, depth+1) for k, x in d.items()}
    return str(v)[:200]


def save(obj, path):
    with open(path + ".tmp", "wb") as f:
        pickle.dump(obj, f, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(path + ".tmp", path)


def load(path):
    with open(path, "rb") as f:
        return pickle.load(f)
