"""THE CHRONICLE'S LINES: the deepest chain and its render, one line per act (moved out of `harness/chronicle.py`, which re-binds these names).

A leaf: `harness/storybar.py` renders a story or an overlap instance through `render` and may not import `chronicle`, which imports it. Pure."""
from __future__ import annotations

import re
from types import MappingProxyType
from typing import Mapping

from ..data.geography import place_names
from ..data.instruments import ACCORD_FORM, HOMAGE_FORM, PASSAGE_FORM, TIE_FORMS, is_tie, tie_of, ALSO_KEY, ANSWERS_KEY, UNLESS_KEY
from ..data.verbs import HEIR_NAMED_KIND, VOTE_KINDS, CLEARS_KEY, CONDEMNS_KEY, NOT_SO, counterparty_of
from ..queries.person_q import LIED_OF
from engine.substrate.names import CANONICAL

from ..boot.realm import venues
from ..data import tensions as tensions_data
from ..data.rosters import MARGIN_ENDING, SEASONS_OF_YEAR, SEEN_PREDICATE, UNKNOWN_HAND, WRITTEN_AS, ERRAND_SEP
from ..data.states import TROUBLE_KINDS
from ..decision.choose import OATH
from ..loop.effects_combat import FIGHT_ROUNDS, FIRST_BLOOD, LEAD_CHANGES
from ..queries import world_q
from ..queries.person_q import PROMISED_POST, DEED_TOUCHES, PAIRED_KINDS, deed_doer
from ..queries.trouble_q import OVER, STANDS, STRIFE_STEM, STRIFE_TOLD, card_named
from ..state.attribution import causing_act
from ..state.carriers import subject_of
from . import matters


def deepest_chain(rows: dict) -> list:
    """Act ids of the deepest cross-person chain, root first. `rows` is `read(...)["acts"]`.

    The end act is the first-logged act of maximal depth; each step back takes the cross antecedent
    one level shallower, the smallest act id on a tie (`cross` is sorted). Empty when there are no acts."""
    if not rows:
        return []
    end, best = None, 0
    for aid, r in rows.items():
        if r["depth"] > best:                  # strict: the first-logged act at a depth keeps it
            end, best = aid, r["depth"]
    chain = [end]
    cur = end
    while rows[cur]["depth"] > 1:
        want = rows[cur]["depth"] - 1
        cur = next(b for b in rows[cur]["cross"] if b in rows and rows[b]["depth"] == want)
        chain.append(cur)
    chain.reverse()
    return chain


# ---------------------------------------------------------------------------------------------
# THE RENDER. Pure: the log, `act_of`, the rows, and the persons table.
# ---------------------------------------------------------------------------------------------

def _name(persons, actor: str) -> str:
    return getattr(persons.get(actor), "name", "") or actor


def _kinds(log, act_of: dict) -> dict:
    """`{act_id: [distinct Event kinds in log order]}`."""
    out: dict = {}
    for e in log:
        a = act_of.get(e.id)
        if a is None:
            continue
        ks = out.setdefault(a.id, [])
        if e.kind not in ks:
            ks.append(e.kind)
    return out


def _rolled(log, act_of: dict) -> dict:
    """`{act_id: the margin tuple its Events carry}` (B05.18, SC-P1: `Event.ending` under `rosters.yaml: margin_endings`). A scene's
    `ending` (`fight_endings`: pairs of person and word) is not a margin tuple and is not read here: the keys decide."""
    out: dict = {}
    for e in log:
        a = act_of.get(e.id)
        end = getattr(e, "ending", ())                    # a planted Event (a test's namespace) may carry none
        if a is not None and end and all(len(x) == 2 for x in end) and {k for k, _v in end} == set(MARGIN_ENDING):   # a proceeding's ending (B24p.20) is no pair list
            out.setdefault(a.id, end)
    return out


def _shapes(log, act_of: dict, persons) -> dict:
    """`{act_id: "(n rounds, first blood X, k lead changes)"}` for each act whose Events carry `fight_rounds` (B14.15), read off
    the Observations `loop/effects_combat.py::scene_observed` put there; X is the person's name as a line names its actor, or
    `no first blood` where no blow landed. An act whose Events carry none gains nothing. A render change only."""
    out: dict = {}
    for e in log:
        a = act_of.get(e.id)
        if a is None or a.id in out:
            continue
        seen = getattr(e, "observed", ())                 # a planted Event (a test's namespace) may carry none
        held = {o.predicate: o.value for o in seen if o.predicate in (FIGHT_ROUNDS, LEAD_CHANGES)}
        if FIGHT_ROUNDS not in held:
            continue
        n, k = held[FIGHT_ROUNDS], held.get(LEAD_CHANGES, 0)
        first = next((o.subject for o in seen if o.predicate == FIRST_BLOOD), None)
        who = "no first blood" if first is None else f"first blood {_name(persons, first)}"
        out[a.id] = f"({n} round{'' if n == 1 else 's'}, {who}, {k} lead change{'' if k == 1 else 's'})"
    return out


def rolled_text(ending: tuple) -> str:
    """One act's roll as a line: *obstacle 3.7 = even 2.4 + difficulty 0.5 + opposition 0.8, pool 4.0, net 3.1, margin -0.6; leverage: proofs +2, favour +1*
    (SC-B Edit B's form). The terms are `Margin.terms` as it carried them; the levels are the aggressor's less the defender's per source."""
    d = dict(ending)
    terms = " + ".join(f"{n} {v:.3g}" for n, v in d["terms"])
    lev = ", ".join(f"{n} {a - b:+d}" for n, a, b in d["levels"] if a != b) or "none"
    return (f"obstacle {d['ob']:.3g} = {terms}, pool {d['pool']:.3g}, net {d['net']:.3g}, margin {d['margin']:.3g}; "
            f"leverage {d['leverage']:+.3g}: {lev}")


