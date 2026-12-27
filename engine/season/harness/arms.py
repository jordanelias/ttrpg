"""arms.py — the n-seed two-arm CONTROLLED comparison, ported from `tools/balance_oracle.py`
onto `engine/season`'s own `build_realm` + season-loop execution (plan position `28-i`, M5).

WHY THIS IS NOT A FILE COPY. `tools/balance_oracle.py` ran the old faction/strategic-scale
campaign driver's `run_campaign` (deleted at plan position `28-iii`) under one mechanic patched to its old and new
behaviour, tallied a WINNER per campaign, and reported a per-faction win-share delta with a
two-proportion z. `engine/season/` has no campaign, no winner and no faction-elimination
condition, so none of that host loop survives the port unchanged. What DOES survive is the
shape of the question: run `n` seeds under two settings of the SAME mechanic, in the same
process, on the same seed sequence, and report a delta with the control CLAUDE.md §0.1 pt 4
requires — "a number without a control is not a measurement, in either direction."

⚠ THE OLD LIVE COMPARISON (`private_ladder`/`owner_ladder`) DOES NOT COME ALONG, AND THIS IS A
FINDING FROM THIS PORT, NOT A CHOICE MADE FOR CONVENIENCE. It patched
`systems.social_contest.sim.contest.resolver.degree_from_net` and `degree_extension.degree` —
the SUBSYSTEM's own copy of the ladder. Verified against the live tree (2026-09-29):
`engine/season/seam/ladder.py`'s `degree_of()` (the ONLY place a subsystem result becomes a band
the season loop writes on) has three branches — `combat_degree` for a `wound_state` result,
`field_degree` for a mass-battle result, and for a `net`/`ob` margin it calls
`degree_ladder()` (`:88-108`), which imports `engine.dice_engine.dice_engine.degree_from_net`
BY DOTTED PATH, directly — never `systems.social_contest.sim.contest.resolver`. The season
loop's own "a standing" contest (the `tell` verb, `seam/wrappers/sigma.py`) is graded through
that engine-owned ladder, not the subsystem's. So patching the subsystem's copy from inside
`engine/season/` would leave BOTH arms of a `build_realm`-based comparison identical by
construction — exactly the "campaign-unreachable change" CLAUDE.md §7 names as a FAKE CONTROL,
not a measurement. This is the same shape of mistake `rosters.yaml`'s own
`field_casualty_models` note (see below) already warns about for a DIFFERENT campaign-driver-only tool
reaching for a season-only question; here it is the reverse defect, a season-side tool reaching
for a question outside its own subsystem's wiring.

⚠ A SECOND, STRUCTURAL REASON IT DOES NOT COME ALONG. `_contest_ladder_arm`'s patch imports
`systems.social_contest.sim.contest.degree_extension`/`resolver` — a `systems.*` import. Carrying
that function into a file under `engine/` (even as inert, retired, "importable but not wired in"
code) would add a NEW nested `engine -> systems`
import that `tests/valoria/test_engine_does_not_import_systems.py`'s `NESTED_BASELINE = 0` ratchet
does not permit without a deliberate, separately-justified bump to that ceiling — outside this
position's declared file scope. Both findings point the same way, so the mechanic is retired in
full rather than carried forward inert. Its code is not lost: `tools/balance_oracle.py` gets a
`FORK:` row at this commit's own SHA in `references/restructure_ledger.md`, same as every other
retirement, and the function is there verbatim for anyone who needs the historical record of what
the pre-ED-SC-0032 private ladder did.

WHAT REPLACES IT AS THE LIVE COMPARISON: `field_casualty_model` (H-148), and the choice is not
invented here — `rosters.yaml`'s own `field_casualty_models` note (2026-09-04/M4) says so by name:

    "`tools/balance_oracle.py` DOES NOT APPLY TO THIS QUESTION AND MUST NOT BE RUN FOR IT. That
    tool patched `dice_engine` and compared campaign-driver arms (the driver was deleted at
    plan position `28-iii`); `march` and
    `field_casualty_model` live entirely in `engine/season/`, which that driver could not reach ...
    Patching it would leave both of `balance_oracle.py`'s arms identical by construction --
    exactly the 'campaign-unreachable change' CLAUDE.md §7 names as a fake control, not a
    measurement. If this arm is ever re-examined, the instrument is a `field_casualty_model` sweep
    through `engine/season`'s own corpus."

This port IS that re-examination. `field_casualty_model` is read by exactly one call site,
`loop/effects.py::_eff_march`'s `perform()`, on every LOST field battle: `scaled_by_degree` (the
ruled default — Jordan, 2026-09-04, "the combat engine determines the result there," applied to
this magnitude the same way it was to `wound_harm_model`'s) scales the losing side's body by the
engine's own survivor ratio and floors at 1 — a wound, never a kill; `total` re-runs the pre-M4
defect deliberately, "losing costs everything," and floors at 0 (`w.remove_person` follows). Both
values are real, live, season-reachable settings of a fixture `build_realm`'s own world already
carries (`data/fixtures.py:521`, default `scaled_by_degree`) — no monkeypatch of module-global
state is needed: each `World` owns its own `Fixtures`, so an arm is
applied by handing the freshly-built world a swept copy (`w.fixtures = w.fixtures.sweep(...)`,
the exact idiom `harness/populated.py::creed_sweep` and `engine/season/tests/test_march.py`
already use for this same fixture) before the season loop runs on it.

THE OUTCOME METRIC. There is no win-share on the season side (CLAUDE.md's plan for this position
says so explicitly). What `populated.run()` already computes, and what `creed_sweep` (the one
existing season-side two-arm comparison, `harness/populated.py`, ED-IN-0229) already treats as ITS
effect signal, is `act_subjects` — the count of resolved acts naming another person, a self, or
"not a person," summed straight from the census `populated.census()` builds every run. Reusing it
here (rather than inventing a new field) is the same discipline CLAUDE.md §8 asks for: compose on
the existing single owner. `two_proportion_z` is generalised to take each arm's own `n` (the two
arms' total resolved-act counts will differ slightly once a battle actually kills someone, since a
dead person acts in no later season) rather than assuming one shared `n`, which is the special
case `na == nb` reduces to.

⚠ THE SAME PAIRED-SAMPLE CAVEAT `two_proportion_z`'s original docstring carried still applies, and
for the same reason: both arms run the IDENTICAL seed sequence (`base_seed + i`), which is the
point — it removes between-arm variance so the fixture is the only difference — but a
two-proportion z assumes independent samples, so on paired, correlated arms it OVERSTATES the
standard error and UNDER-DETECTS a real shift. The bias runs toward the null, the safe direction
for a control.

WHAT THIS PORT DID NOT VALIDATE. `populated.build_realm(0)` measured at 0.77s and one seed of
`populated.run(seasons=2, seed=0)` at 46.7s (2026-09-29, this session, on the working tree at this
commit) — a single seed, not the full default `n`/`--seasons` invocation below. Field battles are
DECLARED at RESOLVE and fought later at ENCOUNTER (M4), so a `march` needs to survive past
DECLARED into a resolved WON/LOST before `field_casualty_model` has anything to bite on; that one
seed's 2 seasons produced 9 DECLARED marches and 0 resolved ones. Whether the DEFAULT `--n`/
`--seasons` below produce enough resolved field battles to move `act_subjects` by a measurable
amount was NOT run in this session — the honest position, per CLAUDE.md §0.1 pt 3, is to say so
rather than to imply a validated default. The tool prints how many acts and how many resolved
field battles it saw, so a reader can judge the sample size for themselves.

HOW TO ADD AN ARM. `ARMS` maps a name to the `field_casualty_model` value that arm runs under.
Keep exactly two, in one process, on the same seed sequence — running them as two invocations
reintroduces every between-process difference the control exists to remove.

TWO MORE READINGS (workplan v19, MEASURE). `--row SPEC` / `--swap a=b`: the same world and seed with one row of data
removed (and, as its placebo, shuffled) or one function in its old form, and what differs. `--acts`: twenty acts people
did on one saved world, each played to a success and to a failure on copies, a second success as the control, and the
share that move any next chance by a point or more.

Usage:
    python3 -m engine.season.harness.arms --acts            # what an act changes, world 0
    python3 -m engine.season.harness.arms --row 'card:<id>' # one card removed and shuffled, one season
    python3 -m engine.season.harness.arms                  # default: n=10, 2 seasons/seed
    python3 -m engine.season.harness.arms --n 30 --seasons 4
    python3 -m engine.season.harness.arms --seed 20260819
"""
from __future__ import annotations

