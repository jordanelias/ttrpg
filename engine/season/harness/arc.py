"""`harness.arc` -- THE DRIVER-SIDE ARC READER AND ITS TWO ROSTERS (CL-THRUST B0.1, G-28).

It reads; it writes nothing, mints nothing and is read by nothing in the game, so it moves no hash.
It is an INSTRUMENT: like `harness/storybar.py` and `harness/aperture.py` it reports a reading and
grades nothing. What it computes is what the reading IS; the proposal that asked for it
(`proposals/2026-10-25-thrust-layer/00_THRUST_LAYER_DESIGN.md` §1.2, §8 B0.1) is reference
(`CLAUDE.md` §0.05) and fixes no behaviour.

THE QUESTION. For a person `p` and a thrust `a`, `ARC(p, a)` holds iff some act `A` by `p` and two
distinct Receipts `r_self`, `r_world` the gate minted satisfy:
  (1) `A` was ON THE THRUST (`on_thrust`, below), and was not refused (the refusal null);
  (2) `r_self` writes a `(kind, field)` of `ARC_SELF` on `p`, or on a Tenure whose `.subject` is `p`;
  (3) `r_world` writes a `(kind, field)` of `ARC_WORLD` on a record that is neither `p` nor a Tenure
      `p` owns;
  (4) `A` is in `causes*` of the Event carrying `r_self` and of the Event carrying `r_world`
      (`causes*` = the transitive closure of `Event.causes` through the log; an act id is a leaf);
  (5) `r_self` is not `r_world` (two Receipts, compared by identity).
A death is counted apart: `ArcReading.deaths` lists, per person, the acts that are in the `causes*` of a
`person.died` Event, and no death Receipt is ever a self or a world write. That includes the SEAT Receipts a
death mints on its `tenure.closed` Event (v10 CP-T02-01, `state/gate.py::Subject.seat`): they name the OFFICE
the dead holder held, which is no record the death wrote, so `read_arcs` skips them (below).

WHY THE ROSTERS EXIST (the failure the planted worlds observe). Every witnessed act deposits a claim
(`loop/witness.py`: `w.write("claim_ledger", ... emits="claim.deposited", subject=c.id, ...)`), so a
reading over ANY Receipt meets clause (3) after every seen act, and clause (2) by any self-write such
as `move`'s `Person.travel_leg`: "moved and was seen" would read as an arc, and a shuffled-`causes`
null could not catch it because the links are real. The rosters therefore name `(kind, field)` pairs
restricted to ACTS-class cells (rows of `write_matrix.yaml` whose `steps` include `RES`) and exclude by
name `claim_ledger`, every INTERIOR (`WIT`) cell and `Person.travel_leg`. `validate_roster` REFUSES a
pair that is not a `write_matrix.yaml` key, has no `RES` step, or is one of those exclusions, and it
runs at import and on every `read_arcs` call, so a roster handed in is refused the same way.

THE ROSTERS ARE HOMED HERE, NOT IN `rosters.yaml` (the B0.1 piece moves the roster to the instrument;
`rosters.yaml` is untouched). `ARC_SELF` and `ARC_WORLD` together are TL §1.2's `arc_effect_fields`. Their first reading is TL §1.2's table, `[ASSUMPTION; medium; Jordan to
correct]`:
  * `ARC_SELF`  -- `Tenure.since/until/term/degree`, `Person.capability/stance/pursuits`.
  * `ARC_WORLD` -- `Record.exists/stages`, `DocketItem.*`, `Site.condition`, `Rung.exists/stores`,
    `Office.exists/remit_acts`, and `Tenure.*`, `Person.stance/pursuits/body` on a record that is not
    `p`'s. Two wildcard readings, both [ASSUMPTION; medium; Jordan to correct]: `DocketItem.*` is its
    three RES cells (`matter`, `arrangement`, `petition`), listed rather than derived so a row added to
    the matrix does not join the roster unseen; `Tenure.*` is the SAME four cells `ARC_SELF` names
    (`since`, `until`, `term`, `degree`), leaving `Tenure.payload` out -- the narrower reading (the
    payload carries the remit grant and the determined-by mark, and `ARC_SELF` omits it).
Ownership, not the roster, tells self from world: the same pair is a self write on `p`'s record and a
world write on anyone else's. Clause (5) therefore holds by construction of the split (a Receipt is
owned by `p` or it is not, and goes to one list), so the test of it in `read_arcs` CANNOT FAIL and
observes nothing; it is kept as the literal statement of the clause, and no reading depends on it.

CLAUSE (1) IS AN INPUT, NOT A DEFAULT. No thrust is authored in the tree yet (`thrust_axes` is B10-05), so
"an act formed on the thrust" has nothing to be read from. `read_arcs` takes `on_thrust(act, occasion)
-> thrust id or None`, where `occasion` is the row `harness/soak.py::_occasion_row(d, act)` gives (the
question the act answered, read off the DRIVER's `Scene`; None for an act formed from no scene). The
default is `None`, which reads FALSE for every person: the empty-data control. `ambition_thrusts(w)`
is TL §1.2 clause (1) read literally over what the tree already has -- a thrust is a live `commit` to an
OUGHT (`world_q.ambitions`), and an act is on it when its question is `need` about that Proposition or its
referents meet `world_q.goal_referents` -- for reading a real log. [ASSUMPTION; medium; Jordan to correct:
a thrust is an ambition; the referents are read at the END of the run, not when the question formed,
so a succession between is followed; a dead person's ambitions are gone, so his acts read off-thrust.]

THE REFUSAL NULL (G-28). A refusal writes nothing, so the rosters already exclude it -- but clause (1) does
not: a refused act on the thrust can still sit in the `causes*` of a later person's writes. An act is
dropped from clause (1) when it is REFUSED, by `harness/corpus_run.py::refusal_sets` (which reads
`harness/corpus_run.py::attempts`, the one owner of the made/refused rule, over the act store), so a
graded loss counts as refused, as the driver counts it. Pass `refused=` to override (a planted test).

THE TWO NULLS (controls, not verdicts). `shuffled_causes(log, seed)` permutes the `causes` lists among the
Events; a reading over it keeps every roster and every Receipt and breaks only the links. `unrestricted=True`
is the BOOKKEEPING NULL: the same log with every Receipt counting as a write (self when its record is `p`'s,
world otherwise, claim deposits and `travel_leg` included, a death still counted apart); it must read
HIGHER than the restricted reading on a log with witnessed acts, and when it does not the roster is
leaking and is fixed before anything else.

WHICH RECORD A RECEIPT WROTE. A Receipt carries `subject` (an id) and `field` but no kind. `_Records.of`
reads the kind from the id and the field, in this order: a Tenure id (the Tenure's own `.subject` owns it);
a collection of `World` holding the id whose `(kind, field)` is a matrix key; the one kind in the matrix
that has the field at all; the one kind whose row's `emits` holds the Event's kind. The OWNER of every
non-Tenure record is its own id (so a person-rung, whose id is the person's, is that person's; a person
who has since died still owns his writes to those records), and of a claim deposit the claim's holder,
read off the ledgers (a claim no ledger holds any more is nobody's and reads as a world write). A
Tenure's owner is read from `w.tenures` at the END of the run, which holds only the living (`remove_person`
drops a dead person's Tenures with him), so a Receipt on a since-dead person's Tenure falls through to
its own id and reads as a world write; `ambition_thrusts` reads a dead person's acts off-thrust, which
masks this for that producer and for no other. [ASSUMPTION; medium; Jordan to correct] A Receipt that resolves to no kind matches no pair and counts only under
`unrestricted=True`.

NOT DONE HERE, AND SAID: the roster is by CELL, so a MATTER-driven write of an ACTS cell (the wear that
chains `Site.condition` after an act's last emission, a term maturing) counts when it is in the act's
`causes*`. TL §1.2 states the roster by cell and this reader follows it; `Receipt.driver` would tell the
two apart. A fight or accept kill's cascade (the victim's tenures closing) mints no Receipt
for the closed edges themselves, and since v10 CP-T02-01 the seats it empties are named by `Subject.seat`
Receipts on a `tenure.closed` Event (skipped by `read_arcs`, not subtracted). `deaths`
names the acts that reach a death, so a reader can set them apart. [ASSUMPTION; medium; Jordan to
correct.] No stage, deadline, closing, successor or deal is read.
"""