def lines(log, act_of: dict, rows: dict, persons, acts=None, propositions=None, chain=None, tags=None, told=None) -> list:
    """The chain as structured lines: `[{"n", "act", "season", "actor", "verb", "about", "kinds", "rolled",
    "shape", "decided", "why", "seen", "era", "story", "left", "answers"}]`, `era`, `story` and `left` (B38.76) the act's `told` entry (`tell`: the era of its first
    Event and the story holding one of its Events, each as `telling.yaml` names it, and what it left, `kind:subject` pairs; `""`, `""` and `[]` where no `told` is handed in), `about` (B36.06) the act's subject named as the actor is (`_name`; `""` for an act with none,
    read by `carriers.subject_of` and no other way), `seen` the act's `tags` entry (`focus_tags`; `""` where none is handed in), `chain` the act ids
    to line up root first (`deepest_chain(rows)` where not given), `rolled` the margin tuple of a social roll's Events (`()` for every act none graded),
    `why` (B36.03) the question the act answered, said as `_why` does (`""` for an act the store holds no Scene of, and for a question of
    any source but `need` and `claim_landed`; `propositions` is `World.propositions`, which names a `need`'s predicate where handed in),
    `shape` a fight's `(n rounds, first blood X, k lead changes)` (`""` for every act whose Events carry no `fight_rounds`, B14.15),
    `decided` what decided the act (`Act.decided`; `""` for one with no stamp), `answers` the earlier line's `n` (None on the first). Root first.
    """
    chain = deepest_chain(rows) if chain is None else chain
    tags = tags or {}
    told = told or {}
    kinds = _kinds(log, act_of)
    rolled = _rolled(log, act_of)
    shapes = _shapes(log, act_of, persons)
    verb, subject, decided = {}, {}, {}
    for a in act_of.values():
        decided.setdefault(a.id, getattr(a, "decided", ""))           # a planted act (a test's namespace) may carry none
        verb.setdefault(a.id, a.verb)
        subject.setdefault(a.id, subject_of(a))
    out = []
    for i, aid in enumerate(chain):
        r, td = rows[aid], told.get(aid, {})
        out.append({"n": i + 1, "act": aid, "season": r["season"],
                    "actor": _name(persons, r["actor"]), "verb": verb.get(aid, "?"),
                    "about": _name(persons, subject[aid]) if subject.get(aid) else "",
                    "kinds": kinds.get(aid, []), "rolled": rolled.get(aid, ()),
                    "shape": shapes.get(aid, ""), "decided": decided.get(aid, ""),
                    "why": _why(acts, aid, r["actor"], persons, propositions),
                    "seen": tags.get(aid, ""),
                    "era": td.get("era", ""), "story": td.get("story", ""), "left": list(td.get("left", ())),
                    "answers": i if i else None})
    return out


def _why(acts, act_id: str, actor: str, persons, propositions) -> str:
    """B36.03: WHY THE ACT WAS TAKEN, off the question its Scene carried (`Scene.occasion`, read through the act store as `occasion_line` does).
    A `need` question is `pursuing <about>`, `about` the Proposition id, and ` (<predicate>)` where `propositions` holds it; a `claim_landed`
    one is `on learning <claim predicate> about <the subject's name>`, the claim found in the actor's own ledger (a claim since evicted is
    named by its id). `""` for no store, no Scene, no question, or any other source. Reads only."""
    sc = None if acts is None else acts.scene_of(act_id)
    q = getattr(sc, "occasion", None)
    if q is None:
        return ""
    if q.source == "need":
        prop = (propositions or {}).get(q.about)
        return f"pursuing {q.about}" + (f" ({prop.predicate})" if prop is not None else "")
    if q.source == "claim_landed":
        c = next((c for c in getattr(persons.get(actor), "ledger", ()) if c.id == q.about), None)
        return f"on learning {q.about}" if c is None else f"on learning {c.predicate} about {_name(persons, c.subject)}"
    return ""


def render(log, act_of: dict, rows: dict, persons, acts=None, propositions=None, chain=None, tags=None, told=None) -> str:
    """The chain as readable text, one line per act in causal order (`acts`, `propositions`, `chain`, `tags`, `told`: see `lines`). B38.76: where `told` names an era, a story or
    what the act left, the line says so before its tail (`| era <name> | story <name> | left <kind:subject, ...>`), each only when it holds something; an act that left nothing says nothing."""
    ls = lines(log, act_of, rows, persons, acts, propositions, chain, tags, told)
    if not ls:
        return "no acts in the log; nothing to chronicle"
    out = []
    if len(ls) == 1 and chain is None:         # a chain handed in is the caller's own pick: it says nothing about antecedents
        out.append("no act answered another person's act; " + ("the first-logged act alone:" if ls[0]["act"] == next(iter(rows)) else "the act alone:"))
    for l in ls:
        if l["answers"] is None:
            tail = "opens the chain"
        else:
            a = ls[l["answers"] - 1]
            tail = f"answers {a['n']}. {a['actor']} {a['verb']}"
        roll = f" (rolled: {rolled_text(l['rolled'])})" if l["rolled"] else ""        # B05.18: beside what it emitted, where a margin graded it
        roll += f" {l['shape']}" if l["shape"] else ""                                                                 # B14.15: and a fight's shape
        roll += f" (decided by: {l['decided']})" if l["decided"] else ""                                               # B10.05: and what decided the Scene
        roll += f" ({l['why']})" if l["why"] else ""                                                                    # B36.03: and why it was taken
        roll += f" [{l['seen']}]" if l["seen"] else ""                                                                  # B36.06: and how the focalizer came to hold it
        about = f" {l['about']}" if l["about"] else ""                                                                  # B36.06: and what it was about
        told_in = "".join(f" | {k} {v}" for k, v in (("era", l["era"]), ("story", l["story"]), ("left", ", ".join(l["left"]))) if v)   # B38.76: the era, the story, what it left
        out.append(f"{l['n']}. season {l['season']} | {l['actor']} {l['verb']}{about} | "
                   f"emitted {', '.join(l['kinds']) or '(nothing)'}{roll}{told_in} | {tail}")
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# THE SENTENCES (v19 WORDS; WLD-003, WLD-013). Names and sentences for what happened and what was said, over `telling.yaml`'s tables (`chronicle.load_telling`, handed in).
# Reads only, and prints no id: a thing this module cannot name is named for what kind of thing it is.
# ---------------------------------------------------------------------------------------------

#: What an act-less Event or a doer nobody knows reads as, where the sentence's own words would name a doer wrongly, is `telling.yaml: unattributed`.
SOMEONE = "someone"


