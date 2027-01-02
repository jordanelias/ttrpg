"""ED-IN-0606, ED-IN-0611: WHAT A HOUSE WANTS WEIGHS ON WHAT ITS PEOPLE CHOOSE, AND A DEED FOR IT OR AGAINST IT ON WHAT OTHERS THINK OF WHO DID IT. On `build_realm(0)`'s own people. Lane: the season loop."""
import copy
from dataclasses import replace

import pytest

from engine.season.boot.realm import build_realm
from engine.season.data import goals as G
from engine.season.decision import choose as CH
from engine.season.queries import person_q as PQ
from engine.season.queries import world_q as WQ
from engine.season.state.carriers import Candidate, Claim


@pytest.fixture(scope="module")
def realm():
    w = build_realm(0)
    return w, {p.name: p for p in w.persons.values()}


def _heard(p, *deeds):
    q = copy.copy(p)
    q.ledger = [*p.ledger, *(Claim(f"c_heard{i}", p.id, doer, kind, True, i, "firsthand", 100, "own", touched=to) for i, (doer, kind, to) in enumerate(deeds))]
    return q


def _pull(w, p, verb, subject, **operands):
    return CH.house_term(p, Candidate(verb, subject, operands=operands or None), w.fixtures, CH.deliberation_memo(p, w.fixtures), None)


def _felt(w, p, *deed):
    return PQ._cause(_heard(p, deed), deed[0], w.fixtures) - PQ._cause(p, deed[0], w.fixtures)


def test_the_king_is_drawn_to_mercy_and_not_to_the_march(realm):
    """Unity: to forgive a duke serves it, war on a loyal one hurts it, war on one who broke faith first does not; and no march serves it."""
    w, by = realm
    king, duke = by["Almud Almqvist"], by["Magnus Vaynard"].id
    broken = _heard(king, (duke, "war.declared", "fac_hafenmark"))
    assert _pull(w, king, "forgive", duke) > 0 and _pull(w, broken, "forgive", duke) > 0
    assert _pull(w, king, "declare", "fac_varfell") < 0 == _pull(w, broken, "declare", "fac_varfell")
    assert _pull(w, king, "revoke", "off_duke_varfell") < 0 == _pull(w, broken, "revoke", "off_duke_varfell")
    assert _pull(w, broken, "march", "set_s_031") == 0
    lord = by["Hedda Kronvald"]
    assert _pull(w, lord, "oblige", "off_king") > 0 == _pull(w, lord, "oblige", "off_heir")          # an oath to the King; one to the heir keeps nobody out of Altonian hands
    assert _pull(w, king, "oblige", "off_lord_terr_T14") == 0 > _pull(w, lord, "conspire", by["Torben Almqvist"].id)          # nor does the King serve unity by swearing to his lords
    assert _pull(w, king, "forgive", by["Hedda Kronvald"].id) > 0 == _pull(w, king, "forgive", by["Dalla Virke"].id)          # his own lords too, and nobody who holds no post
    assert _pull(w, by["Dalla Virke"], "forgive", by["Carin Vedel"].id) == 0


def test_an_aim_weighs_double_on_a_post_holder_and_not_on_another_house(realm):
    w, by = realm
    leader = by["Aldric Hann"].id         # of the Restoration, the one the Confessor has heard belongs (ED-IN-0660)
    confessor, king, outsider = by["Arne Himlensendt"], by["Almud Almqvist"], by["Dalla Virke"]
    assert _pull(w, confessor, "arrest", by["Yrsa Vossen"].id) == 0, "he hunts somebody he has never heard belongs"
    member = copy.copy(confessor)
    member.tenures = [t for t in confessor.tenures if t.kind != "hold"]
    assert _pull(w, confessor, "arrest", leader) == 2 * _pull(w, member, "arrest", leader) > 0
    wronged = _heard(by["Uta Falkenrath"], (confessor.id, "case.opened", by["Uta Falkenrath"].id))
    assert _pull(w, wronged, "open_case", confessor.id) > 0 == _pull(w, wronged, "fight", confessor.id)          # to curb a rival is not to strike him
    assert _pull(w, king, "arrest", leader) == _pull(w, outsider, "arrest", leader) == 0
    assert "Valorsmark" not in PQ._member_of(by["Inge Baralta"])          # sworn to the King is not of the King's house: she wants the crown herself


