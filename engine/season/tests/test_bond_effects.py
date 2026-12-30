"""v17 BONDS/2: four bond effects, each read off the world the fold leaves (lane: the season loop's governance acts).

  * a second live `commit` by one person to one thing is declined;
  * a drafted covenant opens its maker's own `commit` to the terms in the same write;
  * the forgiver's size of wrong counts a grudge kept as feeling, not only the deeds he holds;
  * a seat nobody holds takes no oath.

The fourth bond effect (a won first invitation opens both commits) is in `test_cp_t09_conspire.py`.
"""
from __future__ import annotations

from ..queries.person_q import wrong_size

import dataclasses

from engine.season.data.matrix import Step, WriteClass
from engine.season.data.rosters import FACTION_CREED
from engine.season.queries.world_q import WAR_MOOD
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam.contest import Resolution
from engine.season.seam.wrappers import sigma
from engine.season.state.carriers import Act, Claim

import pytest

from .test_in12_covenant import DUKE, OTHER, _covenant, _live, _utter, _world

pytestmark = pytest.mark.notice_off


APPROVED = "commitment.made"      # a deed a man of doctrine approves


def _fold(w, d, act, degree="Success"):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(degree, {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _commit(pid, prop, key):
    return Act(id=key, actor=pid, verb="commit", payload={"subject": prop})


def test_a_second_live_commit_to_one_thing_is_declined():
    w, d = _world()
    pid = _utter(w, d)
    assert _fold(w, d, _commit(OTHER, pid, "c_1")) == ["commitment.made"], "control failed -- the first commit did not open"
    assert _fold(w, d, _commit(OTHER, pid, "c_2")) == ["commitment.refused"]
    assert _live(w, OTHER, pid) == ["commit"]


def test_a_covenant_opens_its_makers_commit_to_the_terms():
    w, d = _world()
    pid = _utter(w, d)
    held = _live(w, DUKE, pid)
    assert "commit" not in held, "control failed -- the maker was committed before he drafted"
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    assert _live(w, DUKE, pid).count("commit") == 1
    assert _live(w, OTHER, pid) == [], "the counterparty was committed by the maker's act"
    assert _fold(w, d, _covenant(pid, key="cv_2")) == ["covenant.offered"]
    assert _live(w, DUKE, pid).count("commit") == 1, "a second covenant on the same terms doubled his word"


def _offered(w, pid, verb, subject):
    from engine.season.queries.world_q import questions_for
    from .test_in10_record_operands import _formed
    return [c for q in questions_for(w, w.persons[pid]) for c in _formed(w, pid, q) if c.verb == verb and c.subject == subject]


def test_a_man_who_had_given_that_word_before_can_answer_a_covenant_on_it():
    """BONDS/2 and BONDS/3 together: his older word gives a later paper no force and a second word was refused him, so he could answer it only by breaking the first. Handed the paper he is offered `commit`,
    his word is renewed (one live edge), the covenant is in force, and it is asked of him once. CONTROLS: before the paper reaches him a second word is not offered; a creed's member is not re-enrolled."""
    from engine.season.queries.world_q import covenant_asks, covenant_in_force
    from .test_in10_record_operands import _hold_document
    w, d = _world()
    pid = _utter(w, d)
    assert _fold(w, d, _commit(OTHER, pid, "c_old")) == ["commitment.made"]
    w.tick += 1
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    assert covenant_in_force(w, "rec:cv_c") == 0.0 and _offered(w, OTHER, "commit", pid) == [], "control failed -- the older word counted, or a paper he never saw was put to him"
    said = {**w.records["rec:cv_c"].subject_matter, "form": "homage"}
    _hold_document(w, w.persons[OTHER], "dispensation", said, rec_id="rec:cv_c").when = w.tick
    assert _offered(w, OTHER, "commit", pid), "a covenant in his hand on terms he already holds is never his to answer"
    assert _fold(w, d, _commit(OTHER, pid, "c_new")) == ["commitment.made"]
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[-1:])          # his own claim of having given it, the one thing that tells him he has answered
    assert _live(w, OTHER, pid).count("commit") == 1 and covenant_in_force(w, "rec:cv_c") > 0
    assert not covenant_asks(w, OTHER, pid) and _offered(w, OTHER, "commit", pid) == [] and _fold(w, d, _commit(OTHER, pid, "c_third")) == ["commitment.refused"]
    creed = dataclasses.replace(w.propositions[pid], mood=FACTION_CREED["mood"], predicate=FACTION_CREED["predicate"])
    w.tick += 1
    assert _fold(w, d, _covenant(pid, key="cv_2")) == ["covenant.offered"] and covenant_asks(w, OTHER, pid)
    w.propositions[pid] = creed
    assert not covenant_asks(w, OTHER, pid)


def test_a_word_the_fold_will_not_take_again_is_not_offered_season_after_season():
    """He gave his word after the paper was drawn and before he read it: it answers the paper, so the fold refuses another, and that refusal is the last. A covenant on a war he wages is never put to him
    for a second word, which the fold takes on no war. CONTROLS: before the refusal he is offered it; his word on something else is no answer to this paper."""
    from engine.season.queries.world_q import covenant_asks
    from engine.season.state.carriers import Claim, Tenure
    from .test_in10_record_operands import _hold_document
    w, d = _world()
    pid = _utter(w, d)
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    w.tick += 1
    assert _fold(w, d, _commit(OTHER, pid, "c_early")) == ["commitment.made"]
    w.tick += 1
    man = w.persons[OTHER]
    said = {**w.records["rec:cv_c"].subject_matter, "form": "homage"}
    _hold_document(w, man, "dispensation", said, rec_id="rec:cv_c").when = w.tick
    man.ledger.append(Claim("c_else", OTHER, "some_other_edge", "commitment.made", True, w.tick, "firsthand", 100, "own", 1, doer=OTHER))
    assert not covenant_asks(w, OTHER, pid) and _offered(w, OTHER, "commit", pid)
    man.ledger.append(Claim("c_war", OTHER, pid, "war.declared", True, w.tick, "firsthand", 100, "own"))
    assert _offered(w, OTHER, "commit", pid) == [], "a second word on a war was offered"
    man.ledger.pop()
    n = len(w.log)
    assert _offered(w, OTHER, "commit", pid) and _fold(w, d, _commit(OTHER, pid, "c_again")) == ["commitment.refused"]
    d.witness(mint_token(w, WriteClass.INTERIOR), w.log[n:])
    # A SECOND PAPER, ON OTHER TERMS he had given his word on before it was drawn: the refusal was about the first.
    other = _utter(w, d, key="cv_u2")
    w.add_tenure(Tenure("t_old_word", OTHER, other, "commit", since=0))
    _hold_document(w, man, "dispensation", {**said, "terms": other}, rec_id="rec_second").when = w.tick
    assert _offered(w, OTHER, "commit", other), "a refusal on one covenant hid another"
    w.tick += 1
    assert _offered(w, OTHER, "commit", pid) == [], "the refused word is offered again"


def test_a_word_given_again_does_not_unsettle_the_realm():
    """A landholder answering a later covenant closes his older word and gives a newer one: he gave nothing up, so the quiet the era's end waits for runs on. CONTROL: a faction's oath given up restarts it."""
    from engine.season.data.rosters import faction_prop_id
    from engine.season.queries.world_q import _settled
    from engine.season.state.carriers import Tenure
    w, d = _world()
    pid = _utter(w, d)
    assert _fold(w, d, _commit(OTHER, pid, "c_old")) == ["commitment.made"]
    w.tick += 1
    assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
    w.add_tenure(Tenure("t_land", OTHER, "S", "hold", since=0))
    land = tuple(t for t in w.tenures if t.id == "t_land")
    w.tick += w.fixtures.get("era_quiet_seasons")
    assert _settled(w, land, {}) and _fold(w, d, _commit(OTHER, pid, "c_new")) == ["commitment.made"]
    assert _settled(w, land, {}), "a renewed word counted as a word given up"
    w.add_tenure(Tenure("t_oath", OTHER, faction_prop_id("Hafenmark"), "commit", since=0, until=w.tick))
    assert not _settled(w, land, {})


def test_a_broken_covenant_weighs_the_word_he_broke_and_not_the_one_it_replaced():
    """He renews an older word weakly to answer a covenant and gives that up the same season: the breach is of the weak word. CONTROL: renewed strongly, the breach is stronger."""
    from engine.season.queries.world_q import breach_strength
    from engine.season.state.carriers import Tenure
    got = {}
    for band in ("Partial", "Success"):
        w, d = _world()
        pid = _utter(w, d)
        w.add_tenure(Tenure("t_built", OTHER, pid, "commit", since=w.tick))
        assert _fold(w, d, _covenant(pid)) == ["covenant.offered"]
        w.add_tenure(Tenure("t_paper", OTHER, "rec:cv_c", "hold", since=w.tick))      # the paper carried to him (a bare fold hands nothing over): nobody is bound by one he never held
        next(t for t in w.persons[DUKE].tenures if t.object == "rec:cv_c" and t.live).until = w.tick
        assert _fold(w, d, _commit(OTHER, pid, "c_new"), band) == ["commitment.made"]
        assert "commitment.ended" in _fold(w, d, Act(id="a_rel", actor=OTHER, verb="release", payload={"subject": pid}))
        got[band] = breach_strength(w, w.log[-1])
    assert 0 < got["Partial"] < got["Success"], got


def test_a_wrong_is_counted_once_and_deeds_he_approves_are_no_part_of_it():
    """The size of a wrong is what he holds AGAINST the man: a deed told him twice, or a grudge no larger than the deed that made it, is the same wrong, and a deed he approves lessens it by
    nothing. CONTROLS: a second wrong and a larger grudge each make it larger."""
    w = P.tiny_world()
    SeasonDriver(w)
    man = w.persons["p_mid"]
    man.pursuits = {"doctrine": 5}
    man.ledger, rows = [], list(man.stance)

    def size(kinds, felt=0.0):
        man.ledger = [Claim(f"c_{n}", "p_mid", "p_high", k, True, w.tick, "firsthand", 100, "own") for n, k in enumerate(kinds)]
        man.stance = rows + ([("p_high", -1.0, felt)] if felt else [])
        return wrong_size(man, "p_high", w.fixtures.sweep("scar_weight_shift", 0.0), w.tick)
    one = size(["record.forged"])
    assert one > 0 and size([APPROVED]) == 0.0, "fixture: a deed he condemns and one he approves"
    assert size(["record.forged"] * 2) == size(["record.forged", APPROVED]) == size(["record.forged"], one / 2) == one
    assert size(["record.forged", "plot.laid"]) > one and size(["record.forged"], 4.0) == size([], 4.0) == 4.0 > one


def test_a_vacant_seat_takes_no_oath():
    w = P.tiny_world()
    d = SeasonDriver(w)
    seats = {o: any(t.kind == "hold" and t.object == o and t.live for t in w.tenures) for o in w.offices}
    vacant = [o for o, held in seats.items() if not held]
    assert vacant and seats["off_duke"], f"control failed -- need a held and a vacant seat: {seats}"
    act = lambda seat, key: Act(id=key, actor="p_mid", verb="oblige", payload={"subject": seat})
    assert _fold(w, d, act(vacant[0], "ob_v")) == ["duty.no_seat"]
    assert _fold(w, d, act("off_duke", "ob_h")) == ["duty.taken"]


def test_a_drafted_covenant_joins_its_maker_to_no_war_and_no_creed():
    """A paper on a war or a faction's creed opens nobody's `commit` to it: the maker would be waging the war, or enrolled in the faction, by drafting. CONTROL: a plain cause, where he is bound."""
    changes = {"war": {"mood": WAR_MOOD}, "emerged creed": {"mood": FACTION_CREED["mood"], "predicate": FACTION_CREED["predicate"]}, "plain cause": {}}
    failures = []
    for what, changed in changes.items():
        w, d = _world()
        pid = _utter(w, d)
        w.propositions[pid] = dataclasses.replace(w.propositions[pid], **changed)
        made = _fold(w, d, _covenant(pid))
        bound = _live(w, DUKE, pid).count("commit")
        if made != ["covenant.offered"] or bound != (1 if what == "plain cause" else 0):
            failures.append((what, made, bound))
    assert not failures, failures