from __future__ import annotations

import dataclasses
import random
import sys
from collections import Counter, defaultdict

from ..data.matrix import MATRIX, Step
from ..queries import world_q
from ..state.carriers import Receipt
from ..state.gate import PERSON_DIED, TENURE_CLOSED
from ..state.ids import ROOT
from .corpus_run import refusal_sets
from .soak import _occasion_row


class ArcRosterRefused(ValueError):
    """A roster named a pair the ARC rosters may not hold (`validate_roster`)."""


# ---------------------------------------------------------------------------------------------
# THE ROSTERS. `(kind, field)` pairs; every one is checked against `write_matrix.yaml` at import.
# ---------------------------------------------------------------------------------------------

#: What no roster may name, besides a non-RES cell: the walking self-write and the death cell.
#: `claim_ledger` is matched on the FIELD (TL §1.2 "names `claim_ledger`").
_EXCLUDED_CELLS = frozenset({("Person", "travel_leg"), ("Person", "exists")})
_EXCLUDED_FIELDS = frozenset({"claim_ledger"})

# roster-exempt: THIS INSTRUMENT'S OWN ROSTERS, homed here by the B0.1 piece (not in `rosters.yaml`)
# and checked against `write_matrix.yaml` below, which is the head of every cell they name.
ARC_SELF = frozenset({
    ("Tenure", "since"), ("Tenure", "until"), ("Tenure", "term"), ("Tenure", "degree"),
    ("Person", "capability"), ("Person", "stance"), ("Person", "pursuits"),
})
ARC_WORLD = frozenset({
    ("Record", "exists"), ("Record", "stages"),
    ("DocketItem", "matter"), ("DocketItem", "arrangement"), ("DocketItem", "petition"),
    ("Site", "condition"),
    ("Rung", "exists"), ("Rung", "stores"),
    ("Office", "exists"), ("Office", "remit_acts"),
    ("Tenure", "since"), ("Tenure", "until"), ("Tenure", "term"), ("Tenure", "degree"),
    ("Person", "stance"), ("Person", "pursuits"), ("Person", "body"),
})


