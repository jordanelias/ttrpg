"""ED-IN-0606: WHO IS A PERSON'S OWN, WHAT AN ACT DOES TO THEM, AND WHAT A DEED DONE TO THEM COSTS ITS DOER. On `build_realm(0)`'s own people, through the real scorer. Lane: the season loop."""
import copy
from dataclasses import replace

import pytest

from engine.season.boot.realm import build_realm
from engine.season.decision import choose as CH
from engine.season.queries import person_q as PQ
from engine.season.state.carriers import Candidate, Claim, Question


@pytest.fixture(scope="module")
def realm():
    w = build_realm(0)
    return w, {p.name: p for p in w.persons.values()}


def _stance(w, p, verb, subject):
    return CH.stance_term(p, Candidate(verb, subject), w.fixtures)


def _saw(p, *deeds):
    q = copy.copy(p)
    q.ledger = [*p.ledger, *(Claim(f"c_saw{i}", p.id, doer, kind, True, 0, "firsthand", 100, "own", touched=touched) for i, (doer, kind, touched) in enumerate(deeds))]
    return q


def test_a_mother_does_not_plot_against_her_son_as_against_a_stranger(realm):
    w, by = realm
    queen, son, stranger = by["Lenneth Almqvist"], by["Torben Almqvist"].id, by["Dalla Virke"].id
    assert _stance(w, queen, "conspire", son) < _stance(w, queen, "conspire", stranger) == 0.0
    assert _stance(w, queen, "lie", son) == 0.0          # and love is no reason to lie about him


def test_a_written_liking_is_not_added_to_kinship_and_a_written_dislike_is_set_against_it(realm):
    w, by = realm
    queen, son = by["Lenneth Almqvist"], by["Torben Almqvist"].id
    felt = {}
    for liking in (0, 2, -3):
        q = copy.copy(queen)
        q.stance = [(son, 1 if liking > 0 else -1, abs(liking))]
        felt[liking] = PQ.regard(q, son, w.fixtures)
    assert (felt[0], felt[2], felt[-3]) == (5.0, 5.0, 2.0)


def test_a_person_spares_their_own_town_and_feeds_it_first(realm):
    w, by = realm
    kolbrun = by["Kolbrun Thale"]
    home, other = "set_s_014", "set_s_036"
    assert _stance(w, kolbrun, "requisition", home) < _stance(w, kolbrun, "requisition", other) == 0.0
    assert _stance(w, kolbrun, "transfer", home) > _stance(w, kolbrun, "transfer", other) == 0.0
    assert PQ.own_by(kolbrun, "cohort_" + home)[0] == "home"          # its people as well


def test_war_on_ones_own_town_is_shunned_unless_it_saves_the_town_and_surrender_gives_it_away(realm):
    w, by = realm
    duchess, duke, town = by["Inge Baralta"], by["Magnus Vaynard"].id, "set_s_023"
    officer = next(x for x in PQ.officers_named(duchess, PQ._houses(duchess)) if x != duchess.id)
    for verb in ("march", "seize_place"):
        assert _stance(w, duchess, verb, town) < _stance(w, duchess, verb, "set_s_031") == 0.0
        assert _stance(w, _saw(duchess, (duke, "siege.pressed", town)), verb, town) > 0          # to march on a town another power besieges is to relieve it
        assert _stance(w, _saw(duchess, (officer, "siege.pressed", town)), verb, town) < 0
    assert _stance(w, _saw(duchess, (duke, "siege.pressed", town)), "surrender", town) < 0
    assert _stance(w, _saw(duchess, (duke, "siege.pressed", "terr_T17")), "march", town) > 0          # laid on the land they hold the town by, and named so
    assert _stance(w, _saw(duchess, (duke, "siege.pressed", "terr_T10")), "march", town) < 0          # another land of theirs is not this town
    long_ago = _saw(duchess, (duke, "siege.pressed", town))
    long_ago.ledger.append(Claim("c_late", duchess.id, duke, "duel.fought", True, w.fixtures.get("estimate_window_seasons"), "firsthand", 100, "own"))
    assert _stance(w, long_ago, "march", town) < 0          # a siege out of memory's window calls nobody to its relief


