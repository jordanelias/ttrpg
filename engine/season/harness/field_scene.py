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
Built under `Fixtures` that un-withhold `marshal` and `surrender` (`withheld_verbs`), so the seat is offered them, for this world only: the shipped realm's
fixtures are not touched (`REALM_FIXTURES.sweep` returns a new value) and `build_realm(seed)` is what it was.

THE POLICY (`Policy`, `Sight`). A policy is what the seat's player chooses: `march(sight)` is the posture to march on the foe with this season (`storm`,
`besiege`) or `None` to sit; `window(view)` answers a `FieldWindowView` with a `CommanderAction` (`None`: no action). A policy sees
`Sight`: the season, the military menu, `estimate()` (the odds a field would deal, `field_estimate`, drawn only when asked) and the last field the
world drew. B20.12 adds the closed mapping `POLICIES` of named ones.

[ASSUMPTION: `Sight.last` is the last field's `FieldRecord`, read off its band Event and not the module's `FieldOutcome`, which no seam hands a client
-- the Event carries the same phases, orders and actions (B20.05, B20.06); revert: spy the module entry, which every client would then repeat]
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Callable, Optional

from ..boot.realm import build_realm
from ..data import rosters, verbs
from ..data.fixtures import REALM_FIXTURES
from ..data.verbs import VERB_TABLE
from ..decision.options import exercisable_seats
from ..queries import world_q
from ..queries.inputs import PlayHost
from ..seam.wrappers.mass_battle import field_estimate
from ..state.carriers import Site, Tenure
from ..state.world import World
from . import military_menu
from .flat_fold import flat_fold_fixtures
from .army_presets import install

# `CommanderAction` and `FieldWindowView` are the mass-battle module's own types, named in annotations only: `engine/` names no subsystem by import
# (`tests/valoria/test_engine_does_not_import_systems.py`), and a policy that answers a window builds its `CommanderAction` where it is written.
__all__ = ["PLAYED", "FOE", "HOME", "TARGET", "FIELD_KINDS", "Policy", "Sight", "FieldRecord", "PersonRow", "Report", "build", "seat", "field_ending", "play"]

#: The two factions of the scenario, and the settlement each holds and its commander stands in. Ids of this builder's own world (as `scenarios.inquiry_world`'s
#: are), never game vocabulary: each is a Hafenmark / Varfell cohort town of the realm, 10 cohorts of weight 2 a side, so the armies are the same size.
PLAYED, FOE = "fac_hafenmark", "fac_varfell"
HOME, TARGET = "set_s_016", "set_s_026"
#: How many of its cohorts each army is raised from (`_cohorts`, in id order; the rest are set to weight 1, which raises nothing): the size of the fight, and an instrument budget.
#: A field of two cohorts a side is 4,000 troops and runs in seconds; the faction's ten (20,000) take about 90 s a field (`body`-level `separate_all_bodies`).
# [JUSTIFIED: an INSTRUMENT BUDGET, not a rule of the game -- the smallest fight that still draws a band, sized so a played scenario runs in seconds; no design document names it; raising it changes no verdict the scenario reports, only its running time]
COHORTS_PER_SIDE = 2
#: The verbs the shipped realm withholds from formation that this world un-withholds (`Fixtures withheld_verbs`): the seat is offered both. The army verbs
#: stay withheld: their command is the act's payload, which no Candidate carries (`harness/military_menu.py`), so a formed one is refused.
UNWITHHELD = ("marshal", "surrender")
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
    with this season, or `None` for no march; `window(view)` -> the `CommanderAction` at a window of the attacking side the player commands (`None`, or no `window`: no action at
    any window, which equals the battle delegated)."""
    name: str
    march: Callable[[Sight], Optional[str]]
    window: Optional[Callable[["FieldWindowView"], Optional["CommanderAction"]]] = None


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
class Report:
    """What `play` hands back. `choices` are the seat's marches, `(season, target, posture)`; `estimates` the estimate shown with each (a dict); `fields` each
    band Event the world drew, in order (`FieldRecord`); `bands` `(season, kind, degree)` of each; `people` every named person's row; `hurt` the persons whose
    `body` fell; `ending` the scenario's name for how it ended and `kind` its member of `ENDING_KINDS`; `standing` who holds each settlement at the end; `hash` the
    world's `content_hash`."""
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
    fixtures = REALM_FIXTURES.sweep("withheld_verbs", tuple(v for v in REALM_FIXTURES.get("withheld_verbs") if v not in UNWITHHELD))
    w = build_realm(seed, fixtures=fixtures)
    scale = w.fixtures.get("condition_scale")
    for faction, home in ((PLAYED, HOME), (FOE, TARGET)):
        _station(w, _commander(w, faction), home)
        for c in _cohorts(w, faction)[COHORTS_PER_SIDE:]:
            w.persons[c].weight = 1                              # a place of weight 1 raises no army (`cohorts_raisable` lists weights over 1): the builder's size of the fight
        for rung in sorted({world_q.residence_of(w)[c] for c in _cohorts(w, faction)}):
            for kind in TRAINING_SITES:
                sid = f"s_{rung}_{kind}"
                w.sites[sid] = Site(sid, rung, kind, condition=scale)
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)     # the premise is folded with the task draw off: every `recruit` raises its men
    try:
        install(w, [PLAYED, FOE])
    finally:
        w.fixtures = played
    scenarios.hear(w, _army_holder(w, PLAYED), TARGET)
    scenarios.hear(w, _army_holder(w, FOE), HOME)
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


def _row(w: World, named: dict) -> dict:
    return {p: (w.persons[p].body, tuple(w.persons[p].stance), world_q.home_of(w).get(p)) for p in named if p in w.persons}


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

    def decide(view: "FieldWindowView") -> Optional["CommanderAction"]:
        """`None` is no action: the module takes none for it, which is a decider answering `none` (`massbattle._window_hook`)."""
        return policy.window(view) if policy.window is not None and view.side == "A" else None

    playing: set = set()                  # the persons the host plays: the seat, known once the world is built (`on_build`); `PlayHost` reads it by `in`

    def on_build(w: World) -> None:
        playing.add(seat(w))
        held.update(w=w, tick0=w.tick, asked=set(), named=_named(w))
        held["before"] = _row(w, held["named"])
    with _both_postures():
        out = scenarios.run("field", seed, seasons, pick=pick, on_build=on_build, host=PlayHost(playing, deciders={FIELD_ROLE: decide}))
    w, named = out["world"], held["named"]
    before, after = held["before"], _row(w, named)
    fields = _records(w, held["tick0"])
    return Report(
        seed, policy.name, out["seasons"], tuple(chosen), tuple(shown), fields, tuple((f.season, f.kind, f.degree) for f in fields),
        tuple(PersonRow(p, named[p], (before[p][0], after[p][0]), (before[p][1], after[p][1]), (before[p][2], after[p][2])) for p in sorted(before) if p in after),
        frozenset(p for p in before if p in after and after[p][0] < before[p][0]), out["ending"], out["kind"],
        tuple((rung, world_q.holder_faction_of(w, rung)) for rung in (HOME, TARGET)), out["hash"])
