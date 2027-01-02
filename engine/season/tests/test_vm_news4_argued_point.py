"""v17 NEWS/4: a won argument leaves the hearer the position argued, as something the arguer told him; a held or lost one leaves nothing."""

from __future__ import annotations

from types import SimpleNamespace

from ..data.matrix import WriteClass
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..loop.witness import TOLD_KINDS, _told_items
from ..data.rosters import DEGREE_STEP, ENDING_VERDICT
from ..state.carriers import Act, Claim, Proposition


def _world(mood, value, predicate):
    return SimpleNamespace(propositions={"m": Proposition("m", mood, "Hh", predicate, value, 0)}, records={})


def _passed(kind, mood="HOLDS", value=8, predicate="condition:granary"):
    act = SimpleNamespace(verb="argue", payload={"subject": "m", "to": "p_mid"})
    event = SimpleNamespace(kind=kind, degree="Success", id="e1")
    return [(s.subject, s.predicate, s.value) for s in _told_items(_world(mood, value, predicate), event, act, 1)]


def test_a_won_argument_passes_on_the_position_argued():
    assert "argument.won" in TOLD_KINDS
    assert _passed("argument.won") == [("Hh", "condition:granary", 8)]
    assert _passed("argument.won", value=2) != _passed("argument.won", value=8), "two positions, two claims"


def test_a_wish_argued_stays_a_wish_and_a_war_argued_says_war():
    assert _passed("argument.won", mood="OUGHT") == [("Hh", "ought:condition:granary", 8)]
    assert _passed("argument.won", mood="OUGHT", predicate="ought:condition:granary") == [("Hh", "ought:condition:granary", 8)], "a wish wished again is the same wish"
    assert _passed("argument.won", mood="WAR", predicate="", value="fac_b") == [("Hh", "war", "fac_b")], "a war is declared with no predicate: its mood is the point"


def test_a_held_and_a_lost_argument_pass_nothing():
    for kind in ("argument.held", "argument.lost"):
        assert _passed(kind) == [], kind


def test_at_a_rally_the_point_is_left_with_exactly_the_hearers_it_won():
    """Each man of a crowd is graded on his own draw, so a rally won on the whole leaves some unconvinced and one lost on the whole can still carry some. Through the fold and WITNESS."""
    seen = set()
    for seed in range(40):
        w = P.tiny_world()
        w.world_seed = seed
        P.plant_cohort(w, "c_folk", "Hh", weight=5)
        w.propositions["m"] = Proposition("m", "HOLDS", "Hh", "condition:granary", 8, 0)
        w.persons["p_low"].pursuits = {"Order": 1.0}
        for pid in ("p_mid", "p_other", "c_folk"):
            w.persons[pid].pursuits = {"Liberty": 1.0}
        d = SeasonDriver(w)
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act("ag", "p_low", "argue", payload={"subject": "m", "to": "c_folk"})], contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.log.extend(out)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        graded = [e for e in out if e.kind in ("argument.won", "argument.lost")]
        if not graded:
            continue
        moved = {line[1] for line in graded[0].ending if line[0] == ENDING_VERDICT and DEGREE_STEP[line[2]] > 0}
        for pid in ("p_mid", "p_other", "c_folk"):
            holds = sum(c.source == "told_by" and c.predicate == "condition:granary" for c in w.persons[pid].ledger)
            assert holds == int(pid in moved), (seed, graded[0].kind, pid, sorted(moved))
            assert any(c.predicate == graded[0].kind for c in w.persons[pid].ledger), (seed, graded[0].kind, pid, "a man who judged the argument did not know it was made")
            seen.add((graded[0].kind, pid in moved))
    assert seen == {("argument.won", True), ("argument.won", False), ("argument.lost", True), ("argument.lost", False)}, seen


def test_a_bystander_takes_the_point_of_a_won_argument_only_where_he_noticed_who_won_it():
    """One to one: the man won over always holds the point; the third man in the room draws to notice, as he would for a lost one, and half noticing shows him no hand to have it from. However well he noticed, he weighs the arguer's word as the other does: both saw otherwise."""
    from .. import notice as N
    from ..loop import witness as W
    real, held, sure = N.notice, {}, set()
    for seed in range(60):
        w = P.tiny_world()
        w.world_seed = seed
        w.propositions["m"] = Proposition("m", "HOLDS", "Hh", "condition:granary", 8, 0)
        w.persons["p_low"].pursuits, w.persons["p_mid"].pursuits = {"Order": 1.0}, {"Liberty": 1.0}
        w.persons["p_other"].capability["inquiry"] = 12 * (seed % 2)
        for pid in ("p_mid", "p_other"):
            w.persons[pid].ledger.append(Claim(f"own_{pid}", pid, "Hh", "condition:granary", 2, 0, "firsthand", w.fixtures.get("confidence_default"), "own"))
        d = SeasonDriver(w)
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act("ag", "p_low", "argue", payload={"subject": "m", "to": "p_mid"})], contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.log.extend(out)
        won = next((e for e in out if e.kind == "argument.won"), None)
        if won is None:
            continue
        band = real(w, "p_other", won, W.WITNESS_CHANNELS[0])
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        point = lambda pid: any(c.source == "told_by" and c.predicate == "condition:granary" for c in w.persons[pid].ledger)
        assert point("p_mid"), (seed, "the man won over holds no point")
        held.setdefault(band, set()).add(point("p_other"))
        sure |= {c.confidence for p in w.persons.values() for c in p.ledger if c.source == "told_by" and c.predicate == "condition:granary"}
    assert held.pop("Failure", {False}) == {False} and held.pop("Partial", {False}) == {False} and held and all(v == {True} for v in held.values()), held
    assert "Overwhelming" in held and len(sure) == 1 and sure < set(range(w.fixtures.get("confidence_default"))), (held, sure)
