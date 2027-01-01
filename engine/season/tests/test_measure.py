"""MEASURE (workplan v19): the readings `harness/arms.py` adds, on the game's own world. A card removed or shuffled
changes what the world holds and is put back, as is a function swapped for an old form; one act played to a success
and to a failure changes the odds of a next act, where the same success twice changes none."""
from __future__ import annotations

from ..boot.realm import build_realm, draw_tension
from ..data import tensions
from ..harness import arms
from ..queries.world_q import presence_map
from ..state.carriers import Act


def no_tension(world_seed, cards=None):
    """An old form for the swap test: the world's making draws nothing."""
    return None


def test_a_card_removed_shuffled_or_its_drawing_swapped_changes_the_world_and_is_put_back():
    deck = tensions.deck()
    shipped = build_realm(0)
    drawn = draw_tension(0).card
    worlds = {}
    for mode in ("removed", "shuffled"):
        with arms.row_edit(f"card:{drawn}", mode):
            worlds[mode] = build_realm(0)
        assert tensions.deck() == deck
    assert len({w.content_hash() for w in (shipped, *worlds.values())}) == 3
    goals = [len(w.fixtures.get("tension_goals") or ()) for w in (shipped, worlds["removed"])]
    assert goals[1] < goals[0], goals
    for seed in (0, 1):                     # the second seed is what a swap that did not put itself back would miss
        with arms.function_swapped("engine.season.boot.realm:draw_tension=engine.season.tests.test_measure:no_tension"):
            swapped = build_realm(seed)
        assert swapped.content_hash() != build_realm(seed).content_hash()


def test_a_lesson_learned_moves_the_next_chance_and_the_same_success_twice_moves_none():
    w = build_realm(0)
    actor, teacher = next(who[:2] for who in ([x for x in there if w.persons[x].weight == 1] for there in presence_map(w).values()) if len(who) > 1)
    bystander = next(p for p in sorted(w.persons) if w.persons[p].weight == 1 and p not in (actor, teacher))
    w.persons[actor].capability, w.persons[teacher].capability = {}, {"arms": 5}      # a lesson needs a better teacher (ED-FA-0158)
    # v19 ROLLS: the lesson is in `arms`; a first lesson in `argue` moved only `challenge`'s odds, and no die is thrown for one now.
    lesson = Act(id="measure-lesson", actor=teacher, verb="train", payload={"subject": actor, "kind": "arms"})
    got = arms.act_effect(w, lesson, 1, (actor, None, bystander))
    assert got["landed"], got
    assert got["control_points"] == 0 and got["control_offers"] == 0 and got["control_hash_equal"]
    assert got["points"]["actor"] >= 1, got
    duel = Act(id="measure-duel", actor=actor, verb="fight", payload={"subject": bystander})
    assert arms.act_effect(w, duel, 1, (actor, bystander, None)) == {"landed": False, "ungraded": True}