#: What an order says it orders, over the place it names.
ORDERS = {"hold": "hold {}", "mend": "go to {} and mend it", "attend": "attend the sitting at {}", "muster": "muster men", "drill": "drill their men at {}", "see": "go to {} and find out about a complaint"}
#: The operands that say in what manner a thing is done, each value a plain word (`Words.choice`).
MANNERS = ("form", "posture", "questioning", "kind")
#: The claim stems whose value is a measure of goods, the goods named after the colon.
_GOODS = ("stores", "need", "shortfall")

#: Events of a change of heart: what changed is a person, and never what the act that moved them was about.
_HEARTS = ("scar.taken", "scar.healed", "conviction.moved", "pursuit.moved")


#: The stems of claims that say nothing a reader can follow by themselves: who was seen stands beside the deed, and what a paper says is told where the paper is named.
UNSAID = (SEEN_PREDICATE, "content", "exists", "self", "with", "present_at", "sitting", "stores.changed", "purse.changed")


#: What marks a line of news that leaves out who or what, where it is not about the reader: it waits under `news`, and the page's few go to lines that say something.
VAGUE = re.compile(r"\b(?:some(?:body|thing)|someone(?! was dismissed)|another|a paper(?! about| touching)|nobody)\b|had to do with|was in it|had a part|rose or fell|there (?:was|is) (?:news|a proclamation)", re.I)


def sentence(text: str) -> str:
    text = text.replace(" at the country about ", " in the country about ")
    return text[:1].upper() + text[1:] + "."


def as_they(text: str, name: str) -> str:
    """A line of news told to the one it names: `they`, `them` and `their` in place of their name."""
    me = re.escape(name)
    text = re.sub(rf"\b{me}'s\b", "their", text, flags=re.I)
    text = re.sub(rf"(^|\bthat |, and |\bwhen |\bwhere ){me} (was|is|has)\b", lambda m: f"{m[1]}they {dict(was='were', has='have')[m[2]] if m[2] != 'is' else 'are'}", text, flags=re.I)
    text = re.sub(rf"^(.+?) and {me} (?=became|fought)", r"they and \1 ", text, flags=re.I)
    text = re.sub(rf"(^|\bthat |, and |\bwhen |\bwhere ){me}\b", r"\1they", text, flags=re.I)
    return re.sub(rf"\b{me}\b", "them", text, flags=re.I)


def season_name(tick: int) -> str:
    return f"{SEASONS_OF_YEAR[tick % len(SEASONS_OF_YEAR)]} of year {tick // len(SEASONS_OF_YEAR)}"