def test_who_minds_what_is_done_to_edeyja(realm):
    w, by = realm
    deed = by["Sæmund Haelgrund"].id, "person.captured", by["Edeyja"].id
    felt = {n: _felt(w, by[n], *deed) for n in ("Yrsa Vossen", "Orm", "Arne Himlensendt", "Magnus Vaynard", "Inge Baralta", "Lisbeth Ehrenwall", "Dalla Virke")}
    assert felt["Yrsa Vossen"] == felt["Orm"] == -1 and felt["Magnus Vaynard"] == -0.5
    assert felt["Arne Himlensendt"] == felt["Inge Baralta"] == 1
    assert felt["Lisbeth Ehrenwall"] == felt["Dalla Virke"] == 0
    assert PQ._cause(by["Orm"], deed[0], w.fixtures) == 0          # and nobody minds what they have not heard


def test_the_three_houses_stand_together_against_the_church_and_apart_over_the_crown(realm):
    w, by = realm
    houses = {n: _heard(by[n], (by["Arne Himlensendt"].id, "tenure.opened", None)) for n in ("Almud Almqvist", "Inge Baralta", "Magnus Vaynard")}
    for p in houses.values():          # that he is the Confessor, which not everyone has heard at the start
        p.ledger.append(replace(p.ledger[-1], id="c_seat", subject="off_confessor", value=1))
        p.ledger[-2] = replace(p.ledger[-2], value=1)          # what was always so, and nobody's deed
    stranger = by["Rikard Solberg"].id
    curb = {n: _felt(w, p, stranger, "case.opened", by["Arne Himlensendt"].id) for n, p in houses.items()}
    assert set(curb.values()) == {1.0}
    raised = {n: _felt(w, p, stranger, "duty.taken", by["Inge Baralta"].id) for n, p in houses.items()}
    struck = {n: _felt(w, p, stranger, "case.opened", by["Inge Baralta"].id) for n, p in houses.items()}
    assert raised == {"Almud Almqvist": -1, "Inge Baralta": 1, "Magnus Vaynard": -1}
    assert struck == {"Almud Almqvist": 0, "Inge Baralta": -1, "Magnus Vaynard": 0}          # a blow to one is no help to the others


def test_bread_is_no_revival(realm):
    w, by = realm
    giver, church, movement = by["Dalla Virke"].id, by["Arne Himlensendt"], by["Yrsa Vossen"]
    for town in ("set_s_012", "terr_T6", "set_s_026"):
        assert _felt(w, church, giver, "transfer.made", town) == _felt(w, movement, giver, "transfer.made", town) == 0
    assert _felt(w, church, giver, "site.restored", "s_s_026_harbour") == -1 and _felt(w, movement, giver, "site.restored", "s_s_026_harbour") == 1


def test_a_kept_place_is_never_finished_with_and_its_own_army_is_no_threat_to_it(realm):
    w, by = realm
    duchess, duke = by["Inge Baralta"], by["Magnus Vaynard"]
    kept = w.propositions["goal_hafenmark_constitutional_order"]
    assert WQ.governing_hold(w, "set_s_018").subject == duchess.id and WQ.aim_state(w, duchess, kept) == "open"
    assert _pull(w, duchess, "march", "set_s_018") == 0 < _pull(w, duchess, "transfer", "set_s_018")
    assert _pull(w, duke, "march", "set_s_012") > 0          # a place to be won is won by its own people's arms
    assert _felt(w, duchess, duke.id, "siege.pressed", "set_s_018") == -1
    relief = _heard(duchess, (by["Arnlod Olafsson"].id, "siege.pressed", "set_s_018"), (duke.id, "army.arrived", "set_s_018"))
    assert PQ._cause(relief, duke.id, w.fixtures) == 0          # he came where another had laid siege


def test_every_aim_at_somebody_or_some_place_says_what_serves_it():
    """But the two at heretics, which wait for a deed of heresy (`rosters.yaml: goal_deeds`, note)."""
    assert [g.id for g in G.goals() if g.object["kind"] != "orientation" and g.deeds is None] == ["goal_inquisitors_find_heresy", "goal_church_root_out_heresy"]
    assert {g.axis for g in G.goals()} - {None} <= {(a, s) for t in PQ.AXIS_SIDES.values() for a, side in t.items() for s in side}


