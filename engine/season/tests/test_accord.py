"""v17 ACCORD (S7): a treaty that counts as control (lane: the season loop's governance acts).

A faction's head accepts the holder of the realm's highest office and keeps their own lands: those territories are bound to that faction, and its armies there occupy nothing.
"""
from __future__ import annotations

import pytest

from ..data.matrix import Step, WriteClass
from ..data.rosters import HEAD_SEAT, faction_prop_id
from ..data.verbs import VERB_TABLE
from ..decision import options
from ..harness.populated import build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q as Q
from ..seam.contest import Resolution
from ..state.carriers import Act, Proposition, Tenure

pytestmark = pytest.mark.notice_off

CROWN, HAF = faction_prop_id("Valorsmark"), faction_prop_id("Hafenmark")


def _fold(w, d, act):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _accord(form="accord", acceptor_seat="Hafenmark", release=False, handed=True):
    """The King drafts `form` to the Duchess, who commits to its terms."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = Q.hold_force(w, HEAD_SEAT["Valorsmark"]).subject
    other = Q.hold_force(w, HEAD_SEAT[acceptor_seat]).subject
    for t in w.persons[king].tenures:
        if t.kind == "hold" and t.object == HEAD_SEAT["Valorsmark"]:
            t.payload = {**(t.payload or {}), "remit_acts": tuple(dict.fromkeys((*t.granted_acts, "issue")))}
    terms = "prop_accord"
    w.propositions[terms] = Proposition(terms, "OUGHT", king, "crowned", king, 0)
    assert _fold(w, d, Act("a_cov", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": terms, "to": other, "form": form})) == ["covenant.offered"]
    if handed:      # she is handed the paper (`give`'s two holds, by hand: the two need not stand together here)
        for t in w.persons[king].tenures:
            if t.kind == "hold" and t.object == "rec:a_cov":
                t.until = w.tick
        w.add_tenure(Tenure("t_paper", other, "rec:a_cov", "hold", since=w.tick))
    assert _fold(w, d, Act("a_yes", other, "commit", payload={"subject": terms})) == ["commitment.made"]
    if release:
        assert "commitment.ended" in _fold(w, d, Act("a_rel", other, "release", payload={"subject": terms}))
    return w


def _lands(w, faction):
    return sorted(t for t, g in w.rungs.items() if g.kind == "territory" and Q.holder_faction_of(w, t) == faction)


def test_an_accord_binds_the_acceptors_lands():
    w = _accord()
    assert _lands(w, HAF), "control failed -- the acceptor holds no territory"
    assert sorted(Q.bound_to(w, CROWN)) == _lands(w, HAF)
    assert Q.bound_to(w, HAF) == (), "the acceptor gained the accepted faction's lands"


def test_no_accord_is_drawn_on_a_war_or_a_creed():
    """Joining the war against the King, or his own faction, would read as accepting him: both would hold a live `commit` to its terms. CONTROL: another form may be drawn on either."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, other = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Hafenmark"))
    w.propositions["prop_war"] = Proposition("prop_war", Q.WAR_MOOD, CROWN, "war", HAF, 0)
    draft = lambda form, on: _fold(w, d, Act(f"a_{form}_{on}", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": on, "to": other, "form": form}))
    for on in ("prop_war", CROWN):
        assert draft("accord", on) == ["covenant.refused"] and draft("tribute", on) == ["covenant.offered"], on


def test_a_released_accord_binds_nothing():
    assert Q.bound_to(_accord(release=True), CROWN) == ()


def test_no_other_form_binds():
    assert Q.bound_to(_accord(form="tribute"), CROWN) == ()


def test_an_army_on_bound_ground_is_there_by_leave():
    from .test_strife_flows import P
    from ..state.carriers import Event
    for form, occupied in (("accord", False), ("tribute", True)):
        w = _accord(form=form)
        land = _lands(w, HAF)[0]
        captain = Q.hold_force(w, HEAD_SEAT["Valorsmark"]).subject
        w.acts.append(Act(id="a_arr", actor=captain, verb="march", payload={"subject": land}))
        w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, land, "set", "Event", "exists")], ["a_arr"], w.tick))
        standing = any(t.kind == "occupation" and t.closed is None for t in Q.troubles(w))
        assert standing is occupied, (form, standing)


@pytest.mark.parametrize("seat, offered", [("Valorsmark", True), ("Hafenmark", False)])
def test_the_accord_is_offered_to_the_highest_head_alone(seat, offered):
    """Unfiltered, the form would be fanned on every covenant of every seat that may issue."""
    w = build_realm(0)
    SeasonDriver(w)
    office = HEAD_SEAT[seat]
    me = w.persons[Q.hold_force(w, office).subject]
    for t in me.tenures:
        if t.kind == "hold" and t.object == office:
            t.payload = {**(t.payload or {}), "remit_acts": tuple(dict.fromkeys((*t.granted_acts, "issue")))}
    head, nobody = Q.hold_force(w, HEAD_SEAT["Varfell"]).subject, "p_nobody"
    got = lambda subject, to: {b.get("form") for b in options._form_fan(me, VERB_TABLE["covenant"], [{"subject": subject, "to": to}], office)}
    assert "tribute" in got("prop_x", head), "control failed -- the seat is offered no covenant form at all"
    assert ("accord" in got("prop_x", head)) is offered
    assert "accord" not in got("prop_x", nobody), "an accord was offered to a man who heads no faction he knows of"
    assert "accord" not in got(CROWN, head), "an accord was offered on a faction's own creed"


def test_a_word_given_on_the_terms_binds_nothing_to_one_never_handed_the_accord():
    """The commitment is to the terms, which another paper can share: the accord asks that the acceptor has had this one in hand."""
    assert Q.bound_to(_accord(handed=False), CROWN) == ()


def test_the_leave_does_not_cover_a_town_a_third_faction_holds():
    from .test_strife_flows import P
    from ..state.carriers import Event
    w = _accord()
    land = _lands(w, HAF)[0]
    town = next(r for r, g in w.rungs.items() if g.kind == "settlement" and land in Q.ancestry(w, r))
    third = Q.hold_force(w, HEAD_SEAT["Varfell"]).subject
    w.add_tenure(Tenure("t_town", third, town, "hold", since=w.tick))
    w.acts.append(Act(id="a_arr", actor=Q.hold_force(w, HEAD_SEAT["Valorsmark"]).subject, verb="march", payload={"subject": town}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_arr"], w.tick))
    assert any(t.kind == "occupation" and t.closed is None for t in Q.troubles(w)), "an army on a third faction's town read as there by leave"