def validate_roster(pairs) -> frozenset:
    """`pairs` as a frozenset, or `ArcRosterRefused`: every pair must be a key of the write matrix
    (`data/matrix.py::MATRIX`), carry a `RES` step (an ACTS-class cell), carry no `WIT` step (an
    INTERIOR cell), and be neither `claim_ledger` (any kind), `Person.travel_leg` nor `Person.exists`."""
    out = set()
    for pair in pairs:
        kind, field = pair
        row = MATRIX.get(pair)
        if row is None:
            raise ArcRosterRefused(f"{kind}.{field} is not a key of write_matrix.yaml")
        if field in _EXCLUDED_FIELDS:
            raise ArcRosterRefused(f"{kind}.{field}: claim_ledger is witness bookkeeping, never an arc effect")
        if pair in _EXCLUDED_CELLS:
            raise ArcRosterRefused(f"{kind}.{field} is excluded by name (travel_leg is the walking self-write; "
                                   "exists is a death, counted apart)")
        if Step.RESOLVE not in row.steps:
            raise ArcRosterRefused(f"{kind}.{field} has no RES step: not an ACTS-class cell")
        if Step.WITNESS in row.steps:
            raise ArcRosterRefused(f"{kind}.{field} has a WIT step: an INTERIOR cell")
        out.add(pair)
    return frozenset(out)


validate_roster(ARC_SELF)
validate_roster(ARC_WORLD)


# ---------------------------------------------------------------------------------------------
# CLAUSE (1): the thrust an act is on. Callers pass the predicate; the default reads nothing.
# ---------------------------------------------------------------------------------------------

def ambition_thrusts(w):
    """`on_thrust` for `read_arcs`: TL §1.2 clause (1), literally, over the ambitions of `w`. For an act
    by `p` with an `occasion` row, the first of `world_q.ambitions(w, p)` (in the order the edges opened)
    that the question is about -- `source == "need"` and `about` the Proposition's id -- or whose
    `world_q.goal_referents` the question's referents meet; else None. Reads only."""
    def on_thrust(act, occasion):
        p = w.persons.get(act.actor)
        if p is None or occasion is None:
            return None
        for prop_id in world_q.ambitions(w, p):
            if occasion["source"] == "need" and occasion["about"] == prop_id:
                return prop_id
            if set(occasion["referents"]) & set(world_q.goal_referents(w, p, w.propositions[prop_id])):
                return prop_id
        return None
    return on_thrust


# ---------------------------------------------------------------------------------------------
# THE READING.
# ---------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class ArcReading:
    """`arcs`: `{person id: {thrust id: sorted act ids A with ARC(p, A)}}` -- only persons with one.
    `deaths`: `{person id: sorted act ids}` -- on-thrust, unrefused acts of that person that are in the
    `causes*` of a `person.died` Event, whether or not they are an arc. `persons`: every actor of
    an act in the store (the denominator of a rate)."""
    arcs: dict
    deaths: dict
    persons: tuple

    def holds(self, pid: str) -> bool:
        return bool(self.arcs.get(pid))

    def count(self) -> int:
        """Persons with an arc."""
        return sum(1 for pid in self.persons if self.holds(pid))


def shuffled_causes(log, seed: int) -> list:
    """THE SHUFFLED-`causes` NULL: a copy of `log` whose `causes` lists are permuted among its Events
    (`random.Random(seed)`), every Receipt, id and kind kept. The roster and the writes are as they were;
    only the links are broken."""
    events = list(log)
    lists = [list(e.causes) for e in events]
    random.Random(seed).shuffle(lists)
    return [dataclasses.replace(e, causes=c) for e, c in zip(events, lists)]


def _reach(log, cand: dict) -> dict:
    """`{event id: frozenset of the candidate act ids in causes*(event)}`, an iterative memoised walk
    (cycle-safe: an Event on the current path contributes nothing through itself, which only a
    `shuffled_causes` log can produce -- the real log's causes all point backward)."""
    by_id = {e.id: e for e in log}
    memo: dict = {}
    for root in by_id:
        if root in memo:
            continue
        stack, on = [root], {root}
        while stack:
            top = stack[-1]
            pending = [c for c in by_id[top].causes
                       if c in by_id and c not in memo and c not in on]
            if pending:
                stack.append(pending[0])
                on.add(pending[0])
                continue
            acc = set()
            for c in by_id[top].causes:
                if c == ROOT:
                    continue
                if c in cand:
                    acc.add(c)
                acc.update(memo.get(c, ()))
            memo[top] = frozenset(acc)
            stack.pop()
            on.discard(top)
    return memo