import argparse
import ast
import collections
import collections.abc
import contextlib
import dataclasses
import functools
import importlib
import inspect
import math
import statistics
import sys
import time
from typing import Optional

from ..data import tensions
from ..data.matrix import WriteClass
from ..data.days import WORK, stretch_days
from ..data.rosters import (DRAWN, FIELD_CASUALTY_MODELS, LOST, OCCASION_ANSWERS, RECORD_CLASS, WON, band_reached,
                            collection_class)
from ..data.verbs import VERB_TABLE, opportunity_key
from ..decision import choose as CH
from ..loop import deliberate as DELIBERATE
from ..loop import resolve as RESOLVE
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..seam.wrappers import sigma
from ..state.carriers import Act, put_off
from ..state.ids import draw_factory
from ..queries import faction_q, person_q, world_q
from . import arc as ARC
from . import decision_spread as DS
from . import populated
from . import probes as P
from . import storybar as SB
from . import strife as ST
from ..boot.realm import build_realm


# [JUSTIFIED: the conventional two-sided 5% critical z-value, unchanged from `tools/balance_oracle.py`'s identical constant — a standard statistical threshold, not a fitted game magnitude]
Z_THRESHOLD = 1.96          # two-sided 5%


# ---------------------------------------------------------------------------------------------
# THE LIVE COMPARISON — season-reachable, fixture-driven. No undo needed: each arm hands a fresh
# `World` its own swept `Fixtures` copy before the season loop runs on it, so nothing global is
# ever mutated and there is nothing to restore.
# ---------------------------------------------------------------------------------------------

#: `total` is the pre-M4 control ("losing costs everything", the code as it stood before
#: `field_casualty_model` existed); `scaled_by_degree` is the ruled default. Swap in `none` (the
#: second control, isolating the write from the band) to re-run the three-way comparison
#: `engine/season/tests/test_march.py` already exercises structurally; kept to two arms here on
#: the same "keep exactly two" discipline `tools/balance_oracle.py` stated.
ARMS = {
    'total':            'total',
    'scaled_by_degree': 'scaled_by_degree',
}

# Assert the two values are what we think they are BEFORE running anything — the same discipline
# `_contest_ladder_arm` stated and the same reason it broke once (ED-SC-0032 moved its target out
# from under it). A value the roster no longer carries would make `_eff_march` raise `Ungraded`
# mid-run instead of failing here, cheaply, at import time.
assert len(ARMS) == 2, f'expected exactly two arms, got {sorted(ARMS)}'
assert len(set(ARMS.values())) == 2, 'the two arms must differ, or the comparison is a fake control'
for _name, _model in ARMS.items():
    assert _model in FIELD_CASUALTY_MODELS, (
        f'arm {_name!r} names {_model!r}, not in `field_casualty_models` '
        f'({sorted(FIELD_CASUALTY_MODELS)}) — the roster moved and this arm no longer reaches it')
del _name, _model


#: The `populated.build_realm` keyword arguments an arm may set (CR-14 (iv)), read off its signature so
#: the two cannot drift. `seed` is the arm's own seed sequence (`base_seed + i`), never a build kwarg.
BUILD_KWARGS = tuple(p for p in inspect.signature(build_realm).parameters if p != 'seed')


def _resolve_arm(arm) -> tuple:
    """The ONE resolver of an arm's setting into the pair `(fixtures, build)`: `fixtures` is
    `{fixture name: value}`, each swept onto the built world (`w.fixtures.sweep`); `build` is
    `{kwarg: value}`, each passed to `populated.build_realm`. An arm is either

      a `str`     the shipped form, a `field_casualty_model` value (what `ARMS` holds), resolved to
                  `({'field_casualty_model': arm}, {})`;
      a list      B51.13: any list of `(fixture, value)` sweeps, applied in order (a name twice: the later
                  wins), resolved to `({name: value, ...}, {})`; the dial set `run_grid` reads; or
      a mapping   `{'fixtures': {name: value}, 'build': {kwarg: value}}`, either key optional.

    Builds no world. A `build` key outside `BUILD_KWARGS`, or a key of the mapping other than the
    two named, raises `ValueError` rather than reaching `build_realm` (which would raise a less
    legible `TypeError` mid-run). A fixture NAME is checked against the registry by `run_arm`, on
    the built world (`Fixtures.get` raises `Ungraded` for an unregistered one), because the
    registry is the world's and this resolver builds none."""
    if isinstance(arm, str):
        return {'field_casualty_model': arm}, {}
    if isinstance(arm, (list, tuple)):
        if not all(isinstance(x, (list, tuple)) and len(x) == 2 and isinstance(x[0], str) for x in arm):
            raise ValueError(f'a list arm is `(fixture, value)` pairs, got {arm!r}')
        return dict(arm), {}
    if not isinstance(arm, collections.abc.Mapping):
        raise ValueError(f'an arm is a field_casualty_model name, a list of sweeps or a mapping, got {arm!r}')
    extra = set(arm) - {'fixtures', 'build'}
    if extra:
        raise ValueError(f'an arm mapping holds `fixtures` and `build` only, got {sorted(extra)}')
    fixtures, build = dict(arm.get('fixtures') or {}), dict(arm.get('build') or {})
    bad = set(build) - set(BUILD_KWARGS)
    if bad:
        raise ValueError(f'build kwargs outside {BUILD_KWARGS}: {sorted(bad)}')
    return fixtures, build


def _typed_fixture(name: str, value, current):
    """`value` as a value of the fixture's own type, `current` being what the fixture holds now.

    `--fixture NAME=A,B` hands over raw strings and `Fixtures.sweep` checks no type, so `ceiling_per_pool=
    True,False` would sweep two truthy strings (`bool("False")` is True, so never `type(current)(value)`).
    A string is read with `ast.literal_eval`; a fixture that holds a `str` keeps the string as given. A
    value whose type differs from the fixture's raises `ValueError` naming it (an int may stand for a
    float, and a bool is not an int here)."""
    if isinstance(current, str):
        return value
    if value is None or value == 'None':
        return None          # B51.13: `None` is the control and the revert of most dials, whatever they hold when shipped on
    parsed = value
    if isinstance(value, str):
        try:
            parsed = ast.literal_eval(value)
        except (ValueError, SyntaxError):
            raise ValueError(f'fixture {name!r} holds a {type(current).__name__}; {value!r} is not '
                             f'a literal of it') from None
    if current is None or type(parsed) is type(current) or (type(current) is float and type(parsed) is int):
        return parsed        # a fixture shipped as `None` (an absent setting) takes any literal: it has no type to hold
    raise ValueError(f'fixture {name!r} holds a {type(current).__name__}; {value!r} reads as a '
                     f'{type(parsed).__name__}')


def _sweep(w, fixtures: dict) -> None:
    """Hand the freshly-built world `w` its swept `Fixtures` copy, one `(name, value)` at a time (`run_arm`'s and `play`'s one site)."""
    for name, value in fixtures.items():
        current = w.fixtures.get(name)   # an unregistered name raises `Ungraded` here; `sweep` would write it silently
        w.fixtures = w.fixtures.sweep(name, _typed_fixture(name, value, current))


def run_arm(model, n: int, base_seed: int, seasons: int) -> dict:
    """`n` seeded realms, the arm `model` applied to each, `seasons` seasons each.

    `model` is the shipped `field_casualty_model` value (a `str`) or a mapping
    `{'fixtures': {name: value}, 'build': {kwarg: value}}` (`_resolve_arm`). The CLI exposes the
    fixture half as `--fixture NAME=A,B` (`_fixture_arms`); a build-flag arm is reachable from Python.

    Returns `{'tally': Counter(act_subjects), 'acts': total resolved acts, 'seeds': n, 'fought':
    count of field Events at a fought band (`fought_fields`)}`. Building
    and running are ONE step per seed (`populated.run`'s own `w=` parameter lets a caller build
    first and inspect after; not needed here, since `act_subjects` is already the census field this
    reads).
    """
    fixtures, build = _resolve_arm(model)
    tally: collections.Counter = collections.Counter()
    total_acts = 0
    fought = 0
    for i in range(n):
        w = build_realm(base_seed + i, **build)
        _sweep(w, fixtures)
        out = populated.run(seasons, base_seed + i, None, w=w)
        total_acts += out['acts']
        fought += fought_fields(w)
        for k, v in out['act_subjects'].items():
            tally[k] += v
    return {'tally': tally, 'acts': total_acts, 'seeds': n, 'fought': fought}