def test_a_dismissal_played_out_is_felt_by_those_who_saw_it(realm):
    """Through the fold and WITNESS. The one stripped is still the lord he was when it was done, and it counts once, though two Events tell of it."""
    from .test_own_deed import KING, _play
    w, by = realm
    post = "off_guard_captain"                # one he may still empty himself: a post of the realm is Parliament's to empty
    sacked = next(t.subject for t in w.tenures if t.object == post and t.kind == "hold" and t.live)
    onlooker = by["Wilhelm Voss"].id          # a lord of the King's own house
    before = PQ._cause(w.persons[onlooker], KING, w.fixtures)
    after, got = _play(w, KING, "revoke", "tenure.revoked", (sacked, onlooker), via="off_duke_valorsmark", subject=post)
    assert sacked not in PQ._sat(after.persons[onlooker], post)
    assert {c.predicate for c in got[onlooker]} >= {"tenure.revoked", "tenure.closed"}
    assert PQ._cause(after.persons[onlooker], KING, after.fixtures) == before - 1
    assert _felt(w, w.persons[onlooker], by["Olaf Geirson"].id, "stance.moved", KING) == 1          # a lord of another house forgives the King


def test_who_was_king_when_he_was_killed_is_remembered_and_whoever_named_a_treasurer_is_not_one(realm):
    w, by = realm
    knight, king, stranger = by["Lisbeth Ehrenwall"], by["Almud Almqvist"].id, by["Rikard Solberg"].id
    dead = copy.copy(knight)
    dead.ledger = [*knight.ledger, Claim("c_dead", knight.id, king, "person.died", True, 5, "firsthand", 100, "own", touched=king, doer=stranger),
                   Claim("c_did", knight.id, stranger, "person.died", True, 5, "firsthand", 100, "own", touched=king, doer=stranger)]
    assert PQ._sat(dead, "off_king") == () and PQ._cause(dead, stranger, w.fixtures) == -1
    named = copy.copy(by["Frieda Kessler"])
    named.ledger = [*named.ledger, Claim("c_gave", named.id, king, "tenure.opened", True, 5, "firsthand", 100, "own", touched=stranger, doer=king),
                    Claim("c_got", named.id, stranger, "tenure.opened", True, 5, "firsthand", 100, "own", touched=stranger, doer=king),
                    Claim("c_post", named.id, "off_lord_treasurer", "tenure.opened", True, 5, "firsthand", 100, "own", doer=king)]
    assert PQ._sat(named, "off_lord_treasurer") == (stranger,)


def test_a_breach_forgiven_or_provoked_excuses_nothing(realm):
    w, by = realm
    king, duke = by["Almud Almqvist"], by["Magnus Vaynard"].id
    forgiven = _heard(king, (duke, "war.declared", "fac_hafenmark"))
    forgiven.stance = [*king.stance, (duke, 0.0, 0.0, 5, 0.0, 0)]
    assert _pull(w, forgiven, "declare", "fac_varfell") < 0
    provoked = _heard(king, (king.id, "war.declared", "fac_varfell"), (duke, "war.declared", "fac_valorsmark"))
    assert _pull(w, provoked, "declare", "fac_varfell") < 0


def test_a_churchman_weighs_helping_the_other_side_as_the_church_would(realm):
    w, by = realm
    assert _pull(w, by["Arnlod Olafsson"], "restore", "s_s_026_harbour") < 0 == _pull(w, by["Lisbeth Ehrenwall"], "restore", "s_s_026_harbour")


def test_a_claim_on_the_throne_serves_the_claimants_house_and_land_serves_whoever_it_is_given_to(realm):
    """ED-FA-0144. A claim is made for whoever makes it: their own house is for it and the others are against it, though it makes a duke king in the same moment, and though the King was gone before it."""
    w, by = realm
    king, duchess, duke, queen = (by[n] for n in ("Almud Almqvist", "Inge Baralta", "Magnus Vaynard", "Lenneth Almqvist"))
    for claimant in (duchess, duke, queen):
        assert _pull(w, claimant, "succeed", "off_king") > 0 == _pull(w, claimant, "succeed", "rec:x")          # a father's papers are no throne
    crown_lord, varfell_lord = by["Hedda Kronvald"], by["Ingrid Stenskald"]

    def after(p, claimant, seat, gone=True):          # what WITNESS lays down: the seat emptied, then the seat and whoever claimed it, at one moment
        q = copy.copy(p)
        rows = [("off_king", "tenure.closed", 3)] * gone + [(seat, "succession.claimed", 5), (claimant.id, "succession.claimed", 5)]
        q.ledger = [*p.ledger, *(Claim(f"c_took{i}", p.id, x, kind, True, when, "firsthand", 100, "own") for i, (x, kind, when) in enumerate(rows))]
        return PQ._cause(q, claimant.id, w.fixtures) - PQ._cause(p, claimant.id, w.fixtures)

    for gone in (True, False):
        assert [after(p, duke, "off_king", gone) for p in (crown_lord, duchess, varfell_lord)] == [-1, -1, 1], gone
        assert [after(p, queen, "off_king", gone) for p in (crown_lord, duchess, varfell_lord)] == [1, -1, -1], gone
    assert [after(p, duke, "rec:x") for p in (crown_lord, duchess, varfell_lord)] == [0, 0, 0]
    land = next(t.places[0] for t in king.tenures if t.kind == "hold" and t.live and t.places and t.places[0].startswith("terr_"))
    assert _pull(w, king, "give", land, to=duke.id) < 0 == _pull(w, king, "give", land, to=by["Dalla Virke"].id)
    assert _pull(w, king, "give", "rec:seed:voter_001", to=duke.id) == 0          # a paper is no land
    assert _felt(w, varfell_lord, king.id, "rung.ceded", duke.id) == 1 == -_felt(w, crown_lord, duchess.id, "rung.ceded", duke.id)


