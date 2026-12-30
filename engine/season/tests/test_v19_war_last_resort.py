"""v19 WAR AND PEACE (Jordan, 2026-12-30: "yes, build war as a last resort"): a head goes to war for something they can name, after asking for it and being left a season without it, and, between
powers of the realm, after the King was asked too; and a peace between the two heads ends it for both. Every test folds real acts on the built realm, and none runs a season."""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.rosters import HEAD_SEAT
from ..loop.driver import SeasonDriver
from ..queries import world_q as Q
from ..state.carriers import Act, Tenure
from ._before_walls import before_the_walls  # noqa: F401  (workplan v19 TOWN WALLS; its reason is in its module)
from .test_cp_t09_declare import _fold
from .test_cr91_claim_to_territory import CROWN, DUCHESS, DUCHY_SEAT, HAF, OTHER, TOWN, VAR, _seized
from .test_in10_record_operands import _formed

KING, DUKE = "p_npc_020", "p_npc_052"
SEATS = {CROWN: HEAD_SEAT["Valorsmark"], HAF: DUCHY_SEAT, VAR: HEAD_SEAT["Varfell"]}


def _declare(w, who, own, target, n=0):
    out = _fold(w, SeasonDriver(w), Act(f"a_{own}_{target}_{w.tick}_{n}", who, "declare", payload={"subject": target}, via=SEATS[own]))
    return [e.kind for e in out]


def _hates(w, who, whom):
    w.persons[who].stance = [*(w.persons[who].stance or []), (whom, -1.0, 6)]


def _wars(w):
    return [p for p in w.propositions.values() if p.mood == Q.WAR_MOOD]


def test_nobody_goes_to_war_at_the_start_for_a_dislike_alone():
    """The Duke bears the Duchess a grudge from the start: it is no reason. Made serious, it finds one in a town on the border, and what he may do about it is ask."""
    w = build_realm(0)
    for who, own in ((KING, CROWN), (DUKE, VAR), (DUCHESS, HAF)):
        assert Q.quarrels(w, w.persons[who]) == ((), (), ()), who
        assert not [c for q in Q.questions_for(w, w.persons[who]) for c in _formed(w, who, q) if c.verb == "declare"], who
    assert _declare(w, DUKE, VAR, HAF) == ["declare.refused"] and not _wars(w)
    _hates(w, DUKE, DUCHESS)
    assert Q.quarrels(w, w.persons[DUKE])[0] == (HAF,) and Q.holder_faction_of(w, Q.war_aim(w, w.persons[DUKE], VAR, HAF)) == HAF
    assert Q.war_stage(w, w.persons[DUKE], VAR, HAF) == Q.WAR_ASK


def test_a_war_comes_after_a_demand_and_the_king_and_a_season_of_neither_answering():
    w = build_realm(0)
    duke = w.persons[DUKE]
    _hates(w, DUKE, DUCHESS)
    assert _declare(w, DUKE, VAR, HAF) == ["demand.made"] and not _wars(w), "the first word is a demand, never a war"
    demand = Q.demand_standing(w, VAR, HAF)
    assert demand.value in w.rungs and _declare(w, DUKE, VAR, HAF, 1) == ["declare.refused"]
    asks = {(c.subject, c.operands.get("to")) for q in Q.questions_for(w, duke) for c in _formed(w, DUKE, q) if c.verb == "petition" and c.subject == demand.id}
    assert asks == {(demand.id, KING)}, "the demand is not laid before the King"
    w.tick += 1
    assert _declare(w, DUKE, VAR, HAF) == ["declare.refused"], "a war was declared and the King never asked"
    home = Q.place_of(w, DUKE)
    assert [e.kind for e in _fold(w, SeasonDriver(w), Act("a_plea", DUKE, "petition", payload={"subject": demand.id, "to": KING, "from": home}))] == ["petition.filed"]
    assert _declare(w, DUKE, VAR, HAF, 1) == ["declare.refused"], "the King was given no season to answer"
    w.tick += 1
    assert _declare(w, DUKE, VAR, HAF) == ["war.declared"]
    (war,) = _wars(w)
    assert (war.subject, war.value, war.scope) == (VAR, HAF, demand.value) and Q.at_war(w, VAR, HAF)
    assert Q.war_fields(w, duke) == (demand.value,), "a war for one town marched on others"