def fought_fields(w) -> int:
    """The field Events at a fought band: `field.*` Events whose degree is `Won`, `Lost` or `Drawn`
    (`FIELD_BANDS`' three graded members; `Declared` is the fold's deferral token, `Unopposed` no battle,
    `Invested` a siege's wear). Read off the finished world's log."""
    return sum(1 for e in w.log if e.kind.startswith('field.') and e.degree in (WON, LOST, DRAWN))


def _fixture_arms(spec: str) -> dict:
    """`NAME=A,B` -> the two arms `{A: {'fixtures': {NAME: A}}, B: {'fixtures': {NAME: B}}}`, the mapping
    form of an arm (`_resolve_arm`): a pair that differs on the one fixture `NAME` and on nothing else."""
    name, sep, values = spec.partition('=')
    pair = values.split(',')
    if not (sep and name and len(pair) == 2 and all(pair) and pair[0] != pair[1]):
        raise ValueError(f'--fixture is NAME=A,B with A and B two distinct values, got {spec!r}')
    return {v: {'fixtures': {name: v}} for v in pair}


def two_proportion_z(a_count: int, a_n: int, b_count: int, b_n: int) -> float:
    """Pooled two-proportion z, generalised to two independent denominators.

    `tools/balance_oracle.py`'s original assumed one shared `n` (the campaign count, identical for
    both arms by construction). Here the two arms' total resolved-act counts can differ once a
    battle actually kills someone under `total` and does not under `scaled_by_degree` — a dead
    person acts in no later season — so each arm supplies its own denominator. `a_n == b_n`
    reduces to the original formula exactly.

    ⚠ SAME PAIRED-SAMPLE CAVEAT AS THE ORIGINAL: both arms run the IDENTICAL seed sequence, so
    treating them as independent OVERSTATES the standard error and UNDER-DETECTS a real shift.
    Read a non-significant result as "no shift large enough for an independence-assuming test to
    see", not as "no shift". The bias runs toward the null, the safe direction for a control.

    Returns 0.0 when the pooled rate is degenerate (0 or 1) or either arm saw zero trials."""
    if a_n <= 0 or b_n <= 0:
        return 0.0
    pooled = (a_count + b_count) / (a_n + b_n)
    if pooled <= 0 or pooled >= 1:
        return 0.0
    se = math.sqrt(pooled * (1 - pooled) * (1.0 / a_n + 1.0 / b_n))
    if se == 0:
        return 0.0
    return ((b_count / b_n) - (a_count / a_n)) / se


# ---------------------------------------------------------------------------------------------
# B51.13 (R-20; parity rule 6, ED-WR-0024) -- THE BALANCE INSTRUMENT. The same two-arm idiom, read by any dial set
# and by a named reading, in four arms and with the parity reading. An INSTRUMENT: it builds worlds, sweeps their
# `Fixtures` copies, watches the chooser (never steers it), reads the finished world and prints. It writes nothing,
# stores nothing (P15: no golden is touched) and holds no engine state; `--grid` is the only way in.
#
# WHAT IT MAY CLAIM: the direction and size of ONE dial set's effect against its parent, at four seasons or fewer,
# over the seeds run. WHAT IT MAY NOT: faction balance, anything past four seasons (P10; ED-IN-0317 admits four when
# testing strife), or anything about a stored golden. It is a season-loop-only comparison, not the campaign-level
# instrument (CLAUDE.md §7), and the bands below are drafts printed beside the readings, never asserted.
# ---------------------------------------------------------------------------------------------

#: The verbs the parity reading counts among a stamped person's first choice. `evade / defy` is ONE verb row.
RESIST_VERBS = ('conspire', 'evade / defy', 'sabotage', 'riot')
VOICE_VERBS = ('petition', 'argue', 'speak')
#: The placebo answer: the occasion's row answered by a verb that has nothing to do with it.
PLACEBO_VERB = 'tend'
assert all(v in VERB_TABLE for v in (*RESIST_VERBS, *VOICE_VERBS, PLACEBO_VERB)), 'a parity verb left the verb table'
#: [ASSUMPTION; medium; Jordan to correct; revert: no band] the drafted bands of the item, printed beside the readings and never asserted.
BAND_LITTLE_OPENERS, BAND_PARTY_SHARE, BAND_SEAT_SHARE = 2, 0.25, 0.25
TURMOIL_CLOCK, TURMOIL_BAND = 'turmoil', 'crisis'


@contextlib.contextmanager
def occasion_row(name: str, mode: str):
    """The parity arms' one roster edit: `rosters.yaml: occasion_answers` row `name` `absent` (the occasion is stamped and nothing
    answers it: C), `shipped` (T) or `placebo` (answered by `PLACEBO_VERB`, P). A module dict the chooser reads by name
    (`choose.occasion_of`), so it is edited in place and put back in its order in `finally`; nothing else reads it mid-run."""
    if name not in OCCASION_ANSWERS:
        raise ValueError(f'no occasion_answers row {name!r}; rows: {sorted(OCCASION_ANSWERS)}')
    _refuse_formation_row(name)
    if mode not in ('absent', 'shipped', 'placebo'):
        raise ValueError(f'row mode is absent, shipped or placebo, got {mode!r}')
    if mode == 'shipped':
        yield
        return
    value = _ABSENT if mode == 'absent' else dict(OCCASION_ANSWERS[name], answered_by=(PLACEBO_VERB,))
    with _dict_row(OCCASION_ANSWERS, name, value):
        yield


def _refuse_formation_row(name: str) -> None:
    """A row that `narrows` a verb, or is `cohorts_only`, was copied into a table at import (`data/rosters.py::OCCASION_NARROWS`
    and its neighbours): an edit at run time would not reach formation, so its arm would be a fake control."""
    row = OCCASION_ANSWERS[name]
    if row.get('narrows') or row.get('cohorts_only'):
        raise ValueError(f'occasion_answers row {name!r} shapes formation and is read at import: an edit here would not reach it')


class Run(collections.namedtuple('Run', 'w seasons t0 law split first hash rec built_holds')):
    """One finished world: `t0` its tick at build, `law` `constitution_in_force` after each season, `split` the chooser's draw tally,
    `first` `(person, verb, on the stamped id)` per deliberation of a stamped person, `hash` `World.content_hash()`, `rec` `arc.threads_watch`'s record (B51.14)."""


def play(arm, seed: int, seasons: int, occasion=None, row: str = 'shipped') -> Run:
    """Build `seed`, apply `arm`, play `seasons` seasons through `populated.run`'s own composition (a driver and the game's chooser) with the chooser
    WATCHED -- `make_chooser`'s `watch` hook, B09.13 -- and never steered. `occasion` names the stamp the parity reading follows; `row` is its
    `occasion_row` mode. The null arm's hash is what shows the watching moved nothing."""
    fixtures, build = _resolve_arm(arm)
    w = build_realm(seed, **build)
    _sweep(w, fixtures)
    t0, split, first, law, rec = w.tick, DS.new_split(), [], [], []
    built_holds = tuple(t for t in w.tenures if t.kind == 'hold' and t.object in w.offices)       # B51.13: `r_seats` counts a seat whose holder differs from the build's
    note = ARC.threads_watch(w, rec)

    def watch(p, q, ranked, terms, sampled):
        note(p, q, ranked, terms, sampled)
        DS.tally_split(split, p.id, CH.deciding_term(ranked, terms, sampled[0] if sampled else None, CH.own_temperature(p, w.fixtures)))
        if occasion and q is not None and sampled:
            ids = {oid for oid, name in q.occasions if name == occasion}
            if ids:
                first.append((p.id, sampled[0].verb, sampled[0].subject in ids))

    with occasion_row(occasion, row) if occasion else contextlib.nullcontext():
        d = SeasonDriver(w)
        ch = P.chooser(w, verbs=resolvable_verbs(), watch=watch)
        for _ in range(seasons):
            d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
            law.append(world_q.constitution_in_force(w))
    return Run(w, seasons, t0, law, split, first, w.content_hash(), rec, built_holds)


def _holders(w) -> dict:
    """`{seat: holder}` over the seats someone holds."""
    return {s: t.subject for s in sorted(w.offices) if (t := world_q.hold_force(w, s)) is not None}


def r_strife(r: Run) -> dict:
    """Strife rate: opener Events (`world_q.OPENING_KINDS`) by kind, and the persons who believe the `turmoil` clock at `crisis`."""
    w = r.w
    by_kind = collections.Counter(e.kind for e in w.log if e.kind in world_q.OPENING_KINDS)
    of_claim = world_q.clock_events_by_claim(w)
    believers = sum(band_reached(person_q.believed_clock(p, TURMOIL_CLOCK, of_claim), TURMOIL_CLOCK, TURMOIL_BAND, w.fixtures) for p in w.persons.values())
    out = {f'strife.opener.{k}': n for k, n in sorted(by_kind.items())}
    out.update({'strife.openers': sum(by_kind.values()), 'strife.opener_kinds': len(by_kind),
                'strife.openers_per_season': sum(by_kind.values()) / r.seasons,
                'strife.crisis_believers_share': believers / len(w.persons) if w.persons else 0.0})
    return out


