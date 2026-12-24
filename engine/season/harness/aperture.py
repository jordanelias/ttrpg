"""`harness.aperture` — THE APERTURE RE-MEASUREMENT, RUN ON THE POPULATED REALM (plan position `★`).

**WHAT "APERTURE" MEANS HERE**, defined where it is invoked (`CLAUDE.md` §4): *the verbs open to a
person*, measured as a FUNNEL rather than as one number, because each stage is closed by a
different owner and a single count hides which one closed it:

    eligible   `person_side_eligible(p, row)` — §F1 clause 2, the PERSON-SIDE gate, read on the
               built world before the season runs
    formed     the verb appeared in `opening_set(p, v, q, fx)` at one of the person's own
               deliberations during the season
    offered    formed AND in `resolvable_verbs()` — `make_chooser`'s own `verbs=` filter, so the
               set the ranking actually sees
    attempted  an Act by this person with this verb entered RESOLVE -- the ACT STORE (`w.acts`,
               read by `corpus_run.attempts`), which holds a contested act refused at admission
               that never reaches the fold (`SeasonDriver.resolved`)
    executed   `corpus_run.attempts`'s `made`: the act's row's `emits:` Event is in the log. An act refused
               AT ADMISSION whose refusal kind is also an `emits:` kind (`finding.none` on `examine` and
               `research`) reads executed too and is also `both`: `ex` counts
               acts that emitted a declared kind, not completions, and `ex - both` is an execution that
               is no refusal
    refused    `corpus_run.attempts`'s `refused`: its `emits_on_refusal:` Event is in the log
    graded     `corpus_run.graded_loss`: a LOST contest, whose refusal-kind Event is also an `emits:`
               kind and carries degree `Failure` -- counted in `both`, never a refusal in the sense
               of a failed `requires`

The CONTROL line still compares `populated.run`'s `acts` with `len(d.resolved)`, the fold set: the
two arms share that owner, and the act-store reading is a different quantity.

**WHY EACH REFUSAL REFUSED (REM-11).** `refused` says an act drew a refusal kind, not which clause
refused it. Four further blocks are read off the same run, each keyed on the ACT (`d.act_of`: Event
id -> Act, the driver's own map), never on a trace row's `act` column, which is unreliable for WRITE
and GAP rows:

    DECIDING READ     per verb, one reason per refused act: `clause:<name>` where the row keys
                      `emits_on_refusal` by clause (`VerbRow.refusals_by_clause`), else
                      `last-read <predicate>=<value>` (the LAST `Event.observed` read, which is not
                      always the one that decided -- `AllOf` reads past an UNKNOWN), `no-read` when
                      the Event carries none, `graded-loss` for a contest that ran and was lost
    POST-ADMISSION    a refusal Event whose every recorded read passed: `evaluate` replayed over the
                      Event's own `observed` (`_Replay`) returns True, so the act cleared its
                      `requires` and was refused at the counterparty or write clause
    NEVER EMITTED     `EMITTED_KINDS` together with the write matrix's `emits:` column, minus the kinds
                      in the log
    EMITTED KINDS     one count line per kind in the log: Events, and the distinct acts they came from

**WHY IT EXISTS.** The plan's `★` names two gaps and fills neither
(`workplans/2026-09-18-governance-settlement-behaviour-plan_part2.md`, *"★ — APERTURE
RE-MEASUREMENT"*). Gap (1): nothing ran the POPULATED realm for formability or execution —
`corpus_run` and `register --requirements` score the 143-case corpus, and
`test_the_generic_remit_seats_every_office_and_unblocks_the_nine` says so in its own docstring.
This module is that instrument, and the plan makes building it the gate's first step. Gap (2): the
figures it is compared against are 2026-09-17 values; this re-takes them, it never re-cites them.

**THE FALSIFIER IT IS BUILT AGAINST** (the plan's own): *a single flat "N of 38 unformable"
reported — that is the category error `13b` exposed.* So nothing here reports one number over the
verb table. Every figure is per HOLDER, per SOURCE, per VERB or per aggregation RULE, and the
unformable set is split into the verbs NOBODY can form (a property of the row) and the verbs a
particular seat withholds (a property of the holder).

**THE CONTROL, AND WHY THESE ARE `harness.populated 1`'s NUMBERS AND NOT A LOOK-ALIKE'S.** The
measured arm runs the season through its own driver, because it has to watch the chooser and the
barrier. So every run also builds a SECOND world from the same seed and runs it through
`populated.run` — the owner, untouched — and `measure` reports whether the two end in the same
`World.content_hash()` with the same act count. Equal hashes mean the instrumentation observed the
season without moving it (`opening_set`, `assemble` and `aggregate_questions` are person-side and
pure, and this proves it rather than assuming it), and that the numbers below ARE the populated
season's. Claims by source are taken from the control arm's own `populated.run` output for the same
reason: that figure has one owner and this module does not re-count it.

**THE STR-4 ARM.** `RULINGS.yaml` STR-4 rests on *"distinct verbs reached is 28 under every
aggregation rule"*, measured as a static snapshot on `build_realm(0, 12)`. Here the same question is
asked AT EVERY REAL DELIBERATION of the season, on the identical person-side state: the person's
delivered `Question[]` is re-aggregated under every rule on `question_aggregation`, re-assembled and
re-opened. Only the shipped rule's answer reaches the chooser; the others are counterfactual, so the
rule is the only difference between the rows — no trajectory confound.

**THE POOLED CENSUS AND ITS THREE BLOCKS (CR-14).** `aperture <seasons> --seeds S [S ...]` runs
`measure` at each seed (printing each seed's own report, as before) and then the realm POOLED over the
seeds (`pooled_report`): a PER SEED table of the headline figures, the PER VERB block summed, REM-11's
lines pooled, and three blocks read off every run (per seed too):

    WRONG KIND        per ATTEMPTED act, the first refusal Event that read `exists:<K>` = 0 on the act's
                      subject, classed by where the subject lives (`wrong_kind`); the first class is the
                      wrong-kind share, the rest are counted apart; admitted-then-refused stands beside
    DEATH CENSUS      the `person.died` Events by the killing act's verb and the seats the victim held at
                      the start of the season (`death_census`)
    ANSWERED-BY-SOURCE  two units: DELIBERATIONS by the source (and goal class) of the question the
                      person deliberated under, and SCENES by the source of their occasion
                      (`scene_sources`, P2's unit), with `news.told` / `news.untold`

"Goal class" is `decision_spread.goal_class`, imported; this module classifies no question itself.

**THE POOLS LINE (CR-18).** Per verb the seam rolled for, the set of pools its RESOLVED records carried
and the number of distinct actors who rolled it: "`tell`: pools rolled [2, 3] over 7 actors". It answers
whether the practice addend (`faculty`) separates persons in one verb, beside the same run with
`practice_cap` swept to 0, where every pool reads `pool_default`. Read where the record passes
(`watched_fold`), never recomputed from `faculty`.

**BUILT OUT (IS-A-06).** A verb is *built out* when it has a CLEAN execution (an act `made` and not `refused`,
whose Events the driver's `act_of` ties to it) and, at some band declaration, every kind of `emits_at` for the
band is held by the Events of the clean acts that folded at it together, one of them having written where its row
declares writes (its Events carry a `Receipt`, which the gate mints only for state that moved; `built_out` states
the rule). The block prints one line per verb with its clean count and its `via` count (clean
executions through a seat), then `built out <k> of <len(VERB_TABLE)>` and a `FOUGHT FIELDS` line. It is a
reading, never a threshold.

**NULL SCENES (IS-A-07).** After BUILT OUT, the acts none of whose Events carries a durable write, by verb
and by outcome class (made, refused, graded loss), then a line in `storybar --null-scenes`' format, over the
acts of play alone (`storybar` also counts the world's building). `harness/storybar.py::null_scenes` owns the
count and the definition; this module prints it.

**WHAT THIS DOES NOT DO.** It grades nothing, pins nothing and is wired into no gate. Its output is a
measurement of one seeded season, re-runnable: `python -m engine.season.harness.aperture [seasons]
[seed]` or `... <seasons> --seeds S [S ...]`.
"""

from __future__ import annotations

import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from typing import Any, Callable

from ...substrate import composition
from ..data.matrix import MATRIX
from ..data.requires import SPELL_STEM, UNKNOWN, binding_from_act, evaluate
from ..data.rosters import (CLAIM_SOURCES, GRADED_TASKS, QUESTION_AGGREGATION, QUESTION_SOURCES, RECORD_KINDS,
                            TENURE_KINDS)
from ..data.verbs import COUNTERPARTY_CLAUSE, EMITTED_KINDS, VERB_TABLE, WRITE_CLAUSE
from ..decision import aggregate_questions, assemble, opening_set, person_side_eligible
from ..gaps import Unspecified
from ..loop.driver import SeasonDriver, resolvable_verbs
from ..queries import world_q
from ..queries.world_q import DOCKET_KIND
from ..state.carriers import Receipt, subject_of
from ..state.gate import PERSON_DIED
from ..state.world import World
from . import governance_spine, populated
from ..boot.realm import build_realm
from . import probes as P
from .corpus_run import attempts, foreign_kinds, graded_loss, graded_losses, seats, unrowed_acts
from .storybar import NULL_CLASSES, null_line, null_scenes
from .decision_spread import goal_class


def seat_gated(row) -> bool:
    """Does this row's formability depend on a SEAT? True when one of its `eligibility:`
    alternatives is `remit:` — the one kind `person_side_eligible` admits on a holder's grant
    (`decision/options.py::_admitted_through`). Parsed exactly as that walk parses it."""
    kinds = [alt.partition(":")[0].strip() for alt in row.eligibility]
    return "remit" in kinds and "own" not in kinds


def seat_depth(w, oid: str):
    """Depth of the office's rung below its root (`world_q.ancestry`, the one owner of the walk),
    or `None` for an office with no rung (`Office.rung` is optional, S6.2)."""
    rung = w.offices[oid].rung
    return None if rung is None else len(world_q.ancestry(w, rung)) - 1


def eligible(w) -> dict:
    """`{person id: frozenset(verb)}` — `person_side_eligible` over the WHOLE verb table, per
    person, on the built world. `_rehome()` first, because the driver runs it at every barrier
    before any person-side read and a Tenure still in `_unowned` would read as a seat not held."""
    w._rehome()
    return {pid: frozenset(v for v, row in VERB_TABLE.items() if person_side_eligible(p, row))
            for pid, p in w.persons.items()}


class _Replay:
    """A `reader` that answers `data.requires.evaluate` from the reads an Event RECORDED
    (`Event.observed`, a tuple of `Observation(subject, predicate, value)`), so the one evaluator
    can be asked again, after the fact, what the fold's own verdict was -- no second evaluator.
    A read the Event did not record is UNKNOWN."""

    def __init__(self, observed):
        self._seen = {(o.subject, o.predicate): o.value for o in observed}

    def read(self, subject, predicate):
        return self._seen.get((subject, predicate), UNKNOWN)


