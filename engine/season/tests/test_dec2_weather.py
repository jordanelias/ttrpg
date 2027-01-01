"""v17 DEC-2 -- THE THREE WEATHER CARDS AS SHIPPED (`deck/weather.yaml`), read on the real realm. THE CONTROL for the drought, whose effect is a
reading and no write, is the same seed with that row taken out of the deck. FALSIFIERS: a row's condition or amount is not the card's; a card never falls;
its effect is not on the record at its place; a drought falls on a year already poor. The amounts' arithmetic is `test_drw2_effects.py`'s."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data import tensions
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..state.world import WriteClass
from .test_drw1_draw import _draws

SEASONS = 8
ROWS = {"card_drought": "farming_territory", "card_granary_rot": "settlement", "card_storm_on_the_quay": "harbour_town", "card_river_low_fields": "farming_territory",
        "card_hard_winter": "territory", "card_river_up": "settlement"}


def _run(seed: int, deck: tuple):
    """MATTER alone, `SEASONS` times: the draw, its effects and the matter clocks, without anyone acting."""
    w = build_realm(seed, tensions=False)
    d = SeasonDriver(w)
    with tensions.deck_replaced(deck):
        for _ in range(SEASONS):
            d.matter(mint_token(w, WriteClass.MATTER))
            w.tick += 1
    return w


def _harvest_from(w, tick: int) -> int:
    """The first season at or after `tick` that brings a harvest in: the one a drought card asks of."""
    return next(t for t in range(tick, tick + 4) if world_q.season_term(w, "yield", t) > 0)


def _weather() -> tuple:
    return tuple(c for c in tensions.deck() if c.family == "weather")


def test_each_card_falls_and_changes_its_place():
    rows = _weather()
    fell = set()
    for seed in range(3):
        whole = _run(seed, rows)
        draws = _draws(whole)
        for tick, place, card in draws:
            fell.add(card)
            if card == "card_drought":
                without = _run(seed, tuple(c for c in rows if c.id != card))
                top = max(whole.fixtures.get("season_spell_draw"))
                assert world_q.season_spell(whole, place, tick) == top
                assert world_q.season_spell(without, place, _harvest_from(without, tick)) < top, "a year already poor is not made poorer: the card never falls on one"
            elif card == "card_granary_rot":
                lost = [e for e in whole.log if e.kind == "stores.changed" and e.emitted_at == tick and fell_from(whole, e, place)]
                assert lost, (seed, tick, place)
            elif card in ("card_hard_winter", "card_river_up"):
                fallen = {c.id for c in whole.log if c.kind in tensions.CARD_KINDS and any(o.predicate.endswith(card) for o in c.observed)}
                # the next card at the same place names the last one as what came before it (`loop/matter.py`, `prior`): that is the deck's own record, no write of this card's
                assert fallen and not any(fallen & set(e.causes) for e in whole.log if e.kind not in tensions.CARD_KINDS), "it writes nothing: the roads read it back"
            else:
                worn = [whole.sites[e.changes[0].subject].rung for e in whole.log if e.kind == "condition.worn" and e.emitted_at == tick and card_cause(whole, e)]
                assert any(place in {r, *world_q.ancestry(whole, r)} for r in worn), (seed, tick, place)
    assert fell == set(ROWS), "every card falls at some seed"


def card_cause(w, e) -> bool:
    cards = {c.id for c in w.log if c.kind in tensions.CARD_KINDS}
    return any(c in cards for c in e.causes)


def fell_from(w, e, place) -> bool:
    return card_cause(w, e) and place in {e.changes[0].subject, *world_q.ancestry(w, e.changes[0].subject)}
