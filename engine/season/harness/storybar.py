"""`harness.storybar` -- THE M2 INSTRUMENT: cross-person antecedent share and chain depth per season.

Plan position IN-19 (`STORY-BAR`). Over N seeded realms it prints, per season, how many acts had
ANOTHER PERSON'S act among their antecedents (the cross-person share) and the distribution of
cross-person chain depth, for each forcing arm, and whether the arms read equal. It grades nothing,
pins nothing and is wired into no gate: like `harness/aperture.py` it reports raw readings, never a
verdict (`harness/soak.py` now grades; this module does not). The prose that asked for it is
reference (`CLAUDE.md` §0.05); what this module computes is what the reading IS.

Entry point: `python -m engine.season.harness.storybar --base-seed S --n N --seasons K
--arms ARM ARM [--cap C] [--executed-only] [--situations] [--overlaps] [--control {none,flat}]`. Every numeric argument is required and none has a default (the same reason
`harness/soak.py` gives: this file is inside `tools/ci_sim_fabrication_check.py`'s blocking scope).
`--cap` is `build_realm`'s own parameter and defaults to its own `None`, the full realm.

`--base-seed S --seasons K --draw-seeds D D ...` (REM-15) replaces `--n`/`--arms`: one realm built from `S`,
deep-copied per draw seed, only the chooser's draw varied (`draw_seed_arm`, which states the two residues).

`--base-seed S [S ...] --seasons K --remove [PERSON] [--at SEASON LAP]` (the removal test, `removal_arm`):
one realm per seed, one person's choice suppressed at one lap, the others' acts that differ counted. With no
PERSON it takes `most_cited`'s and prints the name. Each seed's report ends on two verdict lines,
`R-01.c  others' acts differing: <n>  (replay <0>)` and `R-02.b  differing at a later (season, round): <m>`
(`removal_verdict`, which also says what each reading is expected to be). This is the only mode that takes
several seeds.

`--n N --arms A B --strands-life` (B38.64, `strand_life`, `life_summary`): after each season, per realm, `strands-life season k: revived=<n> dormant=<n> revived_lapsed=<n>; open per rung
kind: ...` -- the strands of the world reading that no living person holds open (`world_q.strand_state`), those dormant a season before that have a new move since,
those LAPSED a season before (B51.05) that have a new move since, and how many strands stand open at each rung kind. A reading, no bar; nothing is written.

`--base-seed S [S ...] --seasons K --null-scenes` (`null_scenes`, IS-A-07, A-81): one realm per seed under the
shipped arm, and per seed, per season and pooled the count of acts that left no durable write, as `null_scenes
total=<n> null=<n> | <verb/class=n, ...>`. Report-only: it asserts no zero. Takes no `--n` or `--arms`;
`harness/aperture.py` prints the same reading as its NULL SCENES block. `null_scenes` owns the definitions of
a durable write and of a null scene. With `--n N --arms A B` the same flag instead adds that reading, per arm and seed, to the arm comparison, and clause C9's line reads it (B38.71).

THE CASCADE CENSUS (B38.71, R-05.c's reader). `--stories` also prints shapes E-01 to E-13 (`SHAPES`; E-12 and E-13 are read by `SHAPE_READERS`, being no causal chain of Beats; E-07, E-09, E-10 and E-11 are
`LISTED`, by reference or `n/a`, never recomputed) and the clauses C7 to C13 (`gate_lines`), each a reading or `n/a` with its reason; a clause line names whether its reading meets the clause's text and
sets no exit status. `--arms off entrenched` is C8's pair. `--base-seed S --seasons W --draw-seeds D D ... --cascade ID` (`fork_lift`, `CASCADES`): the lift of one LOOP row's first event on its next over
forks of one history; the window W and the draw seeds are required and have no default.

THE READING (`read`, a pure function over the log and `SeasonDriver.act_of`, so a test can plant on
it). For each Event in the log its act is `act_of[e.id]`; an act's antecedents are, over every cause
`c` of every Event of that act:
  * `act_of[c]`, when `c` is an Event some OTHER act emitted -- an ANTECEDENT ACT, cross-person when
    its actor differs from this act's actor and own when it does not;
  * a WORLD EVENT, when `c` is an Event in the log that no act emitted (MATTER, CALENDAR);
  * nothing, when `c` is this act's own id (`loop/resolve.py::_act_events` stamps `[a.id] + occasion
    ids` on every Event an act emits, refusal or success (position IN-50) -- and an act is not its
    own antecedent) or `ROOT`.
  A cause that is none of these (an id the log admits but that is neither a logged Event nor this
  act's own id) is counted in `unread` rather than dropped silently.
Each act takes ONE class, by precedence `cross` > `own` > `world` > `none` [ASSUMPTION: the source
recipe classifies "by whether the antecedent's actor differs" and names the four classes but not the
order when an act has several kinds of antecedent; the cross-person share does not depend on it].
CHAIN DEPTH is along cross-person edges only: an act with no cross-person antecedent has depth 1, and
otherwise 1 + the largest depth among its cross-person antecedent acts. An act belongs to the season in
which its first Event entered the log; a season's row reads the acts first logged in it, and the
cumulative row every act logged up to and including it.

FORCING ARMS. `ARMS` maps each arm to the fixture values it sets on the freshly built World before the chooser is made
(`w.fixtures.get(name)`, then `w.fixtures.sweep(name, value)`, the idiom `harness/arms.py` and `harness/soak.py` use).
Every value is a member of that fixture's own declared `sweep:` in `hole_register.yaml`, never a number invented here.
`off` is the shipped loop and sets nothing, so `--arms off off` is the control and must read EQUAL. `weather` sets
`season_factor_draw` and `season_spell_draw` to `()` (a spell with no table is refused, B98.29), H-26's control (H-549's `off ()`), which differs from the shipped table; `bodies` and `lattice` raise a
dark switch (`age_step`, H-208; `lattice_coupling`, H-235); `all` is the union of the three. `noconv` (B36.13) is a BUILD arm: it sets no fixture and `drive` clears every `Person.conviction` on the built World (`BUILDS`); `basis_off` sets none and reads EQUAL to `off` until B38's items add the fixtures of `20_NARRATIVE_A` to `E` at their control. `no_calendar` is a CUT arm (B36.12): it sets no fixture and `drive` makes the driver's CALENDAR step return `[]`
(`CUTS`), so no `date.fired` or `docket.formed` is emitted and no Date comes due; CALENDAR otherwise stays in the loop. `entrenched` (B38.71, the cascade census) is a HARNESS arm, `entrenched`'s
context: every contested draw is pinned to the challenger's Failure (the holder always holds) and every other draw is untouched. It pins what the one ladder grades (a contested act whose provider returns a MARGIN,
`seam/ladder.py::degree_of`'s third branch); a contested act whose provider returns a scene (`fight`) or a field (`march`) grades its own result and is not reached by it. An arm that reads EQUAL to
`off` on every pooled season reading is a fixture the loop does not read, a finding about the fixture. A new forcing
position adds its arm to the mapping; `drive` refuses a name not in it.

THE COMPOSITION is `populated.run`'s (`build_realm`, `SeasonDriver`, `probes.chooser` over
`resolvable_verbs()`, the caller-passed `contest_max_depth`),
repeated here rather than called because `populated.run` exposes no per-season boundary in the log
-- the same reason `harness/soak.py` gives for keeping its own driver.

THE EXECUTED READING (CR-15, `--executed-only`; `read`'s `refused` argument). Beside the reading above,
never instead of it: the same cause graph with every REFUSED act and every edge into one cut, the
depth recomputed along what is left. An act is refused when `corpus_run.attempts` (the one owner of the
made/refused rule, over the act store) gives it a non-empty `refused` tuple, so a graded loss counts
as refused and is reported apart (`corpus_run.graded_losses`); `attribute`'s `made` is not the test (it
counts a graded loss as made). `executed_summary` is its own small summary, not `summarise`'s four
classes. Without the flag the CLI prints exactly what it printed before. It mints no carrier.

AN ARC HAS NO CARRIER (`ED-IN-0225`, 2026-09-13: no type, no rung, no tenure kind; the carrier is not
to be built): this reads the cause graph the loop already writes and mints no carrier, field, Event
kind or register row for an arc, story or thread.

THE ESTIMATES (`estimates`, v9 IN-23 CARRY-STABILITY), read after each season beside the reading above
and changing none of it: every person's own `queries/person_q.py::legitimacy` of every live seat-holder
(himself included -- a ruler can be wrong about his own standing, R7) and `stability` of every rung an
office sits on, vacant offices' included, at the realm's own `estimate_window_seasons` and `scar_weight_shift`. Each row is the
pairs read, their mean (the cross-person mean estimate), min, max and distinct values. Who holds which
seat is read off the World here, OUTSIDE the simulation: the observer may, and the person may not.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys
from collections import Counter, defaultdict
from contextlib import contextmanager, nullcontext
from typing import Any, Callable, NamedTuple, Optional, Sequence

from ..data.matrix import MATRIX, Step
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..data.verbs import EVENT_KINDS, VERB_TABLE, opportunity_key
from ..decision.sheet import take_ranked
from ..queries import world_q
from ..queries.person_q import SOVEREIGN_FACTION, holders_named, legitimacy, stability
from ..queries.world_q import _held, commensurate
from ..state.carriers import Receipt, subject_of
from ..state.gate import PERSON_DIED, TENURE_CLOSED
from ..state.ids import H, ROOT
from engine.dice_engine.draw import Draw, seeded
from ..data.rosters import CONVICTION_MOVED, FOLD_KINDS, HEAD_SEAT, SEASONS_OF_YEAR
from .corpus_run import _Records, attempts, closed_by, closes, graded_losses, refusal_sets, seats
from ..boot.chooser import dispatching_chooser, seat_space, take_reversed
from . import probes as P
from .soak import _occasion_row
from ..boot.realm import COHORT_PREFIX, build_realm

#: arm name -> {fixture name: value}; each value is a member of that fixture's own declared `sweep:`
#: (hole_register H-549 for `weather`'s `()`, H-208, H-235), never a number invented here. `off` is the shipped loop.
ARMS = {
    "off": {},
    "weather": {"season_factor_draw": (), "season_spell_draw": ()},      # H-26's control arm (H-549's `off ()`): the constant factor, nothing drawn; the shipped table differs
    # [JUSTIFIED: engine/season/hole_register.yaml H-208 -- `sweep:` names `age_step 0.01 (a test arm, not a chosen value)`; the arm reads it, it chooses nothing]
    "bodies": {"age_step": 0.01},
    # [JUSTIFIED: engine/season/hole_register.yaml H-235 -- `sweep:` names `250 (a test arm, not a chosen value)`; the arm reads it, it chooses nothing]
    "lattice": {"lattice_coupling": 250},
    "no_calendar": {},                           # a cut arm, not a fixture: it sets none; `CUTS` names the step `drive` cuts
    "noconv": {},                                # a build arm, not a fixture: it sets none; `BUILDS` names the ablation `drive` applies
    "basis_off": {},                             # every fixture of `20_NARRATIVE_A` to `E` at its control: none exists before B38, so it sets none and reads EQUAL to `off`; each B38 item adds its fixture here as it lands (UNDECIDED (6))
    "entrenched": {},                            # a harness arm, not a fixture (B38.71): it sets none; `entrenched` pins every contested draw to the challenger's Failure -- the holder always holds
}
ARMS["all"] = {**ARMS["weather"], **ARMS["bodies"], **ARMS["lattice"]}     # the union of the three

#: arm name -> the `SeasonDriver` steps `drive` replaces, on the driver instance, with one that returns `[]` (B36.12). The loop is not
#: edited: `SeasonDriver.season` calls `self.calendar(token)`, and an instance attribute answers before the class's `calendar`. The cut replaces the WHOLE step
#: on the instance, so it also skips the real step's `w.step = Step.CALENDAR`, its trace calls and its `w.discard_caches()`, not only the Events it returns.
CUTS = {"no_calendar": ("calendar",)}


def _no_conviction(w) -> None:
    """`noconv` (B36.13): every `Person.conviction` cleared, the build-time ablation `decision_spread.apply_control` is the precedent for (it sets every
    conviction to the realm mean; this sets none). Run on the freshly built World, before the driver is made."""
    for p in w.persons.values():
        p.conviction = {}


#: arm name -> the ablation `drive` runs on the freshly built World (B36.13), after the fixtures are set and before the driver is made.
BUILDS = {"noconv": _no_conviction}

#: What `--remove` with no person names: the sentinel `main` swaps for `most_cited`'s person. Not a
#: person id of any realm (a person is `p_...`).
MOST_CITED = "<most-cited>"

#: The four antecedent classes, in precedence order (highest first).
CLASSES = ("cross", "own", "world", "none")


# ---------------------------------------------------------------------------------------------
# THE READING. Pure: the log, `act_of`, and where each season's Events begin in the log.
# ---------------------------------------------------------------------------------------------

def read(log, act_of: dict, bounds: list, refused=None) -> dict:
    """Classify every act in `act_of` and compute its cross-person chain depth.

    `bounds[s]` is the log index at which season `s`'s Events begin. Returns `{"acts": {act_id:
    {"actor", "season", "cls", "cross", "depth"}}, "unread": int}` with acts in first-logged order.

    `refused` (CR-15), a set of act ids, is `None` by default and then the return is EXACTLY the one
    above, no further key. When it is given the return gains `"executed"`: the same acts without the
    refused ones, each `{"actor", "season", "cross", "depth"}` with `cross` cut to antecedents that
    are also not refused and `depth` recomputed along those edges (`_executed_rows`). The default
    keys are computed first and untouched by it. `refused=frozenset()` is the executed path with
    nothing refused (it reads the default's `cross` and `depth`); `None` is the path without it."""
    events = list(log)
    event_ids = {e.id for e in events}
    # an act's Events, in log order, and the season of its first Event
    acts: dict = {}
    season = 0
    for i, e in enumerate(events):
        while season + 1 < len(bounds) and i >= bounds[season + 1]:
            season += 1
        a = act_of.get(e.id)
        if a is None:
            continue
        row = acts.get(a.id)
        if row is None:
            row = acts[a.id] = {"actor": a.actor, "season": season, "events": []}
        row["events"].append(e)

    unread = 0
    for aid, row in acts.items():
        cross, own, world = set(), set(), False
        for e in row["events"]:
            for c in e.causes:
                if c == aid or c == ROOT:
                    continue
                ant = act_of.get(c)
                if ant is not None:
                    if ant.id == aid:
                        continue                       # another Event of this same act
                    (cross if ant.actor != row["actor"] else own).add(ant.id)
                elif c in event_ids:
                    world = True
                else:
                    unread += 1
        row["cross"] = sorted(cross)
        row["cls"] = ("cross" if cross else "own" if own else "world" if world else "none")
        del row["events"]

    depth = _depths(acts)
    for aid, row in acts.items():
        row["depth"] = depth[aid]
    out = {"acts": acts, "unread": unread}
    if refused is not None:
        out["executed"] = _executed_rows(acts, refused)
    return out


def _depths(acts: dict) -> dict:
    """`{act_id: depth}` along the `cross` edges of `acts` (rows with a `cross` list); explicit stack, a
    back-edge (never expected) contributes 0. An antecedent not in `acts` contributes 0 too."""
    depth: dict = {}
    for root in acts:
        if root in depth:
            continue
        stack, on = [root], {root}
        while stack:
            top = stack[-1]
            pending = [b for b in acts[top]["cross"]
                       if b in acts and b not in depth and b not in on]
            if pending:
                stack.append(pending[0])
                on.add(pending[0])
                continue
            depth[top] = 1 + max((depth.get(b, 0) for b in acts[top]["cross"] if b in acts),
                                 default=0)
            stack.pop()
            on.discard(top)
    return depth


def chain_ends(rows: dict, min_depth: int) -> list:
    """Act ids in `rows` (consequence rows: `read(...)["executed"]` over the cut, or `read`'s `"acts"`) that no other row answers
    (no row lists them in `cross`) and whose `depth` is at least `min_depth`, in row order."""
    answered = {b for r in rows.values() for b in r["cross"]}
    return [aid for aid, r in rows.items() if aid not in answered and r["depth"] >= min_depth]


def edge_null(rows: dict, seed: int) -> dict:
    """`rows` (as `read` returns them: `"acts"` or `"executed"`) with each act's cross antecedents RE-DRAWN: the same
    number, chosen uniformly among earlier-logged acts by another actor, WITHOUT replacement, by one keyed draw per act
    (`H(seed, 0, act id, "edge_null")`, the engine's one draw owner, `dice_engine.draw`). Depth is recomputed by `_depths`.
    A reading that does not exceed this is what any log with that many cross edges would show.

    Defined for an empty log and for a log with no cross edge (it returns the rows, copied). An act with fewer
    earlier-logged other-actor acts than it has cross antecedents (an antecedent logged after its first Event) keeps
    those of its own that the draw did not take, so the number of edges is preserved exactly."""
    order = list(rows)
    out: dict = {}
    for i, aid in enumerate(order):
        row = dict(rows[aid])
        k = len(row["cross"])
        if k:
            pool = [b for b in order[:i] if rows[b]["actor"] != row["actor"]]
            draw = seeded(H(seed, 0, aid, "edge_null"))
            for j in range(min(k, len(pool))):                   # a partial Fisher-Yates: the first `m` places are the sample
                at = j + draw.below(len(pool) - j)
                pool[j], pool[at] = pool[at], pool[j]
            drawn = pool[:min(k, len(pool))]
            row["cross"] = sorted(drawn + [b for b in row["cross"] if b not in drawn][:k - len(drawn)])
        out[aid] = row
    depth = _depths(out)
    for aid, row in out.items():
        row["depth"] = depth[aid]
    return out


def _executed_rows(acts: dict, refused) -> dict:
    """`read`'s `"executed"` value: the acts of `acts` NOT in `refused`, in the same order, each
    `{"actor", "season", "cross", "depth"}` with `cross` cut to antecedents also not in `refused` and
    `depth` recomputed along those edges by the same `_depths`. A refused act is not bridged over: an
    executed act whose only antecedent was refused stands at depth 1, whatever lay behind the refused
    act. No `cls`: with the cut `cross`, "own"/"world" would be guesses this reading cannot make."""
    rows = {aid: {"actor": r["actor"], "season": r["season"],
                  "cross": [b for b in r["cross"] if b not in refused]}
            for aid, r in acts.items() if aid not in refused}
    depth = _depths(rows)
    for aid, row in rows.items():
        row["depth"] = depth[aid]
    return rows


def summarise(acts) -> dict:
    """One reading over an iterable of act rows from `read`."""
    rows = list(acts)
    cls = Counter(r["cls"] for r in rows)
    dep = Counter(r["depth"] for r in rows)
    n = len(rows)
    return {"acts": n, "classes": {k: cls.get(k, 0) for k in CLASSES},
            "cross_share": (cls.get("cross", 0) / n) if n else 0.0,
            "depth": dict(sorted(dep.items())), "max_depth": max(dep, default=0)}


def per_season(acts, seasons: int) -> list:
    """`[(season_reading, cumulative_reading)]` for seasons `0..seasons-1`, over an iterable of act
    rows from `read`."""
    rows = list(acts)
    return [(summarise(r for r in rows if r["season"] == s),
             summarise(r for r in rows if r["season"] <= s)) for s in range(seasons)]


# ---------------------------------------------------------------------------------------------
# THE EXECUTED READING (CR-15). Beside the one above, never instead of it.
# ---------------------------------------------------------------------------------------------

def executed_items(acts: dict, executed: dict, refused, graded) -> list:
    """`[(default_row, executed_row_or_None, is_refused, is_graded_loss)]` per act of `read`'s `"acts"`,
    `executed` its `"executed"`. A plain list, so a season's slice or several seeds' rows pool by
    concatenation (act ids need not be unique across seeds)."""
    return [(r, executed.get(aid), aid in refused, aid in graded) for aid, r in acts.items()]


def executed_summary(items) -> dict:
    """The executed reading's own small summary over `executed_items`' tuples (NOT the four-class
    `summarise`): `acts` read; `executed` of them and, of those, `with_cross` having an executed cross
    antecedent and their `share`; `depth` the distribution along executed edges and `max_depth`;
    `refused`, `refused_deep` those at DEFAULT depth 2 or more, `graded` the graded losses among the
    refused; and, from the default reading, `deep` acts at cross-person depth 2 or more, `cross` acts
    classed cross and their `cross_share` (as `summarise` reads it)."""
    rows = list(items)
    ex = [e for _r, e, _ref, _g in rows if e is not None]
    dep = Counter(e["depth"] for e in ex)
    with_cross = sum(1 for e in ex if e["cross"])
    cross = sum(1 for r, _e, _ref, _g in rows if r["cls"] == "cross")
    return {"acts": len(rows), "executed": len(ex), "with_cross": with_cross,
            "share": (with_cross / len(ex)) if ex else 0.0,
            "depth": dict(sorted(dep.items())), "max_depth": max(dep, default=0),
            "refused": sum(1 for _r, _e, ref, _g in rows if ref),
            "refused_deep": sum(1 for r, _e, ref, _g in rows if ref and r["depth"] >= 2),
            "graded": sum(1 for _r, _e, ref, g in rows if ref and g),
            "deep": sum(1 for r, *_ in rows if r["depth"] >= 2), "cross": cross,
            "cross_share": (cross / len(rows)) if rows else 0.0}


def executed_per_season(items, seasons: int) -> list:
    """`[(season_reading, cumulative_reading)]` for seasons `0..seasons-1`, the executed counterpart
    of `per_season`, over `executed_items`' tuples."""
    rows = list(items)
    return [(executed_summary(i for i in rows if i[0]["season"] == s),
             executed_summary(i for i in rows if i[0]["season"] <= s)) for s in range(seasons)]


# ---------------------------------------------------------------------------------------------
# THE NULL SCENES READING (IS-A-07, A-81). Report-only; beside the reading above, never instead of it.
# ---------------------------------------------------------------------------------------------

#: The `(kind, field)` cell a claim deposit writes (`write_matrix.yaml`), and the one write the count
#: restricts to a holder who matters to the act.
CLAIM_CELL = ("Person", "claim_ledger")

#: The outcome classes of `null_scenes`, in print order. An act none of whose row's kinds is in the log
#: (`attempts` gives it neither `made` nor `refused`) is classed `neither` and counted, not dropped.
NULL_CLASSES = ("made", "refused", "graded_loss", "neither")


def _seat_holders(w, subject: str) -> frozenset:
    """Who an act's `subject` stands for: the person himself, or the live holders of the office it names
    (`corpus_run.seats`' inverse); nobody for anything else."""
    if subject in w.persons:
        return frozenset({subject})
    if subject in w.offices:
        return frozenset(pid for pid, oids in seats(w).items() if subject in oids)
    return frozenset()


def _named_by_act(w, records) -> dict:
    """`{act id: [the Events naming it in `causes[]`, then the claim deposits those Events caused]}` over `w.log`: an act's Events as `null_scenes`'s docstring defines them. `records` is the caller's `_Records(w)`."""
    named: dict = defaultdict(list)    # act id -> the Events naming it in `causes[]`
    by_event: dict = defaultdict(set)  # Event id -> the ids of the acts naming it
    events = list(w.log)
    for e in events:
        for c in e.causes:
            if w.acts.get(c) is not None:
                named[c].append(e)
                by_event[e.id].add(c)
    for e in events:
        if any(isinstance(r, Receipt) and (records.of(r, e)[0] == CLAIM_CELL) for r in e.changes):
            for c in e.causes:
                for aid in by_event.get(c, ()):
                    if aid not in by_event.get(e.id, ()):
                        named[aid].append(e)
    return named


def _durable(w, a, named: dict, records) -> Any:
    """Each durable write of act `a` as `(kind, subject)`, in `_named_by_act`'s order (the Events naming the act, in log order, then the claim deposits they caused), as a generator: the Receipts of its Events (`_named_by_act`) that `null_scenes`'s docstring counts. `kind` is the record
    kind of the cell the Receipt wrote (`_Records.of`'s first member); `subject` is the Receipt's. The ONE predicate: `null_scenes` asks whether it yields anything, `durable_writes` lists it."""
    mine = {a.actor} | _seat_holders(w, subject_of(a))
    for e in named.get(a.id, ()):
        for r in e.changes:
            if not isinstance(r, Receipt) or (e.kind == TENURE_CLOSED and r.subject in w.offices):
                continue
            pair, owner = records.of(r, e)
            row = MATRIX.get(pair)
            if row is None or not (Step.RESOLVE in row.steps or Step.WITNESS in row.steps):
                continue
            if pair == CLAIM_CELL and owner not in mine:
                continue
            yield pair[0], r.subject


def durable_writes(w, acts) -> dict:
    """`{act id: ("kind:subject", ...)}` for each act of `acts` (Act objects): what the act left, by `null_scenes`'s definition of a durable write (`_durable`, the one predicate), each pair once, in `_named_by_act`'s order (the Events naming the act in log order, then the deposits they caused).
    An act that left nothing maps to `()`: it is a null scene. A sighting in a bystander's ledger alone is no pair. Reads only."""
    records = _Records(w)
    named = _named_by_act(w, records)
    return {a.id: tuple(dict.fromkeys(f"{k}:{s}" for k, s in _durable(w, a, named, records))) for a in acts}


def null_scenes(w, n: int, scope=None, rows=None, graded=None) -> dict:
    """`{"total": int, "null": Counter((verb, cls))}` over `corpus_run.attempts(w, n)`, the one owner of
    made and refused: how many acts there are, and which of them left no durable write.

    A *durable write* is a Receipt on a `write_matrix.yaml` cell whose `steps` include `RES` or `WIT`,
    other than the scene budget's own cell; a claim deposited in the actor's or a counterparty's ledger
    counts; a sighting in a bystander's ledger alone does not (the act must matter to someone in it).
    `[ASSUMPTION; medium; Jordan to correct; revert: any claim counts]`. A-62: the budget is a Query and
    writes no cell, so nothing is excluded for it; if a later build makes the debit a write, that cell is
    excluded by name here. A *null scene* is an act none of whose Events carries a durable write.

    An act's Events are those that name it in `causes[]` and, for a claim deposit, those caused by one of
    them (`loop/witness.py` gives a deposit the witnessed Event as its cause, not the act). A Receipt is
    read as the cell it wrote by `corpus_run._Records.of`, the one reader of that, and a seat Receipt on a
    `tenure.closed` Event is skipped as `arc.read_arcs` skips it. The deposit's holder is read off the
    ledgers as the world ends, so a claim evicted from its ledger has no holder and does not count.
    The counterparty is `subject_of(act)` when it is a person, or the live holder of the office it names.

    `cls` is `graded_loss` where `corpus_run.graded_losses` has the act, else `refused` where the act has
    a refusal kind in the log (so a `march` that both declared and was refused is `refused`), else `made`,
    else `neither`.

    `scope`, `None` by default, is a predicate over an attempt of `attempts` (`(act, made, refused)`) that
    narrows WHICH acts are counted and changes nothing in what counts as a write [ASSUMPTION: the scope is
    an argument of this function, not a filter each caller writes -- basis: one owner of the count,
    CLAUDE.md §8; it adds no rule]. `rows` and `graded`, `None` by default, are `attempts(w, n)` and the ids
    of `graded_losses(w, n)` where a caller already holds them (`null_by_season` asks once per season over the
    same world); with `None` each is read here. Reads only."""
    records = _Records(w)
    named = _named_by_act(w, records)
    rows = attempts(w, n) if rows is None else rows
    graded = frozenset(a.id for a in graded_losses(w, n)) if graded is None else graded
    total, null = 0, Counter()
    for attempt in rows:
        a, made, refused = attempt
        if scope is not None and not scope(attempt):
            continue
        total += 1
        if next(_durable(w, a, named, records), None) is None:
            null[(a.verb, "graded_loss" if a.id in graded else "refused" if refused
                  else "made" if made else "neither")] += 1
    return {"total": total, "null": null}


def pool_null(readings) -> dict:
    """`null_scenes`' return summed over `readings`, an iterable of such returns (one per seed)."""
    out = {"total": 0, "null": Counter()}
    for r in readings:
        out["total"] += r["total"]
        out["null"].update(r["null"])
    return out


def null_line(r: dict) -> str:
    """`null_scenes total=<n> null=<n> | <verb/cls=n, ...>`, the largest count first, one owner of the
    line `--null-scenes` prints and `aperture`'s NULL SCENES block ends on."""
    parts = ", ".join(f"{v}/{c}={k}" for (v, c), k in sorted(r["null"].items(),
                                                           key=lambda kv: (-kv[1], kv[0])))
    return f"null_scenes total={r['total']} null={sum(r['null'].values())} | {parts or 'none'}"


def null_by_season(seed: int, seasons: int, cap=None) -> tuple:
    """`([season reading, ...], whole-run reading)` of `null_scenes` over one seeded realm run `seasons`
    seasons under the shipped arm. A season's reading is `null_scenes` with the `scope` of the acts the
    act store took in that season (the store is append-only, so the lengths at each season's end cut it)."""
    ends: list = []
    w, _d, _bounds = drive(seed, seasons, "off", cap, on_season=lambda w_, _s, _n: ends.append(len(w_.acts)))
    store, per, lo = tuple(w.acts), [], 0
    rows = attempts(w, seasons)
    graded = frozenset(a.id for a in graded_losses(w, seasons))
    for hi in ends:
        ids = frozenset(a.id for a in store[lo:hi])
        per.append(null_scenes(w, seasons, scope=lambda attempt, ids=ids: attempt[0].id in ids,
                               rows=rows, graded=graded))
        lo = hi
    return per, null_scenes(w, seasons, rows=rows, graded=graded)


def _spread(values) -> dict:
    vals = list(values)
    n = len(vals)
    return {"pairs": n, "mean": (sum(vals) / n) if n else 0.0,
            "min": min(vals, default=0), "max": max(vals, default=0), "distinct": len(set(vals))}


def estimates(w) -> dict:
    """`{"legitimacy": spread, "stability": spread}` over every (person, live seat-holder) and every
    (person, office rung) pair of `w` as it stands -- an office rung being any rung an Office sits on,
    vacant offices' included (`w.offices`, whether or not anyone holds the seat) -- each value one
    person's own estimate. Reads only."""
    window = w.fixtures.get("estimate_window_seasons")
    shift, hold, mass = w.fixtures.get("scar_weight_shift"), w.fixtures.get("scar_hold"), w.fixtures.get("scar_primary_mass")
    holders = sorted(seats(w))
    rungs = sorted({o.rung for o in w.offices.values() if o.rung is not None})
    people = [w.persons[pid] for pid in sorted(w.persons)]
    return {"legitimacy": _spread(legitimacy(p, h, window, shift, hold, mass) for p in people for h in holders),
            "stability": _spread(stability(p, r, window) for p in people for r in rungs)}


# ---------------------------------------------------------------------------------------------
# THE OVERLAPS BLOCK (`--overlaps`; B38.02 opens it with class G5, B36.13 adds the rest). Report-only.
# ---------------------------------------------------------------------------------------------

def told_snapshot(w) -> dict:
    """`{claim id: (hearer, last teller or None, confidence, sign or None, both_convinced, told)}` for every claim in a ledger as
    the world stands now. `told` is whether the claim came by a telling (`Claim.source == "told_by"`); its last teller is
    `claim.chain[-1]`, `None` where a told deposit names no speaking actor (the channel has none: `Claim.chain` is `()`), and
    `sign` is `world_q.commensurate(hearer, last teller)` where there is one. `both_convinced`: the hearer and the teller each
    hold an affiliation (`world_q._held`, so the reading follows `Fixtures held_reading`). Taken in `on_season`, so it is the
    END-OF-SEASON state: a claim a ledger evicts later is still read, one evicted within its own season is not. Reads only."""
    out = {}
    held = {pid: bool(_held(w, pid)) for pid in w.persons}               # once per person, not per claim
    for p in w.persons.values():
        for c in p.ledger:
            told = c.source == "told_by"
            teller = c.chain[-1] if c.chain else None
            out[c.id] = (p.id, teller, c.confidence, commensurate(w, p.id, teller) if told and teller is not None else None,
                         held[p.id] and held.get(teller, False), told)
    return out


#: The classes whose reader a later proposal lands, each as `(module under engine/season, symbol)`: the class reads only once its symbol imports
#: (`reader_landed`), never because a count came out zero. G5's reader (`world_q.commensurate`) and G6's emitter (`conviction.moved`) are in the tree.
READERS = {"G1": ("queries.person_q", "dues_unmet"),            # 20_NARRATIVE_B
           "G2": ("queries.world_q", "own_side"),               # 20_NARRATIVE_D
           "G3": ("queries.person_q", "believed_holder"),       # 20_NARRATIVE_C
           "G4": ("queries.person_q", "believed_holder")}       # 20_NARRATIVE_C

#: The verbs the occasion line reads (the strife verbs).
STRIFE_VERBS = ("march", "challenge", "seize", "raze", "arrest", "petition", "oblige", "release")


#: What a class prints once its reader has landed and its count has not been built here: neither `n/a (no reader)` nor a zero. Its proposal (B38) replaces this with a count.
#: [ASSUMPTION; medium; Jordan to correct: a marker, not a raise, so that a reader landing on `main` cannot break `--overlaps`; revert: raise `NotImplementedError` here.]
COUNT_NOT_BUILT = "reader landed; count not built"


def reader_landed(cls: str) -> bool:
    """Whether class `cls`'s reader symbol (`READERS`) imports. An absent reading is not a zero: a class whose symbol does not import prints `n/a (no reader)`."""
    import importlib
    mod, sym = READERS[cls]
    return hasattr(importlib.import_module(f"..{mod}", __package__), sym)


def reign(w) -> tuple:
    """`(year, season of the year, believed holder of the realm's head seat)` at the end of the season the world has just closed: the date is
    `w.tick - 1` (the driver advances the tick at the end of a season) over `rosters.yaml: seasons_of_year`, the holder is read BY PLURALITY OF
    LEDGERS -- each person votes for the holder his own ledger names newest (`person_q.holders_named`), ties by id -- and no world truth is read; `None` where no
    ledger names one. The head seat is the sovereign faction's (`person_q.SOVEREIGN_FACTION`, `rosters.HEAD_SEAT`). Reads only."""
    t, seat = w.tick - 1, HEAD_SEAT.get(SOVEREIGN_FACTION)
    votes = Counter(named[0] for p in w.persons.values() if (named := holders_named(p.ledger, seat)))
    top = max(votes.values(), default=0)
    return (t // len(SEASONS_OF_YEAR), SEASONS_OF_YEAR[t % len(SEASONS_OF_YEAR)],
            min((h for h, n in votes.items() if n == top), default=None))


def _occasion_key(w, d, a) -> tuple:
    """`(question source, claim predicate)` of act `a`'s occasion: for a `claim_landed` question the predicate of the claim in the actor's own ledger (`?` where
    it has since been evicted), for a `need` question the predicate of its Proposition, `-` otherwise; `("none", "-")` for an act with no question."""
    occ = _occasion_row(d, a)
    if occ is None:
        return ("none", "-")
    if occ["source"] == "claim_landed":
        c = next((c for c in w.persons[a.actor].ledger if c.id == occ["about"]), None) if a.actor in w.persons else None
        return (occ["source"], "?" if c is None else c.predicate)
    prop = w.propositions.get(occ["about"]) if occ["source"] == "need" else None
    return (occ["source"], "-" if prop is None else prop.predicate)


def overlaps(w, d, bounds: list, snaps: list, reigns: list = None) -> dict:
    """THE OVERLAPS BLOCK over one played world: `{"G1".."G6", "closes", ...}`, each class counted over EXECUTED acts
    (`corpus_run.attempts`, the one owner of made and refused). `snaps[s]` is `told_snapshot(w)` taken at the end of season `s`; `reigns[s]` is `reign(w)` at
    the same point (the reign line prints nothing without it).

    A class whose reader has not landed (`READERS`, `reader_landed`) is `None` and prints `n/a (no reader)`; a class whose reader HAS landed prints `COUNT_NOT_BUILT` until
    its count is built with that proposal (B38), so a landed reader cannot read as an absent one or as a zero.
    G1, A DUE UNMET, ANSWERED: an act by `p` whose subject is `x`, within two seasons of a snapshot in which `dues_unmet(p, x) > 0` (`20_NARRATIVE_B`).
    G2, A STAND AGAINST HIS OWN SIDE: an `argue`, `release` or `commit` by `p` whose subject is his own faction's creed (or, for `commit`, another
    faction's) while `opinion_of(w, p, own) < 0` in the last snapshot (`20_NARRATIVE_D`).
    G3, A NEW HOLDER MEETS AN OLD OATH: an act by `p` on a seat he is sworn to, within two seasons of his `believed_holder` of it changing (`20_NARRATIVE_C`).
    G4, AN ENEMY WITH A PLACE: a contested act (the row declares `contests:`) by `p` on a seat or rung whose `believed_holder` he regards below 0 (`20_NARRATIVE_C`).

    G5, ACROSS A FAULT LINE: an executed act whose occasion is a told claim (`claim_landed`, `q.about` a claim id), split by
    `commensurate(hearer, last teller)` as the end-of-season snapshot of the act's own season has it: -1 (an incompatible
    pair), 0, +1. Per sign: the acts, and the mean confidence of the told claims behind them; `convinced`, the acts whose
    hearer and teller both hold an affiliation, per sign (the subset `20_NARRATIVE_A`'s clauses read). The acts the signs do
    NOT count are named apart, so a zero is never a silence: `not_told` (the claim came by sight, by inference or firsthand),
    `no_teller` (told, but the deposit names no speaking actor), `gone` (the claim is in no ledger at the end of the act's
    season: evicted, or its hearer died). `commensurate` returns 0 for two persons of whom either holds nothing, so 0 is
    populated at `any` as well. Its reader is `person_q.stands_for` through `world_q.commensurate` (`Fixtures held_reading`).
    [ASSUMPTION; medium; Jordan to correct: the last teller is `claim.chain[-1]`.]

    G6, A CONVICTION BROKEN AND SEEN: a `conviction.moved` Event (`16_PESSIMIST_CHAR_A`, the one emitter) caused by an executed act, with at least one deposit
    in a ledger other than the moved person's: a claim `(that person, conviction.moved)` at the Event's tick. `moved`, the Events; `seen`, those with a deposit.
    Read off the ledgers as the world ends, so a deposit since evicted is missed (an undercount). At `crisis_arm: rule`, the shipped arm, the Event is never emitted and
    both are 0.
    CLOSES: closing Events by act and by clock, summed over `corpus_run.closes` (called, not restated); not restricted to executed acts, a clock's closes being no act's.

    THE THREE LINES. `strife`: for each of `STRIFE_VERBS`, the five commonest `(question source, claim predicate)` of the verb's acts formed (the act store) and
    executed (`_occasion_key`). `world`: by `(world kind, verb)`, the executed acts one of whose Events names in `causes` an Event no act emitted (a world Event), each
    act once per kind. `reign`: `reigns`, per season, `(year, season of the year, believed holder by plurality of ledgers)`."""
    rows = read(w.log, d.act_of, bounds)["acts"]
    seen_acts = attempts(w, len(bounds))
    done = {a.id for a, made, refused in seen_acts if made and not refused}
    out = {}
    for cls in READERS:
        out[cls] = COUNT_NOT_BUILT if reader_landed(cls) else None
    g5 = {sign: {"acts": 0, "confidence": 0, "convinced": 0} for sign in (-1, 0, 1)}
    apart = {"not_told": 0, "no_teller": 0, "gone": 0}
    first: dict = {}                                         # {class label: the first executed act id counted under it}
    for aid in sorted(done):
        a = w.acts.get(aid)
        occ = _occasion_row(d, a) if a is not None else None
        if occ is None or occ["source"] != "claim_landed" or aid not in rows:
            continue
        hit = snaps[rows[aid]["season"]].get(occ["about"])
        if hit is None:
            apart["gone"] += 1
            continue
        _hearer, teller, confidence, sign, both, told = hit
        if not told:
            apart["not_told"] += 1
        elif teller is None:
            apart["no_teller"] += 1
        else:
            g5[sign]["acts"] += 1
            first.setdefault(f"G5 {sign:+d}", aid)
            g5[sign]["confidence"] += confidence
            g5[sign]["convinced"] += both
    out["G5"] = {"signs": g5, **apart}
    moved = seen = 0
    for e in w.log:
        if e.kind != CONVICTION_MOVED or not any(c in done for c in e.causes):
            continue
        moved += 1
        first.setdefault("G6", next(c for c in e.causes if c in done))
        who = {getattr(r, "subject", None) for r in e.changes}
        seen += any(c.predicate == CONVICTION_MOVED and c.subject in who and c.when == e.emitted_at
                    for p in w.persons.values() if p.id not in who for c in p.ledger)
    out["G6"] = {"moved": moved, "seen": seen}
    cl = closes(w, bounds)
    out["closes"] = {"by_act": sum(sum(c["by_act"].values()) for c in cl), "by_clock": sum(sum(c["by_clock"].values()) for c in cl)}
    formed, executed = ({v: Counter() for v in STRIFE_VERBS} for _ in range(2))
    for a, _made, _refused in seen_acts:
        if a.verb in STRIFE_VERBS:
            key = _occasion_key(w, d, a)
            formed[a.verb][key] += 1
            if a.id in done:
                executed[a.verb][key] += 1
    out["strife"] = {v: {"formed": formed[v].most_common(5), "executed": executed[v].most_common(5)} for v in STRIFE_VERBS}
    kind_of = {e.id: e.kind for e in w.log if e.id not in d.act_of}
    elicited: dict = {}
    for e in w.log:
        a = d.act_of.get(e.id)
        if a is not None and a.id in done:
            elicited.setdefault(a.id, (a.verb, set()))[1].update(kind_of[c] for c in e.causes if c in kind_of)
    out["world"] = Counter((kind, verb) for verb, kinds in elicited.values() for kind in kinds)
    out["reign"] = list(reigns or ())
    out["instances"] = {label: _act_text(w, d, rows, [aid]) for label, aid in sorted(first.items()) if aid in rows}
    return out


def overlap_lines(res: dict) -> list:
    """`overlaps`' return as printed rows: one per class, `n/a (no reader)` for a class with none, then the three lines."""
    out = []
    for cls in ("G1", "G2", "G3", "G4"):
        out.append(f"  {cls}: " + ("n/a (no reader)" if res[cls] is None else str(res[cls])))
    r = res["G5"]
    parts = [f"{sign:+d}: {v['acts']} (mean confidence {v['confidence'] / v['acts']:.1f}, both convinced {v['convinced']})"
             if v["acts"] else f"{sign:+d}: 0" for sign, v in r["signs"].items()]
    out.append("  G5 across a fault line (executed acts whose occasion is a told claim, by commensurate(hearer, last teller)): "
               + " | ".join(parts) + f" | not counted: not told {r['not_told']}, told with no teller {r['no_teller']}, "
               f"claim gone {r['gone']}")
    out.append(f"  G6 a conviction broken and seen: conviction.moved Events of executed acts {res['G6']['moved']}, deposited in another's ledger {res['G6']['seen']}")
    for label, text in res.get("instances", {}).items():
        out.append(f"  instance {label} (the first executed act counted):")
        out.extend(f"    {l}" for l in text.splitlines())
    out.append(f"  closes: by act {res['closes']['by_act']}, by clock {res['closes']['by_clock']}")
    for v, r in res["strife"].items():
        fmt = lambda rows: ", ".join(f"{src}/{pred}={n}" for (src, pred), n in rows) or "none"
        out.append(f"  occasion of {v}: formed [{fmt(r['formed'])}] | executed [{fmt(r['executed'])}]")
    out.append("  world Event -> executed act (world kind, verb): " + (", ".join(f"{k}->{v}={n}" for (k, v), n in sorted(res["world"].items())) or "none"))
    if res["reign"]:
        out.append("  the reign (year, season of the year, believed holder of the realm's head seat by plurality of ledgers): "
                   + " | ".join(f"{y}, {sn}, {h}" for y, sn, h in res["reign"]))
    return out


# ---------------------------------------------------------------------------------------------
# THE SITUATIONS BLOCK (`--situations`; B36.05). Report-only: a reading, no bar and no threshold.
# ---------------------------------------------------------------------------------------------

#: The four kinds of open situation, each read off one existing World-first stamper (`situations`).
SITUATION_KINDS = ("seat", "matter", "custody", "war")


def _named_offices(w, prop) -> set:
    """The Offices a Proposition names: its `subject` or `value`, and the Offices of its `scope` (a `seat_holders` goal's seats)."""
    scope = prop.scope if isinstance(prop.scope, (tuple, list, set, frozenset)) else (prop.scope,)
    return {x for x in (prop.subject, prop.value, *scope) if isinstance(x, str) and x in w.offices}


def situations(w) -> dict:
    """At a season boundary: `{kind: frozenset(referent)}` for the four `SITUATION_KINDS`, each a referent stamped for two or more
    persons by its one World-first stamper (or, for `war`, a pair `at_war` admits among persons present at one rung). Composes on
    `world_q`'s stampers; reads only; calls no `new_draw`.

    `seat`: an Office id that `world_q.vacancies` stamps for a person, or that a person's `world_q.ambitions` Proposition names
    (`_named_offices`). `matter`: a rung id `world_q.matters_awaiting` stamps (the tier where an undated matter waits). `custody`: a
    person id `world_q.detainees_held` stamps (a man held under a seat). `war`: a sorted pair of faction ids `world_q.at_war` admits,
    both of which have a member (`world_q.own_factions`) at one rung together. A kind with no stamper is not invented: where nobody is
    stamped (nearly every realm for `custody`, and for `war` until a seated muster-holder declares one) the kind reads empty."""
    stamped = {k: Counter() for k in ("seat", "matter", "custody")}
    for pid in sorted(w.persons):
        p = w.persons[pid]
        stamped["seat"].update(set(world_q.vacancies(w, p))
                               | {o for prop_id in world_q.ambitions(w, p) for o in _named_offices(w, w.propositions[prop_id])})
        stamped["matter"].update(set(world_q.matters_awaiting(w, p)))
        stamped["custody"].update(set(world_q.detainees_held(w, p)))
    out = {k: frozenset(r for r, n in c.items() if n >= 2) for k, c in stamped.items()}
    homes = world_q.home_of(w)
    at_rung: dict = {}
    for pid in sorted(w.persons):
        rung = world_q.place_of(w, pid, homes)
        if rung is not None:
            at_rung.setdefault(rung, set()).update(world_q.own_factions(w, w.persons[pid]))
    pairs = {(a, b) for here in at_rung.values() for a in here for b in here if a < b}
    out["war"] = frozenset(pair for pair in pairs if world_q.at_war(w, *pair))
    return out


def situation_reading(w, bounds: list, taken: list, executed: dict) -> list:
    """One dict per season of the situations block: `open` (`{kind: n}` of `situations` as that season ended), `opened` and `gone` (the
    (kind, referent)s open now and not before, and before and not now; the first season's `opened` is everything open at its end, since
    nothing is read before it), `motion` (the season's `condition.worn` Events that carry a Receipt, which the gate mints only for a
    subject whose before and after differ, `aperture._carries_a_receipt`'s reading) and `crossings` (`condition.band_crossed` Events),
    `idle` and `persons` (the persons at the season's end with no executed act in it, `executed`'s `actor` and `season`), and `idle_two`
    (those idle this season and the one before, `None` in the first). `taken[s]` is `(situations(w), sorted(w.persons))` taken in
    `on_season` after season `s`. Reads only."""
    log = list(w.log)
    out, before, idle_before = [], set(), None
    for s, (sit, persons) in enumerate(taken):
        events = log[bounds[s]:bounds[s + 1] if s + 1 < len(bounds) else len(log)]
        now = {(k, r) for k, rs in sit.items() for r in rs}
        acted = {r["actor"] for r in executed.values() if r["season"] == s}
        idle = {pid for pid in persons if pid not in acted}
        out.append({"open": {k: len(sit[k]) for k in SITUATION_KINDS}, "opened": len(now - before), "gone": len(before - now),
                    "motion": sum(1 for e in events if e.kind == "condition.worn" and any(isinstance(c, Receipt) for c in e.changes)),
                    "crossings": sum(1 for e in events if e.kind == "condition.band_crossed"),
                    "idle": len(idle), "persons": len(persons),
                    "idle_two": None if idle_before is None else len(idle & idle_before)})
        before, idle_before = now, idle
    return out


def _fmt_situations(r: dict) -> list:
    """`situation_reading`'s season row as its printed lines: `open=<n by kind> opened=<n> gone=<n>`, `motion=<n> crossings=<n>` and
    `idle=<n> of <persons> idle_two=<n or n/a>`."""
    return ["open=" + ",".join(f"{k}:{n}" for k, n in r["open"].items()) + f" opened={r['opened']} gone={r['gone']}",
            f"motion={r['motion']} crossings={r['crossings']}",
            f"idle={r['idle']} of {r['persons']} idle_two={'n/a' if r['idle_two'] is None else r['idle_two']}"]


def turns(w, act_of: dict) -> dict:
    """B36.11, THE TURN (an ending one person brings on what another began): `{"by_subject", "by_another", "by_clock", "deaths_by_act"}` over every
    non-`contain` Tenure the world holds closed. Its closing Event is the last Event naming it that `corpus_run.closed_by` reads as an ending, the
    one owner `corpus_run.closes` aggregates, so a clock's closes (`term`, `threshold`) are `by_clock` as `closes` counts them and an act's are
    split here: `deaths_by_act` when the closing act also emitted a `person.died` for the Tenure's subject or its object (a death is
    no revocation; but the dead man's own Tenures leave the store with him (`state/world.py`) and are counted under no key, so in a run only a Tenure whose OBJECT died reaches this key); `by_subject` when that act's actor is the Tenure's own subject; `by_another` otherwise. The OPENING act is not read:
    a Tenure is owned by its subject (S15.1), so "another" is any actor but him, whoever opened it. A Tenure closed at no Event of the
    log (planted `until`) is in no key. Reads the Tenure store, the log and `act_of`; grades nothing and stores nothing."""
    ended = {t.id: t for t in w.tenures if t.kind != "contain" and t.until is not None}
    by = closed_by(w)
    closing = {}
    killed: dict = {}
    for ev in w.log:
        if ev.kind == PERSON_DIED and ev.id in act_of:
            killed.setdefault(act_of[ev.id].id, set()).update(r.subject for r in ev.changes if isinstance(r, Receipt))
        if ev.id in by:
            for r in ev.changes:
                if isinstance(r, Receipt) and r.subject in ended:
                    closing[r.subject] = ev
    out = dict.fromkeys(("by_subject", "by_another", "by_clock", "deaths_by_act"), 0)
    for tid, ev in closing.items():
        t = ended[tid]
        if by[ev.id] != "act":
            out["by_clock"] += 1
        elif {t.subject, t.object} & killed.get(act_of[ev.id].id, set()):
            out["deaths_by_act"] += 1
        elif act_of[ev.id].actor == t.subject:
            out["by_subject"] += 1
        else:
            out["by_another"] += 1
    return out


def _fmt_turns(t: dict) -> str:
    """`turns by_subject=<n> by_another=<n> by_clock=<n> deaths_by_act=<n>` (B36.11): the per-seed line's reading of `turns`."""
    return "turns " + " ".join(f"{k}={n}" for k, n in t.items())


# ---------------------------------------------------------------------------------------------
# THE STORY COUNT (B36.14). Report-only: a reading over the log, no bar, no carrier (`ED-IN-0225`).
# ---------------------------------------------------------------------------------------------

class Beat(NamedTuple):
    kinds: tuple          # Event kinds, any of; `()` is any kind of an EXECUTED act's Event (a refusal kind of its row and the fold's own kinds do not match)
    role: str = "any"     # "any" | "other" (actor differs from the opening's) | "same" | "counterparty"
                          # (the Event's subject is the opening's actor) | "world" (no act emitted it)
    bands: tuple = ()     # degrees admitted; () is any


class Shape(NamedTuple):
    id: str               # "S-32"
    name: str
    opening: Beat
    turn: Optional[Beat]  # None where the table has no turn ("-"): the close then answers the opening
    close: Beat
    cost: tuple           # matrix fields a party must lose on: ("Person.body", "Rung.stores", ...); () = none asked
    window: int           # seasons from opening to close
    variant: str          # what the close is read by: "kind" | "band" | "kind+band" | "party"


class Instance(NamedTuple):
    season: int           # the season of the close
    opening: str          # Event ids
    turn: Optional[str]
    close: str
    parties: tuple        # the persons the three beats name (sorted)
    variant: object       # the close read as the shape's `variant` says
    cost: str             # "" where the shape asks none; "held" (a receipt with a `delta` on a named field fell on a party); "unread" (no receipt in the log carries a `delta` on a named field, so the cost cannot be read and the instance is counted without it)


#: The seasons in a year (`rosters.yaml: seasons_of_year`). The first table gives no `window` column, so every row's window is a year [ASSUMPTION; medium; Jordan to correct;
#: revert: a per-row integer in `SHAPES`].
YEAR = len(SEASONS_OF_YEAR)


def _emitted_by(*verbs) -> tuple:
    """The kinds the named verb rows emit on success, read off `VERB_TABLE` (never a hand list)."""
    return tuple(dict.fromkeys(k for v in verbs for k in VERB_TABLE[v].emits))


#: THE FIRST TABLE, copied row for row from `23_STORY_D` "Exact edits" 2: the control set, and one shape per family. DATA, as `ARMS` is; an instrument's reading table, not a fact
#: the game reads. A kind the table names that `EVENT_KINDS` does not hold makes its row read `n/a (no emitter)` (`stories`): `dearth.observed` (a dearth Observation is no Event
#: kind) and `failure.shortfall` (`23_STORY_A`'s Failure Event with `shortfall_step` 3). CONDITIONS THE TABLE STATES THAT NO BEAT FIELD CARRIES ARE NOT READ (the link and the
#: roles stand in for them): S-32's `body.changed` on a cohort under the same rung and "rising"; S-04's "on a seat"; S-02's holder not present and `told_by` of length 1 or more;
#: C-c's "naming the store"; S-33's believed holder; S-68's staked row and `shortfall_step`. [ASSUMPTION; medium; Jordan to correct: each reads wider than its row]
SHAPES = (
    Shape("C-a", "the petition that lapses (control)", Beat(("petition.filed",)), Beat(("docket.formed",)),
          Beat(("matter.lapsed",), "world"), (), YEAR, "kind"),
    Shape("C-b", "the march that meets nobody (control)", Beat(("march.declared",)), None,
          Beat(("field.unopposed", "field.lost")), (), YEAR, "kind"),
    Shape("C-c", "a stale store corrected (control)", Beat(("transfer.refused",)), None,
          Beat(("claim.deposited",), "counterparty"), (), YEAR, "kind"),
    Shape("S-32", "a famine", Beat(("yield.taken",), "world"), Beat(("stores.changed", "residence.changed"), "other"),
          Beat(("weight.changed", "body.changed")), ("Person.body", "Person.weight"), YEAR, "kind+band"),
    Shape("S-04", "a contested succession", Beat(("tenure.closed",)), Beat(("succession.claimed", "succession.contested"), "other"),
          Beat(("tenure.opened",)), ("Tenure.until",), YEAR, "party"),
    Shape("S-02", "a death reported", Beat(("person.died",)), Beat(("claim.deposited",)),
          Beat((), "other"), (), YEAR, "kind"),
    Shape("S-43/S-44", "a verdict, an acquittal", Beat(("petition.filed", "case.opened")), Beat(("matter.advanced", "matter.turned"), "other"),
          Beat(("matter.determined", "matter.dismissed")), ("Tenure.since",), YEAR, "kind+band"),
    Shape("S-27", "a duel", Beat(("challenge.issued",)), Beat(("accept.declared",), "counterparty"),
          Beat(("duel.yielded", "person.died")), ("Person.body",), YEAR, "kind+band"),
    Shape("S-33", "blame", Beat(("term.matured", "matter.lapsed", "dearth.observed")), None,
          Beat(_emitted_by("petition", "speak", "tell", "challenge", "release"), "same"), ("Person.stance",), YEAR, "kind"),
    Shape("S-68", "the disaster", Beat(()), None,
          Beat(("failure.shortfall",)), (), YEAR, "kind"),
    # B38.71, `30_WR_E` §3: THE CASCADE SHAPES, rows E-01 to E-06, E-08, E-12, E-13 (E-07, E-09, E-10, E-11 are `LISTED`). The same widenings as the first table: a condition no Beat field carries is not read
    # (E-01's "head seat", E-02's "a second", E-03's "both parties holding under the realm", E-04's "side R or O", E-05's "creed" and "realm-reach holder", E-08's "of it" and "a member"), so each reads wider than its row
    # [ASSUMPTION; medium; Jordan to correct; revert: a per-beat predicate on `Beat`]. E-03's opening is `war.declared`, the one Event a war's opening emits (`declare` emits no `commitment.made`, B38.59's own reading),
    # and E-04's close lacks the row's "an occupation" (no Event kind of it) and reads the army sent home as `army.discharged`. A kind a row names that `EVENT_KINDS` lacks makes it `n/a (no emitter)` as above.
    Shape("E-01", "a reign ends", Beat(("person.died", "tenure.closed")), None,
          Beat(("tenure.opened",), "other"), (), YEAR, "opening"),
    Shape("E-02", "a vacancy that is fought over", Beat(("tenure.closed",)), Beat(("succession.claimed",), "other"),
          Beat(("tenure.opened",)), (), YEAR, "party"),
    Shape("E-03", "a war inside the realm, with an end", Beat(("war.declared",)), Beat(("field.won", "field.lost", "rung.seized")),
          Beat(("commitment.ended", "covenant.offered")), (), YEAR, "turn"),
    Shape("E-04", "a conquest", Beat(("march.declared",)), Beat(("field.won",), "same"),
          Beat(("rung.seized", "army.discharged")), (), YEAR, "kind"),
    Shape("E-05", "a schism", Beat(("commitment.ended", "tenure.closed")), Beat(("commitment.ended", "tenure.closed"), "other"),
          Beat(("office.established", "commitment.made")), (), YEAR, "kind"),
    Shape("E-06", "a famine's end", Beat(("yield.taken",), "world"), Beat(("stores.changed", "residence.changed"), "other"),
          Beat(("dearth.observed",)), (), YEAR, "kind"),             # the era condition `dearth` closing has no Event kind: `dearth.observed`, as S-33's, so the row reads `n/a`
    Shape("E-08", "the side thins", Beat(("commitment.ended",)), Beat(("claim.deposited",)),
          Beat(("commitment.ended", "argument.won", "argument.lost", "argument.held"), "other"), (), YEAR, "kind"),
    # E-12 and E-13 are read by `SHAPE_READERS`: a chain of acts by their cells, a second means by the same man. Their Beats say what the row opens and closes on and are not what reads them.
    Shape("E-12", "a cascade", Beat(()), None, Beat(()), (), YEAR, "cells"),
    Shape("E-13", "another means", Beat((), "any", ("Failure",)), None, Beat((), "same"), (), 2, "means"),
)

#: The shapes `story_count` counts as STORIES: a famine, a succession, a verdict, a duel. The three controls stay in `SHAPES` as controls and are never counted as stories.
REALM_STORIES = ("S-32", "S-04", "S-43/S-44", "S-27")

#: What a shape prints in place of a count when a kind of its beats has no emitter.
NO_EMITTER = "n/a (no emitter)"

_DEPOSIT = "claim.deposited"


def beat_matches(beat: Beat, e, act_of: dict) -> bool:
    """Whether Event `e` is of `beat`'s kinds and bands (`Beat`'s own reading, the one `stories` and `beat_pred` share): a kind of `beat.kinds`, a degree of `beat.bands`, and, for `()` kinds,
    an Event of an EXECUTED act (not a refusal kind of its row, not the fold's own kinds). The role and the seat are the caller's."""
    if beat.kinds and e.kind not in beat.kinds or beat.bands and e.degree not in beat.bands:
        return False
    if not beat.kinds:
        a = act_of.get(e.id)
        row = VERB_TABLE.get(a.verb) if a is not None else None
        if a is None or e.kind in FOLD_KINDS.values() or (row is not None and e.kind in row.emits_on_refusal):
            return False
    return True


def unemitted(shape: Shape) -> tuple:
    """The kinds of `shape`'s beats that no verb row and no MATTER pass emits, sorted: those `data/verbs.py::EVENT_KINDS` (the roster derived from every emission column) does not hold.
    A shape with any is `n/a (no emitter)`: an absent emitter is not a zero."""
    return tuple(sorted({k for b in (shape.opening, shape.turn, shape.close) if b is not None for k in b.kinds if k not in EVENT_KINDS}))


#: E-13's six means and the verbs of each (`30_WR_E` §3, copied). An answering act whose verb is in none of them is no `another means` and is not counted. `cite` is a verb the table does not hold: it matches nothing.
MEANS = {"forum": ("petition", "carry"), "force": ("march", "challenge", "capture"), "paper": ("forge", "cite"), "flight": ("migrate", "release"),
         "ally": ("covenant", "commit", "oblige"), "claim": ("succeed", "establish")}

#: E-12's depth and cell floors: a consequence chain of at least this many acts, writing at least this many different cells of `arc.ARC_WORLD` (`30_WR_E` §3, copied).
CASCADE_DEPTH, CASCADE_CELLS = 4, 3


def _first_events(log, act_of: dict) -> dict:
    """`{act id: the id of the first Event of the log that act emitted}`."""
    out: dict = {}
    for e in log:
        a = act_of.get(e.id)
        if a is not None:
            out.setdefault(a.id, e.id)
    return out


def _read_cascades(w, act_of: dict, log: list, season_at: list, bounds: list, shape: Shape) -> list:
    """E-12 (`30_WR_E` §3): each end of a consequence chain (`chronicle.consequence_chains`' ends: `chain_ends` over `read`'s executed rows with every act that left no mark cut, `arc.consequence_kinds` the one owner of
    the mark) of `CASCADE_DEPTH` acts or more whose acts' Receipts write `CASCADE_CELLS` or more different cells of `arc.ARC_WORLD` on a record that is not the actor's. The chain is walked back from the end by
    the deepest cross antecedent each step (ties by act id); the variant is the cells in the order the chain wrote them, `Kind.field > ...`. Reads only; calls no draw."""
    from . import arc as ARC                      # lazy: `arc` imports this module
    made = ARC.consequence_kinds(w, act_of, log)
    cut = frozenset(a.id for a in act_of.values() if a.id not in made)
    rows = read(log, act_of, bounds, cut)["executed"]
    records = _Records(w)
    cells: dict = defaultdict(list)
    for e in log:
        a = act_of.get(e.id)
        if a is None or a.id not in made:
            continue
        for r in e.changes:
            if isinstance(r, Receipt) and not (e.kind == TENURE_CLOSED and r.subject in w.offices):
                pair, owner = records.of(r, e)
                if pair in ARC.ARC_WORLD and owner != a.actor and pair not in cells[a.id]:
                    cells[a.id].append(pair)
    first, who, pos = _first_events(log, act_of), {a.id: a.actor for a in act_of.values()}, {e.id: i for i, e in enumerate(log)}
    out = []
    for end in chain_ends(rows, CASCADE_DEPTH):
        chain, at = [end], end
        while rows[at]["cross"]:
            at = min((b for b in rows[at]["cross"] if b in rows), key=lambda b: (-rows[b]["depth"], b), default=None)
            if at is None:
                break
            chain.append(at)
        chain.reverse()
        wrote = list(dict.fromkeys(pair for aid in chain for pair in cells.get(aid, ())))
        if len(wrote) >= CASCADE_CELLS:
            out.append(Instance(season_at[pos[first[end]]], first[chain[0]], None, first[end], tuple(sorted({who[a] for a in chain})),
                                " > ".join(f"{k}.{f}" for k, f in wrote), ""))
    return out


def _read_other_means(w, act_of: dict, log: list, season_at: list, bounds: list, shape: Shape) -> list:
    """E-13 (`30_WR_E` §3): a CONTESTED act (its row declares `contests:`) by A whose Event is at a band of `shape.opening.bands` (its Failure), subject X (`subject_of`); then, within `shape.window` seasons, an
    EXECUTED act (`beat_matches`' wildcard) by the same A with a DIFFERENT verb whose subject is X and whose verb is one of `MEANS`. The variant is the means. One instance per contested act, at its earliest
    answer. It is no causal chain: the link is the actor, the subject and the clock, so `edge_null` (which re-draws causes) does not touch it. X's believed holder, which the row also admits, is not read
    [ASSUMPTION; medium; Jordan to correct; revert: add `believed_holder` to the subject test]. Reads only; calls no draw."""
    means_of = {v: m for m, vs in MEANS.items() for v in vs}
    later = [(i, e, act_of[e.id]) for i, e in enumerate(log) if e.id in act_of and beat_matches(Beat(()), e, act_of)]
    out, counted = [], set()
    for i, e in enumerate(log):
        a = act_of.get(e.id)
        row = VERB_TABLE.get(a.verb) if a is not None else None
        if row is None or not row.contests or a.id in counted or e.degree not in shape.opening.bands or not subject_of(a):
            continue
        for j, e2, a2 in later:
            if (j > i and a2.actor == a.actor and a2.verb != a.verb and subject_of(a2) == subject_of(a) and a2.verb in means_of
                    and season_at[j] - season_at[i] <= shape.window):
                counted.add(a.id)
                out.append(Instance(season_at[j], e.id, None, e2.id, tuple(sorted(p for p in (a.actor, subject_of(a)) if p in w.persons)), means_of[a2.verb], ""))
                break
    return out


#: The shapes read by a function, not by linked Beats (`stories`): `{shape id: reader(w, act_of, log, season_at, bounds, shape) -> [Instance]}`.
SHAPE_READERS = {"E-12": _read_cascades, "E-13": _read_other_means}

#: The rows of `30_WR_E` §3 the census prints by reference or `n/a`, never recomputed: `(id, name, text)`. E-07, E-09 and E-11 are counted by their owning blocks; E-10 reads `30_WR_G`'s custom alignment (B38.23), which is not built.
LISTED = (
    ("E-07", "a regime moves", "by reference: `--regimes` counts it (B38.18), which is not built: n/a"),
    ("E-09", "a strand revived", "by reference: `--strands-life` prints `revived=` per season (B38.64)"),
    ("E-10", "the man who would not do as his house does", f"{NO_EMITTER}: `30_WR_G`'s custom alignment is not built (B38.23 is deferred)"),
    ("E-11", "an era turns", "by reference: the eras line of `strife --strands`; `world_q.era_turns` is not in the tree: n/a"),
)


def listed_lines() -> list:
    """The `LISTED` rows as printed lines, in the shape of `story_lines`'."""
    return [f"  {i} {name}: {text}" for i, name, text in LISTED]


def stories(w, d, bounds, shapes=SHAPES, seat=None) -> dict:
    """{shape id: [Instance(season, opening, turn, close, parties, variant, cost)]} -- pure, over the log,
    `d.act_of`, the act store and the Tenures. A beat matches an Event of one of its kinds whose role
    constraint holds. Beats are LINKED: the turn answers the opening and the close answers
    the turn, one hop each, through `causes[]`, an act and the Events it emitted being one node (`read`'s graph) and
    a `claim.deposited` Event a pass-through (so 'the news reached him and he acted' is a link).
    An instance is counted once, at its close. `cost` holds when a receipt with a non-None `delta` on
    one of the named fields falls on a party between opening and close.

    A STORY (B36.14 is the one owner of the word) is an `Instance` of a `Shape` in `REALM_STORIES` (a famine, a succession, a verdict, a duel); `story_count` counts them. The
    three control shapes (C-a a petition that lapses, C-b a march that meets nobody, C-c a stale store corrected) are read here and are not stories.
    THE TWO OLDER READINGS ARE NOT STORY COUNTS. `chronicle --chains` (`consequence_chains`) counts CHAIN ENDS: consequence acts no other consequence act answers whose
    cross-person depth is at least `--min-depth`; it names no kind of story, so a chain end is at most where one instance's close act stands (an instance's close answers its turn's act),
    and a chain end that matches no shape is no story. `strife --strands` (`strands_block`) counts STRANDS: runs of strife-coded Events on one rung, opened by an `opens` move; a
    concluded strand may hold an instance of C-b (a march) or S-27 (a duel), and a strand matching no shape is no story. Neither reading is edited or read from here: they stay the raw
    readings they were, and this is the only count that is called one.

    `ANCESTORS` ARE DIRECT: a beat Event answers the one before it when that beat's node is among the node-parents of the Event, one hop, an act's earlier Event answered by its later one (one node), a `claim.deposited` parent also lending its own
    parents; and a deposit answers an act by the claim's holder that cites the Event the claim is about (an act formed from a `claim_landed` question cites that Event and
    not the deposit, `world_q.occasioned_by`), which is how 'the news reached him and he acted' is a link. [ASSUMPTION; medium; Jordan to correct; revert: the transitive closure of `causes[]`] An instance picks, for a close, the earliest turn, then the earliest opening, that link and whose (opening node, turn node) pair no earlier close has counted; a pair is counted once, at the earliest close that completes it
    (so one refused transfer that leaves three deposits in his ledger is one instance, not three); the window is read in seasons from `bounds` (`read`'s). A role is read against the opening's actor (`None` for a world opening, for which
    "other" is any act's actor and "same" and "counterparty" match nothing); an Event's subject is its act's `subject_of`, a deposit's holder, else its receipts' subjects.

    `cost`: the receipts between opening and close whose cell (`corpus_run._Records.of`, the one reader of it) is named and whose `delta` is not None, on a party. Where no receipt in the whole
    log carries a `delta` on any named cell the cost cannot be read, and the instance is counted marked `cost == "unread"`; where some do and none falls on a party it is not counted.
    A shape any of whose kinds is in `unemitted` maps to `None` and prints `NO_EMITTER`. `seat` (a person id, `None` for the world's view) keeps a beat only where that person holds a claim
    deposited from it (or it is a deposit in his ledger): S-73's reading, a story a seat can follow. Reads only; calls no draw.

    Holders are read off the ledgers as the world ends, so a claim a ledger has since evicted, and the dead's claims (a person who died leaves `w.persons`), are lost: an undercount, as G6's reading is."""
    log = list(w.log)
    act_of = d.act_of
    pos = {e.id: i for i, e in enumerate(log)}
    act_ids = {a.id for a in act_of.values()}
    season_at, s = [], 0
    for i in range(len(log)):
        while s + 1 < len(bounds) and i >= bounds[s + 1]:
            s += 1
        season_at.append(s)
    holder = {c.id: pid for pid, p in w.persons.items() for c in p.ledger}

    def held_by(e):
        """Whose ledger holds the claim a `claim.deposited` Event deposited (`None` where it holds none, or the Event carries no change)."""
        return holder.get(e.changes[0].subject) if e.changes else None

    def node(e) -> str:
        return act_of[e.id].id if e.id in act_of else e.id

    memo: dict = {}

    def parents(e) -> frozenset:
        got = memo.get(e.id)
        if got is None:
            out: set = set()
            for c in e.causes:
                if c in act_ids:
                    out.add(c)
                elif c in pos:
                    ev = log[pos[c]]
                    out.add(node(ev))
                    if ev.kind == _DEPOSIT:
                        out |= parents(ev)
            out.discard(node(e))
            got = memo[e.id] = frozenset(out)
        return got

    def subjects(e) -> set:
        a = act_of.get(e.id)
        if a is not None:
            return {subject_of(a)}
        if e.kind == _DEPOSIT and e.changes:
            return {held_by(e)}
        return {r.subject for r in e.changes}

    seen_by: Optional[set] = None
    if seat is not None:
        seen_by = {e.causes[0] for e in log if e.kind == _DEPOSIT and e.causes and held_by(e) == seat}

    def fits(beat: Beat, e) -> bool:
        if not beat_matches(beat, e, act_of):
            return False
        if seat is not None and e.id not in seen_by and not (e.kind == _DEPOSIT and held_by(e) == seat):
            return False
        return True

    def playing(beat: Beat, e, ref) -> bool:
        a = act_of.get(e.id)
        if beat.role == "world":
            return a is None
        if beat.role == "other":
            return a is not None and (ref is None or a.actor != ref)
        if beat.role == "same":
            return a is not None and a.actor == ref
        if beat.role == "counterparty":
            return ref is not None and ref in subjects(e)
        return True

    def answering(e, bucket: dict) -> list:
        """The Events of `bucket` (`{node: [Event]}`) that `e` answers, earliest first and only those before it: one whose node is a parent of `e`, one of the act that emitted `e` (one fold
        writes `march.declared` and `field.lost` as one act's Events, which is how the real realm writes C-b), or a deposit of a claim about an Event `e`
        cites (the news) where `e` is an act by the claim's holder (he heard, and he acted)."""
        got = {x.id: x for n in (*parents(e), node(e)) for x in bucket.get(n, ()) if pos[x.id] < pos[e.id]}
        a = act_of.get(e.id)
        return sorted((x for x in got.values()
                       if node(x) in parents(e) or node(x) == node(e) or (x.kind == _DEPOSIT and a is not None and a.actor == held_by(x))),
                      key=lambda x: pos[x.id])

    def bucket(beat: Beat) -> dict:
        """`{node: [Event]}` over the Events that fit `beat`, each filed under its own node and a deposit also under the node of the Event it is about."""
        out: dict = defaultdict(list)
        for e in log:
            if fits(beat, e):
                out[node(e)].append(e)
                if e.kind == _DEPOSIT and e.causes and e.causes[0] in pos:
                    out[node(log[pos[e.causes[0]]])].append(e)
        return out

    records = None
    out: dict = {}
    for shape in shapes:
        if shape.id in SHAPE_READERS:
            found = SHAPE_READERS[shape.id](w, act_of, log, season_at, bounds, shape)
            out[shape.id] = found if seen_by is None else [i for i in found if {i.opening, i.close} <= seen_by]
            continue
        if unemitted(shape):
            out[shape.id] = None
            continue
        opened, turned = bucket(shape.opening), (bucket(shape.turn) if shape.turn is not None else None)
        cells = {tuple(c.split(".", 1)) for c in shape.cost}
        spent: list = []                                     # (log index, owner) of each receipt with a `delta` on a named cell
        if cells:
            records = records or _Records(w)
            for i, e in enumerate(log):
                for r in e.changes:
                    if isinstance(r, Receipt) and r.delta is not None:
                        pair, owner = records.of(r, e)
                        if pair in cells:
                            spent.append((i, owner))
        found: list = []
        done: set = set()
        for c in (e for e in log if fits(shape.close, e)):
            chain = None
            for t in (answering(c, turned) if turned is not None else (None,)):
                for o in answering(c if t is None else t, opened):
                    ref = act_of[o.id].actor if o.id in act_of else None
                    if (season_at[pos[c.id]] - season_at[pos[o.id]] <= shape.window and playing(shape.close, c, ref)
                            and (t is None or playing(shape.turn, t, ref))
                            and (node(o), None if t is None else node(t)) not in done):
                        chain = (o, t, c, ref)
                        break
                if chain:
                    break
            if chain is None:
                continue
            o, t, c, ref = chain
            beats = [x for x in (o, t, c) if x is not None]
            parties = sorted({p for x in beats for p in ({act_of[x.id].actor} if x.id in act_of else set()) | subjects(x) if p in w.persons})
            cost = ""
            if cells:
                lo, hi = pos[o.id], pos[c.id]
                if any(lo <= i <= hi and owner in parties for i, owner in spent):
                    cost = "held"
                elif spent:
                    continue
                else:
                    cost = "unread"
            if shape.variant == "kind":
                variant = c.kind
            elif shape.variant == "band":
                variant = c.degree
            elif shape.variant == "kind+band":
                variant = (c.kind, c.degree)
            elif shape.variant == "opening":
                variant = o.kind
            elif shape.variant == "turn":
                variant = (t.kind, t.degree)
            else:
                records = records or _Records(w)
                variant = next((records.tenure_subject.get(r.subject, r.subject) for r in c.changes
                                if records.tenure_subject.get(r.subject, r.subject) in w.persons), None)
            done.add((node(o), None if t is None else node(t)))
            found.append(Instance(season_at[pos[c.id]], o.id, None if t is None else t.id, c.id, tuple(parties), variant, cost))
        out[shape.id] = found
    return out


def story_count(res: dict) -> int:
    """The stories in `stories`' return: the instances of the shapes in `REALM_STORIES`, a shape that reads `n/a` adding none. The controls are not counted."""
    return sum(len(res[i]) for i in REALM_STORIES if res.get(i) is not None)


def story_lines(res: dict, shapes=SHAPES) -> list:
    """`stories`' return as printed rows, one per shape in `shapes` order: `<id> <name>: <n> [variants] [(cost unread n)]`, or `<id> <name>: n/a (no emitter) [kinds]` for a shape with a kind
    no verb row or MATTER pass emits."""
    out = []
    for s in shapes:
        r = res[s.id]
        if r is None:
            out.append(f"  {s.id} {s.name}: {NO_EMITTER} [{', '.join(unemitted(s))}]")
            continue
        variants = ", ".join(f"{v}={n}" for v, n in sorted(Counter(i.variant for i in r).items(), key=lambda kv: (-kv[1], str(kv[0]))))
        unread = sum(i.cost == "unread" for i in r)
        out.append(f"  {s.id} {s.name}: {len(r)}" + (f" [{variants}]" if r else "") + (f" (cost unread {unread})" if unread else ""))
    return out


def redrawn(w, d, seed: int):
    """`--null`'s reading (B36.15): `w`'s log with every node's causes RE-DRAWN by `edge_null`, as a World stand-in `stories` reads (`log`, `persons`, `tenures`, `class_of`, `offices`). A node is an
    act (its Events one node, its actor the act's) or a world Event or deposit (a node of its own, by a pseudo-actor that is no person's); its cross edges are the nodes its Events cite. An
    Event keeps its own act and takes, for the rest, the first Event of each node its node was re-drawn to cite, so the number of causes per node is the log's and the links are not. Reads only."""
    import dataclasses
    from types import SimpleNamespace
    log = list(w.log)
    act_of = d.act_of
    pos = {e.id: i for i, e in enumerate(log)}
    act_ids = {a.id for a in act_of.values()}
    node = lambda e: act_of[e.id].id if e.id in act_of else e.id
    rows: dict = {}
    first: dict = {}
    for e in log:
        n = node(e)
        first.setdefault(n, e.id)
        row = rows.setdefault(n, {"actor": act_of[e.id].actor if e.id in act_of else "~" + e.id, "cross": set()})
        row["cross"] |= {node(log[pos[c]]) for c in e.causes if c in pos and node(log[pos[c]]) != n}
        row["cross"] |= {c for c in e.causes if c in act_ids and c != n}      # an act id named directly is that act's node, as `stories.parents` reads it
    for r in rows.values():
        r["cross"] = {x for x in r["cross"] if x in first}               # an act named that emitted no Event in the log is no node to draw
    drawn = edge_null({n: {"actor": r["actor"], "cross": sorted(r["cross"])} for n, r in rows.items()}, seed)
    new = []
    for e in log:
        a = act_of.get(e.id)
        causes = ([a.id] if a is not None else []) + [first[x] for x in drawn[node(e)]["cross"]] or [ROOT]
        new.append(dataclasses.replace(e, causes=causes))
    return SimpleNamespace(log=new, persons=w.persons, tenures=w.tenures, class_of=w.class_of, offices=getattr(w, "offices", {}))


class _Drawn(float):
    """A float a pinned `Draw.normal` returned (`pin_rolls`): arithmetic with it stays `_Drawn`, so a net built from a draw (the draw plus a boost, less nothing) is still marked when it reaches the ladder."""
    __slots__ = ()


def _op(f):
    """The `_Drawn` form of float method `f`: its result re-marked as `_Drawn`, `NotImplemented` passed through."""
    def op(self, other):
        r = f(self, other)
        return r if r is NotImplemented else _Drawn(r)
    return op


for _name in ("add", "radd", "sub", "rsub", "mul", "rmul", "truediv", "rtruediv"):
    setattr(_Drawn, f"__{_name}__", _op(getattr(float, f"__{_name}__")))
_Drawn.__neg__ = lambda self: _Drawn(float.__neg__(self))


@contextmanager
def _swapped(own, new):
    """Every attribute of every loaded module that IS `own` (by name, or as a member of a tuple) read as `new` while the `with` is open; put back on exit, a module first imported inside the `with` included (it
    bound `new` by name through the owner's attribute). HARNESS ONLY, the one sweep `pin_rolls` and `entrenched` share: the function is imported BY NAME into many modules, so patching the owner's attribute alone reaches none."""
    swapped = []
    try:
        for mod in list(sys.modules.values()):
            if mod is None or not hasattr(mod, "__dict__"):
                continue
            for name, v in list(vars(mod).items()):
                if v is own:
                    swapped.append((mod, name, v))
                    setattr(mod, name, new)
                elif isinstance(v, tuple) and any(x is own for x in v):
                    swapped.append((mod, name, v))
                    setattr(mod, name, tuple(new if x is own else x for x in v))
        yield
    finally:
        for mod, name, v in swapped:
            setattr(mod, name, v)
        for mod in list(sys.modules.values()):          # a module first imported inside the `with` bound `new` by name: put the owner back
            if mod is None or not hasattr(mod, "__dict__"):
                continue
            for name, v in list(vars(mod).items()):
                if v is new:
                    setattr(mod, name, own)
                elif isinstance(v, tuple) and any(x is new for x in v):
                    setattr(mod, name, tuple(own if x is new else x for x in v))


@contextmanager
def _ladder_pinned(band: str):
    """The ladder (`dice_engine.degree_from_net`) read as `band` for a `_Drawn` net (a net built from a `_PinnedDraw`/`Draw.normal` the caller marked) and as the owner does for any other number; swapped by `_swapped`.
    The pinned function calls the owner first, so a context the owner refuses is refused as before. `ValueError` for a `band` that is no label of `DEGREE_LABEL`."""
    from engine.dice_engine import dice_engine as DE
    to = next((m for m, label in DE.DEGREE_LABEL.items() if label == band), None)
    if to is None:
        raise ValueError(f"no band {band!r}; the ladder's bands are {tuple(DE.DEGREE_LABEL.values())}")
    own = DE.degree_from_net

    def pinned_ladder(net, ob, extension=None, **context):
        read = own(net, ob, extension, **context)
        return to if isinstance(net, _Drawn) else read
    with _swapped(own, pinned_ladder):
        yield


def pin_rolls(band: str):
    """`--pin-rolls BAND` (B36.15, clause C6's planted failure): a context under which every graded draw reads `band` (a label of `DEGREE_LABEL`, `ValueError` for any other). HARNESS ONLY: it
    patches the tree while the `with` is open and restores it on exit.

    TWO PATCHES, because the `Draw` alone cannot say a band. `Draw` (`engine/dice_engine/draw.py`) is the one owner of the draw and hands out a number; a net is graded against an obstacle the
    draw never sees, so no value it returns reads as `Success` against every obstacle. (1) `Draw.normal`, the one sampler every graded net comes from, returns a `_Drawn`, a float that stays
    marked through the arithmetic done on it. (2) The ladder, `dice_engine.degree_from_net`, reads `band` for a `_Drawn` net and as the owner does for any other number: it is a function other
    code reads edges off (`modules/combat/core.py::band_floor` bisects it), so a ladder that pinned every call would break those reads. The ladder is imported BY NAME into a dozen modules, and
    into `seam/ladder.py::_LADDER` (a tuple), so every attribute of every loaded module that is the owner's function, or a tuple holding it, is swapped for the pinned one (`_ladder_pinned`, `_swapped`). A module imported after the `with` opens binds the pinned function through the owner's attribute, and the exit sweeps it back to the owner. A net that
    leaves the draw as a plain number (`int(...)`, `abs`, a stored `float`) is graded as before: the pin tests observe every Event of a run for it."""
    from engine.dice_engine.draw import Draw
    ladder = _ladder_pinned(band)                                  # refuses an unknown band here, before the `with`

    @contextmanager
    def pinned():
        sample = Draw.normal
        with ladder:
            try:
                Draw.normal = lambda self, mu, sigma: _Drawn(sample(self, mu, sigma))
                yield
            finally:
                Draw.normal = sample
    return pinned()


#: The band `entrenched` pins to: the challenger's Failure (the holder always holds), a label of `DEGREE_LABEL`.
ENTRENCHED_BAND = "Failure"


class _PinnedDraw(Draw):
    """A `Draw` whose `normal` returns a `_Drawn`: the sampler is the owner's and so is every number it hands out; only the mark differs, which `_ladder_pinned` reads."""
    __slots__ = ()

    def normal(self, mu, sigma):
        return _Drawn(super().normal(mu, sigma))


@contextmanager
def entrenched(w):
    """THE ENTRENCHED ARM (B38.71, `30_WR_E` C8): a context under which every contested draw of `w`'s run is pinned to the challenger's Failure -- the holder always holds -- and every other draw is untouched. HARNESS
    ONLY: `state.ids.draw_factory`, the one place a keyed stream is made, is swapped (`_swapped`) for a wrapper that returns a `_PinnedDraw` for the stream `loop/resolve.py::_contest` keys on
    `roll:<prize>:<act id>` when that act's row declares `contests:`, and the owner's `Draw` for every other purpose and every other act; the ladder reads a `_Drawn` net as `ENTRENCHED_BAND`
    (`_ladder_pinned`). It reaches the contests the ladder grades (a provider that returns a margin, `seam/ladder.py::degree_of`); a scene (`fight`) or a field (`march`) is graded from the provider's own
    result and not from a net, so it is outside the pin. `w` is the world being run: the act store tells which act a roll belongs to. The `Draw` is made, never consumed, by the wrapper, so an uncontested
    draw reads the number the free arm reads."""
    from ..state import ids
    own = ids.draw_factory

    def contested(purpose: str) -> bool:
        kind, _, rest = purpose.partition(":")
        act = w.acts.get(rest.rpartition(":")[2]) if kind == "roll" else None
        row = VERB_TABLE.get(act.verb) if act is not None else None
        return bool(row is not None and row.contests)

    def wrapped(world_seed, tick_of):
        made = own(world_seed, tick_of)

        def draw(subject_id, purpose):
            d = made(subject_id, purpose)
            return _PinnedDraw(d.key, d.n) if contested(purpose) else d
        return draw

    with _ladder_pinned(ENTRENCHED_BAND), _swapped(own, wrapped):
        yield


def _act_text(w, d, rows: dict, chain: list) -> str:
    """The acts `chain` (act ids, opening first) as a person reads them: `chronicle.render`, the one route `story_instance_text` and the overlaps instances share."""
    from . import chronicle
    return chronicle.render(w.log, d.act_of, rows, w.persons, w.acts, getattr(w, "propositions", None), chain)


def story_instance_text(w, d, rows: dict, inst: Instance) -> str:
    """One instance of a story as a person reads it (B36.15): the acts of its beats, opening first, rendered by `chronicle.render` (so a person can read whether it is that story); `(no act)`
    where no beat of it was an act's. Reads only."""
    chain = list(dict.fromkeys(d.act_of[b].id for b in (inst.opening, inst.turn, inst.close) if b is not None and b in d.act_of and d.act_of[b].id in rows))
    if not chain:
        return "(no act: the beats are world Events)"
    return _act_text(w, d, rows, chain)


def story_pool(per_seed: list, shapes=SHAPES) -> list:
    """The pooled rows of `stories`' returns, one per seed in `per_seed`: `<id> <name>: seeds with one or more <k>/<n> · <variant share, ...>`, or `n/a (no emitter)`; a variant's share is its
    part of the pooled instances of the shape."""
    out = []
    for s in shapes:
        got = [r[s.id] for r in per_seed]
        if any(g is None for g in got):
            out.append(f"  {s.id} {s.name}: {NO_EMITTER} [{', '.join(unemitted(s))}]")
            continue
        pooled = Counter(i.variant for g in got for i in g)
        share = ", ".join(f"{v}={100 * n / sum(pooled.values()):.0f}%" for v, n in sorted(pooled.items(), key=lambda kv: (-kv[1], str(kv[0]))))
        out.append(f"  {s.id} {s.name}: seeds with one or more {sum(bool(g) for g in got)}/{len(got)}" + (f" · {share}" if pooled else ""))
    return out


# ---------------------------------------------------------------------------------------------
# ONE SEEDED REALM, ONE ARM.
# ---------------------------------------------------------------------------------------------

def strand_life(w) -> dict:
    """B38.64: `{strand id: (state, moves, rung kind)}` for the world reading's strands as the world stands (`world_q.strand_state`: open, concluded, dormant or
    lapsed), each person's own reading taken once. A harness read: nothing is written. A strand merged into an older one by a later move keeps the
    older id (`world_q.Strand`), so a strand that merges reads as the older strand moving, never as two."""
    from . import strife as strife_h               # lazy: `strife` reaches `arc`, which reads this module's neighbours
    fl = world_q.flows_in(w, strife_h.terminal_for(w))
    known = {pid: world_q.flows_known(w, p) for pid, p in w.persons.items()}
    memo = world_q._StrifeReading(w)
    return {s.id: (world_q.strand_state(w, s, known, memo), len(s.moves), w.rungs[s.rung].kind if s.rung in w.rungs else None)
            for s in fl.strands}


def life_summary(snaps: list) -> list:
    """One dict per season from `strand_life` snapshots: `dormant` (strands dormant at the season's end), `revived` (dormant at the season before and
    holding more moves now: a new move on a dormant strand), `revived_lapsed` (B51.05: the same, of a strand LAPSED at the season before -- the XP row's reading, `harness/strife.py`) and `open`,
    `{rung kind: open strands}`, so several strands at several rungs is read, not assumed."""
    out, prev = [], {}
    for snap in snaps:
        kinds = Counter(str(k) for st, _n, k in snap.values() if st == world_q.STRAND_OPEN)
        moved = lambda state: sum(1 for i, v in snap.items() if i in prev and prev[i][0] == state and v[1] > prev[i][1])
        out.append({"dormant": sum(1 for v in snap.values() if v[0] == world_q.STRAND_DORMANT),
                    "revived": moved(world_q.STRAND_DORMANT), "revived_lapsed": moved(world_q.STRAND_LAPSED),
                    "open": dict(sorted(kinds.items()))})
        prev = snap
    return out


def life_lines(summary: list) -> list:
    return [f"  strands-life season {k}: revived={r['revived']} dormant={r['dormant']} revived_lapsed={r['revived_lapsed']}; open per rung kind: "
            + (", ".join(f"{kind} {n}" for kind, n in r["open"].items()) or "none") for k, r in enumerate(summary)]


def drive(seed: int, seasons: int, arm: str, cap=None, on_season=None, world=None,
          draw_seed=None, wrap_chooser=None, watch=None) -> tuple:
    """Build the realm, run `seasons` seasons under `arm`; return `(world, driver, bounds)`.

    `on_season(world, season summary, events logged this season)`, when given, is called after each
    season -- `harness/loops.py::observe` reads its per-season quantities through it.

    `world` and `draw_seed` are the `--draw-seeds` arm's two seams (`draw_seed_arm`) and both default
    to nothing, which is the shipped reading unchanged: `world`, when given, is a built World this
    call runs instead of building one (`seed` and `cap` are then unused); `draw_seed`, when given,
    replaces `w.world_seed` as the seed of the CHOOSER'S `draw_factory` and of nothing else -- the
    act-id mint below and every draw inside the driver keep `w.world_seed`.

    `watch` (T0.02), `None` by default (the chooser as it was), is `make_chooser`'s observer hook (B09.13): it is handed what
    the chooser saw and changes nothing it packs.

    `wrap_chooser` is the removal test's seam (`removal_arm`), `None` by default, which is the shipped
    reading unchanged: `wrap_chooser(chooser) -> chooser` is applied once to the chooser before the
    first season. A wrapper must know which lap it is in, a fact only the driver holds (`SeasonDriver.
    lap`, a driver local by D-21), so when a wrapper is given the chooser it receives carries the
    driver as `.driver`; with `None` the chooser is handed to the loop untouched."""
    if arm not in ARMS:
        raise ValueError(f"forcing arm {arm!r} is not built; this tree runs {tuple(ARMS)}")
    w = build_realm(seed, cap) if world is None else world
    for name, value in ARMS[arm].items():
        w.fixtures.get(name)                                     # refuses an unregistered name before the sweep
        w.fixtures = w.fixtures.sweep(name, value)
    if arm in BUILDS:
        BUILDS[arm](w)
    d = SeasonDriver(w)
    for step in CUTS.get(arm, ()):
        setattr(d, step, lambda *_a, **_k: [])                   # the arm's cut step returns no Events (B36.12)
    ch = P.chooser(w, verbs=resolvable_verbs(), draw_seed=draw_seed, watch=watch)
    if wrap_chooser is not None:
        ch.driver = d
        ch = wrap_chooser(ch)
    bounds = []
    with (entrenched(w) if arm == "entrenched" else nullcontext()):         # B38.71: a harness arm, the seasons run inside its context
        for _ in range(seasons):
            bounds.append(len(w.log))
            summary = d.season(ch, question=None,
                               contest_max_depth=w.fixtures.get("contest_max_depth"))
            if on_season is not None:
                on_season(w, summary, len(w.log) - bounds[-1])
    return w, d, bounds


CONTROLS = ("none", "flat")


def drive_control(seed: int, seasons: int, arm: str, cap=None, control: str = "none", on_season=None) -> tuple:
    """`drive`, under `control` (B36.05, `--control`): `none` is `drive` unchanged; `flat` is the character ablation, `build_realm(seed, cap,
    goals=False)` with `decision_spread.apply_control` (every person's pursuits and conviction set to the realm mean) run inside
    `decision_spread.no_goals()` (the goals file read as empty). It changes who the persons are, not what the world does, so it is a control
    beside the forcing arms and not one of them."""
    if control not in CONTROLS:
        raise ValueError(f"control {control!r} is not built; this tree runs {CONTROLS}")
    if control == "none":
        return drive(seed, seasons, arm, cap, on_season=on_season)
    from . import decision_spread as DS
    w = build_realm(seed, cap, goals=False)
    DS.apply_control(w)
    with DS.no_goals():
        return drive(seed, seasons, arm, cap, on_season=on_season, world=w)


def executed_verbs(w, n: int) -> Counter:
    """`Counter({verb: n})` over the acts of the act store that were not refused (`corpus_run.attempts`' rule, as `refusal_sets` reads it)
    after `n` seasons (B36.12). Reads only."""
    return Counter(a.verb for a, _made, refused in attempts(w, n) if not refused)


def l1(a: Counter, b: Counter) -> int:
    """The L1 distance of two verb counts: the sum over verbs of `|a - b|`. Zero exactly when they are equal."""
    return sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b))