def _observed_of(event) -> tuple:
    """The reads the fold recorded on `event`. The ONE place the instrument reads
    `Event.observed`: the deciding read and the post-admission test both come through here."""
    return tuple(event.observed or ())


def read_label(obs) -> str:
    """`predicate=value` for one `Observation`, as the DECIDING READ block prints it. The suffix of
    `exists:<Kind>` and `stores:<good>` names a KIND (`data/requires.py`: `Existence.kind`,
    `ScalarThreshold.scalar`) and stays; any other suffix is an entity id and is dropped, so a stem's
    reads pool across ids. A number prints as itself under `exists` and as `0` / `>0` elsewhere."""
    stem = obs.predicate.partition(":")[0]
    pred = obs.predicate if stem in ("exists", "stores") else stem
    v = obs.value
    if v is UNKNOWN:
        val = "UNKNOWN"
    elif isinstance(v, (bool, str)) or v is None:
        val = str(v)
    elif isinstance(v, (int, float)):
        val = (f"{v:g}" if stem == "exists" else "0" if v == 0 else ">0")
    else:
        val = type(v).__name__
    return f"{pred}={val}"


def _replayed(row, act, observed):
    """`evaluate`'s Verdict for `act` over its own recorded `observed`, or `None` when it cannot be
    asked: the row has no typed cell (a predicate row records no reads) or the Event recorded none."""
    if row.requires_typed is None or not observed:
        return None
    try:
        return evaluate(row.admitting_cell(act.payload), _Replay(observed), binding_from_act(act))      # the cell the fold asked (`resolve._admits`), not the row's whole one
    except Unspecified:
        return None


def refusal_reading(w, d, rows) -> dict:
    """WHY EACH REFUSED ACT REFUSED. `rows` is `corpus_run.attempts(w, n)`; for each act whose
    `refused` is non-empty, its refusal-kind Events are found through `d.act_of` (Event id -> Act),
    never through a trace row. One reason per ACT, from its first refusal Event:

      `graded-loss`           `corpus_run.graded_loss`: the contest ran and was lost, not a refusal
      `clause:<name>`         the row keys `emits_on_refusal` by clause (`refusals_by_clause`): the
                              clause(s) whose kinds hold the Event's kind, narrowed to the one the
                              replayed verdict named (`Verdict.failed`), or, when every read passed,
                              to the write / counterparty clause
      `last-read <p>=<v>`     otherwise, the last `Event.observed` read (`read_label`)
      `no-read`               the Event recorded no read
      `no-event`              the act drew a refusal kind by `attempts`'s id rule but `d.act_of` holds
                              no Event of it for the act (an instrument defect if it is ever > 0)

    POST-ADMISSION: the replayed verdict over the Event's own reads is True -- every recorded read
    passed, so the act cleared its `requires` and the refusal fell at the counterparty or write
    clause. A refusal that records no read, or whose row has no typed cell, is never counted there.
    Returns `{"reasons": {verb: {reason: n}}, "post_admission": {verb: n}, "post_acts": {act id}}`
    (`post_acts` names the acts behind `post_admission`, for the readers that class per act)."""
    emitted = _events_by_act(w, d)          # the one act -> Events index (`wrong_kind` reads it too)
    reasons: dict = defaultdict(Counter)
    post: Counter = Counter()
    post_acts: set = set()
    for a, made, no in rows:
        if not no:
            continue
        row = VERB_TABLE[a.verb]
        evs = [e for _, e in emitted.get(a.id, ()) if e.kind in no]
        if not evs:
            reasons[a.verb]["no-event"] += 1
            continue
        if graded_loss(a, evs):
            reasons[a.verb]["graded-loss"] += 1
            continue
        obs = _observed_of(evs[0])
        verdict = _replayed(row, a, obs)
        passed = verdict is not None and verdict.value is True
        if passed:
            post[a.verb] += 1
            post_acts.add(a.id)
        cands = [c for c, ks in row.refusals_by_clause.items() if evs[0].kind in ks]
        if verdict is not None and verdict.failed in cands:
            cands = [verdict.failed]
        elif passed:
            cands = [c for c in cands if c in (WRITE_CLAUSE, COUNTERPARTY_CLAUSE)] or cands
        if cands:
            reasons[a.verb]["clause:" + "|".join(cands)] += 1
        elif obs:
            reasons[a.verb]["last-read " + read_label(obs[-1])] += 1
        else:
            reasons[a.verb]["no-read"] += 1
    return {"reasons": {v: dict(c) for v, c in reasons.items()}, "post_admission": dict(post),
            "post_acts": post_acts}


def kind_census(w, d) -> dict:
    """The Event kinds of a world's log against the kinds declared. `declared` is `EMITTED_KINDS`
    (every kind some verb row emits, on success or refusal) together with the `emits:` column of
    the write matrix (`data/matrix.py::MATRIX`); `never` is `declared` minus the kinds in the log.
    `counts` is `{kind: {"events": n, "acts": distinct acts, "no_act": events with no act}}` over the
    log, the act of an Event being `d.act_of`'s (a MATTER or CALENDAR Event has none)."""
    declared = set(EMITTED_KINDS) | {k for m in MATRIX.values() for k in m.emits}
    events: Counter = Counter()
    no_act: Counter = Counter()
    acts: dict = defaultdict(set)
    for e in w.log:
        events[e.kind] += 1
        a = d.act_of.get(e.id)
        if a is None:
            no_act[e.kind] += 1
        else:
            acts[e.kind].add(a.id)
    return {"declared": len(declared), "never": sorted(declared - set(events)),
            "counts": {k: {"events": n, "acts": len(acts[k]), "no_act": no_act[k]}
                       for k, n in sorted(events.items())}}


# ---------------------------------------------------------------------------------------------
# CR-14 -- THE WRONG-KIND COLUMNS (v), THE DEATH CENSUS (iii), THE ANSWERED-BY-SOURCE BLOCK (ii).
# Three readers over a finished run, each a pure function of `(w, d, ...)`; none writes.

#: A death is the Event kind `person.died`, whichever of `Person.body` or `Person.exists` carries its
#: Receipt (the realm's carries `body`): the one kind both rows emit, asserted against the matrix. THE ONE
#: HOME of the fact for the harness; `harness/arc.py` imports it (`arc` -> `storybar` -> this module).
DEATH_KIND = PERSON_DIED       # `state/gate.py`'s spelling: one owner, the matrix assertion below stays
assert DEATH_KIND in MATRIX[("Person", "exists")].emits and DEATH_KIND in MATRIX[("Person", "body")].emits

#: The classes of the wrong-kind columns, in print order. The first two together are THE wrong-kind
#: share (HR-9): a subject of the wrong collection. The rest are counted apart and are not in it.
WRONG_KIND_FIRST = ("collection", "record_in_collection")
WRONG_KIND_CLASSES = (*WRONG_KIND_FIRST, "record_subkind", "docket", "absent", "other", "after")


def _events_by_act(w, d) -> dict:
    """`{act id: [(log index, Event), ...]}` -- every logged Event `d.act_of` ties to an act, in log
    order. The act's first Event is its first entry."""
    out: dict = defaultdict(list)
    for i, e in enumerate(w.log):
        a = d.act_of.get(e.id)
        if a is not None:
            out[a.id].append((i, e))
    return out


def deaths_of(w, d) -> list:
    """`[(log index, Event, victim id)]` -- the FIRST `person.died` Event per victim, in log order. The
    victim is the first change carrying a subject (`state/attribution.py::anchor_of`'s own tier-2 rule
    for an Event with no act); a death whose Event names no subject is skipped (an instrument defect
    if it is ever the case)."""
    seen: set = set()
    out = []
    for i, e in enumerate(w.log):
        if e.kind != DEATH_KIND:
            continue
        victim = next((c.subject for c in e.changes if c.subject), None)
        if victim is None or victim in seen:
            continue
        seen.add(victim)
        out.append((i, e, victim))
    return out


def _exists_zero_on(event, sid):
    """The wanted kind `K` of the FIRST `exists:<K>` read on `sid` that came back 0 in this refusal
    Event's `observed`, else `None`. Reads through `_observed_of`, the one read of `Event.observed`."""
    for o in _observed_of(event):
        p = str(o.predicate)
        if (p.startswith("exists:") and o.value is not UNKNOWN and o.value in (0, False)
                and str(o.subject) == str(sid)):
            return p.partition(":")[2]
    return None


def _lives_in(w, collection, sid, cast, died_at, first_i) -> bool:
    """Does `sid` live in `w.<collection>` as the wrong-kind columns read it: a person is present when
    he is in `cast` and no death naming him is logged before `first_i`; any other collection is read as
    the run left it. A subject that is not a string lives nowhere."""
    if not isinstance(sid, str) or not sid:
        return False
    if collection == "persons":
        return sid in cast and died_at.get(sid, first_i) >= first_i
    return sid in getattr(w, collection)


def wrong_kind(w, d, rows, post_acts, cast) -> dict:
    """THE WRONG-KIND-AT-ADMISSION COLUMNS (CR-14 (v); the register's G-08). Per ATTEMPTED act that
    was refused (never per `_admits` call), the first refusal Event whose `observed` holds
    `exists:<K>` = 0 on the act's subject (`subject_of`) decides:

      collection           K is a collection class (`World._STATE_COLLECTIONS`: `exists:Site`) and the
                           subject lives in another collection              \\ the first class: THE
      record_in_collection K is a Record sub-kind (`RECORD_KINDS`) and the   / wrong-kind share
                           subject lives in a collection other than `records`
      record_subkind       K is a Record sub-kind and the subject is a Record (of another sub-kind)
      docket               K is `DocketItem`: a read of the docket, not a collection
      absent               the subject lives in no collection
      other                a refusal with none of the above that is not post-admission (a read other
                           than `exists:` failed, a graded loss, an act with no recorded read)
      after                admitted-then-refused: REM-11's post-admission act (`post_acts`)

    The order is the order of these tests, so every refused act is in exactly one class and the seven
    sum to the refused acts. WHERE A SUBJECT LIVES: a person is present at the act when he is in
    `cast` (the persons read BEFORE the season) and no `person.died` Event naming him precedes the
    act's first Event; the other collections are read at the run's end. ⚠ TIMING: the probe this
    follows classed against the live world at admission, so a record removed during the run, or a
    person whose death followed the act, can class differently here.

    Returns `{"attempted": n, "refused": n, "classes": {class: n}, "by_verb": {verb: {class: n}},
    "other_detail": {"graded-loss": n, "no-read": n, "no-event": n}}` (a key is present only when counted)."""
    by_act = _events_by_act(w, d)
    died_at = {victim: i for i, _, victim in deaths_of(w, d)}
    collections = World._STATE_COLLECTIONS
    classes: Counter = Counter()
    by_verb: dict = defaultdict(Counter)
    detail: Counter = Counter()
    refused = 0
    for a, made, no in rows:
        if not no:
            continue
        refused += 1
        evs = by_act.get(a.id, [])
        first_i = evs[0][0] if evs else len(w.log)
        sid = subject_of(a)
        cls = None
        for _, e in evs:
            if e.kind not in no:
                continue
            kind = _exists_zero_on(e, sid)
            if kind is None:
                continue
            if kind in TENURE_KINDS:                 # an edge read, not an object class
                break
            where = [c for c in collections if _lives_in(w, c, sid, cast, died_at, first_i)]
            if kind == DOCKET_KIND:
                cls = "docket"
            elif kind in RECORD_KINDS:
                cls = ("absent" if not where else "record_subkind" if "records" in where
                       else "record_in_collection")
            elif kind.lower() + "s" in collections:
                cls = ("absent" if not where
                       else "collection" if kind.lower() + "s" not in where else None)
            break                                    # the first read decides, classed or not
        if cls is None:
            cls = "after" if a.id in post_acts else "other"
            if cls == "other":
                refusal = [e for _, e in evs if e.kind in no]
                if not refusal:
                    detail["no-event"] += 1      # no Event at all: `refusal_reading` labels the same act `no-event`
                elif graded_loss(a, refusal):
                    detail["graded-loss"] += 1
                elif not any(_observed_of(e) for e in refusal):
                    detail["no-read"] += 1
        classes[cls] += 1
        by_verb[a.verb][cls] += 1
    return {"attempted": len(rows), "refused": refused,
            "classes": {c: classes.get(c, 0) for c in WRONG_KIND_CLASSES},
            "by_verb": {v: dict(c) for v, c in by_verb.items()}, "other_detail": dict(detail)}


