"""v17 DRW-1 (E01) -- THE SEASON'S DRAW: `data/tensions.py`'s placed cards, `loop/matter.py::draw_cards`, `(Rung, card)` of the write matrix.

The deck here is PLANTED (`tensions.parse`, `tensions.deck_replaced`) on the real realm; no shipped card is read. THE FALSIFIERS:
  * a card naming a place, a foreign kind or condition, or the wrong scale loads;
  * one seed draws two different things;
  * the limits: two cards on one territory in a season, more than the realm's three, a card back at its place inside eight seasons or anywhere inside its rest;
  * a drawn card changes anything but the record (its barrier writes what a deckless one writes, plus `(Rung, card)`), or reaches WITNESS twice;
  * a condition on a kind of place it can never hold on loads, or a kind of place is never found;
  * the people of the place never learn which card fell, or a card for one `addressee` is learned by anyone.
"""
from __future__ import annotations

import pytest

from ..boot.realm import build_realm
from ..data import tensions
from ..data.matrix import Step
from ..gaps import Forbidden, Unspecified
from ..loop import matter
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.world import WriteClass

FAMILIES = ("weather", "sickness", "outside", "tear")


def _card(cid, family="weather", kind="territory", condition=None, learns="place", scale="territory", **more) -> dict:
    where = {"kind": kind, **({"condition": condition} if condition else {}), **more}
    return {"id": cid, "family": family, "text": "a planted card", "source": "test_drw1 [ASSUMPTION]", "effects": [],
            "scale": scale, "where": where, "learns": learns}


def _deck(*rows) -> tuple:
    return tensions.parse({"tensions": list(rows)})


def _draws(w) -> list:
    """`(tick, place, card)` of every `card.drawn` in the log."""
    return [(e.emitted_at, o.subject, o.predicate.partition(":")[2])
            for e in w.log if e.kind in tensions.CARD_KINDS for o in e.observed]


def _matter(w, d, seasons: int) -> None:
    for _ in range(seasons):
        d.matter(mint_token(w, WriteClass.MATTER))
        w.tick += 1


def test_a_card_that_names_a_place_or_an_unlisted_kind_condition_or_scale_is_refused():
    assert len(_deck(_card("c_ok"))) == 1, "control"
    with pytest.raises(Forbidden, match=r"never a particular one"):
        _deck(_card("c_named", place="terr_T1"))
    with pytest.raises(Unspecified, match=r"is no kind of place"):
        _deck(_card("c_kind", kind="terr_T1"))
    with pytest.raises(Unspecified, match=r"is not a condition"):
        _deck(_card("c_cond", condition="hard_winter"))
    with pytest.raises(Unspecified, match=r"cannot hold on the kind"):
        _deck(_card("c_pair", kind="settlement", condition="borders_broken_site", scale="settlement"))
    with pytest.raises(Unspecified, match=r"the scale of the kind"):
        _deck(_card("c_scale", scale="realm"))
    with pytest.raises(Unspecified, match=r"no seat of"):
        _deck(_card("c_seat", family="outside", kind="seat", condition="seat_held_free", scale="realm", seat="off_nobody"))
    for effect in ({"kind": "yield_scale", "territory": "T4", "scale": 0.5},
                   {"kind": "seed_fact", "holders": ["NPC-083"], "subject": "x", "predicate": "y"}):
        with pytest.raises(Forbidden, match=r"on a card MATTER draws"):
            _deck({**_card("c_eff"), "effects": [effect]})
    with pytest.raises(Forbidden, match=r"does not read"):
        _deck({"id": "c_start", "family": "grievance", "text": "t", "source": "s", "effects": [], "where": {"kind": "territory"}})