#: The two chooser draw seeds `compare` runs the first arm under to read the NOISE FLOOR (B36.12), never the world's own seed.
NOISE_DRAWS = (1, 2)


def run_seed(seed: int, seasons: int, arm: str, cap=None, executed: bool = False, with_overlaps: bool = False,
             control: str = "none", with_situations: bool = False, with_stories: bool = False, seat=None, null: bool = False,
             world: str = "realm", with_hash: bool = True, with_verbs: bool = True, strands_life: bool = False, with_null: bool = False) -> dict:
    """`drive_control`, then `read`; the result carries the resolved-act count, each season's `estimates` and the world's end `hash`
    too.

    `executed` (CR-15), off by default, adds `"executed"` (`read`'s executed rows over
    `refusal_sets`) and `"items"` (`executed_items`); the default result is the same without them.
    `with_situations` (B36.05) adds `"situations"` (`situation_reading`, which reads `"executed"` for idleness); it moves nothing.
    `with_hash` and `with_verbs`, on by default, are the end `"hash"` (`content_hash`) and `"verbs"` (`executed_verbs`) keys; `compare` turns off the one nothing reads (the hash outside the flat control, the verbs outside a two-arm comparison).
    The result always carries `"turns"` (B36.11, `turns`), printed on the per-seed line; it reads only and moves no hash.
    `with_stories` (B36.15) adds `"stories"`: `{"res": stories(...), "count": story_count, "seen": {shape id: the first instance rendered by `story_instance_text`}, "null": the shapes counted
    over `redrawn` (`null`, else `None`)}`; `seat` is `stories`'; `world` is `realm` (`build_realm`) or `valley` (`harness/valley.py::build`, the arm and the chooser unchanged). All read only.
    `strands_life` (B38.64) adds `"life"` (`life_summary` over a `strand_life` snapshot per season); it reads only. `with_null` (B38.71, clause C9) adds `"null"`, `null_scenes` over the run's own world. The result always carries `"persons"`
    (the persons at the end), the denominator of C8's executed acts per person-season.

    ⚠ `resolved` IS `len(d.resolved)`, THE FOLD SET, AND KEEPS IT (REM-10 / HR-8): it is the count of
    acts that reached the fold, printed beside the act-store reading CR-15 adds, not instead of it.
    `corpus_run.attempts` counts what was ATTEMPTED (a contested act refused at admission included)."""
    per, snaps, sits, reigns, life = [], [], [], [], []

    def on_season(w, _s, _n):
        per.append(estimates(w))
        if with_overlaps:
            snaps.append(told_snapshot(w))
            reigns.append(reign(w))
        if with_situations:
            sits.append((situations(w), sorted(w.persons)))
        if strands_life:
            life.append(strand_life(w))
    if world == "valley":
        if control != "none":
            raise ValueError("world valley takes no control (the flat control rebuilds the realm)")
        from . import valley
        w, d, bounds = drive(seed, seasons, arm, cap, on_season=on_season, world=valley.build(seed))
    else:
        w, d, bounds = drive_control(seed, seasons, arm, cap, control, on_season=on_season)
    if executed or with_situations:
        refused, graded = refusal_sets(w, len(bounds))
        out = read(w.log, d.act_of, bounds, refused)
        if executed:
            out["items"] = executed_items(out["acts"], out["executed"], refused, graded)
    else:
        out = read(w.log, d.act_of, bounds)
    out["resolved"] = len(d.resolved)
    out["persons"] = len(w.persons)
    if with_null:
        out["null"] = null_scenes(w, len(bounds))
    out["estimates"] = per
    out["closes"] = closes(w, bounds)
    out["turns"] = turns(w, d.act_of)
    if with_verbs:
        out["verbs"] = executed_verbs(w, len(bounds))
    if with_hash:
        out["hash"] = w.content_hash()
    if with_overlaps:
        out["overlaps"] = overlaps(w, d, bounds, snaps, reigns)
    if strands_life:
        out["life"] = life_summary(life)
    if with_situations:
        out["situations"] = situation_reading(w, bounds, sits, out["executed"])
    if with_stories:
        if seat is not None and seat not in w.persons:
            raise ValueError(f"--seat {seat!r} is not a person at the end of the run (dead, or never built) from seed {seed}")
        res = stories(w, d, bounds, seat=seat)
        out["stories"] = {"res": res, "count": story_count(res),
                          "seen": {sid: story_instance_text(w, d, out["acts"], found[0]) for sid, found in res.items() if found},
                          "null": stories(redrawn(w, d, seed), d, bounds, seat=seat) if null else None}
    return out


