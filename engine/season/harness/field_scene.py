"""`harness.field_scene` -- THE BATTLE SCENARIO: two factions, an army each, one march between them, and a report of what it cost (B20.11, SCN §A with `IS-MB-01` step 2).

    from engine.season.harness import field_scene
    report = field_scene.play(seed=0, policy=policy, seasons=2)       # a Report: the bands drawn, the persons hurt, how it ended

NO SEASON LOOP IS WRITTEN HERE. `field_scene` is a ROW of `harness/scenarios.py::SCENARIOS` (`field`: `build`, `field_ending`, the role
`mass_battle.resolve_field`) and `play` calls `scenarios.run("field", ...)`, the one loop that plays any scenario. What a client adds to that loop is
the two arguments it already takes: `pick` (the seat's choice among the candidates its deliberation offers) and `host` (a `PlayHost`, whose decider for
the field's role is the answer at each window of a fight).

THE WORLD (`build`). The shipped realm at the seed, with two of its factions put in a position to fight: `PLAYED` and `FOE`, each with its commander (the
first leader who may mint the faction's army) standing in the settlement the faction holds (`HOME`, `TARGET`) with the army the real verbs
raise for it (`harness/army_presets.py::install`: `create_record`, `recruit`, `form_unit`, `assign_troops`, folded between seasons with the task draw off,
as `scenarios.inquiry_world` folds its premise), from cohorts whose homes hold a barracks, an archery range and a stable, so the doctrine has Sites to
train at. The seat's commander has heard of the foe's settlement (`scenarios.hear`: the place is then a referent his deliberation forms a `march` on).
Built under `Fixtures` that hold `armies_at_build` at `off` (B22.33: the shipped realm is made with armies, and this scene raises the two it fights with, so the realm's own would be the scene's
instead), for this world only: the shipped realm's fixtures are not touched (`REALM_FIXTURES.sweep` returns a new value) and `build_realm(seed)` is what it was. `marshal` and `surrender` are no
longer withheld (B22.34), so the seat is offered them as any seat is.

THE POLICY (`Policy`, `Sight`). A policy is what the seat's player chooses: `march(sight)` is the posture to march on the foe with this season (`storm`,
`besiege`) or `None` to sit; `window(view)` answers a `FieldWindowView` with a `CommanderAction` (`None`: no action). A policy sees
`Sight`: the season, the military menu, `estimate()` (the odds a field would deal, `field_estimate`, drawn only when asked) and the last field the
world drew. B20.12 adds the closed mapping `POLICIES` of named ones, `ending_kind`, `render` and `main` (the command line).

THE COMMAND LINE (B20.12, `IS-MB-01` steps 1, 3):
    python -m engine.season.harness.field_scene --seed S --policy NAME [--seasons N]      # prints the Report; its last line names the ending kind
    python -m engine.season.harness.field_scene --squad --seed S --policy leader_front    # the `squad` scenario (B30.06): three named persons against two

A STANDING ORDER REACHES THE ARMY BY THE VERB THAT SETS IT. A policy's `orders(menu)` names, per unit, the `((trigger, behaviour), ...)` rows of its standing orders;
`apply_orders` folds each as the hand-built `order_unit` act `military_menu.act_for` builds -- the way `army_presets.install` folds its commands between seasons,
for the army verbs are withheld (their command rides a payload no Candidate carries) and stay so. It runs once, in `play`'s `on_build`, before the first season.

[ASSUMPTION: `Sight.last` is the last field's `FieldRecord`, read off its band Event and not the module's `FieldOutcome`, which no seam hands a client
-- the Event carries the same phases, orders and actions (B20.05, B20.06); revert: spy the module entry, which every client would then repeat]
"""
from __future__ import annotations

import argparse
import sys
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from typing import Callable, Optional

from engine.substrate import battle_orders, composition

from ..boot.realm import build_realm
from ..data import rosters, verbs
from ..data.fixtures import REALM_FIXTURES
from ..data.verbs import VERB_TABLE
from ..decision.options import exercisable_seats
from ..loop.driver import SeasonDriver
from ..queries import world_q
from ..queries.inputs import PlayHost
from ..seam.wrappers.mass_battle import field_estimate
from ..state.carriers import Act, Site, Tenure
from ..state.gate import MUSTER_ACT, seat_faction
from ..state.world import World
from . import military_menu
from .flat_fold import flat_fold_fixtures
from .army_presets import _fold, install