def test_one_seed_draws_one_thing_and_seeds_differ():
    deck = _deck(*(_card(f"c_{f}{n}", family=f) for f in FAMILIES[:2] for n in (1, 2)))
    out = []
    for seed in (0, 0, 1, 2):
        w = build_realm(seed, tensions=False)
        with tensions.deck_replaced(deck):
            _matter(w, SeasonDriver(w), 2)
        out.append(_draws(w))
    assert len(out[0]) == 4, out[0]                      # two families, two seasons
    assert out[0] == out[1], "one seed, one draw"
    assert len({tuple(o) for o in out}) > 1, "the seed moves it"


def test_the_limits_one_a_territory_three_a_realm_and_eight_seasons_before_a_card_returns():
    deck = _deck(*(_card(f"c_{f}{n}", family=f) for f in FAMILIES for n in range(5)))       # four families, five cards each: one rested a season, one always free
    w = build_realm(0, tensions=False)
    with tensions.deck_replaced(deck):
        _matter(w, SeasonDriver(w), 12)
    draws = _draws(w)
    by_tick: dict = {}
    for tick, place, card in draws:
        by_tick.setdefault(tick, []).append(place)
    assert len(by_tick) == 12
    for places in by_tick.values():
        assert len(places) == 3, places                  # four families, three cards a season
        assert len(set(places)) == len(places), places   # one a territory
    last: dict = {}
    gaps = []
    for tick, place, card in draws:
        if (card, place) in last:
            gaps.append(tick - last[(card, place)])
        last[(card, place)] = tick
    assert all(g >= 8 for g in gaps), gaps
    seen_at: dict = {}                                    # v19 DRAW: a card rests everywhere for `card_rest_seasons`
    rest = w.fixtures.get("card_rest_seasons")
    assert rest >= 4, rest
    for tick, _place, card in draws:
        assert tick - seen_at.get(card, -99) >= rest, (card, tick, seen_at[card])
        seen_at[card] = tick
    w2 = build_realm(0, tensions=False)                  # control: with one place only, a card waits out the eight seasons
    with tensions.deck_replaced(_deck(_card("c_one", kind="seat", condition="seat_held_free", family="outside", scale="realm",
                                            seat="off_katepano", learns="addressee"))):
        _matter(w2, SeasonDriver(w2), 17)
    assert [t for t, _, _ in _draws(w2)] == [0, 8, 16]


def test_a_drawn_card_writes_the_record_and_nothing_else_and_the_place_learns_it():
    deck = _deck(_card("c_told", kind="settlement", scale="settlement"), _card("c_quiet", family="sickness", learns="addressee"))
    wrote = []
    for rows in ((), deck):                              # control, then the deck
        w = build_realm(0, tensions=False)
        d = SeasonDriver(w)
        with tensions.deck_replaced(rows):
            before = len(w.writes)
            emitted = d.matter(mint_token(w, WriteClass.MATTER))
        wrote.append([(wr[3], wr[4]) for wr in w.writes[before:]])
    cards = [c for c in wrote[1] if c == ("Rung", "card")]
    assert len(cards) == 2 and sorted(wrote[1]) == sorted(wrote[0] + cards), "nothing but the two records differs"
    assert len({e.id for e in emitted}) == len(emitted), "each Event goes to WITNESS once"
    assert sum(e.kind in tensions.CARD_KINDS for e in emitted) == 2

    d2 = SeasonDriver(w2 := build_realm(0, tensions=False))
    with tensions.deck_replaced(deck):
        d2.season(lambda *a, **k: [], question=None, contest_max_depth=w2.fixtures.get("contest_max_depth"))
    fell = {card: place for _, place, card in _draws(w2)}
    place = fell["c_told"]
    homes = world_q.home_of(w2)
    there = [p for p in w2.persons.values() if homes.get(p.id) == place]
    over = [w2.persons[pid] for pid in world_q.governors_of(w2, place)]
    assert there and over, "someone stands in the drawn town and a seat reaches it"
    for p in (*there, *over):
        assert any(c.predicate == "card:c_told" and c.subject == place for c in p.ledger), p.id
    assert not any(c.predicate == "card:c_quiet" for p in w2.persons.values() for c in p.ledger)