@pytest.mark.usefixtures("before_the_walls")
def test_a_house_whose_town_was_taken_needs_ask_nobody_until_it_makes_peace():
    """ED-SE-0114: the Crown has taken two Hafenmark towns. Title is still the Duchess's house's, so she may declare at once; and once she has made peace, she asks first like anyone."""
    w = _seized()
    assert _declare(w, DUCHESS, HAF, CROWN) == ["war.declared"]
    (war,) = _wars(w)
    assert war.scope in (TOWN, OTHER) and Q.war_fields(w, w.persons[DUCHESS]) == (war.scope,)
    _peace(w, war.id, DUCHESS, KING, HAF)
    assert not Q.at_war(w, HAF, CROWN)
    assert Q.war_stage(w, w.persons[DUCHESS], HAF, CROWN) == Q.WAR_ASK


def _peace(w, war, maker, to, own, form="peace"):
    """`maker` draws up a peace for `to`, who holds it and accepts. Returns the kinds of the offer and of the answer."""
    d = SeasonDriver(w)
    for n in range(20):          # a covenant is drawn: the first whose draw lands
        offered = [e.kind for e in _fold(w, d, Act(f"a_peace_{to}_{n}", maker, "covenant", payload={"subject": war, "to": to, "form": form}, via=SEATS[own]))]
        if offered != ["covenant.failed"]:
            break
    if offered != ["covenant.offered"]:
        return offered, None
    w.add_tenure(Tenure(f"t_paper_{w.tick}", to, f"rec:a_peace_{to}_{n}", "hold", since=w.tick))
    return offered, [e.kind for e in _fold(w, d, Act("a_accept", to, "commit", payload={"subject": war}))]


@pytest.mark.usefixtures("before_the_walls")
def test_either_heads_peace_ends_the_war_for_both_and_nobody_elses_does():
    """The King never pledged himself to the war declared on him. Whoever offers, the other's acceptance ends it. CONTROLS: a peace to a head's own officer, or to one who heads nothing."""
    for maker, to, own in ((DUCHESS, KING, HAF), (KING, DUCHESS, CROWN)):
        w = _seized()
        _declare(w, DUCHESS, HAF, CROWN)
        (war,) = _wars(w)
        assert [t.kind for t in Q.troubles(w) if t.kind == "civil_war" and t.closed is None] == ["civil_war"]
        assert _peace(w, war.id, maker, "p_npc_033", own)[0] == ["covenant.refused"] and Q.at_war(w, HAF, CROWN)
        assert _peace(w, war.id, maker, to, own) == (["covenant.offered"], ["peace.accepted"]), maker
        assert not Q.at_war(w, HAF, CROWN) and not [t for t in Q.troubles(w) if t.kind == "civil_war" and t.closed is None], maker


def test_a_war_whose_aim_is_had_marches_nowhere_and_asks_for_its_end():
    w = build_realm(0)
    duke = w.persons[DUKE]
    _hates(w, DUKE, DUCHESS)
    _declare(w, DUKE, VAR, HAF)
    demand = Q.demand_standing(w, VAR, HAF)
    _fold(w, SeasonDriver(w), Act("a_plea", DUKE, "petition", payload={"subject": demand.id, "to": KING, "from": Q.place_of(w, DUKE)}))
    w.tick += 1
    assert _declare(w, DUKE, VAR, HAF) == ["war.declared"]
    (war,) = _wars(w)
    assert Q.quarrels(w, duke)[2] == () and Q.war_fields(w, duke) == (demand.value,), "control: the town is still to be had"
    w.add_tenure(Tenure("t_won", DUKE, demand.value, "hold", since=w.tick))
    assert Q.holder_faction_of(w, demand.value) == VAR
    assert Q.war_fields(w, duke) == () and Q.quarrels(w, duke)[2] == (war.id,) == Q.quarrels(w, w.persons[DUCHESS])[2]