# `CommanderAction` and `FieldWindowView` are the mass-battle module's own types, named in annotations only: `engine/` names no subsystem by import
# (`tests/valoria/test_engine_does_not_import_systems.py`), and a policy that answers a window builds its `CommanderAction` where it is written.
__all__ = ["PLAYED", "FOE", "HOME", "TARGET", "FIELD_KINDS", "POLICIES", "Policy", "Sight", "FieldRecord", "PersonRow", "ArmyRow", "Report", "build", "seat", "field_ending",
           "ending_kind", "apply_orders", "window_decider", "play", "render", "main",
           "SQUAD_ATTACKERS", "SQUAD_DEFENDERS", "SQUAD_KINDS", "build_squad", "squad_seat", "squad_ending", "play_squad"]

#: The two factions of the scenario, and the settlement each holds and its commander stands in. Ids of this builder's own world (as `scenarios.inquiry_world`'s
#: are), never game vocabulary: each is a Hafenmark / Varfell cohort town of the realm, 10 cohorts of weight 2 a side, so the armies are the same size.
PLAYED, FOE = "fac_hafenmark", "fac_varfell"
HOME, TARGET = "set_s_016", "set_s_026"
#: How many of its cohorts each army is raised from (`_cohorts`, in id order; the rest are set to weight 1, which raises nothing): the size of the fight, and an instrument budget.
#: A field of two cohorts a side is 4,000 troops and runs in seconds; the faction's ten (20,000) take about 90 s a field (`body`-level `separate_all_bodies`).
# [JUSTIFIED: an INSTRUMENT BUDGET, not a rule of the game -- the smallest fight that still draws a band, sized so a played scenario runs in seconds; no design document names it; raising it changes no verdict the scenario reports, only its running time]
COHORTS_PER_SIDE = 2
#: The Site kinds a doctrine trains at (`references/troops.yaml: site_kinds`), planted at the home of every cohort either army may raise.
TRAINING_SITES = ("barracks", "archery_range", "stable")
FIELD_ROLE = "mass_battle.resolve_field"
FIELD_PREFIX = "field."
SIEGE_KIND = "siege.pressed"


@dataclass(frozen=True)
class Sight:
    """What a policy sees when the seat deliberates. `season` is the number of seasons played; `actor` the seat; `target` the foe's settlement;
    `menu` the seat's `military_menu.menu`; `estimate()` the odds a field on `target` would deal (`field_estimate`'s dict: `Won`, `Lost`, `Drawn`,
    `Unopposed` shares), drawn only when called and on a private stream, so asking moves nothing; `last` the last `FieldRecord` the world drew, or `None`."""
    season: int
    actor: str
    target: str
    menu: military_menu.MilitaryMenu
    estimate: Callable[[], dict]
    last: Optional["FieldRecord"]


@dataclass(frozen=True)
class Policy:
    """A player-proxy: what the seat's player chooses. `march(sight)` -> the posture (`rosters.MARCH_POSTURES`'s `storm` or `besiege`) to march on `target`
    with this season, or `None` for no march; `march` itself `None` is no callback at all (`auto`): the seat's pick is the chooser's ranking, whole.
    `window(view)` -> the `CommanderAction` at a window of the attacking side the player commands (`None`, or no `window`: no action at any window, which equals
    the battle delegated). `orders(menu)` -> `((unit, ((trigger, behaviour), ...)), ...)`, the standing orders to give the units of the played army before the first
    season (`None`: none given), `menu` being the seat's `military_menu.menu`."""
    name: str
    march: Optional[Callable[[Sight], Optional[str]]]
    window: Optional[Callable[["FieldWindowView"], Optional["CommanderAction"]]] = None
    orders: Optional[Callable[[military_menu.MilitaryMenu], tuple]] = None
    leader: Optional[str] = None            # the `squad` scenario's seat: the person who marches and so leads his side (`SQUAD_LEADERS`); `None` for the `field` scenario's policies


@dataclass(frozen=True)
class FieldRecord:
    """One field (or siege) the world drew, read off its band Event: the `season` it fell in (0-based), the Event's `kind` and `degree` (the band), and its
    Observations by predicate (the phases, the orders that fired and the actions taken, B20.05, B20.06)."""
    season: int
    kind: str
    degree: str
    observed: tuple


@dataclass(frozen=True)
class PersonRow:
    """A named person's `body` and `stance` before and after the run, and where he stands (the rung of his live `contain`) then and now."""
    person: str
    faction: str
    body: tuple
    stance: tuple
    place: tuple


