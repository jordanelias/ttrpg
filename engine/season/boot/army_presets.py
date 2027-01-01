"""PRESET ORDERS OF BATTLE FOR THE FACTIONS NOBODY PLAYS (ED-IN-0306 phase 5c), and the one builder of an army command.

It is in `boot/` because `build_realm` runs it (`armies_at_build`): game code imports no instrument (`04` PART D row 53). `harness/military_menu.py`
(the menu a client is shown) and `harness/army_presets.py` import it from here.

    from engine.season.boot.army_presets import install
    kinds = install(w, ["fac_valorsmark", "fac_hafenmark"])         # {faction: the event kinds the fold produced}

A faction with no player still needs an army when the battle looks for one. `install` gives it the one the module's
doctrine builds from what it can raise (`modules/mass_battle/troop_types/presets.py`, reached by the `mass_battle.army_preset`
row): the faction's leader mints the army, then gives the same six commands a player would -- `recruit`, `form_unit`,
`assign_troops` -- through the real fold, so every limit (the cohort's cap, the Site, who governs the cohort)
is the verbs' own and a refusal is a refusal. THE PLAN is deterministic: it draws nothing. THE RESULT is not the plan's alone (B22.27): its commands are the army verbs, which are drawn
on the commander's `command` (B22.21, B22.26), so each folded command lands as its band says, and the same plan gives the same army only at the same seed.

⚠ `Fixtures armies_at_build`: `mustered`, which ships, is `written_armies` below (v19 ARMIES), NOT this `install`. `empty` calls `install` with `organise=False` (the empty army each faction's first waging
leader mints, to be raised by his own acts), and `install` whole is what a harness or a test uses to raise the planner's army through the verbs.

⚠ IT SPENDS NO PERSON'S BUDGET. The commands are folded directly, between seasons, as the hand-built acts the army verbs
are (`loop/effects_army.py`), not offered through DELIBERATE. That is the difference from the menu's `callback`, which a
client uses within a season. NAMED LIMITS: who marches where is MB-08's, so the army exists and does not yet move itself;
a realm with no barracks, range or stable raises levy alone, which holds a line and cannot press an attack.
"""
from __future__ import annotations

import hashlib
import math
from fractions import Fraction
from typing import Any, Iterable, Optional

from engine.substrate import composition

from ..data.geography import area_of
from ..data.rosters import ARMY_VERBS, FACTION_BY_PROP, SITE_KINDS
from ..data.verbs import VERB_TABLE
from ..decision.options import exercisable_seats
from ..loop.driver import SeasonDriver
from ..loop.effects_information import _army_mintable
from ..queries import world_q
from ..queries.inputs import ArmyCommand, ArmyPresetQuery
from ..queries.world_q import faction_holding
from ..state.carriers import Act
from ..state.gate import may_levy

__all__ = ["install", "written_armies", "STARTING_ARMIES", "plan_for", "act_for", "cohorts_raisable"]


#: v19 ARMIES: THE ARMY EACH POWER BEGINS WITH, written and not diced. `{faction: (the seat whose holder commands it, men, the land its people live on)}`; `None` is every cohort the faction
#: may raise. A great power's is within the ruled field of 5,000 to 10,000 and under its peace strength (a quarter of its people under arms); a small power's is the least an army is, a
#: thousand (ED-MB-0101), even where its land gives only half that at peace strength (the Church's one town). The Löwenritter hold no land and are filled from the people about their house,
#: T1, which their Grand Master may levy. A faction not named (Altonia, Schoenland, Guilds, Restoration, Faction X) has no people in this world and no army. [ASSUMPTION; Jordan to correct]
STARTING_ARMIES = {
    "fac_valorsmark": ("off_king", 10000, None),  # [DECLARED-DIVERGENCE: a written size, Jordan to correct]
    "fac_varfell": ("off_duke_varfell", 6000, None),  # [DECLARED-DIVERGENCE: a written size, Jordan to correct]; 8,000 until Halvardshelm went to Hafenmark (ED-SE-0120): a quarter of the people left is 6,500
    "fac_hafenmark": ("off_duchess_hafenmark", 5000, None),  # [DECLARED-DIVERGENCE: a written size, Jordan to correct]
    "fac_church_of_solmund": ("off_senior_inquisitor", 1000, None),  # [DECLARED-DIVERGENCE: a written size, Jordan to correct]
    "fac_löwenritter": ("off_grand_master", 1000, "terr_T1"),  # [DECLARED-DIVERGENCE: a written size, Jordan to correct]
}
#: The men a written unit holds, and no army is under three units (ED-MB-0101). [ASSUMPTION; Jordan to correct]
UNIT_MEN = 2000  # [DECLARED-DIVERGENCE: a written unit size, Jordan to correct]


