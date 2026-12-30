"""THE MASS-BATTLE PROVIDER -- the host adapter and the host INPUT BUILDER for the `mass_battle` module's
entry, `modules/mass_battle/massbattle.py::resolve_field` (plan position `31c`, A-25).

What is here is the HOST: the input builder `field_input` (`World` -> `queries/inputs.py::MassBattleInput`:
each side's member weights, the place, its fortification, each side's stance, the walls fixture) and the
adapter `resolve`, which keeps the PARTY-GAP refusals and the `Unopposed` branch, calls the module entry
the prize row names (`module_entry:`, registered in `manifest.MODULE_ENTRIES` from its composition row,
`entry: verb_call`, `verb: march`) and lifts what comes back. The fight itself -- the Armies, the terrain
row, the battle and its survivor-ratio grade -- is the module's, reached by string. `resolve` also asks
`settlements.provision` (a `query` entry, through `composition.require`) how many of each side's troops
its treasury can field (`field_provisioning`, `H-241`: OFF in a hand-built world, ON in the shipped (uncapped) realm). `loop/sides.py` is host too: it builds
the claimants the record's weights are read for.

⚠ **THE `claimants`/`subject`/`rung` SPLIT.**
`seam/contest.py`'s S39.1 is unconditional: *"claimant[] is PERSONS, ALWAYS. Not factions, not
units, not sides"*, and `seam/wrappers/sigma.py` types `subject` as sometimes naming something that is
NOT a person, so this module's shape needs no new seam-level concept: it reuses `subject` for the other
side's faction Proposition id and reads `rung` to scope that faction's `members` down to who is actually
PRESENT at the target, via `world_q.mustered` (`04 §C.5.1`'s own *"squad combat: the squad is
`members ∩ present-at-rung`"*). `claimants` is one side's already-resolved `PersonId[]` per
§C.5.1's *"sides = (faction_q.resolve(proj,A), faction_q.resolve(proj,B)) -- ONCE, before
provider.run"*. `loop/sides.py::sides_of`, dispatched on the PRIZE's own manifest `module` (never on
`a.verb`, and never on what the target looks like -- see that module's own docstring), builds the
`claimants`/`subject`/`rung` for this prize: the actor's own muster at the origin, the target
rung's holder faction (`queries/world_q.holder_faction_of`), and the target rung itself. `kill /
wound` and `tell` keep their two-claimant shape, through `sides_of`'s other branch.

⚠ **WHO ATTACKS, WHO DEFENDS, AND WHAT AN EMPTY DEFENDING SIDE MEANS ARE `march`'s OWN eligibility
and effects (`ED-IN-0279` clause (b), 2026-09-28)** -- an empty defending side
is `Unopposed` (the `Unopposed` branch in `resolve` below), never an auto-win manufactured here.

⚠⚠ **WHAT A GARRISON DOES TO THIS FIGHT IS READ HERE, AND THE READ IS ALL THIS MODULE ADDS (plan
position `20-iv`, `H-150`).** Jordan's ruling (planning round 2) fixed garrison STRENGTH as a Site's
`condition` field, and `queries/world_q.py::fortification_of` reads it. `resolve()` reads three facts
about the fight off the world and hands them on as plain values -- it decides none of what they do:
  * the TERRITORY the target sits in, `_territory_of` below: the nearest `territory`-kind rung up
    the target's ancestry, turned back into its geography row by `data/rosters.territory_id_of`
    (the one owner of that id relation, which `boot/realm.py` mints through);
  * its FORTIFICATION, `world_q.fortification_of` at the target;
  * each side's MORALE source, `_side_stance` below;
and one injected value: the `field_walls_dr` fixture (`H-150`). One more fact: the
attacking side's ORIGIN territory (`_origin_of`).
What a fortification DOES is `massbattle.resolve_field`'s and `terrain.py`'s: any positive value
makes the field A.9's `WALLS` row, whose one number (defender +3 DR) the engine applies to `Army.dr`
1:1 (an ASSUMPTION about the unit, `H-150`). The number is canon's, not invented here -- `None` in the
fixture leaves it where `terrain.py` authors it, and an int sweeps it -- which is why this
module may carry the read without deciding anything -- `seam/wrappers/combat.py` derives a party the same way and calls the
engine without deciding who picked the fight.

⚠ **`degree_of` (`seam/ladder.py`) GRADES THIS RESULT THROUGH A THIRD BRANCH RATHER THAN BY
MANUFACTURING A MARGIN (`ED-IN-0279` clause (a)).** The module returns each side's survivor share and its
`routed`/`conceded` flags and no verdict. What it grades is the four top-level `seam/ladder.py::FIELD_FLAGS` (and `unopposed`)
this function lifts, onto the bands `march` writes on (Won, Lost, Drawn, Unopposed, and Invested under a besiege)
(`seam/ladder.py::field_degree`). Manufacturing a `net`/`ob` from the survivor shares would have been the second resolver
S27.2 refuses; reading flags the module already reports is not that.

⚠ **NO NEW `sys.path` SEAM, AND NO IMPORT OF THE MODULE.** `resolve_field` is reached by STRING: the
composition row `mass_battle.resolve_field` (`references/module_contracts.yaml`) names it, the registrar
resolves it at driver construction into `MODULE_ENTRIES`, and `resolve` below looks it up there by the
role its prize row names -- `engine/` never imports module code. `PATH_SEAM_ALLOWED`
(`tests/valoria/test_engine_does_not_import_systems.py`) is empty and gains no entry: the moved closure's own
imports are dotted `modules.mass_battle.*`, a package, so it needs no path seam.
"""
from __future__ import annotations

import sys
import math
from dataclasses import dataclass, replace
from typing import Any, Callable, Optional

from engine.dice_engine.draw import H2, Draw, seeded
from engine.dice_engine.sigma_leverage import even_line, levels_to_net_sigma, opposed_ob, pool_of

# `providers` is imported by module, as combat.py and sigma.py do (see their notes on the manifest
# import order); the entry lookup is `_entry.py`'s, which imports `registrar` and `registry` the same way.
from ...manifest.providers import provider
from ...data.geography import geography
from ...data.rosters import SUBTREE_OCCUPATION_KINDS, require_use_site, territory_id_of
from ...data import rosters
from ...data.rosters import BESIEGE, DRAWN, INVESTED, LOST, MARCH_POSTURE_KEY, ORDER_RETREAT_KEY, STORM, UNOPPOSED, WON, require_member
from ...decision.decider import TERM_NAMES, decides_for, make_decider
from ...loop.sides import sides_of
from ...queries.inputs import SQUAD_ROWS, ArmyMuster, CommandRecord, FieldOrder, MassBattleInput, ProvisionInput, SquadInput, SquadMember
from ...queries import person_q
from ...queries.person_q import stance_toward
from ...queries import world_q
from engine.substrate import composition, troops as _troops
from ...state.carriers import Act, interior_of
from ...state.ids import draw_factory
from ...state.gate import seat_faction
import engine.season.seam.wrappers.pool as pool   # the module, not its names: a test replaces `pool.skill_score` under the builder (a `from . import pool` is a package edge, and a cycle)
from ._entry import entry_for, played_by
from ._estimate import rng_of, samples_of
from ..contest import nested_entry
from ..ladder import FIELD_FLAGS, field_degree, field_flags
from .combat import combat_input
from .edge import EDGE, site_edge_reads, site_net_sigma
from .sigma import ADVANTAGE_SOURCES, CAPABILITY, OFFICE

_PROVIDER = "mass_battle"
_HOME_UNIT = "townsfolk"      # the unit a defending army's record is read with where the town's own people and guard stand beside it (`_order_of_battle`)
_FIELD_ROLE = "mass_battle.resolve_field"        # the composition row whose entry `resolve` calls: the role a host names a decider for (`PlayHost.deciders`)
_PRIZE = "a field"      # the prize row this provider deals (`rosters.yaml`), `march`'s
FIELD_SITE = require_use_site("field")     # B19.70: `rosters.yaml: capability_use_sites`' site whose rows build a commander's and an officer's `CommandRecord`
COMMAND = "command"                         # the skill the site's `dice` row keys (`descriptor_registry.yaml: capabilities.rows.command`)
# CP-T04-08: the bands `field_estimate` shares out, in `sigma.odds_of`'s order -- the four `field_degree` grades a
# fought or unopposed field into (`Declared` is the band RESOLVE writes before anything is fought, not an ending; `Invested`
# fights no field).
ESTIMATE_BANDS = (WON, LOST, DRAWN, UNOPPOSED)
BELIEVED_DEFENDERS = "believed.defenders"    # B20.13: the one member id a believed defending line stands under (`members` keeps one per `weights` entry; nobody holds it)
# A result no field was fought for (an unopposed march, an invested garrison) carries the four flags all unset, so it is
# the field's shape for `degree_of` and `field_degree` reads its `unopposed`/`invested` marker first.
_NO_FLAGS = dict.fromkeys(FIELD_FLAGS, False)