@dataclass(frozen=True)
class ArmyRow:
    """One army as the run leaves it: its `faction`, `commander`, the rung he `place`s it at (an army is where its commander is), and its `units`, each
    `(name, troops, ((cohort, body before, body after), ...))`: the troops the unit row holds and what the casualty loop did to the cohorts they were drawn from
    (`_eff_march` scales a losing army's cohorts' bodies; the record keeps the men it raised)."""
    faction: str
    commander: str
    place: Optional[str]
    units: tuple


@dataclass(frozen=True)
class Report:
    """What `play` hands back. `choices` are the seat's marches, `(season, target, posture)`; `estimates` the estimate shown with each (a dict); `fields` each
    band Event the world drew, in order (`FieldRecord`); `bands` `(season, kind, degree)` of each; `people` every named person's row; `hurt` the persons whose
    `body` fell; `ending` the scenario's name for how it ended and `kind` its member of `ENDING_KINDS`; `standing` who holds each settlement at the end; `armies` each
    army's `ArmyRow` at the end (the last block of the report: where each stands and what its unit rows lost); `hash` the world's `content_hash`."""
    seed: int
    policy: str
    seasons: int
    choices: tuple
    estimates: tuple
    fields: tuple
    bands: tuple
    people: tuple
    hurt: frozenset
    ending: str
    kind: str
    standing: tuple
    armies: tuple
    hash: str


# ======================================================================================
# THE WORLD
# ======================================================================================
def _commander(w: World, faction: str) -> str:
    """The person who commands `faction`'s army: the first leader the menu says may mint it (`army_presets._commander`'s own question, asked of the public menu)."""
    return next(p for p in world_q.leaders(w, faction) if military_menu.menu(w, p).mint)


def _station(w: World, pid: str, place: str) -> None:
    """The builder's placement (`tests/test_march.py::_station`'s edit, at build and before any season): `pid` lives AT `place`, his earlier `contain` closed."""
    for t in w.persons[pid].tenures:
        if t.kind == "contain" and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_field_scene_{pid}", pid, place, "contain", w.tick))


def _cohorts(w: World, faction: str) -> list:
    """The cohorts `faction` may raise (`world_q.raisable_by`), as `military_menu.cohorts_raisable` lists them for a leader, in id order."""
    return sorted(c for c, p in w.persons.items() if p.is_cohort and p.weight > 1 and world_q.raisable_by(w, c, faction))


def build(seed: int = 0) -> World:
    """THE `field` ROW'S BUILDER: see the module docstring. Deterministic in `seed` (it draws nothing of its own)."""
    from . import scenarios                                      # lazy: `scenarios` registers this module's row at its own import
    # R04.c2d B37.10: a scenario's `hurt` is what a FIELD did to a body, so the spell of illness (natural death) , the mend (B37p.05) and the tend share (B37p.04), all shipped on, are held at their controls here: a body that fell to a
    # spell, or rose by a mend, would read as hurt (or not) by the field, and the two entries' choosers (`play_surface`, `field_scene`) would see different believed wounds.
    fixtures = (REALM_FIXTURES.sweep("armies_at_build", "off").sweep("task_draw_arm", "off")
                .sweep("illness_rate", 0.0).sweep("age_step", 0.0).sweep("body_mend", False).sweep("tend_share", 1.0))
    w = build_realm(seed, fixtures=fixtures)
    scale = w.fixtures.get("condition_scale")
    for faction, home in ((PLAYED, HOME), (FOE, TARGET)):
        _station(w, _commander(w, faction), home)
        for c in _cohorts(w, faction)[COHORTS_PER_SIDE:]:
            w.persons[c] = replace(w.persons[c], weight=1)       # a place of weight 1 raises no army (`cohorts_raisable` lists weights over 1): the builder's size of the fight. A fixture built before `install`, not a runtime writer: `replace` swaps the record rather than assigning `weight`, which the owners' sweep (`test_territorial_subsistence`) reserves to CENSUS and MATTER
        for rung in sorted({world_q.residence_of(w)[c] for c in _cohorts(w, faction)}):
            for kind in TRAINING_SITES:
                sid = f"s_{rung}_{kind}"
                w.sites[sid] = Site(sid, rung, kind, condition=scale)
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)     # the premise is folded with the task draw off: every `recruit` raises its men
    try:
        install(w, [PLAYED, FOE])
        # an army is raised to its PEACE strength (v17 ARMY/1) and these two fight a war: each commander sets the war footing and musters, under the same flat fold
        driver = SeasonDriver(w)
        for faction in (PLAYED, FOE):
            who = _army_holder(w, faction)
            for verb, payload in (("order_unit", {"footing": "war"}), ("recruit", {}), ("assign_troops", {})):      # every kind already has a unit
                kinds = _fold(w, driver, military_menu.act_for(w, who, verb, **payload))
                if f"{verb}.refused" in kinds:
                    raise RuntimeError(f"field scene: {faction}'s {verb} was refused ({kinds}); the scene would open under war strength")
    finally:
        w.fixtures = played
    scenarios.hear(w, _army_holder(w, PLAYED), TARGET)
    scenarios.hear(w, _army_holder(w, FOE), HOME)
    # B22.29: `march` forms only on a `Field`, against a faction its marcher knows he is at war with, so the played faction's commander declares on the foe through the real fold.
    commander = _army_holder(w, PLAYED)
    seat = next(t.object for t in w.persons[commander].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and MUSTER_ACT in t.granted_acts and seat_faction(w, t.object) == PLAYED)
    scenarios.step(w, SeasonDriver(w), Act("a_field_war", commander, "declare", payload={"subject": FOE}, via=seat))
    return w


