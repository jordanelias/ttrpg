"""v19 SUCCESSION: an emptied head seat goes to the dead holder's kin, else to the house's own officers; their lands go with it; nobody outside may be handed it.

Each arm goes through MATTER's `_die`, the real fold and the real write gate over the built realm. Falsifiers: no officer is admitted; an outsider may fill the seat;
the lands stay with nobody; a child takes a throne his regent sits for; a king who abdicated claims again.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data.matrix import Step, WriteClass
from ..decision.options import opening_set, violence_context_of
from ..loop.driver import SeasonDriver, mint_token
from ..loop.matter import _die
from ..queries import world_q
from ..queries.person_q import vacant_named
from ..state import gate as G
from ..state.carriers import Claim, Tenure, Term, View, fade_of
from ._seat_at_success import seat_at_success  # noqa: F401
from .test_in61_succession import DUCHY, THRONE, TITLE, _act, _holder, _vacate_by_release

VARFELL, HAFENMARK = "off_duke_varfell", "off_duchess_hafenmark"


def _emptied(seat):
    w = build_realm(0)
    d, dead = SeasonDriver(w), _holder(w, seat)
    lands = sorted(t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject == dead and t.object not in w.offices)      # lands, title deed, army
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), dead)
    assert lands and _holder(w, seat) is None, (dead, lands)
    return w, d, dead, lands


def _sitters(w, seats):
    return sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in seats and not w.persons[t.subject].is_cohort})


@pytest.mark.usefixtures("seat_at_success")
@pytest.mark.parametrize("seat", [VARFELL, HAFENMARK])
def test_an_heirless_house_is_contended_by_its_officers_and_the_lands_go_with_the_seat(seat):
    w, d, dead, lands = _emptied(seat)
    off = w.offices[seat]
    officers = _sitters(w, G.claim_titles(w, seat))
    assert len(officers) >= 2, officers
    assert all(G.may_claim(w, p, off, {t.object for t in w.seat_holds(p)}) for p in officers)
    king = _holder(w, THRONE)
    assert not G.may_claim(w, king, off, {t.object for t in w.seat_holds(king)})
    assert not any(G.may_fill(w, king, t.object, off) for t in w.seat_holds(king)), "an outsider is handed the seat"
    assert _act(w, d, officers[0], "succeed", "first", subject=seat)[0] == "succession.claimed"
    assert _holder(w, seat) == officers[0]
    assert all(world_q.hold_force(w, r).subject == officers[0] for r in lands), lands
    assert _act(w, d, officers[1], "succeed", "second", subject=seat) == ["succession.refused"]


def _bereaved(seat, roles):
    """The built realm with seatless outsiders tied to `seat`'s holder as `roles` (what the dead is to each), and the holder dead."""
    w = build_realm(0)
    dead = _holder(w, seat)
    free = [p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p)][:len(roles)]
    for n, (p, role) in enumerate(zip(free, roles)):
        w.persons[p].tenures.append(Tenure(f"kin_{n}", p, dead, "kin", w.tick, payload=role))
    w.discard_caches()
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), dead)
    return w, free


@pytest.mark.parametrize("roles,heir", [(("spouse", "child", "sibling", "parent"), 3), (("spouse", "sibling"), 1), (("spouse",), 0)],
                         ids=["a-child-before-the-widow", "a-brother-before-the-widow", "the-widow-where-no-blood-lives"])
def test_a_seat_that_descends_by_blood_goes_to_kin_before_the_officers(roles, heir):
    w, kin = _bereaved(HAFENMARK, roles)
    off = w.offices[HAFENMARK]
    assert [p for p in kin if G.may_claim(w, p, off, set())] == [kin[heir]]
    assert world_q.of_a_rival_house(w, kin[heir], off), "fixture: blood claims whatever house the heir is sworn to (ED-IN-0652 bars an appointment alone)"
    assert not any(G.may_claim(w, p, off, {t.object for t in w.seat_holds(p)}) for p in _sitters(w, G.claim_titles(w, HAFENMARK)))