def death_census(w, d, marks) -> dict:
    """THE DEATH CENSUS (CR-14 (iii); the register's G-20). Each death the watched seasons held (the
    FIRST `person.died` Event per victim, `deaths_of`), by the verb of the killing act (`d.act_of` of
    the Event; a death with no act -- a MATTER `_die` -- is its own `no act` row) and the seats the
    victim held. `marks` is `[(log length, seats(w)), ...]`, one per season, taken at that season's
    START: a death is placed in the season whose log span holds it and its seats are that season's.
    ⚠ A seat gained and lost inside one season is not seen.
    R04.c2d B37.05 (`HAP_A` edit 6) adds three columns: `cause` (the killing act's verb, else the first `causes[]` walk back to a write that names one: `spell`
    where a `body.changed` carries `spell:` terms, `hunger` where the walk reaches a `stores.changed`, `wound` where it reaches an act, else `none`), `warned` (a
    `body.changed` naming the victim in an EARLIER season of the watched run) and `refilled` (per seat he held: the other person who then held it and the tick
    his `hold` began, else `vacant`). Read only: the world and its log are untouched.
    Returns `{"deaths": [{"victim", "season", "verb", "seats", "cause", "warned", "refilled"}], "events": person.died Events}`."""
    starts = [n for n, _ in marks]
    by_id = {ev.id: ev for ev in w.log}
    out = []
    for i, e, victim in deaths_of(w, d):
        if not starts or i < starts[0]:
            continue
        s = bisect_right(starts, i) - 1
        a = d.act_of.get(e.id)
        seats = list(marks[s][1].get(victim, ()))
        out.append({"victim": victim, "season": s, "verb": a.verb if a is not None else "no act", "seats": seats,
                    "cause": _death_cause(d, e, a, by_id),
                    "warned": any(ev.kind == "body.changed" and any(c.subject == victim for c in ev.changes) for ev in w.log[starts[0]:starts[s]]),
                    "refilled": {seat: _refill(w, seat, victim, e.emitted_at) for seat in seats}})
    return {"deaths": out,
            "events": sum(1 for i, e in enumerate(w.log) if e.kind == DEATH_KIND
                          and starts and i >= starts[0])}


def _death_cause(d, e, act, by_id) -> str:
    """What killed him: the act's verb, else the first of his `causes[]` chain that names a cause (see `death_census`), at most eight hops back."""
    if act is not None:
        return act.verb
    ev = by_id.get(e.causes[0]) if e.causes else None
    for _ in range(8):
        if ev is None:
            break
        if any(str(o.predicate).startswith(f"{SPELL_STEM}:") for o in _observed_of(ev)):
            return "spell"
        if ev.kind == "stores.changed":
            return "hunger"
        if d.act_of.get(ev.id) is not None:
            return "wound"
        ev = by_id.get(ev.causes[0]) if ev.causes else None
    return "none"


def _refill(w, seat, victim, tick):
    """`(holder, tick)` of the `hold` on `seat` that began at or after `tick` and is not the victim's, else `vacant`."""
    later = [t for t in w.tenures if t.kind == "hold" and t.object == seat and t.subject != victim and t.since >= tick]
    return (later[0].subject, later[0].since) if later else "vacant"


def source_key(q, fx=None) -> tuple:
    """The `(source, class)` key a question is tabled under in the ANSWERED-BY-SOURCE blocks: `("none", "-")`
    for a deliberation with no question. `fx`: the world's `Fixtures`, handed to `class_label`."""
    return ("none", "-") if q is None else (q.source, class_label(q, fx))


def class_label(q, fx=None) -> str:
    """A question's goal class as the ANSWERED-BY-SOURCE tables print it: `decision_spread.goal_class`'s
    answer (THE one classifier -- aperture imports it and writes no second), with an org goal's own id
    collapsed to `org goal` (`goal_class` returns the goal's id for one, and returns it for nothing
    else). A non-`need` question is `-`. `fx`: the world's `Fixtures` (B47.08), handed to `goal_class`."""
    c = goal_class(q, fx)
    return "org goal" if q.source == "need" and c == q.about else c


def scene_sources(d) -> dict:
    """SCENES BY OCCASION SOURCE (CR-14 (ii), P2's unit): each Scene of the store (`d.w.acts.scenes()`, B09.16), read at the season's
    end, by its `occasion`'s source (`harness/soak.py::_occasion_row` reads it the same way; a scene
    with no occasion is `none`), and a `need` scene by `class_label`. Returns
    `{"scenes": n, "rows": {(source, label): n}, "need": n, "need_goal": n}` where `need_goal` is the
    need scenes about a goal Proposition (an `org goal` row) and the rest of `need` are the others."""
    rows: Counter = Counter()
    for sc in d.w.acts.scenes():
        q = getattr(sc, "occasion", None)
        rows[source_key(q, d.w.fixtures)] += 1
    need = sum(n for (s, _), n in rows.items() if s == "need")
    return {"scenes": sum(rows.values()), "rows": dict(rows), "need": need,
            "need_goal": rows.get(("need", "org goal"), 0)}


# ---------------------------------------------------------------------------------------------
# BUILT OUT (IS-A-06) -- which verbs have clean executions that together emit every kind of a band they
# folded at and, where the row declares writes, one of them wrote (`built_out` states the rule). A reader over a finished run: it writes nothing and reads the
# one act -> Events index (`_events_by_act`) the wrong-kind and refusal readers read.

#: The Events a fought field leaves, and the one an unopposed march leaves: the kinds `FOUGHT FIELDS` counts.
#: The verbs that emit them are read off the table (`fought_fields`), not named.
FIELD_FOUGHT = ("field.won", "field.lost", "field.drawn")
FIELD_UNOPPOSED = "field.unopposed"


def _carries_a_receipt(events) -> bool:
    """Does any of `events` carry a `Receipt`? The gate mints one only for a subject whose state moved
    (`World.write`: before and after read, `NoOpReceipt` when none did), so a Receipt on the Event IS the
    before ≠ after. Its `delta` is not read: B09.10 fills it (`World.write`), and a Receipt on the Event is
    already the before ≠ after, so a test on the delta would add nothing."""
    return any(isinstance(c, Receipt) for e in events for c in e.changes)


def _stance_grew(receipt) -> bool:
    """Did this receipt's write ADD a stance row? Read off `Receipt.delta`, the `(before, after)` the gate saw, never off
    `Receipt.field`: a verb writing several cells runs its effect once and files the receipt under the FIRST pair's field
    (`march` files the losers' stance under `body`; its `(Person, stance)` pair is check-only and mints nothing). `stance` is
    the last attribute such a subject names, and the only one of them that reads as a list. `False` for a subject with no
    delta (a whole-entity one, `_delta`): a mover's, or a routed defender re-homed by the march."""
    if receipt.delta is None:
        return False
    before, after = receipt.delta
    return isinstance(after[-1], list) and isinstance(before[-1], list) and len(after[-1]) > len(before[-1])


def _band_declaration(row, events):
    """The DECLARATION of the band the act folded at -- `row.emits_at(band)` as a sorted tuple -- or None.
    The band is the `degree` of the act's LAST Event that carries a degree the row keys (`march`'s `Declared`
    at RESOLVE, then the field's band at ENCOUNTER), or the row's one undivided list when it keys none. A
    keyed row whose Events name no declared band cannot say which band it folded and reads None (it joins no
    declaration), which is the polarity `emits_at` itself keeps. A row declares a band as the kinds its acts
    MAY earn, per subject or on a condition, so whether the kinds are HELD is asked of the acts that folded
    at one declaration together (`built_out`), never of one act."""
    if not row.emits_by_degree:
        return tuple(sorted(row.emits_at(None)))
    bands = [e.degree for e in events if e.degree in row.emits_by_degree]
    return tuple(sorted(row.emits_at(bands[-1]))) if bands else None


def built_out(w, d, rows) -> dict:
    """`{verb: {"clean", "kinds", "wrote", "one", "via"}}` for EVERY verb of `VERB_TABLE`, sorted, zeros included.
    `rows` is `corpus_run.attempts(w, n)`; a CLEAN execution is an act `made` and not `refused` (the
    instrument's `ex - both`) whose Events `d.act_of` ties to it -- an act and an Event placed in the log
    by hand are never tied, so a hand-built execution never counts.

    THE RULE (`[ASSUMPTION; medium; Jordan to correct; revert: the per-act rule, `_kinds_held` as at
    8f317ec02]`): every kind of a band is emitted by SOME clean act that folded at it, and one of them wrote.
    A row declares a band as the kinds its acts MAY earn, per subject or on a condition (`conspire`'s
    `_eff_conspire` earns the one kind its write made, `march`'s `person.died` is "earned only by a loser that
    arm kills"), never as kinds every act emits, so a verb's clean acts are grouped by the declaration of the
    band each folded at (`_band_declaration`: `row.emits_at(band)`) and bands declaring the same kinds pool.
    Per verb:

      clean   the count of clean executions
      kinds   True where, at some declaration, the Events of the clean acts that folded at it together include
              every kind of that declaration
      wrote   True where the row writes nothing in any band (`not row.writes`, the union over its bands), or where one clean act's
              Events carry a Receipt (`_carries_a_receipt`)
      one     True where, at a declaration whose kinds are all held, ONE clean act that folded at it emitted at
              least one of its kinds AND (the row writes nothing, or its Events carry a Receipt). `kinds` and
              `wrote` are each read over any clean act, so they can be True through different acts; `one`
              names an act that wrote and emitted at the declaration `kinds` read
      via     the clean executions whose `Act.via` is set (a seat exercised)

    A verb is BUILT OUT when `is_built_out`: `clean >= 1` and `one`."""
    by_act = _events_by_act(w, d)
    out = {v: {"clean": 0, "kinds": False, "wrote": not row.writes, "one": False, "via": 0}
           for v, row in sorted(VERB_TABLE.items())}
    at: dict = {v: {} for v in out}      # verb -> declaration -> [kinds emitted by its acts, a writer emitted one]
    for a, made, no in rows:
        events = [e for _, e in by_act.get(a.id, ())]
        if not made or no or not events:
            continue
        row, c = VERB_TABLE[a.verb], out[a.verb]
        c["clean"] += 1
        decl, receipt = _band_declaration(row, events), _carries_a_receipt(events)
        c["wrote"] = c["wrote"] or receipt
        c["via"] += a.via is not None
        if decl is None:
            continue
        entry, got = at[a.verb].setdefault(decl, [set(), False]), {e.kind for e in events}
        entry[0] |= got
        entry[1] = entry[1] or bool((got & set(decl) or not decl) and (receipt or not row.writes))
    for v, per in at.items():
        for decl, (held, writer) in per.items():
            if set(decl) <= held:
                out[v]["kinds"] = True
                out[v]["one"] = out[v]["one"] or writer
    return out