def test_a_town_of_ones_own_that_was_taken_is_marched_on_to_win_it_back(realm):
    w, by = realm
    kolbrun, duke, home = by["Kolbrun Thale"], by["Magnus Vaynard"].id, "set_s_014"
    told = copy.copy(kolbrun)
    told.ledger = [*kolbrun.ledger, Claim("c_fell", kolbrun.id, home, "town.taken", duke, 0, "firsthand", 100, "own")]
    assert _stance(w, told, "march", home) > 0 > _stance(w, kolbrun, "march", home)


def test_love_of_ones_town_is_a_weight_and_no_bar_to_marching_on_it(realm):
    """With a war to march in there, a person marches on their own town less readily than on another, and still more readily than they do nothing."""
    w, by = realm
    kolbrun, fx = by["Kolbrun Thale"], w.fixtures

    def score(town):
        q = Question("q:war", "need", (town,), town, classes=((town, "Field"),), occasions=((town, "field"),))
        return CH.score_total(CH.score_terms(kolbrun, Candidate("march", town, {}), fx, CH.deliberation_memo(kolbrun, fx), None, q))
    assert 0 < score("set_s_014") < score("set_s_036")


def test_that_one_governs_a_place_is_no_reason_to_settle_there(realm):
    """The Duchess's own seat and a town she has no part in draw her alike; the control: what is done to her seat otherwise reads that it is hers."""
    w, by = realm
    duchess = by["Inge Baralta"]
    assert _stance(w, duchess, "migrate", "set_s_023") == _stance(w, duchess, "migrate", "set_s_031")
    assert PQ.own_worth(duchess, "set_s_023") > PQ.own_worth(duchess, "set_s_031") == 0


def test_a_town_under_a_land_one_holds_is_in_ones_charge(realm):
    w, by = realm
    assert PQ.own_by(by["Inge Baralta"], "set_s_023") == ("charge", 2.0)
    assert PQ.own_by(by["Magnus Vaynard"], "set_s_023") == ("", 0.0)
    assert PQ.own_by(by["Almud Almqvist"], "set_s_023") == ("charge", 2.0)          # by the title: the King's seat governs the realm
    clerk = next(p for p in w.persons.values() if any(t.live and t.object == "off_legal_advisor_hm" for t in p.tenures))
    assert all(t.places == () for t in clerk.tenures if t.object == "off_legal_advisor_hm")          # a post that only sits in a place governs none of it


def test_a_wrong_done_to_ones_own_costs_its_doer_and_twenty_orders_cost_what_one_does(realm):
    w, by = realm
    queen, king, son, stranger = by["Lenneth Almqvist"], by["Almud Almqvist"].id, by["Torben Almqvist"].id, by["Dalla Virke"].id
    fx, before = w.fixtures, PQ.regard(by["Lenneth Almqvist"], by["Almud Almqvist"].id, w.fixtures)
    assert PQ.regard(_saw(queen, (king, "tenure.revoked", son)), king, fx) < 0 < before
    assert PQ.regard(_saw(queen, (king, "tenure.revoked", stranger)), king, fx) > 0
    order = (king, "dispensation.issued", None)
    assert PQ.regard(_saw(queen, *[order] * 20), king, fx) == PQ.regard(_saw(queen, order), king, fx)