def compare(arms, seeds, seasons: int, cap=None, executed: bool = False, with_overlaps: bool = False,
            control: str = "none", with_situations: bool = False, with_stories: bool = False, seat=None, null: bool = False,
            world: str = "realm", with_hash: bool = True, strands_life: bool = False, with_null: bool = False) -> list:
    """`[{"arm", "seeds": {seed: per_season}, "pooled": per_season}]`, one per arm in `arms` order, every realm run under `control`.

    `executed` (CR-15) adds, beside each of those, `"executed_per_season"` and `"executed_total"` on a
    seed's entry and `"executed_pooled"` on the arm's, the `executed_per_season` / `executed_summary`
    readings; every default key is read as before, and the pooled comparison the CLI prints as
    EQUAL/DIFFER stays the default one. A seed's entry also holds the end `hash` and, under `with_situations`, `situations`; under `with_stories` (B36.15) `stories`
    (`run_seed`'s, with `seat`, `null`), under `with_null` (B38.71) `null` (`null_scenes`), and always `persons`. `world` is `run_seed`'s. `with_hash` (on by default) is whether a seed's entry holds the end `hash`; it also holds `verbs` only for a two-arm comparison, the one reading of them."""
    out = []
    for arm in arms:
        by_seed, pooled_rows, pooled_items = {}, [], []
        for seed in seeds:
            r = run_seed(seed, seasons, arm, cap, executed=executed, with_overlaps=with_overlaps, control=control, with_situations=with_situations,
                         with_stories=with_stories, seat=seat, null=null, world=world, with_hash=with_hash, with_verbs=len(arms) == 2,
                         strands_life=strands_life, with_null=with_null)
            by_seed[seed] = {"per_season": per_season(r["acts"].values(), seasons),
                             "unread": r["unread"],
                             "resolved": r["resolved"],
                             "persons": r["persons"],
                             "estimates": r["estimates"], "closes": r["closes"], "turns": r["turns"]}
            if with_hash:
                by_seed[seed]["hash"] = r["hash"]
            if len(arms) == 2:
                by_seed[seed]["verbs"] = r["verbs"]
            if with_overlaps:
                by_seed[seed]["overlaps"] = r["overlaps"]
            if with_situations:
                by_seed[seed]["situations"] = r["situations"]
            if with_stories:
                by_seed[seed]["stories"] = r["stories"]
            if strands_life:
                by_seed[seed]["life"] = r["life"]
            if with_null:
                by_seed[seed]["null"] = r["null"]
            if executed:
                by_seed[seed]["executed_per_season"] = executed_per_season(r["items"], seasons)
                by_seed[seed]["executed_total"] = executed_summary(r["items"])
                pooled_items.extend(r["items"])
            pooled_rows.extend(r["acts"].values())
        res = {"arm": arm, "seeds": by_seed, "pooled": per_season(pooled_rows, seasons)}
        if executed:
            res["executed_pooled"] = executed_per_season(pooled_items, seasons)
        out.append(res)
    if len(out) == 2:
        # B36.12: per seed, the L1 distance of the two arms' executed-verb counts, and the NOISE FLOOR -- how far two draws of the same
        # world lie apart: the first arm's realm built once, forked twice, each fork run under one of `NOISE_DRAWS` (`draw_seed_arm`'s
        # shape, which returns chains and not verb counts). The arm's distance is read against it.
        for seed in seeds:
            dn = {"arms": l1(out[0]["seeds"][seed]["verbs"], out[1]["seeds"][seed]["verbs"])}
            if control == "none":                     # the noise runs are the shipped realm's; a flattened realm has its own, not built here
                if world == "valley":
                    from . import valley
                    base = valley.build(seed)
                else:
                    base = build_realm(seed, cap)
                drawn = []
                for ds in NOISE_DRAWS:
                    w, d, bounds = drive(seed, seasons, arms[0], cap, world=fork(base), draw_seed=ds)
                    drawn.append(executed_verbs(w, len(bounds)))
                dn["noise"] = l1(*drawn)
            out[0].setdefault("distance", {})[seed] = dn
    return out