def is_built_out(c: dict) -> bool:
    """One `built_out` verb row's verdict: a clean execution, and at a declaration whose kinds the clean
    acts that folded at it hold, one of them wrote (the rule is `built_out`'s)."""
    return c["clean"] >= 1 and c["one"]


def fought_fields(w, d, rows, offers) -> dict:
    """`{"won_lost", "unopposed", "stance", "won", "offered", "left"}` over the acts of `rows` whose verb emits a fought field (the
    table's own: `FIELD_FOUGHT` in its `emits:`), through the Events `d.act_of` ties to each: the field
    Events it left (`won_lost`), its `field.unopposed` Events, and -- for an act that left a fought field --
    the persons whose stance it added to, each once per act whichever of the act's Events carry the receipt
    (`stance`: the losing side's grudge and morale write, `write_matrix.yaml`; `_stance_grew`).

    DOES THE BEATEN SIDE LEAVE (INST-3; R-04.c4). `offers` is `{(tick, person id): (the place he stood, the
    log's length)}` as they were the FIRST time that season `world_q.withdrawals` offered him a way out when
    he chose (`instrumented_season`'s `watched_choose`, which only reads).

      won      `field.won` Events in the log whose causing act is one of `rows`
      offered  the entries of `offers`: a person, once per season he was offered it
      left     those whose person then OFF that ground `move`d (a `travel.moved` Event of the same season, logged
               after the offer and after a `field.won` on ground he stood on -- the act's `subject`, over his
               place -- to a rung not under that ground); a move within it is not leaving

    A LOST MARCH IS NOT COUNTED: `withdrawals` offers a way out only after a won one, so the defender's win
    offers nobody and reads nothing here."""
    by_act = _events_by_act(w, d)
    fielders = {v for v, r in VERB_TABLE.items() if set(FIELD_FOUGHT) & set(r.emits)}
    won_lost = unopposed = stance = 0
    for a, _, _ in rows:
        if a.verb not in fielders:
            continue
        events = [e for _, e in by_act.get(a.id, ())]
        fought = sum(1 for e in events if e.kind in FIELD_FOUGHT)
        won_lost += fought
        unopposed += sum(1 for e in events if e.kind == FIELD_UNOPPOSED)
        if fought:
            stance += len({c.subject for e in events for c in e.changes
                           if isinstance(c, Receipt) and _stance_grew(c)})
    at = {e.id: i for i, e in enumerate(w.log)}
    mine = {a.id: a for a, _, _ in rows}
    wins = [(at[e.id], e.emitted_at, mine[c].payload.get("subject"))
            for e in w.log if e.kind == "field.won" for c in (e.causes or ()) if c in mine]
    moves = [(at[e.id], e.emitted_at, a.actor, a.payload.get("to")) for a, _, _ in rows if a.verb == "move"
             for _, e in by_act.get(a.id, ()) if e.kind == "travel.moved"]
    left = sum(1 for (tick, pid), (place, since) in offers.items()
               if any(mover == pid and t == tick and i >= since
                      and any(i > j and u == tick and ground in world_q.ancestry(w, place)
                              and ground not in world_q.ancestry(w, dest) for j, u, ground in wins)
                      for i, t, mover, dest in moves))
    return {"won_lost": won_lost, "unopposed": unopposed, "stance": stance,
            "won": len(wins), "offered": len(offers), "left": left}


def instrumented_season(w, seasons: int) -> dict:
    """Run `seasons` seasons on `w` with the chooser and the question barrier WATCHED, never
    steered. The driver/chooser construction is `populated.run`'s, line for line, so the control
    in `measure` can compare the two worlds' hashes."""
    d = SeasonDriver(w)
    fx = w.fixtures
    cast = frozenset(w.persons)          # the persons BEFORE the season, for the wrong-kind columns
    foldable = resolvable_verbs()
    real = P.chooser(w, verbs=foldable)

    delivered: dict = {}                 # person id -> the Question[] this barrier handed them
    q_count: dict = defaultdict(Counter)  # source -> Counter(person id -> questions)
    base = d._questions_at_barrier

    def watched_barrier():
        qmap = base()
        for pid, qs in qmap.items():
            delivered[pid] = qs
            for q in qs:
                q_count[q.source][pid] += 1
        return qmap
    d._questions_at_barrier = watched_barrier

    # THE POOLS LINE'S SOURCE (CR-18). The seam's RESOLVED record carries `pool` (`seam/wrappers/sigma.py`
    # `resolve`) and `_contest`/`_grade` hand it whole to `_fold` on the `Resolution`, which keeps it for
    # the effects and then drops it: the log holds the degree, not the pool. So the read is taken where
    # the record passes, on the instance (`self._fold` finds this before the class's), and the original is
    # called with the same arguments and its return untouched. A record with no `pool` (combat's, mass
    # battle's, an uncontested act's `None`) is no pooled roll and is not counted.
    # The key is `(season tick, pool)`: two persons are apart only in a season they both rolled in.
    pools: dict = defaultdict(lambda: defaultdict(Counter))   # verb -> actor -> Counter((tick, pool))
    base_fold = d._fold

    def watched_fold(w_, token, a, resolution=None, *, formed=None):     # `formed`: the engine-formed act's cause (`_fold`'s own keyword)
        rec = getattr(resolution, "result", None)
        if isinstance(rec, dict) and rec.get("pool") is not None:
            pools[a.verb][a.actor][(w_.tick, rec["pool"])] += 1
        return base_fold(w_, token, a, resolution, formed=formed)
    d._fold = watched_fold

    shipped = fx.get("question_aggregation_rule")
    k_view = fx.get("view_k")
    formed: dict = defaultdict(set)
    per_rule: dict = defaultdict(list)   # rule -> [(referents, candidates, verbs formed)]
    mismatch = 0                          # deliberations where the re-aggregation != the real one
    answered: Counter = Counter()         # (source, class label) -> deliberations; `none` has no question

    def watched_choose(p, v, s, ask_budget):
        nonlocal mismatch
        q = getattr(v, "question", None)
        real_cands = opening_set(p, v, q, fx) if q is not None else []
        formed[p.id] |= {c.verb for c in real_cands}
        if world_q.withdrawals(w, p):
            offers.setdefault((w.tick, p.id), (world_q.place_of(w, p.id), len(w.log)))
        answered[source_key(q, fx)] += 1
        qs = delivered.get(p.id) or []
        for rule in QUESTION_AGGREGATION:
            q_r = aggregate_questions(qs, rule)
            if rule == shipped:
                if (q_r.id if q_r else None) != (q.id if q else None):
                    mismatch += 1
                cands = real_cands
            else:
                cands = opening_set(p, assemble(p, q_r, k_view), q_r, fx) if q_r else []
            per_rule[rule].append((len(q_r.referents) if q_r else 0, len(cands),
                                   frozenset(c.verb for c in cands)))
        return real(p, v, s, ask_budget)

    offers: dict = {}                    # (tick, person id) -> (where he stood, the log's length), first offer, for `fought_fields` (INST-3)
    marks: list = []                     # per season, at its START: (log length, seats), for the death census
    # THE WORLD'S BUILDING IS NOT PLAY (INST-1; R-05.b: "a hand-built execution never counts"). The acts in
    # the store before the first season are `boot/realm.py`'s raising of the opening armies; every count
    # taken from `rows` and `graded_acts` is of the acts taken after them (`unrowed` and `foreign` still include
    # the building), and the report prints the building's own count beside.
    built = frozenset(a.id for a in w.acts)
    for _ in range(seasons):
        marks.append((len(w.log), seats(w)))
        d.season(watched_choose, question=None,
                 contest_max_depth=fx.get("contest_max_depth"))

    attempted: dict = defaultdict(Counter)
    executed: dict = defaultdict(Counter)
    refused: dict = defaultdict(Counter)
    neither: Counter = Counter()
    lost: Counter = Counter()                    # INST-2: neither made nor refused, and a lost roll's kind was emitted
    emitted: dict = defaultdict(set)             # act id -> the kinds of the Events that cite it
    for e in w.log:
        for c in (e.causes or ()):
            emitted[c].add(e.kind)
    both: Counter = Counter()
    refusal_kinds: dict = defaultdict(Counter)   # verb -> Counter(emits_on_refusal kind)
    all_rows = attempts(w, seasons)
    rows = [r for r in all_rows if r[0].id not in built]
    build_rows = [r for r in all_rows if r[0].id in built]
    for a, made, no in rows:
        attempted[a.actor][a.verb] += 1
        if made:
            executed[a.actor][a.verb] += 1
        if no:
            refused[a.actor][a.verb] += 1
            refusal_kinds[a.verb].update(no)
        if made and no:
            both[a.verb] += 1
        if not (made or no):
            row = VERB_TABLE[a.verb]
            (lost if emitted[a.id] & set(row.draw_kinds + row.access_kinds) else neither)[a.verb] += 1
    all_graded = graded_losses(w, seasons)
    graded_acts = [a for a in all_graded if a.id not in built]
    graded = Counter(a.verb for a in graded_acts)
    why = refusal_reading(w, d, rows)
    census = kind_census(w, d)
    told = census["counts"].get("news.told", {}).get("events", 0)
    untold = census["counts"].get("news.untold", {}).get("events", 0)
    return {"acts": len(d.resolved), "reasons": why["reasons"],
            "post_admission": why["post_admission"], "kinds": census,
            "formed": dict(formed), "attempted": dict(attempted),
            "executed": dict(executed), "refused": dict(refused), "neither": dict(neither), "lost": dict(lost),
            "both": dict(both), "graded": dict(graded), "unrowed": unrowed_acts(w),
            "foreign": {f"{v} -> {k}": n for (v, k), n in sorted(foreign_kinds(w).items())},
            "built_out": built_out(w, d, rows), "fought": fought_fields(w, d, rows, offers),
            "null_scenes": null_scenes(w, seasons, rows=rows, graded=frozenset(a.id for a in graded_acts)),
            "build": {"acts": len(build_rows), "null": sum(null_scenes(
                w, seasons, rows=build_rows, graded=frozenset(a.id for a in all_graded))["null"].values())},
            "pools": {v: {a: dict(c) for a, c in per.items()} for v, per in pools.items()},
            "refusal_kinds": {v: dict(c) for v, c in refusal_kinds.items()},
            "wrong_kind": wrong_kind(w, d, rows, why["post_acts"], cast),
            "deaths": death_census(w, d, marks), "answered": dict(answered),
            "deliberations": len(per_rule.get(shipped, ())), "scenes": scene_sources(d),
            "news": {"told": told, "untold": untold},
            "questions": {s: dict(c) for s, c in q_count.items()}, "per_rule": dict(per_rule),
            "shipped_rule": shipped, "rule_mismatch": mismatch, "foldable": foldable,
            "hash": w.content_hash()}


