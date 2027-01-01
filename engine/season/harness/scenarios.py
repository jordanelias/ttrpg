"""`harness.scenarios` -- ONE REGISTRY OF SCENARIOS AND ONE LOOP THAT RUNS ANY OF THEM (`IS-B2-CORE-01`, `IS-B3-GO-01`).

A *scenario* is a standalone playable setup of one subsystem: a world, never a code path. `SCENARIOS` is the
one mapping from a name to its row; `run` is the one season loop that plays a row; every later entry
(`headless --world`, `play_surface --scenario`, `harness.valley`, `field_scene`, `governance_spine play`,
`storybar --world`, the port gate's `scenario:` names) resolves its name here and keeps no list of its own.

    python -m engine.season.harness.scenarios <name> --seed S --seasons K [--person P] [--play | --script FILE] [--developer]

THE ROW (`Scenario`, frozen):
  * `build(seed) -> World`    -- the world. A builder places a person through `boot/realm.py::place_person`; the `season`
                                 world (`carin.build_world`, moved from `headless`) and `inquiry_world` assign their rungs, offices and
                                 propositions directly AT BUILD, before any season (the apparatus's precedent: the hand-built worlds of `tests/`). A scenario whose opening
                                 situation is made by acts folds them inside `build`; the row has no field for them.
  * `seat(w) -> str`          -- the default seated person (`--person` overrides it). `None` is a row with NO default seat (`life`): `run` refuses
                                 a call with no `person`, and the command line prints the creation sheet and exits.
  * `ending(w, pid, seasons_left) -> str | None` -- a reader of the world: the ending's name, or `None` while the run goes on.
                                 `pid` is the seated person now bound (`None` only once no named adult lives to be taken up) and
                                 `seasons_left` the seasons `run` has yet to play.
  * `kinds`                   -- from each name `ending` can return to a member of `ENDING_KINDS`: whether it is a win, a
                                 loss or a draw for the seated person. The row refuses a value outside the tuple at
                                 construction; `run` refuses an ending whose name `kinds` does not hold. A reader's
                                 whole range cannot be known at construction, so the second half is checked where the
                                 name is returned (`tests/test_scenarios_runner.py`, over every registered row).
  * `verbs`                   -- the verb set the chooser draws from; `None` is `resolvable_verbs()`.
  * `role`                    -- the composition role the scenario exists to enter, for the integrated check.
  * `unreached`               -- composition roles (members of `engine.substrate.composition.ROLES`) whose entry count must
                                 read 0 on this world; `run` returns the counts, no reader is added.
  * `reading(w, pid) -> str`  -- the row's own figure for the summary line (B11.76): a computed read of the world at the run's end, stored
                                 nowhere. `None` prints none.
  * `answer(w, pid) -> str`   -- what the world holds that the seated person does not, printed only under `--developer` and only after the
                                 run has ended, never per stretch (B11.76, A-49: nothing is revealed in play). `None` prints none.

THE LOOP (`run`) is `populated.run`'s: the chooser comes from `boot/chooser.py::chooser`, the seat is bound through
`play_surface.dispatching_chooser`, `SeasonDriver.season` is called with the fixtures' `contest_max_depth`, a dead seat is
re-bound between seasons by `play_surface.carry_on`, and the run stops when `ending` names one. With `pick=None` the seat
takes the shipped ranking whole (`decision/sheet.py::take_ranked`), which is the automated run by construction.
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field, replace
from typing import Callable, Mapping, Optional

from ...substrate import composition
from ..data import goals as goals_data
from ..data.days import LATER, NO, YES, season_days
from ..data.fixtures import DEFAULT_FIXTURES, Fixtures
from ..data.matrix import Step, WriteClass
from ..data.rosters import COVERT_KINDS, SEEN_PREDICATE, faction_prop_id
from ..data.verbs import CONCLUDED_STEM
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from ..seam import Resolution
from ..decision.sheet import DevelopmentSheet, Picks, creation_sheet, development_space, seat as bind_seat, take_ranked
from ..boot.chooser import chooser
from ..boot.realm import build_realm, place_person, seed_goals
from ..gaps import Forbidden
from ..loop.effects_migration import SET_OUT
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..queries import world_q
from ..state.attribution import actor_of, anchor_of, causing_act, event_by_id, live_cover
from ..state.carriers import Act, Claim, Office, Proposition, Question, Rung, Tenure, generated_attributes
from ..state.gate import DISPOSABLE_KINDS, UNDECLARED_DISPOSAL
from ..state.ids import H, draw_factory
from ..state.world import SnapshotRefused, World, decode, snapshot_world_seed
from .flat_fold import flat_fold, flat_fold_fixtures, journeys_arrive_here      # the one place a world asks for the flat fold; `trail_world` is built at it
from . import probes as P
from . import valley                                      # the `valley` row's own module; it reaches `run` below by a function-local import
from .carin import build_world
from .governance_spine import ACCUSED, ACCUSER, HEARING_ENDINGS, build_hearing, hearing_ending, sitting_events, sitting_exchanges, sitting_writes
from .play_surface import NobodyCalled, PAGE_MORE, Pages, board, carry_on, creation_lines, deliberation_lines, dispatching_chooser, person_called

#: What an ending is for the seated person. The one closed tuple; a row's `kinds` values are members of it.
ENDING_KINDS = ("won", "lost", "drawn")


@dataclass(frozen=True, kw_only=True)
class Scenario:
    build: Callable[[int], World]
    seat: Optional[Callable[[World], str]]
    ending: Callable[[World, Optional[str], int], Optional[str]]
    verbs: Optional[frozenset] = None
    role: Optional[str] = None
    kinds: Mapping[str, str] = field(default_factory=dict)
    unreached: frozenset = frozenset()
    reading: Optional[Callable[[World, Optional[str]], str]] = None
    answer: Optional[Callable[[World, Optional[str]], str]] = None

    def __post_init__(self):
        object.__setattr__(self, "kinds", dict(self.kinds))
        bad = {n: k for n, k in self.kinds.items() if k not in ENDING_KINDS}
        if bad:
            raise Forbidden(f"ending kinds {bad!r} are outside {ENDING_KINDS!r}", "harness/scenarios.py::Scenario",
                            needs=f"each kind one of {ENDING_KINDS!r}", law="IS-B3-GO-01 (1) -- the closed tuple")
        unknown = sorted(r for r in self.unreached if r not in composition.ROLES)
        if unknown:
            raise Forbidden(f"unreached names {unknown!r}, which are not composition roles", "harness/scenarios.py::Scenario",
                            needs="members of engine.substrate.composition.ROLES", law="IS-B3-GO-01 (2)")
        if self.role is not None and self.role not in composition.ROLES:
            raise Forbidden(f"role {self.role!r} is not a composition role", "harness/scenarios.py::Scenario",
                            needs="a member of engine.substrate.composition.ROLES", law="IS-B2-CORE-01 (1)")


def realm_ending(w: World, pid: Optional[str]) -> Optional[str]:
    """THE REALM ENDING'S NAME: `realm_ended` when `world_q.endings_reached` holds a row with `victory` (read between seasons, so at the last season played), else `None` (a reached `theocracy` is
    nobody's win and stops nothing). v17 S8 (R28): a reached victory ends the run for every seat, and nothing says
    who won or lost until 11_time J5 is answered. `pid` is the seated person, unread. Reads `w`, writes nothing."""
    return "realm_ended" if any(e.victory for e in world_q.endings_reached(w, w.tick - 1)) else None


def season_ending(w: World, pid: Optional[str], seasons_left: int) -> Optional[str]:
    """The `season` row's reader: `realm_ending(w, pid)`'s `realm_ended` when a victory ending is reached; `line_extinct` when the seat has no person (`carry_on` found no living tie); `time` when no season is left; else `None`. In that order."""
    named = realm_ending(w, pid)
    if named is not None:
        return named
    if pid is None:
        return "line_extinct"
    return "time" if seasons_left <= 0 else None


#: The one mapping from a scenario's name to its row; every lane registers its own in its batch. `season` is Carin's case
#: (`headless.build_world`) as a played scenario, seated on its first person in id order; the world is built to need no role.
SCENARIOS: dict[str, Scenario] = {
    "season": Scenario(build=build_world, seat=lambda w: sorted(w.persons)[0], ending=season_ending,
                       kinds={"realm_ended": "drawn", "line_extinct": "lost", "time": "drawn"}),
}


def run(name: str, seed: int, seasons: int, pick: Optional[Callable[[DevelopmentSheet], list]] = None,
        host=None, person: Optional[str] = None, on_build: Optional[Callable[[World], None]] = None,
        tie: Optional[Callable[[tuple], object]] = None, ask: Optional[Callable[[object], int]] = None, hands: Mapping[str, Callable] = {}) -> dict:
    """Play `SCENARIOS[name]` at `seed` for at most `seasons` seasons and stop at the first season whose end `ending`
    names one. `pick(sheet) -> indices` decides for the seated person (`person`, else the row's `seat`); `None` takes the
    shipped ranking whole. `ask(situation) -> int` is his pick of one of the questions asked of him (`development_space`'s, B34.16); `None` is the first.
    `tie(offer) -> Continuation` is whom the player takes up, between seasons, when their character has died
    (`play_surface.carry_on`, ED-WR-0137); `None` takes the first offered. `hands` are what the seat says for itself, by name (`own_hands`; `boot/chooser.py::dispatching_chooser` reads them): `answer` to whoever comes to them, `reply` to a question, `follow` with the next; one that is missing, or gives `None`, leaves it to their own judgement. No one is asked after the last season. `host` is `SeasonDriver.season`'s own (`queries/inputs.py::PlayHost`). `on_build(w)` is called once with
    the built world before any season: a client that prints beside `pick` (the command line's board) keeps it; it is handed the
    world itself and is a reader by agreement, as `pick` is.

    Returns `{ending, kind, tick, hash, entries, seasons, seat_deliberations, premise, seat, passed, world}`: `ending` is the ending's name and
    `kind` its member of `ENDING_KINDS` (both `None` while the run goes on), `entries` CI-11's per-role entry counts
    (`harness/aperture.py::engines_entered`; `None` where it cannot count), `seasons` the number played, `seat_deliberations` how many
    times the seated space was asked, `premise` the ids of the acts the build folded (the run's own are the others), `seat` the person
    bound at the end (`None` once no named adult is left) and `passed` the persons the seat has been, in order (the first is the one he
    began as). An ending whose name the row's `kinds` does not hold is REFUSED, not labelled. A row with no `seat` and no `person`
    is REFUSED before it is built."""
    row = SCENARIOS[name]
    if person is None and row.seat is None:
        raise Forbidden(f"scenario {name!r} has no default seat and no person was given", "harness/scenarios.py::run",
                        needs="`person`: a `CreationRow.id` of the built world", law="IS-B2-CHAR-01 (1) -- the seat comes from `--person`")
    w = row.build(seed)
    if on_build is not None:
        on_build(w)
    return _play(name, row, w, seasons, pick, host, person, tie, ask, hands)


def resume(snapshot: bytes, seasons: int, pick: Optional[Callable[[DevelopmentSheet], list]] = None, host=None,
           person: Optional[str] = None, tie: Optional[Callable[[tuple], object]] = None,
           ask: Optional[Callable[[object], int]] = None, fixtures: Optional[Fixtures] = None, hands: Mapping[str, Callable] = {}) -> "dict | SnapshotRefused":
    """Continue a saved run for at most `seasons` more (`IS-B3-GO-03`): `state.world.decode` the `snapshot`, look the name it holds up in `SCENARIOS`, and play `run`'s loop
    (`_play`) from the decoded world, with no `build`. A snapshot `decode` refuses comes back as `decode`'s own `SnapshotRefused`; a snapshot whose name is not a key of
    `SCENARIOS` (a world no scenario built holds `None`) comes back as `SnapshotRefused("scenario", ...)`: by value, as `decode`'s refusals are, since the port loads saves.
    The seat is not saved: it is the row's `seat` of the decoded world, or `person`, the client's own choice (`run`'s; a row with no `seat` refuses a call with no `person`).
    `tie`, `ask` and `hands` are `run`'s, forwarded to `_play` as `run` forwards them (by default the first continuation, the first question and their own judgement).
    The returned dict is `run`'s; its `premise` is the acts the snapshot held, so the run's own are the others, and `seasons` counts those played since the resume.
    `fixtures` is forwarded to `decode`: the fixtures the saved world was built under, which the snapshot holds only as a digest. Left `None`, `DEFAULT_FIXTURES` (every
    hand-built row) is tried, then the fixtures of the realm the snapshot's `world_seed` builds (`life`: `build_realm(seed)`, uncapped), so a client need not know which
    row it saved; a snapshot neither accepts comes back as the first's `SnapshotRefused("fixtures_digest", ...)`."""
    got = decode(snapshot, DEFAULT_FIXTURES if fixtures is None else fixtures)
    if fixtures is None and isinstance(got, SnapshotRefused) and got.reason == "fixtures_digest":
        # `life`'s world carries rows drawn or read at its making in its own fixtures (its tension, B47.08; the heads each town was made with, v19 FIELDS), all a
        # function of the seed the snapshot holds: the second try is that realm's own fixtures, at the cost of building it once.
        seed = snapshot_world_seed(snapshot)
        again = None if seed is None else decode(snapshot, build_realm(seed).fixtures)
        if again is not None and not isinstance(again, SnapshotRefused):
            got = again
    if isinstance(got, SnapshotRefused):
        return got
    w, name = got
    if name not in SCENARIOS:
        return SnapshotRefused("scenario", ", ".join(sorted(SCENARIOS)), str(name))
    row = SCENARIOS[name]
    if person is None and row.seat is None:
        raise Forbidden(f"scenario {name!r} has no default seat and no person was given", "harness/scenarios.py::resume",
                        needs="`person`: a `CreationRow.id` of the saved world", law="IS-B3-GO-03 -- the seat is not saved")
    return _play(name, row, w, seasons, pick, host, person, tie, ask, hands)


def _play(name: str, row: Scenario, w: World, seasons: int, pick, host, person: Optional[str], tie, ask, hands: Mapping[str, Callable] = {}) -> dict:
    """`run`'s loop over a built or decoded world `w` (`run`'s body after `build`; `resume`'s too): the one place a scenario's seasons are played."""
    from . import aperture                                     # lazy: aperture imports harness modules a row may import in turn
    premise = frozenset(a.id for a in w.acts)
    verbs = resolvable_verbs() if row.verbs is None else row.verbs
    pid = row.seat(w) if person is None else person_called(w, person)
    mint = lambda who, verb, subj: H(w.world_seed, w.tick, who, f"act:{verb}:{subj}")      # `boot/chooser.py::chooser`'s own mint and draw
    draw = draw_factory(w.world_seed, lambda: w.tick)
    asked = {"n": 0}

    def counted(sheet):
        asked["n"] += 1
        return (take_ranked if pick is None else pick)(sheet)
    space = development_space(w.fixtures, mint, counted, verbs=verbs, draw=draw, ask=ask)
    for entry, hand in hands.items():
        setattr(space, entry, hand)
    overrides = bind_seat(creation_sheet(w.persons.values()), pid, space)
    choose = dispatching_chooser(chooser(w, verbs=verbs), overrides)
    d = SeasonDriver(w)
    played = {"n": 0, "seat": pid}
    passed = [pid]
    take = (lambda offer: offer[0]) if tie is None else tie

    sits = {"host": host(pid) if callable(host) else host}        # a host made for whoever is played, once that is known
    already: dict = {}      # a person taken up mid-run -> the ambitions they had met by then, which are none of the player's winning (ED-WR-0137)

    def loop() -> Optional[str]:
        bound, last = carry_on(w, overrides, pid, (), take)
        ended = row.ending(w, bound, seasons)
        while ended is None and played["n"] < seasons:
            d.season(choose, None, contest_max_depth=w.fixtures.get("contest_max_depth"), host=sits["host"])
            played["n"] += 1
            if bound is not None and (bound in w.persons or played["n"] < seasons):      # nobody is asked for a successor when no season is left to play them
                was, (bound, last) = bound, carry_on(w, overrides, bound, last, take)
                if bound is not None and bound != was:
                    passed.append(bound)
                    already[bound] = set(met_ambitions(w, bound))
                    if sits["host"] is not None and was in sits["host"].persons:
                        sits["host"] = replace(sits["host"], persons=frozenset(sits["host"].persons) - {was} | {bound})
            left = seasons - played["n"]
            ended = row.ending(w, bound, left)
            if ended == "fulfilled" and bound in already and set(met_ambitions(w, bound)) <= already[bound]:
                ended = realm_ending(w, bound) or ("unfinished" if left <= 0 else None)
        played["seat"] = bound
        return ended

    ended, entries = aperture.engines_entered(loop)
    if ended is not None and ended not in row.kinds:
        raise Forbidden(f"scenario {name!r} ended {ended!r}, which its `kinds` {sorted(row.kinds)!r} does not hold",
                        "harness/scenarios.py::run", needs="a `kinds` entry beside every ending name the reader can return",
                        law="IS-B2-CORE-01 (1) -- every row states its `kinds` beside its endings")
    return {"ending": ended, "kind": None if ended is None else row.kinds[ended], "tick": w.tick,
            "hash": w.content_hash(), "entries": entries, "seasons": played["n"],
            "seat_deliberations": asked["n"], "premise": premise, "seat": played["seat"], "passed": tuple(passed), "world": w}


# ======================================================================================
# THE INQUIRY WORLDS (B11.70, `08_FI_03` §1): `trail_world`, moved here from `tests/test_fi03_trail.py` unchanged, and
# `inquiry_world`, the scenario built beside it; `trail_world` is no row, `inquiry_world` is the `inquiry` row's builder (B11.76, below).
# ======================================================================================
FAC = faction_prop_id("Valorsmark")
FORGER, INVESTIGATOR, ABOUT = "p_other", "p_high", "p_mid"
FORGE_ID = "fi03_forge"


def hear(w, holder, subject):
    """Put a firsthand claim ON `subject` in `holder`'s own ledger -- what `survey`'s cell asks
    (`own_ledger`, *the surveyor has heard of it*). An existence observation, a stem the reader
    already answers, so the planted belief means nothing beyond *I know this exists*."""
    kind = ("Proposition" if subject in w.propositions else "Person" if subject in w.persons
            else "Rung")
    p = w.persons[holder]
    p.ledger.append(Claim(f"c_{holder}_{subject}_{len(p.ledger)}", holder, subject,
                          f"exists:{kind}", 1, w.tick, "firsthand", 1, "own"))


def step(w, d, *acts):
    """RESOLVE then WITNESS one pass of `acts` through the driver; the Events reach `w.log` between the
    two, as `SeasonDriver.season` puts them there. Returns the Events."""
    w.step = Step.RESOLVE
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts),
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    d.happen(out)                       # logged as of the driver's day, as the season's are
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


def roads_end(w, d) -> list:
    """v17 M.D1: everyone whose road ends this season arrives, all on its last day, as the driver folds a day somebody arrives on. Returns the arrivals' Events, logged."""
    d.day = season_days(w.fixtures)
    return d.happen(d.arrivals(mint_token(w, WriteClass.ACTS)))


def walk(w, d, act):
    """`step` of a journey, with its road gone to the end and WITNESS over the arrival: `act`'s Events but the setting out."""
    out = [e for e in step(w, d, act) if e.kind != SET_OUT]
    came = roads_end(w, d)
    d.witness(mint_token(w, WriteClass.INTERIOR), came)
    return out + came


def hand_over(w, d, act):
    """PLANT a hand-over: the `give` of `act` folded at Success, as `step` folds an act but with no draw (B28.02 made `give` a drawn row, so a world that
    needs the paper in the addressee's hand must not leave it to a band). The Events reach `w.log` and WITNESS as `step`'s do. Returns the Events."""
    w.step = Step.RESOLVE
    out = d._fold(w, mint_token(w, WriteClass.ACTS), act, Resolution(DEGREE_LABEL[Degree.SUCCESS], {}))
    w.log.extend(out)
    w.step = Step.WITNESS
    d.witness(mint_token(w, WriteClass.INTERIOR), out)
    return out


COVER = "rec:cv"


def conceal_forger(w, d):
    """The forger takes a cover (`conceal`, through the fold) and a tick passes: `anchor_of` now answers `COVER` for his
    acts. Asserted, so no test below reads an uncovered world as a covered one."""
    assert [e.kind for e in step(w, d, Act(id="cv", actor=FORGER, verb="conceal", payload={"subject": FORGER}))] == [
        "cover.assumed"]
    assert live_cover(w, FORGER) == COVER
    w.tick += 1


def trail_world(verb="forge", kind="record.forged", second=None, fixtures=None, covered=False):
    """THE WORLD, built through the fold to the moment the investigator holds the forged Record (tick 2).
    Returns `(w, d, rid)`. `verb`/`kind`: the tick-0 act that mints the Record and the one Event it must
    emit -- `forge` by default; step 3's structural control passes `survey` (`faction.surveyed`), which
    mints the same Record id (the id is the act's) into the same hand (a survey writes the sheet, `forge` copies a held sheet: B26.09, so the forge arm also folds one extra `survey` at tick 0).
    `second`: an act id for a SECOND such act by the same man at tick 0 (its own Record, which stays in
    his hand; `second_record` reads it back) -- the C1 test's second forging. `fixtures`: the arm the
    world is built at (v9 SC-02 `22b` step 25's sweeps), else `tiny_world`'s default AT THE FIXED CEILING
    ARM. ⚠ `ceiling_per_pool` (CP-T01-06, shipped True) is swept OFF here: these tests draw until a band
    lands, and they test the trail's closure and deposits, which no arm moves. Examining a forged Record
    composes an obstacle above 2 for a pool-2 investigator, and the per-pool cap lets it stand (2.842 at
    pool 2, against the fixed 2.0), so the draw odds F / P / S / O read 74 / 19 / 7 / 0 % at the fixed
    arm and 90 / 8.05 / 1.95 / 0 % at the shipped one: a hand band (Success or better) is 1.95 % per
    act, and the 60-id sweep, being seeded, does not reach one.

    `covered` (B11.58): the forger `conceal`s first (a live `cover`, `COVER`) and forges a tick later, so the forging
    anchors on the alias (`anchor_of`)."""
    if fixtures is None:
        fixtures = DEFAULT_FIXTURES.sweep("ceiling_per_pool", False)
    w = flat_fold(P.tiny_world(fixtures))   # the builder owns the flat fold: test_odds_of and test_sc02_22b build this world too, unmarked or on their own
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    for pid in (INVESTIGATOR, ABOUT):
        w.add_tenure(Tenure(f"t_commit_{pid}", pid, FAC, "commit", since=0))
    d = SeasonDriver(w)
    hear(w, FORGER, ABOUT)
    if covered:
        conceal_forger(w, d)
    # v12 B26.09: `forge` COPIES A HELD PAPER, so the forger first holds one -- his own survey of `ABOUT`'s faction -- and forges it with himself the name it lies about; `survey` is the control and mints directly.
    payload = {"subject": ABOUT}
    if verb == "forge":
        (seed,) = [e for e in step(w, d, Act(id="fi03_seed", actor=FORGER, verb="survey", payload={"subject": ABOUT})) if e.kind == "faction.surveyed"]
        payload = {"subject": seed.changes[0].subject, "to": FORGER}
    out = step(w, d, Act(id=FORGE_ID, actor=FORGER, verb=verb, payload=payload))
    assert [e.kind for e in out] == [kind], [e.kind for e in out]
    (rid,) = [c.subject for c in out[0].changes]
    if second is not None:
        out = step(w, d, Act(id=second, actor=FORGER, verb=verb, payload=payload))
        assert [e.kind for e in out] == [kind], [e.kind for e in out]
    w.tick += 1
    with journeys_arrive_here():                     # B22.08: a journey is drawn whatever the arm reads, and the premise needs the forger THERE
        assert [e.kind for e in walk(w, d, Act(id="fi03_move", actor=FORGER, verb="move",
                                               payload={"to": "S"}))] == ["travel.moved"]
    assert [e.kind for e in hand_over(w, d, Act(id="fi03_give", actor=FORGER, verb="give",
                                                payload={"subject": rid, "to": INVESTIGATOR}))] == [
        "record.given"]
    assert world_q.hold_force(w, rid).subject == INVESTIGATOR
    w.tick += 1
    return w, d, rid


# THE INQUIRY SCENARIO'S CAST AND PLACES. Ids of this builder's own world (as `trail_world`'s are), never game vocabulary.
FORGE_PLACE, HAND_PLACE, TOWN = "Hf", "Hw", "Sq"       # the hearths the sheet is forged at and handed over at, and the settlement they are in
LEAN_GOAL = "goal_riskbreakers_prevent_corruption"   # the `goals.yaml` row whose lean (`pursuits:`) the investigator's goal takes
CASE_GOAL = "goal_scenario_inquiry"  # the investigator's one goal: the Proposition id and the `data/goals.py` row's id
INQUIRY_CAST = ("p_forger", "p_holder", "p_witness", "p_investigator", "p_bench_a", "p_bench_b")


def inquiry_goal():
    """THE INVESTIGATOR'S ONE GOAL (`08_FI_07` §1, R-44: *the case is a goal*), a `data/goals.py` row parsed through the
    loader's own `parse`: its `object:` is `deed_doers` over `rosters.yaml: covert_kinds` -- the doers his OWN ledger names of
    any covert deed, `person_q.deed_doers` -- so its referents are his suspects, empty until his ledger names someone.
    [ASSUMPTION; medium; Jordan to correct] a scenario goal is authored in the builder as `build_realm`'s ambitions are,
    not drawn; its lean is READ off `goals.yaml`'s `goal_riskbreakers_prevent_corruption` row (`LEAN_GOAL`), the covert-deed goal the realm already authors, never retyped."""
    (g,) = goals_data.parse({"goals": [{
        "id": CASE_GOAL, "org": {"faction": "Valorsmark"}, "text": "an inquirer learns who did the covert deed",
        "object": {"kind": "deed_doers", "kinds": sorted(COVERT_KINDS)}, "pursuits": dict(goals_data.goal(LEAN_GOAL).pursuits),
        "source": "B11.70 -- `harness/scenarios.py::inquiry_goal`"}]})
    return g


def inquiry_world(seed: int = 0) -> World:
    """THE INQUIRY WORLD (`08_FI_03` §1, B11.70): one settlement (`TOWN`, under a duchy and the realm, with two hearths:
    `FORGE_PLACE`, `HAND_PLACE`), six persons placed through `boot/realm.py::place_person` -- `p_forger` (at the forging hearth),
    `p_holder` and `p_witness` (at the handover hearth), and the investigator and the bench's two members (in the settlement) --
    the investigator and the two bench members each holding a seat that may `open_case` (`remit:determine`, scoped to the
    settlement, so the three are the bench `world_q.judging_set` finds there).

    The opening situation is made by the acts, folded as `trail_world`'s are and none planted but the forger's hearing of his
    subject (`hear`, the faction's own sheet): he `forge`s a sheet where nobody else stands, `move`s to the handover hearth and
    `give`s it to the holder with the witness standing by -- so the witness was at the handover and not at the forging, and the
    investigator, who stands at neither, holds nothing of either. The premise is folded with the task draw off (a failed forging
    leaves no sheet); the world is returned at the arm it was built with. The holder's act on the sheet is his own, in the season
    (none is folded here). The investigator holds one goal (`inquiry_goal`), seeded by `boot/realm.py::seed_goals`; the row is
    planted for the reader (`data/goals.py::plant`). No claim of the investigator's names the forger or the sheet."""
    w = World(world_seed=seed)
    for rid, kind, under in (("Rl", "realm", None), ("Dc", "duchy", "Rl"), (TOWN, "settlement", "Dc"), (FORGE_PLACE, "hearth", TOWN),
                           (HAND_PLACE, "hearth", TOWN)):
        w.rungs[rid] = Rung(rid, kind)
        if under is not None:
            w.add_tenure(Tenure(f"t_{rid}_in", rid, under, "contain", 0))
    w.propositions[FAC] = Proposition(FAC, "HOLDS", "Valorsmark", "is a faction of this world", True, 0)
    here = {"p_forger": FORGE_PLACE, "p_holder": HAND_PLACE, "p_witness": HAND_PLACE}
    for pid in INQUIRY_CAST:
        place_person(w, pid, pid[2:].replace("_", " "), here.get(pid, TOWN),
                     attributes=generated_attributes(w.world_seed, pid, w.fixtures.get("generated_attribute_range")))
    for pid, post in (("p_investigator", "Inquirer"), ("p_bench_a", "Magistrate"), ("p_bench_b", "Magistrate")):
        oid = f"off_{pid[2:]}"
        w.offices[oid] = Office(oid, post, TOWN, ["determine"], scope_rung=TOWN, faction="Valorsmark")
        w.add_tenure(Tenure(f"t_hold_{pid}", pid, oid, "hold", 0))
    w.add_tenure(Tenure("t_commit_p_investigator", "p_investigator", FAC, "commit", 0))
    hear(w, "p_forger", FAC)
    goal = inquiry_goal()
    goals_data.plant((goal,))
    seed_goals(w, (goal,), {}, {}, complete=False)
    played, w.fixtures = w.fixtures, flat_fold_fixtures(w.fixtures)   # the PREMISE is folded with the task draw off (a forging that failed leaves no sheet); the world plays at its own arm
    try:
        d = SeasonDriver(w)
        (seed,) = [e for e in step(w, d, Act(id="inq_seed", actor="p_forger", verb="survey", payload={"subject": FAC})) if e.kind == "faction.surveyed"]   # v12 B26.09: the paper he copies
        (sheet,) = [e for e in step(w, d, Act(id=FORGE_ID, actor="p_forger", verb="forge", payload={"subject": seed.changes[0].subject, "to": "p_forger"}))
                    if e.kind == "record.forged"]
        (rid,) = [c.subject for c in sheet.changes]
        w.tick += 1
        with journeys_arrive_here():                 # B22.08: a journey is drawn whatever the arm reads, and the premise needs the forger THERE
            for n, to in enumerate((TOWN, HAND_PLACE)):
                assert [e.kind for e in walk(w, d, Act(id=f"inq_move_{n}", actor="p_forger", verb="move", payload={"to": to}))] == ["travel.moved"]
        assert [e.kind for e in hand_over(w, d, Act(id="inq_give", actor="p_forger", verb="give",
                                                    payload={"subject": rid, "to": "p_holder"}))] == ["record.given"]
    finally:
        w.fixtures = played
    w.tick += 1
    assert w.tick == CASE_OPENS, (w.tick, CASE_OPENS)
    return w


# ======================================================================================
# THE INQUIRY ROW (B11.76, `08_FI_03` §5, `08_FI_07` §4): `inquiry` is registered in `SCENARIOS` -- builder `inquiry_world`, the Cut A verb
# set, the investigator seated, four endings read off the world by `inquiry_ending`, and a summary line that is computed and stored nowhere.
# ======================================================================================
INVESTIGATOR_SEAT, INQUIRY_FORGER = "p_investigator", "p_forger"       # the seated person; the one who did the premise's forging
CASE_OPENS = 2          # the tick `inquiry_world` returns at (asserted there): the premise's forging at 0, its handover at 1
COLD_SEASONS = 4        # [canonical: proposals/2026-11-12-subsystem-audit-suite/proposals/08_FI_03_playable-inquiry.md §5] "four seasons pass"
#: `08_FI_07` §2.0's Cut A verb set, with `examine` (B11.72) and `reconstruct` (B11.73) added as their items landed. The chooser draws from it for everyone.
CUT_A_VERBS = frozenset({"research", "surveil", "petition", "carry", "open_case", "tell", "lie", "give", "survey", "create_record", "forge",
                         "conceal", "utter", "commit", "move", "examine", "reconstruct"})
INQUIRY_KINDS = {"caught": "lost", "determined": "won", "fled": "lost", "rests": "drawn", "cold": "drawn"}


def disposed(w: World) -> list:
    """The persons under a live disposal edge (`state/gate.py::DISPOSABLE_KINDS`: `oblige` imposed by a determination, `detain`, `ban`) on a seat a member
    of the bench at `TOWN` holds (`world_q.judging_set`): a bench has ruled on each, `_eff_determine` opens the edge on the seat exercised."""
    bench = set(world_q.judging_set(w, TOWN))
    seats = {t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject in bench}
    return [t.subject for t in w.tenures if t.live and t.object in seats and t.kind in DISPOSABLE_KINDS and t.subject in w.persons
            and (t.kind != UNDECLARED_DISPOSAL or t.imposed)]


def concluded(w: World, investigator: Optional[str]) -> list:
    """`[(the one it was done to, deed kind, what he concluded)]`: the `concluded:` claims in `investigator`'s own ledger (`loop/witness.py` deposits them at
    WITNESS, B11.73); the third term is the doer's id, or `True` where a Partial left the deed alone."""
    p = w.persons.get(investigator)
    return [] if p is None else [(c.subject, c.predicate.partition(":")[2], c.value) for c in p.ledger
                                 if str(c.predicate).startswith(f"{CONCLUDED_STEM}:")]


def inquiry_ending(w: World, investigator: Optional[str]) -> Optional[str]:
    """THE INQUIRY'S ENDING, the first true of (`08_FI_03` §5; computed, stored nowhere), or `None`:
      * `caught`     -- a live disposal edge on the bench's seat names the seated person (a successor may be the forger);
      * `determined` -- such an edge names anyone else (`disposed`);
      * `fled`       -- the forger's place is outside `world_q.reach` of the investigator (the forger has no place at all once he leaves the world);
      * `rests`      -- the investigator holds a `concluded:` claim. The source's second clause, *"and his season budget is spent"*, is true at every reading
                        the runner takes (it reads an ending between seasons, once the season's budget is gone), so no budget is read here; its
                        alternative, *"a petition of his on the docket"* stands only *before FI_03 §3 lands*, and B11.73 has landed it;
      * `cold`       -- `COLD_SEASONS` seasons have passed since the case opened (`CASE_OPENS`).
    A dead investigator with nobody to take up (`investigator` is `None`, or no longer in the world) leaves `fled` and `rests` unread, and `cold`
    still reads, so the run ends rather than running to the cap seatless."""
    ruled = disposed(w)
    if ruled:
        return "caught" if investigator in ruled else "determined"
    p = w.persons.get(investigator)
    if p is not None:
        if world_q.home_of(w).get(INQUIRY_FORGER) not in world_q.reach(w, p):
            return "fled"
        if concluded(w, investigator):
            return "rests"
    return "cold" if w.tick - CASE_OPENS >= COLD_SEASONS else None


def seen_at_inquiries(w: World, investigator: Optional[str]) -> int:
    """How many distinct persons hold a `seen` claim naming `investigator` at one of his inquiries (`08_FI_07` §4, R-46: in place of the archived Exposure
    meter): a `seen` claim whose `who` is he, whose originating Event (`world_q.occasioned_by`, the claim's deposit and the Event it is about) his act of an
    inquiry verb (`aperture.inquiry_verbs`) caused. A read over ledgers at the run's end; no chooser reads it and no field holds it."""
    from . import aperture
    verbs = frozenset(aperture.inquiry_verbs())
    seers = set()
    for pid, p in w.persons.items():
        if pid == investigator:
            continue
        for c in p.ledger:
            if c.predicate != SEEN_PREDICATE or getattr(c.value, "who", None) != investigator or pid in seers:
                continue
            for eid in world_q.occasioned_by(w, Question(f"q:seen:{c.id}", "claim_landed", (), c.id)):
                a = causing_act(w, event_by_id(w, eid))
                if a is not None and a.actor == investigator and a.verb in verbs:
                    seers.add(pid)
                    break
    return len(seers)


def named_and_actor(w: World, investigator: Optional[str]) -> Optional[tuple]:
    """`(named, actors, named_is_actor)`: who the run's conclusion or accusation names and who did the Event it is about, or `None` where nobody is named. A
    `concluded:` claim naming a hand is the investigator's conclusion about `(the one it was done to, the deed kind)`: the actors are those of the
    Events of that kind that name the one it was done to (`anchor_of`, or a change of the Event's); where he concluded a deed alone (a Partial) nobody is named. With no
    conclusion, a person under `disposed` is the accused, and the Event is the premise's forging (`FORGE_ID`)."""
    for to, kind, hand in concluded(w, investigator):
        if isinstance(hand, str):
            actors = sorted({actor_of(w, e) for e in w.log if e.kind == kind and to in ({anchor_of(w, e)} | {c.subject for c in e.changes})} - {None})
            return hand, actors, hand in actors
    accused = disposed(w)
    if accused:
        forging = w.acts.get(FORGE_ID)
        actors = [] if forging is None else [forging.actor]
        return accused[0], actors, accused[0] in actors
    return None


def inquiry_reading(w: World, investigator: Optional[str]) -> str:
    """The `inquiry` row's figure on the summary line: `seen_at_inquiries`."""
    return f"seen by {seen_at_inquiries(w, investigator)}"


def inquiry_answer(w: World, investigator: Optional[str]) -> str:
    """What `--developer` prints at the run's end and nowhere else: whether the person the run named is the Event's actor (`named_and_actor`)."""
    got = named_and_actor(w, investigator)
    return "DEVELOPER · nobody was named" if got is None else (
        f"DEVELOPER · named {got[0]} · the Event's actor {', '.join(got[1]) or 'unknown'} · named is the actor: {'yes' if got[2] else 'no'}")


SCENARIOS["inquiry"] = Scenario(build=inquiry_world, seat=lambda w: INVESTIGATOR_SEAT, ending=lambda w, pid, left: inquiry_ending(w, pid),
                                verbs=CUT_A_VERBS, kinds=INQUIRY_KINDS, reading=inquiry_reading, answer=inquiry_answer)


# ======================================================================================
# THE LIFE ROW (B11.79, `IS-B2-CHAR-01`): the realm as built, a person of it seated by `--person`, and four endings read off the world.
# ======================================================================================
LIFE_KINDS = {"fulfilled": "won", "line_extinct": "lost", "realm_ended": "drawn", "unfinished": "drawn"}


def met_ambitions(w: World, pid: Optional[str]) -> list:
    """The ids of the ambitions (`world_q.ambitions`) of `pid` that `world_q.aim_state` reads `met` for him, in the order he holds them; `[]` for a
    person the world no longer holds. A read of the world: it stores nothing."""
    p = w.persons.get(pid)
    if p is None:
        return []
    now = world_q.ambitions(w, p)
    gave_way = [x.prop for x in w.fixtures.get("own_wants") if x.holder == pid and x.after is None and x.prop not in now      # a won first want leaves `ambitions` for the second; a second still waiting is not yet theirs
                and any(t.kind == "commit" and t.live and t.object == x.prop for t in p.tenures)]
    def false_report(a):      # a want settled by a death wins a life only where the one is dead in fact
        x = goals_data.want(a, w.fixtures)
        return x is not None and x.met is None and x.about in w.persons
    return [a for a in (*now, *gave_way) if world_q.aim_state(w, p, w.propositions[a]) == "met" and not world_q.met_at_build(w, a) and not false_report(a)]


def life_ending(w: World, pid: Optional[str], seasons_left: int) -> Optional[str]:
    """THE LIFE'S ENDING, the first true of (`IS-B2-CHAR-01` (2); computed, stored nowhere, read by no chooser), or `None`:
      * `line_extinct` -- `pid` is `None`: `carry_on` found no named adult left to take up (read first, since no ambition can be read of nobody);
      * `fulfilled`    -- one of his ambitions reads `met` (`met_ambitions`);
      * `realm_ended` -- `realm_ending(w, pid)`'s: a victory ending is reached (v17 S8);
      * `unfinished`   -- no season is left."""
    if pid is None:
        return "line_extinct"
    if met_ambitions(w, pid):
        return "fulfilled"
    named = realm_ending(w, pid)
    if named is not None:
        return named
    return "unfinished" if seasons_left <= 0 else None


def life_reading(w: World, pid: Optional[str]) -> str:
    """The `life` row's figure on the summary line: which ambition of the seat's is met, else `no ambition met`."""
    met = met_ambitions(w, pid)
    return f"met {', '.join(met)}" if met else "no ambition met"


#: `seat=None`: no default person; `--person` names one. A reached victory reads `realm_ended`, as the `season` row's does (`realm_ending`).
SCENARIOS["life"] = Scenario(build=build_realm, seat=None, ending=life_ending, kinds=LIFE_KINDS, reading=life_reading)


# ======================================================================================
# THE HEARING ROW (B24.15, HEAR_B edit 9, `IS-B2` §1.0): the spine with a sitting fired, a matter docketed and two parties holding three exhibits each
# (`governance_spine.build_hearing`), the accuser seated, the verbs a party may do in and outside the room, and the proceeding role the scenario exists to enter.
# ======================================================================================
HEARING_VERBS = frozenset({"speak", "determine", "argue", "tell", "lie", "petition", "carry", "open_case", "commit", "utter", "give"})   # `IS-B2` §1.0 "verb set"


#: What each ending is for the seated person (`IS-B2-SC-08` (5)). [ASSUMPTION: the seated person is a party or an advocate, not a bench member -- basis: HEAR_B's seat list; a seated bench member reads
#: `drawn` for every name, and the row has no field for a seat's side (B34 splits it as `IS-B3-GO-02` does for `season`). `dismissed` reads `matter.undetermined` or `matter.dismissed` (`governance_spine.hearing_ending`).]
HEARING_KINDS = {"carried": "won", "carried_in_part": "won", "agreed": "won", "dismissed": "lost", "adjourned": "drawn", "lapsed": "drawn", "parted": "drawn"}
assert set(HEARING_KINDS) == set(HEARING_ENDINGS), (set(HEARING_KINDS) ^ set(HEARING_ENDINGS))      # the names are `governance_spine.HEARING_ENDINGS`' (the one owner); a name added there is a kind owed here


def hearing_stop(w: World, pid: Optional[str], seasons_left: int) -> Optional[str]:
    """THE HEARING'S ENDING (`IS-B2-SC-08`): `governance_spine.hearing_ending` of the accuser's matter (`ACCUSED`) once a sitting has been held on it, or once no season is left (then `lapsed`
    if none was); `None` while neither, so the run goes on to the season that holds one."""
    return hearing_ending(w, ACCUSED) if sitting_events(w, ACCUSED) or seasons_left <= 0 else None


def hearing_reading(w: World, pid: Optional[str]) -> str:
    """The hearing row's figure on the summary line: the items the sittings entered or struck, and the durable writes the matter's Events made (the budget debit is none; A-81)."""
    return f"exchanges {sitting_exchanges(w, ACCUSED)} · writes {sum(sitting_writes(w, ACCUSED).values())}"


SCENARIOS["hearing"] = Scenario(build=build_hearing, seat=lambda w: ACCUSER, ending=hearing_stop, verbs=HEARING_VERBS, kinds=HEARING_KINDS, reading=hearing_reading,
                                role="social_contest.proceeding")


# ======================================================================================
# THE FIELD ROW (B20.11, SCN §A with `IS-MB-01` step 2): two factions with an army each, the played faction's commander seated, the verbs the realm offers (`verbs=None`),
# and the field role the scenario exists to enter. `harness/field_scene.py::play` is a client of `run` and writes no loop of its own.
# ======================================================================================
from . import field_scene       # after `Scenario` and `SCENARIOS`: `field_scene` reaches this module only inside its functions

SCENARIOS["field"] = Scenario(build=field_scene.build, seat=field_scene.seat, ending=field_scene.field_ending, role="mass_battle.resolve_field", kinds=field_scene.FIELD_KINDS)
SCENARIOS["squad"] = Scenario(build=field_scene.build_squad, seat=field_scene.squad_seat, ending=field_scene.squad_ending, role="mass_battle.resolve_squad", kinds=field_scene.SQUAD_KINDS)


# ======================================================================================
# THE VALLEY ROW (B12c.29, `IS-B3-SE-01`): the settlement layer's standalone world (`harness/valley.py`, `valley.yaml`), the steward seated, the chooser's whole verb set,
# the step call every season of it enters, and the endings and unreached roles the valley's own module reads and states.
# ======================================================================================
SCENARIOS["valley"] = Scenario(build=valley.build, seat=lambda w: valley.STEWARD, ending=valley.ending, verbs=None, role="settlements.subsist",
                               kinds=valley.KINDS, unreached=valley.UNREACHED)


def _typed(prompt: str, read: Optional[Callable[[str], str]] = None) -> str:
    """One line from a player; the input's end is the run's, said in one line."""
    try:
        return (input if read is None else read)(prompt)
    except EOFError:
        raise SystemExit("the input ended, and the run with it") from None


def played_host(person: str, read: Callable[[str], str] = input, out: Callable[[str], None] = print, pages: Optional[Callable[[], Pages]] = None):
    """THE HOST THAT PLAYS `person` IN A SITTING (`headless --world hearing --play <id>`; `queries/inputs.py::PlayHost`, B24.05): his exchanges are read from `read` -- one line
    each, the index of the `Option` he makes (blank: the first) -- after the board, his hand and his options are printed through `out`. The rest of the world, the season's
    own acts included, is the shipped chooser's: the played form of the sitting is the automatic form with one decider swapped (REM-31's shape: no Event, carrier or id records
    which). With `pages` (the run's `Pages`) the turn is read in words (`Pages.sitting`), `more` shows all that may be said, a word of the page (`play_surface.PAGE_MORE`) is answered as there, a blank leaves it to their own judgement (`None`: whatever decides for them unplayed), and a slip is asked again. The decider draws nothing, holds no token and writes nothing; it is handed no `World`."""
    from ..queries.inputs import Choice, PlayHost
    from ..seam.wrappers.sigma import PROCEEDING_ROLE

    def decide(view) -> Optional[Choice]:
        if pages is not None:
            if pages().left:
                return None
            for line in pages().sitting(view):
                out(line)
            while True:
                text = _typed("They say (a number; blank, their own judgement; leave, the rest of it to them; more; or a word of their page: news, known, self): ", read)
                if text.strip().casefold() == "more":
                    for line in pages().sitting(view, everything=True):
                        out(line)
                    continue
                if text.strip().casefold() == "leave":
                    pages().left = True
                    return None
                if (told := pages().ask(text)) is not None:
                    out("\n".join(told))
                    continue
                chosen = picked(text, len(view.options))
                if chosen is None:
                    return None
                if not isinstance(chosen, str) and len(chosen) == 1:
                    o = view.options[chosen[0]]
                    return Choice(o.move, o.ground, o.item, o.relation)
                out(chosen if isinstance(chosen, str) else "One thing is said at a time.")
        out(f"-- exchange {view.n} · {view.mover} · {view.side} · issue {view.issue} · turns left {view.turns_left}")
        for item, state in view.board:
            out(f"   board · {state} · {item.id} · {item.kind} · weight {item.weight:g} · side {item.side}")
        for item in view.hand:
            out(f"   hand · {item.id} · {item.kind} · weight {item.weight:g}")
        for i, o in enumerate(view.options):
            out(f"   [{i}] {o.move}{' ' + o.ground if o.ground else ''}{' ' + o.item if o.item else ''}")
        text = read("move (index, blank = the first): ").strip()
        at = int(text) if text else 0
        if not 0 <= at < len(view.options):
            raise SystemExit(f"{at} is not in the options 0..{len(view.options) - 1}")
        o = view.options[at]
        return Choice(o.move, o.ground, o.item, o.relation)
    return PlayHost(frozenset({person}), deciders={PROCEEDING_ROLE: decide}, asks=None if pages is None else lambda pid, inp, act: pages().talk(pid, inp, act),
                    ended=None if pages is None else lambda act, events: [out(line) for line in pages().ended(act, events)])


def own_hands(pages: Callable[[], Pages], read: Optional[Callable[[str], str]] = None, out: Callable[[str], None] = print) -> dict:
    """WHAT THE PLAYER SAYS FOR THEMSELVES OUTSIDE A TALK (`boot/chooser.py::dispatching_chooser`): `answer`, whether they see whoever has come to them (v17 M.D3), or go with an officer who has a warrant; `follow`, what
    they ask next on what they have just heard, and `reply`, what they say to whoever asks them (FIELDWORK). Each is put in words with its numbers, `more` shows the rest and a slip is asked again. A blank asks nothing more, or leaves the answer to their own judgement: what an unplayed person does."""
    def one(show: Callable[[bool], list], prompt: str, options: tuple) -> Any:
        out("\n".join(show(False)))
        while True:
            text = _typed(prompt, read)
            if text.strip().casefold() == "more":
                out("\n".join(show(True)))
                continue
            chosen = picked(text, len(options))
            if not chosen:
                return None
            if not isinstance(chosen, str) and len(chosen) == 1:
                return options[chosen[0]]
            out(chosen if isinstance(chosen, str) else "One at a time.")

    def answer(p, _v, act) -> Optional[str]:
        for line in pages().caller(p.id, act):
            out(line)
        taken = act.verb == "arrest"
        while (text := _typed(f"They say ({'yes, and go with them; no, and resist' if taken else 'yes; no; later, another day'}; blank, their own judgement): ", read).strip().casefold()) not in (YES, NO, "", *(() if taken else (LATER,))):
            out(f"{text!r} is not an answer.")
        return text or None
    return {"answer": answer,
            "follow": lambda p, asked, heard, options: one(lambda every: pages().answered(p, asked, heard, options, every), "They ask next (a number; blank, no more; or more): ", options),
            "reply": lambda p, act, options: one(lambda every: pages().asked_about(p, act, options, every), "They answer (a number; blank, their own judgement; or more): ", options)}


def board_lines(w: World, pid: str) -> list:
    """The board's lines for `pid`, printed before each stretch's offered acts: `play_surface.board(w.persons[pid], w.fixtures)` rendered one line a row (a `dossier` row, the suspects
    line, a held document). A person the world no longer holds has no board. It prints what he holds and nothing of the world's truth (A-49): a claim's own fields, its support
    and the ids of his claims that disagree with it. The first line is the map's (`world_q.material_map`, v19 MATERIALS):
    fixed levels, and for the holder of the land whether its smithy can get iron now. The next, where some crowd there backs another than its holder, is the talk of the town
    (`world_q.town_talk`, v19 SIDES): the written sides, and for the holder the crowds as they are now."""
    p = w.persons.get(pid)
    lines: list = []
    where = None if p is None else world_q.material_map(w, pid)
    if where:
        lines.append(where)
    said = None if p is None else world_q.town_talk(w, pid)
    if said:
        lines.append(said)
    for x in [] if p is None else board(p, w.fixtures):
        if x["kind"] == "claim":
            row = x["row"]
            c = row.claim
            via = f" via {'>'.join(c.chain)}" if c.chain else ""
            lines.append(f"held {c.subject} · {c.predicate} = {str(c.value)[:48]} · {c.source}{via} · confidence {c.confidence} · when {c.when} · support {row.support:.2f}"
                         + (f" · against {', '.join(row.against)}" if row.against else ""))
        elif x["kind"] == "suspects":
            lines.append(f"suspects ({x['goal']}): " + ("; ".join(f"{d} on {', '.join(x['by'][d])}" for d in x["doers"]) or "nobody named yet"))
        else:
            lines.append(f"document {x['id']} · {x['of']} · {x['about']}")
    return lines


def _parse(argv) -> argparse.Namespace:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.scenarios", description=__doc__.split("\n\n")[0])
    ap.add_argument("name", help="a name in SCENARIOS")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seasons", type=int, default=1)
    ap.add_argument("--person", help="the seated person's name, or id (default: the row's `seat`; a row with none, `life`, prints the creation sheet and exits)")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--play", action="store_true", help="a person plays: a short page in words at each stop, and each pick read from stdin (numbers, blank to leave it to them, `none`, or a word for more)")
    how.add_argument("--script", metavar="FILE", help="one line of indices per deliberation (and one index per offer of ties, once the seat is dead); once the file is spent the ranking is taken whole and the first tie")
    ap.add_argument("--developer", action="store_true", help="print the instrument's lines (ids, score terms, the board) in place of the player's pages")
    return ap.parse_args(argv)


def picked(text: str, n: int) -> "Optional[list] | str":
    """A player's reply as row indices: `None` for a blank (the ranking taken whole), `[]` for `none`, or, as a string, what is wrong with it."""
    words = text.replace(",", " ").split()
    if not words:
        return None
    if words == ["none"]:
        return []
    if not all(x.isdecimal() for x in words):
        return f"{text.strip()!r} is not a choice."
    chosen = [int(x) for x in words]
    if max(chosen) >= n:
        return f"There is no choice {max(chosen)}."
    return "Each choice can be named once." if len(set(chosen)) != len(chosen) else chosen


def _picker(a: argparse.Namespace, world: Optional[Callable[[], World]] = None) -> Callable[[DevelopmentSheet], list]:
    """The command line's `pick`. `world()` returns the built world (`run`'s `on_build`): with it each stretch prints, for a player (`--play` without `--developer`), the seated person's page in
    words (`pick.pages`, a `play_surface.Pages` `main` hands it as the world is built), and otherwise the instrument's lines, `board_lines` between the header and the offered acts; without it no board is printed (a caller that has no world).
    A reply that is no choice is said to be none and ASKED AGAIN under `--play`; a script's is an error in the script and stops the run. `pick.tie` is the `tie` for `run` (B11.79): when the seat is dead
    and `carry_on` offers whoever may be taken up, it prints them and takes the index the script's next line (or stdin, under `--play`) gives, blank the first."""
    lines = open(a.script).read().splitlines() if a.script else []
    state = {"stretch": 0, "read": 0}
    player = a.play and not a.developer and world is not None

    def reply(prompt: str, n: int, more: Callable[[str], Optional[list]] = lambda word: None) -> Optional[list]:
        """One reply that is a choice (`picked`) among `n`; a word `more` answers is answered, and asked past."""
        while True:
            if a.play:
                text = _typed(prompt)
            else:
                state["read"] += 1
                text = lines[state["read"] - 1] if state["read"] <= len(lines) else ""
            said = more(text)
            if said is not None:
                print("\n".join(said))
                continue
            chosen = picked(text, n)
            if not isinstance(chosen, str):
                return chosen
            if not a.play:
                raise SystemExit(f"line {state['read']} of the script: {chosen}")
            print(chosen)

    def tie(offer: tuple):
        if player:
            print("\nTheir character is dead. The world goes on, and another may be taken up:")
        else:
            print(f"-- your character is dead; the world goes on, and there are {len(offer)} you may take up")
        for line in pick.pages.heirs(offer) if player else [f"   [{i}] {c.person} · {c.tie}" for i, c in enumerate(offer)]:
            print(line)
        while (chosen := reply("Take up (a number; blank, the first" + ("; or more" if player else "") + "): ", len(offer),
                                 lambda word: pick.pages.heirs(offer, everyone=True) if player and word.strip().casefold() == "more" else None)) is not None and len(chosen) != 1:
            if not a.play:
                raise SystemExit(f"line {state['read']} of the script: one must be chosen")
            print("One must be chosen.")
        chosen = chosen or [0]
        if not player:
            print(f"   carry on as {offer[chosen[0]].person}")
        return offer[chosen[0]]

    def pick(sheet: DevelopmentSheet) -> list:
        state["stretch"] += 1
        if player:
            print()
            for line in pick.pages.open(sheet):
                print(line)
            chosen = reply("They will (numbers in order; blank, their own judgement; none; or visit, " + ", ".join(PAGE_MORE) + "): ", len(sheet.candidates), lambda word: pick.pages.visit(word) or pick.pages.ask(word))
            chosen = Picks(take_ranked(sheet) if chosen is None else chosen)
            chosen.calls = pick.pages.call
            for line in pick.pages.chose(chosen):
                print(line)
            return chosen
        print(f"-- stretch {state['stretch']} · {sheet.person_id} · budget {sheet.budget}")
        if a.developer:
            print(f"   decisiveness {sheet.decisiveness:.3f} · pursuits {dict(sheet.pursuits)} · tenures {list(sheet.tenures)}")
        if world is not None:
            for line in board_lines(world(), sheet.person_id):
                print(f"   {line}")
            for line in deliberation_lines(world(), sheet, SCENARIOS[a.name].verbs):    # B34.04: the one printer of the asked rows and the offer (`play_surface`'s)
                print(line)
        else:
            for i, c in enumerate(sheet.candidates):
                print(f"   [{i}] {c.verb} {c.subject if c.subject is not None else ''}".rstrip())
        chosen = reply("pick (indices, blank = take the ranking): ", len(sheet.candidates))
        chosen = list(take_ranked(sheet)) if chosen is None else chosen
        print(f"   pick {chosen}")
        return chosen
    pick.tie, pick.pages = tie, None
    return pick


def main(argv=None) -> int:
    a = _parse(sys.argv[1:] if argv is None else argv)
    if a.name not in SCENARIOS:
        raise SystemExit(f"no scenario {a.name!r}; registered: {sorted(SCENARIOS) or 'none'}")
    from . import aperture                                     # lazy, as `run`'s is
    row = SCENARIOS[a.name]
    if row.seat is None and a.person is None:                  # a row with no default seat: the creation sheet is the pick list, and the run does not start
        print(f"{a.name} has no default seat; pass --person with one of:")
        w = row.build(a.seed)
        for line in creation_lines(w):
            print(line)
        return 2
    built: list = []
    pick = _picker(a, lambda: built[0])
    playing = a.play and not a.developer

    def on_build(w: World) -> None:
        built.append(w)
        pick.pages = Pages(w, person_called(w, a.person) if a.person is not None else row.seat(w)) if playing else None
    try:
        r = run(a.name, a.seed, a.seasons, pick=pick, person=a.person, on_build=on_build, tie=pick.tie, hands=own_hands(lambda: pick.pages) if playing else {},
                host=(lambda pid: played_host(pid, pages=lambda: pick.pages)) if playing else None)      # and speaks for themselves in a sitting
    except NobodyCalled as e:
        raise SystemExit(str(e)) from None
    w, seat = r["world"], r["seat"]
    if playing:                             # a player reads how it ended, and none of the instrument's figures
        print()
        for text in pick.pages.close(seat, r["ending"], r["kind"]):
            print(text)
        return 0
    null, total = aperture.null_reading(w, scope=lambda attempt: attempt[0].id not in r["premise"])
    line = f"{a.name} · seed {a.seed} · {r['seasons']} season(s) · tick {r['tick']} · ending {r['ending']} · kind {r['kind']} · seat {' > '.join(r['passed'])}"
    if row.reading is not None:
        line += f" · {row.reading(w, seat)}"
    print(f"{line} · null scenes {null}/{total}")                  # THE SUMMARY LINE (`IS-B2-CORE-03` (2), `08_FI_07` §4): one line, computed from the world
    for text in aperture.inquiry_lines(w, seat):
        print(text)
    if a.developer and row.answer is not None:                     # the run has ended: no stretch prints this (A-49)
        print(row.answer(w, seat))
    print(f"CONTENT HASH: {r['hash']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