# ---------------------------------------------------------------------------------------------
# THE `--draw-seeds` ARM: vary only the chooser's draw, on one built world.
# ---------------------------------------------------------------------------------------------

def chains(acts: dict, verbs: dict) -> Counter:
    """The multiset of verb-sequence chains from each FIRST ACT, over `read`'s `acts` and a
    `{act_id: verb}` map. A first act is one with no cross-person antecedent (class other than
    `cross`, depth 1); its chain is the verb sequence of the LONGEST path from it along cross-person
    edges taken forward (an act, then an act that names it as a cross-person antecedent), ties broken
    by the larger verb tuple. Keyed on verbs only, never an act id, so two runs that take the same
    verbs by different ids read as the same chain. Pure."""
    forward: dict = {aid: [] for aid in acts}
    for aid, row in acts.items():
        for b in row["cross"]:
            if b in forward:
                forward[b].append(aid)
    best: dict = {}
    # a consequent's depth is strictly greater than its antecedent's, so descending depth finishes
    # every consequent before the act it follows
    for aid in sorted(acts, key=lambda a: -acts[a]["depth"]):
        tail = max((best[c] for c in forward[aid]), key=lambda t: (len(t), t), default=())
        best[aid] = (verbs[aid],) + tail
    return Counter(best[aid] for aid, row in acts.items() if row["cls"] != "cross")