#: The army verbs a SEAT licenses (`verb_table.yaml`: eligibility `remit:dispatch`, B21.59): the act names the seat it is exercised through.
#: Derived from the row's own column, never from a verb name (`recruit` and `discharge_troops` today).
_SEATED_VERBS = frozenset(v for v in ARMY_VERBS if VERB_TABLE[v].eligibility == ("remit:dispatch",))


def _levy_seats(w, person: str, verb: str = "recruit") -> tuple:
    """The seats `person` may exercise `verb` through, in his Tenure order: `decision/options.py::exercisable_seats`, the one owner
    of *which seats grant this* (what `seat_of` reads for a computed act), so the menu's acts are admitted as a chooser's would be."""
    p = w.persons.get(person)
    return exercisable_seats(p, VERB_TABLE[verb]) if p is not None else ()


def _levy_seat(w, person: str, faction: str, cohort: Optional[str], verb: str = "recruit") -> Optional[str]:
    """The seat `person` levies `cohort` through: the first of his seats that `may_levy` it, else his first seat, else None."""
    seats = _levy_seats(w, person, verb)
    return next((s for s in seats if may_levy(w, person, s, cohort, faction)), seats[0] if seats else None)


def cohorts_raisable(w, person: str) -> tuple:
    """`((cohort id, weight, {site kind: best condition}), ...)` for each cohort `person` may raise for the faction he commits to, in id order: `world_q.levy_cohorts`, the one owner (the
    menu lists no row the fold refuses for want of a seat)."""
    return world_q.levy_cohorts(w, person)


def _empty_army(faction: str, strategy: str = "line", doctrine: str = "balanced") -> dict:
    """The content an army is minted with (`_army_mintable` checks it is well formed and empty). The key set is
    `rosters.yaml: record_kinds.army`; `line` is the neutral strategy, which `order_unit` changes; the commander's `create_record` names the doctrine (B22.32: a key of `references/troops.yaml: doctrines`)."""
    return {"faction": faction, "strategy": strategy, "trained": (), "units": (), "commander_post": None, "doctrine": doctrine, "footing": "peace"}


def act_for(w, actor: str, verb: str, **payload: Any) -> Act:
    """The Act that gives one army command. `verb` is `create_record` (mint the faction's empty army; the payload may name its
    `strategy` and its `doctrine`) or one of the six army verbs, whose payload is the command (`recruit`: cohort, troop_type, count;
    `form_unit`: name, troop_type, role?; `assign_troops`: name, cohort, count (negative releases); `order_unit`: name and
    any of role, posture, target, standing_orders (`((trigger, behaviour[, ally]), ...)` from `menu`'s `vocabulary`), post, officer (one of `menu`'s `officers`), or strategy alone, or
    `commander_post` alone (one of `menu`'s `commander_posts`); `disband_unit`: name; `discharge_troops`: cohort,
    troop_type, count). The army is the actor's faction's. `recruit` and `discharge_troops` carry `via`: the actor's seat that may levy the cohort. The id is derived from the tick, the actor, the verb and the
    payload (the same command gives the same id; folding it twice applies it twice). Builds, does not check: the fold's refusals are the check."""
    faction = faction_holding(w, actor)
    if verb == "create_record":
        home = world_q.home_of(w).get(actor)
        rid = f"army_{faction}_{w.tick}"
        while rid in w.records:                       # a dead holder's army is still a Record; never overwrite it
            rid += "_"
        body = {"record": rid, "kind": "army", "rung": home,
                "subject_matter": _empty_army(faction, payload.get("strategy", "line"), payload.get("doctrine", "balanced"))}
    elif verb in ARMY_VERBS:
        rid = world_q.army_of(w, faction)
        if rid is None:
            raise ValueError(f"{faction!r} has no army to {verb}: mint one first")
        body = {"subject": rid, **payload}
    else:
        raise ValueError(f"{verb!r} is not an army command (known: create_record, {', '.join(sorted(ARMY_VERBS))})")
    if verb in _SEATED_VERBS:                         # B21.59: a levy is exercised through a seat (`verb_table.yaml`: `remit:dispatch`)
        via = _levy_seat(w, actor, faction, payload.get("cohort"), verb)
    else:
        via = None
    key = hashlib.sha1(repr((w.tick, actor, verb, sorted(body.items(), key=lambda kv: kv[0]))).encode()).hexdigest()[:10]
    return Act(id=f"mil_{key}", actor=actor, verb=verb, payload=body, via=via)


def _fold(w, driver: SeasonDriver, act: Act) -> list:
    """One hand-built act through RESOLVE between seasons (`SeasonDriver.fold_between`); `w` is the driver's world."""
    return driver.fold_between(act)