class _Records:
    """Which `(kind, field)` a Receipt wrote and whose it is, for one world (see the module docstring)."""

    def __init__(self, w):
        self.w = w
        self.tenure_subject = {t.id: t.subject for t in w.tenures}
        self._holder = None
        self._kinds_of_field: dict = defaultdict(set)
        for (kind, field) in MATRIX:
            self._kinds_of_field[field].add(kind)

    def _claim_holder(self) -> dict:
        if self._holder is None:
            self._holder = {c.id: p.id for p in self.w.persons.values() for c in p.ledger}
        return self._holder

    def of(self, r, ev) -> tuple:
        """`((kind or None, field), owner)` for Receipt `r` carried by Event `ev`."""
        sub, field = r.subject, r.field
        if sub in self.tenure_subject and ("Tenure", field) in MATRIX:
            return ("Tenure", field), self.tenure_subject[sub]
        cls = self.w.class_of(sub)
        if cls is not None and (cls, field) in MATRIX:
            return (cls, field), sub
        kinds = self._kinds_of_field.get(field, ())
        if len(kinds) > 1:
            kinds = {k for k in kinds if ev.kind in MATRIX[(k, field)].emits}
        if len(kinds) == 1:
            kind = next(iter(kinds))
            # a claim deposit's id is the claim's, not the holder's: the owner is whose ledger holds it
            owner = self._claim_holder().get(sub, sub) if field == "claim_ledger" else sub
            return (kind, field), owner
        return (None, field), sub


def consequence_kinds(w, act_of: dict, log=None) -> dict:
    """CR-68/CR-69 -- THE ONE OWNER of the consequence predicate: `{act id: (the distinct kinds, in log
    order, of the Events the act caused that carry a Receipt whose `(kind, field)` is in
    `ARC_SELF | ARC_WORLD`)}`. An act is a consequence act iff it is a key. Reads only.

    NO SECOND ROSTER: the pairs are the two above, classified by OWNERSHIP as `read_arcs` does (`read_arcs` also skips `PERSON_DIED` Events and this does not, so a
    `person.died` can appear in CR-69's histogram; the killing act counts through its `body.changed` either way) (a
    pair in `ARC_SELF` counts only when the record is the ACTOR's own, a pair in `ARC_WORLD` only when it is
    someone else's, so an actor's write to his own `Person.body` -- a self-tend -- and a pupil's `capability`
    are NOT consequences; a graded loss that writes -- a `field.lost` -- is one; a refusal writes nothing and
    is not). `Event.changes`
    is read by `_Records.of`, exactly as `read_arcs` reads it; the seat Receipts a death mints on a
    `tenure.closed` Event name an Office and are no write of a record, so they are skipped as `read_arcs`
    skips them. An Event the act caused is the Event `act_of` maps to it (what the act emitted); the
    Events other people's acts and MATTER chained after it are not counted. `log` defaults to `w.log`.
    The kinds are READ OFF the log (CR-69's histogram); no list of kinds is kept here.
    [ASSUMPTION; medium; Jordan to correct; revert: restore `--executed-only` and the depth-only pick]"""
    selfs, worlds = validate_roster(ARC_SELF), validate_roster(ARC_WORLD)
    records = _Records(w)
    out: dict = {}
    for ev in (w.log if log is None else log):
        act = act_of.get(ev.id)
        if act is None:
            continue
        for r in ev.changes:
            if not isinstance(r, Receipt):
                continue
            if ev.kind == TENURE_CLOSED and r.subject in w.offices:
                continue
            pair, owner = records.of(r, ev)
            if pair in (selfs if owner == act.actor else worlds):
                ks = out.setdefault(act.id, [])
                if ev.kind not in ks:
                    ks.append(ev.kind)
                break
    return {a: tuple(ks) for a, ks in out.items()}


def consequence_acts(w, act_of: dict, log=None) -> frozenset:
    """CR-68 -- THE ACTS THAT LEFT A MARK: the ids of the acts in `act_of` that caused an Event carrying
    a Receipt whose `(kind, field)` is in `ARC_SELF | ARC_WORLD`; the keys of `consequence_kinds`, which
    holds the predicate (`harness/chronicle.py` picks its chain over this; it lives here, beside the
    roster, because this module imports `storybar` and `storybar` must not import this one)."""
    return frozenset(consequence_kinds(w, act_of, log))