def fork(base):
    """A deep copy of `base` that is a world of its own. ⚠ A bare `copy.deepcopy(World)` is not one:
    `World.__init__` hands the log a LAMBDA, `lambda: self.acts.ids()`, and `deepcopy` shares a function
    object rather than copying it, so the copy's log would judge a cause against the ORIGINAL's act store
    (MEASURED: the first act-caused Event of a copied world's first season is refused as a cause that
    "resolves to nothing"). The bound `_on_logged` rebinds by itself. The one thunk is re-pointed here,
    from outside `state/` (a harness may not edit it), through the log's own `_act_ids` slot."""
    w = copy.deepcopy(base)
    w.log._act_ids = lambda: w.acts.ids()
    return w


def draw_seed_arm(base, seasons: int, draw_seeds) -> dict:
    """`--draw-seeds`: ONE built world `base`, deep-copied once per draw seed, each copy run
    `seasons` seasons with ONLY the chooser's `draw_factory` seeded by the draw seed
    (`drive(draw_seed=...)`). The question is how much of the cross-person chain structure the
    chooser's draw alone moves: the world, the act-id mint and `w.world_seed` are the same in every
    copy, and `base` itself is never run.

    Returns `{"base_hash_before", "base_hash_after", "fixtures": {"choice_temperature"}, "runs": {draw_seed: {"start_hash", "acts", "depth", "chains"}}}`: `start_hash` is the copy's `content_hash()` before it runs (equal across
    copies and to `base_hash_before`); `base_hash_after` is `base`'s after every copy has run (a copy
    that shared state with `base` would move it); `depth` is `summarise`'s distribution over every
    act; `chains` is `chains`' multiset.

    ONE RESIDUE, so a difference is read as the chooser's draw on THIS arm and not as the whole of
    the world's stochasticity: EVERY DRAW OUTSIDE THE CHOOSER'S FACTORY STAYS KEYED TO `w.world_seed`:
    the contest draws and the weather draws read the world's seed, not the draw seed, so they are
    identical across draw seeds and are not varied here."""
    out = {"base_hash_before": base.content_hash(), "runs": {}}
    for ds in draw_seeds:
        w = fork(base)
        start = w.content_hash()
        w, d, bounds = drive(w.world_seed, seasons, "off", world=w, draw_seed=ds)
        r = read(w.log, d.act_of, bounds)
        out["runs"][ds] = {"start_hash": start, "acts": len(r["acts"]),
                           "depth": summarise(r["acts"].values())["depth"],
                           "chains": chains(r["acts"], {a.id: a.verb for a in d.act_of.values()})}
    out["base_hash_after"] = base.content_hash()
    # The fixture the arm turns on, read AFTER the hash so the read cannot move it: the arm records the value it ran at.
    out["fixtures"] = {k: base.fixtures.get(k) for k in ("choice_temperature",)}
    return out


