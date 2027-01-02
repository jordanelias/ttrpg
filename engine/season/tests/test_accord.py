"""v17 ACCORD (S7): a treaty that counts as control (lane: the season loop's governance acts).

A faction's head accepts the holder of the realm's highest office and keeps their own lands: those territories are bound to that faction, and its armies there occupy nothing.
"""
from __future__ import annotations

import random
from dataclasses import replace

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.instruments import ALSO_KEY, INSTRUMENTS, tie_of
from ..data.matrix import Step, WriteClass
from ..data.rosters import HEAD_SEAT, faction_prop_id
from ..data.verbs import VERB_TABLE
from ..decision import choose as CH, options
from ..harness.act_render import Words
from ..harness.chronicle import telling
from ..harness.populated import build_realm
from ..loop.driver import SeasonDriver, mint_token
from ..epistemic import deed_touch
from ..queries import person_q, world_q as Q
from ..queries.person_q import terms_worth
from ..seam.contest import Resolution
from ..state.carriers import Act, Candidate, Claim, Person, Proposition, Tenure

from ._seat_at_success import war_at_will  # noqa: F401  (v19 WAR AND PEACE: the war is the question here, not the road to it)

pytestmark = [pytest.mark.notice_off, pytest.mark.usefixtures("war_at_will")]

CROWN, HAF = faction_prop_id("Valorsmark"), faction_prop_id("Hafenmark")


def _fold(w, d, act):
    w.step, w.frozen = Step.RESOLVE, False
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    return [e.kind for e in out]


