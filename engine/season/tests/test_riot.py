"""v16 B38.84 (the design B38.51, `U5d_SE` edit 3; A-56, A-81): THE `riot` ROW, on a hand-built town. Lane: the season loop.

The town is `harness/scarce.py::governed`'s hungry settlement (its populace ONE COHORT) with a seat at the settlement itself and five Sites there. The populace went short
at the last MATTER, so `queries/world_q.py::riot_place` names the settlement and the `restive` term stamps it `Restive`, the class
`riot` forms on. The band is planted (`loop/resolve.py::degree_of`), so each test asks the real fold what each band writes and emits.
"""
from __future__ import annotations

import pytest

from ..data.fixtures import DEFAULT_FIXTURES
from ..data.matrix import WriteClass
from ..data.requires import Observation
from ..data.rosters import HUNGER_BEGAN, HUNGER_ENDED
from ..decision import assemble
from ..decision.options import opening_set
from ..harness import scarce as S
from ..loop import resolve as _resolve_mod
from ..loop.driver import SeasonDriver, mint_token
from ..queries import world_q
from ..seam.wrappers.sigma import contest_input
from .test_cr56_matter_stamped import _witnessed
from ..state.carriers import Act, Event, Office, Site, Tenure
from ..state.ids import ROOT

TOWN_SEAT = "off_town_bailiff"
# Five Sites at the town [JUSTIFIED: test-fixture conditions, not game values -- distinct, so the Site the fold chooses (the highest) is one of them by its condition]
SITES = (("s_wall", "garrison", 900), ("s_hall", "dwelling", 700), ("s_row", "dwelling", 500), ("s_byre", "dwelling", 300), ("s_hut", "dwelling", 100))


def _town(short: bool = True, walled: bool = True, fixtures=DEFAULT_FIXTURES, hunger: bool = True, asked: bool = True):
    """The hungry town, a seat at the settlement held by the steward, five Sites there (the garrison only if `walled`), and, if `short`, the populace gone
    short of grain at the last MATTER."""
    w = S.governed(0, fixtures)
    w.offices[TOWN_SEAT] = Office(TOWN_SEAT, "Bailiff of the Hungry Town", S.HUNGRY, ["issue"], faction=S.GOVERNING_FACTION)
    w.add_tenure(Tenure("t_town_seat", S.STEWARD, TOWN_SEAT, "hold", 0))
    for sid, kind, cond in SITES:
        if walled or kind != "garrison":
            w.sites[sid] = Site(sid, S.HUNGRY, kind, condition=cond)
    if short:
        w._subsistence_shortfall[S.POPULACE] = {"grain": 15}      # what MATTER writes of a crowd that went short (v19 OWN HUNGER)
    if hunger:
        w.log.append(Event("e_hunger", HUNGER_BEGAN, [], [ROOT], emitted_at=w.tick, observed=(Observation(S.HUNGRY, "hunger", "starving"),)))
    if asked:                                                     # it asked its lord, the letter reached the steward, and a season has gone by
        d = SeasonDriver(w)
        out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id="a_ask", actor=S.POPULACE, verb="petition", payload={"record": "rec_ask", "subject": S.HUNGRY, "to": S.STEWARD, "from": S.HUNGRY})],
                        contest_max_depth=w.fixtures.get("contest_max_depth"))
        w.log.extend(out)
        _witnessed(w, d, out)
        w.tick += 1
    return w


def _riots(w, pid) -> list:
    """Every `riot` Candidate `pid` forms, over every question `questions_for` hands him."""
    p = w.persons[pid]
    return [c for q in world_q.questions_for(w, p) for c in opening_set(p, assemble(p, q, 12), q, w.fixtures) if c.verb == "riot"]