def _territory_of(w: Any, rung: str) -> Optional[str]:
    """The geography territory id of the territory `rung` sits in, or `None`.

    The nearest `territory`-kind rung at or above `rung` (`world_q.enclosing_territory`, the one
    owner of that walk, over `world_q.ancestry`), read back to its geography row by
    `territory_id_of`. `None` -- no territory above, or one no geography row minted (a corpus
    fixture's) -- is `terrain_row_for_territory`'s no-modifier case, not a refusal."""
    return territory_id_of(world_q.enclosing_territory(w, rung))


def _side_stance(w: Any, pids: list) -> float:
    """A side's weight-mean stance toward its members' OWN faction, the season's morale carrier
    (`massbattle._morale_start`'s docstring says why it is this one).

    Each member's faction is `world_q.faction_holding`, the one owner of *which faction a person
    coheres under*, and the stance is `queries.person_q.stance_toward`, the one reader of a stance row
    (valence x weight, summed over the rows naming that referent). A member committed to no faction
    or to two reads `None` there and contributes zero -- `faction_holding`'s own *"NONE AND MANY BOTH
    RETURN None, AND NEITHER IS A DEFAULT"*.
    Weighted by `Person.weight` because `resolve_field` sizes the side by the same weights: a cohort
    of ten carries ten men's morale. An empty side reads 0."""
    total = 0
    acc = 0.0
    for pid in pids:
        p = w.persons.get(pid)
        if p is None:
            continue
        fac = world_q.faction_holding(w, pid)
        acc += p.weight * (stance_toward(p, fac) if fac is not None else 0.0)
        total += p.weight
    return acc / total if total else 0.0


def _origin_of(w: Any, pids: list) -> Optional[str]:
    """The geography territory id the attacking side marched FROM, or `None` (MB-05r).

    `contest()` hands this provider the target rung and never the origin, and no seam parameter is
    added for it: on the season path `loop/sides.py::sides_of` musters `claimants` at the actor's
    origin settlement (`world_q.mustered`, the settlement's subtree), so every claimant's home
    (`world_q.home_of`, read once) sits under that settlement and `_territory_of` reads the same
    territory for each. A side whose homes name no territory, or more than one (a caller passing a
    faction's whole membership), has no one origin and reads `None` -- the default, under which no
    crossing is derived."""
    homes = world_q.home_of(w)
    by_home: dict = {}                      # one `_territory_of` walk per distinct home, this call only
    found = set()
    for pid in pids:
        if pid not in homes:
            found.add(None)
            continue
        home = homes[pid]
        if home not in by_home:
            by_home[home] = _territory_of(w, home)
        found.add(by_home[home])
    return found.pop() if len(found) == 1 else None


def command_record(w: Any, person: Optional[str], via: Optional[str] = None, post: Optional[str] = None) -> Optional[CommandRecord]:
    """THE ONE HOST BUILDER OF A `CommandRecord` (B19.70, 27A-6; `27_MB_A` §2): what `person` brings to getting an order carried out, or `None` for a person `World`
    does not hold. It CALLS the one pool reader and the one edge reader and HOLDS NOTHING, so a commander and each unit's officer are the same function of a person:
      * `score`   -- `skill_score(w, p, "command")`, the held rank never below the untrained score (the `field` site's `dice` row keys the skill);
      * `addends` -- `pool.addends_of`, the registered addends' sum (practice only; the seat is a level and never a die, D-U1-01). Read at the verb `march`, the act
                     a commander's record is built for: a verb naming no skill has none to practise, so 0 until a verb names `command`;
      * `levels`  -- the `field` site's `edge` rows (Presence, Reason; `edge.site_net_sigma`) plus, for the commander, the `office` source's level of the seat the march is
                     made through (`via`: its `Office.modifier`, FOR him, `sigma.ADVANTAGE_SOURCES[OFFICE]`), summed as sigma. The module's `net_boost` caps the sum
                     (`soft_cap`). A seat declaring no modifier, an act through no seat and a seat `World` does not hold add nothing. An officer is built with `via` `None`;
      * `post`    -- the unit the commander rides with (the Record's `commander_post`), `None` for an officer and for the army's rear centre;
      * `fed_by`  -- `((use, role, key, side, value, contributed), ...)`, `sigma.py::_fed_by`'s shape: the dice row, each `edge` row that held, the seat's level.
    `pool_add`, `pool_floor` and the obedience task ride the INPUT raw (`field_input`), not the record. Reads `World`; writes nothing."""
    p = w.persons.get(person) if person is not None else None
    if p is None:
        return None
    fx = w.fixtures
    score = pool.skill_score(w, p, COMMAND)
    seat = w.offices.get(via) if via is not None else None
    level = None if seat is None else seat.modifier
    reads = site_edge_reads(p, FIELD_SITE)
    office = [] if level is None else ADVANTAGE_SOURCES[OFFICE](fx, {OFFICE: level})[0]
    fed = [(FIELD_SITE, "dice", COMMAND, "each", (p.capability or {}).get(COMMAND), score)]
    fed += [(FIELD_SITE, "edge", key, "each", value, levels_to_net_sigma(*ADVANTAGE_SOURCES[CAPABILITY](fx, {EDGE: ((row, key, value),)})))
            for row, key, value in reads]
    if office:
        fed.append((FIELD_SITE, OFFICE, via, "each", level, levels_to_net_sigma(office)))
    return CommandRecord(person=person, score=score, addends=pool.addends_of(w, p, "march"),
                         levels=site_net_sigma(w, p, FIELD_SITE) + levels_to_net_sigma(office), post=post, fed_by=tuple(fed))


def _fit(w: Any, p: Any, on_row: bool = False) -> float:
    """B22.33 (BS-5): HOW FIT a person fields -- a cohort's `body` over `condition_scale`, the scale a person is built at (`Person.body`), in `[0, 1]`; 1.0 for an individual (a cohort is a place's
    population, the body of many) and, `on_row` (the army path, whose unit rows carry the loss), under `aftermath.recuperation: on` (B22.04: the loss is already in `assigned`, and a body scaled as well would
    count it twice). A headcount side has no unit row, so its loss is only in the body and its fit is read whatever the arm. THE ONE EXPRESSION both callers read: `_order_of_battle`'s `fit` (the army path) and `field_input`'s `weights` (a headcount side), so a cohort at half body fields half its weight on both."""
    if not p.is_cohort or (on_row and _troops.aftermath()["recuperation"] == "on"):
        return 1.0
    return max(0.0, min(1.0, p.body / w.fixtures.get("condition_scale")))


def _fielded_weight(w: Any, p: Any) -> Any:
    """B22.33: the weight `p` fields, his `Person.weight` times `_fit` (the weight itself, its type kept, at fit 1.0)."""
    fit = _fit(w, p)
    return p.weight if fit == 1.0 else p.weight * fit