def test_the_three_rulers_like_each_other_little_and_each_wants_something_of_their_own(realm):
    """ED-FA-0144: one mild written dislike each way, and none of today's grudges."""
    w, by = realm
    three = [by[n] for n in ("Almud Almqvist", "Inge Baralta", "Magnus Vaynard")]
    for p in three:
        for x in three:
            if p is not x:
                assert [row[1] * row[2] for row in p.stance if row[0] == x.id] == [-1]
                assert -2 < PQ.regard(p, x.id, w.fixtures) < 0
    wants = {x.holder: x for x in w.fixtures.get("own_wants") if x.after is None}
    assert [(wants[p.id].about, wants[p.id].sign, wants[p.id].met) for p in three] == [("r_valoria", 1, None), (three[0].id, -1, "off_king"), (three[0].id, -1, "off_king")]


def test_favour_follows_the_last_thing_done_and_turns_within_a_season(realm):
    """ED-FA-0144. Toward the Confessor the Duchess has no fixed side: they throw out a case against her and she would rather favour than curb them; they open one and it is the other way about, whichever came first.
    Anybody in a post goes easier on whoever last helped their house; only whom a goal says is to be used is curbed for a wrong by it."""
    w, by = realm
    duchess, king, confessor, duke = by["Inge Baralta"], by["Almud Almqvist"], by["Arne Himlensendt"].id, by["Magnus Vaynard"].id
    helped, wronged = ((confessor, kind, duchess.id) for kind in ("matter.dismissed", "case.opened"))
    for deeds, last in (((), 0), ((helped,), 1), ((wronged,), -1), ((wronged, helped), 1), ((helped, wronged), -1)):
        p = _heard(duchess, *deeds)
        assert PQ.last_use(p, confessor) == last
        favour, curb = _pull(w, p, "oblige", "off_confessor"), _pull(w, p, "open_case", confessor)
        assert (favour > 0) - (favour < 0) == last == (curb < 0) - (curb > 0), deeds
    forgiven = _heard(duchess, wronged)
    forgiven.stance = [*duchess.stance, (confessor, 0.0, 0.0, 5, 0.0, 0)]
    assert PQ.last_use(forgiven, confessor) == 0
    thanked = _heard(duchess, wronged, helped)
    thanked.stance = [*duchess.stance, (confessor, 0.0, 0.0, 9, 0.0, 0)]
    assert PQ.last_use(thanked, confessor) == 1          # to forgive a wrong is not to forget a help
    ceded = (duke, "rung.ceded", king.id)
    town = next(t.places[0] for t in king.tenures if t.kind == "hold" and t.live and t.places)
    for blow in ((duke, "war.declared", "fac_valorsmark"), (duke, "siege.pressed", town)):
        assert PQ.last_use(_heard(king, ceded, blow), duke) == -1, blow
    assert PQ.last_use(_heard(duchess, (duke, "rung.ceded", duchess.id), (duke, "siege.pressed", "set_s_001")), duke) == 1          # the King's town is no concern of her house
    assert _pull(w, _heard(king, ceded), "give", town, to=duke) == 0          # a rival for the throne is spared and not favoured
    assert not [row for row in duchess.stance if row[0] == confessor]
    assert _pull(w, _heard(king, (duke, "rung.ceded", king.id)), "open_case", duke) < 0
    assert _pull(w, _heard(king, (duke, "case.opened", king.id)), "open_case", duke) == 0 == _pull(w, king, "open_case", duke)
    layman = copy.copy(by["Dalla Virke"])          # who holds no post bargains for no house
    assert _pull(w, _heard(layman, (duke, "rung.ceded", layman.id)), "open_case", duke) == 0