def r_strands(r: Run) -> dict:
    """Strands: live, ended (concluded or lapsed: `strand_ended`, B51.05's one predicate), and those with two parties or more."""
    flows = world_q.flows_in(r.w, ST.terminal_for(r.w))
    known = world_q.lazy_known(r.w)
    done = sum(world_q.strand_ended(r.w, s, known) for s in flows.strands)
    return {'strands.live': len(flows.strands) - done, 'strands.ended': done,
            'strands.two_party': sum(len(s.parties) >= 2 for s in flows.strands)}


def r_parties(r: Run) -> dict:
    """Parties to a strand: persons with a non-empty `flow_stakes`."""
    n = sum(bool(world_q.flow_stakes(r.w, p)) for p in r.w.persons.values())
    return {'parties.persons': n, 'parties.share': n / len(r.w.persons) if r.w.persons else 0.0}


def r_seats(r: Run) -> dict:
    """Seat-change rate: seats with a hold tenure, after the run, held by someone who did not hold them at the build (a closed tenure counts), of all seats (a hold's `since` cannot tell: a season-1 hold and a seeded one both read tick 0)."""
    w = r.w
    held_at_build = {(t.object, t.subject) for t in r.built_holds}
    changed = {t.object for t in w.tenures if t.kind == 'hold' and t.object in w.offices and (t.object, t.subject) not in held_at_build}
    head = world_q.realm_head_seat(w)
    return {'seats.changed': len(changed), 'seats.total': len(w.offices),
            'seats.rate': len(changed) / len(w.offices) if w.offices else 0.0,
            'seats.head_changed': int(head in changed)}


def r_grievance(r: Run) -> dict:
    """Grievance distribution: persons (`weight` 1) and cohorts (`weight` > 1) whose own ledger names a holder of a seat over them and reads at least
    0.5, and at least 1.0, of deed grievance toward the worst such holder (`aggrieved_at`'s holders, `grievance_against`'s `deeds`)."""
    w, out = r.w, collections.Counter()
    for p in w.persons.values():
        here = person_q.containing_rung_of(p)
        held = set() if here is None else {h for s in world_q.seats_over(w, here) for h in (*person_q.holders_named(p.ledger, s), person_q.believed_holder(p, s))
                                           if h in w.persons and h != p.id}
        worst = max((person_q.grievance_against(p, h, w.fixtures, w.tick).deeds for h in sorted(held)), default=0.0)
        for bar in (0.5, 1.0):
            out[f"grievance.{'cohorts' if p.weight > 1 else 'individuals'}_{bar}"] += worst >= bar
    return {f'grievance.{k}_{b}': out[f'grievance.{k}_{b}'] for k in ('individuals', 'cohorts') for b in (0.5, 1.0)}


def r_law(r: Run) -> dict:
    """Law in force: `constitution_in_force` after each season (a string), and how often it changed."""
    return {'law.in_force': '>'.join(r.law), 'law.changes': sum(a != b for a, b in zip(r.law, r.law[1:]))}


def r_arc(r: Run) -> dict:
    """The threads reading: B51.14's `harness/arc.py::threads(w, rec)` over the chooser record `play` filled; a tied-pair table reads as its total."""
    v = ARC.threads(r.w, r.rec)
    return {'arc.' + k: (sum(x.values()) if isinstance(x, collections.abc.Mapping) else x) for k, x in v.items()}


def r_power(r: Run) -> dict:
    """Concentration of power, on seats and `faction_q.weight` ONLY -- never a store (`transfer`'s treasury defect, F28): the share of held seats
    the most-seated person holds, and the top faction's share and the Herfindahl sum of `faction_q.weight`."""
    held = collections.Counter(_holders(r.w).values())
    weights = [faction_q.weight(r.w, f) for f in sorted(world_q.faction_props(r.w))]
    total = sum(weights)
    return {'power.top_holder_seat_share': max(held.values()) / sum(held.values()) if held else 0.0,
            'power.top_faction_share': max(weights) / total if total else 0.0,
            'power.faction_hhi': sum((x / total) ** 2 for x in weights) if total else 0.0}


def r_draw(r: Run) -> dict:
    """Draw share: of the deliberations whose top-scored candidate led by more than the tie tolerance, the share the draw passed over (`decision_spread`'s `strict_outvoted` over `strict`)."""
    f = DS.split_figures(r.split)
    return {'draw.read': f['read'], 'draw.strict': f['strict'], 'draw.strict_outvoted': f['strict_outvoted'],
            'draw.share': f['strict_outvoted'] / f['strict'] if f['strict'] else 0.0}


#: THE ONE TABLE: reading name -> its reader. A figure is `<reading>.<name>`, a number or (a string) a thing printed and never compared.
READINGS = {'strife': r_strife, 'strands': r_strands, 'parties': r_parties, 'seats': r_seats, 'grievance': r_grievance,
            'law': r_law, 'arc': r_arc, 'power': r_power, 'draw': r_draw}


def read(r: Run) -> dict:
    """Every reading of the table over one finished run, flat: `{figure: value}`."""
    out: dict = {}
    for reader in READINGS.values():
        out.update(reader(r))
    return out


def bands(f: dict) -> list:
    """THE DRAFTED BANDS over one run's figures (`[ASSUMPTION; medium; Jordan to correct; revert: no band]`): printed, never asserted."""
    little = [why for why, hit in (
        (f'fewer than {BAND_LITTLE_OPENERS} opener Events', f['strife.openers'] < BAND_LITTLE_OPENERS),
        ('every opener of one kind', f['strife.openers'] > 0 and f['strife.opener_kinds'] == 1),
        ('no strand with two parties', f['strands.two_party'] == 0)) if hit]
    much = [why for why, hit in (
        (f'more than {BAND_PARTY_SHARE:.0%} of persons party to a strand', f['parties.share'] > BAND_PARTY_SHARE),
        (f'more than {BAND_SEAT_SHARE:.0%} of seats changed holder', f['seats.rate'] > BAND_SEAT_SHARE),
        (f'the median person believes {TURMOIL_CLOCK} at {TURMOIL_BAND} and no head seat changed',
         f['strife.crisis_believers_share'] >= 0.5 and not f['seats.head_changed'])) if hit]
    return [f"too little strife: {'; '.join(little)}" if little else 'not too little', f"too much: {'; '.join(much)}" if much else 'not too much']