class Words:
    """The one namer and sentence-maker over one world. `table` is `telling.yaml`'s loaded tables; `names` is `{person id: name}` for everyone the run saw, the
    dead included (a dead person is no longer in `w.persons`). With a `reader` (a `Person`, the one played) nothing is named by what that person could not know of it: a paper whose
    words have not reached them is "a paper", and a tie that is not theirs is not laid open. With none the telling knows everything."""

    def __init__(self, w, table, names: dict, reader=None):
        self.w, self.t, self.reader = w, table, reader
        self.read = None if reader is None else {c.subject: (c.predicate.partition(":")[2], dict(c.value)) for c in reader.ledger if c.predicate.startswith("content:")}      # paper -> what they read in it
        self.names = {pid: p.name for pid, p in w.persons.items() if p.name}
        self.names.update(names)
        self.places = place_names()
        rows = venues()
        self.buildings = {b["slug"]: b["name"] for group in (*rows["buildings"].values(), *((s.get("buildings") or []) for s in (rows.get("settlements") or {}).values()))
                          for b in group if b.get("name")}
        self.titled = tuple(v for k, v in CANONICAL.items() if k.startswith("world."))      # the names index holds a person's title with the name
        self.tenures = {t.id: t for t in w.tenures}
        self.factions = {p.value for pid, p in w.propositions.items() if str(pid).startswith("fac_") and isinstance(p.value, str)}
        self.stood: dict = {}                       # person id -> every `contain` edge of his, ended or live
        self.stood_for: dict = {}                   # person id -> his `commit` edges to a faction
        for t in w.tenures:
            if t.kind == "commit" and str(t.object).startswith("fac_"):
                self.stood_for.setdefault(t.subject, []).append(t)
            if t.kind == "contain":
                self.stood.setdefault(t.subject, []).append(t)
        self.bonds: dict = {}                       # person id -> every Tenure that binds them to a person, a seat or a faction, from either side
        self.holds: dict = {}                       # seat -> every hold on it, ended or live
        for t in w.tenures if reader is None else ():
            if t.kind in ("kin", "tie", "knot", "oblige", "commit"):
                for x in {t.subject, t.object} & self.names.keys():
                    self.bonds.setdefault(x, []).append(t)
            if t.kind == "hold" and t.object in w.offices:
                self.holds.setdefault(t.object, []).append(t)
        self._opened: dict | None = None            # act id -> its Events; and in `_done`, where in the log each act was done and each Tenure begun and ended
        self._done: dict = {}
        self.persons_named = frozenset(map(self.name, self.names))
        self.factions_named = frozenset(self.proposition(pid) for pid in w.propositions if str(pid).startswith("fac_"))

    def events_of(self, act) -> list:
        if self._opened is None:
            self._opened = {}
            for i, e in enumerate(self.w.log):
                if e.kind != "claim.deposited" and (a := causing_act(self.w, e)) is not None:
                    self._opened.setdefault(a.id, []).append(e)
                    self._done.setdefault(a.id, i)
                for c in e.changes:
                    if c.field in ("since", "until"):
                        self._done.setdefault((c.field, c.subject), i)
        return self._opened.get(act.id, [])

    def opened_by(self, act) -> list:
        """The Tenures `act` began."""
        return [self.tenures[c.subject] for e in self.events_of(act) for c in e.changes if c.field == "since" and c.subject in self.tenures]

    def stood_at(self, t, act) -> bool:
        """Whether the Tenure `t` stood as `act` was done: by the season, and within it by the order of the log."""
        season, at = next((e.emitted_at for e in self.events_of(act)), 0), self._done.get(act.id, 0)
        return (t.since < season or t.since == season and self._done.get(("since", t.id), -1) < at) and (t.until is None or t.until > season or t.until == season and self._done.get(("until", t.id), at) >= at)

    # -- names ---------------------------------------------------------------------------------

    def place(self, rid: str) -> str:
        """A rung by name: a place the geography names, else its quarter or building in one, else the realm or a duchy off its slug, else `""`."""
        if rid in self.places:
            return self.places[rid]
        head, _, rest = str(rid).partition("_")
        if head in ("q", "b"):
            parts = rest.split("_")                     # `b_s_001_court`: the settlement `s_001`, then the building
            at = self.places.get("set_" + "_".join(parts[:2]))
            if at:
                what = "_".join(parts[2:])
                named = self.buildings.get(what) if head == "b" else None
                what = what.replace("_", " ")
                return f"the {what} quarter of {at}" if head == "q" else f"the {named or what} at {at}"
        if head == "duchy":
            return f"the duchy of {rest.replace('_', ' ').title()}"
        if head == "r":
            return rest.replace("_", " ").title()
        if head in ("set", "terr") and rid in self.w.rungs:                  # a place of a hand-built world, called what its maker called it
            return f"the {rest.replace('_', ' ')}"
        return ""

    def where(self, pid: str, season: int) -> str:
        """Where a person stood in `season`, by name: the one place their `contain` edges put them in then, `""` where they moved that season, so no line names the wrong place."""
        at = {t.object for t in self.stood.get(pid, ()) if t.since <= season and (t.until is None or t.until >= season)}
        return self.place(at.pop()) if len(at) == 1 else ""

    def office(self, oid: str) -> str:
        o = self.w.offices.get(oid)
        if o is None:
            return "an office"
        at = self.place(o.rung) if o.rung and not o.rung.startswith("r_") else ""
        post = self.post(o)
        return f"the office of {post}" + (f" of {at.removeprefix('the duchy of ')}" if at and not post.endswith(at) else "")

    @staticmethod
    def post(o) -> str:
        """An office's post as it is spoken of: the cast sheet's own notes on it, in brackets or as the letters before it, are no part of the name."""
        return re.sub(r"\s*\([^)]*\)|^TS ", "", o.post)

    def proposition(self, pid: str) -> str:
        p = self.w.propositions.get(pid)
        if p is None:
            return "a matter of belief"
        if str(pid).startswith("fac_"):                 # a faction's own line: its name is the value or the subject
            faction = p.value if isinstance(p.value, str) else str(p.subject)
            return f"the {faction}" if faction in self.t.with_the else faction
        if p.predicate == HOMAGE_FORM:
            return f"the homage of {self.name(p.value)} to {self.name(p.subject)}"
        if p.predicate == ACCORD_FORM:
            return f"the accord of {self.name(p.value)} with {self.name(p.subject)}"
        if p.predicate == PASSAGE_FORM:
            return f"leave for an army of {self.name(p.subject)} to cross the land of {self.name(p.value)}"
        if p.mood == "WAR":
            return f"the war between {self.name(p.subject)} and {self.name(p.value)}"
        if p.mood == world_q.DEMAND_MOOD:
            return f"the demand of {self.name(p.subject)} {'over' if p.predicate.startswith(('redress', 'killing', 'wrong')) else 'for'} {self.name(p.value)}"
        for written in (p.predicate, p.value):                      # an aim is written out, in the predicate or the value
            if isinstance(written, str) and " " in written:
                written = written.partition(" -- ")[0]                    # what follows is the row's own note on how it is read
                return f"the cause of {written}" if written in self.factions else f'the aim "{written}"'
        if str(p.predicate).startswith("plot:"):
            return f"a plot to unseat {self.name(p.subject)} from {self.office(str(p.predicate)[5:])}"
        if str(p.subject).startswith("prop:") and p.subject in self.w.propositions:       # talk of a thing said is named by the thing said
            return self.proposition(p.subject)
        return "the claim that " + self.claim(p.subject, p.predicate, p.value)

    def record(self, rid: str) -> str:
        rec = self.w.records.get(rid)
        if self.read is not None and rid in self.read:             # as they read it, whatever has become of it since
            kind, m = self.read[rid]
        elif self.read is not None and (rec is None or (rec.kind != "army" and not any(t.kind == "hold" and t.live and t.object == rid for t in self.reader.tenures))):      # an army is seen; a paper is read
            return "a paper"
        elif rec is None:
            return "a paper since lost"
        else:
            kind, m = rec.kind, rec.subject_matter if isinstance(rec.subject_matter, dict) else {}
        about = lambda k: self.name(m[k]) if m.get(k) else "someone"
        if kind == "army":
            return f"the army of {about('faction')}"
        if kind == "petition":
            return f"a petition about {about('terms')}"
        if kind == "dispensation":
            called = (self.t.papers.get(m.get("form") or ("warrant" if m.get("warrant") else "*")) or self.t.papers["*"]).format(about=about("terms"))
            touched = [self.name(x) for x in m.get("touches") or () if x != m.get("terms")]
            return (f"{self.name(m['by'])}'s {called.removeprefix('the ')}" if m.get("by") else called) + (f", to raise men from {' and '.join(touched)}" if touched else "")
        if kind == "case":
            return f"the case against {about('terms')}"
        if kind == "challenge":
            return f"the challenge to {about('terms')}"
        if kind == "works":
            return f"the plan for a {str(m.get('plan', 'work')).replace('_', ' ')} at {about('at')}"
        if kind == "faction_sheet":
            return f"an account of {about('proposition')}"
        if kind in ("account", "resolution"):
            return f"a paper about {about('terms')}" if kind == "account" else f"the ruling on {about('terms')}"
        return {"cover": "a false name", "standing_order": "a standing order"}.get(kind, "a paper")

    def name(self, x) -> str:
        """Anything an act, claim or Event is about, by name. Never an id."""
        if not isinstance(x, str) or not x:
            return "something"
        if x in self.t.with_the:
            return f"the {x}"
        if x == UNKNOWN_HAND:
            return "an unknown hand"
        if x in self.names:
            n = " ".join(self.place(part) or part.replace("_", " ") if "_" in part else part for part in self.names[x].split(" ")).replace("the guard of ", "the guard of the ")
            if n.islower() and not n.startswith("the "):                                 # a hand-built world calls its people by what they are
                post, _, number = n.removeprefix("off ").partition(" sworn ")
                n = f"the {post}'s sworn man {number}" if number else f"the {n}"
            return next((v for v in self.titled if v.endswith(" " + n)), n)
        if x in self.w.offices:
            return self.office(x)
        if x in self.w.records:
            return self.record(x)
        if x in self.w.sites:
            s = self.w.sites[x]
            return f"the {s.kind.replace('_', ' ')} at {self.place(s.rung) or 'its place'}"
        if x in self.w.propositions:
            return self.proposition(x)
        if x in self.tenures:
            t = self.tenures[x]
            if self.reader is not None and t.subject != self.reader.id:
                return "something"
            return f"{self.name(t.subject)}'s {'hold on' if t.kind == 'hold' else t.kind + ' with'} {self.name(t.object)}"
        at = self.place(x)
        if at:                                          # a town and the land it stands in bear one name, and are two places with stores and lords of their own
            return f"the country about {at}" if x.startswith("terr_") and any(y.startswith("set_") and named == at for y, named in self.places.items()) else at
        if x.startswith("rec:"):
            return self.record(x)
        if x.startswith(("p_", "cohort_")):
            return SOMEONE
        return "something"

    # -- sentences -----------------------------------------------------------------------------

    def fact(self, kind: str, who: str, whom: str, to: str) -> str:
        """The sentence of an Event kind over three names. An unknown doer reads `unattributed`'s row where the kind has one."""
        template = None
        if not who:                                                   # a post lost is not a post emptied
            template = (self.t.unattributed.get(f"{kind}@person") if whom in self.persons_named else None) or self.t.unattributed.get(kind)
        if whom in self.factions_named:
            template = self.t.unattributed.get(f"{kind}@faction") or template
        template = template or self.t.sentences.get(kind)
        if template is None:
            return f"something happened to {whom or 'someone'}"
        return template.format(who=who or SOMEONE, whom=whom or "something", to=to or "another")

    def strife(self, place, predicate, told) -> str:
        """A strife's card in words (`states.yaml: troubles`, `says`): the trouble, since when, who holds the place, and the last season to act in, as it stood when it was told."""
        kind, sides = card_named(predicate)
        says, _, with_sides = TROUBLE_KINDS[kind].says.partition("|")
        text = (says + with_sides * bool(sides)).format(whom=self.name(place), sides=" and ".join(self.name(x) for x in sides) or SOMEONE)
        if told.state == OVER:
            return f"this is over: {text}"
        if told.state == STANDS:
            text += f", since {season_name(told.since)}"
        if told.lord is not None:
            text += f"; {self.name(told.lord)} holds it and is looked to"
        return text + (f", before {season_name(told.by)} is out" if told.by is not None else "")

    def card(self, e) -> str:
        """A strife's card as the record has it: to whom it was told, and what."""
        o = e.observed[0]
        return f"{'Word went out to the realm' if e.kind == STRIFE_TOLD else 'Told in private, to their kin and those sworn to them alone'}: {self.strife(o.subject, o.predicate, o.value)}"

    def shares(self, common: tuple) -> list:
        """What somebody shares with a strife (`trouble_q.in_common`), a phrase each."""
        return [self.t.page[f"share_{what}"].format(whom=self.name(x) if x is not None else "") for what, x in common]

    def _parliament_asked(self, mover, about) -> str:
        """`mover`'s newest motion about the person or seat `about`, in words, where it is on the throne or on who follows a ruler: their own wrong, their own bid to unseat, one made for the head of a house (`world_q.head_behind`), or whom they would have follow them. "" for any other."""
        asked = max((d for d in self.w.dates.values() if d.get("motion") and d["caller"] == mover and d["against"] == about and (d["leave"] == world_q.NAMING or d["seat"] == world_q.realm_head_seat(self.w))), key=lambda d: d["named_at"], default=None)
        if asked is None:
            return ""
        row = "motion_heir" if asked["leave"] == world_q.NAMING else "motion_account" if asked["behind"] is None else "motion_own" if asked["behind"] == mover else "motion_for"
        return self.t.page[row].format(who=self.name(mover), whom=self.name(asked.get("heir", about)), what=self.name(asked["behind"]))

    def claim(self, subject, predicate, value, doer: str = "", touched=None) -> str:
        """What a claim says, as a sentence: `subject` is what it is about, `predicate` an Event kind or a stem, `doer` the person the holder saw do it."""
        stem, _, rest = str(predicate).partition(":")
        whom = self.name(subject)
        if predicate in VOTE_KINDS:      # the act is whoever counted's, and the vote the one's the claim is about
            doer = ""
        who = self.name(doer) if doer else ""
        if doer and doer == subject and f"{predicate}@person" in self.t.unattributed:      # their own deed, of which the claim names nothing else
            return self.t.unattributed[f"{predicate}@person"].format(whom=whom, who=who)
        if touched in self.w.offices and doer in ("", subject) and (called := self.t.unattributed.get(f"{predicate}@post")):      # ED-FA-0182: the electors of an empty seat called together
            return called.format(who=whom, whom=self.name(touched))
        if not who and touched is not None and touched != subject and str(predicate) in self.t.sentences and stem.partition(".")[0] != "news":      # (of a lie, `touched` is whom it was told to, and its subject did nothing). `Claim.touched`: the claim is about the one who did it, and names whom it touched
            other = self.name(touched)
            if str(predicate) in ("tenure.revoked", "tenure.opened"):
                return self.fact(str(predicate), whom, "a post", other)
            if str(predicate) == "date.scheduled" and (said_as := self._parliament_asked(subject, touched)):
                return said_as
            if moved := self.t.unattributed.get(f"{predicate}@{'against' if touched in self.names else 'leave'}"):      # a motion: to unseat a person, or for leave over land
                return moved.format(who=whom, whom=other)
            did_it = DEED_TOUCHES.get(str(predicate), {}).get("doer", "actor") in ("actor", "caller")      # a yielding or a refusal is the deed of the one the act was done to
            return self.fact(str(predicate), whom, other, other) if did_it else self.fact(str(predicate), other, whom, "")
        if not who and self.reader is not None and f"{predicate}@either" in self.t.unattributed and not self._befell(str(predicate), subject):
            return self.t.unattributed[f"{predicate}@either"].format(whom=whom)
        kind = "plot" if str(subject).startswith("plot:") else "paper" if str(subject).startswith("rec:") or subject in self.w.records else "post" if subject in self.w.offices else "said" if whom.startswith("the claim that ") else ""
        if kind and f"{predicate}@{kind}" in self.t.unattributed:
            return self.t.unattributed[f"{predicate}@{kind}"].format(who=who or SOMEONE, whom=whom.removeprefix("the claim that ") if kind == "said" else whom)
        if str(predicate) in self.t.sentences:
            if not who and subject in self.names and "{who}" in self.t.sentences[str(predicate)] and str(predicate) not in PAIRED_KINDS and str(predicate) not in self.t.unattributed and f"{predicate}@person" not in self.t.unattributed:
                return self.fact(str(predicate), whom, "someone", "")       # an unpaired deed's claim is about the one who did it (H-192)
            return self.fact(str(predicate), who, whom, "")
        if stem == "ought" and rest:
            return "it ought to be that " + self.claim(subject, rest, value, doer)
        if stem == STRIFE_STEM:
            return self.strife(subject, predicate, value)
        v = self.name(value) if isinstance(value, str) else str(value)
        if isinstance(value, bool) or value is None:                                 # a yes or a no about the one named after the colon
            v = self.name(rest)
        if stem == "concluded" and rest:
            return self.fact(rest, self.name(value) if isinstance(value, str) else "", whom, "")
        if stem == "exists" and not value:
            return f"{whom} no longer exists"
        if stem == "held_by":
            holder = rest or (value if isinstance(value, str) else "")
            if value is False:
                return f"{whom} is not held by {self.name(holder)}"
            return f"{whom} is held by {self.name(holder)}" if holder else f"{whom} is held by no one"
        if stem == "need" and value == 0:
            return f"{whom} wants for no {rest.replace('_', ' ') or 'goods'}"
        if stem == "stores" and value == 0:
            return f"{whom} has no {rest.replace('_', ' ') or 'goods'} left"
        if stem == "present_at" and rest:                                            # it is about the place, and names who was there
            return (self.t.stems["present_at"] if value else self.t.stems["absent"]).format(whom=v, value=whom)
        if stem == "quarrel":
            v = value
        if stem == "card" and value:
            v = next((c.text for c in tensions_data.deck() if c.id == rest), "something befell the place")
        if stem == PROMISED_POST:
            v = f"{v} {self.name(rest)}"
        if stem == UNLESS_KEY:
            v = self.t.promises.get(value, v)
        if stem in (CONDEMNS_KEY, CLEARS_KEY, NOT_SO, LIED_OF):
            v = self.name(value.split(ERRAND_SEP)[2])
        if stem == "plea":
            v = {world_q.REFUSED_PLEA: "it was refused", world_q.PASSED_PLEA: "it was sent on to one above"}.get(value, "it was granted")
        if stem in _GOODS:
            v = f"{value} measure{'' if value == 1 else 's'} of {f'arms ({rest[5:]})' if rest.startswith('arms_') else rest.replace('_', ' ') or 'goods'}"
        if stem == "capability":                        # never the number [ASSUMPTION; low; Jordan to correct: where some skill becomes great skill]
            v = f"{'great' if value >= 4 else 'some' if value else 'no'} skill in {'argument' if rest == 'argue' else rest.replace('_', ' ')}"
        if stem == "seen":
            v = self.name(getattr(value, "who", None)) if getattr(value, "who", None) else SOMEONE
        if stem == WRITTEN_AS:          # a claim about the writer, and another about the paper
            v = whom if subject in self.w.persons else SOMEONE
        return (self.t.stems["*"] if value is False else self.t.stems.get(stem) or self.t.stems["*"]).format(whom=whom, value=v)

    def say(self, p, row, link: dict, seen) -> str | None:
        """One claim of `p`'s in words, `None` where it is of no kind a reader could follow. `row` is `person_q.account`'s, `link` is `world_q.events_by_claim(w)`, `seen` is `p`'s own sightings
        (`person_q._seen_index`). A deed of their own is told as they did it; any other as the claim says it, its doer named only where `p`'s own sightings name one."""
        c, stem = row.claim, str(row.claim.predicate).partition(":")[0]
        gone = stem == "exists" and not c.value
        if (stem in UNSAID and not gone) or not (c.predicate in self.t.sentences or stem in self.t.stems) or self.name(c.subject) in ("something", SOMEONE):
            return None
        if c.lap < 0 and c.predicate in ("tenure.opened", "proposition.uttered") or (stem.startswith(("tenure.", "commitment.")) and str(c.subject).startswith("rec:")) or (stem.startswith("tenure.") and c.subject in self.w.propositions):
            return None                                 # who came by what before the world began, told with no word of what; and a paper or a cause holds no post
        if not row.own and self.name(c.subject) == "a paper":
            return None                                 # that something befell some paper they have not read
        if gone and c.predicate == "exists:Person":
            return f"{self.name(c.subject)} is dead"
        e = link.get(c.id) if row.own else None
        act = causing_act(self.w, e) if e is not None and e.kind == c.predicate else None
        if act is not None and act.actor == p.id and c.predicate not in ("tenure.closed", "tenure.revoked"):     # of whom they stripped, the act asks the world, which forgets the dead
            wrote = [x.subject for x in e.changes]                  # their own deed's claim is about themselves as often as about whom they did it to
            hurt = c.subject if c.subject in wrote or not wrote else wrote[0]
            return self.act(act, e.kind, hurt, (hurt,))
        if c.predicate in ("news.told", "news.untold") and c.teller is None and (told := self._told_them(p, c, link.get(c.id))):
            return told
        return self.claim(c.subject, c.predicate, c.value, deed_doer(c, seen) or (p.id if row.own else ""), c.touched)

    def _told_them(self, p, c, event) -> str:
        """What was said to `p`'s own face or in a letter to them, where no claim of theirs says it already (they knew it, or did not believe it), `""` where it was not said to them, or they no longer hold who it was that spoke to them that day. Whom the teller saw do
        it is left out, for a hearer may not have caught it, and that it was a lie is never said."""
        act = causing_act(self.w, event) if event is not None and event.kind == c.predicate else None
        d = act.payload if act is not None and isinstance(act.payload, dict) else {}
        said = d.get("said")
        if act is not None and not any((x.when, x.lap) == (c.when, c.lap) and act.actor == getattr(x.value, "who", None) for x in p.ledger):
            return ""
        if said is None or d.get("to") != p.id or act.actor == p.id or any(x.teller == act.actor and (x.subject, x.predicate) == (said.subject, said.predicate) for x in p.ledger):
            return ""
        return f"{self.name(act.actor)} told {self.name(p.id)}{'' if c.predicate == 'news.told' else ', who did not believe it,'} that {self.claim(said.subject, said.predicate, said.value, '', said.touched)}"

    def vague(self, text: str, p) -> bool:
        """Whether a sentence of `say`'s leaves out who or what, and is not about `p`."""
        me = re.escape(self.name(p.id))
        text = re.sub(rf"^.+? told {me}(?:, who did not believe it,)? that ", "", text)          # whom it was said to is no part of what it says
        return bool(VAGUE.search(text)) and not re.search(me, text)

    def _befell(self, kind: str, subject) -> bool:
        """Whether the reader can tell that a death or a wound befell `subject`, who may be claimed for having dealt it: they hold that the one is dead, or saw such a thing
        and hold it of nobody else of that day."""
        mine = [c for c in self.reader.ledger if c.subject == subject]
        if kind == "person.died" and any(c.predicate == "exists:Person" and not c.value for c in mine):
            return True
        days = {(c.when, c.lap) for c in mine if c.predicate == kind and not c.chain}
        days -= {(c.when, c.lap) for c in self.reader.ledger if getattr(c.value, "who", None) == subject}      # seen doing something that day
        return any(all(c.subject == subject for c in self.reader.ledger if c.predicate == kind and (c.when, c.lap) == at and c.subject in self.names) for at in days)

    def said(self, said) -> str:
        """A `Said` (what a telling carried), with whom the teller saw do it where he paired one."""
        seen = getattr(said, "pairing", None)
        return self.claim(said.subject, said.predicate, said.value, getattr(seen, "who", None) or "", said.touched)

    def choice(self, verb: str, subject, operands, me: str = "") -> str:
        """What a person may do, as a phrase after "they may": `telling.yaml: choices`, the row for what the choice carries where there is one. `me` is the chooser."""
        ops = operands or {}
        carried = ({"faction"} if str(subject).startswith("fac_") else {"seat"} if subject in self.w.offices else set()) | {k for k, x in ops.items() if x is not None} | {x for x in ops.values() if isinstance(x, str)}
        template = next((text for key, text in self.t.choices.items() if key.startswith(f"{verb}@") and key.partition("@")[2] in carried), self.t.choices[verb])
        name = lambda x: "themselves" if x == me else self.name(x)
        plan = (ops.get("subject_matter") or {}).get("plan")
        promise = ops.get(UNLESS_KEY) or ops.get(ALSO_KEY)
        how = self.t.promises[promise] if promise else f"a {plan}" if plan else ORDERS[ops["deed"]].format(self.name(ops.get("dest"))) if ops.get("deed") in ORDERS else ", ".join(ops[k] for k in MANNERS if isinstance(ops.get(k), str))
        said = ops.get("said")
        text = template.format(whom=name(subject), to=name(ops.get("to")) if ops.get("to") else "someone", how=how.replace("_", " "), said="" if said is None else self.said(said)) + (", in confidence" if ops.get("in_confidence") is True else "")
        return as_they(text, self.name(me)) if me in self.names else text                     # a cause or a paper may name them

    def because(self, labels, more: Mapping = MappingProxyType({})) -> list:
        """What spoke for an act, one clause a label (`decision/choose.py::spoken_for`; `Act.decided`, split), and last the oath it went against (`between_oaths`). `more` is said after the clause of the label it is filed by."""
        by_name = {"occasion": self.t.occasions, "pursuit": self.t.pursuits, "stance": self.t.feelings, "fear": self.t.fears, "duty": self.t.owings, "respect": self.t.respects}
        parts = [(*label.partition(":")[::2], more.get(label, "")) for label in labels if label]
        return [("though " if term == OATH else "because ") + (by_name[term][name] if name else self.t.reasons[term]) + then for term, name, then in parts]

    def account(self, labels, more: Mapping = MappingProxyType({})) -> str:
        """`because`'s clauses as one: "because A, and because B, though C"; `""` where nothing is said."""
        said = self.because(labels, more)
        return "".join(x if not i else f", {x}" if x.startswith("though ") else f", and {x}" for i, x in enumerate(said))

    def quarrel(self, act, when: int) -> str:
        """Whom a march was against and over what (`world_q.war_told`), said after why it was made: a house is at war with somebody and for something."""
        own = world_q.seat_faction(self.w, act.via)
        war = world_q.war_told(self.w, own, subject_of(act), when)
        if war is None:
            return ""
        held = world_q.held_then(self.w, subject_of(act), when)
        foe = self.name(war.value if war.subject == own or war.subject not in held else war.subject)
        return self.t.page["quarrel.over" if war.scope else "quarrel"].format(who=foe, what=self.name(war.scope) if war.scope else "")

    def foe(self, act, event) -> str:
        """Who was fought, off what the battle wrote: an army of another faction, else a person of another faction who was hurt and is not sworn to the seat that marched;
        `""` where neither shows, and where the marcher's side cannot be told. A battle's changes hold the marchers as well as those they met."""
        sides = lambda pid: {t.object for t in self.stood_for.get(pid, ())}
        mine = sides(act.actor) | {world_q.seat_faction(self.w, act.via)} - {None}
        if not mine:
            return ""
        sworn = {t.subject for t in self.w.tenures if t.kind == "oblige" and t.object == act.via}
        hit = [c.subject for c in event.changes if c.subject != act.actor and c.subject not in sworn]
        for x in hit:
            rec = self.w.records.get(x)
            if rec is not None and rec.kind == "army" and (rec.subject_matter or {}).get("faction") not in mine:
                return self.name(x)
        return next((self.name(x) for x in hit if x in self.names and sides(x) and not sides(x) & mine), "")

    def act(self, act, kind: str, hurt: str | None = None, changed: tuple = ()) -> str:
        """One act by the Event kind it is told as: who did what to whom. An order, an offer, a telling and a proclamation say what they hold; a change of heart says whose hearts (`changed`), and not what the act was about."""
        moved = [self.name(x) for x in dict.fromkeys(changed) if x in self.names] if kind in _HEARTS else []
        if moved:
            few = moved[:3] + ([f"{len(moved) - 3} others"] if len(moved) > 3 else [])
            return self.fact(kind, self.name(act.actor), " and ".join(filter(None, (", ".join(few[:-1]), few[-1]))), "")
        if self.reader is None and (whole := matters.sentence(self, act, kind)) is not None:      # a player's page has what its reader knows, and no more
            return whole
        d = act.payload if isinstance(act.payload, dict) else {}
        who, about = self.name(act.actor), subject_of(act)
        rec = self.w.records.get(about)
        if rec is not None and rec.kind == "challenge" and d.get("to"):          # a duel is between persons, not with the paper that called it
            about = d["to"]
        if kind.startswith("argument.") or kind in ("plot.joined", "plot.declined", "birth.refused"):     # the one argued with or asked, not what it was about
            about = counterparty_of(act.verb, d) or about
        whom = who if not about else "themselves" if about == act.actor else self.name(about)
        to = self.name(d["to"]) if d.get("to") and d.get("to") != about else (whom if d.get("to") else "")
        said = d.get("said")
        if kind == HEIR_NAMED_KIND:      # told of the ruler who asked, and not of whoever counted
            asked = self.w.dates[d[world_q.MOTION_KEY]]
            who, whom = self.name(asked["caller"]), self.name(asked["heir"])
        if kind in ("dispensation.issued", "covenant.offered") and d.get("to"):
            if d.get("form") in TIE_FORMS and not is_tie(about):          # ED-FA-0144: it is drawn up for the maker's house and rests on the two; leave to march, on the two houses (ED-SE-0127)
                about = tie_of(d["form"], *((about, d.get(ANSWERS_KEY)) if d["form"] == PASSAGE_FORM else (act.actor, d["to"])))
                whom = self.name(about)
            p = self.w.propositions.get(about)
            said_only = p is not None and p.mood != "WAR" and not str(about).startswith("fac_") and not is_tie(about)           # nothing is granted out of a thing merely said
            form = self.t.forms["claim"] if said_only else self.t.forms.get(d.get("form") or "*") or self.t.forms["*"]
            return f"{who} " + form.format(to=self.name(d["to"]), about=whom)          # what it grants or orders, and to whom; its maker's grounds are not in the paper
        if kind == "march.declared" and (quarrel := world_q.march_quarrel(self.w, act)) is not None:      # ED-SE-0128: a march says in what quarrel it is made
            foe, what, why, ours = quarrel
            return f"{self.fact(kind, who, whom, to)}, " + self.t.quarrels[("war" if what is None else why or "over") if ours else "theirs" if what is None else "theirs_over"].format(whom=self.name(foe), what=self.name(what) if what else "")
        if kind == "date.scheduled" and act.verb == "motion" and (said_as := self._parliament_asked(act.actor, act.payload.get("subject"))):
            return said_as
        if kind == "demand.made" and (asked := self.w.propositions.get(f"demand:{act.id}")) is not None:
            return f"{who} " + self.t.demands.get(asked.predicate, self.t.demands[asked.predicate.partition(":")[0]]).format(whom=whom, what=self.name(asked.value))
        if kind in ("news.told", "news.untold") and said is not None:
            head = f"{who} told {self.name(d.get('to'))}{', falsely,' if act.verb == 'lie' else ''} that {self.said(said)}"
            return head if kind == "news.told" else head + ", and was not believed"
        if kind in ("proposition.uttered", "proposition.believed") and said is not None:
            return f"{who} proclaimed that {self.said(said)}" + (", and was believed" if kind == "proposition.believed" else "")
        if kind == "challenge.issued":
            return self.fact(kind, who, whom, to) + " " + (self.t.stakes.get(d.get("stakes")) or self.t.stakes["*"])
        if act.verb in ("fight", "accept", "capture") and kind in ("person.died", "body.changed", "duel.yielded"):
            other = (d.get("to") or about) if hurt == act.actor else act.actor    # whoever was not hurt did it
            whom, who = self.name(hurt or about), self.name(other)
            return f"{who} killed {whom}" if kind == "person.died" else self.fact(kind, who, whom, "")
        if kind in ("tenure.opened", "tenure.closed", "tenure.revoked") and d.get("to"):
            to = self.name(d["to"])
        if kind == "order.given" and d.get("deed") in ORDERS:      # an order says what it orders
            return f"{who} ordered {whom} to " + ORDERS[d["deed"]].format(self.name(d.get("dest")))
        if kind in ("travel.moved", "travel.set_out") and about in self.w.records:       # the journey an order sent them on, not a journey to a paper
            return f"{who} set out under {whom}" if kind == "travel.set_out" else f"{who} travelled as {whom} asked"
        if kind == "office.established" and about in self.w.offices:
            return f"{who} set up {whom}"
        if kind == "commitment.ended" and act.verb == "commit" and (left := self.tenures.get(hurt)) is not None:      # v19 JOINING: the house left, not the one joined
            whom = self.name(left.object)
        if kind == "tenure.closed" and act.verb == "release":
            return f"{who} gave up {whom}"
        if act.verb in ("build", "found", "work") and self.w.records.get(subject_of(act)) is not None:
            plan = self.w.records[subject_of(act)].subject_matter
            if isinstance(plan, dict) and plan.get("plan"):
                whom = f"a {str(plan['plan']).replace('_', ' ')} at {self.name(plan.get('at'))}"
        if kind in ("tenure.closed", "tenure.revoked"):                  # who lost it: the holder of the edge the act closed
            held = self.tenures.get(hurt)
            to = self.name(held.subject) if held is not None else "its holder"
        over = f" over {self.name(subject_of(act))}" if kind in ("argument.won", "argument.lost", "argument.held") and subject_of(act) in self.w.propositions and about != subject_of(act) else ""
        return self.fact(kind, who, whom, to) + over
