"""THE CHRONICLE'S LINES: the deepest chain and its render, one line per act (moved out of `harness/chronicle.py`, which re-binds these names).

A leaf: `harness/storybar.py` renders a story or an overlap instance through `render` and may not import `chronicle`, which imports it. Pure."""
from __future__ import annotations

from ..data.rosters import MARGIN_ENDING
from ..loop.effects_combat import FIGHT_ROUNDS, FIRST_BLOOD, LEAD_CHANGES
from ..state.carriers import subject_of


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
    `decided` what decided the act's Scene (`Scene.decided`, read through `acts.scene_of`, the act store; `""` for an act the store
    does not hold, one with no stamp, or with no `acts` handed in), `answers` the earlier line's `n` (None on the first). Root first.
    The deciding term is the Scene's FIRST act's: the line prints it for that act and for the others in the Scene as the Scene's."""
    chain = deepest_chain(rows) if chain is None else chain
    tags = tags or {}
    told = told or {}
    kinds = _kinds(log, act_of)
    rolled = _rolled(log, act_of)
    shapes = _shapes(log, act_of, persons)
    verb, subject = {}, {}
    for a in act_of.values():
        verb.setdefault(a.id, a.verb)
        subject.setdefault(a.id, subject_of(a))
    out = []
    for i, aid in enumerate(chain):
        r, td = rows[aid], told.get(aid, {})
        out.append({"n": i + 1, "act": aid, "season": r["season"],
                    "actor": _name(persons, r["actor"]), "verb": verb.get(aid, "?"),
                    "about": _name(persons, subject[aid]) if subject.get(aid) else "",
                    "kinds": kinds.get(aid, []), "rolled": rolled.get(aid, ()),
                    "shape": shapes.get(aid, ""), "decided": _decided(acts, aid),
                    "why": _why(acts, aid, r["actor"], persons, propositions),
                    "seen": tags.get(aid, ""),
                    "era": td.get("era", ""), "story": td.get("story", ""), "left": list(td.get("left", ())),
                    "answers": i if i else None})
    return out


def _decided(acts, act_id: str) -> str:
    """`Scene.decided` of the Scene the act store keeps `act_id` in; `""` without a store, or without a Scene or a stamp. Reads only."""
    sc = None if acts is None else acts.scene_of(act_id)
    return getattr(sc, "decided", "")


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