def run_grid(parent, treatment, seeds, mirror, seasons: int, opening=None, rerun_null: bool = False, occasion=None, out=print) -> dict:
    """THE FOUR ARMS: `null` (the shipped dials; its hash per seed is printed and, against `opening` `{seed: hash}`, checked: a mismatch, or a
    different hash on a rerun in the same process, voids the run), `parent` (the dial set before the flip) and `treatment`, each over `seeds`, and
    the `mirror` (the parent's dials over `mirror`, a disjoint seed set). A treatment figure is MOVED only if it differs from the parent's mean by
    more than the parent's mean differs from the mirror's. With `occasion` the parity reading (`parity`) follows, T being the treatment arm.
    Returns `{arm: {seed: (figures, hash, first)}}`, and a `void` key when the run is void."""
    if seasons < 1:
        raise ValueError(f'a grid plays at least one season, got {seasons}')
    if set(seeds) & set(mirror):
        raise ValueError(f'the mirror seeds {sorted(mirror)} must be disjoint from {sorted(seeds)}')
    arms = {'null': ([], seeds), 'parent': (parent, seeds), 'treatment': (treatment, seeds), 'mirror': (parent, mirror)}
    got: dict = {}
    for name, (dials, ss) in arms.items():
        got[name] = {}
        for s in ss:
            r = play(dials, s, seasons, occasion)
            if name == 'null' and rerun_null and play(dials, s, seasons).hash != r.hash:
                got['void'] = f'null seed {s} printed two hashes on a rerun'
            got[name][s] = (read(r), r.hash, r.first)
            out(f'  {name:<9} seed {s}: hash {r.hash}')
    void = got.get('void') or next((f'null seed {s} hash {got["null"][s][1]} is not the opening {opening[s]}' for s in seeds
                                    if opening and s in opening and got['null'][s][1] != opening[s]), None) \
        or next((f'null seed {s} has no opening hash to compare (--opening names {sorted(opening)})' for s in seeds if opening and s not in opening), None)
    if void:
        got['void'] = void
    out(f'\n{"RUN VOID: " + void if void else "null arm: hash printed for every seed" + (" and equal to the opening hash" if opening else " (no opening hash given to compare)")}')
    figs = dict.fromkeys(k for a in arms for v in got[a].values() for k in v[0])              # every figure any run read, in first-seen order: a kind no run of an arm opened on reads 0 there
    keys = [k for k in figs if not any(isinstance(v[0].get(k), str) for a in arms for v in got[a].values())]
    keys.sort(key=lambda k: list(READINGS).index(k.partition('.')[0]))                  # stable: each reading's figures stay together, in first-seen order
    mean = {a: {k: statistics.fmean(v[0].get(k, 0) for v in got[a].values()) for k in keys} for a in arms}
    out(f'\n{seasons} season(s); seeds {list(seeds)}, mirror {list(mirror)}; figures are arm means (the mirror\'s over its own seeds)')
    out(f'{"figure":<34}{"null":>10}{"parent":>10}{"treatment":>11}{"mirror":>10}{"T-P":>9}{"P-M":>9}  moved')
    moved = []
    for k in mean['null']:
        t, p, m = mean['treatment'][k], mean['parent'][k], mean['mirror'][k]
        hit = abs(t - p) > abs(p - m)
        moved += [k] * hit
        out(f'{k:<34}{mean["null"][k]:>10.3f}{p:>10.3f}{t:>11.3f}{m:>10.3f}{t - p:>+9.3f}{p - m:>+9.3f}  {"MOVED" if hit else ""}')
    for a in arms:
        for s, (f, _h, _x) in got[a].items():
            strs = '  '.join(f'{k}={v}' for k, v in f.items() if isinstance(v, str))
            out(f'  [{a} seed {s}] {strs}')
            out(f'  [{a} seed {s}] bands (drafted, never asserted): ' + ' | '.join(bands(f)))
    out(f'\n[arms] moved against the parent beyond the parent-mirror gap: {", ".join(moved) or "none"}. A reading of the dial set against its parent at '
        f'{seasons} season(s) over {len(seeds)} seed(s); it says nothing of faction balance, a longer run or a stored golden.')
    got['moved'] = moved
    if occasion and not void:
        got['parity'] = parity(treatment, seeds, seasons, occasion, got, out)
    return got


def _shares(first: list) -> dict:
    n = len(first)
    f = lambda vs, on=False: sum(1 for _p, v, o in first if v in vs and (o or not on)) / n if n else 0.0     # noqa: E731
    return {'stamped': len({p for p, _v, _o in first}), 'choices': n, 'resist': f(RESIST_VERBS), 'voice': f(VOICE_VERBS),
            'resist_on': f(RESIST_VERBS, True), 'voice_on': f(VOICE_VERBS, True)}


def parity(treatment, seeds, seasons: int, occasion: str, got: dict, out=print) -> dict:
    """THE PARITY READING, paired by seed: C (the occasion stamped, its `occasion_answers` row absent), T (the row present: the treatment arm already run) and P (the same row
    answered by `tend`). The resist share (`RESIST_VERBS`) and the voice share (`VOICE_VERBS`) of the stamped persons' first choices, and the openers by
    kind. A REVOLT LEAN is shown if T - C > |P - C| on the resist share in any seed, or if resist ON THE STAMPED ID rises (T over C, pooled) while voice on it does not."""
    rows = {'C': {}, 'T': {s: got['treatment'][s][2] for s in seeds}, 'P': {}}
    opens: dict = {'T': {s: {k: v for k, v in got['treatment'][s][0].items() if k.startswith('strife.opener.')} for s in seeds}, 'C': {}, 'P': {}}
    for tag, mode in (('C', 'absent'), ('P', 'placebo')):
        for s in seeds:
            r = play(treatment, s, seasons, occasion, mode)
            rows[tag][s] = r.first
            opens[tag][s] = {k: v for k, v in r_strife(r).items() if k.startswith('strife.opener.')}
    sh = {t: {s: _shares(rows[t][s]) for s in seeds} for t in rows}
    out(f'\nPARITY on the `{occasion}` occasion, {seasons} season(s) (C row absent, T row present, P row answered by `{PLACEBO_VERB}`); shares of stamped deliberations\' first choices')
    out(f'{"seed":<6}{"arm":<5}{"persons":>8}{"choices":>9}{"resist":>8}{"voice":>8}{"resist on id":>14}{"voice on id":>13}  openers by kind')
    for s in seeds:
        for t in 'CTP':
            x = sh[t][s]
            out(f'{s:<6}{t:<5}{x["stamped"]:>8}{x["choices"]:>9}{x["resist"]:>8.3f}{x["voice"]:>8.3f}{x["resist_on"]:>14.3f}{x["voice_on"]:>13.3f}  {opens[t][s]}')
    seed_lean = [s for s in seeds if sh['T'][s]['resist'] - sh['C'][s]['resist'] > abs(sh['P'][s]['resist'] - sh['C'][s]['resist'])]
    pooled = {t: _shares([x for s in seeds for x in rows[t][s]]) for t in 'CT'}
    rise = pooled['T']['resist_on'] > pooled['C']['resist_on'] and not pooled['T']['voice_on'] > pooled['C']['voice_on']
    lean = bool(seed_lean) or rise
    out(f'REVOLT LEAN: {"SHOWN" if lean else "not shown"} (T-C > |P-C| on resist in seeds {seed_lean or "none"}; resist on the id rises without voice: {rise})')
    return {'shares': sh, 'lean': lean}


# ---------------------------------------------------------------------------------------------
# MEASURE (workplan v19): (a) ONE ROW REMOVED and (b) WHAT AN ACT CHANGES. Both are read-only on the tree: a row or a
# function is swapped for the length of a `with` and put back; an act is replayed on a copy of a saved world.
# ---------------------------------------------------------------------------------------------

#: The value `_dict_row` takes to delete the key.
_ABSENT = object()


@contextlib.contextmanager
def _dict_row(registry: dict, key, value):
    """`registry[key]` read as `value` (`_ABSENT`: no such key) while the `with` is open; the registry is put back in its
    order in `finally`. The registry is edited in place, so every module that holds it by name sees the edit."""
    saved = list(registry.items())
    try:
        if value is _ABSENT:
            del registry[key]
        else:
            registry[key] = value
        yield
    finally:
        registry.clear()
        registry.update(saved)


def _placebo(spec: str, rows: list):
    """[ASSUMPTION; Jordan to correct: a "shuffled" row is this -- one other row's content under the row's own id.]
    The row that stands in for `spec`'s in the SHUFFLED arm: another row of the same registry, the same one on every
    call for one `spec`. `rows` holds the candidates, already without the row itself or anything equal to it."""
    if not rows:
        raise ValueError(f'{spec}: no other row differs from it, so there is nothing to shuffle in')
    return draw_factory(0, lambda: 0)('row', spec).pick(rows)


def _attr(path: str):
    """`(owner, name)` for `module:Name` or `module:Class.name`; a module not under a package is read from `engine.season.data`."""
    module, sep, dotted = path.partition(':')
    if not sep:
        module, _, dotted = path.partition('.')
        module = f'engine.season.data.{module}'
    try:
        owner = importlib.import_module(module)
        *outer, name = dotted.split('.')
        for part in outer:
            owner = getattr(owner, part)
        getattr(owner, name)
    except (ImportError, AttributeError) as e:
        raise ValueError(f'no such name {path!r}: {e}') from None
    return owner, name