#: The cells whose write can END something (B36.04): a Tenure's `until`, a person's, rung's or office's existence, a
#: docket item. WHICH WRITES OF THEM END IT, and which begin it, is `closed_by`'s direction test, never the cell: a
#: `tenure.opened` and an `office.established` write the same cells a `tenure.closed` and a death do (at seed 0, two
#: seasons, 6 of the 15 writes of these cells open something). Asserted at import to be a subset of the two rosters'
#: union plus `("Person", "exists")`, the death cell `validate_roster` excludes by name.
CLOSE_CELLS = frozenset({("Tenure", "until"), ("Person", "exists"), ("DocketItem", "matter"),
                         ("Rung", "exists"), ("Office", "exists")})
assert CLOSE_CELLS <= ARC_SELF | ARC_WORLD | {("Person", "exists")}


def closed_by(w, act_of: dict, log=None) -> dict:
    """`{Event id: "act" | "term" | "threshold"}` over the Events of `log` (default `w.log`) that END something: an Event
    one of whose Receipts writes a `CLOSE_CELLS` cell IN THE CLOSING DIRECTION. By act iff the Event's id is in `act_of`
    (an act emitted it); else by clock, `term` when its causes name the act that declared a Tenure's `term`
    (a declared end maturing, bookkeeping the rule permits), `threshold` otherwise (a matter lapsing, a body falling).
    DIRECTION, by cell (the cell alone cannot say): an existence cell (`Person`, `Office`, `Rung`) closes when the
    Receipt's `mode` is `delete`; a Tenure's `until` closes when the Tenure, as the world ends, is closed on the
    Event's own tick (`until == emitted_at`; a Tenure the world no longer holds died with its holder, which only a
    close does); a `DocketItem` write closes when the Event's kind is in the `matter.` family (`matter.lapsed`,
    `matter.determined`; `docket.formed` opens). [ASSUMPTION; medium; Jordan to correct: the docket test is by kind
    family because the gate's Receipt carries no direction for that cell (`delta` is `None`); the Tenure test reads
    the world's end state, so a close and a reopening of one edge on one tick reads as a close.] Reads only."""
    records = _Records(w)
    tenures = {t.id: t for t in w.tenures}
    term_acts = {t.term.declared_by for t in w.tenures if getattr(t, "term", None) is not None}
    out: dict = {}
    for ev in (w.log if log is None else log):
        for r in ev.changes:
            if not isinstance(r, Receipt) or (ev.kind == TENURE_CLOSED and r.subject in w.offices):
                continue
            pair, _owner = records.of(r, ev)
            if pair not in CLOSE_CELLS:
                continue
            kind, field = pair
            if kind == "Tenure":
                t = tenures.get(r.subject)
                ends = t is None or (t.until is not None and t.until == ev.emitted_at)
            elif kind == "DocketItem":
                ends = ev.kind.startswith("matter.")
            else:
                ends = r.mode == "delete"
            if ends:
                out[ev.id] = ("act" if ev.id in act_of else "term" if term_acts & set(ev.causes) else "threshold")
                break
    return out


def closes(w, act_of: dict, bounds: list, log=None) -> list:
    """Per season: `{"by_act": Counter(Event kind), "by_clock": Counter(Event kind), "term": n, "threshold": n}` over the
    Events `closed_by` names; `bounds[s]` is the log index at which season `s` begins (`storybar.drive`'s).
    `term + threshold == sum(by_clock.values())`. Reads only."""
    log = list(w.log if log is None else log)
    by = closed_by(w, act_of, log)
    seasons = [{"by_act": defaultdict(int), "by_clock": defaultdict(int), "term": 0, "threshold": 0}
               for _ in bounds]
    season = 0
    for i, ev in enumerate(log):
        while season + 1 < len(bounds) and i >= bounds[season + 1]:
            season += 1
        how = by.get(ev.id)
        if how is None:
            continue
        row = seasons[season]
        if how == "act":
            row["by_act"][ev.kind] += 1
        else:
            row["by_clock"][ev.kind] += 1
            row[how] += 1
    return [{**r, "by_act": Counter(r["by_act"]), "by_clock": Counter(r["by_clock"])} for r in seasons]