def test_a_death_ends_the_tie_and_is_still_mourned_when_the_news_comes_late(realm):
    """The dead leave no live edge behind them (`World.remove_person`), and word of a killing may come seasons after it."""
    w, by = realm
    queen, king, son = by["Lenneth Almqvist"], by["Almud Almqvist"].id, by["Torben Almqvist"].id

    def feels(kind, heard, *, since=0, until=None):
        q = _saw(queen, (king, kind, son))
        q.ledger[-1] = replace(q.ledger[-1], when=heard)
        q.tenures = [replace(t, since=since, until=until) if t.object == son else t for t in queen.tenures]
        return PQ.regard(q, king, w.fixtures)
    assert feels("rung.razed", 3, until=0) < -5                  # an ending: the tie it closed counts however late it is heard
    assert feels("tenure.revoked", 3, until=0) > 0               # a post stripped after the tie was given up is no wrong to one's own
    assert feels("tenure.revoked", 0, since=2) > 0               # nor one stripped before there was a tie


def test_only_the_one_a_deed_was_done_to_is_harmed_and_only_its_doer_blamed(realm):
    """The claim about whom a deed was done to is nobody's deed of his, and another's deed of the same kind on the same day is not the doer's."""
    w, by = realm
    queen, king, son, other = by["Lenneth Almqvist"], by["Almud Almqvist"].id, by["Torben Almqvist"].id, by["Dalla Virke"].id
    q = _saw(queen, (king, "person.captured", other), (other, "person.captured", son), (son, "person.captured", son))
    before = {son: PQ.regard(queen, son, w.fixtures)}
    assert PQ.regard_parts(q, king, w.fixtures).harmed == 0 and PQ.regard(q, son, w.fixtures) == before[son]      # a principle may still judge a capture; no harm is felt
    assert PQ.regard_parts(q, other, w.fixtures).harmed == -10


def test_a_lord_told_his_town_was_taken_holds_it_against_the_taker_and_not_against_his_own_officer(realm):
    """Word to a lord names the taker in the claim about the town (`town.taken`); a siege laid by an officer of one's own house to a place one only governs is no wrong."""
    w, by = realm
    duchess, duke, fx = by["Inge Baralta"], by["Magnus Vaynard"].id, w.fixtures
    q = _saw(duchess)
    q.ledger = [*duchess.ledger, Claim("c_taken", duchess.id, "set_s_023", "town.taken", duke, 0, "told_by", 100, "own", chain=("p_rider",))]
    assert PQ.regard(q, duke, fx) == PQ.regard(duchess, duke, fx) - 4
    own = next(x for x in PQ.officers_named(duchess, PQ._houses(duchess)) if x != duchess.id)
    besieged = lambda who: PQ._harms(_saw(duchess, (who, "siege.pressed", "set_s_023")), who)[0]
    assert besieged(own) == 0 and besieged(duke) == -2


def test_the_reason_given_is_the_side_the_feeling_fell(realm):
    w, by = realm
    queen, son = copy.copy(by["Lenneth Almqvist"]), by["Torben Almqvist"].id
    reason = lambda p, verb: CH.felt_for(p, Candidate(verb, son), w.fixtures)
    assert reason(queen, "retain") == "kin"
    queen.stance = [(son, -3, 3)]
    assert reason(queen, "conspire") == ""               # a hated son is not plotted against for being kin
    assert reason(_saw(by["Lenneth Almqvist"], (son, "tenure.revoked", by["Lenneth Almqvist"].id)), "conspire") == "harmed"


def test_a_crowd_rises_against_the_lord_and_not_against_its_home(realm):
    w, by = realm
    crowd = copy.copy(by["the people of Oastad"])
    lord = PQ.believed_holder(crowd, "set_s_034")
    assert lord and _stance(w, crowd, "riot", "set_s_034") == 0.0
    crowd.stance = [(lord, -2, 2)]
    assert _stance(w, crowd, "riot", "set_s_034") > 0
    crowd.ledger = [*crowd.ledger, Claim("c_dead", crowd.id, lord, "person.died", True, 9, "told_by", 100, "own")]
    assert _stance(w, crowd, "riot", "set_s_034") == 0.0          # nor out of hatred for a lord it knows is dead