def _army_holder(w: World, faction: str) -> str:
    """The commander of `faction`'s army as it stands: the holder of its Record."""
    return world_q.hold_force(w, world_q.army_of(w, faction)).subject


def seat(w: World) -> str:
    """THE PLAYED FACTION'S COMMANDER: the holder of its army (the `field` row's default seat)."""
    return _army_holder(w, PLAYED)


def field_ending(w: World, pid: Optional[str], seasons_left: int) -> Optional[str]:
    """THE SCENARIO'S ENDING, read off the world (`scenarios.Scenario.ending`): `line_extinct` for a seat with no person; `holds_both` when the seat's faction
    holds both settlements, `loses_both` when the other does (by the aggressor's own `seize` after a `Won` on a march into held land, B23, or a `surrender`:
    both write the `hold`, and a holder is read where `world_q.holder_faction_of` reads it); `time` when no season is left; else `None`."""
    if pid is None or pid not in w.persons:
        return "line_extinct"
    mine = world_q.faction_holding(w, pid)
    held = {world_q.holder_faction_of(w, rung) for rung in (HOME, TARGET)}
    if held == {mine}:
        return "holds_both"
    if len(held) == 1 and None not in held:
        return "loses_both"
    return "time" if seasons_left <= 0 else None


#: What each ending is for the seat (`scenarios.ENDING_KINDS`).
FIELD_KINDS = {"holds_both": "won", "loses_both": "lost", "line_extinct": "lost", "time": "drawn"}


def ending_kind(report: "Report") -> Optional[str]:
    """`won`, `lost` or `drawn` for the played faction: the `FIELD_KINDS` (or, for the `squad` scenario, `SQUAD_KINDS`) row applied to the name `field_ending` gave the run, `None` while the run had not ended."""
    return {**FIELD_KINDS, **SQUAD_KINDS}.get(report.ending)


# ======================================================================================
# THE PLAY
# ======================================================================================
@contextmanager
def _both_postures():
    """`march_postures: [storm, besiege]` FOR THIS WORLD'S PLAY ONLY: the roster the seam checks a march's posture against and the range the chooser fans it over
    (`data/verbs.py::CHOICE_RANGES`), widened for the run and put back after, so the shipped `[storm]` is what every other run reads. A `Fixtures` value cannot
    carry it (the roster is read off the module, not a world), so the widening is this one scope. B22 ships the roster as `[storm, besiege]` and deletes this."""
    was, was_range = rosters.MARCH_POSTURES, verbs.CHOICE_RANGES[rosters.MARCH_POSTURE_KEY]
    both = tuple(was) + tuple(p for p in (rosters.BESIEGE,) if p not in was)
    rosters.MARCH_POSTURES, verbs.CHOICE_RANGES[rosters.MARCH_POSTURE_KEY] = both, both
    try:
        yield
    finally:
        rosters.MARCH_POSTURES, verbs.CHOICE_RANGES[rosters.MARCH_POSTURE_KEY] = was, was_range


def _records(w: World, tick0: int) -> tuple:
    """Each band Event of a field or a siege in the log, as a `FieldRecord`, in order. A season is the ticks since the build (`w.tick` advances once a season)."""
    out = []
    for e in w.log:
        kind = str(e.kind)
        if kind.startswith(FIELD_PREFIX) or kind == SIEGE_KIND:
            out.append(FieldRecord(int(e.emitted_at) - tick0, kind, str(e.degree), tuple((str(o.predicate), o.value) for o in e.observed)))
    return tuple(out)


