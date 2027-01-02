"""ED-IN-0656: what somebody was done before the game began is a wrong like any other.

Falsifiers: an old wrong is known and weighs nothing; it weighs on somebody it does not touch; a row that does not say who, to whom and when is let pass.
"""
from __future__ import annotations

import dataclasses

import pytest

from ..boot import realm
from ..data import claims_seed
from ..data.rosters import HARM_GRADES
from ..decision import choose as CH
from ..gaps import Unspecified
from ..queries import person_q as P
from ..queries import stake_q as S
from ..state.carriers import Candidate

ROW = {"id": "old_wrong", "holders": ["NPC-111", "NPC-002"], "predicate": "tenure.revoked", "doer": "NPC-052", "harmed": "NPC-110", "years_ago": 4, "source": "a test's"}


def test_an_old_wrong_weighs_on_whoever_it_touched_and_on_nobody_else(monkeypatch):
    rows = claims_seed.claims()
    monkeypatch.setattr(claims_seed, "claims", lambda: rows + (claims_seed.claim_of(ROW),))
    w = realm.build_realm(0)
    son, other, duke, fx = w.persons["p_npc_111"], w.persons["p_npc_002"], "p_npc_052", w.fixtures
    assert P.own_by(son, "p_npc_110")[0] == "kin", "the test needs a son"
    told = [next(c for c in p.ledger if c.id.endswith("old_wrong")) for p in (son, other)]
    assert all(P.is_deed(c) and c.doer == duke and c.touched == "p_npc_110" and c.when < 0 for c in told)
    assert P.regard_parts(son, duke, fx).harmed <= -5 and P.regard_parts(other, duke, fx).harmed == 0
    held = S.stake(son, duke, fx)
    assert held.kind == "wrong" and held.worth >= 5, held


def test_harm_to_kin_outside_the_cast_is_their_wrong_and_whoever_does_not_know_who_did_it_blames_nobody():
    w = realm.build_realm(0)      # the written row: Stahl's men beat Gerda Pfister's son to death, and she does not know who
    mother, captain, fx = w.persons["p_npc_121"], "p_npc_120", w.fixtures
    knew = next(c for c in mother.ledger if c.id.endswith("pfister_son"))
    assert knew.doer is None and S.worst_wrong(mother, captain) == ("", None, 0.0) and P.regard_parts(mother, captain, fx).harmed == 0
    mother.ledger.append(dataclasses.replace(knew, id="c_told", subject=captain, doer=captain, when=0))
    assert S.worst_wrong(mother, captain) == ("person.died", "kin_of:p_npc_121", 15.0)


def test_who_was_asked_in_vain_before_the_game_leaves_no_honest_road():
    w = realm.build_realm(0)
    clerk, fx = w.persons["p_npc_115"], w.fixtures
    held = S.stake(clerk, "p_npc_110", fx)
    asked = lambda pid: [c for c in w.persons[pid].ledger if c.predicate == P.ASKED_IN_VAIN]
    assert asked("p_npc_115") and not asked("p_npc_110"), "he remembers asking about himself"
    assert S.no_honest_road(clerk, "p_npc_110", fx, held._replace(kind="wrong")), "the Duke ignored her, and she is still to ask him first"


@pytest.mark.parametrize("change", [{"years_ago": None}, {"predicate": "palace_fire"}, {"doer": "NPC-999"}, {"subject": "p_npc_052"}])
def test_a_row_that_does_not_say_who_did_what_to_whom_is_refused(change):
    with pytest.raises(Unspecified):
        claims_seed.claim_of({**ROW, **change})


def test_whoever_was_wronged_complains_the_readier_the_worse_the_wrong():
    w = realm.build_realm(1)
    fx, widow, captain = w.fixtures, w.persons["p_npc_107"], "p_npc_104"      # he took her stall on the quay
    pull = lambda p: CH.stance_term(p, Candidate("petition", captain, {"subject": captain, "to": "p_npc_050"}), fx, {})
    wronged = pull(widow)
    widow.ledger = [c for c in widow.ledger if c.predicate not in HARM_GRADES]
    assert wronged > max(0.0, pull(widow)), "a complaint is weighed as a kindness to whoever it is about"
    widow.stance = [(captain, 3, 5)]
    assert pull(widow) > 0, "and a plea for a friend as an injury"