@pytest.mark.parametrize("seat", [VARFELL, "off_confessor", "off_grand_master", "off_restoration_leader"])
def test_a_seat_filled_as_its_row_says_is_not_inherited(seat):
    w, (brother,) = _bereaved(seat, ("sibling",))
    assert not G.may_claim(w, brother, w.offices[seat], set())
    if seat == VARFELL:         # and the house's officers contest it while the family lives (ED-FA-0162)
        assert any(G.may_claim(w, p, w.offices[seat], {t.object for t in w.seat_holds(p)}) for p in _sitters(w, G.claim_titles(w, seat)))


@pytest.mark.usefixtures("seat_at_success")
def test_a_child_heir_waits_and_the_widow_holds_the_throne_until_they_are_of_age():
    w = build_realm(0)
    d, king, heir, widow = SeasonDriver(w), _holder(w, THRONE), _holder(w, TITLE), _holder(w, "off_widow_regent")
    of_age = w.persons[heir].born + G._majority(w)
    assert of_age > w.tick, "fixture: the heir is of age"
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), king)
    assert _act(w, d, heir, "succeed", "child", subject=THRONE) == ["succession.refused"]
    assert _act(w, d, widow, "succeed", "widow", subject=THRONE)[0] == "succession.claimed"
    terms = {t.object: t.term and t.term.matures_at for t in w.seat_holds(widow) if t.object in (THRONE, DUCHY)}
    assert terms == {THRONE: of_age, DUCHY: of_age}, terms
    w.tick = of_age
    for t in w.seat_holds(widow):
        if t.term is not None:
            t.until = of_age
    w.discard_caches()
    assert G.may_claim(w, heir, w.offices[THRONE], {TITLE}), "of age, and still barred"


def test_a_king_who_abdicates_does_not_claim_again():
    w = build_realm(0)
    d, king = SeasonDriver(w), _holder(w, THRONE)
    _vacate_by_release(w, d, king)
    assert not G.may_claim(w, king, w.offices[THRONE], {TITLE})


def test_a_resisted_appointment_is_not_news_that_the_seat_was_filled():
    ledger = [Claim("c1", "x", "off_a", "tenure.closed", True, 1, "told_by", 100, "own"),
              Claim("c2", "x", "off_a", "appointment.resisted", True, 2, "told_by", 100, "own")]
    assert vacant_named(ledger, "off_a")


def test_the_emptying_of_a_seat_reaches_the_realm():
    from ..epistemic import _ch_reach
    from ..notice import notice
    w, d, dead, lands = _emptied(VARFELL)
    e = next(x for x in w._emitted_by_write if x.kind == "tenure.closed")
    heard = [p for p in w.persons if _ch_reach(w, e, p)]
    assert len(heard) > len(w.persons) // 2
    assert all(notice(w, p, e, "reach") is None for p in heard), "news of a seat is drawn as a deed seen"


@pytest.mark.usefixtures("seat_at_success")
def test_the_lands_follow_the_seat_past_a_claim_that_lapsed():
    w, d, dead, lands = _emptied(HAFENMARK)
    first, second = _sitters(w, G.claim_titles(w, HAFENMARK))[:2]
    _act(w, d, first, "succeed", "first", subject=HAFENMARK)
    for t in w.persons[first].tenures:      # their claim ran out its term (a half-won claim's lapse, by hand)
        if t.kind == "hold" and t.since == w.tick and (t.object == HAFENMARK or t.object in lands):
            t.term, t.until = Term(w.tick, "lapsed"), w.tick
    w.discard_caches()
    assert _act(w, d, second, "succeed", "second", subject=HAFENMARK)[0] == "succession.claimed"
    assert all(world_q.hold_force(w, r).subject == second for r in lands), lands


