"""PEO-1 (workplan v17 part 4): what is written about the 46 reaches the built people.

FALSIFIER: a row's relation, rank of command or sensitivity is authored and the built person does not hold it, or a row carries more
beliefs or aims than the card allows (three and two). The aims and beliefs are read through `cast.goals_of` and `cast.beliefs_of` here;
that the build commits a person to the first is `test_roy1_world_data.py`'s.
"""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data import cast


def _pid(cid):
    return "p_" + cid.lower().replace("-", "_")


def test_no_row_carries_more_than_three_beliefs_or_two_aims_and_the_leaders_carry_some():
    rows = cast.load()
    over = {cid for cid, r in rows.items() if len(cast.beliefs_of(r)) > 3 or len(cast.goals_of(r)) > 2}
    assert not over, sorted(over)
    for cid in ("NPC-020", "NPC-021", "NPC-050", "NPC-052", "NPC-070"):
        assert cast.beliefs_of(rows[cid]) and cast.goals_of(rows[cid]), cid


def test_an_authored_tie_skill_and_sensitivity_reach_the_built_person():
    w = build_realm(0)
    baralta, kreutz, king = w.persons[_pid("NPC-050")], w.persons[_pid("NPC-035")], w.persons[_pid("NPC-020")]
    assert (_pid("NPC-038"), -1, 3) in baralta.stance
    assert any(c.subject == _pid("NPC-038") and c.predicate == "bond:feud" for c in baralta.ledger)
    assert kreutz.capability["command"] == 3
    assert king.thread_sensitivity == 0   # `canon/03_canonical_timeline.md`: Almud TS 0