def _commander(w, faction: str) -> Optional[str]:
    """The first leader of `faction` (id order) who may mint its army, or None."""
    empty = _empty_army(faction)
    return next((p for p in world_q.leaders(w, faction) if _army_mintable(w, p, empty)), None)


def plan_for(w, who: str, doctrine: str = "balanced") -> tuple:
    """The commands the doctrine gives the faction `who` commits to, now, `((verb, payload), ...)`, without folding any: the cohorts it
    may raise are those one of `who`'s seats may levy (B21.59). Every army already in the world counts against the cohorts: the plan is
    for an army that does not exist yet. `doctrine` is the one the army is raised in (a key of `references/troops.yaml: doctrines`)."""
    return composition.require(world_q.ARMY_PRESET)(ArmyPresetQuery(
        world_q.faction_holding(w, who), cohorts_raisable(w, who), w.fixtures.get("condition_scale"),
        world_q.other_army_records(w, ""), doctrine))


def written_armies(w) -> None:
    """EACH POWER'S ARMY AS `STARTING_ARMIES` WRITES IT, every man in a unit (`armies_at_build: mustered`, `boot/realm.py::build_realm`'s last step). The seat's holder mints it through the fold with the
    task draw off; the men, the units and their orders are the army module's own steps, with no band. A seat nobody holds (a capped realm) gets none."""
    driver, module = SeasonDriver(w), composition.require(world_q.ARMY)
    by_type = world_q._module_of_role(world_q.ARMY_ORDER).by_type
    full = w.fixtures.get("condition_scale")
    drawn, w.fixtures = w.fixtures, w.fixtures.sweep("task_draw_arm", "off")
    try:
        for faction, (seat, men, land) in STARTING_ARMIES.items():
            held = world_q.hold_force(w, seat)
            if faction not in w.propositions or held is None:
                continue
            _fold(w, driver, act_for(w, held.subject, "create_record"))
            rid = world_q.army_of(w, faction)
            if rid is None:
                continue
            # A WRITTEN ARMY WAS DRILLED BEFORE THE GAME BEGAN: its cohorts are read as having every training ground, so it takes the doctrine's shares; only what is raised from now on needs a
            # Site standing. Held to the real Sites it would be levy, which never closes to contact. [ASSUMPTION; Jordan to correct]
            drilled = {kind: full for kind in SITE_KINDS}
            homes = world_q.residence_of(w)
            cohorts = tuple((c, p.weight, drilled) for c, p in sorted(w.persons.items()) if p.is_cohort and p.weight > 1 and (
                world_q.raisable_by(w, c, faction) if land is None else
                area_of(world_q.enclosing_territory(w, homes.get(c))) == area_of(land) and not any(t.kind == "oblige" and t.live for t in p.tenures)))     # not a man sworn to a seat: a guard stays at his door
            if not cohorts:
                continue
            enrolled = world_q.enrolled_men(w)                     # a man on an earlier army's roll is not raised twice
            share = min(Fraction(1), Fraction(men, sum(world_q.free_men(w, c, enrolled) for c, _wt, _s in cohorts)))
            rec = module(ArmyCommand({**w.records[rid].subject_matter, "footing": "war"}, "recruit",       # the step's war target is the whole of the cohorts, of which `share` is taken
                                     {"cohorts": cohorts, "full": full, "others": world_q.other_army_records(w, rid), "share": share}))
            totals = by_type(rec)
            units = {t: math.ceil(n / UNIT_MEN) for t, n in totals.items()}
            while units and sum(units.values()) < 3:
                units[max(units, key=lambda t: totals[t] / units[t])] += 1
            for t in sorted(units):
                for i in range(units[t]):
                    rec = module(ArmyCommand(rec, "form", {"name": f"{t}-{i + 1}", "troop_type": t}))
            rec = module(ArmyCommand(module(ArmyCommand(rec, "assign", {})), "order", {}))
            rec = {**rec, "units": tuple({k: v for k, v in u.items() if k != "drill"} for u in rec["units"])}      # as raised, neither raw nor trained (`ED-IN-0627`)
            w.records[rid].subject_matter = {**rec, "footing": "peace"}
    finally:
        w.fixtures = drawn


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
        kinds = _fold(w, driver, act_for(w, who, "create_record", strategy=strategy, doctrine=doctrine))
        rid = world_q.army_of(w, faction)
        if rid is None:                                  # the mint was refused; the kinds say why
            out[faction] = tuple(kinds)
            continue
        for verb, payload in commands:
            kinds += _fold(w, driver, act_for(w, who, verb, **payload))
        out[faction] = tuple(kinds)
    return out
