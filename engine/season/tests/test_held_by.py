"""B38.04 / B38.05 (`20_NARRATIVE_C` who holds what): WHO HOLDS A SEAT IS A CLAIM A PERSON HOLDS, AND IT CAN BE STALE.

B38.04: at build, every person whose home lies in a held seat's purview (or who is sworn to it) holds `(seat, "held_by", holder)`,
read by `person_q.believed_holder`. B38.05: when a `hold` on a seat opens or closes, every ledger the Event's deposit reaches also
holds the claim, behind `Fixtures deposit_holder`; a person the Event does not reach keeps the holder he had until told.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm, home_of_q, place_person
from ..data.matrix import WriteClass
from ..harness import probes as P
from ..loop.driver import SeasonDriver, mint_token
from ..queries.person_q import believed_holder
from ..queries.world_q import in_on_post
from ..state.carriers import Act, Claim, Event, Said, StateChange, Tenure
from ..state.gate import is_sworn_to, purview_reaches
from ..state.ids import H
from ._seat_at_success import seat_at_success  # noqa: F401  (the fixture; its reason is in its module)
from .test_g3_not_yours import _gov_world, _hold

HELD_BY = "held_by"
SEAT, FAR_SEAT_HOLDER, NEW_HOLDER = "off_reeve", "p_old", "p_mid"


def _live_holder(w, seat):
    t = next((t for t in w.tenures if t.kind == "hold" and t.object == seat and t.live and t.subject in w.persons), None)
    return None if t is None else t.subject


def _held_by(p, x):
    return [c for c in p.ledger if c.subject == x and c.predicate == HELD_BY]


def test_build_seeds_one_claim_per_seat_under_purview():
    """GATE 2. At `build_realm(s)` each person holds exactly one `(seat, held_by, holder)` for each held seat his home is within the
    purview of or that he is sworn to (a secret post's only where he is in on it, ED-IN-0655), at a `when` before the first deliberation's floor, and none for any other seat. The share of
    persons holding any `held_by` claim is above H-195's 5 % trigger, at seeds 0 to 2. Red before the build: no ledger held one."""
    shares = {}
    for seed in (0, 1, 2):
        w = build_realm(seed)
        homes = home_of_q(w)
        checked = 0
        for office in w.offices.values():
            holder = _live_holder(w, office.id)
            if holder is None:
                continue
            for pid, p in w.persons.items():
                mine = _held_by(p, office.id)
                if (purview_reaches(w, office, homes.get(pid)) or is_sworn_to(w, pid, office.id)) and in_on_post(w, pid, office.id):
                    assert len(mine) == 1 and mine[0].value == holder and mine[0].when < 0, (seed, pid, office.id, mine)
                    checked += 1
                else:
                    assert not mine, (seed, pid, office.id, mine)
        assert checked >= 100, (seed, checked)             # the loop asserted: the claims it read were there to be read
        shares[seed] = sum(1 for p in w.persons.values() if any(c.predicate == HELD_BY for c in p.ledger)) / len(w.persons)
    assert all(s > 0.05 for s in shares.values()), shares


def test_seed_holders_false_reproduces_base_hash():
    """GATE 1, the control. The build with `seed_holders=False` holds no `held_by` claim, and it is the default build with those claims
    taken out, byte for byte: the switch is the claims and nothing else (no draw, no other write). Written against today's build,
    where the only `held_by` claims are none."""
    on, off = build_realm(0), build_realm(0, seed_holders=False)
    assert any(c.predicate == HELD_BY for p in on.persons.values() for c in p.ledger), "the default build seeded none: nothing to take out"
    assert not any(c.predicate == HELD_BY for p in off.persons.values() for c in p.ledger)
    assert on.content_hash() != off.content_hash(), "the claims moved no hash: they are not state"
    for p in on.persons.values():
        p.ledger[:] = [c for c in p.ledger if c.predicate != HELD_BY]
    assert on.content_hash() == off.content_hash()


def _confer(w, d, aid="hb_confer", to=NEW_HOLDER):
    act = Act(id=aid, actor="p_king", verb="confer", payload={"office": SEAT, "to": to}, via="off_crown")
    out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    assert [e.kind for e in out] == ["tenure.opened"], [e.kind for e in out]
    return out


@pytest.mark.usefixtures("seat_at_success")
def test_conferral_deposits_held_by_to_the_reach():
    """B38.05 commit 2. A conferral of a seat reaches each person the Event's deposit reaches as a `held_by` claim naming the new holder,
    at the Event's own source (the conferrer's `firsthand`, every other hearer's `told_by`); a closing of that hold deposits `None`
    (the seat believed vacant). CONTROL: `deposit_holder off` deposits none of either."""
    for arm in ("off", "on"):
        w, d = _gov_world()
        # `notice_arm off`: every person present is reached (R07.fi B98.18 ships the notice draw `on`, under which a non-party is reached by chance and the count below is a draw's, not the deposit's)
        w.fixtures = w.fixtures.sweep("deposit_holder", arm).sweep("notice_arm", "off")
        out = _confer(w, d)
        d.witness(mint_token(w, WriteClass.INTERIOR), out)
        reached = [pid for pid, p in w.persons.items() if any(c.subject == SEAT and c.predicate == "tenure.opened" for c in p.ledger)]
        assert len(reached) >= 3, reached                  # the Event's deposit reached persons: the claims below are about them
        if arm == "off":
            assert not [pid for pid in w.persons if _held_by(w.persons[pid], SEAT)], "`deposit_holder off` deposited a holder"
            continue
        for pid in reached:
            assert [c.value for c in _held_by(w.persons[pid], SEAT)] == [NEW_HOLDER], pid
            assert believed_holder(w.persons[pid], SEAT) == NEW_HOLDER
        assert {c.source for pid in reached for c in _held_by(w.persons[pid], SEAT)} == {"firsthand", "told_by"}
        assert _held_by(w.persons["p_king"], SEAT)[0].source == "firsthand"
        # a hold closes: the King revokes the duke's seat, and the same reach holds that seat vacant
        w.tick += 1
        closed = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="hb_revoke", actor="p_king", verb="revoke", via="off_crown", payload={"office": "off_duke"})],
                           contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.log.extend(closed)
        assert "tenure.closed" in [e.kind for e in closed] and _hold(w, "off_duke") is None, [e.kind for e in closed]
        d.witness(mint_token(w, WriteClass.INTERIOR), closed)
        for pid in reached:
            assert [c.value for c in _held_by(w.persons[pid], "off_duke")] == [None], pid
            assert believed_holder(w.persons[pid], "off_duke") is None
            assert believed_holder(w.persons[pid], SEAT) == NEW_HOLDER      # the other seat's belief is untouched