def test_every_kind_of_place_is_found_and_each_card_falls_where_its_condition_holds():
    rows = (("territory", "borders_broken_site", "territory"), ("farming_territory", "not_poor_year", "territory"),
            ("settlement", "stores_above_two_seasons", "settlement"), ("harbour_town", None, "settlement"),
            ("garrison", None, "settlement"), ("household", "hungry_and_lived_in", "household"))
    for kind, condition, scale in rows:
        w = build_realm(0, tensions=False, wound=True)
        if condition == "hungry_and_lived_in":
            for r in w.rungs.values():                 # PLANTED HUNGER, as `test_each_condition_refuses_some_place_of_its_kind` plants it
                r.stores = {k: n // 8 for k, n in (r.stores or {}).items()}
        d = SeasonDriver(w)
        with tensions.deck_replaced(_deck(_card("c_k", kind=kind, condition=condition, scale=scale))):
            _matter(w, d, 8)                             # two years: a year of poor spells everywhere is possible
        assert _draws(w), (kind, condition)


def test_each_condition_refuses_some_place_of_its_kind():
    w = build_realm(0, tensions=False, wound=True)
    full = next(r for r in matter.PLACE_FINDERS["settlement"](w) if world_q.demanded(w, r).get("grain"))
    w.rungs[full].stores = {**(w.rungs[full].stores or {}), "grain": 100 * world_q.demanded(w, full)["grain"]}     # a full granary
    for kind, condition, scale in (("territory", "borders_broken_site", "territory"), ("settlement", "stores_above_two_seasons", "settlement"),
                                   ("household", "hungry_and_lived_in", "household")):
        if condition == "hungry_and_lived_in":
            for r in w.rungs.values():                                 # a realm on an eighth of its stock: some towns are short of bread and some are not (ED-SE-0098; at a quarter they want only salt, which is no hunger, ED-SE-0122)
                r.stores = {k: n // 8 for k, n in (r.stores or {}).items()}
            w.rungs[full].stores = {}
        card, = _deck(_card("c_k", kind=kind, condition=condition, scale=scale))
        held = matter._places_for(w, card, {})
        assert 0 < len(held) < len(matter.PLACE_FINDERS[kind](w)), (kind, condition, len(held))
    poor = w.fixtures.get("season_spell_draw")
    assert poor, "the spell is drawn"
    w.fixtures = w.fixtures.sweep("season_spell_draw", (1,))          # every region's year is poor
    card, = _deck(_card("c_k", kind="farming_territory", condition="not_poor_year"))
    assert matter._places_for(w, card, {}) == []


def test_a_card_is_drawn_before_its_place_and_never_on_foreign_ground():
    """v19 DRAW: a card that fits one office falls as often as one that fits every harbour; no card but a named seat's falls outside the realm. The rests are swept off so
    that only the order of the two draws decides: place first, the one-office card would fall about once in the number of harbours and one."""
    deck = _deck(_card("c_wide", kind="harbour_town", scale="settlement"),
                 _card("c_narrow", kind="seat", condition="seat_held_free", scale="realm", seat="off_king", learns="addressee"))
    w = build_realm(0, tensions=False)
    w.fixtures = w.fixtures.sweep("card_rest_seasons", 0).sweep("card_recurrence_seasons", 0)
    with tensions.deck_replaced(deck):
        for t in range(60):
            w.tick, w.step = t, Step.MATTER
            matter.draw_cards(w, mint_token(w, WriteClass.MATTER))
    draws = _draws(w)
    narrow = sum(card == "c_narrow" for _t, _p, card in draws)
    assert len(draws) == 60 and narrow >= 20, narrow
    abroad = [(p, c) for _t, p, c in draws if c == "c_wide" and not any(w.rungs[a].kind == "realm" for a in world_q.ancestry(w, p) if a in w.rungs)]
    assert not abroad, abroad