def test_a_kin_heir_is_offered_the_land_a_dead_person_left():
    """CRT-002: the act forms in play, not only when built by hand. CONTROL: somebody who is no heir forms none."""
    w = build_realm(0)
    tied = {t.subject for t in w.tenures if t.kind == "kin" and t.live}            # a widow would come before the child planted here (`estate_heir_order`), so the three have no family
    dead, heir, stranger = [p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p) and p not in tied][:3]
    held = next(t for t in w.tenures if t.kind == "hold" and t.live and t.subject == _holder(w, VARFELL) and t.object in w.rungs)
    land, held.until = held.object, w.tick        # a person with no seat holds the province, for this world
    w.persons[dead].tenures.append(Tenure("hold_land", dead, land, "hold", w.tick))
    w.persons[heir].tenures.append(Tenure("kin_land", heir, dead, "kin", w.tick, payload="child"))
    w.discard_caches()
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), dead)
    for p in (heir, stranger):
        w.persons[p].ledger.append(Claim(f"c_{p}", p, dead, "person.died", True, w.tick, "told_by", 100, "own"))
    forms = lambda p: {c.subject for q in world_q.questions_for(w, w.persons[p])
                       for c in opening_set(w.persons[p], View(p, [], w.fixtures.get("view_k")), q, w.fixtures) if c.verb == "succeed"}
    assert land in forms(heir) and land not in forms(stranger)


def test_what_a_great_seat_holds_waits_for_the_seat():
    """A kin heir of a duke is not handed the provinces, deed or army one by one while the duchy waits: they come with the seat."""
    w, d, dead, lands = _emptied(VARFELL)
    assert not any(world_q.inherited_from(w, p, o) for p in w.persons for o in lands)


def test_news_of_a_term_that_ran_out_is_not_drawn():
    from ..notice import notice
    w, d, dead, lands = _emptied(VARFELL)
    officer = _sitters(w, G.claim_titles(w, VARFELL))[0]
    _act(w, d, officer, "succeed", "first", subject=VARFELL)
    held = next(t for t in w.seat_holds(officer) if t.object == VARFELL)
    held.term = Term(w.tick + 1, "in61_first")
    w.tick += 1
    w.step, w.frozen, w._emitted_by_write = Step.MATTER, False, []
    w.write("until", mint_token(w, WriteClass.MATTER), lambda: setattr(held, "until", w.tick), record_kind="Tenure", fieldname="until", driver="Event",
            emits="tenure.closed", subject=held.id, causes=[held.term.declared_by], matured_term=held.id)
    e = w._emitted_by_write[-1]
    assert all(notice(w, p, e, "reach") is None for p in w.persons if p != officer)


def test_a_banned_kin_heir_shuts_nobody_out():
    w = build_realm(0)
    dead = _holder(w, HAFENMARK)
    outsider = next(p for p in sorted(w.persons) if not w.persons[p].is_cohort and not w.seat_holds(p))
    w.persons[outsider].tenures.append(Tenure("kin_banned", outsider, dead, "kin", w.tick, payload="child"))
    w.discard_caches()
    w.step, w._emitted_by_write = Step.MATTER, []
    _die(w, mint_token(w, WriteClass.MATTER), dead)
    off = w.offices[HAFENMARK]
    officer = _sitters(w, G.claim_titles(w, HAFENMARK))[0]
    titles = {t.object for t in w.seat_holds(officer)}
    assert not G.may_claim(w, officer, off, titles), "control: the kin heir comes first"
    w.persons[outsider].tenures.append(Tenure("ban_kin", outsider, HAFENMARK, "ban", w.tick))
    w.discard_caches()
    assert G.may_claim(w, officer, off, titles)


@pytest.mark.parametrize("seat", [VARFELL, HAFENMARK])
def test_an_officer_who_may_claim_a_head_seat_counts_its_holder_a_rival(seat):
    w = build_realm(0)
    head = _holder(w, seat)
    officer = next(x for x in _sitters(w, G.claim_titles(w, seat)) if x != head)      # v19 OFFICIALS: the head sits their own ground's lord office too, and is no officer of themself
    p = w.persons[officer]
    p.stance = [(head, -1.0, 5.0)]
    q = world_q.questions_for(w, p)[0]
    memo = {"fx": w.fixtures, "fade": fade_of(p)}
    assert violence_context_of(p, q, head, ("enmity",), [], memo) == "enmity"
    assert head in memo["rivals"]