def _named(w: World) -> dict:
    """The persons the report names -- both commanders and every cohort either army may raise -- `{person: faction}`."""
    return {**{c: f for f in (PLAYED, FOE) for c in _cohorts(w, f)}, **{_army_holder(w, f): f for f in (PLAYED, FOE)}}


def _under_arms_of(w: World, pid: str) -> int:
    """The men of cohort `pid` held on the unit rows of the army Records (`assigned`): where `aftermath.recuperation` is on (shipped) a field's loss is written here and not on the body, so a field hurts a cohort by this falling."""
    return sum(n for r in w.records.values() if r.kind == "army" for u in r.subject_matter["units"] for c, n in u.get("assigned", ()) if c == pid)


def _row(w: World, named: dict) -> dict:
    return {p: (w.persons[p].body, tuple(w.persons[p].stance), world_q.home_of(w).get(p), _under_arms_of(w, p)) for p in named if p in w.persons}


def window_decider(policy: Policy) -> Callable:
    """The `PlayHost` decider for the field role that answers for side A, the attacker the played faction is, with `policy.window`; for side B and for a policy with
    no `window` it answers `None`, no action, which the module takes as a decider answering `none` (`massbattle._window_hook`)."""
    def decide(view: "FieldWindowView") -> Optional["CommanderAction"]:
        return policy.window(view) if policy.window is not None and view.side == "A" else None
    return decide


def apply_orders(w: World, policy: Policy) -> tuple:
    """Give the played army the standing orders `policy.orders` names, as hand-built `order_unit` acts folded between seasons (`army_presets._fold`: the fold
    `install` raises the army through), and return the event kinds folded, `()` for a policy that gives none. A refusal is the verb's: each fold must be an `army.ordered`."""
    if policy.orders is None:
        return ()
    who = seat(w)
    driver, kinds = SeasonDriver(w), []
    for unit, rows in policy.orders(military_menu.menu(w, who)):
        got = _fold(w, driver, military_menu.act_for(w, who, "order_unit", name=unit, standing_orders=tuple(rows)))
        if got != ["army.ordered"]:
            raise ValueError(f"policy {policy.name!r}: the standing orders for unit {unit!r} were not taken ({got})")
        kinds += got
    return tuple(kinds)


def _armies(w: World, before: dict, after: dict) -> tuple:
    """Each army's `ArmyRow` as the run leaves it, the played one first."""
    out = []
    for faction in (PLAYED, FOE):
        rid = world_q.army_of(w, faction)
        if rid is None:
            continue
        who, record = _army_holder(w, faction), w.records[rid].subject_matter
        out.append(ArmyRow(faction, who, world_q.home_of(w).get(who), tuple(
            (u["name"], sum(n for _c, n in u["assigned"]), tuple((c, before[c][0], after[c][0]) for c, _n in u["assigned"] if c in before and c in after))
            for u in record["units"])))
    return tuple(out)


def play(seed: int, policy: Policy, seasons: int = 2) -> Report:
    """Play the `field` scenario at `seed` under `policy` for at most `seasons` seasons and report it. The seat is `scenarios.SCENARIOS["field"].seat`'s; each
    season the policy is shown its `Sight` once, at the first deliberation that offers a `march` on `TARGET` in the posture it names, and that offer is the
    seat's whole pick (a policy that names none sits). The loop is `scenarios.run`'s."""
    from . import scenarios
    held: dict = {}
    chosen: list = []
    shown: list = []

    def pick(sheet) -> list:
        w, actor = held["w"], sheet.person_id
        season = w.tick - held["tick0"]
        if season in held["asked"]:
            return []
        records = _records(w, held["tick0"])
        seat = exercisable_seats(w.persons[actor], VERB_TABLE["march"])
        shown_now: list = []

        def estimate() -> dict:
            if not shown_now:
                shown_now.append(field_estimate(w, actor, seat[0] if seat else None, TARGET))
            return shown_now[0]
        look = Sight(season, actor, TARGET, military_menu.menu(w, actor), estimate,
                     next((r for r in reversed(records) if r.kind.startswith(FIELD_PREFIX)), None))
        posture = policy.march(look)
        if posture is None:
            held["asked"].add(season)
            return []
        for i, c in enumerate(sheet.candidates):
            if c.verb == "march" and c.subject == TARGET and c.operands.get(rosters.MARCH_POSTURE_KEY, rosters.STORM) == posture:
                held["asked"].add(season)
                chosen.append((season, TARGET, posture))
                shown.extend(shown_now)             # the estimate the policy asked for, if it asked
                return [i]
        return []

    playing: set = set()                  # the persons the host plays: the seat, known once the world is built (`on_build`); `PlayHost` reads it by `in`

    def on_build(w: World) -> None:
        playing.add(seat(w))
        apply_orders(w, policy)         # a WRITE, the one `on_build` makes: the standing orders are the army's own record, given before any season as `install` raised it
        held.update(w=w, tick0=w.tick, asked=set(), named=_named(w))
        held["before"] = _row(w, held["named"])
    out = scenarios.run("field", seed, seasons, pick=None if policy.march is None else pick, on_build=on_build,      # the `field` row's `scope` widens `march_postures` (`_both_postures`)
                        host=PlayHost(playing, deciders={FIELD_ROLE: window_decider(policy)} if policy.march is not None else {}))
    w, named = out["world"], held["named"]
    before, after = held["before"], _row(w, named)
    fields = _records(w, held["tick0"])
    return Report(
        seed, policy.name, out["seasons"], tuple(chosen), tuple(shown), fields, tuple((f.season, f.kind, f.degree) for f in fields),
        tuple(PersonRow(p, named[p], (before[p][0], after[p][0]), (before[p][1], after[p][1]), (before[p][2], after[p][2])) for p in sorted(before) if p in after),
        frozenset(p for p in before if p in after and (after[p][0] < before[p][0] or after[p][3] < before[p][3])), out["ending"], out["kind"],
        tuple((rung, world_q.holder_faction_of(w, rung)) for rung in (HOME, TARGET)), _armies(w, before, after), out["hash"])