@contextlib.contextmanager
def row_edit(spec: str, mode: str):
    """ONE ROW OF DATA `removed` or `shuffled` (a placebo: its content replaced by another row's, its id kept) for the
    length of the `with`. `spec` is `card:<id>` (a row of the deck, `tensions.yaml` or `deck/*.yaml`) or
    `[module.]REGISTRY[key]` (a dict registry, `rosters.OCCASION_ANSWERS[challenged]`). A copy taken from a registry at
    import (a tuple, a set) is not reached: an arm that reads the same as the shipped one may be that, and not an idle row."""
    if mode not in ('removed', 'shuffled'):
        raise ValueError(f'row mode is removed or shuffled, got {mode!r}')
    if spec.startswith('card:'):
        cid = spec[len('card:'):]
        deck, core = tensions.deck(), tensions.cards()
        row = next((c for c in deck if c.id == cid), None)
        if row is None:
            raise ValueError(f'no card {cid!r} in the deck')
        if mode == 'removed':        # its place in the draw is kept (a shorter deck would deal other cards); it does nothing
            swap = dataclasses.replace(row, goals=(), scales=(), lists=(), seeds=(), spells=(), effects=(),      # and no
                                       learns=row.learns and 'addressee')                                        # ledger takes it
        else:
            same = [c for c in deck if c.family == row.family and c.id != cid
                    and dataclasses.replace(c, id=row.id, text=row.text, source=row.source) != row]
            swap = dataclasses.replace(_placebo(spec, same), id=row.id)
        edited = lambda cards: tuple(swap if c.id == cid else c for c in cards)    # noqa: E731
        with tensions.deck_replaced(edited(deck)), tensions.cards_replaced(edited(core)):
            yield
        return
    name, sep, rest = spec.partition('[')
    if not (sep and rest.endswith(']')):
        raise ValueError(f'a row is `card:<id>` or `REGISTRY[key]`, got {spec!r}')
    key = rest[:-1]
    owner, attr = _attr(name)
    registry = getattr(owner, attr)
    if not isinstance(registry, dict) or key not in registry:
        raise ValueError(f'{name} has no dict row {key!r}')
    if registry is OCCASION_ANSWERS:
        _refuse_formation_row(key)
    if mode == 'removed':
        value = _ABSENT
    else:
        value = _placebo(spec, [v for k, v in sorted(registry.items(), key=repr) if k != key and v != registry[key]])
    with _dict_row(registry, key, value):
        yield


@contextlib.contextmanager
def function_swapped(spec: str):
    """`module:name=module:old_name`: ONE named function read as its old form, everywhere a loaded game module holds it (by
    name, in a tuple or a dict, or as a class attribute: the season's steps are bound onto `SeasonDriver`). A registered
    module entry (`modules/`) is not reached: its registrar refuses a second callable."""
    new_path, sep, old_path = spec.partition('=')
    if not sep:
        raise ValueError(f'--swap is module:name=module:old_name, got {spec!r}')
    owner, name = _attr(new_path)
    held = getattr(*_attr(old_path))
    own = getattr(owner, name)

    @functools.wraps(held)
    def old(*args, **kwargs):        # its own object: the sweep's undo restores what IS `old`, never the old form's home
        return held(*args, **kwargs)

    spaces = [vars(m) for n, m in list(sys.modules.items()) if n.startswith(('engine', 'modules')) and m is not None]
    classes = {v for space in spaces for v in list(space.values()) if isinstance(v, type)}
    in_dicts = [(v, k) for space in spaces for v in list(space.values()) if isinstance(v, dict)
                for k, x in list(v.items()) if x is own]
    in_classes = [(c, k) for c in classes for k, x in list(vars(c).items()) if x is own]
    with SB._swapped(own, old):
        try:
            for registry, key in in_dicts:
                registry[key] = old
            for cls, key in in_classes:
                setattr(cls, key, old)
            yield
        finally:
            for registry, key in in_dicts:
                registry[key] = own
            for cls, key in in_classes:
                setattr(cls, key, own)


def _tallies(r: Run) -> dict:
    """What one finished run did: its hash, its acts by verb and its Events by kind and band."""
    acts = {a.id: a.verb for a in r.w.acts}
    return {'hash': r.hash, 'acts': collections.Counter(acts.values()),
            'events': collections.Counter(f'{e.kind}' + (f' ({e.degree})' if e.degree else '') for e in r.w.log)}


def removed_reading(seeds, seasons: int, row: str = None, swap: str = None, out=print) -> dict:
    """(a) ONE ROW REMOVED. Each seed is played `shipped`, then with `row` `removed` and `shuffled`, or with `swap`'s
    function in its `old` form, and each difference from the shipped run is printed. Returns `{seed: {arm: tallies}}`."""
    if (row is None) == (swap is None):
        raise ValueError('name exactly one of a row and a function swap')
    arms_ = {'shipped': contextlib.nullcontext}
    if row:
        arms_.update({m: lambda m=m: row_edit(row, m) for m in ('removed', 'shuffled')})
    else:
        arms_['old'] = lambda: function_swapped(swap)
    got: dict = {}
    for seed in seeds:
        got[seed] = {}
        for name, ctx in arms_.items():
            with ctx():
                got[seed][name] = _tallies(play([], seed, seasons))
        base = got[seed]['shipped']
        out(f'seed {seed} shipped: {sum(base["acts"].values())} acts, hash {base["hash"]}')
        others = [n for n in got[seed] if n != 'shipped']
        for name in others:
            out(f'seed {seed} {name}: hash {"EQUAL" if got[seed][name]["hash"] == base["hash"] else got[seed][name]["hash"]}')
        out(f'  {"count":<48}{"shipped":>9}' + ''.join(f'{n:>10}' for n in others))
        for what in ('acts', 'events'):
            for k in sorted(set().union(*(x[what] for x in got[seed].values()))):
                if any(got[seed][n][what][k] != base[what][k] for n in others):
                    out(f'  {what[:-1] + " " + k:<48}{base[what][k]:>9}' + ''.join(f'{got[seed][n][what][k]:>10}' for n in others))
    if row:
        out('A count is the row\'s only where `removed` differs from shipped by more than `shuffled` does. A hash EQUAL to shipped: '
            'the row was never dealt, or nothing reads it here.')
    return got


#: (b): `capture` and `accept` are second readings of `fight`'s one sampled pair of fighters, each costing a sampled
#: fight, so only `fight` is read.
_UNREAD_VERBS = ('capture', 'accept')
#: The verb whose odds are a SAMPLE (`Fixtures estimate_samples` scenes) and not a closed figure.
_SAMPLED_VERB = 'fight'
_ROLES = ('actor', 'target', 'bystander')
def _outcome_bands(verb: str) -> Optional[tuple]:
    """`('Success', 'Failure')`, the bands an act is pinned to, or `None` for a row the ladder's bands do not grade: a fight
    or a field grades its own scene, and pinning the act's band would not change who fell or who won."""
    bands = VERB_TABLE[verb].writes_by_degree
    return ('Success', 'Failure') if not bands or {'Success', 'Failure'} <= set(bands) else None


def chances(w, people, toward) -> dict:
    """`{(person, verb, other, mode): odds}` of the next act each of `people` could try on each of `toward`, `other` given
    as both `subject` and `to` (a row whose subject is a Record is not read; one on a seat or a place is priced
    with the person in that slot, its odds being his own dice): `true`, the four band probabilities the roll would deal, and `believed`, the person's own
    figure (`sigma.odds_of`; for a verb held as a sitting, the chooser's `sigma.believed_chance` of success alone). A
    verb with neither figure is not read (`acts_reading` prints them)."""
    out = {}
    for pid in people:
        for other in toward:
            if other == pid:
                continue
            for verb, row in VERB_TABLE.items():
                if verb in _UNREAD_VERBS or collection_class(row.referent_class) == RECORD_CLASS:
                    continue                # a row on a paper cannot be tried on a person
                act = Act(id='measure-next', actor=pid, verb=verb, payload={'subject': other, 'to': other})
                true, believed = sigma.odds_of(w, act), sigma.odds_of(w, act, believer=w.persons[pid])
                if believed is None and row.dealt_by_sitting():
                    held = sigma.believed_chance(w, w.persons[pid], act, ('Success', 'Overwhelming'))
                    believed = None if held is None else (held,)
                for mode, odds in (('true', true), ('believed', believed)):
                    if odds is not None:
                        out[pid, verb, other, mode] = odds
    return out


def _floor(w, verb: str) -> float:
    """The smallest move, in points, that counts for `verb`: one point, or for the sampled fight three standard errors of
    the difference of two samples at their widest (a smaller one is noise the control cannot see)."""
    # [JUSTIFIED: three standard errors, in points (100 x 3), of the difference of two shares of `estimate_samples` draws at their widest, sqrt(2 x 0.25 / n); a statistical threshold, not a game magnitude]
    return max(1.0, 300 * (0.5 / w.fixtures.get('estimate_samples')) ** 0.5) if verb == _SAMPLED_VERB else 1.0