#: The `sys.monitoring` tool id `engines_entered` takes. `PROFILER_ID` is the slot the interpreter
#: reserves for a profiler, which is what an entry count is; `coverage` holds `COVERAGE_ID` and a debugger
#: `DEBUGGER_ID`, so a coverage run does not take it.
_TOOL = getattr(getattr(sys, "monitoring", None), "PROFILER_ID", None)
#: What the ENGINES block prints for a `kind: value` row: it names a constant, has no code object, and so
#: has no entry to count.
VALUE_ROW = "value"


def monitoring_blocked() -> str | None:
    """Why `engines_entered` cannot count here, or `None` when it can: `sys.monitoring` is Python 3.12's,
    and its tool id may be held by another tool. Read at the moment of the call, so the answer is the
    run's, not the import's."""
    if _TOOL is None:
        return f"sys.monitoring needs Python 3.12 or later (this is {sys.version_info.major}.{sys.version_info.minor})"
    if sys.monitoring.get_tool(_TOOL) is not None:
        return f"the monitoring tool id is held by {sys.monitoring.get_tool(_TOOL)!r}"
    return None


def engines_entered(run: Callable[[], Any]) -> tuple[Any, dict | None]:
    """`run()`'s value, and `{role: entries}` for every row of `engine.substrate.composition.ROLES`: the
    number of times the row's resolved target began executing during `run()` (`PY_START`, enabled on that
    code object alone, so nothing else is watched and the world is not touched). A `kind: value` row has no
    code object and reads `VALUE_ROW`. Where the interpreter is older than 3.12 or the tool id is taken,
    `run()` is still run and the counts are `None` (`monitoring_blocked` says why).

    The rows are resolved BEFORE the watching starts, so an import is never counted as an entry; and
    the tool id is freed in a `finally`, so a `run()` that raises leaves it free."""
    if monitoring_blocked() is not None:
        return run(), None
    mon = sys.monitoring
    counts: dict = {}
    roles_of: dict = defaultdict(list)           # code object -> the roles that resolve to it
    for role in sorted(composition.ROLES):
        code = getattr(composition.require(role), "__code__", None)
        if code is None:
            counts[role] = VALUE_ROW
        else:
            counts[role] = 0
            roles_of[code].append(role)

    def entered(code, _offset):
        for role in roles_of[code]:
            counts[role] += 1

    try:
        mon.use_tool_id(_TOOL, "valoria-aperture")
    except ValueError:                           # taken between the check above and here
        return run(), None
    try:
        mon.register_callback(_TOOL, mon.events.PY_START, entered)
        for code in roles_of:
            mon.set_local_events(_TOOL, code, mon.events.PY_START)
        value = run()
    finally:
        for code in roles_of:
            mon.set_local_events(_TOOL, code, 0)
        mon.register_callback(_TOOL, mon.events.PY_START, None)
        mon.free_tool_id(_TOOL)
    return value, counts


def engine_lines(m: dict) -> list:
    """The ENGINES block of one world's `report`: every composition row, zeros included, sorted by role,
    then the total. A world measured without the counts says why instead of printing zeros."""
    head = "\n  ENGINES (composition rows entered in this run)"
    counts = m["engines"]
    if counts is None:
        return [head, f"    not counted: {m['engines_why']}"]
    rows = sorted(counts.items())
    out = [head] + [f"    {r:<28}{c:>6}" for r, c in rows]
    counted = [c for _, c in rows if c != VALUE_ROW]
    out.append(f"    rows entered {sum(1 for c in counted if c)} of {len(counted)}")
    return out


def settlement_motion_lines(m: dict) -> list:
    """The SETTLEMENT MOTION block of one world's `report` (IS-B3-SE-03), printed after ENGINES: `populated.settlement_motion`'s
    five counts as the measured arm's world ended. A reading, never a threshold."""
    return ["\n  SETTLEMENT MOTION (`populated.settlement_motion`, over the log since the build)"] + [
        f"    {k:<36}{v:>6}" for k, v in m["settlement_motion"].items()]


def pooled_engine_lines(ms: list) -> list:
    """Per row, the number of seeds whose run entered it (`m["engines"]` of each world in `ms`); a seed
    measured without the counts is named and left out of the denominator."""
    head = "\n  ENGINES, POOLED — per composition row, the seeds whose run entered it"
    have = [m for m in ms if m["engines"] is not None]
    if not have:
        return [head, f"    not counted: {ms[0]['engines_why']}"]
    roles = sorted(have[0]["engines"])
    out = [head]
    for r in roles:
        if have[0]["engines"][r] == VALUE_ROW:
            out.append(f"    {r:<28}{VALUE_ROW:>6}")
        else:
            n = sum(1 for m in have if m["engines"][r])
            out.append(f"    {r:<28}{n:>3} of {len(have)} seeds")
    skipped = [m["seed"] for m in ms if m["engines"] is None]
    if skipped:
        out.append(f"    seeds not counted: {skipped} ({ms[0]['engines_why']})")
    return out


def built_out_lines(m: dict) -> list:
    """The BUILT OUT block of one world's `report`: one line per verb of `VERB_TABLE`, zeros included,
    sorted, then the total and the FOUGHT FIELDS line. A reading, never a threshold."""
    rows = m["built_out"]
    out = ["\n  BUILT OUT (a verb with a clean execution -- made, not refused -- where every kind of a band is emitted "
           "by some clean act that folded at it, and one of them wrote where its row declares writes "
           "(`one`: `kinds` and `wrote` can each be yes through different acts); `via` = clean executions through a seat)"]
    for v in sorted(rows):
        c = rows[v]
        out.append(f"    {v:<16} clean {c['clean']:>4}  kinds {'yes' if c['kinds'] else 'no ':<3}  "
                   f"wrote {'yes' if c['wrote'] else 'no ':<3}  one {'yes' if c['one'] else 'no ':<3}  via {c['via']:>4}  "
                   f"{'BUILT OUT' if is_built_out(c) else '-'}")
    out.append(f"    built out {sum(1 for c in rows.values() if is_built_out(c))} of {len(VERB_TABLE)}")
    f = m["fought"]
    out.append(f"  FOUGHT FIELDS  won+lost+drawn {f['won_lost']}  unopposed {f['unopposed']}  "
               f"stance receipts on the losing side {f['stance']}  ·  won {f['won']}  offered a way out "
               f"{f['offered']}  left {f['left']}")
    return out


def null_scene_lines(m: dict) -> list:
    """The NULL SCENES block of one world's `report`, after BUILT OUT: the acts none of whose Events carries
    a durable write (`storybar.null_scenes` owns the definition and the count), by verb and by outcome
    class, then a line in `storybar --null-scenes`' format over the acts of play. The scene budget's debit is a Query and writes no
    cell, so it is not counted (A-81). A reading, never a threshold."""
    r = m["null_scenes"]
    out = ["\n  NULL SCENES (acts whose Events carry no durable write)"]
    for v in sorted({v for v, _ in r["null"]}):
        out.append(f"    {v:<16}" + "  ".join(f"{c.replace('_', ' ')} {r['null'].get((v, c), 0):>4}"
                                                for c in NULL_CLASSES))
    out.append("    " + null_line(r))
    return out


#: The inquiry row's emission that is not a find (`verb_table.yaml`: every inquiry row lists it beside its success kind).
NO_FIND = "finding.none"


def inquiry_verbs() -> tuple:
    """The inquiry verbs, sorted: the `graded_tasks` rows of `form: inquiry` (`data/rosters.py::GRADED_TASKS`), the one roster that says which verbs look."""
    return tuple(sorted(v for v, r in GRADED_TASKS.items() if r["form"] == "inquiry"))


def inquiry_counts(w, actor=None) -> dict:
    """`{verb: {"formed": n, "refused": n, "found": n}}` per inquiry verb over the act store (`corpus_run.attempts`, the one owner of made and
    refused), for `actor`'s acts or everyone's (B11.76, `08_FI_03` §5). `formed` is an act of the verb that entered RESOLVE (a Candidate the
    chooser picked and the loop took up: the count of the Candidates themselves is `instrumented_season`'s `formed`, which a played run does not
    watch); `refused` one that emitted the row's refusal kind; `found` one that emitted a kind of the row's `emits` other than `NO_FIND`. An act
    both refused and found is counted in both. `attempts` reads ids over ticks `0..n`, so `n` is the world's own tick: a played world's clock is
    not a season count. A reading, never a threshold."""
    out = {v: {"formed": 0, "refused": 0, "found": 0} for v in inquiry_verbs()}
    for a, made, no in attempts(w, w.tick):
        if a.verb in out and (actor is None or a.actor == actor):
            c = out[a.verb]
            c["formed"] += 1
            c["refused"] += 1 if no else 0
            c["found"] += 1 if any(k != NO_FIND for k in made) else 0
    return out


def inquiry_lines(w, actor=None) -> list:
    """THE APERTURE LINE PER INQUIRY VERB (B11.76, `08_FI_03` §5), printed beneath a scenario's summary line: `inquiry <verb> formed <n> refused <n>
    found <n>` (`inquiry_counts`), for `actor` or everyone."""
    return [f"inquiry {v:<12} formed {c['formed']} refused {c['refused']} found {c['found']}" for v, c in inquiry_counts(w, actor).items()]


def null_reading(w, scope=None) -> tuple:
    """`(null, total)` of `storybar.null_scenes` over the act store of `w` -- the acts that left no durable write and every act -- for the acts `scope` keeps
    (an `attempts` predicate: a scenario passes the acts its own premise did not fold). The count a scenario's summary line prints (`IS-B2-CORE-03` (2)),
    read from the instrument B02 owns and not recounted. `null_scenes` reads ids over ticks `0..n`: `n` is the world's own tick."""
    r = null_scenes(w, w.tick, scope=scope)
    return sum(r["null"].values()), r["total"]


def pooled_built_out_lines(ms: list) -> list:
    """Per verb, the number of seeds of `ms` in which it is built out, and the pooled total: the verbs built
    out in at least one seed."""
    out = ["\n  BUILT OUT, POOLED — per verb, the seeds in which it is built out"]
    per = {v: sum(1 for m in ms if is_built_out(m["built_out"][v])) for v in sorted(ms[0]["built_out"])}
    for v, n in per.items():
        out.append(f"    {v:<16}{n:>3} of {len(ms)} seeds")
    out.append(f"    built out in at least one seed {sum(1 for n in per.values() if n)} of {len(VERB_TABLE)}")
    return out