def read_arcs(w, d, on_thrust=None, *, n=None, refused=None, log=None, unrestricted=False,
              self_fields=ARC_SELF, world_fields=ARC_WORLD) -> ArcReading:
    """`ARC(p, A)` over the world `w` and its driver `d`. Reads only.

    `on_thrust(act, occasion) -> thrust id | None` is clause (1); `None` (default) reads every act
    off-thrust. `refused` is the set of act ids the refusal null drops; by default
    `corpus_run.refusal_sets(w, n)[0]` with `n` the seasons run (default `w.tick`, which
    `corpus_run.attempts` needs only as the upper bound of the ticks it looks Events up at). `log`
    defaults to `w.log` (a test plants its own). `unrestricted=True` is the bookkeeping null: the
    rosters are ignored. The rosters are `validate_roster`ed on every call."""
    self_fields, world_fields = validate_roster(self_fields), validate_roster(world_fields)
    log = list(w.log if log is None else log)
    acts = tuple(w.acts)
    persons = tuple(sorted({a.actor for a in acts}))
    cand: dict = {}
    thrust_of: dict = {}
    if on_thrust is not None:
        if refused is None:
            refused = refusal_sets(w, w.tick if n is None else n)[0]
        for a in acts:
            t = on_thrust(a, _occasion_row(d, a))
            if t is not None and a.id not in refused:
                cand[a.id], thrust_of[a.id] = a, t
    if not cand:
        return ArcReading({}, {}, persons)

    reach = _reach(log, cand)
    records = _Records(w)
    selfs, worlds = defaultdict(list), defaultdict(list)
    dead: set = set()
    for ev in log:
        hit = reach.get(ev.id)
        if not hit:
            continue
        if ev.kind == PERSON_DIED:
            dead.update(hit)
            continue
        for r in ev.changes:
            if not isinstance(r, Receipt):
                continue
            # v10 CP-T02-01 (B10-09 close, antagonist D1): a death's SEAT Receipt names the OFFICE (its subject) with the
            # write's own field (`body`/`exists`), the one Receipt whose subject is not the record written
            # (`Subject.seat`); `records.of` would read it as a Person write owned by an Office id, or an
            # `(Office, exists)` world write. It is a death's, never a self or a world write. Only `Subject.seat`
            # mints one; every other `tenure.closed` Receipt names a Tenure id.
            if ev.kind == TENURE_CLOSED and r.subject in w.offices:
                continue
            pair, owner = records.of(r, ev)
            for aid in hit:
                if owner == cand[aid].actor:
                    if unrestricted or pair in self_fields:
                        selfs[aid].append(r)
                elif unrestricted or pair in world_fields:
                    worlds[aid].append(r)

    arcs: dict = defaultdict(lambda: defaultdict(list))
    for aid, rs in selfs.items():
        rw = worlds.get(aid)
        # clause (5), the literal test: some self Receipt is not some world Receipt
        if rw and any(a is not b for a in rs for b in rw):
            arcs[cand[aid].actor][thrust_of[aid]].append(aid)
    deaths: dict = defaultdict(list)
    for aid in dead:
        deaths[cand[aid].actor].append(aid)
    return ArcReading({p: {t: tuple(sorted(a)) for t, a in ts.items()} for p, ts in arcs.items()},
                      {p: tuple(sorted(a)) for p, a in deaths.items()}, persons)


# ---------------------------------------------------------------------------------------------
# THE L AND D TABLES (T0.02; `fable_rewrite.md` §C): legibility, and the depth from pressure to memory. ONE reading, so
# nine closers re-run the same one and quote a delta against the base reading. Its rows are FROZEN at the merge of the
# PR that built it: a later row that would change what one counts adds a row and alters no old one.
# ---------------------------------------------------------------------------------------------

#: The Event kinds a "closing" is counted in (L4), and the kinds of memory written (D, "memory written"). Names of
#: Event kinds the log carries, read as data by this one reading; they grade nothing.
L4_KINDS = (("deaths", ("person.died",)), ("verdicts", ("matter.determined",)),
            ("fields fought", ("field.won", "field.lost", "field.drawn")))
MEMORY_KINDS = ("scar.taken", "pursuit.moved", "stance.moved", "conviction.moved")

#: The class of a record a chain's acts name, mapped to the four subject kinds L6 counts. A class in none is not counted.
SUBJECT_KINDS = {"Person": "person", "Office": "office", "Rung": "place", "Site": "place",
                 "Record": "idea", "Proposition": "idea", "Claim": "idea"}

#: `chain_min_depth`: the cross-person depth from which an act ends a "chain" in L2, L3, L5, L6.
CHAIN_MIN_DEPTH = 3


def largest_term_watch(picks: list):
    """The chooser's `watch` hook (B09.13) for the D table's "memory read" row, appending to `picks` one entry per
    deliberation that has a question: `(person id, name of the largest-magnitude term of the pick, ...)`. `terms` are
    `choose.score_terms`' tuples, in `TERM_NAMES` order, and the pick is the sampler's top (`sampled[0]`), found
    in `ranked`. A pick whose terms are all 0 names `none`. The scoring term is read here, beside `causes[]`, because
    a remembered refusal or a wound a choice weighed is a score and never a cause (H060). Reads and records only."""
    from ..decision.choose import TERM_NAMES

    def watch(p, q, ranked, terms, sampled):
        if q is None or not sampled:
            return
        try:
            row = terms[next(i for i, c in enumerate(ranked) if c is sampled[0])]
        except StopIteration:
            return
        top = max(range(len(row)), key=lambda i: abs(row[i]))
        picks.append((p.id, TERM_NAMES[top] if row[top] else "none"))
    return watch