# ======================================================================================
# THE SQUAD SCENARIO (B30.06, `IS-MB-04`): three named persons against two, no army and no cohort, so the scale rule hands the march to the squad entry
# ======================================================================================
#: The attackers (Hafenmark, stood at `HOME`, in the id order the places are laid in: files 1, 2, 3 of the front row) and the defenders (Varfell, at `TARGET`). Three against two is
#: the size of the realm's seed-2 battle the squad proposal's gate 1 reads `[ASSUMPTION: basis the proposal's gate 1]`. Ids of this builder's own world, as `HOME` and `TARGET` are.
SQUAD_ATTACKERS = ("p_npc_050", "p_npc_071", "p_npc_072")
SQUAD_DEFENDERS = ("p_npc_052", "p_npc_002")
#: The two members of the attackers who hold a seat the `march` verb is exercised through (the duchess's, the military commander's): the one who marches is the side's leader
#: (`seam/wrappers/mass_battle.py::squad_input`), and his place is his order among the claimants, first (`leader_front`) or last (`leader_rear`).
SQUAD_LEADERS = ("p_npc_050", "p_npc_072")
#: What each ending is for the seat: the field was fought and the defenders were put out (`foe_out`), the attackers were (`seat_out`), the field stood (`stood`), no march was made (`time`).
SQUAD_KINDS = {"foe_out": "won", "seat_out": "lost", "stood": "drawn", "line_extinct": "lost", "time": "drawn"}
_SQUAD_DEGREES = {"Won": "foe_out", "Lost": "seat_out", "Drawn": "stood"}


def build_squad(seed: int = 0) -> World:
    """THE `squad` ROW'S BUILDER: the shipped realm at the seed with `SQUAD_ATTACKERS` stood at `HOME` and `SQUAD_DEFENDERS` at `TARGET`, each a weight-1 person (no army is raised,
    so no side has an order of battle and none holds a cohort: `seam/wrappers/mass_battle.py::squad_field`), the seat's leader having heard of the foe's settlement and declared war on the foe (B22.29: `march` forms only on a war enemy). A SIDE'S SHEET
    is what `squad_input` lays: places in claimant order and the empty set of standing orders (no realm writer of a person's standing orders exists yet). Draws nothing of its own."""
    from . import scenarios
    w = build_realm(seed, fixtures=REALM_FIXTURES.sweep("armies_at_build", "off"))       # B22.33: the shipped realm holds armies; this world has none, so no side has an order of battle
    for who, place in ((SQUAD_ATTACKERS, HOME), (SQUAD_DEFENDERS, TARGET)):
        for pid in who:
            _station(w, pid, place)
    held = tuple(tuple(world_q.mustered(w, place, faction)) for place, faction in ((HOME, PLAYED), (TARGET, FOE)))
    assert held == (SQUAD_ATTACKERS, tuple(sorted(SQUAD_DEFENDERS))), f"the squad world holds {held!r}"
    for pid in SQUAD_LEADERS:
        scenarios.hear(w, pid, TARGET)
    # B22.29: `march` forms only against a faction its marcher knows he is at war with, so the first leader declares on the foe through the real fold, from the seat that musters (as `build` does).
    seat = next(t.object for t in w.persons[SQUAD_LEADERS[0]].tenures if t.kind == "hold" and t.live and t.object in w.offices
                and MUSTER_ACT in t.granted_acts and seat_faction(w, t.object) == PLAYED)
    scenarios.step(w, SeasonDriver(w), Act("a_squad_war", SQUAD_LEADERS[0], "declare", payload={"subject": FOE}, via=seat))
    return w


