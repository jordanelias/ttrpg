"""Strife decks S1: the kinds of trouble read off the world and its log. Every test asks a world something happened in, and none runs a season."""
from __future__ import annotations

from ..boot.realm import build_realm
from ..data.rosters import TROUBLE_KINDS
from ..loop.driver import SeasonDriver
from ..queries import world_q as W
from ..state.carriers import Act, Claim, Event
from ..state.ids import ROOT
from .test_b23_08_09_18_won_fold import FIELD, MARCHER, MARCHER_SEAT
from .test_cp_t09_declare import OWN
from .test_march import _contested, _fold_one, _march_act, _patch_won, build_realm as march_realm
from .test_town_fed import _barrier

LORD_SEAT = "off_lord_terr_T12"


def _of(rows, kind) -> list:
    return [t for t in rows if t.kind == kind]


def _lay_down(w, seat):
    """The holder of `seat` gives it up, by their own act."""
    who = W.hold_force(w, seat).subject
    for e in _fold_one(w, Act(f"a_laid_down_{seat}", who, "release", payload={"subject": seat})):
        w.log.append(e)
    return who


def test_an_occupied_town_that_starves_names_who_keeps_the_food_from_it(monkeypatch):
    """The army that took the town shuts its roads: the town goes hungry, and that hunger's keeper is the army's house. Reading it changes nothing."""
    _patch_won(monkeypatch)
    w = _contested(march_realm(0))
    for e in _fold_one(w, _march_act(MARCHER, FIELD, MARCHER_SEAT)):
        w.log.append(e)
    assert not _of(W.every_trouble(w), "hunger") and not _of(W.every_trouble(w), "kept_from_food"), "the control: the town is fed"
    for kind in W.demanded(w, FIELD):
        w.rungs[FIELD].stores[kind] = 0
    monkeypatch.setattr(W, "SITE_YIELD", {})
    began = w.tick
    _barrier(w, SeasonDriver(w))
    before = w.content_hash()
    rows = W.every_trouble(w)
    (hunger,), (kept,) = ([t for t in _of(rows, k) if t.place == FIELD] for k in ("hunger", "kept_from_food"))
    assert kept.sides == (OWN,) and kept.opened == hunger.opened and W.trouble_over(w, kept, rows) == hunger
    assert W.trouble_over(w, hunger, rows) is None or W.trouble_over(w, hunger, rows).kind == "occupation"
    assert W.past_line(hunger, began) and not W.past_line(kept, began) and W.past_line(kept, began + 1), "a hunger is told at once, and who keeps it up only once it has stood"
    assert w.content_hash() == before
    (held,) = _of(rows, "occupation")
    first = w.log[0]
    war = held._replace(kind="civil_war", place=None, sides=held.sides[::-1], opened=first.id, opened_season=first.emitted_at)
    assert W.trouble_over(w, held, [war, *rows]) == war, "the two powers are at war, and the town one took from the other is part of it"
    assert W.trouble_over(w, held, [war._replace(sides=(held.sides[0], "fac_guilds")), *rows]) != war, "the control: a war with somebody else"
    assert W.trouble_over(w, held, [war._replace(closed=first.id, closed_season=first.emitted_at), *rows]) != war, "the control: a war already over"
    before_it = hunger._replace(place=W.enclosing_territory(w, FIELD), opened=first.id, opened_season=first.emitted_at)      # another hunger, standing already, on ground of the same power
    assert W.strife_of(w, hunger, [war, before_it, hunger]) == before_it, "one power's hungers are one strife, of their own kind, beside the war"
    assert W.strife_of(w, hunger, [war, before_it._replace(place="set_alt_1"), hunger]) == hunger, "the control: a hunger on another power's ground"
    lord = next(p for p in w.persons.values() if not p.is_cohort and p.id != MARCHER)
    lord.ledger[:] = [Claim("c_later", lord.id, MARCHER, "army.arrived", True, held.opened_season + 1, "told_by", 90, "own")]
    assert W.troubles_known(w, lord, [held]) == [], "word of another march by the same commander was taken for this one"
    lord.ledger.append(Claim("c_this", lord.id, FIELD, "army.arrived", True, held.opened_season + 1, "told_by", 90, "own"))
    assert W.troubles_known(w, lord, [held]) == [(held, held.opened_season + 1)]


def test_nobody_knows_of_a_hunger_before_they_have_heard(monkeypatch):
    w = _contested(march_realm(0))
    lord = w.persons[W.governing_hold(w, FIELD).subject]
    monkeypatch.setattr(W, "SITE_YIELD", {})
    for r in w.rungs.values():
        r.stores = {k: 0 for k in (r.stores or {})}
    _barrier(w, SeasonDriver(w))
    rows = [t for t in W.every_trouble(w) if t.kind == "hunger" and t.place == FIELD]
    lord.ledger[:] = [Claim("c_other", lord.id, "set_s_001", "shortfall:grain", 3, w.tick, "told_by", 90, "own")]
    assert rows and W.troubles_known(w, lord, rows) == []
    lord.ledger.append(Claim("c_word", lord.id, FIELD, "shortfall:grain", 3, w.tick, "told_by", 90, "own"))
    assert W.troubles_known(w, lord, rows) == [(rows[0], w.tick)]


def test_a_chair_laid_down_is_empty_until_it_is_filled_and_half_a_lands_chairs_are_counted():
    w = build_realm(0)
    assert not _of(W.every_trouble(w), "empty_chair"), "a post nobody ever filled is no empty chair"
    _lay_down(w, LORD_SEAT)
    (chair,) = _of(W.every_trouble(w), "empty_chair")
    assert chair.sides == (LORD_SEAT,) and chair.closed is None and W.deadline_of(w, chair) == w.tick
    assert not _of(W.every_trouble(w), "seats_unfilled"), "one chair is not most of them"
    line = TROUBLE_KINDS["seats_unfilled"].line
    land = W.enclosing_territory(w, w.offices[LORD_SEAT].rung)
    held = [s for s, o in w.offices.items() if o.rung == land and s != LORD_SEAT and W.hold_force(w, s) is not None]
    assert len(held) >= line["least"], "premise: the land has more chairs to empty"
    for seat in held:
        _lay_down(w, seat)
    assert [t.place for t in _of(W.every_trouble(w), "seats_unfilled")] == [land]


def test_a_thing_that_comes_again_is_one_spell_until_the_seasons_forget_it():
    """Taken from in seasons 0, 2 and 3: twice in four seasons from season 2, once more is the same spell, and it is over once only one of them is left in the four."""
    hits = [Event(id=f"e{n}", kind="requisition.taken", changes=[], causes=[ROOT], emitted_at=n) for n in (0, 2, 3)]
    line = {"many": 2, "within": 4}
    (spell,) = W._many("uneven_levy", FIELD, (), hits, line, 5)
    assert (spell.opened_season, spell.closed_season) == (2, None)
    assert W._many("uneven_levy", FIELD, (), hits, line, 6)[0].closed_season == 6
    assert W._many("uneven_levy", FIELD, (), hits[:1], line, 5) == []