def measure_world(build, seed: int = 0, seasons: int = 1) -> dict:
    """One world, both arms. `build(seed)` is called twice: once for the CONTROL, run through
    `populated.run` untouched, and once for the MEASURED arm, run through `instrumented_season`."""
    wc = build(seed)
    control = populated.run(seasons, seed, w=wc)
    w = build(seed)
    # ⚠ THE CAST IS READ BEFORE THE SEASON, NOT AFTER. A person removed mid-season (a `fight`
    # that kills) leaves `w.persons`, and the first cut of this function read it afterwards, so
    # the unseated count was one short of the persons whose eligibility it reported.
    persons = sorted(w.persons)
    held = seats(w)
    elig = eligible(w)
    depth = {oid: seat_depth(w, oid) for offs in held.values() for oid in offs}
    posts = {oid: w.offices[oid].post for offs in held.values() for oid in offs}
    granted = {pid: sorted({a for t in w.persons[pid].tenures
                            if t.kind == "hold" and t.live and t.object in w.offices
                            for a in t.granted_acts}) for pid in held}
    # THE ENGINES READING wraps the seasons alone: the control arm and the build are outside it.
    run, engines = engines_entered(lambda: instrumented_season(w, seasons))
    return {"seed": seed, "seasons": seasons, "persons": persons, "survivors": len(w.persons),
            "seats": held, "depth": depth, "posts": posts, "granted": granted,
            "eligible": elig, **run, "engines": engines, "settlement_motion": populated.settlement_motion(w),
            "engines_why": None if engines is not None else monitoring_blocked() or "the tool id was taken",
            "control": {"acts": control["acts"], "claim_sources": control["claim_sources"],
                        "hash": wc.content_hash()}}


def measure(seed: int = 0, seasons: int = 1) -> dict:
    """The populated realm (`populated.build_realm`) and the thirteen-seat spine
    (`governance_spine.build`), each measured with its own control."""
    return {"verbs": sorted(VERB_TABLE), "resolvable": sorted(resolvable_verbs()),
            "realm": measure_world(build_realm, seed, seasons),
            "spine": measure_world(governance_spine.build, seed, seasons)}


# ---------------------------------------------------------------------------------------------
# REPORTING. Everything below reads `measure`'s dict and prints; nothing below measures.


def deepest(m: dict, pid: str, verb: str) -> str:
    """The deepest funnel stage (holder, verb) reached, as the stage's initial; `r` when attempted
    and only refused; `-` when not eligible and never formed."""
    if m["executed"].get(pid, {}).get(verb):
        return "x"
    if m["attempted"].get(pid, {}).get(verb):
        return "r" if m["refused"].get(pid, {}).get(verb) else "a"
    if verb in m["formed"].get(pid, ()):
        return "o" if verb in m["foldable"] else "f"
    return "e" if verb in m["eligible"][pid] else "-"


def _control_same(m: dict) -> bool:
    """The CONTROL arm and the measured arm agree on the hash and on the acts."""
    c = m["control"]
    return c["hash"] == m["hash"] and c["acts"] == m["acts"]


def _control_line(m: dict) -> str:
    c = m["control"]
    same = _control_same(m)
    return (f"  CONTROL  populated.run acts {c['acts']} vs measured {m['acts']}; content_hash "
            f"{'EQUAL' if c['hash'] == m['hash'] else 'DIFFERENT'} -> "
            f"{'the instrument observed the season without moving it' if same else '⚠ THE INSTRUMENT PERTURBED THE RUN — every number below is suspect'}")


def exists_zero(reasons: dict) -> int:
    """Refused acts whose deciding read was `exists:<Kind>=0` -- the act named a subject that is not
    a `<Kind>` -- summed over verbs. Only the `last-read` reasons carry it; a row that keys its
    refusals by clause reports the clause instead."""
    return sum(n for c in reasons.values() for r, n in c.items()
               if r.startswith("last-read exists:") and r.endswith("=0"))


def _refusal_blocks(m: dict) -> list:
    """The four REM-11 blocks for one world: the deciding read per refusal, the post-admission
    refusals, the declared kinds never emitted, and one count line per emitted kind."""
    out = []
    reasons, post = m["reasons"], m["post_admission"]
    total = sum(sum(c.values()) for c in reasons.values())
    out.append("\n  DECIDING READ PER REFUSAL — per verb, one reason per refused ACT (`d.act_of`): "
                "`clause:` where the row keys its refusals by clause, else `last-read` (the last "
                "`Event.observed` read, not always the one that decided)")
    for v in sorted(reasons):
        c = reasons[v]
        out.append(f"    {v:<16} ref {sum(c.values()):>4}  " + " · ".join(
            f"{r} {n}" for r, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))))
    out.append(f"    TOTAL refused acts {total} · exists:*=0 {exists_zero(reasons)} · graded-loss "
               f"{sum(c.get('graded-loss', 0) for c in reasons.values())} · no-read "
               f"{sum(c.get('no-read', 0) for c in reasons.values())} · no-event "
               f"{sum(c.get('no-event', 0) for c in reasons.values())}")
    out.append("\n  POST-ADMISSION — refusals whose every recorded read passed (`evaluate` replayed "
               "over the Event's own `observed`): the act cleared its `requires`")
    for v in sorted(post):
        out.append(f"    {v:<16} post-admission {post[v]:>4} of ref {sum(reasons[v].values())}")
    out.append(f"    TOTAL post-admission {sum(post.values())}")
    k = m["kinds"]
    out.append(f"\n  DECLARED KINDS NEVER EMITTED — {len(k['never'])} of {k['declared']} "
               f"(`EMITTED_KINDS` with the write matrix's `emits:`, minus the log): {k['never']}")
    out.append(f"\n  EMITTED KINDS — {len(k['counts'])} in the log: events · distinct acts "
               f"(through `d.act_of`) · events with no act "
               f"(the world's building included: its Events read as no-act)")
    for kind, c in k["counts"].items():
        out.append(f"    {kind:<28} events {c['events']:>5}  acts {c['acts']:>5}  no-act {c['no_act']:>5}")
    return out


# The PER VERB row's columns, one owner for the per-seed block and the pooled one. `elig_s` / `elig_u`
# are PERSONS (seated / unseated); every column is a count that sums over seeds.
VERB_COLUMNS = ("elig_s", "elig_u", "formed", "offered", "att", "ex", "ref", "both", "graded",
                "lost", "neither")


def verb_counts(m: dict, verbs, foldable) -> dict:
    """`{verb: {column: n, ..., "refused_as": {kind: n}}}` for one world: the PER VERB row's figures."""
    seated = set(m["seats"])
    out = {}
    for v in verbs:
        fo = sum(1 for s in m["formed"].values() if v in s)
        out[v] = {"elig_s": sum(1 for p in seated if v in m["eligible"][p]),
                  "elig_u": sum(1 for p in m["persons"] if p not in seated and v in m["eligible"][p]),
                  "formed": fo, "offered": fo if v in foldable else 0,
                  "att": sum(c.get(v, 0) for c in m["attempted"].values()),
                  "ex": sum(c.get(v, 0) for c in m["executed"].values()),
                  "ref": sum(c.get(v, 0) for c in m["refused"].values()),
                  "both": m["both"].get(v, 0), "graded": m["graded"].get(v, 0),
                  "lost": m["lost"].get(v, 0), "neither": m["neither"].get(v, 0),
                  "refused_as": dict(m["refusal_kinds"].get(v, {}))}
    return out


def pool_verb_counts(per_seed: list) -> dict:
    """The PER VERB figures pooled over seeds: every column summed, `refused_as` summed per kind. Pure
    over `verb_counts`' dicts; a verb absent from one seed's dict counts 0 there."""
    out: dict = {}
    for vc in per_seed:
        for v, c in vc.items():
            o = out.setdefault(v, {**{k: 0 for k in VERB_COLUMNS}, "refused_as": {}})
            for k in VERB_COLUMNS:
                o[k] += c.get(k, 0)
            for kind, n in c.get("refused_as", {}).items():
                o["refused_as"][kind] = o["refused_as"].get(kind, 0) + n
    return out


def _verb_line(v: str, c: dict, foldable) -> str:
    return (f"    {v:<16} {'R' if v in foldable else '.'}  elig {c['elig_s']:>3}/{c['elig_u']:<3} "
            f"formed {c['formed']:>3}  offered {c['offered']:>3}  att {c['att']:>4}  ex {c['ex']:>4}  "
            f"ref {c['ref']:>4}  both {c['both']:>3}  graded {c['graded']:>3}  "
            f"lost {c['lost']:>3}  neither {c['neither']}"
            + (f"   refused as {c['refused_as']}" if c["refused_as"] else ""))


def verb_totals(vc: dict) -> dict:
    """Every PER VERB column summed over the verbs."""
    return {k: sum(c[k] for c in vc.values()) for k in VERB_COLUMNS}


def persons_separated(per_actor: dict) -> bool:
    """Do two DIFFERENT actors of one verb roll at different pools IN THE SAME SEASON? `per_actor` is
    `{actor: {(tick, pool): n}}`. One actor rolling two pools across seasons is practice at work on one
    person, and two actors who practise in lockstep (2 then 3, both) are never apart in any season: neither
    is two persons apart."""
    held = [(a, t, p) for a, c in per_actor.items() for t, p in c]
    return any(a != b and t == u and p != q for a, t, p in held for b, u, q in held)


def pools_lines(m: dict) -> list:
    """The POOLS LINE, one per verb whose RESOLVED records carried a `pool` (CR-18): `<verb>: pools rolled
    <set> over <n> actors`, the set read off the records the fold was handed (`instrumented_season`'s
    `watched_fold`), not recomputed from `faculty`. A reader: nothing here asserts, and the exit code is
    untouched. The tail says whether two actors of the verb sit at different
    pools IN THE SAME SEASON (the tick kept with each pool), which is R-09's by-person conjunct read as
    stated in its `measure:`."""
    out = ["\n  POOLS ROLLED — per verb the seam rolled (its RESOLVED records' `pool`), the set of pools "
           "rolled and the distinct actors who rolled it; a reader, no pass or fail"]
    pools = m.get("pools", {})
    for v in sorted(pools):
        per = pools[v]
        rolled = sorted({p for c in per.values() for _, p in c})
        out.append(f"    `{v}`: pools rolled {rolled} over {len(per)} actors · "
                   f"two actors at different pools: {'yes' if persons_separated(per) else 'no'}")
    if not pools:
        out.append("    no pooled roll in this run")
    return out


def _verb_total_line(vc: dict) -> str:
    """The sum of every verb row's attempted / executed / refused / both / graded / lost / neither, with
    `att - ref` beside them (the acts that drew no refusal kind; `ex` also counts a graded loss and an act
    refused at admission whose refusal kind is an emitted kind -- the larger part of `both` -- so `att - ref`
    and `ex` are not the same number)."""
    t = verb_totals(vc)
    return (f"    {'TOTAL':<16}    att {t['att']:>5}  ex {t['ex']:>5}  ref {t['ref']:>5}  "
            f"att-ref {t['att'] - t['ref']:>5}  both {t['both']:>4}  graded {t['graded']:>4}  "
            f"lost {t['lost']:>4}  neither {t['neither']}")