# ---------------------------------------------------------------------------------------------
# THE FORK LIFT (B38.71, `30_WR_E` §2): does a make b likelier, or do both follow from the build?
# ---------------------------------------------------------------------------------------------

def beat_pred(beat: Beat) -> Callable:
    """A predicate `(events, act_of) -> bool` from a `Beat`: some Event of `events` is one `beat_matches` reads (its kinds and bands; `()` an Event of an executed act). The role is a link between Beats and
    a slice has none, so it is not read."""
    return lambda events, act_of: any(beat_matches(beat, e, act_of) for e in events)


def _lift(rows) -> tuple:
    """`(lift, note)` over `rows`, each `(a, b)` of one fork: `P(b | a) / P(b | not a)`, or `(None, why)` where a group is empty or b never occurs without a."""
    with_a, without_a = [b for a, b in rows if a], [b for a, b in rows if not a]
    if not with_a:
        return None, "a occurs in no fork: a lift is not computed from an empty group (a is impossible from this fork, or too rare for these draw seeds)"
    if not without_a:
        return None, "a occurs in every fork: a lift is not computed from an empty group (a is a schedule from this fork, or too common to separate)"
    p0 = sum(without_a) / len(without_a)
    if p0 == 0:
        return None, "b never without a: P(b | not a) is 0, so the lift is unbounded and is not computed (b is read only where a occurred)"
    return (sum(with_a) / len(with_a)) / p0, ""


def fork_lift(base, seasons_before: int, window: int, draw_seeds, a: Callable, b: Callable) -> dict:
    """THE FORK LIFT (`30_WR_E` §2). `base` (a built World, never run) is forked and the fork run `seasons_before` seasons; that history is the one every draw seed shares. It is then forked once per draw seed
    (`fork`) and each fork run `window` seasons with ONLY the chooser's draw varied (`drive(draw_seed=...)`: `draw_seed_arm`'s residue, the world's other draws keyed to `w.world_seed` as before). `a` and `b`
    are predicates `(Events, act_of) -> bool` (`beat_pred` makes one from a `Beat`): `a` is read over the first season of the window, `b` over the seasons AFTER it, so b is read where a could have moved it and
    `window` is at least 2 (`ValueError` below). Forks group by whether `a` held, and

        lift = P(b | a) / P(b | not a)

    Anything the build wrote into both a and b is in both groups and cancels. Returns `{"with_a", "b_given_a", "without_a", "b_given_not_a", "lift", "range", "note", "forks", "one_history"}`: `lift` is a float or
    `None` (a group is empty, or b never occurs without a: `note` says which); `range` is the lowest and highest lift over the forks taken one out at a time (the spread across fork groups; `None` when none
    computes); `note` reads the lift against that range; `one_history` is whether every fork started from one content hash. The base is never run and its hash is not moved. Reads and draws as `drive` does; no default."""
    if window < 2:
        raise ValueError(f"fork_lift reads a in the window's first season and b in the seasons after it: window {window} has none")
    prefix = fork(base)
    if seasons_before:
        drive(prefix.world_seed, seasons_before, "off", world=prefix)
    start = prefix.content_hash()
    rows, one = [], True
    for ds in draw_seeds:
        w = fork(prefix)
        one = one and w.content_hash() == start
        w, d, bounds = drive(w.world_seed, window, "off", world=w, draw_seed=ds)
        log = list(w.log)
        rows.append((bool(a(log[bounds[0]:bounds[1]], d.act_of)), bool(b(log[bounds[1]:], d.act_of))))
    lift, note = _lift(rows)
    out_one = [_lift(rows[:i] + rows[i + 1:])[0] for i in range(len(rows))]
    out_one = [x for x in out_one if x is not None]
    spread = (min(out_one), max(out_one)) if out_one else None
    if lift is not None:
        if spread is None:
            note = f"lift {lift:.2f}: no leave-one-fork-out lift computes, so it is not read against a spread"
        elif spread[0] > 1:
            note = f"lift {lift:.2f} (leave-one-fork-out {spread[0]:.2f}..{spread[1]:.2f}): above 1 by more than the spread across fork groups"
        elif spread[1] < 1:
            note = f"lift {lift:.2f} (leave-one-fork-out {spread[0]:.2f}..{spread[1]:.2f}): below 1 by more than the spread across fork groups"
        else:
            note = f"lift {lift:.2f} (leave-one-fork-out {spread[0]:.2f}..{spread[1]:.2f}): within the spread across fork groups"
    return {"with_a": sum(x for x, _ in rows), "b_given_a": sum(1 for x, y in rows if x and y), "without_a": sum(1 for x, _ in rows if not x),
            "b_given_not_a": sum(1 for x, y in rows if not x and y), "lift": lift, "range": spread, "note": note, "forks": len(rows), "one_history": one}


class Cascade(NamedTuple):
    """One row of `CASCADES`: `a` and `b` (predicates `(Events, act_of) -> bool`), the seasons run before the fork (`before`), and the row's own words for the pair (`reading`)."""
    a: Callable
    b: Callable
    before: int
    reading: str


#: THE CASCADES THE CENSUS CAN READ: `{LOOP row id of hole_register.yaml: Cascade}`, an instrument's table as `SHAPES` is, keyed only by a row whose (a, b) pair its own text states in Event kinds the tree emits.
#: `a` is the loop's first Event and `b` its next; `before` is 0, a fork of the built realm, because each `a` can occur from the first season. The other LOOP rows are not keyed: H-103 and H-104 damp
#: (a lift above 1 is not their claim) and H-103 is retired; H-112 is a bound written down; H-235 ships at weight 0 and H-1590's loop is open; H-1586 reads strands, which are read off the log
#: and no Event; H-1587 and H-1588 are damping rows read off the log. A kind a pair names that `EVENT_KINDS` lacks would make the pair unreadable, and every kind here is emitted.
CASCADES = {
    "H-102": Cascade(beat_pred(Beat(("claim.deposited",))), beat_pred(Beat(())), 0,
                     "a claim lands in a ledger (`claim.deposited`) -> ... -> becomes an act, emits an Event (an executed act's Event)"),
    "H-1589": Cascade(beat_pred(Beat(("claim.deposited",))), beat_pred(Beat(("news.told",))), 0,
                      "a teller's claim lands (`claim.deposited`) -> his claims are acted on, more moves follow, more is told (`news.told`)"),
    "H-1591": Cascade(beat_pred(Beat(("scar.taken",))), beat_pred(Beat(("scar.taken",))), 0,
                      "scar (`scar.taken`) -> chooser -> act -> the fold's scar write -> scar (`scar.taken`)"),
    "H-1592": Cascade(beat_pred(Beat((), "any", ("Success", "Overwhelming"))), beat_pred(Beat((), "any", ("Success", "Overwhelming"))), 0,
                      "success (an executed act's Event at Success or better) -> a die -> a better result (the same, a season on)"),
}


def cascade_lines(loop: str, base_seed: int, seasons: int, draw_seeds, res: dict) -> list:
    """`--cascade`'s printed block: the row, its pair in the row's words, the four group counts, the lift against its spread, and the note (a lift that cannot be computed is reported as such, never as 1)."""
    c = CASCADES[loop]
    rng = "none" if res["range"] is None else f"{res['range'][0]:.2f}..{res['range'][1]:.2f}"
    lift = "n/a" if res["lift"] is None else f"{res['lift']:.2f}"
    return [f"storybar --cascade {loop} base-seed={base_seed} seasons={seasons} before={c.before} draw-seeds={list(draw_seeds)} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}",
            f"  pair: {c.reading}",
            f"  forks={res['forks']} one_history={res['one_history']} with_a={res['with_a']} b_given_a={res['b_given_a']} without_a={res['without_a']} b_given_not_a={res['b_given_not_a']}",
            f"  lift={lift} leave-one-fork-out={rng}",
            f"  note: {res['note']}"]


def chain_difference(a: Counter, b: Counter) -> int:
    """How many chains the two multisets do not share: the sum over chains of `|count_a - count_b|`.
    Zero exactly when the multisets are equal."""
    return sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b))


# ---------------------------------------------------------------------------------------------
# THE `--remove` ARM: suppress one person's choice at one lap, on one built world.
# ---------------------------------------------------------------------------------------------

def _removing(who, when, stamps: dict, fired: list):
    """The `wrap_chooser` of `removal_arm`: a chooser that returns nothing for person `who` when
    `(tick, lap) == when`, and records, for every act any other call returns, the `(tick, lap)` it was
    chosen at (`stamps[id(act)] = (at, act)`; the act is kept so its `id()` is not reused). `who=None`
    removes nobody: the stamping alone, the replay control."""
    def wrap(chooser):
        d = chooser.driver

        def choose(p, v, s, ask_budget):
            at = (d.w.tick, d.lap)
            if who is not None and p.id == who and at == when:
                fired.append(at)
                return []
            out = chooser(p, v, s, ask_budget)
            for item in out:
                for a in getattr(item, "acts", (item,)):
                    stamps[id(a)] = (at, a)
            return out
        return choose
    return wrap


def _removal_run(base, seasons: int, who, when, draw_seed=None, inner=None) -> tuple:
    """`(multiset, fired, end_hash)` of ONE copy of `base` run `seasons` seasons with `who`'s choice
    suppressed at `when`. The multiset is over EVERY person's attempted acts (the act store), keyed
    `(actor, tick, lap, verb, opportunity, "executed" | "refused")`, the tick and lap being those the
    act was CHOSEN at; a refusal is `corpus_run.attempts`' (the one owner of the made/refused rule).
    `fired` is how many times the wrapper suppressed a call: 0 means the removal never happened and the
    reading is a replay's, not a removal's. `inner` (`None`: the chooser as `drive` builds it) is a
    `wrap_chooser` applied BENEATH the stamping one, handed the chooser with `.driver` and returning one
    (`seat_impact`'s seat, R04.c1): the multiset then reads the run the seat played."""
    stamps: dict = {}
    fired: list = []
    w = fork(base)
    stamp = _removing(who, when, stamps, fired)

    def wrap(ch):
        if inner is None:
            return stamp(ch)
        seated = inner(ch)
        seated.driver = ch.driver
        return stamp(seated)
    w, _d, bounds = drive(w.world_seed, seasons, "off", world=w, draw_seed=draw_seed, wrap_chooser=wrap)
    read_ = Counter()
    for a, _made, refused in attempts(w, len(bounds)):
        (tick, lap), _a = stamps.get(id(a), ((-1, -1), a))        # an act no chooser call returned (an army mustered at build, B22.32) stands at (-1, -1): before every season, identical in the replay and the removal
        read_[(a.actor, tick, lap, a.verb, opportunity_key(a.verb, subject_of(a), a.payload),
               "refused" if refused else "executed")] += 1
    return read_, len(fired), w.content_hash()


def _others(acts: Counter, who) -> Counter:
    """`acts` without person `who`'s keys (`who=None`: all of them)."""
    return Counter({k: n for k, n in acts.items() if who is None or k[0] != who})


def removal_arm(base, seasons: int, who: str, when: tuple) -> dict:
    """THE REMOVAL TEST (CLAUDE.md §4: the word and its definition). *Suppress one person's choice at
    one lap and count how many of the other persons' acts differ from the unperturbed copy.*

    ONE built world `base`, deep-copied (`fork`, as `draw_seed_arm` does), run `seasons` seasons through
    `drive` with the chooser wrapped (`drive(wrap_chooser=...)`) to return no scene for person `who`
    at `(tick, lap) == when` -- `when` is `(season index, lap index)`, the tick and `SeasonDriver.lap`
    (named `lap` since the rename `PCR-4`; a lap is one pass of the season's scene budget).
    Returns the multiset of the OTHER persons' `(actor, tick, lap, verb, opportunity, executed |
    refused)`; `chain_difference` of two such multisets is the acts that differ. `who=None` removes
    nobody and returns every person's acts. `base` is never run, so it stays unmutated; every draw is
    keyed `H(seed, tick, subject, purpose)`, so removing one choice shifts no other person's draw."""
    return _others(_removal_run(base, seasons, who, when)[0], who)


def citation_counts(acts: dict) -> Counter:
    """`{person: n}` over `read`'s `acts`: `n` is how many (act, antecedent act) pairs name an act of that
    person as a CROSS-person antecedent of another person's act, i.e. the actor of the most antecedents
    of other persons' acts is the person whose acts others' acts most answer. Counted per antecedent
    ACT, as `read` classes them (a cause Event of the same act twice is one antecedent), not per cause
    Event [ASSUMPTION: the act is the unit `read` already uses; revert: count the cross causes]."""
    out: Counter = Counter()
    for row in acts.values():
        for b in row["cross"]:
            if b in acts:
                out[acts[b]["actor"]] += 1
    return out


def most_cited(base, seasons: int = 1) -> tuple:
    """`(person, n)`: the person who is the actor of the most `Event.causes` antecedents of OTHER persons'
    acts in the unperturbed copy of `base`'s first `seasons` season(s) (`citation_counts`), ties by the
    smallest person id. A COHORT IS NEVER NAMED: since B10.60 a population forms none of the individual acts, so its removal changes nobody's later act (n = 0), and it is
    skipped here. `(None, 0)` when no individual's act has a cross-person antecedent. `base` is never run."""
    w, d, bounds = drive(base.world_seed, seasons, "off", world=fork(base))
    counts = {p: n for p, n in citation_counts(read(w.log, d.act_of, bounds)["acts"]).items() if not getattr(base.persons.get(p), "is_cohort", False)}
    if not counts:
        return None, 0
    who = min(counts, key=lambda p: (-counts[p], p))
    return who, counts[who]


def removal_verdict(res: dict, when: tuple) -> dict:
    """The two readings `--remove` ends on, over `removal_report`'s result and the lap removed at:
    `n` the OTHER persons' acts differing in the `removed` arm (the removed person's own acts are cut
    from both sides by `_others`, so none counts), `m` those of them chosen at a LATER `(season, lap)`
    than `when` (the same lap's differences are the within-lap order's, not a consequence), and `replay`
    the `replay` arm's differing, the control that MUST read 0: a replay above 0 voids `n` and `m`.

    WHAT IS EXPECTED. `replay` exactly 0 and the unwrapped hash equal to the unperturbed one are the two
    controls that read zero. `removed` is expected ABOVE 0 for a person who forms a scene at `when`
    (`fired` 1), and exactly 0 where the unperturbed copy shows him forming none. The `cohort` arm is NOT
    a zero control: it removes one more person and reads that removal's own consequences, which is why
    it is printed apart and carries no expectation of 0; `draw-seed` re-draws everybody and is the
    floor a single removal is read beside."""
    arm = res["arms"]["removed"]
    return {"n": arm["differing"],
            "m": sum(v for k, v in arm["by_lap"].items() if tuple(k) > tuple(when)),
            "replay": res["arms"]["replay"]["differing"]}


def removal_report(base, seasons: int, who: str, when: tuple, cohort) -> dict:
    """What `--remove` prints: the unperturbed copy, then each arm against it.
    `{"base_hash_before", "base_hash_after", "unperturbed": (acts, end hash), "unwrapped_hash", "arms"}`.
    `unwrapped_hash` is the end hash of a copy run through `drive` with no wrapper: the control that the
    wrapper perturbs nothing (it must equal the unperturbed copy's, else every figure is void). `arms`
    maps, in print order, `replay` (nobody removed, MUST read 0), `removed` (`who`), `cohort` (the named
    cohort person's choice, a SECOND removal read beside the first: it is not a zero control, see
    `removal_verdict`) and `draw-seed` (every person's chooser draw
    re-seeded, `--draw-seeds`' arm: the floor) to `{"acts", "differing", "persons", "by_lap", "fired",
    "hash", "who"}`. `differing` is the multiset difference (as `chain_difference`) over the persons
    other than the one removed; `by_lap` counts it per `(tick, lap)` of the act."""
    before = base.content_hash()
    ref, _f, ref_hash = _removal_run(base, seasons, None, when)
    plain = drive(0, seasons, "off", world=fork(base))[0].content_hash()
    out = {"base_hash_before": before, "unperturbed": (sum(ref.values()), ref_hash),
           "unwrapped_hash": plain, "arms": {}}
    specs = (("replay", None, None), ("removed", who, None), ("cohort", cohort, None),
             ("draw-seed", None, base.world_seed + 1))
    for name, gone, ds in specs:
        got, fired, h = _removal_run(base, seasons, gone, when, draw_seed=ds)
        a, b = _others(ref, gone), _others(got, gone)
        diff = {k: abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b) if a.get(k, 0) != b.get(k, 0)}
        by_lap = Counter()
        for k, n in diff.items():
            by_lap[(k[1], k[2])] += n
        out["arms"][name] = {"acts": sum(b.values()), "differing": sum(diff.values()),
                             "persons": len({k[0] for k in diff}), "by_lap": dict(sorted(by_lap.items())),
                             "fired": fired, "hash": h, "who": gone}
    out["base_hash_after"] = base.content_hash()
    return out


