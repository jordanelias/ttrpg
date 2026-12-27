"""Copied from proposals/2026-12-27-era-and-regime-of-truth/runs/probe.py so these run alone; WSEED picks the world. Forced-choice reachability: put one act in a named person's hands and run it through the real RESOLVE."""
import copy, json
from engine.season.boot.realm import build_realm
from engine.season.harness import storybar as SB
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import WriteClass
from engine.season.data.verbs import VERB_TABLE
from engine.season.state.carriers import Act, Claim
from engine.season.queries.world_q import home_of

import os
BASE = build_realm(int(os.environ.get('WSEED','0')))
A, B, V, H_ = "p_npc_020", "p_npc_050", "p_npc_052", "p_npc_021"
TORBEN, LENNETH, EHREN, MARET, YRSA = "p_npc_031", "p_npc_032", "p_npc_070", "p_npc_002", "p_npc_003"

class Scene:
    def __init__(self, base=BASE):
        self.w = SB.fork(base); self.d = SeasonDriver(self.w); self.n = 0
    def meet(self, who, with_whom):
        """PLANTED co-location: move `who` to stand where `with_whom` is."""
        w = self.w; there = home_of(w)[with_whom]
        for i, t in enumerate(list(w.tenures)):
            if t.subject == who and t.kind == "contain" and t.live:
                try: t.object = there
                except Exception:
                    import dataclasses; w.tenures[i] = dataclasses.replace(t, object=there)
        w.discard_caches()
    def knows(self, who, subject):
        """PLANTED claim: `who` has seen `subject`."""
        p = self.w.persons[who]
        if not any(c.subject == subject for c in p.ledger):
            p.ledger.append(Claim(f"c_probe_{who}_{subject}", who, subject, "seen", True, self.w.tick, "firsthand", 100, "own"))
    def do(self, actor, verb, subject=None, via=None, _id=None, **more):
        self.n += 1
        payload = dict(more)
        if subject is not None: payload["subject"] = subject
        act = Act(id=_id or f"probe{self.n}_{actor}_{verb}", actor=actor, verb=verb, payload=payload, via=via)
        try:
            depth = self.w.fixtures.get("contest_max_depth")
            out = self.d.resolve(mint_token(self.w, WriteClass.ACTS), [act], contest_max_depth=depth)
            if any(e.degree == "Declared" for e in out):   # sittings and fights are decided at ENCOUNTER
                out = out + self.d.encounter(mint_token(self.w, WriteClass.ACTS), out, depth)
        except Exception as ex:
            return {"act": f"{actor} {verb} {subject}", "error": f"{type(ex).__name__}: {str(ex)[:260]}", "ok": False}
        self.w.log.extend(out)
        row = VERB_TABLE[verb]
        ref = row.emits_on_refusal
        ref = set([ref] if isinstance(ref, str) else (ref.values() if isinstance(ref, dict) else (ref or [])))
        kinds = [(e.kind, e.degree) for e in out]
        self.last = out
        refused = any(k in ref or k.endswith(".refused") for k, _ in kinds)
        unmet = [f"{o.subject}:{o.predicate}={o.value}" for e in out for o in getattr(e, "observed", ())][:6] if refused else []
        return {"act": f"{actor} {verb} {subject} {more or ''}", "ok": bool(out) and not refused, "events": kinds[:14], "contested": any(d for _, d in kinds),
                "changes": [(getattr(c, "kind", None), c.field, c.subject) for e in out for c in e.changes][:10], "observed": unmet}

def show(tag, r):
    print(f"[{tag}] {'ACCEPTED' if r['ok'] else 'REFUSED '} {r['act']}")
    for k in ("events", "changes", "observed", "error"):
        if r.get(k): print(f"      {k}: {r[k]}")

from collections import Counter
def tries(tag, prep, n=12, **act):
    """Same contested act under n different draws; report the bands and event kinds."""
    c = Counter()
    for k in range(n):
        sc = Scene(); prep(sc)
        r = sc.do(_id=f"try{k}_{tag}", **act)
        c[tuple(e for e in r.get("events", []))[:2] if "events" in r else r.get("error")] += 1
    print(f"[{tag}] x{n}:", dict(c))