# ---------------------------------------------------------------------------------------------
# CR-14 blocks and pooling. `pool_worlds` sums what is a count and intersects what is an absence;
# the printers take a world dict OR the pooled dict, which have the same keys.

def pool_worlds(ms: list) -> dict:
    """The per-world figures a pooled block reads, summed over `ms` (`measure_world`'s dicts):
    `reasons` and `post_admission` per verb; `kinds` (declared once, `never` = the kinds absent from
    EVERY seed's log, `counts` summed); `wrong_kind`; `deaths` (the deaths concatenated, tagged by
    seed, `runs` counted); `answered` and `scenes` rows summed; `news`; `deliberations`. A pure
    function over the dicts: it reads no world."""
    reasons: dict = defaultdict(Counter)
    post: Counter = Counter()
    for m in ms:
        for v, c in m["reasons"].items():
            reasons[v].update(c)
        post.update(m["post_admission"])
    counts: dict = {}
    for m in ms:
        for kind, c in m["kinds"]["counts"].items():
            o = counts.setdefault(kind, {"events": 0, "acts": 0, "no_act": 0})
            for k in o:
                o[k] += c[k]
    never = sorted(set.intersection(*(set(m["kinds"]["never"]) for m in ms))) if ms else []
    wk_classes = Counter()
    wk_verb: dict = defaultdict(Counter)
    wk_detail = Counter()
    for m in ms:
        wk = m["wrong_kind"]
        wk_classes.update(wk["classes"])
        for v, c in wk["by_verb"].items():
            wk_verb[v].update(c)
        wk_detail.update(wk["other_detail"])
    foreign = Counter()
    answered = Counter()
    scene_rows = Counter()
    for m in ms:
        foreign.update(m["foreign"])
        answered.update(m["answered"])
        scene_rows.update(m["scenes"]["rows"])
    return {
        "reasons": {v: dict(c) for v, c in reasons.items()}, "post_admission": dict(post),
        "kinds": {"declared": max((m["kinds"]["declared"] for m in ms), default=0),
                  "never": never, "counts": dict(sorted(counts.items()))},
        "wrong_kind": {"attempted": sum(m["wrong_kind"]["attempted"] for m in ms),
                       "refused": sum(m["wrong_kind"]["refused"] for m in ms),
                       "classes": {c: wk_classes.get(c, 0) for c in WRONG_KIND_CLASSES},
                       "by_verb": {v: dict(c) for v, c in wk_verb.items()},
                       "other_detail": dict(wk_detail)},
        "deaths": {"runs": len(ms), "events": sum(m["deaths"]["events"] for m in ms),
                   "deaths": [{**x, "seed": m["seed"]} for m in ms for x in m["deaths"]["deaths"]]},
        "foreign": dict(foreign),
        "answered": dict(answered), "deliberations": sum(m["deliberations"] for m in ms),
        "scenes": {"scenes": sum(m["scenes"]["scenes"] for m in ms), "rows": dict(scene_rows),
                   "need": sum(m["scenes"]["need"] for m in ms),
                   "need_goal": sum(m["scenes"]["need_goal"] for m in ms)},
        "news": {k: sum(m["news"][k] for m in ms) for k in ("told", "untold")},
    }


def _wrong_kind_blocks(m: dict) -> list:
    wk = m["wrong_kind"]
    c, att, ref = wk["classes"], wk["attempted"], wk["refused"]
    first = sum(c[k] for k in WRONG_KIND_FIRST)
    classed = sum(c.values())
    share = 100 * first / att if att else 0.0
    post_total = sum(m["post_admission"].values())
    od = wk["other_detail"]
    out = ["\n  WRONG KIND AT ADMISSION — per ATTEMPTED act, the first refusal Event whose `observed` "
           "holds `exists:<K>` = 0 on the act's subject; the subject classed by where its id lives "
           "(a person present when in the pre-season cast and not yet dead at the act's first Event; "
           "every other collection as the run left it)",
           f"    attempted {att} · refused {ref}",
           f"    WRONG-KIND (first class) {first} of {att} attempts ({share:.1f}%) — "
           f"a collection class wanted, the subject in another collection {c['collection']} · a Record "
           f"sub-kind wanted of a subject in another collection {c['record_in_collection']}",
           f"    wrong Record sub-kind {c['record_subkind']} · `exists:DocketItem` = 0 {c['docket']} · "
           f"absent subject {c['absent']}",
           f"    other {c['other']} (of them graded-loss {od.get('graded-loss', 0)}, a lost contest that "
           f"passed admission; no recorded read {od.get('no-read', 0)}; no event {od.get('no-event', 0)}) "
           f"· admitted-then-refused {c['after']} "
           f"(REM-11 post-admission TOTAL {post_total})",
           # holds by construction: `refused` and exactly one class are counted per refused act in one loop
           # (`wrong_kind`), so this observes a class missing from WRONG_KIND_CLASSES and nothing else
           f"    SUM CONTROL  first {first} + sub-kind {c['record_subkind']} + docket {c['docket']} + "
           f"absent {c['absent']} + other {c['other']} + after {c['after']} = {classed} vs refused "
           f"{ref} -> {'OK' if classed == ref else 'DIFFERENT'}"]
    for v in sorted(wk["by_verb"]):
        bv = wk["by_verb"][v]
        out.append(f"      {v:<16} " + " · ".join(f"{k} {bv[k]}" for k in WRONG_KIND_CLASSES if bv.get(k)))
    return out


def _death_blocks(m: dict) -> list:
    dc = m["deaths"]
    deaths = dc["deaths"]
    by_verb = Counter(x["verb"] for x in deaths)
    holders = sum(1 for x in deaths if x["seats"])
    out = ["\n  DEATH CENSUS — `person.died` (the first per victim) by the killing act's verb "
           "(`d.act_of`; `no act` = a MATTER death); seats read at the START of the season the death "
           "falls in, so a seat gained and lost within one season is not seen",
           f"    runs {dc.get('runs', 1)} · deaths {len(deaths)} (person.died Events {dc['events']}) · "
           f"seat-holder victims {holders} · by killing verb "
           f"{dict(sorted(by_verb.items(), key=lambda kv: (-kv[1], kv[0]))) or 'none'}"]
    for x in deaths:
        tag = f"seed {x['seed']} " if "seed" in x else ""
        out.append(f"      {tag}{x['victim']} season {x['season']} by {x['verb']} seats {x['seats'] or 'none'}"
                   f" · cause {x['cause']} · warned {'yes' if x['warned'] else 'no'} · refilled {x['refilled'] or 'n/a'}")
    return out


def _answered_blocks(m: dict) -> list:
    ans, sc = m["answered"], m["scenes"]
    sources = list(QUESTION_SOURCES) + sorted({s for s, _ in ans if s != "none"} - set(QUESTION_SOURCES))

    def rows_in(rows: dict) -> list:
        return [f"      {src:<14} {label:<11} {n:>5}" for src in [*sources, "none"]
                for (s, label), n in sorted(rows.items()) if s == src]

    out = ["\n  ANSWERED-BY-SOURCE — two units, each its own table. `need` is split by "
           "`decision_spread.goal_class` (the one classifier): own want · creed · org goal · other need",
           "    DELIBERATIONS by the source of the question delivered under the shipped rule "
           "(`none` = the person deliberated with no question)"]
    out.extend(rows_in(ans))
    total = sum(ans.values())
    # holds by construction: `answered` and the shipped rule's `per_rule` row both grow once per deliberation
    # (`watched_choose`), so this fails only if the shipped rule is off `QUESTION_AGGREGATION`
    out.append(f"      rows + none = {total} vs the PER AGGREGATION RULE deliberation count "
               f"{m['deliberations']} -> {'OK' if total == m['deliberations'] else 'DIFFERENT'}")
    out.append("    SCENES by occasion source (`d.w.acts.scenes()` read at the season's end; P2's unit)")
    out.extend(rows_in(sc["rows"]))
    out.append(f"      scenes {sc['scenes']} · need {sc['need']}, of them about a goal Proposition "
               f"{sc['need_goal']} · other {sc['need'] - sc['need_goal']}")
    out.append(f"    news.told {m['news']['told']} · news.untold {m['news']['untold']}")
    return out


def cr14_blocks(m: dict) -> list:
    """The CR-14 blocks for one world or a pooled one: wrong-kind columns, death census,
    answered-by-source."""
    return [*_wrong_kind_blocks(m), *_death_blocks(m), *_answered_blocks(m)]


def seed_row(m: dict, verbs, foldable) -> dict:
    """One seed's headline figures, for the PER SEED table: the PER VERB totals, the first wrong-kind
    class and the others, the deaths and the told / untold counts."""
    t = verb_totals(verb_counts(m, verbs, foldable))
    c = m["wrong_kind"]["classes"]
    d = m["deaths"]["deaths"]
    return {**t, "att-ref": t["att"] - t["ref"], "first": sum(c[k] for k in WRONG_KIND_FIRST), "subkind": c["record_subkind"],
            "docket": c["docket"], "absent": c["absent"], "other": c["other"], "after": c["after"],
            "deaths": len(d), "holders": sum(1 for x in d if x["seats"]),
            "told": m["news"]["told"], "untold": m["news"]["untold"],
            "need": m["scenes"]["need"], "need_goal": m["scenes"]["need_goal"],
            "scenes": m["scenes"]["scenes"], "delib": m["deliberations"]}


def _build_line(b: dict) -> str:
    """The world's building, counted apart from play (`instrumented_season`)."""
    return f"  BUILD  acts folded before the first season: {b['acts']}, of them writing nothing: {b['null']}"