def _accord(form="accord", acceptor_seat="Hafenmark", release=False, handed=True, maker="Valorsmark"):
    """The King drafts `form` to the Duchess, who commits to its terms. Another `maker` is a faction whose head holds the realm rung."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king = Q.hold_force(w, HEAD_SEAT[maker]).subject
    if maker != "Valorsmark":
        w.add_tenure(Tenure("t_realm", king, next(r for r, g in w.rungs.items() if g.kind == "realm"), "hold", 0))
    other = Q.hold_force(w, HEAD_SEAT[acceptor_seat]).subject
    for t in w.persons[king].tenures:
        if t.kind == "hold" and t.object == HEAD_SEAT[maker]:
            t.payload = {**(t.payload or {}), "remit_acts": tuple(dict.fromkeys((*t.granted_acts, "issue")))}
    w.propositions["prop_other"] = Proposition("prop_other", "OUGHT", king, "crowned", king, 0)
    about = faction_prop_id(maker) if form == "accord" else "prop_other"
    assert _fold(w, d, Act("a_cov", king, "covenant", via=HEAD_SEAT[maker], payload={"subject": about, "to": other, "form": form})) == ["covenant.offered"]
    terms = _terms(w)
    assert terms == (tie_of("accord", king, other) if form == "accord" else about)
    if handed:      # she is handed the paper (`give`'s two holds, by hand: the two need not stand together here)
        for t in w.persons[king].tenures:
            if t.kind == "hold" and t.object == "rec:a_cov":
                t.until = w.tick
        w.add_tenure(Tenure("t_paper", other, "rec:a_cov", "hold", since=w.tick))
    assert _fold(w, d, Act("a_yes", other, "commit", payload={"subject": terms})) == ["commitment.made"]
    if release:
        assert "commitment.ended" in _fold(w, d, Act("a_rel", other, "release", payload={"subject": terms}))
    return w


def _terms(w):
    return w.records["rec:a_cov"].subject_matter["terms"]


def _lands(w, faction):
    return sorted(t for t, g in w.rungs.items() if g.kind == "territory" and Q.holder_faction_of(w, t) == faction)


def test_an_accord_binds_the_acceptors_lands():
    w = _accord()
    assert _lands(w, HAF), "control failed -- the acceptor holds no territory"
    assert sorted(Q.bound_to(w, CROWN)) == _lands(w, HAF)
    assert Q.bound_to(w, HAF) == (), "the acceptor gained the accepted faction's lands"


def test_an_accord_is_drawn_for_the_kings_house_and_on_no_other_matter():
    """ED-FA-0144. Her yes to a war, or to something somebody said, would have bound her lands to him. She accepts him, in her own house as before. CONTROL: another form may be drawn on any of them."""
    w = build_realm(0)
    d = SeasonDriver(w)
    king, other = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Hafenmark"))
    w.propositions["prop_war"] = Proposition("prop_war", Q.WAR_MOOD, CROWN, "war", HAF, 0)
    draft = lambda form, on: _fold(w, d, Act(f"a_{form}_{on}", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": on, "to": other, "form": form}))
    w.propositions["prop_said"] = Proposition("prop_said", "HOLDS", king, "bond.refused", True, 0)
    for on in ("prop_war", "prop_said", CROWN):
        assert draft("accord", on) == (["covenant.offered"] if on == CROWN else ["covenant.refused"]) and draft("tribute", on) == ["covenant.offered"], on
    w = _accord()
    assert Q.faction_of(w, other) == HAF
    d, drawn = SeasonDriver(w), Act("a_again", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": _terms(w), "to": other, "form": "accord", ALSO_KEY: "case.opened"})
    assert _fold(w, d, drawn) == ["covenant.offered"] and w.records["rec:a_again"].subject_matter["terms"] == _terms(w), "sent again with the one more promise she asked for"
    for subject in (CROWN, _terms(w)):
        told = Words(w, telling(), {p.id: p.name for p in w.persons.values()}).act(Act("a_told", king, "covenant", payload={"subject": subject, "to": other, "form": "accord"}), "covenant.offered")
        assert told == "King Almud Almqvist offered the accord of Duchess Inge Baralta with King Almud Almqvist"
    # FORMS (v19): and what is offered at all -- only for a reason, one way drawn by appeal, whatever order the ways were listed in
    _a_paper_is_offered_only_for_a_reason_and_a_duel_to_the_death_only_where_the_challenger_hates()
    _the_way_of_a_thing_is_drawn_by_appeal_and_the_order_of_a_list_decides_nothing()


def test_land_an_accord_binds_counts_toward_the_ending():
    """R21, treaties count: with every other settled territory held under the Crown, the Duchess's accord ends the game after two quiet seasons, listed under the Crown.
    CONTROL: the accord released, or a treaty of another form, leaves her lands her own and ends nothing."""
    from .test_in27_endings import _settled_territories
    from ..data.rosters import FACTION_BY_PROP
    checked = 0
    for kw, ends in (({}, True), ({"release": True}, False), ({"form": "tribute"}, False)):
        w = _accord(**kw)
        for r in _settled_territories(w):
            holder = Q.governing_hold(w, r).subject
            if Q.faction_holding(w, holder) not in (CROWN, HAF):
                for t in w.persons[holder].tenures:
                    if t.kind == "commit" and t.live and t.object in FACTION_BY_PROP:
                        t.until = w.tick
                w.add_tenure(Tenure(f"t_sworn_{holder}", holder, CROWN, "commit", 0))
        w.tick = 1
        assert Q.endings_reached(w) == []
        near = next(n for n in Q.endings_near(w) if n.ending == "peninsular_sovereignty")
        assert [f for f, _ in near.places] == (["Valorsmark"] if ends else ["Hafenmark", "Valorsmark"]), (kw, near)
        w.tick = 2
        got = Q.endings_reached(w)
        assert [(e.ending, e.acts) for e in got] == ([("peninsular_sovereignty", ("a_cov", "a_yes"))] if ends else []), (kw, got)
        if ends:        # a second accord between the same two asks her word anew and binds nothing new: no control moved, and the count goes on
            king, duchess = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Hafenmark"))
            d = SeasonDriver(w)
            w.tick = 3
            assert _fold(w, d, Act("a_cov3", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": CROWN, "to": duchess, "form": "accord"})) == ["covenant.offered"]
            assert w.records["rec:a_cov3"].subject_matter["terms"] == _terms(w)
            assert _fold(w, d, Act("a_yes3", duchess, "commit", payload={"subject": _terms(w)})) == ["commitment.made"]
            assert [e.ending for e in Q.endings_reached(w)] == ["peninsular_sovereignty"], "a renewed word restarted the quiet count"
            # CONTROL: the same word given up and given anew, in one season, is two acts: her lands left the Crown and came back
            assert "commitment.ended" in _fold(w, d, Act("a_rel3", duchess, "release", payload={"subject": _terms(w)}))
            assert Q.bound_to(w, CROWN) == ()
            assert _fold(w, d, Act("a_yes4", duchess, "commit", payload={"subject": _terms(w)})) == ["commitment.made"]
            assert Q.bound_to(w, CROWN) and Q.endings_reached(w) == [], "control moved twice and the quiet count went on"
        checked += 1
    assert checked == 3


def test_the_first_accord_on_terms_already_sworn_to_moves_control():
    """The two had sworn to the terms years before, on an accord she never had in hand. The one she has binds her lands today, so the quiet count starts today. CONTROL: two quiet seasons on, it ends the game."""
    from .test_in27_endings import _settled_territories
    from ..data.rosters import FACTION_BY_PROP
    w = _accord(handed=False)
    for r in _settled_territories(w):
        holder = Q.governing_hold(w, r).subject
        if Q.faction_holding(w, holder) not in (CROWN, HAF):
            for t in w.persons[holder].tenures:
                if t.kind == "commit" and t.live and t.object in FACTION_BY_PROP:
                    t.until = w.tick
            w.add_tenure(Tenure(f"t_sworn_{holder}", holder, CROWN, "commit", 0))
    d = SeasonDriver(w)
    king, duchess = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Hafenmark"))
    w.tick = 5
    assert _fold(w, d, Act("a_acc", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": CROWN, "to": duchess, "form": "accord"})) == ["covenant.offered"]
    w.add_tenure(Tenure("t_paper_acc", duchess, "rec:a_acc", "hold", since=w.tick))
    assert Q.bound_to(w, CROWN) == (), "control failed -- the old word bound her"
    assert _fold(w, d, Act("a_yes_acc", duchess, "commit", payload={"subject": _terms(w)})) == ["commitment.made"]
    assert Q.bound_to(w, CROWN) and Q.endings_reached(w) == [], "the game ended the moment she accepted"
    w.tick += w.fixtures.get("era_quiet_seasons")
    assert [e.ending for e in Q.endings_reached(w)] == ["peninsular_sovereignty"]


def test_a_word_held_since_the_build_answers_no_paper_even_when_a_later_one_takes_its_place():
    """She held the terms when the world was built and an accord was drawn at that same tick: her old word is no answer to it, and answering it anew does not make it one."""
    w = _accord(form="tribute")
    d = SeasonDriver(w)
    king, duchess = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Hafenmark"))
    old = tie_of("accord", king, duchess)
    w.propositions[old] = Proposition(old, "HOLDS", king, "accord", duchess, 0)
    w.add_tenure(Tenure("t_built", duchess, old, "commit", 0))
    assert _fold(w, d, Act("a_old", king, "covenant", via=HEAD_SEAT["Valorsmark"], payload={"subject": CROWN, "to": duchess, "form": "accord"})) == ["covenant.offered"]
    w.add_tenure(Tenure("t_paper_old", duchess, "rec:a_old", "hold", since=w.tick))
    assert Q.bound_to(w, CROWN) == (), "control failed -- the old word answered"
    w.tick = 5
    assert _fold(w, d, Act("a_new", duchess, "commit", payload={"subject": old})) == ["commitment.made"]
    assert Q.bound_to(w, CROWN)
    new = next(t for t in w.persons[duchess].tenures if t.kind == "commit" and t.live and t.object == old)
    assert Q._word_since(w, new) == 5, "control passes when she answers, not when the world was built"


def test_an_accord_binds_land_and_no_seat():
    """The Church's head holds the realm and the King accepts their accord: his lands are bound, and he is no Church man, so the realm is no theocracy."""
    w = _accord(maker="Church of Solmund", acceptor_seat="Valorsmark")
    w.tick = 2
    church = faction_prop_id("Church of Solmund")
    assert sorted(Q.bound_to(w, church)) == _lands(w, CROWN) != [], "control: the accord is in force"
    assert "theocracy" not in [e.ending for e in Q.endings_reached(w)]