def offered(w, people) -> dict:
    """`{person: {opportunity}}`: what each of `people` is offered (`opportunity_key`: verb, subject, counterparty) in the
    stretch after the one `w` has just closed, by the game's own DELIBERATE and ranker, with no news but what `w` holds.
    Run on a copy: it spends nothing of `w`."""
    w2 = SB.fork(w)
    d = SeasonDriver(w2)
    d.lap, d.day = 1, stretch_days(w2.fixtures, 1)[0]
    rank = CH.make_ranker(w2.fixtures, resolvable_verbs(), draw_factory(w2.world_seed, lambda: w2.tick))
    got = {pid: set() for pid in people}

    def choose(p, v, s, ask_budget):
        got[p.id] = {opportunity_key(c.verb, c.subject, c.operands) or (c.verb, c.subject) for c in rank(p, v)}
        return []

    order = DELIBERATE.deliberation_order
    with SB._swapped(order, lambda w_: [p for p in order(w_) if p.id in got]):
        w2._rehome()
        w2.frozen = True
        d.deliberate(choose, None, d._questions_at_barrier())
    return got


def _replayed(saved, act, day: int, band: str, people, toward) -> Optional[tuple]:
    """`act` folded on a copy of `saved` by the game's own RESOLVE and ENCOUNTER with the ladder reading `band` wherever
    it is read (a sitting's verdicts and a crowd's hearers with it), its news then witnessed. `(chances, offers, minds,
    hash)`, `minds` each person's pursuits, stances and regard for the others, or `None` where the act was not rolled."""
    w = SB.fork(saved)
    d = SeasonDriver(w)
    d.lap, d.day = 0, day
    a = dataclasses.replace(act)
    depth = w.fixtures.get('contest_max_depth')
    with SB._swapped(RESOLVE.degree_of, lambda result, subject=None, fixtures=None: band):
        events = d.resolve(mint_token(w, WriteClass.ACTS), [a], depth, scenes=None)
        events = events + d.encounter(mint_token(w, WriteClass.ACTS), events, depth, None)
    if not any(e.degree == band for e in events):
        return None
    happened = d.happen(events)
    d.keep_day(day)
    d.keep_holders(events)
    d.witness(mint_token(w, WriteClass.INTERIOR), happened)
    minds = {p: repr((w.persons[p].pursuits, w.persons[p].stance,
                      [person_q.regard(w.persons[p], q, w.fixtures) for q in people if q != p]))
             for p in people if p in w.persons}
    return chances(w, people, toward), offered(w, people), minds, w.content_hash()


def act_effect(saved, act, day: int, roles: tuple) -> dict:
    """(b) for ONE act: it is played to Success, to Success again (the control) and to Failure, on three
    copies of `saved`. `roles` is `(actor, target or None, bystander)`; each is read toward every other. `points` is each
    role's largest move in any band of any next roll that clears its floor (`_floor`), in points of probability, with
    `largest` naming that roll (a roll only one of the two can price counts as 100); `offers` the number of
    opportunities offered to it that differ; `minds` whether its pursuits, stances or regard for the others differ. `control_points` and
    `control_offers` are the same between the two successes, every gap counted (no floor), and must be 0. `ungraded`:
    a fight or a field, which is not read (`_outcome_bands`)."""
    pair = _outcome_bands(act.verb)
    people = tuple(p for p in roles if p is not None)
    if pair is None:
        return {'landed': False, 'ungraded': True}
    runs = [_replayed(saved, act, day, band, people, people) for band in (pair[0], pair[0], pair[1])]
    if any(r is None for r in runs):
        return {'landed': False}
    (odds, offers, minds, h), (odds2, offers2, minds2, h2), (lost, lost_offers, lost_minds, _h) = runs

    def moved(x, y, floored: bool = True) -> dict:
        """`{person: (points, (verb, mode, toward))}`, the largest in the keys' sorted order."""
        out = {p: (0.0, None) for p in people}
        for k in sorted(set(x) | set(y)):
            gap = 100 * max(abs(a - b) for a, b in zip(x[k], y[k])) if k in x and k in y else 100.0
            if gap >= (_floor(saved, k[1]) if floored else 0) and gap > out[k[0]][0]:
                out[k[0]] = gap, (k[1], k[3], k[2])
        return out

    role = {pid: name for name, pid in zip(_ROLES, roles) if pid is not None}
    changed = lambda x, y: {role[p]: len(x[p] ^ y[p]) for p in people}      # noqa: E731
    gaps = moved(odds, lost)
    return {'landed': True, 'priced': {k[1] for k in set(odds) | set(lost)},
            'points': {role[p]: round(g, 2) for p, (g, _roll) in gaps.items()},
            'largest': {role[p]: roll for p, (_g, roll) in gaps.items() if roll},
            'offers': changed(offers, lost_offers),
            'minds': {role[p]: minds[p] != lost_minds[p] for p in minds},
            'control_points': round(max(g for g, _roll in moved(odds, odds2, floored=False).values()), 4),
            'control_offers': sum(changed(offers, offers2).values()) + sum(minds[p] != minds2[p] for p in minds),
            'control_hash_equal': h == h2}


class _Enough(Exception):
    """The first stretch is over: `saved_acts` stops the season there."""