def _fold(w, band, monkeypatch):
    monkeypatch.setattr(_resolve_mod, "degree_of", lambda *a, _b=band, **k: _b)
    d = SeasonDriver(w)
    out = d.resolve(mint_token(w, WriteClass.ACTS), [Act(id=f"a_riot_{band}", actor=S.POPULACE, verb="riot", payload={"subject": S.HUNGRY})],
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return [e.kind for e in out]


def test_a_short_cohort_riots_at_its_town_and_each_band_writes_its_cell(monkeypatch):
    """Formation: the short populace forms `riot` on ONE place, the settlement its nearest seat sits at; fed, it forms none, and the steward (not short)
    forms none. The fold, band by band: Overwhelming and Success lower exactly one Site (the highest) and emit `riot.made`; Partial writes nothing and emits `riot.made`;
    Failure lowers the cohort's body to the next body floor beneath it and emits `riot.put_down`. Each band also moves the world's turmoil by exactly one."""
    w = _town()
    assert world_q.riot_place(w, w.persons[S.POPULACE]) == S.HUNGRY
    assert {c.operands.get("subject", c.subject) for c in _riots(w, S.POPULACE)} == {S.HUNGRY}, "the cohort's riot does not form on the one place"
    assert _riots(_town(short=False), S.POPULACE) == [] and _riots(w, S.STEWARD) == [], "control failed -- a man not short forms a riot"
    floors = sorted(int(f) for f in w.fixtures.get("band_floors")["body"].values())
    checked = 0
    for band, kinds in (("Overwhelming", ["riot.made"]), ("Success", ["riot.made"]), ("Partial", ["riot.made"]), ("Failure", ["riot.put_down"])):
        w = _town()
        before = {s: w.sites[s].condition for s, _k, _c in SITES}
        body = w.persons[S.POPULACE].body
        turmoil = world_q.clock(w, "turmoil")
        assert _fold(w, band, monkeypatch) == kinds, band
        moved = {s for s in before if w.sites[s].condition != before[s]}
        if band in ("Overwhelming", "Success"):
            assert moved == {"s_wall"} and w.sites["s_wall"].condition < before["s_wall"], (band, moved)
        else:
            assert moved == set(), (band, moved)
        expect = max(f for f in floors if f < body) if band == "Failure" else body
        assert w.persons[S.POPULACE].body == expect, (band, w.persons[S.POPULACE].body)
        assert world_q.clock(w, "turmoil") == turmoil + 1, band
        checked += 1
    assert checked >= 4


def test_a_crowd_asks_before_it_riots_and_rises_once_for_each_hunger(monkeypatch):
    """v19 OWN HUNGER (RISING, part 1). No rising where the town reads no hunger, before the crowd has asked, or in the season it asked; once it has risen, won or put down,
    none again over the same hunger; a plea still standing into a new hunger counts after a season of it. CONTROL: the same town, asked a season ago, rises."""
    pop = lambda w: world_q.riot_place(w, w.persons[S.POPULACE])
    assert pop(_town()) == S.HUNGRY
    assert pop(_town(hunger=False)) is None and pop(_town(asked=False)) is None and pop(_town(short=False)) is None
    w = _town()
    w.tick -= 1
    assert pop(w) is None, "it rose in the season it asked"
    w = _town()                                                   # the hunger is a season old, the plea is this season's
    w.log.append(Event("e_old", HUNGER_BEGAN, [], [ROOT], emitted_at=-1, observed=(Observation(S.HUNGRY, "hunger", "starving"),)))
    w.tick = 0
    assert pop(w) is None, "asked this season"
    w = _town()
    del w.records["rec_ask"]                                      # no plea stands: answered, or the paper gone
    assert pop(w) is None, "nothing unanswered"
    for band in ("Success", "Failure"):
        w = _town()
        _fold(w, band, monkeypatch)
        assert pop(w) is None, band
    w = _town()
    w.sites.clear()                                               # nothing to wear: the fold refuses it, and that was its try
    assert _fold(w, "Success", monkeypatch) == ["riot.refused"] and pop(w) is None
    w = _town()
    w.log.append(Event("e_fed", HUNGER_ENDED, [], [ROOT], emitted_at=w.tick, observed=(Observation(S.HUNGRY, "hunger", "fed"),)))
    assert pop(w) is None, "the hunger is over"
    w.tick += 1
    w.log.append(Event("e_hunger_2", HUNGER_BEGAN, [], [ROOT], emitted_at=w.tick, observed=(Observation(S.HUNGRY, "hunger", "starving"),)))
    w.tick += 1
    assert pop(w) is None, "the old plea has not stood a whole season of the new hunger"
    w.tick += 1
    assert pop(w) == S.HUNGRY, "a plea still standing is a plea"
    _fold(w, "Success", monkeypatch)                              # once a hunger, not once ever
    assert pop(w) is None
    w.log.append(Event("e_fed_2", HUNGER_ENDED, [], [ROOT], emitted_at=w.tick, observed=(Observation(S.HUNGRY, "hunger", "fed"),)))
    w.tick += 1
    w.log.append(Event("e_hunger_3", HUNGER_BEGAN, [], [ROOT], emitted_at=w.tick, observed=(Observation(S.HUNGRY, "hunger", "starving"),)))
    w.tick += 2
    assert pop(w) == S.HUNGRY, "it rose over the last hunger and may over this one"


def test_the_walls_of_the_place_weigh_on_the_riot(monkeypatch):
    """`garrison`: the riot's obstacle lists `garrison_step x fortification_of(place)` at a walled town and nothing at an unwalled one, and nothing at `garrison_step` 0
    (the control and the revert); `sabotage` (another row on a Site of the town) never lists it. A Success at a place with no Site is refused at the write (B38.51 STOPS-IF)."""
    raw = lambda w, verb="riot", subject=S.HUNGRY: dict((n, v * s) for n, v, s in contest_input(w, [S.POPULACE], verb=verb, subject=subject).obstacle_operands).get("garrison", 0.0)
    walled = _town()
    assert world_q.fortification_of(walled, S.HUNGRY) > 0 and raw(walled) == world_q.fortification_of(walled, S.HUNGRY) * walled.fixtures.get("garrison_step") > 0
    assert raw(_town(walled=False)) == 0.0 and raw(_town(fixtures=DEFAULT_FIXTURES.sweep("garrison_step", 0.0))) == 0.0
    assert raw(walled, verb="sabotage", subject="s_wall") == 0.0
    bare = _town()
    bare.sites.clear()
    assert _fold(bare, "Success", monkeypatch) == ["riot.refused"]


def test_a_riot_under_a_governing_seat_wears_a_site_beneath_its_place(monkeypatch):
    """The built realm's seats sit on territories and its Sites on the hearths and settlements beneath them (build_realm(0): 0 of 34 offices have a Site at their own
    rung): a Success at the place wears the Site of a rung CONTAINED in it, not `riot.refused`. Control: with the same Site on a rung not contained in the place it is refused."""
    from ..state.carriers import Tenure as _T
    seen = 0
    for contained in (True, False):
        w = _town()
        w.sites.clear()
        w.sites["s_hearth"] = Site("s_hearth", "r_hearth", "dwelling", condition=500)
        if contained:
            w.add_tenure(_T("t_contain_hearth", "r_hearth", S.HUNGRY, "contain", 0))
        kinds = _fold(w, "Success", monkeypatch)
        if contained:
            assert w.sites["s_hearth"].condition < 500 and "riot.made" in kinds, (w.sites["s_hearth"].condition, kinds)
        else:
            assert w.sites["s_hearth"].condition == 500 and "riot.refused" in kinds, (w.sites["s_hearth"].condition, kinds)
        seen += 1
    assert seen == 2