def own_continuations(d, read: ArcReading, log) -> int:
    """THE FOURTH LINK (B36.16): persons with an arc act that another act of the same person cites as a cause (an Event
    of the later act lists an Event the arc act emitted; a cause is always earlier in the log), so the arc is one he goes on
    from, not one that happened to him. Reads only."""
    arc_acts = {aid: pid for pid, ts in read.arcs.items() for acts in ts.values() for aid in acts}
    out = set()
    for ev in log:
        b = d.act_of.get(ev.id)
        if b is None:
            continue
        for c in ev.causes:
            a = d.act_of.get(c)
            if a is not None and a.id != b.id and arc_acts.get(a.id) == b.actor:
                out.add(b.actor)
    return len(out)


def _deepest_path(rows: dict, end: str) -> list:
    """The act ids of the longest cross-person path ending at `end`, first act first: at each step the antecedent of
    greatest depth (ties to the smallest id)."""
    path = [end]
    while rows[path[-1]]["cross"]:
        ants = [b for b in rows[path[-1]]["cross"] if b in rows]
        if not ants:
            break
        path.append(max(ants, key=lambda b: (rows[b]["depth"], b)))
    return path[::-1]


def ld_tables(w, d, bounds: list, picks=()) -> dict:
    """THE L AND D TABLES over one played world `w` and its driver `d` (`bounds` as `storybar.drive` returns them;
    `picks` as `largest_term_watch` filled). Reads only. Returns every figure as a count with its denominator, so a
    closer quotes a delta and a spread: `{"acts": n, "L1": ..., ..., "D": {...}, "arc": {...}}`.

      L1  acts with a person or world antecedent (class not `none`), and of those the acts whose class is `world`;
      L2  chain ends at cross-person depth `CHAIN_MIN_DEPTH` or more (acts no other act answers), and the greatest depth;
      L3  of those ends, the share on the single commonest verb sequence (along the deepest path) and that sequence;
      L4  closings: the Events of `L4_KINDS`, and the strands `world_q.concluded` reads concluded (`strife.terminal_for`);
      L5  persons who appear on three or more of those chains (a chain is the deepest path to one end);
      L6  chains whose acts name records of three or more subject kinds (`SUBJECT_KINDS`), of the chains;
      D   pressure to choice (= L1); choice to a consequence another answers (acts at depth `CHAIN_MIN_DEPTH` or more);
          consequence to memory written (the Events of `MEMORY_KINDS`); memory read by a later choice (the largest
          scoring term of the pick, per `picks`, by name); a person continues his own line (acts classed `own`, and
          the distinct persons who do);
      arc `read_arcs` with `on_thrust=ambition_thrusts(w)`: persons with an arc, the control with no predicate (must be
          0), and the on-thrust acts behind a death. ⚠ The default `on_thrust=None` reads false for every person, so
          a reading that omits the predicate reads the base as 0 for everyone."""
    from . import storybar as SB
    from .chronicle import chain_ends
    from . import strife
    rows = SB.read(w.log, d.act_of, bounds)["acts"]
    verb_of = {a.id: a.verb for a in d.act_of.values()}
    actor_of = {a.id: a.actor for a in d.act_of.values()}
    subject_of_act = {a.id: (a.payload.get("subject") if isinstance(a.payload, dict) else None) for a in d.act_of.values()}
    n = len(rows)
    cls = Counter(r["cls"] for r in rows.values())
    ends = chain_ends(rows, CHAIN_MIN_DEPTH)
    paths = [_deepest_path(rows, e) for e in ends]
    seqs = Counter(tuple(verb_of[a] for a in p) for p in paths)
    top_seq, top_n = seqs.most_common(1)[0] if seqs else ((), 0)
    on_chains = Counter(pid for p in paths for pid in {actor_of[a] for a in p})
    three_kinds = sum(1 for p in paths
                      if len({SUBJECT_KINDS[k] for a in p for k in [w.class_of(subject_of_act[a])]
                              if k in SUBJECT_KINDS}) >= 3)
    kinds = Counter(e.kind for e in w.log)
    fl = strife.world_q.flows_in(w, strife.terminal_for(w))
    memory = Counter(name for _pid, name in picks)
    on = ambition_thrusts(w)
    read = read_arcs(w, d, on)
    return {
        "acts": n,
        "L1": {"person_or_world": n - cls.get("none", 0), "world": cls.get("world", 0)},
        "L2": {"ends": len(ends), "max_depth": max((rows[e]["depth"] for e in ends), default=0)},
        "L3": {"top": top_n, "of": len(paths), "sequence": top_seq},
        "L4": {**{name: sum(kinds[k] for k in ks) for name, ks in L4_KINDS},
               "strands concluded": sum(1 for s in fl.strands if strife.world_q.concluded(w, s))},
        "L5": {"persons_on_3_or_more": sum(1 for c in on_chains.values() if c >= 3)},
        "L6": {"three_kinds": three_kinds, "of": len(paths)},
        "D": {"pressure_to_choice": n - cls.get("none", 0),
              "consequence_another_answers": sum(1 for r in rows.values() if r["depth"] >= CHAIN_MIN_DEPTH),
              "memory_written": {k: kinds[k] for k in MEMORY_KINDS},
              "memory_read": {"deliberations": len(picks), "largest_term": dict(sorted(memory.items()))},
              "own_line": {"acts": cls.get("own", 0),
                           "persons": len({r["actor"] for r in rows.values() if r["cls"] == "own"})}},
        "arc": {"persons": len(read.persons), "on_thrust": read.count(),
                "control_no_predicate": read_arcs(w, d).count(),
                "on_thrust_acts_behind_a_death": sum(len(v) for v in read.deaths.values())},
    }