def squad_seat(w: World) -> str:
    """The `squad` row's default seat: the first of `SQUAD_LEADERS` (`leader_front`)."""
    return SQUAD_LEADERS[0]


def squad_ending(w: World, pid: Optional[str], seasons_left: int) -> Optional[str]:
    """THE SQUAD SCENARIO'S ENDING, read off the world: `line_extinct` for a seat with no person; the name of the band of the last field the log holds (`_SQUAD_DEGREES`); `time` when no
    season is left and none was fought; else `None`."""
    if pid is None or pid not in w.persons:
        return "line_extinct"
    for e in reversed(w.log):
        if str(e.kind).startswith(FIELD_PREFIX) and str(e.degree) in _SQUAD_DEGREES:
            return _SQUAD_DEGREES[str(e.degree)]
    return "time" if seasons_left <= 0 else None


def play_squad(seed: int, policy: Policy, seasons: int = 2) -> Report:
    """Play the `squad` scenario at `seed` under `policy` (`leader_front` or `leader_rear`: who of the attackers marches) for at most `seasons` seasons and report it. The seat's pick is
    the one `march` on `TARGET` in the `storm` posture, made the first season; the loop is `scenarios.run`'s. The Report holds no army row (there is none)."""
    from . import scenarios
    if policy.leader is None:
        raise ValueError(f"policy {policy.name!r} names no leader: the `squad` scenario is played under {sorted(n for n, p in POLICIES.items() if p.leader)}")
    held: dict = {}

    def pick(sheet) -> list:
        for i, c in enumerate(sheet.candidates):
            if c.verb == "march" and c.subject == TARGET and c.operands.get(rosters.MARCH_POSTURE_KEY, rosters.STORM) == rosters.STORM and not held.get("marched"):
                held["marched"] = True
                return [i]
        return []

    def on_build(w: World) -> None:
        held.update(w=w, tick0=w.tick, named={p: f for f, who in ((PLAYED, SQUAD_ATTACKERS), (FOE, SQUAD_DEFENDERS)) for p in who})
        held["before"] = _row(w, held["named"])
    out = scenarios.run("squad", seed, seasons, pick=pick, on_build=on_build, person=policy.leader)
    w, named = out["world"], held["named"]
    before, after = held["before"], _row(w, named)
    fields = _records(w, held["tick0"])
    return Report(
        seed, policy.name, out["seasons"], ((0, TARGET, rosters.STORM),) if held.get("marched") else (), (), fields, tuple((f.season, f.kind, f.degree) for f in fields),
        tuple(PersonRow(p, named[p], (before[p][0], after[p][0]), (before[p][1], after[p][1]), (before[p][2], after[p][2])) for p in sorted(before) if p in after),
        frozenset(p for p in before if p in after and (after[p][0] < before[p][0] or after[p][3] < before[p][3])), out["ending"], out["kind"],
        tuple((rung, world_q.holder_faction_of(w, rung)) for rung in (HOME, TARGET)), (), out["hash"])


# ======================================================================================
# THE POLICIES (B20.12, `IS-MB-01` step 1)
# ======================================================================================
def _massbattle():
    """The mass-battle module, reached by the role `mass_battle.resolve_field` (`engine/` names no subsystem by import): the policies below build the module's own
    `CommanderAction` from it where they are written, at a window, long after import."""
    return sys.modules[composition.require(FIELD_ROLE).__module__]


def _storm_at_once(sight: Sight) -> Optional[str]:
    return rosters.STORM if sight.season == 0 else None


def _fall_back_rows(menu: military_menu.MilitaryMenu) -> tuple:
    """Every unit's standing order `(own_strength:F, {stance: retreat})` at the highest `F` the closed set offers (`battle_orders.RETREAT_AT` less `none`): the unit
    turns and gives ground once it is down to that share of its starting strength."""
    f = max(float(share) for share in battle_orders.RETREAT_AT if share != "none")
    return tuple((unit, ((f"own_strength:{f}", {"stance": "retreat"}),)) for unit, _roles in menu.orders)