def saved_acts(seed: int) -> list:
    """WHAT PEOPLE REALLY DID: the first stretch of season 1 on `build_realm(seed)`, the game's own chooser. Returns
    `[(world as it stood before that day, day, act), ...]` for every act rolled there, day by day in release order. Long work, an
    order put off and an act hung on another's band are left out: none can be folded alone."""
    w = build_realm(seed)
    d = SeasonDriver(w)
    got: list = []
    own = d.resolve

    def resolve(token, acts, depth=None, scenes=None):
        if d.lap:
            raise _Enough
        before = SB.fork(w)
        copies = [dataclasses.replace(a) for a in acts]
        events = own(token, acts, depth, scenes=scenes)
        rolled = {d.act_of[e.id].id for e in events if e.degree is not None and e.id in d.act_of}
        got.extend((before, d.day, a) for a in copies
                   if a.id in rolled and a.form != WORK and a.after is None and not put_off(a.payload))
        return events

    d.resolve = resolve
    with contextlib.suppress(_Enough):
        d.season(P.chooser(w, verbs=resolvable_verbs()), question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
    return got


def roles_of(w, act) -> tuple:
    """`(actor, target, bystander)`: the target is the other person of the act (its counterparty, its subject, or the
    holder of the seat it names), `None` where it has none; the bystander is the first other person on the actor's own
    rung, or else the first anywhere."""
    subject = act.payload.get('subject') if isinstance(act.payload, dict) else None
    other = world_q.other_party(w, act.verb, act.payload)
    held = world_q.hold_force(w, subject) if subject in w.offices else None
    target = next((x for x in (other, subject, held.subject if held else None) if x in w.persons and x != act.actor), None)
    near = [p for p in sorted(w.persons) if p not in (act.actor, target) and w.persons[p].weight == 1]
    here = person_q.containing_rung_of(w.persons[act.actor])
    bystander = next((p for p in near if person_q.containing_rung_of(w.persons[p]) == here), near[0] if near else None)
    return act.actor, target, bystander


def sample_order_of_acts(acts: list) -> list:
    """[ASSUMPTION; Jordan to correct: the twenty are one of each kind of act in turn, from the season's first stretch, not
    twenty drawn as often as people do them.]
    The order acts are tried in: `train` first (the planted yes), then one of each verb in turn, those with another
    person in them before those without."""
    by_verb: dict = collections.defaultdict(list)
    for item in acts:
        by_verb[item[2].verb].append(item)
    for items in by_verb.values():
        items.sort(key=lambda x: roles_of(x[0], x[2])[1] is None)
    verbs = sorted(by_verb, key=lambda v: (v != 'train', v))
    return [by_verb[v][i] for i in range(max(map(len, by_verb.values()), default=0)) for v in verbs if i < len(by_verb[v])]


# [JUSTIFIED: workplan v19 card MEASURE names twenty acts]
def acts_reading(seed: int = 0, n: int = 20, out=print) -> dict:
    """(b) WHAT AN ACT CHANGES, over `n` acts people did (`saved_acts`, `sample_order_of_acts`: `train` first, then one of
    each verb in turn, so the share is over kinds and not over what people do most): the share that move any next chance
    by a point or more, by how much for actor, target and bystander, what is offered next and whose mind differs.
    Returns the figures with `acts`, one `act_effect` row per act read."""
    start = time.monotonic()
    rows, unlanded, ungraded, priced = [], collections.Counter(), collections.Counter(), set()
    done = saved_acts(seed)
    for saved, day, act in sample_order_of_acts(done):
        if len(rows) == n:
            break
        roles = roles_of(saved, act)
        got = act_effect(saved, act, day, roles)
        if not got['landed']:
            (ungraded if got.get('ungraded') else unlanded)[act.verb] += 1
            continue
        rows.append(dict(got, verb=act.verb, roles=roles))
        priced |= got.pop('priced')
        out(f'{len(rows):>3} {act.verb:<16} {roles[0]} -> {roles[1] or "-"} (by {roles[2]}): points {got["points"]}, '
            f'offers changed {got["offers"]}; control {got["control_points"]}')
        for name, (verb, mode, other) in got['largest'].items():
            out(f'      {name}: {verb} toward {other}, the {mode} chance')
        if any(got['minds'].values()):
            out(f'      minds differ: {[k for k, v in got["minds"].items() if v]}')
    moved = [r for r in rows if max(r['points'].values()) >= 1]
    fig = {'read': len(rows), 'moved': len(moved), 'offers_moved': sum(any(r['offers'].values()) for r in rows),
           'minds_moved': sum(any(r['minds'].values()) for r in rows),
           'by_role': {name: max((r['points'].get(name, 0) for r in rows), default=0) for name in _ROLES},
           'control_points': max((r['control_points'] for r in rows), default=0),
           'control_offers': sum(r['control_offers'] for r in rows),
           'control_hash_equal': all(r['control_hash_equal'] for r in rows),
           'planted_points': max((max(r['points'].values()) for r in rows if r['verb'] == 'train'), default=None),
           'not_replayed': dict(unlanded), 'seconds': round(time.monotonic() - start), 'acts': rows}
    out(f'\nworld {seed}: {fig["moved"]} of {fig["read"]} acts moved some next chance by a point or more; '
        f'{fig["offers_moved"]} changed what is offered next (no other news); {fig["minds_moved"]} changed a mind')
    out(f'largest move in points, by role: {fig["by_role"]}')
    out(f'control (success twice): {fig["control_points"]} points, {fig["control_offers"]} offers or minds, hashes equal '
        f'{fig["control_hash_equal"]}; planted yes (train): {fig["planted_points"]} points')
    unread = sorted(set(VERB_TABLE) - priced)
    out(f'acts taken from the first stretch of season 1 alone, long work, orders put off and hung steps left out '
        f'({len(done)} rolled); not rolled on replay: {dict(unlanded) or "none"}; a fight or a field, not read: {dict(ungraded) or "none"}; no next chance read for: {unread}; {fig["seconds"]}s')
    if fig['control_points'] or fig['control_offers'] or not fig['control_hash_equal'] or not fig['planted_points']:
        out('NOT FINISHED: the control must read 0 and the planted yes above 0')
    return fig


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--n', type=int, default=10, help='realms PER ARM (default 10)')
    ap.add_argument('--seasons', type=int, default=None, help='seasons per realm (default 2; 4 under --grid)')
    # [JUSTIFIED: the base seed `tools/balance_oracle.py` defaulted to, carried unchanged so a default-invocation result stays comparable to that tool's own past runs — arbitrary but fixed]
    ap.add_argument('--seed', type=int, default=20260819, help='base seed (default 20260819)')
    ap.add_argument('--fixture', metavar='NAME=A,B', default=None,
                    help='run the pair that differs only on fixture NAME (values A and B) in place of '
                         'the shipped `field_casualty_model` arms')
    g = ap.add_argument_group('--grid (B51.13): null, parent, treatment and mirror arms over any dial set, by the readings table')
    g.add_argument('--grid', action='store_true', help='run the four arms and print every reading; --n and --fixture are not read')
    g.add_argument('--parent', action='append', default=[], metavar='NAME=VALUE',
                   help='a sweep of the parent arm (the dial set before the flip), repeatable; none: the shipped dials')
    g.add_argument('--treatment', action='append', default=[], metavar='NAME=VALUE', help='a sweep of the treatment arm, repeatable')
    g.add_argument('--seeds', default=None, help='seeds of the null, parent and treatment arms (default 0,1); of --row and --swap (default 0)')
    g.add_argument('--mirror', default='2,3', help='the disjoint seeds the parent dials run again on (default 2,3)')
    g.add_argument('--opening', default=None, metavar='SEED=HASH,...', help='the batch\'s opening hash per seed: a null arm that prints another voids the run')
    g.add_argument('--rerun-null', action='store_true', help='run each null seed twice in this process; two hashes void the run (doubles the null arm)')
    g.add_argument('--parity', default=None, metavar='OCCASION', help='add the parity reading on an `occasion_answers` row: C row absent, T row present, P row answered by `tend`')
    m = ap.add_argument_group('MEASURE: one row removed, and what an act changes')
    m.add_argument('--row', default=None, metavar='SPEC', help='shipped, row removed and row shuffled: `card:<id>` or `rosters.REGISTRY[key]`')
    m.add_argument('--swap', default=None, metavar='module:name=module:old', help='shipped and one function in its old form')
    # [JUSTIFIED: workplan v19 card MEASURE names twenty acts]
    m.add_argument('--acts', type=int, nargs='?', const=20, default=None, metavar='N',
                   help='what an act changes: N acts (default 20) of each world of --seeds (default 0), each to a success and a failure')
    args = ap.parse_args(argv)

    worlds = tuple(int(x) for x in (args.seeds or '0').split(','))
    if args.acts is not None:
        figs = [acts_reading(seed, args.acts) for seed in worlds]
        return 0 if all(f['planted_points'] and not (f['control_points'] or f['control_offers']) and f['control_hash_equal'] for f in figs) else 3
    if args.row or args.swap:
        removed_reading(worlds, args.seasons or 1, args.row, args.swap)
        return 0

    if args.grid:
        sweeps = lambda specs: [(n, v) for n, _, v in (x.partition('=') for x in specs)]      # noqa: E731
        ints = lambda text: tuple(int(x) for x in text.split(','))                           # noqa: E731
        opening = {int(k): v for k, _, v in (x.partition('=') for x in args.opening.split(','))} if args.opening else None
        got = run_grid(sweeps(args.parent), sweeps(args.treatment), ints(args.seeds or '0,1'), ints(args.mirror),
                       4 if args.seasons is None else args.seasons, opening, args.rerun_null, args.parity)
        return 3 if 'void' in got else 0
    if args.seasons is None:
        args.seasons = 2
    arms = _fixture_arms(args.fixture) if args.fixture else ARMS
    names = list(arms)
    results = {name: run_arm(arms[name], args.n, args.seed, args.seasons) for name in names}
    a, b = results[names[0]], results[names[1]]
    categories = sorted(set(a['tally']) | set(b['tally']))
    # A z over an act-subject tally is a statement about what a FOUGHT field did to the acted-on
    # population; with none fought in either arm the SHIPPED pair (`field_casualty_model`, read only on a lost
    # field battle) differs in nothing it reaches. A `--fixture` pair names a fixture that need not act through
    # a fought field, so its z is printed with the fought counts beside it, for the reader to weigh.
    computable = bool(a['fought'] or b['fought']) or bool(args.fixture)

    print(f"\n{args.n} realm(s) per arm, {args.seasons} season(s) each, "
          f"seeds {args.seed}..{args.seed + args.n - 1}")
    print(f"total resolved acts — {names[0]}: {a['acts']}, {names[1]}: {b['acts']}")
    print(f"fought fields — {names[0]}: {a['fought']}, {names[1]}: {b['fought']}\n")
    print(f'{"act subject":<16}{names[0]:>11}{names[1]:>13}{"delta pp":>11}{"z":>9}')
    significant = []
    for cat in categories:
        ac, bc = a['tally'].get(cat, 0), b['tally'].get(cat, 0)
        pa = 100 * ac / a['acts'] if a['acts'] else 0.0
        pb = 100 * bc / b['acts'] if b['acts'] else 0.0
        if not computable:
            print(f'{str(cat):<16}{pa:>10.1f}%{pb:>12.1f}%{pb - pa:>+10.1f}  NOT-COMPUTABLE')
            continue
        z = two_proportion_z(ac, a['acts'], bc, b['acts'])
        flag = '  SIGNIFICANT' if abs(z) > Z_THRESHOLD else ''
        if flag:
            significant.append(cat)
        print(f'{str(cat):<16}{pa:>10.1f}%{pb:>12.1f}%{pb - pa:>+10.1f}{z:>+9.2f}{flag}')

    print()
    if not computable:
        print('[arms] NOT-COMPUTABLE: no field was fought in either arm, so the pair differs in '
              'nothing the fixture reaches and no z is printed.')
    elif significant:
        print(f'[arms] {len(significant)} act-subject categor(y/ies) shifted significantly: '
              f'{", ".join(map(str, significant))}. The mechanic MOVED the acted-on population.')
    else:
        print(f'[arms] no category shifted significantly (|z| <= {Z_THRESHOLD}). This is a '
              f'CONTROL, not proof of no effect — it bounds the effect at this n, it does not '
              f'exclude one. See the module docstring for what this run did not validate.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
