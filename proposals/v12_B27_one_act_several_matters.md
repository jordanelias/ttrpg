# One act, several matters: the bundle's design (v12 B27.14)

## Status: PROPOSED (design-first item B27.14 of Batch B27-sc-proceedings; reference only, CLAUDE.md §0.05: nothing here is a mechanism until a build lands it in `engine/season/`; its build is HELD on this file's merge, ED-1094, and on a batch naming it, D-18)

Source: `proposals/2026-11-12-subsystem-audit-suite/proposals/U5c_SC_proceedings_residue.md` §3 ("PRES §3",
G-25), and `ED-SC-0038` (Jordan, 2026-09-26: *"you can win on one thing but partially lose three items and
lose completely on five"*; *"all of these games may concern more than one topic or the topic is a bundle of
subtopics, and we need to be able to handle conditions and stuff"*). The plan item is
`workplans/valoria_master_workplan_v12_part31.md` `### B27.14`.

Read at `0370ba3cc` (B27.01 to B27.12 landed, B27.13 falsified and unbuilt). Every key, roster and symbol
below was `git grep`-ed on that tree; the line quoted is the line read (`file:line` at `0370ba3cc`). A
design document is cited for intent and vocabulary only (CLAUDE.md §0.05); what makes the bundle behave is
the code each point names.

**What it adds.** No second case-file carrier, no new Record kind, no new docket-item key, no new edge
kind, no new gate basis, no new entry. It adds one payload key on `open_case` (`matters`), one content key
on the existing `case` kind (`conditions`), one stage label beside B27.01's (`determined`), one typed
conjunct on `determine` (`condition`), a per-matter filter in two B27.01 readers, and a widening of one
existing owner (`world_q._docketing_ref`) from one matter to the act's matters. Each is stated below with
the reader that owns it, the ladder step that decided it (CLAUDE.md §0's five steps), a falsifier and a
control.

## §0 What the tree gives the design (read at the open)

### §0.1 What CR-61 as landed in B24a gives the case file: no content keys

PRES §3 waited on *"CR-61 (the case file names its matters)"*. B24a has landed CR-61, but not in that
shape: **the case file names nothing; the docket item names the file.**

- `engine/season/rosters.yaml:244-250`, the `case` Record kind:
  > `# THE CASE FILE (v12 B24a.05, CR-61): the Record `open_case` mints for a docketed matter, its stages the RITE'S ...`
  > `# `world_q.case_file_of`. NO KEYS: the matter is on the docket item and nothing reads a content key of it (a kind lands with its readers; `text: []` is the shape, and a`
  > `# later position that reads one -- B25.09's `charge` -- adds it here).`
  > `case:         []`
- `engine/season/queries/world_q.py:289`: `DOCKET_CASE = "case"`.
- `engine/season/queries/world_q.py:300`, inside `case_file_of`, the one reader:
  > `return item.get(DOCKET_CASE) or item.get(DOCKET_PETITION)`
- `engine/season/loop/effects_information.py:220`, the one shape owner of a docket item:
  > `def _docket_item(matter, arrangement, petition, date=None, arranger=None, rig=0.0, case=None) -> dict:`
- `engine/season/loop/effects_information.py:508`, the file minted once, content `None`:
  > `made = _mint_document(w, a, CASE_KIND, None, _seat_rung(w, a), stages=_declared_stages(...))`

So the reference runs **item → file**, and nothing in `_docket_item`, `case_file_of`, `case_file_for` or
`case_file_held` assumes one item per file. A bundle is several items carrying the same `DOCKET_CASE`.
That is the design's spine, and it coins no carrier. The answer to "what does the file give" is therefore:
**no content keys today; this design adds the first (`conditions`, point 4), which the `case` row's own
note anticipates ("a later position that reads one ... adds it here").**

### §0.2 What B27.01 gives: stages keyed by matter, two counts not yet

- `engine/season/queries/inputs.py:487`: `FAILED_STAGE, DISMISSED_STAGE, VERDICT_STAGE_CELLS = "failed", "dismissed", 4`.
- `engine/season/loop/effects_information.py:837` (`_failed`):
  > `new = [(w.tick, FAILED_STAGE, a.id, party)] + ([(w.tick, DISMISSED_STAGE, a.id, party)] if dismisses else [])`

  **The fourth cell of a `failed` or `dismissed` stage is the matter.** B27.01 already writes a per-matter
  row onto a file.
- Two of B27.01's readers already filter on that cell:
  `engine/season/queries/world_q.py:370` (`reopening_barred`, the one reader of `fresh`)
  > `if r.kind in (CASE_KIND, "petition") and any(is_dismissed(st) and st[3] in matters and within(st[0]) for st in r.stages):`

  and `engine/season/queries/world_q.py:458` (`something_new`, the one reader of the waiver)
  > `if r.kind in (CASE_KIND, "petition") and (r.id in files or any((is_dismissed(st) or is_failed(st)) and st[3] in matters for st in r.stages)):`
- Two do not. `_failed`'s count, `engine/season/loop/effects_information.py:834-835`:
  > `since = max((n for n, st in enumerate(stages) if is_dismissed(st)), default=-1)`
  > `dismisses = sum(1 for st in stages[since + 1:] if is_failed(st)) + 1 >= ARRANGEMENTS[row or _FALLBACK_ROW]["ballots"]`

  and `sitting_asked` (the one reader of `sitting`), `engine/season/queries/world_q.py:386`:
  > `if any(is_failed(st) and st[0] >= (w.tick if since is None else since) for st in rec.stages):`

  Each counts every `failed` stage on the file, whatever matter it names. With one item per file that is
  the same count; with a bundle it is not (point 5).

### §0.3 What a "matter" is in this tree

- `engine/season/verb_table.yaml:1564`: `open_case`'s `referent_class: Person`.
- `engine/season/queries/world_q.py:675` (`slot_for`): *"ONLY A PERSON FILLS A SLOT"*.
- `determine`'s first conjunct (`engine/season/verb_table.yaml`, the `determine` row): `kind: Person`,
  `conjunct: party`; and `_eff_determine` reads the docket by the party,
  `engine/season/loop/effects_information.py:723`: `rows = docketed_under(w, party)`.

A docketed matter is the person the case is about. A bundle's matters are therefore **several persons
before one bench on one file** (the accused of one affair, tried together). Several charges against ONE
person are not composable on these carriers: `docketed(w, matter)` keys by the person, and a
determination that had to say which of his charges it decides would carry two referents, the trap
`_eff_determine`'s own docstring records at `engine/season/loop/effects_information.py:634`: *"because a
computed act carries one referent and that reading needs two"*. That reading waits on B25.09's `charge`
(the `case` row's note above) and is outside this design (§7).

---

## §1 Point 1 — one docket item per matter; a bundle is several items opened by one act, tried at one sitting

**Stated (copied, PRES §3):** "One docket item per matter already gives one margin per matter. A bundle is
several docket items opened by one act and tried at one sitting."

**What the tree shows.** A margin is one `determine` act's: the proceeding's close returns verdicts per
ADJUDICATOR, not per matter (`modules/social_contest/proceeding.py:1245`: *"THE CLOSE: `(verdicts, ruled)`
... take ONE normal for each adjudicator"*), and `_eff_determine` binds the one `subject` it names and
clears only that matter's items (`engine/season/loop/effects_information.py:807`, `for item in items:`
over `docketed(w, party)`). So one item per matter, each determined by its own act, already yields one
margin per matter. The bundle adds no outcome vector; ED-SC-0038's per-matter outcome is one act per
matter. "One sitting" is one Date: the tree's sitting is a standing court
(`engine/season/queries/world_q.py:723`: *"ONE CONVENE IS A STANDING COURT"*), and every item of a bundle
carries the same `date` (point 2).

**Decided:** a bundle's matters are DISTINCT persons (step 4, precedent: §0.3's three sites). Two items of
one bundle naming the same person would be cleared together by one determination (`docketed(w, party)`
returns both) and refused as two rows by `len(rows) > 1` (`effects_information.py:729`), so a repeated id
is refused at construction (point 2).

- **Falsifier:** in the build's hand-built world, one `determine` on matter A that changes the `matter` of
  B's item, or writes a stage naming B. Either means a margin is not per matter.
- **Control:** an `open_case` carrying no `matters` key mints one file and one item, byte-equal to the
  parent commit's (the realm hash at seed 0, one season, equal: no computed act carries `matters`, §2).

## §2 Point 2 — (a) `open_case`'s payload may carry `matters: (id, …)`; `_eff_open_case` appends one docket item per matter, all naming one case file

**Stated (copied, PRES §3):** "(a) `open_case`'s payload may carry `matters: (id, …)`; `_eff_open_case`
appends one docket item per matter, all naming one case file;"

**The key's name.** `matters` collides with the roster `rosters.yaml: matters` (V2 p2 §G, *"WHAT AN ITEM MAY
BE"*: kinds of evidence, `rosters.yaml:4264`). **Kept as `matters`** (step 4, precedent): the tree already
says "matters" for docketed matters in `world_q.undated_matters`, `matters_awaiting`, `_matters_of` and
`sittings_before`'s `(matter, ...)` tuple (`world_q.py:738`, `tuple(dict.fromkeys(matters))`), and
`DocketItem.matter` is the field each item fills. The build's glossary row (*bundle*) names the collision.

**Decided, the payload (step 4, precedent `new_items_malformed`, `world_q.py:435`, an Act-schema cell
refused by the effect before anything is built):**

1. Absent, the act is today's: `matters` reads as `(subject,)`.
2. Present, it is a list of distinct person ids whose FIRST is the act's `subject`, so every typed conjunct
   asked of `subject` (`authority`, `fresh`) is asked of the bundle's first matter. Anything else
   (empty, a non-id, a repeat, a non-person, a first that is not `subject`) is refused at construction
   (`NO_CHANGE`, `case.refused` on `write`).
3. A computed `open_case` carries no `matters`: no operand channel names it, as for the item's other keys
   (`effects_information.py:471`: *"A COMPUTED `open_case` carries neither (no operand channel names
   them"*). The bundle is a hand-built route until a chooser forms one; the build states this as its reach,
   not as a defect (the lesson of B27.13's `BUILT OUT` reading).

**Decided, the further matters are asked what `subject` is asked (step 5, architecture).** A typed
conjunct cannot ask about the act's own payload (PRES §4.5, `04` §F.24a), so the effect asks the SAME
owners of each matter after the first, before anything is built (every decline first, as
`_eff_open_case`'s docstring orders: the docket append is not restored by the gate):

- the authority half: `state/gate.py:1043`, `scope_reaches(w, seat, rung)`, of `place_of(w, m)` (the
  reading `world_q.py:7070` gives the `scope` basis);
- the re-opening half: `world_q.reopening_barred(w, m)`, waived by `world_q.something_new` read for `m`
  (the one reader gains a matter parameter, defaulting to the act's subject; no second reader);
- the restart half: `case_file_held` over `docketed(w, m)` (`effects_information.py:506`, `if
  any(case_file_held(w, i) for i in items):`), per matter;
- ONE SITTING: every matter's `slot_for(w, m)` is the same slot, or every one is `None`. A bundle whose
  matters would be heard at two venues is refused (it is two cases). The first item fills the slot
  (`effects_information.py:524`, `slot.update(_docket_item(...))`); each further item is appended by
  `_docket_item` with that slot's `date`, so `sittings_before` lists them under one Date in docket order.

A refusal of a further matter is keyed `write`, not `fresh` or `authority`: the keyed refusals belong to
the typed cell, which asks only `subject`. Named, not hidden.

**Decided, the one file and the items.** One `_mint_document` (the file, `effects_information.py:508`),
then one `_docket_item(m, arrangement, petition, date, arranger, rig, case)` per matter, in `matters` order,
inside the one `perform`. The bundle shares the act's `arrangement`, `petition` and `rig`: one sitting is
heard under one row and one rite. The receipt names the file, as today; the appends ride on it.

**Decided, the one owner widened (step 5).** `world_q._docketing_ref` (`world_q.py:760`) returns the
docketing act's `subject` alone (`world_q.py:767`: `return act.payload.get("subject") ...`). Its three
readers would then see only the bundle's first matter: `lapsing_items` (`world_q.py:862-864`, `ref =
_docketing_ref(w, e)` ... `by_ref[ref] = e`) would find no beginning for a further item, so a dateless
further item would never lapse; `docketed_by` (`world_q.py:791`) would not tell a witness of the opening
that the further matters were docketed; `reopening_barred`'s lapse half (`world_q.py:372`) would not bar
them. The build widens the one owner to return the act's matters (`subject` first), and its three readers
iterate; no reader of a docketing Event reads the payload any other way.

**After a bundle item is determined** its dict stays on the docket with `matter: None` and the Date, which
`open_slots` (`world_q.py`, *"A slot a determination emptied ... is open again"*) reads as an open slot of
that sitting. A bundle of N leaves up to N slots at its Date; later cases fill them first. Named as an
observable, not a defect: the standing court already hears matters one after another.

- **Falsifier:** a bundle of N matters that leaves a number of docket items naming the file other than N;
  or a further item, dateless, that does not lapse at `docket_lapse` while the first does (the owner was
  not widened); or a bundle admitted whose matters `slot_for` would seat at two venues.
- **Control:** `open_case` without `matters`: the docket, the file and the `case.opened` Event byte-equal
  to the parent commit's; `lapsing_items` on a world with no bundle returns the parent's list.

## §3 Point 3 — (b) a sitting tries each item in docket order through the same entry

**Stated:** "(b) a sitting tries each item in docket order through the same entry;"

**The same entry.** Each item is tried by its own `determine` act: the one `determine` row (its typed cell,
its `contests: "a verdict"`, its four bands) and the one `social_contest` entry the row reaches. There is
no bundle entry and no loop over items inside one act (that would be a scale-local dialect beside the
proceeding, and would need an outcome vector the close does not return, §1). The bench is already asked
about a Date's several matters in one question: `world_q.py:6513`, *"Several matters ride one question
(`H-94`'s single referent widened for this source only"*, keyed on the matters `sittings_before` lists.
Step 4 (precedent: that question).

**Docket order. Decided (step 5): docket order is the order the bench is OFFERED the matters, not an order
imposed on the acts.** `sittings_before` already lists a Date's matters in docket order
(`world_q.py:738`), and the bundle's items enter in `matters` order (point 2), so the question lists them in
the opener's order. The order in which `determine` acts FOLD is `resolve`'s single owner,
`engine/season/loop/resolve.py:1675`: *"S27: FIVE STRATA, then S32 rest 3's CONTENT-DERIVED
canonicalization WITHIN each"* (`_canonical_order_with_precedence`). Sorting determinations by docket
position as well would be a second ordering of one quantity, a SMOOTH defect (CLAUDE.md §0.06: *"two
ladders for one quantity"*). Where the order between two matters decides something, it is said by a
condition row (point 4), and read where it is said. REJECTED: `Act.after` (`state/carriers.py:804`, read by
`resolve.py:1361::_sequence_refusal`, ruling A-9), which hangs one act on the band of the act before it in
the CHOOSER's scene: an order the judge chooses, not one the file holds.

**The evidence is the file's (step 5, and the stage shape).** The same entry reads the same file: speeches
file onto `case_file_for(w, matter)`, which for every bundle matter is the one file, and a `filed` stage
names no matter (`_eff_speak`: `(tick, "filed", side, rung, ref, weight x its share, origin, act)`). So an
item entered at one matter's hearing is before the bench at another's, as in a joint trial. Splitting it
per matter would need a matter cell on `filed`, which nothing reads; the spill is the price a bench pays
for trying the accused together, and the opener chose it (ROBUST: a strategic choice with a cost).

- **Falsifier:** any bundle matter decided by a path other than a `determine` act through the one row (the
  build adds a second caller of the proceeding entry, or one act writes two matters' outcomes); or the
  build's RESOLVE order of two bundle determinations differs from `_canonical_order_with_precedence`'s.
- **Control:** a single-matter sitting's `determine` Event, its `ending` and its file stages byte-equal to
  the parent's under the same seed.

## §4 Point 4 — (c) a condition between matters is a row of the case file, not code

**Stated:** "(c) a condition between matters is a row of the case file, not code."

**Decided, where the row lives (step 4, precedent the `case` row's own note: "a later position that reads
one ... adds it here"; step 5 for content over stages).** The `case` kind gains ONE content key,
`conditions` (`rosters.yaml: record_kinds.case: [conditions]`), written once by the bundle's `open_case`
(`_mint_document`'s content, today `None`) and never changed. A condition is something the opener declares
when he opens the case, which is what a document's content is; a `stage` is something an act later does to
the file (`filed`, `failed`, `voided`), and a stage at mint would be a clock stage MATTER ripens. No
arrangement row: a row is a procedure of many cases, a condition is one case's. No second carrier: the
file is the one case file.

**The row.** Each condition is `(matter, after, at)`: *`matter` is tried only once the file carries a stage
labelled `at` naming `after`*. `matter` and `after` are two different members of the bundle's `matters`;
`at` is one of the two stage labels that END a matter on the file, held as one tuple beside the labels in
their one owner, `queries/inputs.py` (`DISMISSED_STAGE`, and `DETERMINED_STAGE`, below). The construction
refusals are the payload's (point 2): a member outside the bundle, a self-condition, an `at` outside the
tuple, or a cycle (which would refuse every item it touches until the lapse).

Two shapes, both ordinary practice, from the one row: an ALTERNATIVE (*B is tried only if the case against
A is dismissed*: `(B, A, dismissed)`) and a DEPENDENT matter (*the accessory is tried only if the principal
is bound*: `(B, A, determined)`).

**Decided, the stage it reads (step 5).** A binding leaves no stage on the file today: `_eff_determine`
appends to the file only the items a sitting entered or struck (`effects_information.py:798`, `case =
case_file_for(w, party) if listed else None`). The build writes, at the three disposing bands, `(tick,
"determined", act, party)` (`DETERMINED_STAGE`, the same `VERDICT_STAGE_CELLS` shape `_failed` writes), on
the file `case_file_for` names, under the same receipt. It lands WITH its reader, the condition conjunct,
as a kind does (`rosters.yaml` `case` note). It is written on every file, not only a bundle's: one shape for
every band is SMOOTH's *"calculations consistent in methodology"*, and a stage written only where a reader
happens to exist would be a data-shaped special case. The build declares it a HASH MOVER wherever a
`determine` binds a matter with a case file. The alternative, named and not taken: the condition reader
could read the log's `matter.determined` Event (`verb_table.yaml:502-504` emits it at the same three bands)
instead of a stage, as `_lapse_pairs` and `lapsed_at` read the log (`queries/world_q.py:325-344`). The lapse
reads the log only because MATTER cannot write a `(Record, stages)` cell, a RES cell the gate would refuse
(`world_q.py:319-320`); the determination is written inside the fold, which can write a stage, so the stage
is the reading this design takes, and it is a hash mover outside bundles (a `determine` that binds a matter
with a case file now writes a stage, whether or not any condition row reads it).

**Decided, the reader (step 4, precedent B27.01's `sitting` and `fresh`).** `determine`'s typed cell gains
a seventh conjunct, `condition`, a `relation` (form 5) stem of the subject, as `sitting` and `case_file`
are (`data/requires.py:877`), with its refusal key in `emits_on_refusal` (`determine.refused`, keyed
`condition`; the loader checks the keys are exactly the row's failable clauses). Its one owner is a new
`world_q` reader: for each condition row on the file `case_file_for(w, subject)` names whose `matter` is the
subject, the file carries a stage labelled the row's `at` whose fourth cell is the row's `after`. A file
with no `conditions` reads True. It asks the subject only, so `04` §F.24a holds. A matter whose condition
can no longer hold (A bound, B waits on A's dismissal) is not written off by code: its item waits and is
taken by MATTER's existing lapse (`loop/matter.py`'s pass, `docket_lapse`), which `fresh` then reads.
`void_cause` (`world_q.py`, B27.12) answers `None` for any key but `bench` and `quorum`, so a refusal on
`condition` is never read as a mistrial.

- **Falsifier (the item's):** a condition written as code: any branch in the build that names a stage
  label, a matter or a pair other than by reading the row (grep the build's diff for a label literal outside
  `queries/inputs.py`); or a second place a condition is stored. Run: in the hand-built world, a bundle with
  `(B, A, dismissed)` where A is bound: B's `determine` must be refused keyed `condition`; if it reaches the
  roll, the row is not read.
- **Control:** a bundle with no `conditions`: no `determine` is refused on `condition`, and every file of a
  world with no bundle has content `None` as at the parent.

## §5 Point 5 — how B27.01's `ballots`, `sitting` and `fresh` read when several items name one case file

**Decided: PER MATTER, by the stage's fourth cell. Ladder step 4 (precedent):** B27.01 already writes the
matter into every `failed` and `dismissed` stage (§0.2, `effects_information.py:837`), and two of its own
readers already read that cell (`reopening_barred`, `world_q.py:370`; `something_new`, `world_q.py:458`).
The two that do not are made to, so all four readers of the verdict stages read one way. ED-SC-0038's
ruled intent (*per-matter outcomes*) is what this serves; a per-file count would let one accused's
failures dismiss another's case and one accused's failure bar the other from being asked at that sitting.
Since `open_case` declines a matter already before the room, per matter is also per item.

| B27.01 reading | owner | per matter, as built here |
|---|---|---|
| `ballots` (the count that dismisses) | `_failed`, `effects_information.py:834-835` | count the `failed` stages naming the party since the last `dismissed` stage naming the party; the row's `ballots` is the bundle's one row's (`docketed_under`), so the number is per file and the count per matter |
| `sitting` (one asking per sitting) | `sitting_asked`, `world_q.py:386` | a `failed` stage naming the subject at or after the tick the Date fired; the bench may ask A and B at one sitting, each once |
| `fresh` (dismissal half) | `reopening_barred`, `world_q.py:370` | unchanged: already `st[3] in matters` |
| `fresh` (lapse half) | `reopening_barred`, `world_q.py:372` | with `_docketing_ref` widened (point 2), a lapse of the bundle's docketing Event bars every matter of it EXCEPT one the file shows ended before the lapse (a `determined` or `dismissed` stage naming it at or before the lapse's tick): a bound co-accused is not barred by his fellow's lapse |
| `new_items` (the waiver) | `something_new`, `world_q.py:442` | read for each matter (point 2); what is spent is the file's `filed` and `excluded` stages, per file, as the evidence is (point 3) |
| `lapsed_at(w, file)` | `world_q.py:336` | unchanged: its question is the file's, and its matter-level reading is the lapse-half row above |
| `voided` (B27.12) | `_voided`, `unvoided_refusals` | unchanged: the stage names the refused act, whose subject is the matter, so it is per matter already |

- **Falsifier:** a hand-built bundle at `ballots` 2: one `Failure` on A, then one on B. If B's matter is
  dismissed, the count is per file. And with one `Failure` on A at a Date, a `determine` on B at the same
  Date refused keyed `sitting` means the sitting reading is per file.
- **Control:** a single-matter file: the counts, the `sitting` refusals and the `fresh` refusals equal the
  parent's under B27.01's own tests (`engine/season/tests/test_proceedings_residue.py`,
  `engine/season/tests/test_u7_remit.py`), unchanged and green.

## §6 The gate the design states for its build

**Stated (the item's):** "a hand-built world in which one sitting binds on one matter and dismisses
another, each with its own `terms`."

Built on `engine/season/harness/governance_spine.py:762`, `build_hearing(seed)`, whose Mayor
`open_case`s `ACCUSED` (`governance_spine.py:756`, `ACCUSER, ACCUSED = "lp_accuser", "lp_accused"`;
`:767`). The build's test places a second accused at the hearing's place (`HEARING_PLACE`, `:783`'s
`place_person` call) and opens the case as a hand-built bundle, `matters: (ACCUSED, <the second>)`, in
place of the single case, at `ballots` 1, under `PYTHONHASHSEED=0`. Planted bands: `Success` on the first, `Failure` on
the second, at one Date. Observed:

1. the first: a disposal edge owned by him, its `degree` `Success`, its id naming its own act
   (`_disposal`, `effects_information.py:986`: *"its id is byte-identical to the pre-SC-03a one
   (`oblige:<seat>:<act>`)"*) and its term declared by that act (`H-159`); a `determined` stage naming him;
2. the second: no edge; a `failed` and a `dismissed` stage naming him and his own act; a
   `matter.dismissed` Event;
3. both items written back to `matter: None` under the one Date; one file; the second's determination not
   refused on `sitting` by the first's band.

`[ASSUMPTION: "each with its own `terms`" is read as each matter's own outcome: the bound one's edge with
its own act's degree and term, the dismissed one's own stages. Basis: PRES names no key; `TERM_KEY`
(`loop/predicates.py:247`) is `confer`'s payload word, and a disposal's term is the one its own act
declares.]` A second test runs the condition (§4's falsifier) and a third the per-matter count (§5's).

## §7 What this design does not decide

- **Several charges against one person** (one man, several counts, R-04.c3's "several charges" read
  literally) are not composable on the landed carriers (§0.3): it needs a docket item keyed by something
  other than the party, and a determination naming which count it decides. It is the successor of B25.09's
  `charge` key, not of this design.
- **A computed bundle.** No chooser forms `matters`; the build's reach is the hand-built world (§2).
- **Concurrent or consecutive sentences across a bundle**: a relation between two disposals, not a
  condition on a trial. Not named by PRES; nothing here reads it.

## §8 Decisions needing Jordan

None survives CLAUDE.md §0's ladder. Each decision above names its step (4 or 5); none overwrites ratified
canon, and the one design choice with two defensible games (a bundle of several accused, or of several
counts against one) is settled for THIS design by step 3/4: PRES §3 defines the bundle in the docket's own
terms ("one docket item per matter"), and the tree's matter is a person (§0.3). The other reading is a
later design's, on a carrier not yet landed.