def ld_lines(res: dict, seed: int, seasons: int) -> list:
    """`ld_tables`' figures as printed rows, one reading per line (`n / of` pairs spelled out)."""
    n = res["acts"] or 1
    pct = lambda a, b=None: f"{a} ({100 * a / (b or n):.1f}%)"
    d = res["D"]
    mem = d["memory_read"]
    return [
        f"L and D tables seed={seed} seasons={seasons} acts={res['acts']}",
        f"  L1 acts with a person or world antecedent  {pct(res['L1']['person_or_world'])}; of which world {pct(res['L1']['world'])}",
        f"  L2 chain ends at cross-person depth >= {CHAIN_MIN_DEPTH}  {res['L2']['ends']} (max depth {res['L2']['max_depth']})",
        f"  L3 share on the commonest verb sequence  {res['L3']['top']} of {res['L3']['of']}  {'-'.join(res['L3']['sequence']) or 'none'}",
        "  L4 closings  " + ", ".join(f"{k} {v}" for k, v in res["L4"].items()),
        f"  L5 persons on three or more chains  {res['L5']['persons_on_3_or_more']}",
        f"  L6 chains touching three subject kinds  {res['L6']['three_kinds']} of {res['L6']['of']}",
        f"  D pressure to choice (= L1)  {pct(d['pressure_to_choice'])}",
        f"  D choice to a consequence another answers (depth >= {CHAIN_MIN_DEPTH})  {pct(d['consequence_another_answers'])}",
        "  D consequence to memory written  " + ", ".join(f"{k} {v}" for k, v in d["memory_written"].items()),
        f"  D memory read: largest term of the pick, over {mem['deliberations']} deliberations  "
        + (", ".join(f"{k} {v}" for k, v in mem["largest_term"].items()) or "none"),
        f"  D a person continues his own line  {pct(d['own_line']['acts'])} ({d['own_line']['persons']} persons)",
        f"  arc: persons with an arc on an ambition's thrust {res['arc']['on_thrust']} of {res['arc']['persons']} actors "
        f"(control, no predicate: {res['arc']['control_no_predicate']}); on-thrust acts behind a death "
        f"{res['arc']['on_thrust_acts_behind_a_death']}",
    ]


def main(argv=None) -> int:
    """`python -m engine.season.harness.arc --seed S --seasons N [--tables]`: persons with an arc, by four readings;
    with `--tables`, the L and D tables (`ld_tables`) after them."""
    import argparse
    from . import storybar as SB            # lazy, as `read_arcs` already imports it: storybar builds the realm
    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--arm", choices=SB.ARMS, default="off")
    ap.add_argument("--cap", type=int, default=None)
    ap.add_argument("--tables", action="store_true", help="also print the L and D tables (T0.02)")
    args = ap.parse_args(argv)
    picks: list = []
    w, d, bounds = SB.drive(args.seed, args.seasons, args.arm, args.cap,
                            watch=largest_term_watch(picks) if args.tables else None)
    on = ambition_thrusts(w)
    read = read_arcs(w, d, on)
    print(f"arc seed={args.seed} seasons={args.seasons} arm={args.arm} cap={args.cap}")
    print(f"  actors                        {len(read.persons)}")
    print(f"  no predicate (control)        {read_arcs(w, d).count()}")          # must be 0
    print(f"  persons with an on-thrust act writing actor and world  {read.count()}")
    print(f"  shuffled-causes null          {read_arcs(w, d, on, log=shuffled_causes(w.log, args.seed)).count()}")
    print(f"  rosters ignored (upper bound) {read_arcs(w, d, on, unrestricted=True).count()}")
    print(f"  on-thrust acts behind a death {sum(len(v) for v in read.deaths.values())}")
    print(f"  persons whose later act cites their own arc act (the fourth link) {own_continuations(d, read, w.log)}")
    print(f"  actors no longer in the world (their acts read off-thrust) {sum(1 for p in read.persons if p not in w.persons)}")
    if args.tables:
        print("\n".join(ld_lines(ld_tables(w, d, bounds, picks), args.seed, args.seasons)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