def _order_of_battle(w: Any, faction: Optional[str], side: list, actor: Optional[str] = None, via: Optional[str] = None, beside: tuple = ()) -> Any:
    """ED-IN-0306 phases 3 and 5. The order of battle `faction`'s army Record fights this field with, or `None` -- the
    side as it always fought, one headcount line. `None` for no faction, a faction with no army Record, an army whose
    commander is not here, and an army none of whose troops has a body left.

    AN ARMY IS WHERE ITS COMMANDER IS. The Record's holder is its commander; when he is among `side` (the persons the
    adapter already mustered at the place: the attacker's at its origin, the defender's at the target) the whole army
    takes the field, its troops drawn from cohorts wherever they live -- a cohort is a place's population and does not
    march, so requiring it to stand on the field capped every army at one town's levy (20 troops). A commander
    elsewhere leaves this side to fight as it always did. HOW FIT each cohort is = its `body` over `condition_scale`,
    the scale a person is built at (`Person.body`); that is the whole casualty loop -- `march` scales the bodies of the
    cohorts a losing army drew from by the engine's survivor fraction (`_eff_march`, `parties["fielded"]`), so the
    next field this army fights is that much smaller, and `tend` restores it. What the Record turns into is the
    module's (`mass_battle.army_order`, by role string): this reads facts off the world and decides nothing.

    B19.70: the order the module hands back carries no person, so the host names them: `commander` is the holder's `command_record` (through the seat `via` when he is
    the marching `actor`, the seat being his march's), each unit's `officer` the record of the person its Record row's `officer` column names (`None` for a row naming none or
    a person `World` does not hold). The unit rows are matched by name."""
    rid, commander = world_q.army_commander(w, faction, side)
    if rid is None:
        return None
    # B22.04: where a battle's loss is written on the unit row (`aftermath.recuperation: on`), the loss is already in `assigned` and the cohort's body is not read for it (every cohort fit 1.0, `_fit`): a body scaled
    # as well would count the loss twice. B22.05: the row is the row AS READ at this season (`world_q.army_read`: the men who came back added); off, it is the Record's own, as it was.
    fit = tuple((pid, _fit(w, p, on_row=True)) for pid, p in w.persons.items() if p.is_cohort)
    record = world_q.army_read(w, w.records[rid])[0]
    # A1: THE TOWN'S PEOPLE AND GUARD STAND WITH THE ARMY THAT IS HOME (`beside`, cohort ids): one more levy row on the record the module reads, never written back. Their men away on a roll
    # are not in it (`free_weight`), so a cohort the army already draws on gives only the rest.
    if beside:
        module, enrolled = _module_of(world_q.ARMY_ORDER), world_q.enrolled_men(w)
        # `fit` above scales a row by the body only where the loss is not already on the row; elsewhere these men, who have no row, are scaled here
        worn = _troops.aftermath()["recuperation"] == "on"
        home = [(c, n) for c in beside if (n := round(world_q.free_men(w, c, enrolled) * (_fit(w, w.persons[c]) if worn else 1))) > 0]
        # CUT INTO UNITS OF ABOUT AN ARMY'S LEAST SIZE, at least two (one great block fights far below its numbers; UNIT SIZE's to change). Units with nobody assigned take no place in the field.
        manned = [sf for sf in record["units"] if any(n > 0 for _c, n in sf["assigned"])]
        units = max(0, min(module.UNIT_CAP - len(manned), max(2, sum(n for _c, n in home) // module.MIN_ARMY_TROOPS))) if home else 0
        record = {**record, "units": manned}
        if home and not units:          # no place left in the field: they stand in the last unit, never left out
            record = {**record, "units": [*manned[:-1], {**manned[-1], "assigned": [*manned[-1]["assigned"], *home]}]}
        record = {**record, "units": list(record["units"]) + [dict(name=f"{_HOME_UNIT}-{i + 1}", troop_type="light_infantry", role=None, posture=None, target=None,
                  assigned=[(c, share) for c, n in home if (share := n // units + (i < n % units)) > 0]) for i in range(units)]}
    if record.get("commander_post") is not None and record["commander_post"] not in {sf["name"] for sf in record["units"]}:
        record = {**record, "commander_post": None}          # the unit he rode with has nobody left: he rides with the rear
    oob = composition.require(world_q.ARMY_ORDER)(ArmyMuster(record, fit))
    if oob is None:
        return None
    named = {row["name"]: row.get("officer") for row in record["units"]}
    return replace(oob, commander=command_record(w, commander, via if commander == actor else None, post=oob.commander_post),
                   units=tuple(replace(u, officer=command_record(w, named.get(u.name))) for u in oob.units))


def _entry_stamina(w: Any, oobs: tuple, factions: tuple, sides: tuple) -> tuple:
    """B22.03 (`27_MB_E` 27E-2, step 4): `MassBattleInput.entry_stamina`, `(attacker, defender)`: under `fatigue.carry: on`, each unit of a side's order of battle whose army row holds a `last_field`
    `(tick, stamina_left)` no more than `fatigue.carry_laps` seasons old is entered at `armyrecord.rested(stamina_left)` (what it ended its last field with plus one lull's recovery); every
    other unit, a unit with no row, and a side with no army, at 1.0, the fallback (`26_MASS_BATTLE_movement_and_fatigue_as_data` section 3's flat second-field seed is B31's; until it lands the
    entry of a unit with no record is the field's own, full). A side whose every unit is at 1.0 is `1.0`, as the input has it by default. `carry: off` (shipped, the control) asks nothing of the
    world and returns the default. The lap a field is fought in is a driver local the World does not hold, so the unit's season is the measure (`carry_laps`)."""
    fat = _troops.fatigue()
    if fat["carry"] != "on":
        return (1.0, 1.0)
    rested = _module_of(world_q.ARMY_ORDER).rested
    out = []
    for oob, faction, side in zip(oobs, factions, sides):
        rid = world_q.army_commander(w, faction, side)[0] if oob is not None else None
        if rid is None:
            out.append(1.0)
            continue
        rows = {sf["name"]: sf for sf in w.records[rid].subject_matter["units"]}
        shares = tuple(rested(lf[1]) if (lf := rows.get(u.name, {}).get("last_field")) is not None and 0 <= w.tick - lf[0] <= fat["carry_laps"] else 1.0 for u in oob.units)
        out.append(1.0 if all(x == 1.0 for x in shares) else shares)
    return tuple(out)


def _side_commander(w: Any, oob: Any, side: list, actor: Optional[str], via: Optional[str]) -> Optional[CommandRecord]:
    """The commander's record of one side: its order of battle's, else (a headcount side) the marching `actor`'s through the seat `via` when he stands among `side`; a headcount
    side with no acting person has none (`None`, the control: the module reads the commander it read before the builder)."""
    if oob is not None:
        return oob.commander
    return command_record(w, actor, via) if actor in side else None


def _believed_officer_pools(w: Any, oob: Any, pool_add: int, pool_floor: int) -> tuple:
    """B20.16 (27D-2, 7b-16): `((unit name, pool or None), ...)`, for each unit of `oob` whose officer carries a `CommandRecord`, the dice of that officer AS THE ARMY'S COMMANDER
    BELIEVES THEM: his latest `capability:command` claim about the officer (`person_q.believed_capability`, read from his OWN ledger at the tick and the fixture's claim decay, as
    `believed_field` reads the strength claim), run through the one pool rule `sigma_leverage.pool_of` on the field's own addition and floor, with no addends (the practice
    behind a pool is not a thing he believes). `None` where he holds no claim, where the value is not a number (a bool is none) or is below 0, and for every unit when the
    side has no commander `World` holds. Never `UnitRow.officer`'s own score: that is the officer's, and the view is the commander's. `()` for a side with no order of battle
    and for one none of whose units has an officer, so the input of a field with no officers is the input it was."""
    if oob is None:
        return ()
    believer = w.persons.get(oob.commander.person) if oob.commander is not None else None
    at = (w.tick, w.fixtures.claim_decay())
    pools = []
    for u in oob.units:
        if u.officer is None:
            continue
        said = None if believer is None else person_q.believed_capability(believer, u.officer.person, COMMAND, *at)
        ok = isinstance(said, (int, float)) and not isinstance(said, bool) and said >= 0
        pools.append((u.name, pool_of(said, 0, pool_add, pool_floor) if ok else None))
    return tuple(pools)


def _duel_inputs(w: Any, oobs: tuple) -> tuple:
    """B30.03 (UMR §3): `(((attacker unit name, defender unit name), PersonalCombatInput), ...)`, one for each pair of units, one from each order of battle, whose two
    units carry an officer (two different persons): the pair's `combat_input` for the verb `fight`, built here from the world so the module reads no `World`. `()` where either
    side has no order of battle or no officered unit, so the input of a field with no officers is the input it was."""
    if None in oobs:
        return ()
    return tuple(((ua.name, ub.name), combat_input(w, [ua.officer.person, ub.officer.person], "fight"))
                 for ua in oobs[0].units if ua.officer is not None for ub in oobs[1].units
                 if ub.officer is not None and ub.officer.person != ua.officer.person)


def _standing_order(w: Any, faction: Optional[str], place: Optional[str]) -> Optional[FieldOrder]:
    """CP-T04-02: the standing order `faction`'s line fights `place` under, as the module reads it, or `None`.
    Which Record is `world_q.standing_order`'s (the newest holder edge among the faction's seats' orders about the place);
    this lifts its content into the typed `FieldOrder` and decides nothing."""
    rec = world_q.standing_order(w, faction, place)
    return None if rec is None else FieldOrder(rec.subject_matter[ORDER_RETREAT_KEY])


def _walls_dr(w: Any, fort: float) -> Optional[int]:
    """CP-T04-05: graded walls. `None` (shipped) is today's flat row; else the `field_walls_dr` fixture scaled by the garrison's condition `fort`,
    FLOORED (`int`, never `round`: banker's rounding gives 3 x 0.5 -> 2 and 1 x 0.5 -> 0). The one owner: the world's field and a believed one both ask."""
    return None if (dr := w.fixtures.get("field_walls_dr")) is None else int(dr * fort)


def field_input(w: Any, claimants: list, other: list, rung: str,
                factions: tuple = (None, None),
                actor: Optional[str] = None, via: Optional[str] = None, walls: bool = True) -> MassBattleInput:
    """THE HOST INPUT BUILDER (plan position `31c`, A-25): `World` -> the frozen record the field reads.

    Reads `w.persons` (each side member's `weight`, and the stances `_side_stance` reads), the rung
    ancestry (`_territory_of`, at the target and at the claimants' homes for `_origin_of`), the
    target's fortification, and `w.fixtures`, and nothing
    else; the module that consumes the record never sees `World`. Its precondition is the adapter's
    PARTY-GAP checks and a non-empty defending side (`resolve`, below). A member id `World` does not
    hold contributes no weight, as `resolve_field` read it before the split.

    MB-05r: `origin` is the World half of the river-crossing fact; whether the line from it to the
    target crosses a river is the geography's, which the module reads (`terrain.py::river_crossed`) off
    the record's `geography` -- the file `data/geography.py` reads once per process; the module opens none.
    CP-T04-05: `walls_dr` is the `field_walls_dr` fixture times `fort_level`, floored; `None` stays `None`. `walls` False: the defender is not behind the place's walls (a relief meets the besiegers outside them).
    CP-T04-01: `members` are the person ids beside `weights` (the same test, so they align) and `units` is the
    `field_units` fixture (`H-359`), handed on unread; the module reads them only on its `person` arm.
    ED-IN-0306 phase 3: `factions` is `(attacker, defender)`, each side's faction Proposition id or `None`;
    each side whose faction holds an army Record fights as that Record's order of battle
    (`_order_of_battle`). Neither side having one leaves `orders_of_battle` `None`, the record exactly as it was.
    B22.03: `entry_stamina` is `_entry_stamina`'s: full unless `fatigue.carry` is on and a unit's row says it fought lately.
    B19.22: `max_bouts` is the troop file's `deployment.max_bouts` (`engine/substrate/troops.py`), the bouts the entry fights the field in.
    B17.03: `condition_scale` is the `condition_scale` fixture, the body scale the module quantises each survivor share onto.
    CP-T04-02 (`H-361`): `orders` is each side's STANDING ORDER (`_standing_order`), both about `rung`, the place marched on
    (v17 ARMY/3). A side whose faction's seats hold no order about it reads `None`; neither side having one leaves `orders` `None`,
    the record exactly as it was.
    B19.70 (27A-6): `commanders` is each side's `command_record` (`(attacker, defender)`): an army's holder when he is among the side (his record also rides on the order
    of battle, with each unit's officer), else the marching `actor` of a headcount ATTACKER, who rides through the seat `via` (`Act.via`; the seat is his march's, so the
    defender's commander never has one). A side with neither has `None`. `pool_add` and `pool_floor` are the `field` site's `dice` row's pair (`pool.pool_pair`), carried raw,
    and `obey_task` is the obstacle of a task nobody opposes, `even_line(pool_add) + opposed_ob(pool_default, opposition_rate)` (`27_MB_A` §4); all three are read only when a
    side has a record and stay at their defaults (`0`, `0`, `0.0`) otherwise, so a field with no acting person is the field built before the builder, whole."""
    enrolled = world_q.enrolled_men(w)
    soldiery = any(world_q.has_soldiers(w, f, side) for f, side in zip(factions, (claimants, other)))

    def members(side: list) -> tuple:
        # A1: A PERSON OF NAME IS ONE FIGHTER. Where either side has soldiers he adds no troops (he commands, or is an officer); two sides of names alone fight person by person.
        here = tuple(pid for pid in side if pid in w.persons)
        men = tuple(pid for pid in here if w.persons[pid].is_cohort) if soldiery else here
        return men or here                      # a side with no cohort is its army (`orders_of_battle`); with neither it fights as the persons it is

    def weights(side: list) -> tuple:
        # B22.33 (BS-5): a cohort fields its weight as fit as its body is (`_fit`, the army path's own `fit`), so casualties reach the next muster of a headcount side as of an army; fit 1.0 leaves the weight as it was
        def away(pid):              # his men on an army's roll are not on this field; 1 where none are (the weight's type kept)
            whole, free = w.persons[pid].weight * _module_of(world_q.ARMY_ORDER).under_arms_cap(1), world_q.free_men(w, pid, enrolled)
            return 1 if free == whole else free / whole
        return tuple(_fielded_weight(w, w.persons[pid]) * away(pid) for pid in members(side))    # the two align by construction
    def beside(side: list) -> tuple:        # the guard and townsfolk who stand with an army that is there, on either side
        return tuple(p for p in side if p in w.persons and w.persons[p].is_cohort)
    oobs = (_order_of_battle(w, factions[0], claimants, actor, via, beside=beside(claimants)), _order_of_battle(w, factions[1], other, beside=beside(other)))
    commanders = (_side_commander(w, oobs[0], claimants, actor, via), _side_commander(w, oobs[1], other, None, None))
    pool_add, pool_floor = pool.pool_pair(w.fixtures, FIELD_SITE) if commanders != (None, None) else (0, 0)
    orders = (_standing_order(w, factions[0], rung), _standing_order(w, factions[1], rung))      # v17 ARMY/3: `marshal` writes each side's order about the place marched ON
    fort = world_q.fortification_of(w, rung) if walls and w.rungs[rung].kind in SUBTREE_OCCUPATION_KINDS else 0.0
    return MassBattleInput(
        weights=(weights(claimants), weights(other)),
        territory=_territory_of(w, rung),
        # Walls are a settlement's: a field fought AT a territory is a field battle in the territory's own terrain
        # (`fortification_of` compounds every garrison in a subtree and any value above 0 is WALLS, which overrides
        # terrain), ED-IN-0306 phase 5.
        fort_level=fort,
        stances=(_side_stance(w, claimants), _side_stance(w, other)),
        # CP-T04-05: graded walls. `None` (shipped) is today's flat row; else the fixture's value scaled by the garrison's
        # condition, FLOORED (`int`, never `round`: banker's rounding gives 3 x 0.5 -> 2 and 1 x 0.5 -> 0).
        walls_dr=_walls_dr(w, fort),
        origin=_origin_of(w, claimants),
        geography=geography(),
        condition_scale=w.fixtures.get("condition_scale"),
        orders_of_battle=None if oobs == (None, None) else oobs,
        members=(members(claimants), members(other)),
        units=w.fixtures.get("field_units"),
        orders=None if orders == (None, None) else orders,
        commanders=commanders, pool_add=pool_add, pool_floor=pool_floor,
        officer_pools=tuple(_believed_officer_pools(w, oob, pool_add, pool_floor) for oob in oobs),
        duel_inputs=_duel_inputs(w, oobs),
        obey_task=even_line(pool_add) + opposed_ob(pool.untrained(w.fixtures), w.fixtures.get("opposition_rate")) if commanders != (None, None) else 0.0,
        entry_stamina=_entry_stamina(w, oobs, factions, (claimants, other)),
        max_bouts=_troops.MAX_BOUTS)


_SQUAD_ROLE = "mass_battle.resolve_squad"     # the composition row whose entry a squad field is handed to (B30.05); reached by role through `composition.require`, an `entry: query` row (see its row for why it is not a `verb_call`)


def squad_field(w: Any, inp: MassBattleInput) -> bool:
    """B30.05 (THE SCALE RULE, the squad proposal section 1; routing between two entries of one module, on the `Unopposed` and `Invested` branches' precedent): a side is a SQUAD iff it
    has no order of battle and none of its members is a cohort; a field is a SQUAD FIELD iff both sides are. Any other field is `resolve_field`'s, a squad facing troops fighting as the
    persons it is (the `person` arm). A member id `World` does not hold (a believed defender, `field_estimate`) is no person and no squad. A side of more persons than the formation
    has places is no squad either: it is `resolve_field`'s person arm, as it was before the squad entry existed (the formation is `squad_places`)."""
    return (inp.orders_of_battle is None and all(side and len(side) <= len(squad_places()) for side in inp.members)
            and all(p in w.persons and not w.persons[p].is_cohort for side in inp.members for p in side))


def squad_places() -> tuple:
    """The formation's places, `(row, file)` labels, front row first: `deployment.rows` by `deployment.files` (`engine/substrate/troops.py`), enumerated and never measured. `rows` is
    read against the closed set of row names (`SQUAD_ROWS`); a data value past it is refused by name, not cut to fit."""
    if not 1 <= _troops.ROWS <= len(SQUAD_ROWS):
        raise ValueError(f"deployment.rows is {_troops.ROWS}; the squad's rows are {SQUAD_ROWS} (queries/inputs.py::SQUAD_ROWS)")
    return tuple((row, n) for row in SQUAD_ROWS[:_troops.ROWS] for n in range(1, _troops.FILES + 1))


def squad_input(w: Any, inp: MassBattleInput, rung: str, actor: Optional[str]) -> Any:
    """B30.05: `World` -> the `SquadInput` of a squad field (`squad_field`: no side outnumbers the formation). THE PLACES ARE LABELS laid in claimant order,
    front row first (the squad proposal section 2): the formation is `squad_places`. Each member's `standing_orders` is `()`, the empty sheet (fight the one opposite at the `normal` approach): no
    realm writer of a person's standing orders exists yet, so the sheet is the typed `SquadMember`'s and nothing reads it off a Record. His `combat` is his half, `combat_input` of
    the person against himself for the verb `fight`. The leaders are the acting person for the attackers (the first claimant where he is not among them) and the holder of the target for
    the defenders (the first defender where he is not among them). Reads `World`; writes nothing."""
    places = squad_places()
    sides = []
    for who in inp.members:
        sides.append(tuple(SquadMember(person=p, row=row, file=n, combat=combat_input(w, [p, p], "fight", mortal_keyed=False))
                           for p, (row, n) in zip(who, places)))
    held = world_q.governing_hold(w, rung)
    leaders = (actor if actor in inp.members[0] else inp.members[0][0], held.subject if held is not None and held.subject in inp.members[1] else inp.members[1][0])
    return SquadInput(sides=tuple(sides), leaders=leaders, condition_scale=inp.condition_scale)


def _causing_act(w: Any, causes: list) -> Any:
    """The marching act, or `None`. `contest()` hands this provider `causes = [a.id]`, never the act: the act is
    found in `w.acts` by `state/attribution.py::causing_act`'s first-match rule over those ids (the fold appends the
    act before it folds it, `loop/resolve.py::resolve`)."""
    return next((w.acts.get(c) for c in causes if w.acts.get(c) is not None), None)


def _defence(w: Any, claimants: list, via: Optional[str], rung: str, subject: Optional[str], side_of: Optional[Any] = None) -> list:
    """WHO STANDS AGAINST THE ARMY at `rung` (`world_q.defenders`). Against soldiers, people of name alone are nobody (A1: a person of name is one fighter): a place with no soldiers,
    no guard and no townsfolk is not defended."""
    # nobody holds the walls against his own side: the army's people, and the marching faction's members and the seat's sworn there, are not counted against it
    attacker = seat_faction(w, via) if via is not None else None
    theirs = {p for b in world_q.besiegers(w) for p in world_q.siege_host(w, b.under_way.act)} | set(claimants) | (set(world_q.members(w, attacker)) | set(world_q.seat_people_at(w, via, rung)) if attacker is not None else set())
    if attacker is not None:        # v19 SIDES: a crowd that sides with the marching faction does not man the walls against it
        side = side_of or (lambda p: world_q.crowd_side(w, p))
        theirs |= {p for p in world_q.townsfolk(w, rung) if side(w.persons[p]) == attacker}
    other = [p for p in world_q.defenders(w, rung, subject) if p not in theirs] if subject is not None else []
    if other and world_q.has_soldiers(w, attacker, claimants) and not world_q.has_soldiers(w, subject, other):
        return []
    return other


def _opposed(w: Any, claimants: list, via: Optional[str], rung: str, subject: Optional[str], side_of: Optional[Any] = None) -> tuple:
    """`(siege, who stands against the march)`: for a relief (`world_q.relief_of`) the besiegers outside the walls, else `_defence`. The fold and the estimate both ask it."""
    siege = world_q.relief_of(w, seat_faction(w, via), rung) if via is not None else None
    if siege is not None and seat_faction(w, siege.via) == subject:
        return siege, world_q.siege_host(w, siege)
    return None, _defence(w, claimants, via, rung, subject, side_of)


def _tolerated(w: Any, act: Any, rung: str, subject: Optional[str]) -> bool:
    """A-68: is this march onto another's land, the two not at war, read by the entry draw as a tolerated visit? The draw is `world_q.arrival_entry`'s, keyed on the act: `_eff_march` draws the
    same and writes the reading on the arrival."""
    mine = seat_faction(w, act.via)
    if mine is None or subject is None or subject != world_q.holder_faction_of(w, rung) or world_q.at_war(w, mine, subject):
        return False
    return dict(world_q.arrival_entry(w, act.id, act.actor, rung, mine)).get(world_q.ENTRY_TAG) == world_q.ENTRY_TRESPASS


def _defender_treasury(w: Any, rung: str) -> Optional[str]:
    """v9 IN-52 [ASSUMPTION LF-2, delegated-ruled]: THE DEFENDER'S TREASURY -- the nearest held rung at or
    above the target, the walk `world_q.holder_faction_of` makes (`world_q.governing_hold`, its one owner;
    it traces nothing), or `None` where nothing up the chain is held."""
    t = world_q.governing_hold(w, rung)
    return t.object if t is not None and t.object in w.rungs else None


def provision_input(w: Any, weight: int, treasury: Optional[str], eaten: tuple = (), standing: bool = False) -> ProvisionInput:
    """THE PROJECTION `settlements.provision` reads (v9 IN-52), for one side: its Σ weight, its treasury's
    `Rung.stores` in their own order (`()` for no treasury rung), the field's ration (`world_q.field_ration`: `subsistence_weight` cut to
    `field_ration_kinds`) sorted by kind, and the `field_provisioning` fixture (`H-241`; `False` is the control arm, OFF in a hand-built world; ON in the
    shipped (uncapped) realm, `REALM_FIXTURES`). Read-only.

    `eaten`: `((kind, units), ...)` another side has already consumed from THIS treasury in the same field
    (the defender's treasury when it is the attacker's own rung), subtracted from the projected stores so one
    store is never eaten twice. No floor is applied (the entry fields 0 on a non-positive store); `()` leaves
    the projection exactly as it was.

    `standing` (B22.16, `loop/matter.py`'s standing-ration pass, the second caller of this entry on the one stock): the entry is on because `standing_ration` is, whatever
    `field_provisioning` reads, so an army abroad is never fed by nobody."""
    stores = tuple((w.rungs[treasury].stores or {}).items()) if treasury is not None else ()
    if eaten:
        less = dict(eaten)
        stores = tuple((kind, units - less.get(kind, 0)) for kind, units in stores)
    ration = tuple(sorted(world_q.field_ration(w).items()))
    return ProvisionInput(weight, stores, ration, standing or bool(w.fixtures.get("field_provisioning")))


def _fielded_by(inp: MassBattleInput) -> tuple:
    """WHO FOUGHT, per side: the cohorts a side fought as an order of battle drew its troops from, else `None`
    (everybody mustered, as it always did). `(None, None)` when neither side has an order of battle."""
    if inp.orders_of_battle is None:
        return (None, None)
    return tuple(None if o is None else o.cohorts for o in inp.orders_of_battle)


def _fed(w: Any, inp: MassBattleInput, treasuries: tuple) -> list:
    """v9 IN-52, THE LEVY-TO-FIELD FEED [LF-1..LF-3]: each side's fielded troops are `settlements.provision`'s
    answer on its treasury, reached by role string; `resolve_field` sizes each Army by them, and
    `_eff_march` debits each side's `consumed` from the treasury named beside it. With `field_provisioning`
    off (shipped) the entry returns `troops = Σ weight` and `consumed = ()`: the field and the world as
    they were. An unprovisioned side fields 0, which `resolve_field`'s crash floor lifts (A16).
    ONE TREASURY FOR BOTH SIDES (the defender's held rung is the attacker's seat rung): the attacker eats
    first, attacker-then-defender being the order `_ration_debits` writes, and each side is provisioned
    NET of what its treasury has already had eaten this field, so the debit never exceeds the store. A
    side with no treasury (`None`) projects no stores and consumes `()`, so it nets nothing.
    `treasuries` is `(attacker's, defender's)`. `field_estimate` sizes the sides the way the fold does through
    this; read-only."""
    prov = composition.require(world_q.PROVISION)
    fed, eaten = [], {}
    for t, side, drawn in zip(treasuries, inp.weights, _fielded_by(inp)):
        # An army eats what it drew its troops from (the cohorts' weight), not everyone mustered beside it.
        weight = sum(w.persons[pid].weight for pid in drawn if pid in w.persons) if drawn is not None else sum(side)
        p = prov(provision_input(w, weight, t, eaten.get(t, ())))
        # a store gives whole units (`effects_shared.py::_debit`): a side of part-fit or part-enrolled cohorts eats its ration rounded up, never past what the entry let it field
        p = replace(p, consumed=tuple((kind, math.ceil(units)) for kind, units in p.consumed))
        eaten[t] = p.consumed
        fed.append(p)
    return fed


# ======================================================================================
# B20.19 (`IS-MB-03`): A COMMANDER NOBODY PLAYS ACTS AT A WINDOW
#
# NO SECOND DECIDER IS WRITTEN. The field's commander is `decision/decider.py::make_decider` over his frozen `PersonInterior`, `key` `commander_action`: what is here is the host's
# half of it -- turning a window's view (`FieldWindowView`, plain values) and the rows of `rosters.yaml: window_responses` into the values he may choose among (`window_pick`) and the
# weight each row adds (`bias`) -- and the closure that binds the two (`_npc_window_decider`). The rule of WHAT a commander does is the person's own alignment cells and the rows;
# neither is authored (`window_responses` ships empty, and `commander_action` has no cell), so with nothing authored the legal values are `none` alone and nothing is drawn.
# ======================================================================================
@dataclass(frozen=True)
class _WindowOption:
    """One value a commander may choose at a window: the `CommanderAction` kind, the unit it goes to (the unit standing at the row's `post`, resolved here) and its argument."""
    kind: str
    unit: Optional[str]
    arg: Any


@dataclass(frozen=True)
class _WindowPick:
    """What `make_decider` is handed at a window: the `legal` values, `none` first, and the summed weight of the rows that offer each (`weights`, parallel to `legal`)."""
    legal: tuple
    weights: tuple

    def weight_of(self, option: _WindowOption) -> float:
        return self.weights[self.legal.index(option)]


def window_phase(view: Any) -> str:
    """The `window_responses` `window` a view is at: the lull between two bouts, or a window of a bout."""
    return rosters.LULL if view.lull else rosters.BOUT


def window_band(view: Any) -> str:
    """The `window_responses` `own` band of a view: `broken` when any unit of his own side has routed (a row's third cell), else `unbroken`."""
    return rosters.BROKEN if any(row[2] for row in view.units) else rosters.UNBROKEN


def window_pick(view: Any, rows: tuple, holders: dict) -> _WindowPick:
    """THE VIEW-TO-LEGAL-VALUES MAPPING (`IS-MB-03` step 1): `none`, and for each `window_responses` row that holds at this view (its `window` the view's phase, its `own` the view's band)
    the value it offers. A row with a `post` offers its value only if one of his own units stands at that post (`holders`, `{unit name: post}`, the army Record's own reading) and has not
    routed -- the first, in the view's order; a row whose post holds none offers nothing. Rows offering one value add their weights. Decides nothing and draws nothing."""
    phase, band = window_phase(view), window_band(view)
    legal, weights = [_WindowOption("none", None, None)], [0.0]
    for r in rows:
        if r.window != phase or r.own != band:
            continue
        unit = None
        if r.post is not None:
            unit = next((name for name, _share, routed, *_rest in view.units if not routed and holders.get(name) == r.post), None)
            if unit is None:
                continue
        option = _WindowOption(r.kind, unit, r.arg)
        if option in legal:
            weights[legal.index(option)] += r.weight
        else:
            legal.append(option)
            weights.append(r.weight)
    return _WindowPick(tuple(legal), tuple(weights))


def _module_of(role: str) -> Any:
    """The module a composition role's callable lives in, found by the role (`engine/` names no subsystem by import): where `CommanderAction` and `post_holders` are."""
    return sys.modules[composition.require(role).__module__]


def _npc_window_decider(w: Any, person: str, rung: str, holders: dict) -> Callable:
    """`decide(view) -> CommanderAction | None` FOR ONE COMMANDER NOBODY PLAYS: `make_decider` over his frozen `PersonInterior` (taken here, the clock fixed for the call), `key`
    `commander_action`, `bias` the rows' summed weight for the value. Its draw is `draw_factory`'s stream for him on the scope `<role>:<rung>:<side>:<window>`, a stream of its own
    and never the battle's. One legal value (`none`: no row holds) returns without a draw; `none` answers `None`, no action. The action carries `reasons`, the winner's two terms
    (`decider.TERM_NAMES`: his alignment pull and the rows' weight), which the module returns untouched in `FieldOutcome.interventions`."""
    fx, tick = w.fixtures, w.tick
    me = interior_of(w.persons[person], tick, fx.claim_decay())
    base = draw_factory(w.world_seed, lambda: tick)
    action = _module_of(_FIELD_ROLE).CommanderAction

    def decide(view: Any) -> Optional[Any]:
        pick, winner = window_pick(view, rosters.WINDOW_RESPONSES, holders), []
        chosen = make_decider(
            me, fx, lambda who, purpose: base(who, f"{_FIELD_ROLE}:{rung}:{view.side}:{view.window}:{purpose}"), key=rosters.COMMANDER_ACTION_KEY, of=lambda o: (o.kind,),
            bias=lambda pk, o: pk.weight_of(o),
            watch=lambda _p, _v, ranked, terms, sampled: winner.append(terms[ranked.index(sampled[0])]))(pick)
        if chosen.kind == "none":
            return None
        return action(chosen.kind, chosen.unit, dict(chosen.arg) if isinstance(chosen.arg, dict) else chosen.arg, tuple(zip(TERM_NAMES, winner[0])) if winner else ())
    return decide


def _field_decider(w: Any, inp: MassBattleInput, rung: str, factions: tuple, sides: tuple, host: Any, hosted: Optional[Callable]) -> Optional[Callable]:
    """THE `decide=` OF A FIELD, ONE DECIDER PER COMMANDER (`IS-MB-03` step 4): the host's (`hosted`, `_entry.py::played_by`'s product) for a commander the host plays, and for
    one it does not, `_npc_window_decider` -- but only where `Fixtures npc_decider_roles` names the field's role (`decider.decides_for`); otherwise `hosted`, which is today's call
    whole. A side with no commander `World` holds has no decider (`None`: no action at its windows). `sides` is the two sides' persons, `factions` their faction ids."""
    if not decides_for(w.fixtures, _FIELD_ROLE, False):
        return hosted
    played = getattr(host, "persons", frozenset())
    deciders = []
    for i, (faction, side) in enumerate(zip(factions, sides)):
        cmd = inp.commanders[i]
        person = None if cmd is None or cmd.person not in w.persons else cmd.person
        if person is None:
            deciders.append(None)
        elif not decides_for(w.fixtures, _FIELD_ROLE, person in played):
            deciders.append(hosted)                 # the host plays him: its decider for the role, or none (a client may play fights and leave this to the engine)
        else:
            holders = {}
            rid, _who = world_q.army_commander(w, faction, list(side))
            if rosters.WINDOW_RESPONSES and rid is not None and inp.orders_of_battle is not None and inp.orders_of_battle[i] is not None:
                holders = _module_of(world_q.ARMY_ORDER).post_holders(w.records[rid].subject_matter)
            deciders.append(_npc_window_decider(w, person, rung, holders))
    if not any(deciders):
        return None
    return lambda view: None if deciders["AB".index(view.side)] is None else deciders["AB".index(view.side)](view)


@provider("contest", _PROVIDER)
def resolve(w: Any, claimants: list, causes: list, prize: Any, *,
            verb: str = "", subject: Optional[str] = None,
            rng: Optional[Draw] = None, rung: Optional[str] = None,
            effort: int = 0, host: Any = None, via: Optional[str] = None, seat: Optional[str] = None) -> dict:
    """CALL the mass-battle engine. Returns what it said; decides nothing itself. `seat` (B21.61) is accepted and NOT USED HERE: the seam's
    call is uniform.

    `effort` (CP-T01-05) is accepted and NOT USED HERE: the seam's call is uniform, and a field battle has no
    scene slots to spend. `host` (v10 REM-31) is read by `_entry.py::played_by`, the party test every provider shares (B34.15), and by `_field_decider` (B20.19), which names each
    commander's decider: the host's for one it plays, `make_decider`'s for one nobody plays where `Fixtures npc_decider_roles` names the field's role (shipped `()`). No shipped host has a
    decider for the field's role and none is named, so the call is today's.
    B30.03 (A-4): the callables supplied for persons -- `decide`, `duel`, a standing order evaluated into a decider -- are ONE declared class of adapter input beside "the projection" (`04` §A.2); `duel` is `nested_entry("combat.round", 1, fx)`.

    `claimants`: one side's `PersonId[]`, expected already resolved (§C.5.1) by whoever called
    `contest()`: `loop/sides.py::sides_of` builds them for a `march`.
    `subject`: the OTHER side's faction Proposition id, or `None` for no opposing side (v9 IN-13:
    a relocation or an arrival at unheld land), which resolves `Unopposed`.
    `rung`: where the defence is scoped (`ED-IN-0279` clause (a)) -- `subject`'s faction is
    resolved to its `members` (`faction_q.resolve`) and THEN
    INTERSECTED with presence at `rung`'s subtree (`queries/world_q.mustered`), per `04 §C.5.1`'s
    own pseudocode: *"squad combat: the squad is `members ∩ present-at-rung`"*. Without the
    intersection a field battle would defend with a faction's ENTIRE membership wherever it
    stands. REQUIRED: a caller with no rung has no
    place to defend, which is a PARTY-GAP exactly like a caller with no claimants.

    `result` is the module's frozen `FieldOutcome` (B17.03), or `None` where no field was fought (`Unopposed`, `Invested`); the
    four `FIELD_FLAGS` are lifted from its two sides to the top level for `degree_of`, and `field_degree` grades the outcome.
    B17.04: a field the module refuses (`resolve_field` returns a dict: `SCALE-GAP`, or `PARTY-GAP` for two sides of nobody) is
    that dict with this provider named, a refusal `seam/contest.py` folds and not a result.

    B23.09: one call, one `FieldOutcome` (the bout loop is `massbattle._run_and_grade`'s); the end-state rule is `seam/ladder.py::field_degree`'s."""
    if not claimants:
        return dict(status="PARTY-GAP", why="a field battle needs at least one claimant",
                    module=_PROVIDER)
    if not rung:
        return dict(status="PARTY-GAP", why="a field battle needs a place to scope the "
                    "defending side to (rung); none given", module=_PROVIDER)
    # NO OPPOSING FACTION IS `Unopposed`, NOT A PARTY GAP (v9 IN-13). `loop/sides.py::sides_of` names
    # `loop/sides.py::sides_of` names `subject = None` for ONE case only -- no faction defends the target (`world_q.field_defender`: the holder is the marcher's own faction or nobody and no enemy is
    # mustered there) -- and H-149's refusal rides an empty
    # `claimants` instead (above). With claimants and a rung given, an absent opposing faction has
    # nobody to muster, which is this function's empty-defence shape, read as such.
    act = _causing_act(w, causes)
    # A RELIEF: the march is on a town of its own that `subject` holds shut; who it meets is the besiegers, outside the walls, and it is a storm whatever it declared [ASSUMPTION; Jordan to correct]
    siege, other = _opposed(w, claimants, act.via if act is not None else None, rung, subject)
    parties = {"claimants": claimants, "subject_members": other}
    # CP-T04-06: THE POSTURE THE MARCH DECLARED (`rosters.yaml: march_postures`), a payload key read off the marching act, `storm`
    # for an act that declares none. Checked against the roster BEFORE anything is answered, so an unrostered posture (a
    # `besiege` while the roster ships `[storm]`) is a refusal to run and not a storm in disguise.
    act = _causing_act(w, causes)
    declared = act.payload.get(MARCH_POSTURE_KEY, STORM) if act is not None and isinstance(act.payload, dict) else STORM
    require_member(declared, rosters.MARCH_POSTURES, f"march posture {declared!r} is not in the roster", "CP-T04-06",
                   law="`field_casualty_model`'s own precedent -- an unrecognised posture silently falling back to a storm "
                       "would make every measurement of `besiege` read the control")
    if other and act is not None and _tolerated(w, act, rung, subject):
        other = []                     # A-68: THE ENTRY IS JUDGED FIRST. Visitors the draw reads as tolerated come in; the town does not fight them.
        parties = {"claimants": claimants, "subject_members": other}
    if not other:
        # ⚠ AN EMPTY DEFENDING SIDE IS `Unopposed`, NOT A CALL TO `resolve_field`
        # (`ED-IN-0279` clause (a)). `resolve_field`'s own docstring: *"AN EMPTY `side_b` gets
        # `_MIN_TROOPS`' crash-avoidance floor, not an invented auto-win... what an empty
        # defending force MEANS is eligibility policy for whichever verb calls this."* This
        # wrapper is that caller's derivation half: it does not decide what an unopposed march
        # means for the game, but it does not launder "nobody mustered" into a fabricated fight
        # against a floor-sized phantom unit either. `unopposed` (B17.01 deleted `attacker_wins`) is top-level so
        # `seam/ladder.py::field_degree` can grade this without opening `result`.
        return dict(status="RESOLVED", module=_PROVIDER, resolver="d_sigma",
                    **_NO_FLAGS, unopposed=True,
                    result=None,
                    winner=claimants, parties=parties)
    if declared == BESIEGE and siege is None:
        # CP-T04-06, AN OPPOSED SIEGE: THE ARMY SITS BEFORE THE WALLS AND NO BATTLE IS RUN -- no engine call, so no draw is
        # consumed and nobody is hurt or moved. Graded `Invested` (`seam/ladder.py::field_degree`, off the lifted `invested`
        # marker); `_eff_march` shuts the town in where the army outnumbers the men on its walls. An empty defence never reaches here: it answered `Unopposed` above, as a storm.
        return dict(status="RESOLVED", module=_PROVIDER, resolver="d_sigma",
                    **_NO_FLAGS, unopposed=False, invested=True,
                    result=None,
                    winner=[], parties=parties)
    # ⚠ THE ENTRY IS LOOKED UP BY THE ROLE THE PRIZE ROW NAMES (`module_entry:`), IN `MODULE_ENTRIES`,
    # as `sigma.py` and `combat.py` look theirs up: a call reaching here with the role
    # unregistered (no driver constructed in the process) is the typed `ENGINE-UNAVAILABLE`.
    entry, refusal = entry_for(prize, _PROVIDER)
    if entry is None:
        return refusal
    # The place and the two sides' morale are read here (`field_input`) and decided
    # there (`H-150` -- `fortification_of`'s caller on the battle path).
    # The walls' DR is the `field_walls_dr` fixture (`H-150`), `None` = A.9's
    # own number, which the module reads from its terrain table -- this adapter decides none of it.
    # ED-IN-0306 phase 3: the attacker's faction is the seat the marching act was exercised through (the one
    # `loop/sides.py::sides_of` mustered `claimants` under), the defender's is `subject`.
    factions = (seat_faction(w, act.via) if act is not None else None, subject)
    inp = field_input(w, claimants, other, rung,
                      factions=factions,
                      actor=act.actor if act is not None else None, via=act.via if act is not None else None,
                      walls=siege is None)
    if inp.orders_of_battle is not None:
        # WHO FOUGHT, for `_eff_march` to write casualties to (ED-IN-0306): a side fought as an order of battle drew
        # its troops from the cohorts it names, and the fight is theirs alone; a side with none (None) fought as
        # everybody mustered, as it always did.
        parties = {**parties, "fielded": _fielded_by(inp)}
    # v9 IN-52, THE LEVY-TO-FIELD FEED: `_fed` (above), the one place a side's fielded troops are read.
    treasuries = (world_q.seat_treasury(w, act.via if act is not None else None),
                  world_q.seat_treasury(w, siege.via) if siege is not None else _defender_treasury(w, rung))
    fed = _fed(w, inp, treasuries)
    # B34.15: THE PARTY TEST, ONCE (`_entry.py::played_by`): a host playing a person on either side, with a decider for this entry's role, hands it down as
    # `decide=`; otherwise nothing is passed and the call is the call before a host existed. `resolve_field` reads the keyword at each window of the field (B20.03): the decider is called once for each side, handed that side's `FieldWindowView`.
    # B20.19 (`IS-MB-03` step 4): a commander the host does not play is decided by `make_decider` where `npc_decider_roles` names this role (shipped `()`: the line below is the call).
    decide = _field_decider(w, inp, rung, factions, (claimants, other), host, played_by(host, _FIELD_ROLE, [*claimants, *other]))
    # B30.03: the duel is handed to the module beside `decide` (the docstring's class); only a field with officers' pairs gets one, and a depth-cap refusal comes back typed from the call.
    squad = decide is None and squad_field(w, inp)      # a field that has a decider (a party the host plays, or an NPC commander `npc_decider_roles` names) keeps its windows on resolve_field (REM-31): the squad entry takes none
    duel = nested_entry("combat.round", 1, w.fixtures) if (inp.duel_inputs or squad) else None
    if squad:
        # B30.05: a field of named persons only is the squad entry's, on the one `duel` built above; no troops are fed to it and no decider is named for it (no shipped host has one).
        squad_inp = squad_input(w, inp, rung, act.actor if act is not None else None)
        result = composition.require(_SQUAD_ROLE)(squad_inp, rng, duel=duel)
    else:
        handed = {} if duel is None else dict(duel=duel)        # a field with no officers' pairs is called as it always was
        result = (entry.fn(inp, rng, troops_a=fed[0].troops, troops_b=fed[1].troops, **handed) if decide is None
                  else entry.fn(inp, rng, troops_a=fed[0].troops, troops_b=fed[1].troops, decide=decide, **handed))
    if isinstance(result, dict):
        # B17.04: the module's typed refusal (`SCALE-GAP`, or `PARTY-GAP` for two sides of nobody), on `PARTY-GAP`'s shape: handed on
        # whole with this provider named, so `seam/contest.py` folds it as the verb's refusal and no fight was run.
        return dict(result, module=_PROVIDER)
    return dict(status="RESOLVED", module=_PROVIDER, resolver="d_sigma",
                # v9 IN-52: `((treasury rung, consumed), ...)`, attacker then defender -- what `_eff_march`
                # debits (LF-3). Empty `consumed` on both sides while the arm is off.
                provision=tuple((t, p.consumed) for t, p in zip(treasuries, fed)),
                # ⚠ LIFTED TO TOP LEVEL, NOT LEFT NESTED UNDER `result`. `degree_of`
                # (`seam/ladder.py`) reads a provider's return directly -- `wound_state` and
                # `net`/`ob` are already top-level for the other two providers -- so a third,
                # nested-only shape would be the one branch `degree_of` could not reach without
                # a special case. The four flags are the module's own (`massbattle._grade`); the winner is the band's:
                # the claimants on `Won`, the defending side on `Lost`, nobody on `Drawn`.
                **field_flags(result), unopposed=False,
                result=result,
                winner={WON: claimants, LOST: other}.get(field_degree(result), []),
                parties=parties)


def field_estimate(w: Any, actor: str, via: Optional[str], target: Optional[str],
                   order: Optional[FieldOrder] = None, believed: Optional[dict] = None) -> dict:
    """THE ODDS A FIELD WOULD DEAL, SAMPLED LIVE (CP-T04-08; `-08` AM-C-02's shape, `fight_estimate`'s sibling; MODE (a),
    THE PLAYER'S DISPLAY, AND, GIVEN `believed`, A COMMANDER'S OWN ESTIMATE ON HIS CLAIMS -- DELIBERATE never calls it).

    Builds the `MassBattleInput` `resolve` would build for `actor` marching on `target` through the seat `via` (the sides are
    `loop/sides.py::sides_of`'s, the same function the fold uses; the input is `field_input`'s; the troops are `_fed`'s),
    runs the module entry `resolve_field` `estimate_samples` times on the private stream `_estimate.rng_of` keys
    `(world_seed, tick, actor, "estimate")`, grades each result with `ladder.field_degree` (the one grader, so no second
    odds function and no band mapped here), and returns the SHARES `Won`, `Lost`, `Drawn` and `Unopposed` (`ESTIMATE_BANDS`; they
    sum to 1) beside `status` `ESTIMATED` and the `samples` run. An empty defending side is `Unopposed` with share 1 and
    `samples` 0: `resolve` deals it with no battle, so nothing is sampled. A refusal is `resolve`'s own dict
    (`PARTY-GAP`, `SCALE-GAP`, `ENGINE-UNAVAILABLE`).

    THE ORDER. `order` None reads the standing order as `field_input` reads it (`world_q.standing_order`, both
    sides'); a `FieldOrder` given is the ATTACKER's order for this estimate in the standing one's place (the defender's
    standing order stays), so the player can ask what a role or a retreat line would change before he issues it.

    BELIEVED (B20.13; SCN §F, RES §5): `believed` is a mapping the host builds from the actor's OWN claims about the defenders (`believed_field`:
    `strength`, the troops, and `walls`, a fortification in [0, 1] or `None`), and the DEFENDING SIDE IS BUILT FROM IT INSTEAD OF FROM THE WORLD: one
    headcount line of `strength` troops (never provisioned: he knows nothing of their larder), no order of battle, no standing order, no commander and
    no stance (he holds no claim of them), behind `walls` (no claim of walls reads none). The attacker is his own side as the fold builds it, and the
    place's terrain is the geography's. A mapping without a `strength` is a person who knows nothing: `PARTY-GAP`, no estimate. The count is
    `believed_field_samples`, or `believed_field_first` where those all end alike (a belief is not a measurement; the display's `estimate_samples` stays the display's) and the stream is keyed
    `(world_seed, actor, "estimate.field")` (A-30; no tick, so while nothing the estimate is made from changes, the answer he has stands). THE AQ-X1 RULE STANDS AS RESTATED: no NPC reads the WORLD's odds -- the world's defenders,
    walls and orders are not read on this arm -- and any person may reckon on what he believes. NO CLOSED FORM (A-1; MGR §8): the shares are the one resolver
    sampled; with `believed_field_plain` times the men on one side nothing is sampled and the larger side wins. A commander's estimate is kept (`World.field_estimates`) under its stream's key and everything it was made from, so asking again is answered and any change is sampled afresh.

    ⚠ THE RNG IS PRIVATE AND IS NOT A SEASON DRAW (`_estimate.py`): `content_hash` and the draw counter are those of a
    world that never asked, and the shares are the distribution the field is drawn from, not a forecast of the battle the
    fold deals (it seeds its own from the causing act). Reads `World`; writes nothing."""
    if w.persons.get(actor) is None:
        return dict(status="PARTY-GAP", why=f"a march needs an actor who is a person; got {actor!r}", module=_PROVIDER)
    n = samples_of(w, "estimate_samples" if believed is None else "believed_field_samples")
    claimants, subject, rung = sides_of(w, Act(id="estimate", actor=actor, verb="march", via=via), target, _PRIZE)
    if not claimants:
        return dict(status="PARTY-GAP", why="a field battle needs at least one claimant", module=_PROVIDER)
    siege = None
    if believed is None:
        siege, other = _opposed(w, claimants, via, rung, subject, world_q.side_heard(w, actor))     # v19 SIDES: no odds turn on a side he has not heard
        empty = not other
    else:
        strength = believed.get("strength")
        if strength is None:
            return dict(status="PARTY-GAP", why="the believer holds no claim of the defenders' strength", module=_PROVIDER)
        other, empty = [], strength < 1
    if empty:
        return dict(status="ESTIMATED", module=_PROVIDER, samples=0, **{b: float(b == UNOPPOSED) for b in ESTIMATE_BANDS})
    entry, refusal = entry_for(_PRIZE, _PROVIDER)
    if entry is None:
        return refusal
    inp = field_input(w, claimants, other, rung, factions=(seat_faction(w, via), subject if believed is None else None),
                      actor=actor, via=via, walls=siege is None)
    if believed is not None:
        walls = believed.get("walls") or 0.0
        inp = replace(inp, weights=(inp.weights[0], (strength,)), members=(inp.members[0], (BELIEVED_DEFENDERS,)),
                      fort_level=walls, walls_dr=_walls_dr(w, walls))
    if order is not None:
        inp = replace(inp, orders=(order, inp.orders[1] if inp.orders is not None else None))
    theirs = None if believed is not None else world_q.seat_treasury(w, siege.via) if siege is not None else _defender_treasury(w, rung)
    fed = _fed(w, inp, (world_q.seat_treasury(w, via), theirs))
    troops = (fed[0].troops, fed[1].troops if believed is None else strength)
    rng = rng_of(w, actor, "estimate" if believed is None else "estimate.field")
    if believed is not None and (plain := w.fixtures.get("believed_field_plain")):
        unit = _module_of(world_q.ARMY_ORDER).under_arms_cap(1)
        army = (inp.orders_of_battle or (None, None))[0]
        ours = sum(men for _unit, _cohort, men in army.drawn) if army is not None else troops[0] * unit      # an army's own headcounts, else what its people stand for
        theirs = strength * unit
        if ours >= plain * theirs or theirs >= plain * ours:
            return dict(status="ESTIMATED", module=_PROVIDER, samples=0, **{b: float(b == (WON if ours > theirs else LOST)) for b in ESTIMATE_BANDS})
    first = n if believed is None else samples_of(w, "believed_field_first")      # alike through the first of them, the rest are not played
    made_from = None if believed is None else (rng.key, n, first, repr(inp), troops)      # a commander's own estimate: the same dice on the same field is the same answer
    if made_from is not None and (kept := w.field_estimates.get(made_from)) is not None:
        return dict(kept)
    tally = dict.fromkeys(ESTIMATE_BANDS, 0)
    squad_inp = squad_input(w, inp, rung, actor) if believed is None and squad_field(w, inp) else None
    squad_duel = nested_entry("combat.round", 1, w.fixtures) if squad_inp is not None else None      # once, as `resolve` builds it
    squad_entry = composition.require(_SQUAD_ROLE) if squad_inp is not None else None
    for i in range(n):
        if i == first and max(tally.values()) == first:
            n = first
            break
        # B30.05 (A-30): a squad field is the same entry sampled, each sample on a draw keyed from the estimate's private stream and its index, so no two samples are one field.
        got = (entry.fn(inp, rng, troops_a=troops[0], troops_b=troops[1]) if squad_inp is None
               else squad_entry(squad_inp, seeded(H2(rng.key, f"squad.sample|{i}")), duel=squad_duel))
        if isinstance(got, dict):
            # B17.04: a field the module refuses is refused every sample alike; `resolve`'s dict, as for any refusal here.
            return dict(got, module=_PROVIDER)
        tally[field_degree(got)] += 1
    got = dict(status="ESTIMATED", module=_PROVIDER, samples=n, **{b: c / n for b, c in tally.items()})
    if made_from is not None:
        w.field_estimates[made_from] = dict(got)
    return got


def believed_field(w: Any, believer: Any, place: str) -> Optional[dict]:
    """THE MAPPING `field_estimate(believed=)` TAKES, built from `believer`'s OWN ledger alone (B20.13): `strength`, the troops he believes the defenders of
    `place` field (`person_q.believed_strength`), and `walls`, the fortification he believes it has (`person_q.believed_walls`, `None` where he holds none).
    `None` unless he holds both -- a person who knows nothing gets no estimate, and a headcount with no word of the walls would tell him his chances are better than they are. Read at the believer's tick and the fixture's claim decay, as `combat.believed_picture` reads his. Reads nothing of the world."""
    at = (w.tick, w.fixtures.claim_decay())
    strength = person_q.believed_strength(believer, place, *at)
    walls = person_q.believed_walls(believer, place, *at)
    return None if strength is None or walls is None else dict(strength=strength, walls=walls)


@provider("estimate", _PROVIDER)
def estimate(w: Any, act: Any, claimants: list, target: Optional[str]) -> Optional[tuple]:
    """THIS PROVIDER'S CASE FOR `sigma.odds_of`, MODE (a): `field_estimate`'s shares as `(Won, Lost, Drawn, Unopposed)`
    (`ESTIMATE_BANDS`' order), or `None` for a refusal. `claimants` is `odds_of`'s own derivation of the act's parties,
    unused here beyond being non-empty (`field_estimate` derives the sides itself, from the act's actor, seat and target)."""
    got = field_estimate(w, act.actor, act.via, target)
    return tuple(got[b] for b in ESTIMATE_BANDS) if got["status"] == "ESTIMATED" else None


@provider("believed_estimate", _PROVIDER)
def believed_estimate(w: Any, believer: Any, act: Any, claimants: list, bands: Any, target: Optional[str] = None) -> Optional[float]:
    """THIS PROVIDER'S CASE FOR `sigma.believed_chance` (B20.13; `U5b_MB_residue` §5): the believer's chance that the field `act` marches on lands in ANY of
    `bands`, the sum of `field_estimate(believed=)`'s shares over them -- the one resolver sampled on his own claims of the defenders (`believed_field`), no
    closed form and no table. A `besiege` on a place he believes is defended fights no battle: it is `Invested` and nothing else, as `resolve` deals it. `None` for another's act,
    for a person who lacks a claim of the defenders' strength or of the walls, or for a refused estimate ("cannot say": the chooser prices that as it priced it before, a prior and not a certainty;
    but a storm on another's whole walls answers 0, below), and for a band `march` does not end in. READ-ONLY: a private stream and no season draw."""
    if not claimants or target is None or believer.id != act.actor or not bands or any(b not in (*ESTIMATE_BANDS, INVESTED) for b in bands):
        return None
    held = believed_field(w, believer, target)
    storm = not isinstance(act.payload, dict) or act.payload.get(MARCH_POSTURE_KEY, STORM) == STORM
    if held is not None:
        if not storm and held["strength"] >= 1:
            return float(INVESTED in bands)
        got = field_estimate(w, act.actor, act.via, target, believed=held)
        if got["status"] == "ESTIMATED":
            return sum(got[b] for b in dict.fromkeys(bands) if b != INVESTED)   # the bands in the order asked, once each: a set sums in hash-seed order
    # NO ESTIMATE, AND A STORM ON ANOTHER'S WHOLE WALLS: the walls are there for anyone to see, so a commander who can say nothing of who holds them sees no chance in storming them
    # (a siege stays unpriced). A man who believes wrongly still storms. [ASSUMPTION; Jordan to correct; revert: return None]
    if storm and world_q.fortification_of(w, target) >= 1 and world_q.holder_faction_of(w, target) != seat_faction(w, act.via):
        return 0.0
    return None