@pytest.mark.usefixtures("seat_at_success")
def test_far_person_keeps_the_old_holder_until_told():
    """B38.05 gate 5 (AX-7). Until the rider arrives (NEWS, v19), a person in another town who does not witness a conferral keeps believing the old holder; a `tell` of the claim updates him, at the
    teller's own confidence."""
    w, d = _gov_world()
    w.fixtures = w.fixtures.sweep("days_per_leg_rider", 200)      # the news of it is still on its road when this stretch ends
    place_person(w, "p_far", "a man of the other duchy", "D2")
    far = w.persons["p_far"]
    far.ledger.append(Claim("c_far_old", "p_far", SEAT, HELD_BY, FAR_SEAT_HOLDER, -1, "told_by", 80, "own"))
    out = _confer(w, d)
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    king = w.persons["p_king"]                 # the conferrer is in the room: the one the Event's deposit reaches here
    assert believed_holder(king, SEAT) == NEW_HOLDER, "the Event reached nobody: the far man's staleness shows nothing"
    assert believed_holder(far, SEAT) == FAR_SEAT_HOLDER, "he knows at once: the deposit fans past its channel"
    # the King walks to D2 and tells him
    for t in list(w.tenures):
        if t.kind == "contain" and t.subject == "p_king" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure("t_king_to_d2", "p_king", "D2", "contain", w.tick))
    held = max(_held_by(king, SEAT), key=lambda c: (c.when, c.lap))
    act = Act(id="hb_tell", actor="p_king", verb="tell", payload={"subject": SEAT, "to": "p_far",
              "said": Said(SEAT, HELD_BY, held.value, held.confidence, held.chain)})
    w.acts.append(act)
    ev = Event(H(w.world_seed, w.tick, "p_king", f"ev:news.told:{act.id}"), "news.told", [], [act.id], w.tick, "Success", ())
    w.log.append(ev)
    d.act_of[ev.id] = act
    d.witness(mint_token(w, WriteClass.INTERIOR), [ev])
    assert believed_holder(far, SEAT) == NEW_HOLDER
    told = max(_held_by(far, SEAT), key=lambda c: (c.when, c.lap))
    assert told.source == "told_by" and told.chain == ("p_king",) and told.confidence <= held.confidence


def test_build_seeds_each_rung_on_a_home_ancestry_with_its_governing_holder():
    """The rung half of `seed_held_by`: every `held_by` claim on a Rung names `world_q.governing_hold`'s holder (the nearest held rung at or above it), the meaning a look at a rung and
    the rung deposit (`hold_holder_news`) share."""
    from engine.season.queries import world_q
    w = build_realm(0)
    checked = 0
    for p in w.persons.values():
        for c in p.ledger:
            if c.predicate == "held_by" and c.subject in w.rungs:
                g = world_q.governing_hold(w, c.subject)
                assert (g.subject if g else None) == c.value, (p.id, c.subject, c.value)
                checked += 1
    assert checked >= 50, checked
