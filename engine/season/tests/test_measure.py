"""MEASURE (workplan v19): the two readings `harness/arms.py` adds, on the game's own world. One row of data
removed or shuffled changes what the world holds, and is put back; one act played to a success and to a
failure changes the odds of a next act, where the same success twice changes none."""
from __future__ import annotations

from ..boot.realm import build_realm, draw_tension
from ..data import rosters, tensions
from ..harness import arms
from ..state.carriers import Act


def test_one_row_of_data_removed_or_shuffled_changes_the_world_and_is_put_back():
    deck, occasions = tensions.deck(), dict(rosters.OCCASION_ANSWERS)
    shipped = build_realm(0)
    drawn = draw_tension(0).card
    hashes = {}
    for mode in ("removed", "shuffled"):
        with arms.row_edit(f"card:{drawn}", mode):
            hashes[mode] = build_realm(0).content_hash()
        assert tensions.deck() == deck
    assert len({shipped.content_hash(), *hashes.values()}) == 3
    key = next(iter(occasions))
    with arms.row_edit(f"rosters.OCCASION_ANSWERS[{key}]", "removed"):
        assert key not in rosters.OCCASION_ANSWERS
    assert list(rosters.OCCASION_ANSWERS.items()) == list(occasions.items())


def test_a_lesson_learned_moves_the_next_chance_and_the_same_success_twice_moves_none():
    w = build_realm(0)
    actor, other, bystander = sorted(p for p in w.persons if w.persons[p].weight == 1)[:3]
    lesson = Act(id="measure-lesson", actor=actor, verb="train", payload={"subject": actor, "kind": "argue"})
    got = arms.act_effect(w, lesson, 1, (actor, other, bystander))
    assert got["landed"], got
    assert got["control_points"] == 0 and got["control_offers"] == 0 and got["control_hash_equal"]
    assert got["points"]["actor"] >= 1, got