def pooled_report(results: list) -> list:
    """The realm pooled over `results` (each `measure`'s dict): a PER SEED table of the headline
    figures with a POOLED row; the PER VERB block summed; REM-11's lines pooled; the CR-14 blocks.
    The spine world stays per-seed (it is in each seed's own `report`)."""
    verbs, foldable = results[0]["verbs"], set(results[0]["resolvable"])
    ms = [r["realm"] for r in results]
    seeds = [m["seed"] for m in ms]
    out = ["=" * 100,
           f"POOLED OVER SEEDS {seeds} — realm, {ms[0]['seasons']} season(s); every count summed over "
           f"the seeds (the elig columns are persons-per-seed); the spine stays per seed above"]
    out.append("  CONTROL per seed: " + " · ".join(
        f"seed {m['seed']} {'EQUAL' if _control_same(m) else 'DIFFERENT'}"
        for m in ms))
    cols = ("att", "ex", "ref", "att-ref", "both", "graded", "lost", "neither", "first", "subkind", "docket",
            "absent", "other", "after", "deaths", "holders", "told", "untold", "need", "need_goal",
            "scenes", "delib")
    rows = [seed_row(m, verbs, foldable) for m in ms]
    pooled = {k: sum(r[k] for r in rows) for k in cols}
    out.append("\n  PER SEED — att/ex/ref/att-ref/both/graded/lost/neither: the PER VERB totals · first "
               "wrong-kind class, then sub-kind/docket/absent/other/after · deaths, seat-holders · "
               "news.told/untold · need scenes, of them about a goal · scenes · deliberations")
    out.append("    " + f"{'seed':>6} " + " ".join(f"{c:>8}" for c in cols))
    for m, r in zip(ms, rows):
        out.append("    " + f"{m['seed']:>6} " + " ".join(f"{r[c]:>8}" for c in cols))
    out.append("    " + f"{'POOLED':>6} " + " ".join(f"{pooled[c]:>8}" for c in cols))
    out.append("\n  PER VERB, POOLED — persons eligible (seated/unseated) · persons formed · persons "
               "offered · ACTS attempted · executed · refused · both · graded · lost (neither made nor "
               "refused, a lost roll's kind emitted) · neither")
    vc = pool_verb_counts([verb_counts(m, verbs, foldable) for m in ms])
    for v in verbs:
        out.append(_verb_line(v, vc[v], foldable))
    out.append(_verb_total_line(vc))
    out.extend(pooled_engine_lines(ms))
    out.extend(pooled_built_out_lines(ms))
    pm = pool_worlds(ms)
    out.append(_build_line({k: sum(m["build"][k] for m in ms) for k in ("acts", "null")}))
    out.append("  FOREIGN  Events of a kind the acting verb's row declares nowhere (the "
               "world's building included): "
               + (", ".join(f"{pair} {n}" for pair, n in pm["foreign"].items()) or "none"))
    out.extend(_refusal_blocks(pm))
    out.extend(cr14_blocks(pm))
    return out


def report(res: dict) -> list:
    out = []
    verbs, foldable = res["verbs"], set(res["resolvable"])
    gated = [v for v in verbs if seat_gated(VERB_TABLE[v])]
    out.append(f"THE APERTURE — {len(verbs)} verb-table rows; the per-row, per-holder, per-source "
               f"figures below are never summed into one (the `★` falsifier)")
    out.append(f"\nRESOLVABLE (`resolvable_verbs()`): {len(foldable)} rows")
    out.append(f"  yes: {sorted(foldable)}")
    out.append(f"  no : {sorted(set(verbs) - foldable)}")
    out.append(f"\nSEAT-GATED ROWS (an `eligibility:` alternative is `remit:`): {gated}")
    for label in ("realm", "spine"):
        m = res[label]
        out.append("\n" + "=" * len(out[0]))
        out.append(f"{label.upper()} — seed {m['seed']}, {m['seasons']} season(s), "
                   f"{len(m['persons'])} persons at build ({m['survivors']} at the end), "
                   f"{len(m['seats'])} seated")
        out.append(_control_line(m))
        # THE FUNNEL'S OWN CONSISTENCY, reported rather than assumed (§0.1 pt 2): an act by a
        # person for a verb the chooser never offered them means an act entered the fold by a
        # route this instrument does not watch; a verb formed by a person not eligible for it at
        # build means their seats changed mid-season. Either would qualify every row below.
        stray = sum(1 for pid, c in m["attempted"].items() for v in c
                    if v not in m["formed"].get(pid, ()) or v not in m["foldable"])
        gained = sum(1 for pid, vs in m["formed"].items() for v in vs
                     if v not in m["eligible"].get(pid, ()))
        out.append(f"  FUNNEL  (person, verb) pairs attempted but never offered: {stray} · "
                   f"formed but not eligible at build: {gained}")
        out.append(f"  UNROWED  acts in the act store whose verb is no table row (the world's building "
                   f"included): {m['unrowed']}")
        out.append(_build_line(m["build"]))
        out.append("  FOREIGN  Events of a kind the acting verb's row declares nowhere (the "
                   "world's building included): "
                   + (", ".join(f"{pair} {n}" for pair, n in m["foreign"].items()) or "none"))
        nobody = sorted(v for v in verbs if not any(v in e for e in m["eligible"].values()))
        out.append(f"\n  UNFORMABLE FOR EVERY PERSON IN THIS WORLD (a property of the ROW): {nobody}")
        # -- per holder -------------------------------------------------------------------
        out.append("\n  PER HOLDER — seat, depth, grant; eligible of rows; unformable beyond the "
                   "row-level set above; then the seat-gated funnel")
        out.append("    legend: - not eligible · e eligible · f formed, not foldable · o offered "
                   "· a attempted · r refused only · x executed")
        # The header is padded by the SAME format the rows use below, so the columns line up.
        out.append(f"    {'':<15} {'':<24} " + " ".join(f"{v[:4]:>4}" for v in gated))
        for pid in sorted(m["seats"]):
            offs = m["seats"][pid]
            seat = "; ".join(f"{m['posts'][o][:18]}@{m['depth'][o]}" for o in offs)
            e = m["eligible"][pid]
            extra = sorted(set(verbs) - e - set(nobody))
            out.append(f"    {pid:<15} {seat:<24} " + " ".join(
                f"{deepest(m, pid, v):>4}" for v in gated))
            out.append(f"      grant {m['granted'][pid]} · eligible {len(e)} of {len(verbs)} · "
                       f"seat-withheld {extra or 'none'}")
        # -- non-holders, grouped by identical eligibility (the control group) --------------
        groups = Counter(m["eligible"][p] for p in m["persons"] if p not in m["seats"])
        out.append(f"\n  NOT SEATED — {sum(groups.values())} persons, "
                   f"{len(groups)} distinct eligible set(s)")
        for e, n in groups.most_common():
            out.append(f"    {n} persons: eligible {len(e)} of {len(verbs)}; not eligible "
                       f"{sorted(set(verbs) - e)}")
        # -- per verb ---------------------------------------------------------------------
        out.append("\n  PER VERB — persons eligible (seated/unseated) · persons formed · persons "
                   "offered · ACTS attempted (the act store) · executed · refused · both (both "
                   "columns matched: two Events for `march`, ONE graded-loss Event for `tell`, and "
                   "an admission refusal whose kind is also an emitted kind, `finding.none` on "
                   "`examine`/`research`, the larger part — see `corpus_run._attribute_acts`) · graded (a lost contest: a kind in both "
                   "columns at degree Failure, always also `both`) · lost (neither made nor refused, and an "
                   "Event of a lost roll's kind: `draw` or `access`) · neither (none of these)")
        seated = set(m["seats"])
        vc = verb_counts(m, verbs, foldable)
        for v in verbs:
            out.append(_verb_line(v, vc[v], foldable))
        out.append(_verb_total_line(vc))
        out.extend(pools_lines(m))
        out.extend(engine_lines(m))
        out.extend(settlement_motion_lines(m))
        out.extend(built_out_lines(m))
        out.extend(null_scene_lines(m))
        # -- why each refusal refused (REM-11) ----------------------------------------------
        out.extend(_refusal_blocks(m))
        # -- questions by source ----------------------------------------------------------
        out.append("\n  QUESTIONS BY SOURCE — delivered at barrier 2, summed over every round "
                   "(`questions_for`, via the driver's own projection)")
        for src in list(QUESTION_SOURCES) + sorted(set(m["questions"]) - set(QUESTION_SOURCES)):
            per = m["questions"].get(src, {})
            out.append(f"    {src:<14} {sum(per.values()):>6} questions · {len(per):>3} persons "
                       f"reached · {len(set(per) & seated):>3} of them seated"
                       + ("" if src in QUESTION_SOURCES else "   ⚠ NOT ON THE ROSTER"))
        # -- claims by source -------------------------------------------------------------
        cs = m["control"]["claim_sources"]
        out.append("\n  CLAIMS BY SOURCE — `populated.run`'s own figure, the control arm")
        for src in list(CLAIM_SOURCES) + sorted(set(cs) - set(CLAIM_SOURCES)):
            out.append(f"    {src:<20} {cs.get(src, 0):>6}"
                       + ("" if src in CLAIM_SOURCES else "   ⚠ NOT ON THE ROSTER"))
        # -- STR-4 ------------------------------------------------------------------------
        out.append(f"\n  PER AGGREGATION RULE, AT EVERY REAL DELIBERATION (shipped: "
                   f"{m['shipped_rule']}; re-aggregation mismatches against the real call: "
                   f"{m['rule_mismatch']})")
        reached = {}
        for rule in QUESTION_AGGREGATION:
            rows = m["per_rule"].get(rule, [])
            n = len(rows) or 1
            refs = sum(r for r, _, _ in rows)
            cands = [c for _, c, _ in rows]
            reached[rule] = frozenset().union(*(vs for _, _, vs in rows)) if rows else frozenset()
            out.append(f"    {rule:<15} deliberations {len(rows):>4} · referents/delib "
                       f"{refs / n:6.2f} · candidates/delib {sum(cands) / n:7.2f} "
                       f"(min {min(cands, default=0)}, max {max(cands, default=0)}) · "
                       f"candidates/referent {sum(cands) / (refs or 1):6.2f} · distinct verbs "
                       f"formed {len(reached[rule])} · of them foldable "
                       f"{len(reached[rule] & foldable)}")
        base = reached.get(m["shipped_rule"], frozenset())
        for rule in QUESTION_AGGREGATION:
            if rule != m["shipped_rule"]:
                out.append(f"      vs {m['shipped_rule']}: {rule} adds {sorted(reached[rule] - base)}"
                           f", loses {sorted(base - reached[rule])}")
        # -- CR-14: wrong kind at admission, the death census, answered-by-source ------------
        out.extend(cr14_blocks(m))
    return out


def parse_args(argv: list):
    """`(seasons, seeds)` from `[seasons] [seed]` (the original form: `seeds` is `[seed]`) or
    `[seasons] --seeds S [S ...]`. Returns `(seasons, seeds, pooled)`; raises `ValueError` on a
    `--seeds` with no seed, a non-numeric seed, or both a positional seed and `--seeds`."""
    if "--seeds" not in argv:
        seasons = int(argv[0]) if argv and argv[0].isdigit() else 1
        seed = int(argv[1]) if len(argv) > 1 and argv[1].isdigit() else 0
        return seasons, [seed], False
    i = argv.index("--seeds")
    head, tail = argv[:i], argv[i + 1:]
    if len(head) > 1 or (head and not head[0].isdigit()):
        raise ValueError("with --seeds the only positional argument is `seasons`")
    if not tail or not all(t.isdigit() for t in tail):
        raise ValueError("--seeds takes one or more non-negative integer seeds")
    return (int(head[0]) if head else 1), [int(t) for t in tail], True


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        seasons, seeds, pooled = parse_args(argv)
    except ValueError as e:
        print(f"aperture: {e}\nusage: aperture [seasons] [seed] | aperture seasons --seeds S [S ...]",
              file=sys.stderr)
        return 2
    results = []
    for seed in seeds:
        res = measure(seed, seasons)
        results.append(res)
        print("\n".join(report(res)), flush=True)
    if pooled:
        print("\n".join(pooled_report(results)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
