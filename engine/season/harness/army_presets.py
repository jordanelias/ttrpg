"""PRESET ORDERS OF BATTLE FOR THE FACTIONS NOBODY PLAYS (ED-IN-0306 phase 5c).

    from engine.season.harness.army_presets import install
    kinds = install(w, ["fac_valorsmark", "fac_hafenmark"])         # {faction: the event kinds the fold produced}

A faction with no player still needs an army when the battle looks for one. `install` gives it the one the module's
doctrine builds from what it can raise (`modules/mass_battle/troop_types/presets.py`, reached by the `mass_battle.army_preset`
row): the faction's leader mints the army, then gives the same six commands a player would -- `recruit`, `form_unit`,
`assign_troops` -- through the real fold, so every limit (the cohort's cap, the Site, who governs the cohort)
is the verbs' own and a refusal is a refusal. THE PLAN is deterministic: it draws nothing. THE RESULT is not the plan's alone (B22.27): its commands are the army verbs, which are drawn
on the commander's `command` (B22.21, B22.26), so each folded command lands as its band says, and the same plan gives the same army only at the same seed.

⚠ THIS IS `Fixtures armies_at_build`'s `mustered` ARM (B22.23): `boot/realm.py::build_realm`'s last step calls it for `mustered`, and for `empty` with `organise=False` (the empty army each faction's first waging leader
mints, to be raised by the commander's own acts). Shipped `off`, so nothing calls it and no seeded run moves; any other caller (a test, a probe) gives the one line of its own.

⚠ IT SPENDS NO PERSON'S BUDGET. The commands are folded directly, between seasons, as the hand-built acts the army verbs
are (`loop/effects_army.py`), not offered through DELIBERATE. That is the difference from the menu's `callback`, which a
client uses within a season. NAMED LIMITS: who marches where is MB-08's, so the army exists and does not yet move itself;
a realm with no barracks, range or stable raises levy alone, which holds a line and cannot press an attack.
"""
from __future__ import annotations

from typing import Iterable, Optional

from engine.substrate import composition

from ..data.matrix import WriteClass
from ..data.rosters import FACTION_BY_PROP
from ..loop.driver import SeasonDriver, mint_token
from ..loop.effects_information import _army_mintable
from ..queries import world_q
from ..queries.inputs import ArmyPresetQuery
from ..state.carriers import Act
from . import military_menu

__all__ = ["install", "plan_for"]


def _fold(w, driver: SeasonDriver, act: Act) -> list:
    """One hand-built act through RESOLVE, its Events appended to the log as the season loop appends a round's. The world's
    step and freeze are put back, since this runs between seasons and not inside one."""
    step, frozen = w.step, w.frozen
    try:
        ev = driver.resolve(mint_token(w, WriteClass.ACTS), [act], 2)
        w.log.extend(ev)
    finally:
        w.step, w.frozen = step, frozen
    return [e.kind for e in ev]


def _commander(w, faction: str) -> Optional[str]:
    """The first leader of `faction` (id order) who may mint its army, or None."""
    empty = military_menu._empty_army(faction)
    return next((p for p in world_q.leaders(w, faction) if _army_mintable(w, p, empty)), None)


def plan_for(w, who: str, doctrine: str = "balanced") -> tuple:
    """The commands the doctrine gives the faction `who` commits to, now, `((verb, payload), ...)`, without folding any: the cohorts it
    may raise are those one of `who`'s seats may levy (B21.59). Every army already in the world counts against the cohorts: the plan is
    for an army that does not exist yet. `doctrine` is the one the army is raised in (a key of `references/troops.yaml: doctrines`)."""
    return composition.require(world_q.ARMY_PRESET)(ArmyPresetQuery(
        world_q.faction_holding(w, who), military_menu.cohorts_raisable(w, who), w.fixtures.get("condition_scale"),
        world_q.other_army_records(w, ""), doctrine))


def install(w, factions: Optional[Iterable[str]] = None, strategy: str = "line", organise: bool = True, doctrine: str = "balanced") -> dict:
    """Mint and organise an army for each faction in `factions` (default: every faction the world holds a Proposition for)
    that has none and has a leader who may mint one; `organise=False` mints the empty army and gives it no command (`armies_at_build: empty`); `doctrine` is the one each leader's `create_record` names (B22.32: the world-gen arm names one for every faction, `balanced` -- which a leader picks for himself is the chooser's, on cells CHAR owns, and none is authored). Returns `{faction: (event kind, ...)}` for the factions it acted for,
    in the order the commands were folded; a faction with no army, no leader or nothing it can raise is absent. Mutates
    `w` through the fold only."""
    driver = SeasonDriver(w)
    out: dict = {}
    for faction in (list(factions) if factions is not None else sorted(f for f in FACTION_BY_PROP if f in w.propositions)):
        if faction not in FACTION_BY_PROP or world_q.army_of(w, faction) is not None:
            continue
        who = _commander(w, faction)
        if who is None:
            continue
        commands = plan_for(w, who, doctrine) if organise else ()
        if organise and not commands:
            continue                                     # nothing to raise: no empty army is minted for nothing
        kinds = _fold(w, driver, military_menu.act_for(w, who, "create_record", strategy=strategy, doctrine=doctrine))
        rid = world_q.army_of(w, faction)
        if rid is None:                                  # the mint was refused; the kinds say why
            out[faction] = tuple(kinds)
            continue
        for verb, payload in commands:
            kinds += _fold(w, driver, military_menu.act_for(w, who, verb, **payload))
        out[faction] = tuple(kinds)
    return out