#: The signal the `signal_then_hold` script fires, and the posture it orders its unit to. The names are this script's own (`ORDER_BEHAVIOURS`' `stance`, `Order`'s signal name).
SCRIPT_SIGNAL = "advance"
SCRIPT_HOLD = {"stance": "hold"}


def _signal_then_hold(view) -> Optional["CommanderAction"]:
    """MGR gate 2's script: fire a signal at window 1; at window 2 order the first unit still in the field to hold."""
    if view.window == 1:
        return _massbattle().CommanderAction("signal", arg=SCRIPT_SIGNAL)
    if view.window == 2:
        unit = next((row[0] for row in view.units if not row[2]), None)           # a row is (name, share, routed, ...)
        return None if unit is None else _massbattle().CommanderAction("order", unit=unit, arg=dict(SCRIPT_HOLD))
    return None


#: The closed mapping of name to player-proxy (`besiege_then_storm` joins when `IS-MB-02` lands, B22). `storm`: march at once, no action at any window.
#: `fall_back_early`: `storm` with every unit's fall-back point at its highest. `signal_then_hold`: `storm` with the window script above. `auto`: no callback; the
#: chooser decides the seat's pick whole and nobody acts at a window (the delegated battle: B20.19's decider for an unplayed commander is passed only where `npc_decider_roles` names the role, and none does yet).
POLICIES = {p.name: p for p in (
    Policy("storm", _storm_at_once),
    Policy("fall_back_early", _storm_at_once, orders=_fall_back_rows),
    Policy("signal_then_hold", _storm_at_once, window=_signal_then_hold),
    Policy("auto", None),
    Policy("leader_front", _storm_at_once, leader=SQUAD_LEADERS[0]),
    Policy("leader_rear", _storm_at_once, leader=SQUAD_LEADERS[1]),
)}


# ======================================================================================
# THE COMMAND LINE (`IS-MB-01` step 3)
# ======================================================================================
def render(r: Report) -> str:
    """The Report as text: the seat's marches and what it was shown, each band the world drew, who was hurt, then the last block (where each army stands, each unit
    row's losses, who holds each settlement), the `content_hash` and, last, the ending and its kind -- a draw is a state a player can act on, never a blank."""
    out = [f"field seed={r.seed} policy={r.policy} seasons={r.seasons}"]
    out += [f"march  season {s}: {t} on posture {p}" for s, t, p in r.choices] or ["march  none"]
    out += [f"shown  {', '.join(f'{k} {v:.2f}' for k, v in e.items() if isinstance(v, float) and k != 'samples')}" for e in r.estimates]
    out += [f"band   season {s}: {k} ({d})" for s, k, d in r.bands] or ["band   none drawn"]
    out.append("hurt   " + (", ".join(sorted(r.hurt)) or "nobody"))
    for a in r.armies:
        out.append(f"army   {a.faction} under {a.commander} stands at {a.place}")
        for name, troops, cohorts in a.units:
            out.append(f"  unit {name}: {troops} troops; cohort bodies " + ", ".join(f"{c} {b0} -> {b1}" for c, b0, b1 in cohorts))
    out.append("holds  " + ", ".join(f"{rung} by {holder}" for rung, holder in r.standing))
    out.append(f"content_hash {r.hash}")
    out.append(f"ending {r.ending}: {ending_kind(r)}")
    return "\n".join(out)


def main(argv: Optional[list] = None) -> int:
    """`python -m engine.season.harness.field_scene --seed S --policy NAME [--seasons N] [--squad]`: play the `field` scenario (the `squad` one with --squad) under a named policy and print its Report."""
    ap = argparse.ArgumentParser(prog="field_scene", description=main.__doc__)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--policy", choices=sorted(POLICIES), default=None, help="default `storm`; with --squad, `leader_front`")
    ap.add_argument("--squad", action="store_true", help="play the `squad` scenario (three persons against two) under `leader_front` or `leader_rear`")
    ap.add_argument("--seasons", type=int, default=2, help="the season cap: a run still undecided at it ends `time`, a draw")
    a = ap.parse_args(argv)
    name = a.policy or ("leader_front" if a.squad else "storm")
    if a.squad != (POLICIES[name].leader is not None):
        raise SystemExit(f"policy {name!r} is {'not ' if a.squad else ''}a squad policy: " + ("use leader_front or leader_rear" if a.squad else "drop --squad"))
    print(render((play_squad if a.squad else play)(a.seed, POLICIES[name], a.seasons)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
