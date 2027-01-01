"""OWN DEED (v19): a deed belongs to whoever did it, and is judged by whom it was done to. Hand-played acts in world 0 through the real RESOLVE and WITNESS."""
from __future__ import annotations

import dataclasses

import pytest

from ..boot.realm import build_realm
from ..data.matrix import WriteClass
from ..data.rosters import faction_prop_id
from ..decision import choose as CH
from ..harness import storybar as SB
from ..loop.driver import SeasonDriver, mint_token
from ..queries import person_q as PQ
from ..queries.world_q import home_of
from ..state.carriers import Act, Claim

KING, SACKED, ASKER, REFUSER = "p_npc_020", "p_npc_036", "p_npc_052", "p_npc_070"


@pytest.fixture(scope="module")
def base():
    return build_realm(0)


def _play(base, actor, verb, want, others=(), via=None, seed=0, **payload):
    """The first of 60 draws in which `actor`'s `verb` emits `want`, with `others` standing where the actor does: `(world, the ledger claims gained)`."""
    for k in range(seed, seed + 60):
        w = SB.fork(base)
        there = home_of(w)[actor]
        for t in w.tenures:
            if t.kind == "contain" and t.live and t.subject in others:
                t.object = there
        w.discard_caches()
        d = SeasonDriver(w)
        had = {p: {c.id for c in q.ledger} for p, q in w.persons.items()}
        depth = w.fixtures.get("contest_max_depth")
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(f"od{k}_{verb}", actor, verb, payload=dict(payload), via=via)], contest_max_depth=depth)
        if any(e.degree == "Declared" for e in out):
            out = out + d.encounter(mint_token(w, WriteClass.ACTS), out, depth)
        if want in {e.kind for e in out}:
            w.log.extend(out)
            d.witness(mint_token(w, WriteClass.INTERIOR), out)
            return w, {p: [c for c in q.ledger if c.id not in had[p]] for p, q in w.persons.items()}
    raise AssertionError(f"{actor} {verb} never emitted {want}")


def _moved(base, w, who, about):
    return PQ.regard(w.persons[who], about, w.fixtures) - PQ.regard(base.persons[who], about, base.fixtures)


def test_a_refused_friendship_does_not_raise_the_refuser_in_the_askers_eyes(base):
    w, got = _play(base, ASKER, "tie", "bond.refused", (REFUSER,), subject=REFUSER, to=REFUSER)
    assert any(c.predicate == "bond.refused" and c.subject == REFUSER and c.touched == ASKER for c in got[ASKER])
    assert _moved(base, w, ASKER, REFUSER) <= 0.0


def test_a_dismissal_counts_against_the_giver_in_the_dismissed_mans_eyes(base):
    w, got = _play(base, KING, "revoke", "tenure.revoked", (SACKED,), via="off_duke_valorsmark", subject="off_lord_terr_T5")
    assert any(c.predicate == "tenure.revoked" and c.subject == KING and c.touched == SACKED for c in got[SACKED])
    assert _moved(base, w, SACKED, KING) < 0.0
    # it is heavier for being done to HIM: the same claims read as done to a man he has no tie to (a bystander's reading) leave the King higher
    man = w.persons[SACKED]
    mine = PQ.regard(man, KING, w.fixtures)
    man.ledger[:] = [dataclasses.replace(c, touched="p_nobody_he_knows") if c.touched == SACKED and c.subject == KING else c for c in man.ledger]
    assert mine < PQ.regard(man, KING, w.fixtures)


def test_a_post_given_is_the_givers_deed_and_is_weighed_by_whom_it_went_to(base):
    """One onlooker, the same draw, the conferee a friend of his or an enemy: the friend's appointment reads better. The appointee's own claim is nobody's deed of hers."""
    watcher = "p_npc_021"
    read = {}
    for name, valence in (("friend", 5), ("foe", -5)):
        start = SB.fork(base)
        start.persons[watcher].stance.append((REFUSER, valence, 5))
        start.discard_caches()
        w, got = _play(start, KING, "confer", "tenure.opened", (watcher, REFUSER), via="off_king", subject="off_knight_of_the_peace", to=REFUSER)
        read[name] = _moved(start, w, watcher, KING)
        mine = [c for c in got[REFUSER] if c.predicate == "tenure.opened" and c.subject == REFUSER]
        assert mine and all(c.touched == REFUSER for c in mine)
        assert not [c for c in PQ.attributed_deeds(w.persons[REFUSER].ledger, REFUSER) if c.predicate == "tenure.opened"]
    assert read["friend"] > read["foe"], read


@pytest.mark.parametrize("want,loser,winner", [("argument.lost", ASKER, REFUSER), ("argument.won", REFUSER, ASKER)])
def test_losing_an_argument_marks_the_winner_in_the_losers_eyes(base, want, loser, winner):
    w, got = _play(base, ASKER, "argue", want, (REFUSER,), subject=sorted(base.propositions)[0], to=REFUSER)
    assert [(c.subject, c.touched) for c in got[loser] if c.predicate == PQ.BESTED] == [(winner, loser)]
    assert not [c for c in got[winner] if c.predicate == PQ.BESTED]
    mine = w.persons[loser]
    marked = PQ.regard(mine, winner, w.fixtures)
    mine.ledger[:] = [c for c in mine.ledger if c.predicate != PQ.BESTED]
    assert marked < PQ.regard(mine, winner, w.fixtures)


def test_onlookers_learn_which_house_a_turncoat_left(base):
    turncoat = "p_npc_002"
    house = next(t.object for t in base.tenures if t.subject == turncoat and t.kind == "commit" and t.live and t.object.startswith("fac_"))
    _w, got = _play(base, turncoat, "release", "commitment.ended", (KING,), subject=house)
    assert any(c.predicate == "commitment.ended" and c.subject == turncoat and c.touched == house for c in got[KING])


def test_one_in_arms_against_the_givers_house_ranks_behind_a_stranger_and_his_own_first(base):
    """`house_standing` off the King's own ledger: his own house, a stranger, then the same stranger once he has heard their house declare on his."""
    w = SB.fork(base)
    king = w.persons[KING]
    own, other = "p_npc_032", "p_npc_052"
    assert CH.house_standing(king, own, w.fixtures) == 0.0
    assert CH.house_standing(king, other, w.fixtures) == CH.STRANGER_STANDING
    mine = faction_prop_id(next(iter(PQ.office_factions(king))))
    king.ledger.append(Claim("war_heard", KING, other, "war.declared", True, w.tick, "firsthand", 100, "own", touched=mine))
    assert CH.house_standing(king, other, w.fixtures) == CH.IN_ARMS_STANDING < CH.STRANGER_STANDING
