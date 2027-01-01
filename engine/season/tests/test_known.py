"""`harness/known.py`, what one person knows (`proposals/2027-01-01-chronicle.md` section 4; A-49)."""
from __future__ import annotations

import copy

from ..boot.realm import build_realm
from ..epistemic import Seen
from ..harness import known as K
from ..harness import populated
from ..harness.act_render import Words
from ..state.carriers import Claim


def _known(w, pid, names=None):
    return K.known(w, pid, Words(w, K.CH.telling(), names or {}, w.persons[pid]))


def test_a_person_knows_what_their_own_ledger_holds_and_nothing_else_moves_it():
    w = build_realm(0, 15)
    populated.run(1, 0, w=w)
    pid = max((p.id for p in w.persons.values() if not p.is_cohort), key=lambda i: len(w.persons[i].ledger))
    before, d = w.content_hash(), _known(w, pid)
    assert w.content_hash() == before and len(d["entries"]) > 10 and d["topics"]
    other = copy.deepcopy(w)
    for p in other.persons.values():                # what everyone else holds, feels and suffers is none of theirs
        if p.id != pid:
            p.ledger.clear()
            p.stance, p.scar, p.body = [], {}, 1
    other.discard_caches()
    assert _known(other, pid) == d

    names = {p.id: p.name for p in w.persons.values() if p.name}
    gone = next(x for x, t in d["topics"].items() if t["kind"] == "person" and not w.persons[x].is_cohort)
    town = next(x for x, t in d["topics"].items() if t["kind"] == "place" and x in w.rungs)
    del other.persons[gone], other.rungs[town]      # somebody they know of dies, and a town is razed, and no word of it comes
    for p in other.persons.values():
        p.tenures = [t for t in p.tenures if gone not in (t.subject, t.object)]
    other.discard_caches()
    assert _known(other, pid, names) == _known(w, pid, names), "what they have not heard shows"


def test_what_they_were_told_stands_beside_what_they_have_seen_since():
    w = build_realm(0, 15)
    me, dead = [p.id for _i, p in sorted(w.persons.items()) if not p.is_cohort][:2]
    teller = next(p.id for _i, p in sorted(w.persons.items()) if p.id not in (me, dead) and not p.is_cohort)
    w.persons[me].ledger.append(Claim("c_told", me, dead, K.GONE, False, 0, "told_by", 100, "own", 3, chain=(teller,)))
    name, by = (Words(w, K.CH.telling(), {}, w.persons[me]).name(x) for x in (dead, teller))
    held = lambda: next(e for e in _known(w, me)["entries"] if e["text"] == f"{name} is dead.")
    assert held()["came"] == [{"how": "told", "by": by, "season": 0, "day": 3}] and held()["but"] is None, "nothing says they know better"
    told = lambda: [r[1:] for r in K.beside(w, (me,), "given up", Words(w, K.CH.telling(), {})) if r[1] == f"{name} is dead."]
    assert told() == [[f"{name} is dead.", f"{name} lives.", False]], "once the world is given up, what was so stands beside it"
    w.persons[me].ledger.append(Claim("c_seen", me, dead, K.SEEN_PREDICATE, Seen(who=dead), 0, "firsthand", 100, "own", 9))
    w.discard_caches()
    assert held()["but"] == {"text": f"They have seen {name} since.", "by": None}
    assert told() == [], "they no longer hold it"