def test_an_army_on_bound_ground_is_there_by_leave():
    from .test_strife_flows import P
    from ..data.requires import Observation
    from ..state.carriers import Event
    for form, occupied in (("accord", False), ("tribute", True)):
        w = _accord(form=form)
        land = _lands(w, HAF)[0]
        at = Q.march_place(w, land)          # the town: an army marches on it, not on its land
        captain = Q.hold_force(w, HEAD_SEAT["Valorsmark"]).subject
        w.acts.append(Act(id="a_arr", actor=captain, verb="march", payload={"subject": at}))
        w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, at, "set", "Event", "exists")], ["a_arr"], w.tick))
        standing = any(t.kind == "occupation" and t.closed is None for t in Q.troubles(w))
        assert standing is occupied, (form, standing)
        for t in w.tenures:                          # he stands there: the licence reads the same way the trouble does
            if t.kind == "contain" and t.subject == captain and t.live:
                t.until = w.tick
        w.add_tenure(Tenure("t_stands", captain, at, "contain", since=w.tick))
        w.log.append(Event("e_at", "army.arrived", [], ["a_arr"], w.tick, observed=(Observation(captain, "at", at),)))
        assert Q.occupies(w, at, CROWN) is occupied, form
        if not occupied:                        # the word runs both ways, and ends in war
            theirs, mine = Q.march_place(w, _lands(w, CROWN)[0]), Q.hold_force(w, HEAD_SEAT["Hafenmark"]).subject
            for t in w.tenures:
                if t.kind == "contain" and t.subject == mine and t.live:
                    t.until = w.tick
            w.add_tenure(Tenure("t_guest", mine, theirs, "contain", since=w.tick))
            w.acts.append(Act(id="a_back", actor=mine, verb="march", payload={"subject": theirs}))
            w.log.append(Event("e_back", "army.arrived", [], ["a_back"], w.tick, observed=(Observation(mine, "at", theirs),)))
            assert not Q.occupies(w, theirs, HAF), "the acceptor is a guest on the maker's land too"
            _fold(w, SeasonDriver(w), Act("a_war", mine, "declare", payload={"subject": CROWN}, via=HEAD_SEAT["Hafenmark"]))
            assert Q.at_war(w, HAF, CROWN), "fixture: the war did not stand"
            assert Q.occupies(w, theirs, HAF), "two at war are no guests"
        if not occupied:                        # a town he came to there and that is later razed has no territory over it to look up
            town = at
            w.acts.append(Act(id="a_town", actor=captain, verb="march", payload={"subject": town}))
            w.log.append(Event("e_town", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_town"], w.tick))
            next(t for t in w.tenures if t.kind == "contain" and t.subject == town and t.live).until = w.tick
            del w.rungs[town]
            Q.troubles(w)
        if not occupied:                        # the land later passes to the guest's own faction: he had leave when he came, and never occupied it
            old = Q.hold_force(w, land)
            old.until = w.tick
            w.add_tenure(Tenure("t_ceded", captain, land, "hold", since=w.tick))
            w.log.append(Event("e_ced", "rung.ceded", [P.apparatus_receipt(w, t, "until", "Tenure", "until") for t in ("t_ceded", old.id)], ["a_arr"], w.tick))
            assert Q.holder_faction_of(w, land) == CROWN and not [t for t in Q.troubles(w) if t.kind == "occupation" and t.place == land]


@pytest.mark.parametrize("seat, offered", [("Valorsmark", True), ("Hafenmark", False)])
def test_the_accord_is_offered_by_the_highest_head_alone_for_their_house(seat, offered):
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
    assert "homage" in got(faction_prop_id(seat), nobody), "control failed -- the seat is offered no covenant form at all"
    assert "homage" not in got("prop_x", nobody), "homage was offered on a matter that is not the maker's house"
    assert "homage" not in got(faction_prop_id(seat), "cohort_x"), "homage was offered to a company"
    mine = faction_prop_id(seat)
    assert ("accord" in got(mine, head)) is offered
    assert "accord" not in got(mine, nobody), "an accord was offered to a man who heads no faction he knows of"
    assert "accord" not in got("prop_x", head), "an accord was offered on a matter that is not the maker's house"


def test_each_head_is_asked_for_an_accord_once(monkeypatch):
    """ED-FA-0144. CONTROL: another head, not yet asked, still is."""
    w = build_realm(0)
    SeasonDriver(w)
    me, *heads = (Q.hold_force(w, HEAD_SEAT[f]).subject for f in ("Valorsmark", "Varfell", "Hafenmark"))
    monkeypatch.setattr(options, "offers_made", lambda p: frozenset({("accord", tie_of("accord", me, heads[0]), heads[0])}))
    bags = [{"subject": CROWN, "to": to} for to in heads]
    assert [b["to"] for b in options._form_fan(w.persons[me], VERB_TABLE["covenant"], bags, HEAD_SEAT["Valorsmark"]) if b["form"] == "accord"] == heads[1:]


def test_an_accord_read_by_post_binds_as_one_handed_does():
    """v19 DELIVERED. The paper stays with the King; what she read of it is planted as the post deposits it. CONTROL: below, with nothing read, her word binds nothing."""
    from .test_in10_record_operands import _hold_document
    w = _accord(handed=False)
    duchess = Q.hold_force(w, HEAD_SEAT["Hafenmark"]).subject
    assert Q.bound_to(w, CROWN) == ()
    _hold_document(w, w.persons[duchess], "dispensation", w.records["rec:a_cov"].subject_matter, rec_id="rec:a_cov", held=False)
    assert sorted(Q.bound_to(w, CROWN)) == _lands(w, HAF)


def test_a_word_given_on_the_terms_binds_nothing_to_one_never_handed_the_accord():
    """The commitment is to the terms, which another paper can share: the accord asks that the acceptor has had this one, in hand or by post."""
    assert Q.bound_to(_accord(handed=False), CROWN) == ()


@pytest.mark.parametrize("ground, holder", [("fac_hafenmark", "Varfell"), ("fac_varfell", "Hafenmark")])
def test_the_leave_covers_the_acceptors_territories_and_only_what_they_hold_there(ground, holder):
    """A third faction's town on the acceptor's land is not covered, nor is the acceptor's own town on another faction's land: the accord binds the territories."""
    from .test_strife_flows import P
    from ..state.carriers import Event
    w = _accord()
    land = _lands(w, ground)[0]
    town = next(r for r, g in w.rungs.items() if g.kind == "settlement" and land in Q.ancestry(w, r))
    owner = Q.hold_force(w, HEAD_SEAT[holder]).subject
    w.add_tenure(Tenure("t_town", owner, town, "hold", since=w.tick))
    w.acts.append(Act(id="a_arr", actor=Q.hold_force(w, HEAD_SEAT["Valorsmark"]).subject, verb="march", payload={"subject": town}))
    w.log.append(Event("e_arr", "army.arrived", [P.apparatus_receipt(w, town, "set", "Event", "exists")], ["a_arr"], w.tick))
    assert any(t.kind == "occupation" and t.closed is None for t in Q.troubles(w)), "an army there read as there by leave"


def _a_paper_is_offered_only_for_a_reason_and_a_duel_to_the_death_only_where_the_challenger_hates():
    """FORMS (v19): a tribute and a ward are never offered, no decree is blank, and over no serious wrong a duel is fought only until one yields (ED-SC-0106)."""
    w = build_realm(0)
    SeasonDriver(w)
    office = HEAD_SEAT["Valorsmark"]
    me = w.persons[Q.hold_force(w, office).subject]
    for t in me.tenures:
        if t.kind == "hold" and t.object == office:
            t.payload = {**(t.payload or {}), "remit_acts": tuple(dict.fromkeys((*t.granted_acts, "issue")))}
    got = lambda verb, on="prop_x": {b.get("form") for b in options._form_fan(me, VERB_TABLE[verb], [{"subject": on, "to": "p_nobody"}], office)}
    assert got("covenant", CROWN) and not (got("covenant", CROWN) | got("covenant")) & {"tribute", "tribute", "capitulation", "wardship", "peace", "peace_letter"}
    officer = Q.hold_force(w, "off_lord_steward").subject
    assert {b.get("form") for b in options._form_fan(me, VERB_TABLE["issue"], [{"subject": "prop_x", "to": officer}], office)} == {"commission"}, "a commission to an officer of his own"
    assert got("issue") == set(), "an order naming nothing it gives was offered"          # a commission goes to an officer, and freedom from levies answers a petition (ED-FA-0144)
    bags = [{"subject": "p_nobody", "stakes": term} for term in ("yield", "blood", "death")]
    assert [b["stakes"] for b in options._form_fan(me, VERB_TABLE["challenge"], bags, fx=w.fixtures)] == ["yield"]


def _the_way_of_a_thing_is_drawn_by_appeal_and_the_order_of_a_list_decides_nothing():
    me, fx = Person("p_a"), DEFAULT_FIXTURES
    ways = [Candidate("covenant", "prop_x", {"to": "p_b", "form": f}) for f in ("homage", "tribute")]
    appeal = {"homage": 0.10, "tribute": 0.08}
    led = {"homage": 0, "tribute": 0}
    for seed in range(200):
        draw = lambda pid, purpose, seed=seed: random.Random(f"{seed}:{pid}:{purpose}")
        heads = [CH.lead_with_drawn_ways(order, lambda c: appeal[c.operands["form"]], me, fx, draw)[0].operands["form"] for order in (ways, ways[::-1])]
        assert heads[0] == heads[1], "the order of the list decided which way led"
        led[heads[0]] += 1
    assert led["homage"] > led["tribute"] > 20, f"the better way must lead more often and the other still sometimes: {led}"


def test_a_promise_costs_what_it_commits_the_giver_to():
    """ED-FA-0144. Accepting somebody binds one's land to their house, so the same duchess reads the same paper as dearer from the King, whose house would have the throne hers would, than from one of no house; and it is
    land made over from anybody, each territory of it: a head left with little gives up little. CONTROL: homage, which asks a gift and binds no land, is worth the same to her from either."""
    w = build_realm(0)
    king, duchess = (Q.hold_force(w, HEAD_SEAT[h]).subject for h in ("Valorsmark", "Hafenmark"))
    nobody = next(p.id for p in w.persons.values() if not p.is_cohort and not any(p.id in person_q._sat(w.persons[duchess], s) for s in w.offices))

    def worth(form, maker):
        return terms_worth(w.persons[duchess], {"form": form}, None, maker, w.fixtures)
    assert worth("accord", king) == worth("accord", nobody) - w.fixtures.get("ambition_steps")
    assert worth("homage", king) == worth("homage", nobody)
    before, mine = worth("accord", king), [t for t in w.persons[duchess].tenures if t.kind == "hold" and t.live and t.object.startswith("terr_")]
    assert len(mine) == 6
    mine[0].until = w.tick          # she has lost one territory, and has that much less to give up
    w.discard_caches()
    assert worth("accord", king) == before + person_q.OWN_WORTH["charge"]
    lady = w.persons[duchess]          # somebody of her own house holds it, as she has heard: a yes would bind it too. CONTROL: one of his house does
    for house, more in ((CROWN, 0), (HAF, person_q.OWN_WORTH["charge"])):
        said = [Claim(f"c_{house}_h", duchess, mine[0].object, person_q.HELD_BY_PREDICATE, f"p_of_{house}", w.tick, "told_by", 60, "own"), Claim(f"c_{house}_f", duchess, f"p_of_{house}", "commitment.made", True, w.tick, "told_by", 60, "own"),
                Claim(f"c_{house}_w", duchess, house, "commitment.made", True, w.tick, "told_by", 60, "own")]
        lady.ledger += said
        w.discard_caches()
        assert person_q.faction_named(lady.ledger, f"p_of_{house}") == house, "setup"
        assert worth("accord", king) == before + person_q.OWN_WORTH["charge"] - more, house
        lady.ledger = lady.ledger[:-len(said)]


def _let_go(w, d, who, day):
    w.step, w.frozen = Step.RESOLVE, False
    act = Act(f"a_rel_{who}", who, "release", payload={"subject": _terms(w)}, day=day)
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution("Success", {}))
    w.log.extend(out)
    e = next(e for e in out if e.kind == "commitment.ended")
    return lambda: deed_touch(w, e, act, who)


@pytest.mark.parametrize("leaver", ["acceptor", "maker"])
def test_letting_an_agreement_go_wrongs_the_one_it_was_made_with(leaver):
    """ED-FA-0144. Whichever side goes back on it, the other holds a broken promise against them, though both have left by the time it is told. CONTROL: once one side has left, nobody is wronged by the other leaving too."""
    w = _accord()
    d = SeasonDriver(w)
    king, duchess = (Q.hold_force(w, HEAD_SEAT[h]).subject for h in ("Valorsmark", "Hafenmark"))
    goes, stays = (duchess, king) if leaver == "acceptor" else (king, duchess)
    first, second = _let_go(w, d, goes, 2), _let_go(w, d, stays, 3)
    assert first()[:2] == (goes, stays)
    assert second() is None


@pytest.mark.parametrize("never", ["the term has run", "it was refused", "it never reached her"])
def test_what_no_longer_binds_or_never_did_is_no_broken_promise(monkeypatch, never):
    """ED-FA-0144. CONTROL: the test above, where the same letting go is one."""
    monkeypatch.setitem(INSTRUMENTS, "tribute", replace(INSTRUMENTS["tribute"], term=4))
    w = _accord(form="tribute" if never == "the term has run" else "accord", handed=never != "it never reached her")
    d = SeasonDriver(w)
    duchess = Q.hold_force(w, HEAD_SEAT["Hafenmark"]).subject
    if never == "the term has run":
        w.tick += 4
    if never == "it was refused":
        w.persons[duchess].ledger.append(Claim("c_no", duchess, "rec:a_cov", "terms.declined", True, w.tick, "firsthand", 100, "own", doer=duchess))
    assert _let_go(w, d, duchess, 2)() is None


def test_land_is_given_away_for_no_reason_but_an_occasion_and_not_tried_again_without_leave():
    """ED-FA-0144. Being fond of a land was a reason to give it away. It costs a town now, less what is felt for whoever gets it and never less than nothing; and a duchess told she has no leave of Parliament's to give a land is not
    offered it again until she has. CONTROLS: a paper given to the same friend is worth what she feels for them; and another land of hers, not refused, is still offered."""
    from ..data.rosters import SEEN_PREDICATE, THEIRS_WORTH
    from ..epistemic import Seen
    from .test_sc_consent import _count
    from ..decision.options import opening_set
    from ..decision import assemble
    from ..decision.questions import aggregate_questions
    w = build_realm(0)
    king, duchess = (Q.hold_force(w, HEAD_SEAT[h]).subject for h in ("Valorsmark", "Hafenmark"))
    lady = w.persons[duchess]
    land, other = sorted(t.object for t in lady.tenures if t.kind == "hold" and t.live and t.object.startswith("terr_"))[:2]
    worth = lambda what, to: CH._stance_arm(lady, Candidate("give", what, {"subject": what, "to": to}), w.fixtures, None)
    assert worth(land, king) == person_q.regard(lady, king, w.fixtures) - THEIRS_WORTH["town"] < 0
    lady.stance.append((king, 9.0, 9.0))
    w.discard_caches()
    assert worth(land, king) == 0.0
    lady.ledger += [Claim(f"c_saw_{x}", duchess, x, "men.levied", True, w.tick, "firsthand", 100, "own") for x in (land, other)]
    lady.ledger.append(Claim("c_here", duchess, king, SEEN_PREDICATE, Seen(stratum="social", who=king), w.tick, "firsthand", 100, "own"))          # he is there to take it
    w.discard_caches()

    def offered():
        q = replace(aggregate_questions(list(Q.questions_for(w, lady)), "first"), referents=(land, other))
        return {c.subject for c in opening_set(lady, assemble(lady, q, 12), q, w.fixtures) if c.verb == "give"}
    assert {land, other} <= offered(), "setup"
    lady.ledger.append(Claim("c_no", duchess, land, "give.unlicensed", True, w.tick, "firsthand", 100, "own", doer=duchess))
    w.discard_caches()
    assert land not in offered() and other in offered()
    _count(w, land, holder=duchess, via=HEAD_SEAT["Valorsmark"])          # Parliament gives it
    w.discard_caches()
    assert {land, other} <= offered()