def _print_removal(base_seed: int, seasons: int, cap, when, res: dict) -> None:
    print(f"storybar --remove base-seed={base_seed} seasons={seasons} cap={cap} at={tuple(when)} "
          f"PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
    print(f"base world hash before={res['base_hash_before']} after={res['base_hash_after']} "
          f"({'unmutated' if res['base_hash_before'] == res['base_hash_after'] else 'MUTATED'})")
    n, h = res["unperturbed"]
    print(f"[unperturbed] acts={n} end_hash={h}")
    print(f"[control: drive with no wrapper] end_hash={res['unwrapped_hash']} "
          f"({'EQUAL' if res['unwrapped_hash'] == h else 'DIFFER'} to the unperturbed; DIFFER means "
          f"the wrapper perturbs the run and every figure below is void)")
    for name, r in res["arms"].items():
        who = f" {r['who']}" if r["who"] else ""
        removes = name in ("removed", "cohort")
        note = ("  NOT FIRED: the person was not asked at that lap; this is a replay's reading"
                if removes and not r["fired"] else "")
        print(f"[{name}{who}] differing={r['differing']} persons_affected={r['persons']} "
              f"fired={r['fired']} end_hash={r['hash']} "
              f"({'EQUAL' if r['hash'] == h else 'DIFFER'} to the unperturbed){note}")
        if r["by_lap"]:
            print("  by (season, lap): " + " ".join(f"{k}:{v}" for k, v in r["by_lap"].items()))
    v = removal_verdict(res, when)
    print(f"R-01.c  others' acts differing: {v['n']}  (replay {v['replay']})"
          f"{'' if v['replay'] == 0 else '  REPLAY NOT 0: every figure is void'}")
    print(f"R-02.b  differing at a later (season, round): {v['m']}")


def _print_draw_seeds(base_seed: int, seasons: int, cap, draw_seeds, res: dict) -> None:
    print(f"storybar --draw-seeds base-seed={base_seed} seasons={seasons} cap={cap} "
          f"draw-seeds={list(draw_seeds)} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
    print(f"base world hash before={res['base_hash_before']} after={res['base_hash_after']} "
          f"({'unmutated' if res['base_hash_before'] == res['base_hash_after'] else 'MUTATED'}) "
          f"ran at {res['fixtures']}")
    first = next(iter(res["runs"]), None)
    for ds, r in res["runs"].items():
        ch = r["chains"]
        longest = max((len(k) for k in ch), default=0)
        print(f"[draw {ds}] start_hash={r['start_hash']} acts={r['acts']} first_acts={sum(ch.values())} "
              f"depth={r['depth']} longest_chain={longest}")
        for k, n in sorted(ch.items(), key=lambda kv: (-len(kv[0]), kv[0])):
            if len(k) >= 2:
                print(f"  chain x{n}: {' > '.join(k)}")
        if ds != first:
            diff = chain_difference(res["runs"][first]["chains"], ch)
            same_depth = res["runs"][first]["depth"] == r["depth"]
            print(f"[draw {first} vs {ds}] chains {'EQUAL' if diff == 0 else 'DIFFER'} "
                  f"(differing={diff}); depth {'EQUAL' if same_depth else 'DIFFER'}")


# ---------------------------------------------------------------------------------------------------
# THE SEAT'S IMPACT (v16 S-R04.c1.01) -- does what the seated person picks change what OTHER people do in a later season, by more than the
# same two picks at a person holding no seat? Composed on the `--remove` reading (`_removal_run`'s act multiset, `_others`); no instrument of its own.
# The pick policies and the seat dispatch are `boot/chooser.py`'s (`take_reversed`, `seat_space`, `dispatching_chooser`).
# ---------------------------------------------------------------------------------------------------

def for_turns(policy: Callable[[Any], Sequence[int]], turns: int, w: Any) -> Callable[[Any], Sequence[int]]:
    """`policy` while `w.tick < turns` (his turn), `take_ranked` after it, so two arms differ only in the turn and a later season's differences are its consequences."""
    return lambda sheet: (policy if w.tick < turns else take_ranked)(sheet)


def seat_pair(base: Any, seasons: int = 1) -> tuple:
    """`(seat, control)` for `seat_impact` on the built world `base`: the person who holds an Office (`corpus_run.seats`) and the person who holds none,
    each the actor of the most cross-person antecedents of other persons' acts in `seasons` unperturbed season(s) (`citation_counts`, the
    `--remove` default's reading), cohorts skipped as `most_cited` skips them. So the seatless control is the strongest seatless person, not a quiet one.
    `None` where a class is empty. `base` is never run."""
    w, d, bounds = drive(base.world_seed, seasons, "off", world=fork(base))
    counts = citation_counts(read(w.log, d.act_of, bounds)["acts"])
    held = seats(base)
    best = lambda keep: min((p for p in counts if keep(p) and not base.persons[p].is_cohort), key=lambda p: (-counts[p], p), default=None)
    return best(lambda p: p in held), best(lambda p: p in base.persons and p not in held)


def seat_impact(base: Any, seat: str, control: str, seasons: int = 2, turns: int = 1,
                policies: tuple = (take_ranked, take_reversed)) -> dict:
    """THE SEAT-IMPACT READING. On ONE built world `base` (never run: every arm is a `fork`), four runs of `seasons` seasons, each read as
    `_removal_run`'s multiset of every person's attempted acts `(actor, tick, lap, verb, opportunity, executed | refused)`:
      * `plain` -- nobody seated, the shipped chooser;
      * `same` -- `seat` seated (`seat_space`) on `policies[0]` (`take_ranked`): the same policy as `plain`, so it MUST read 0 and an equal hash;
      * `seat` -- `seat` on `policies[1]` for his first `turns` season(s) (`for_turns`), `take_ranked` after;
      * `seatless` -- the same at `control`, a person who holds no Office (the control arm: any person's other choice moves others' acts).
    Each arm against `plain`: `differing` the OTHER persons' acts that differ (its seated person's own cut from both sides, `_others`), `later`
    those chosen at a tick `>= turns` (a season after his turn: consequences, not the turn's own same-season order), `own` his own acts that differ
    (0 means the policy changed nothing he did, and the arm is a replay), and its end `hash`. Writes nothing to `base`."""
    runs = {"plain": (None, None)}
    runs.update({"same": (seat, policies[0]), "seat": (seat, policies[1]), "seatless": (control, policies[1])})
    got: dict = {}
    for name, (who, policy) in runs.items():
        inner = None
        if who is not None:
            def inner(ch, who=who, policy=policy):
                w = ch.driver.w
                return dispatching_chooser(ch, {who: seat_space(w, for_turns(policy, turns, w))})
        got[name] = _removal_run(base, seasons, None, None, inner=inner)
    ref, _f, ref_hash = got["plain"]
    out = {"seat": seat, "control": control, "seasons": seasons, "turns": turns, "hash": ref_hash, "arms": {}}
    for name, (who, _p) in runs.items():
        if who is None:
            continue
        acts, _f, h = got[name]
        a, b = _others(ref, who), _others(acts, who)
        diff = {k: abs(a[k] - b[k]) for k in set(a) | set(b) if a[k] != b[k]}
        own = sum(abs(ref[k] - acts[k]) for k in set(ref) | set(acts) if k[0] == who and ref[k] != acts[k])
        out["arms"][name] = {"who": who, "differing": sum(diff.values()), "later": sum(n for k, n in diff.items() if k[1] >= turns),
                             "persons": len({k[0] for k in diff}), "own": own, "hash": h}
    return out


# ---------------------------------------------------------------------------------------------------
# B34's TWO GATE ARMS (v16 S-R04.c1.02; `16_PESSIMIST_GO_the_offer_names_what_is_held` gates 1 and 3, H-758's cite) as readings: what an offer names
# that its person could not know, and whether a person unheard of a goal-named seat's holder at build learns it later. Readers over the shipped run.
# ---------------------------------------------------------------------------------------------------

def _ids_named(c: Any) -> set:
    """The ids a candidate names: its `subject` and every string among its operands (a list's members too)."""
    out = {c.subject} if c.subject else set()
    for x in c.operands.values():
        if isinstance(x, str):
            out.add(x)
        elif isinstance(x, (list, tuple, frozenset, set)):
            out |= {y for y in x if isinstance(y, str)}
    return out


def closure(w: Any, p: Any) -> frozenset:
    """GATE 1's GENEROUS CLOSURE of what `p` could know (the source's): every id his own claims name (`person_q.ledger_names`, plus a claim's
    string `value`), both ends of every Tenure he is party to, and both ends of every Tenure on a thing he is party to a Tenure on (his household, his
    settlement). Closed Tenures included (generous). Observer-side: it reads `w.tenures`, which no person may."""
    from ..queries.person_q import ledger_names
    out = set(ledger_names(p.ledger)) | {c.value for c in p.ledger if isinstance(c.value, str)}
    things = {t.object for t in w.tenures if t.subject == p.id}
    out |= {x for t in w.tenures if p.id in (t.subject, t.object) or t.object in things for x in (t.subject, t.object)}
    return frozenset(out)


def outside_closure(seed: int, seasons: int = 2) -> dict:
    """GATE 1: over the shipped run of `build_realm(seed)` (`drive`, observed through `make_chooser`'s `watch`, which changes nothing packed),
    every offered row (the ranked candidates) naming a PERSON carried among its question's classed referents (`Question.classes`) who is outside the
    deliberating person's `closure`. Returns `{"rows", "deliberations", "occurrences", "askers", "named", "sources", "hash"}`: `occurrences` the
    gate's count (it asks 0), `askers`/`named` the distinct persons on each side, `sources` the occurrences by the question's `source`."""
    w = build_realm(seed)
    tally = {"rows": 0, "deliberations": 0, "occurrences": 0}
    askers, named, sources = set(), set(), Counter()

    def watch(p, q, ranked, _terms, _sampled):
        tally["deliberations"] += 1
        tally["rows"] += len(ranked)
        classed = {i for i, _c in getattr(q, "classes", ()) if i in w.persons and i != p.id}
        hits = [i for c in ranked for i in _ids_named(c) & classed]
        if not hits:
            return
        known = closure(w, p)
        for i in hits:
            if i not in known:
                tally["occurrences"] += 1
                askers.add(p.id)
                named.add(i)
                sources[q.source] += 1
    drive(seed, seasons, "off", world=w, watch=watch)
    return {**tally, "askers": sorted(askers), "named": sorted(named), "sources": dict(sources), "hash": w.content_hash()}


def holder_news(seed: int, seasons: int = 2) -> dict:
    """GATE 3's 'LEARNS LATER' HALF: over the shipped run of `build_realm(seed)` (`drive`), the (person, seat) pairs over every seat a loaded
    goal's `seat_holders` lists (`boot/realm.py::goal_named_seats`) whose person holds no claim naming a holder (`person_q.holders_named`, the reader
    the goal's referents are) at build, and how many of those whose person still lives hold one after `seasons`; the goal-named seats' `hold`s opened
    or closed in the run; and the gate's own form, the persons with a live `commit` to a `seat_holders` goal unheard on every seat of it at build,
    and how many of them have heard by the end."""
    from ..boot.realm import goal_named_seats
    from ..queries.person_q import holders_named
    w = build_realm(seed)
    named = goal_named_seats(w)
    heard = lambda pid, seat: bool(holders_named(w.persons[pid].ledger, seat))
    goals: dict = {}
    for seat, gids in named.items():
        for g in gids:
            goals.setdefault(g, set()).add(seat)
    askers = lambda: {(t.subject, t.object) for t in w.tenures if t.kind == "commit" and t.live and t.object in goals and t.subject in w.persons}
    unheard = {(pid, s) for pid in w.persons for s in named if not heard(pid, s)}
    gate = {(pid, g) for pid, g in askers() if not any(heard(pid, s) for s in goals[g])}
    holds = {t.id for t in w.tenures if t.kind == "hold" and t.live and t.object in named}
    pairs = len(w.persons) * len(named)
    drive(seed, seasons, "off", world=w)
    living = {(pid, s) for pid, s in unheard if pid in w.persons}
    now = {t.id for t in w.tenures if t.kind == "hold" and t.live and t.object in named}
    return {"pairs": pairs, "seats": len(named), "unheard": len(unheard), "living": len(living),
            "learned": sum(heard(pid, s) for pid, s in living),
            "opened": len(now - holds), "closed": len(holds - now),
            "gate_unheard": len(gate), "gate_learned": sum(any(heard(pid, s) for s in goals[g]) for pid, g in gate if pid in w.persons),
            "hash": w.content_hash()}


# ---------------------------------------------------------------------------------------------
# THE GATE BLOCK (B38.71, `30_WR_E` §4): clauses C7 to C13 beside C0 to C6. Each line is a reading and whether it meets the clause's text, or `n/a` with its reason.
# ---------------------------------------------------------------------------------------------

#: C8's ten: E-13's six means, S-33, S-34, E-08 and the petition's intensified stage (`30_WR_E` §4). `S-34` and the petition's stage have no shape in `SHAPES` and read `n/a`; S-33 reads `n/a` while a kind of its
#: beats has no emitter. THREE of the ten at two seeds or more, and executed acts per person-season at least HALF the free arm's [ASSUMPTION; Jordan to correct: three of ten; a half] (`V12_FOR_JORDAN.md` J-08, the row's own tag).
C8_ITEMS = tuple(f"E-13/{m}" for m in MEANS) + ("S-33", "S-34", "E-08", "petition-intensified")
C8_ITEMS_NEEDED, C8_SEEDS_NEEDED, C8_SHARE = 3, 2, 0.5
#: The story counts that must read 0 in the entrenched arm: C8's control of the control (the pin is real).
C8_ZERO = ("S-43/S-44", "E-02")


def _c8_count(item: str, res: dict) -> Optional[int]:
    """One C8 item's count over one seed's `stories` return, or `None` where it cannot be read (no shape, or a shape that prints `n/a (no emitter)`)."""
    if item.startswith("E-13/"):
        got = res.get("E-13")
        return None if got is None else sum(1 for i in got if i.variant == item.split("/", 1)[1])
    got = res.get(item)
    return None if got is None else len(got)


def clause_c8(held: dict, free: dict, seeds, seasons: int) -> str:
    """C8, a held world still moves (A-80), over `compare`'s two arm results (`held` the entrenched arm, `free` the other): the ITEMS of `C8_ITEMS` above 0 at `C8_SEEDS_NEEDED` seeds or more, executed acts per
    person-season against the free arm's, and the controls `C8_ZERO` (0 in the held arm). A fail names which part. Reads only."""
    above, na = [], []
    for item in C8_ITEMS:
        counts = [_c8_count(item, held["seeds"][sd]["stories"]["res"]) for sd in seeds]
        if all(c is None for c in counts):
            na.append(item)
        elif sum(1 for c in counts if c) >= C8_SEEDS_NEEDED:
            above.append(item)
    rate = lambda r: sum(sum(r["seeds"][sd]["verbs"].values()) for sd in seeds) / (sum(r["seeds"][sd]["persons"] for sd in seeds) * seasons)
    h, f = rate(held), rate(free)
    zero = {k: sum(len(held["seeds"][sd]["stories"]["res"].get(k) or ()) for sd in seeds) for k in C8_ZERO}
    fails = ([f"{len(above)} of {len(C8_ITEMS)} above 0 at {C8_SEEDS_NEEDED}+ seeds (needs {C8_ITEMS_NEEDED})"] if len(above) < C8_ITEMS_NEEDED else []) \
        + ([f"executed per person-season {h:.3f} under {C8_SHARE} of the free arm's {f:.3f}"] if h < C8_SHARE * f else []) + [f"control {k} reads {n}, not 0" for k, n in zero.items() if n]
    return (f"C8 a held world still moves ({len(seeds)} seeds): above 0 at {C8_SEEDS_NEEDED}+ seeds {len(above)} of {len(C8_ITEMS)} [{', '.join(above) or 'none'}; n/a: {', '.join(na) or 'none'}]; "
            f"executed acts per person-season {h:.3f} entrenched, {f:.3f} free (ratio {h / f if f else float('nan'):.2f}, floor {C8_SHARE}); controls {', '.join(f'{k}={n}' for k, n in zero.items())} (must be 0) "
            f"-> {'FAILS: ' + '; '.join(fails) if fails else 'meets the clause'}")


def gate_lines(res: list, arms, seeds, seasons: int, with_null: bool) -> list:
    """The gate block of `--stories` (B38.71): C7 to C13, one line each, `res` being `compare`'s return. A clause whose input does not exist in the tree prints `n/a` and says which."""
    out = ["gate (B38.71, clauses C7 to C13 beside C0 to C6):"]
    out.append(f"C7 it compounds: read per LOOP row by `--cascade <id> --draw-seeds <eight> --seasons 2` (a fork lift needs draw seeds, so it is not run in this block); keyed rows: {', '.join(CASCADES)}")
    if "entrenched" in arms and len(arms) == 2 and arms[0] != arms[1]:
        i = arms.index("entrenched")
        out.append(clause_c8(res[i], res[1 - i], seeds, seasons))
    else:
        out.append("C8 a held world still moves: n/a (needs `--arms off entrenched --stories`)")
    if with_null:
        reads = [(arm_res["arm"], sum(sum(sd["null"]["null"].values()) for sd in arm_res["seeds"].values()), sum(sd["null"]["total"] for sd in arm_res["seeds"].values())) for arm_res in res]
        bad = [a for a, n, _ in reads if n]
        out.append("C9 no scene is still: " + "; ".join(f"arm {a} null={n} of {t} acts" for a, n, t in reads)
                   + f" -> {'zero asserted: holds' if not bad else 'FAILS the asserted zero on ' + ', '.join(bad) + ' (a count above 0 once the `30_WR_D` section 3 carriers have landed; armed at B38.99)'}")
    else:
        out.append("C9 no scene is still: n/a (run with `--null-scenes`)")
    out.append("C10 the pull is felt and resisted: n/a (arms `custom_off` and `custom_on` and shape E-10 are not built: `30_WR_G`, B38.23 is deferred)")
    out.append("C11 an era can end, and not on a timer: n/a (E-11 has no reader: `world_q.era_turns` is not in the tree, so a RULE turn cannot be counted)")
    out.append("C12 strands stay several and conclude: by reference, read by `strife --strands` (its strands block and its `strand_links: all` control); not recomputed here")
    out.append("C13 regimes are more than one, and move: n/a (`--regimes` is not built: B38.18 is deferred)")
    return out


# ---------------------------------------------------------------------------------------------
# CLI.
# ---------------------------------------------------------------------------------------------

def _fmt(r: dict) -> str:
    c = r["classes"]
    return (f"acts={r['acts']} cross={c['cross']} own={c['own']} world={c['world']} "
            f"none={c['none']} cross_share={100 * r['cross_share']:.1f}% "
            f"depth={r['depth']} max_depth={r['max_depth']}")


def _fmt_exec(r: dict) -> str:
    return (f"acts={r['acts']} executed={r['executed']} with_exec_cross={r['with_cross']} "
            f"exec_share={100 * r['share']:.1f}% exec_depth={r['depth']} "
            f"refused={r['refused']} refused_depth>=2={r['refused_deep']} graded_losses={r['graded']} "
            f"| default: depth>=2={r['deep']} cross={r['cross']} "
            f"cross_share={100 * r['cross_share']:.1f}%")


def _fmt_closes(s: int, c: dict) -> str:
    """`closes season=<s> by_act=<n> by_clock=<n> (term=<n> threshold=<n>) | <kind=n, ...>` (B36.04): the endings of
    season `s` by whether an act or the season's clock made them (`corpus_run.closes`, the one owner)."""
    kinds = Counter(c["by_act"]) + Counter(c["by_clock"])
    tail = ", ".join(f"{k}={n}" for k, n in sorted(kinds.items())) or "none"
    return (f"closes season={s} by_act={sum(c['by_act'].values())} by_clock={sum(c['by_clock'].values())} "
            f"(term={c['term']} threshold={c['threshold']}) | {tail}")


def _fmt_est(e: dict) -> str:
    return "  ".join(f"{name} pairs={s['pairs']} mean={s['mean']:.3f} min={s['min']:.3f} "
                     f"max={s['max']:.3f} distinct={s['distinct']}" for name, s in e.items())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base-seed", type=int, nargs="+", required=True, metavar="S",
                    help="the realm's seed; with --remove several may be named and each is run in turn, "
                         "printing its own report; every other mode takes exactly one")
    ap.add_argument("--n", type=int, help="seeded realms per arm (required without --draw-seeds)")
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--arms", nargs="+", choices=ARMS,
                    help=f"two forcing arms to compare, or one to read alone; built: {', '.join(ARMS)} "
                         f"(required without --draw-seeds)")
    ap.add_argument("--cap", type=int, default=None,
                    help="build_realm's cast cap; omitted = build_realm's own None, the full realm")
    ap.add_argument("--overlaps", action="store_true",
                    help="after each seed print the overlaps block (`overlaps`, B36.13): G1 to G4 `n/a (no reader)` until their readers land (then `reader landed; count not built` until B38 counts them), G5 (executed acts whose "
                         "occasion is a told claim, by commensurate(hearer, last teller) as the season stood), G6 (conviction.moved Events seen in another's ledger), "
                         "closes by act and by clock, then the occasion of the strife verbs, world Event -> executed act and the reign; a reading, no bar. Takes --n and --arms")
    ap.add_argument("--situations", action="store_true",
                    help="after each season's lines print the situations block (B36.05): `open=<n by kind> opened=<n> gone=<n>` "
                         "(`situations`: seats, matters, custody and wars stamped for two or more persons), `motion=<condition.worn "
                         "Events that moved a Site> crossings=<condition.band_crossed>` and `idle=<persons with no executed act> of "
                         "<persons> idle_two=<idle two seasons running>`; a reading, no bar. Takes --n and --arms")
    ap.add_argument("--control", choices=CONTROLS, default="none",
                    help="`none` is the shipped realm (today's reading). `flat` (B36.05, the character ablation) runs the realm "
                         "BESIDE the shipped one with every person flattened to the realm mean and the goals file read as empty "
                         "(`drive_control`), printing every reading for both and, per seed, whether the two end hashes differ. "
                         "Takes --n and --arms")
    ap.add_argument("--strands-life", action="store_true",
                    help="after each season print `strands-life`: the strands dormant (open in the world, held open by no living person) and revived "
                         "(dormant a season before, a new move since) and the open strands per rung kind (B38.64, `strand_life`); a reading, no bar. "
                         "Takes --n and --arms")
    ap.add_argument("--executed-only", action="store_true",
                    help="beside each current line print the executed reading (acts none of whose "
                         "Events is a refusal kind, cross antecedents cut to executed acts, depth "
                         "recomputed along them), and one `executed seed=` total line per seed so "
                         "single-seed runs can be summed; the current lines print as without it. "
                         "Not with --draw-seeds")
    ap.add_argument("--draw-seeds", type=int, nargs="+", metavar="D",
                    help="instead of the arm comparison: build_realm(--base-seed) ONCE, deep-copy it "
                         "per draw seed D, and vary only the chooser's draw (see `draw_seed_arm` for "
                         "the two residues); prints the chain-depth distribution and the verb-chain "
                         "multiset per draw seed. Takes no --n or --arms")
    ap.add_argument("--remove", metavar="PERSON", nargs="?", const=MOST_CITED,
                    help="the removal test: suppress PERSON's choice at one lap (--at; the first when "
                         "omitted) on ONE built world, and count how many of the OTHER persons' acts "
                         "differ from the unperturbed copy. With no PERSON it takes the person who is "
                         "the actor of the most antecedents of other persons' acts in the unperturbed "
                         "copy's first season (ties by person id) and prints the name. Prints the "
                         "acts differing, the persons affected and the (season, lap) of each, beside "
                         "controls: replay (nobody removed, MUST read 0), a cohort's choice (a second "
                         "removal, expected above 0, not a zero control), and the chooser's draw "
                         "re-seeded for everybody (`--draw-seeds`' arm, the floor); it ends on two "
                         "lines, `R-01.c` (the others' acts differing, beside the replay) and "
                         "`R-02.b` (those at a later lap). Takes no --n or --arms; one arm is a "
                         "full copy of the run")
    ap.add_argument("--seat-impact", action="store_true",
                    help="the seat-impact reading (S-R04.c1.01): per --base-seed, the most-cited office holder and the most-cited person "
                         "holding no Office, then `seat_impact` over --seasons seasons (policy A `take_ranked`, policy B `take_reversed` in "
                         "season 0): the others' later acts differing, beside the same-policy arm (reads 0) and the seatless arm. JSON")
    ap.add_argument("--gate-arms", action="store_true",
                    help="B34's two unmet gate arms (S-R04.c1.02) per --base-seed over --seasons seasons: `outside_closure` (gate 1) and "
                         "`holder_news` (gate 3's 'learns later'). JSON")
    ap.add_argument("--at", type=int, nargs=2, metavar=("SEASON", "LAP"),
                    help="with --remove: the (season index, lap index) whose choice is suppressed")
    ap.add_argument("--null-scenes", action="store_true",
                    help="instead of the arm comparison: run one realm per --base-seed under the shipped "
                         "arm and print, per seed and per season and pooled, how many acts left no "
                         "durable write (`null_scenes`, which owns the definition): `null_scenes "
                         "total=<n> null=<n> | <verb/class=n, ...>`. A reading, never a threshold. "
                         "Takes no --n, --arms, --draw-seeds, --remove or --executed-only; several "
                         "--base-seed values may be named. With --n and --arms it is instead the arm comparison's own block: `null_scenes` per arm and seed, read by clause C9 (B38.71)")
    ap.add_argument("--stories", action="store_true",
                    help="after each seed print the story count (B36.14, `stories`): per shape the count and the variants of its instances, the stories counted (`story_count`), and the first instance "
                         "of each shape rendered by `chronicle.render`; after the seeds the pooled rows (seeds with one or more, variant shares). With two arms, a line saying whether their counts are "
                         "equal. B38.71 adds shapes E-01 to E-13 (E-07, E-09, E-10 and E-11 listed by reference or `n/a`) to each block and, after the arms, the gate block C7 to C13 (`gate_lines`; C8 needs `--arms off entrenched`, C9 `--null-scenes`). "
                         "A reading, no bar; nothing prints without it. Takes --n and --arms")
    ap.add_argument("--world", choices=("realm", "valley"), default="realm",
                    help="the world the arms run: `realm` (`build_realm`, the default) or `valley` (`harness/valley.py::build`, a fixture, not canon; --cap is not read). Takes --n and --arms")
    ap.add_argument("--pin-rolls", metavar="BAND", choices=("Overwhelming", "Success", "Partial", "Failure"),
                    help="HARNESS ONLY, clause C6's planted failure (`pin_rolls`): every graded draw of the run reads BAND, wrapping the ladder (`degree_from_net`) and not the `Draw`, which never sees an "
                         "obstacle. Takes --n and --arms")
    ap.add_argument("--null", action="store_true",
                    help="with --stories: also count the shapes over the log with every node's causes re-drawn by `edge_null` (`redrawn`, seeded by the world's seed); a shape that reads as often there "
                         "as on the log is coincidence of kinds, not a link")
    ap.add_argument("--cascade", metavar="LOOP",
                    help=f"the fork lift (B38.71, `fork_lift`) of one LOOP row of `hole_register.yaml` keyed in `CASCADES` ({', '.join(CASCADES)}): build --base-seed's realm once, fork it per --draw-seeds D, run each --seasons W seasons "
                         "(at least 2: a is read in the first, b in the rest), group the forks by whether the row's first Event occurred, and print P(b | a) / P(b | not a) against its leave-one-fork-out spread. "
                         "--draw-seeds and --seasons are required and have no default; takes no --n or --arms")
    ap.add_argument("--seat", metavar="PID",
                    help="with --stories: the same shapes over one person's ledger (`stories`' `seat`): a beat counts only if PID holds a claim deposited from it")
    args = ap.parse_args(argv)

    standalone_null = args.null_scenes and args.arms is None          # B38.71: with --arms, --null-scenes is the comparison's own block
    if args.at is not None and args.remove is None:
        ap.error("--at belongs to --remove")
    if (args.situations or args.control != "none") and (standalone_null or args.remove is not None or args.draw_seeds is not None):
        ap.error("--situations and --control belong to the arm comparison (--n, --arms)")
    if (args.null or args.seat is not None) and not args.stories:
        ap.error("--null and --seat belong to --stories")
    if (args.stories or args.world != "realm" or args.pin_rolls is not None) and (standalone_null or args.remove is not None or args.draw_seeds is not None):
        ap.error("--stories, --world and --pin-rolls belong to the arm comparison (--n, --arms)")
    if args.world == "valley" and args.control != "none":
        ap.error("--world valley takes no --control (the flat control rebuilds the realm)")
    if args.pin_rolls is not None and args.arms is not None and "entrenched" in args.arms:
        ap.error("--pin-rolls and the entrenched arm both pin the ladder: name one")
    if args.remove is None and not standalone_null and not (args.seat_impact or args.gate_arms) and len(args.base_seed) != 1:
        ap.error("several --base-seed values belong to --remove and --null-scenes; every other mode "
                 "takes one")
    if args.cascade is not None:
        if args.cascade not in CASCADES:
            ap.error(f"--cascade {args.cascade!r} is no keyed LOOP row; keyed: {', '.join(CASCADES)}")
        if args.draw_seeds is None:
            ap.error("--cascade needs --draw-seeds: the fork lift has no default for the draw seeds, and none for the window (--seasons)")
        if args.n is not None or args.arms is not None or args.null_scenes or args.remove is not None or args.executed_only:
            ap.error("--cascade takes no --n, --arms, --null-scenes, --remove or --executed-only")
        if len(set(args.draw_seeds)) != len(args.draw_seeds):
            ap.error("--draw-seeds names a seed twice: the run is keyed by draw seed, so the repeat would silently collapse into one")
        if args.seasons < 2:
            ap.error("--cascade reads a in the first season and b in the seasons after it: --seasons is at least 2")
        c = CASCADES[args.cascade]
        res = fork_lift(build_realm(args.base_seed[0], args.cap), c.before, args.seasons, args.draw_seeds, c.a, c.b)
        print("\n".join(cascade_lines(args.cascade, args.base_seed[0], args.seasons, args.draw_seeds, res)))
        return 0
    if standalone_null:
        if args.n is not None or args.arms is not None or args.draw_seeds is not None \
                or args.remove is not None or args.executed_only:
            ap.error("--null-scenes takes no --n, --arms, --draw-seeds, --remove or --executed-only")
        print(f"storybar --null-scenes base-seeds={args.base_seed} seasons={args.seasons} cap={args.cap} "
              f"PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
        got = {seed: null_by_season(seed, args.seasons, args.cap) for seed in args.base_seed}
        for seed, (per, whole) in got.items():
            for s, r in enumerate(per):
                print(f"[seed {seed}] season {s}: {null_line(r)}")
            print(f"[seed {seed}] all seasons: {null_line(whole)}")
        if len(got) > 1:
            for s in range(args.seasons):
                print(f"[pooled] season {s}: {null_line(pool_null(per[s] for per, _ in got.values()))}")
            print(f"[pooled] all seasons: {null_line(pool_null(whole for _, whole in got.values()))}")
        return 0
    if args.seat_impact or args.gate_arms:
        if args.remove is not None or args.null_scenes or args.n is not None or args.arms is not None or args.draw_seeds is not None \
                or args.executed_only:
            ap.error("--seat-impact and --gate-arms take no --remove, --null-scenes, --n, --arms, --draw-seeds or --executed-only")
        if args.gate_arms and args.cap is not None:
            ap.error("--gate-arms reads the full realm (B34's gate arms are stated on it): it takes no --cap")
        for seed in args.base_seed:
            if args.seat_impact:
                base = build_realm(seed, args.cap)
                seat, control = seat_pair(base)
                print(json.dumps({"seed": seed, "seat": seat, "control": control,
                                  "seat_impact": seat_impact(base, seat, control, seasons=args.seasons)}, default=str))
            if args.gate_arms:
                print(json.dumps({"seed": seed, "outside_closure": outside_closure(seed, args.seasons),
                                  "holder_news": holder_news(seed, args.seasons)}, default=str))
        return 0
    if args.remove is not None:
        if args.n is not None or args.arms is not None or args.draw_seeds is not None \
                or args.executed_only:
            ap.error("--remove takes no --n, --arms, --draw-seeds or --executed-only")
        when = tuple(args.at) if args.at is not None else (0, 0)
        for seed in args.base_seed:
            base = build_realm(seed, args.cap)
            who = args.remove
            if who == MOST_CITED:
                who, cited = most_cited(base)
                if who is None:
                    ap.error(f"--base-seed {seed}: no act of the first season has a cross-person "
                             f"antecedent, so no person is the most cited; name one")
                print(f"storybar --remove names {who}: the actor of {cited} antecedents of other "
                      f"persons' acts in the unperturbed first season (base-seed={seed})")
            elif who not in base.persons:
                ap.error(f"--remove {who!r} is not a person of the realm built from --base-seed {seed}")
            cohort = next((p for p in sorted(base.persons)
                           if p.startswith(COHORT_PREFIX) and p != who), None)
            _print_removal(seed, args.seasons, args.cap, when,
                           removal_report(base, args.seasons, who, when, cohort))
        return 0

    if args.pin_rolls is None:
        return _compare_cli(ap, args)
    with pin_rolls(args.pin_rolls):
        return _compare_cli(ap, args)


def _compare_cli(ap, args) -> int:
    """`main`'s draw-seed arm and arm comparison, run inside `--pin-rolls`' context where it is given."""
    base_seed = args.base_seed[0]

    if args.draw_seeds is not None:
        if args.n is not None or args.arms is not None:
            ap.error("--draw-seeds takes no --n or --arms")
        if args.executed_only:
            ap.error("--draw-seeds takes no --executed-only")
        if len(set(args.draw_seeds)) != len(args.draw_seeds):
            ap.error("--draw-seeds names a seed twice: the run is keyed by draw seed, so the repeat "
                     "would silently collapse into one")
        res = draw_seed_arm(build_realm(base_seed, args.cap), args.seasons, args.draw_seeds)
        _print_draw_seeds(base_seed, args.seasons, args.cap, args.draw_seeds, res)
        return 0
    missing = [f for f, v in (("--n", args.n), ("--arms", args.arms)) if v is None]
    if missing:
        ap.error(f"the following arguments are required: {', '.join(missing)}")

    if len(args.arms) > 2:
        ap.error("--arms names one arm or two")
    seeds = list(range(base_seed, base_seed + args.n))
    print(f"storybar seeds={seeds[0]}..{seeds[-1]} seasons={args.seasons} arms={list(args.arms)} "
          f"cap={args.cap} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
    if args.world != "realm" or args.pin_rolls is not None or args.null or args.seat is not None:
        print(f"storybar world={args.world} pin-rolls={args.pin_rolls} null={args.null} seat={args.seat}")
    hashes: dict = {}
    for control in (("none", "flat") if args.control == "flat" else ("none",)):
        res = compare(args.arms, seeds, args.seasons, args.cap, executed=args.executed_only, with_overlaps=args.overlaps, control=control,
                      with_situations=args.situations, with_stories=args.stories, seat=args.seat, null=args.null, world=args.world,
                      with_hash=args.control == "flat", strands_life=args.strands_life, with_null=args.null_scenes)
        tag = "" if control == "none" else f" {control}"
        for i, arm_res in enumerate(res):
            arm = arm_res["arm"]
            for seed, sr in arm_res["seeds"].items():
                print(f"[arm {i}:{arm}{tag}] seed={seed} resolved={sr['resolved']} unread={sr['unread']} {_fmt_turns(sr['turns'])}")
                for s, (this, cum) in enumerate(sr["per_season"]):
                    print(f"  season {s}: {_fmt(this)}")
                    print(f"  through {s}: {_fmt(cum)}")
                    if args.executed_only:
                        ex_this, ex_cum = sr["executed_per_season"][s]
                        print(f"  executed season {s}: {_fmt_exec(ex_this)}")
                        print(f"  executed through {s}: {_fmt_exec(ex_cum)}")
                    print(f"  estimates {s}: {_fmt_est(sr['estimates'][s])}")
                    print(f"  {_fmt_closes(s, sr['closes'][s])}")
                    if args.situations:
                        print("\n".join(f"  {l}" for l in _fmt_situations(sr["situations"][s])))
                    if args.strands_life:
                        print(life_lines(sr["life"])[s])
                if args.executed_only:
                    print(f"[arm {i}:{arm}{tag}] executed seed={seed} total: {_fmt_exec(sr['executed_total'])}")
                if args.overlaps:
                    print(f"[arm {i}:{arm}{tag}] overlaps seed={seed}")
                    print("\n".join(overlap_lines(sr["overlaps"])))
                if args.stories:
                    sd = sr["stories"]
                    print(f"[arm {i}:{arm}{tag}] stories seed={seed}{'' if args.seat is None else f' seat={args.seat}'} count={sd['count']}")
                    print("\n".join(story_lines(sd["res"]) + listed_lines()))
                    if sd["null"] is not None:
                        print(f"[arm {i}:{arm}{tag}] stories null (edge_null, seed {seed}) seed={seed} count={story_count(sd['null'])}")
                        print("\n".join(story_lines(sd["null"])))
                    for sid, text in sd["seen"].items():
                        print(f"[arm {i}:{arm}{tag}] instance {sid} seed={seed}")
                        print("\n".join(f"    {l}" for l in text.splitlines()))
                if args.null_scenes:
                    print(f"[arm {i}:{arm}{tag}] seed={seed} {null_line(sr['null'])}")
                if args.control == "flat":
                    print(f"[arm {i}:{arm}{tag}] hash seed={seed} {sr['hash']}")
                    hashes[(control, i, seed)] = sr["hash"]
            for s, (this, cum) in enumerate(arm_res["pooled"] if len(seeds) > 1 else ()):
                print(f"[arm {i}:{arm}{tag}] pooled season {s}: {_fmt(this)}")
                if args.executed_only:
                    ex_this, ex_cum = arm_res["executed_pooled"][s]
                    print(f"[arm {i}:{arm}{tag}] pooled executed season {s}: {_fmt_exec(ex_this)}")
                print(f"[arm {i}:{arm}{tag}] pooled through {s}: {_fmt(cum)}")
                if args.executed_only:
                    print(f"[arm {i}:{arm}{tag}] pooled executed through {s}: {_fmt_exec(ex_cum)}")
            if args.null_scenes and len(seeds) > 1:
                print(f"[arm {i}:{arm}{tag}] pooled {null_line(pool_null(sr['null'] for sr in arm_res['seeds'].values()))}")
            if args.stories and len(seeds) > 1:
                got = [sr["stories"] for sr in arm_res["seeds"].values()]
                print(f"[arm {i}:{arm}{tag}] pooled stories seeds={len(seeds)} count={sum(g['count'] for g in got)}")
                print("\n".join(story_pool([g["res"] for g in got]) + listed_lines()))
                if args.null:
                    print(f"[arm {i}:{arm}{tag}] pooled stories null count={sum(story_count(g['null']) for g in got)}")
                    print("\n".join(story_pool([g["null"] for g in got])))
        if len(res) == 2:
            equal = res[0]["pooled"] == res[1]["pooled"]
            print(f"arms {args.arms[0]} vs {args.arms[1]}{tag}: "
                  f"{'EQUAL' if equal else 'DIFFER'} on every pooled season reading")
            if args.stories:
                same = all({k: (None if v is None else len(v)) for k, v in res[0]["seeds"][sd_]["stories"]["res"].items()}
                           == {k: (None if v is None else len(v)) for k, v in res[1]["seeds"][sd_]["stories"]["res"].items()} for sd_ in seeds)
                print(f"arms {args.arms[0]} vs {args.arms[1]}{tag}: {'EQUAL' if same else 'DIFFER'} on every shape's story count at every seed")
            for seed, dn in res[0]["distance"].items():
                print(f"verb-count L1 seed={seed} {args.arms[0]} vs {args.arms[1]}{tag}: distance {dn['arms']}" + (f" · noise {dn['noise']}" if "noise" in dn else ""))
    if args.stories and args.control == "none":
        print("\n".join(gate_lines(res, list(args.arms), seeds, args.seasons, args.null_scenes)))
    for (control, i, seed), h in hashes.items():
        if control == "flat":
            print(f"control flat vs none: seed={seed} hash {'EQUAL' if h == hashes[('none', i, seed)] else 'DIFFERS'} (arm {i}:{args.arms[i]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
