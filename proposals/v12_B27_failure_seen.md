# A failure's severity by who saw it — design (H-219)

## Status: PROPOSED (`Item: B27.23`, V12 Batch B27-sc-proceedings; design-first, no code; the build is HELD on this file's merge, ED-1094's default unless held back. Reference only, CLAUDE.md §0.05: nothing here resolves anything at runtime, and nothing here is cited as the reason a behaviour is correct.)

## What this file decides

`engine/season/hole_register.yaml` H-219 (`:4738`, `kind:      "PRODUCER"`, `grade:     "absent"`)
records the intent and why it was stopped:

> `hole:` (`:4740`) "FAILURE'S SEVERITY BY THE OBSERVER SET (proceedings `19_PLAN.md` step 21, intent: the
> observer set of the failing Event at WITNESS, minus the actor, against one floor -- a failure seen by
> nobody writes the actor's own stance and stops, one seen by enough others also fires the row's
> TERMINAL write). STOPPED at v9 SC-02 `22a`, not built: there is no consequence for the floor to gate."

> `owner:` (`:4742`) "the degree-keyed `writes:` of the contested social rows (`verb_table.yaml` `speak`,
> `determine`, `tell`) and WITNESS (`loop/witness.py`), where the observer set is formed
> (`epistemic.observers_for`)"

The stop gave two reasons (`cite:`, `:4748`): "*writes the actor's own stance* has no value (`H-63`)" and
"*the row's terminal write* has no row: a barrier-scoped observer count built now would be read by
nothing (ID-13)". Both were measured at tree `ece00cfd`, before Batch B24 and before B27.01 to B27.12.
This file re-reads them on the tree at `0370ba3cc` and decides the four points the item names: (1) the
value a failure seen by nobody writes; (2) per row, the terminal write a failure seen by enough others
fires; (3) the floor, as a setting with a control; (4) the gate.

Every key, roster and symbol below was `git grep`-ed at `0370ba3cc`; each quotation is the line at the
cited location. **No carrier is added.** Each decision composes on a write, a setting, a reader or a
kind that already exists. The one new thing a build would author is a setting (point 3) and its
hole-register NUMBER row.

**The rule in one sentence, as decided below:** *every failure moves its actor by the consequence the
row already applies to him; a failure that enough others saw with their own eyes is also final: it
fires at once the write the row otherwise reaches only at its limit.*

---

## 0. What the tree holds at `0370ba3cc` (the reading the decisions compose on)

**The Failure bands of the rows in scope** (`engine/season/verb_table.yaml`):

| row | `writes:` at `Failure` | `emits:` at `Failure` | who wrote it |
|---|---|---|---|
| `determine` | `:496` `Failure:      ["Record.stages", "DocketItem.matter"]` | `:505` `Failure:      ["matter.undetermined", "matter.dismissed", "matter.voided"]` | B27.01 (the `failed` stage; the `dismissed` one at the file's `ballots`-th), B27.12 (`voided`) |
| `speak` | `:2041` `Failure:      ["Record.stages"]` | `:2047` `Failure:      ["matter.turned"]` | B24.25 (the `excluded` stage on each cited item) |
| `tell` | `:2205` `Failure:      []` | `:2210` `Failure:      ["news.untold"]` | T4 (`ED-IN-0282`); `:2221` "`writes:` IS `[]` AT EVERY BAND AND THAT IS LAWFUL RATHER THAN A HOLE" |
| `argue` (not an owner row; the item's dependency) | `:141` `Failure:      ["Person.pursuits"]` | `:147` `Failure:      ["argument.lost", "pursuit.moved"]` | B27.07 (a lost argument moves the arguer) |

So the register's measurement (`:4748`: "`speak`, `tell` and `determine` write `[]` at `Failure`") is no
longer true for two of its three rows. That is the first input to the ladder below.

**`determine`'s Failure, as built** (`engine/season/loop/effects_information.py`):

- `::_failed` (`:816`), docstring `:817`: "A FAILED DETERMINATION IS COUNTED ON THE CASE FILE, AND
  DISMISSES AT THE FILE'S `ballots`-TH." The limit is one line, `:835`:
  `dismisses = sum(1 for st in stages[since + 1:] if is_failed(st)) + 1 >= ARRANGEMENTS[row or _FALLBACK_ROW]["ballots"]`.
- The dismissal appends the `dismissed` stage (`:837`) and takes the matter off the docket (`:840-844`,
  `item["matter"] = None`), its receipt earning `matter.dismissed`; a failure the file survives earns
  `matter.undetermined` (`:845`). "one determination is one Event" (`verb_table.yaml:506`).
- `ballots` is B27.01's key (`engine/season/arrangements.yaml:64`): "how many times a row's bench may be
  asked and fail before the matter is dismissed"; `:65-66` "No seeded row carries it, so each dismisses
  on its first failed determination; a row that wants the Venetian shape authors `ballots: 3`."
  (`engine/season/tests/test_arrangements.py:334` asserts every shipped row reads 1.)
- `::_voided` (`:848`, B27.12): a sitting that could not decide "decides nothing here: NO TENURE OPENS,
  no failed ballot is counted (so the matter is not dismissed) and `consequence_pursuits` is not called".
  A void is not a failure; nothing below touches it.
- At `Failure` "NO TENURE OPENS and `consequence_pursuits` is not called (H-221 stands)" (`:818`).
- B27.02's band map cannot carry a Failure disposal: `engine/season/data/verbs.py:1623`
  `DISPOSING_BANDS = frozenset(band for band, writes in VERB_TABLE["determine"].writes_by_degree.items() if any(pair.startswith("Tenure.") for pair in writes))`,
  and `:1621-1622`: "a band not here is a failure and dismisses, not disposes".

**The actor's own interior, where the tree already moves it** (`engine/season/queries/person_q.py`):

- `::consequence_pursuits` (`:1402`): "`p`'s pursuits after HIS OWN act of `verb` resolved at
  `degree`"; each held pursuit "moves by `gain * DEGREE_STEP[degree] * pursuit_lean(verb, e)`", "a
  failure moves him AGAINST the way the act points"; `gain` is `Fixtures.pursuit_shift`
  (`engine/season/data/fixtures.py:516` `pursuit_shift=0.1,                 # `H-221`, swept 0 (control) / 0.1 (SHIPPED) / 0.25`).
- `engine/season/data/rosters.py:1775` `DEGREE_STEP = {_DEGREE_LABEL[d]: _DEGREE_ORDINAL[d] - _DEGREE_ORDINAL[_Degree.PARTIAL]`
  — read at `0370ba3cc`: `{'Overwhelming': 2, 'Success': 1, 'Partial': 0, 'Failure': -1}`.
- `::argued_pursuits` (`:1425`): "`mover` is the hearer of a won argument, and (B27.07) the arguer of a
  lost one."
- `_eff_determine` already calls the consequence at the moving bands
  (`effects_information.py` `moved = consequence_pursuits(judge, a.verb, res.degree, w.fixtures.get("pursuit_shift"))`),
  earning `pursuit.moved` on the judge's own receipt only when a pursuit moved.
- The alignment rows `pursuit_lean` reads (`data/verbs.py::align`, read through the loader at
  `0370ba3cc`): `determine` `hierarchical_equal` -1.0, `partisan_equitable` 0.6 (`rosters.yaml:5676`,
  `:5786`), every other axis 0; `speak` `grandiose_humble` -0.4 (`rosters.yaml:5959`
  `speak:          -0.4    # derived: presses a docketed matter before a convened body ...`), every other
  axis 0; `tell` and `argue` are under `uncelled:` (`rosters.yaml:5598`, `:5536`) and read 0 on all seven.

**Who saw it** (`engine/season/epistemic.py`):

- `::observers_for` (`:797`): "Who witnesses this Event ... as `(person, channel)` pairs, ONE channel per
  person", the channel "the one that ADMITTED the person, and where several do, the STRONGEST".
- The precedence and each channel's claim source (`rosters.yaml:399`
  `values: [co_located, witness_key, document_key, reach, post_remit]`; `:401` `co_located:   firsthand`).
- `::_ch_co_located` (`:413`) reads `world_q.event_place`, which for an act-caused Event is "`place_of` of
  the causing act's actor" (`queries/world_q.py:1506`).
- `::_ch_reach` (`:613`) and the reach table: `rosters.yaml:432` `from_stratum: {binding_decision: realm}`;
  `determine` is `stratum:     "binding_decision"` (`verb_table.yaml:447`). **So under the shipped
  `fan_out_mode="all_five"` (`fixtures.py:419`) every resident of the realm is admitted to a
  determination's Event** — by `reach`, a `told_by` channel, not by presence.

**The precedent for an act's write gated by who saw it** (`engine/season/loop/resolve.py`):

- `::_scar_witnesses` (`:997`), called in `::_fold` — "ONE act through the table: the SAME code for every
  act and every caller" (`:656`) — at `:920-921` `if changed:` / `_scar_witnesses(w, token, a, out, self._scar_tally)`,
  after the act's Events are formed. Its docstring: "WHO saw it is not private to WITNESS:
  `epistemic.observers_for` is the one owner of perception and is called here exactly as WITNESS calls it
  (`fan_out_mode`, everyone alive)", and "⚠ WHY HERE AND NOT AT WITNESS. L4 constrains WHO writes a
  `social: true` row -- only an act". The observer set is a local (`seen = {pid for e in events ...}`,
  `:1076`), never stored.
- `_contest` is shared by RESOLVE and ENCOUNTER (`:1437-1439`: "RESOLVE and `loop/encounter.py` share the ONE body"), so the
  deferred verdict (`determine`'s prize `a verdict`, folded at ENCOUNTER) reaches `_fold` and this call
  site.

**A-81 as the tree already reads it.** The ruling text is not in the tree; its reading is, on three rows'
notes: `verb_table.yaml:102` "B07.01 (18-A item 4; A-81): ... its durable write is the Event and the
claims WITNESS deposits of it"; `:327` (`confer`, B21.14) and `:569` (`establish`, B21.09): "It writes
nothing; WITNESS deposits it as any Event". This file follows that reading and does not re-decide it.

---

## 1. The value a failure seen by nobody writes

**Decided.** The "actor's own stance" is read as **`(Person, pursuits)`**, the actor's own interior the
tree already moves by consequence, and **`Person.stance` gets no Failure writer**. The value is the
existing consequence rule at the Failure band, through its one owner:
`consequence_pursuits(actor, verb, "Failure", pursuit_shift)`, i.e. each held pursuit moves by
`pursuit_shift × DEGREE_STEP["Failure"] × pursuit_lean(verb, e)` = `-0.1 × lean` at the shipped setting.
It is written at **every** failure, seen or unseen; "and stops" means only that an unseen failure fires
nothing further (point 2).

**Per row, applying that one rule:**

| row | the actor's own write at `Failure` | why |
|---|---|---|
| `determine` | **BUILD H-221's Failure arm**: `Person.pursuits` check-only beside `Record.stages` on the `Failure` band (`verb_table.yaml:496`), and `pursuit.moved` added to `:505`, earned only by the judge's own receipt when a pursuit moved (the moving bands' exact shape). Not on `_voided`. | the rule's own row; only the band was missing |
| `argue` | **nothing to build**: B27.07 already moves the arguer (`argued_pursuits`, `argue_backstep`) | the argument rule, not the consequence rule, is this row's (`verb_table.yaml:142`'s note) |
| `speak` | **none under H-219**: its Failure write stays the `excluded` stage on the speaker's own cited items (B24.25), else the Event and its deposits | see the rejected alternative below |
| `tell` | **none**: no write at any band | T4 (`ED-IN-0282`), `verb_table.yaml:2226` "There is NO `Person.stance` WRITE"; any write breaks `claim_subjects`' landing (the position-10 measurement in H-62's row, `hole_register.yaml:716`) |

**By the ladder (CLAUDE.md §0):**

- **Step 1, superseded — for H-221's stop of the Failure arm.** H-221's `cite:` (`hole_register.yaml:4774`)
  stopped the arm for three reasons, each "a consequence of a Failure writing a change": (1) "the failed
  hearing's Event a change, so `epistemic.claim_subjects`' empty-changes rule stops landing its claim on
  the PARTY"; (2) "`_scar_witnesses` runs on an act that did nothing"; (3) "for a judge holding no
  leaning pursuit the only subject would not move, so `NoOpReceipt` turns `matter.undetermined` into
  `determine.refused`". **B27.01 dissolved all three**: since B27.01 a
  receipted Failure already writes `Record.stages` (the `failed` stage), so (1) the Failure Event already
  carries a change, and the pursuit receipt earns `pursuit.moved` alone and rides only that kind's Event
  (`resolve.py`'s per-kind `riding` list), leaving `matter.undetermined`'s Event as it is; (2) `changed`
  is already non-empty at every receipted Failure, so `_scar_witnesses` already runs there; (3) the stage
  receipt keeps the act from being a no-op, so a judge with no leaning pursuit still fails, and the
  pursuit subject is added only when `consequence_pursuits` returns a map (the moving bands' rule).
  Where `_failed` declines (`NO_CHANGE`: two rows for one matter, or no case file), nothing changes from
  today. **This is the build's first falsifiable claim; see the falsifier.**
- **Step 4, precedent — for reading "stance" as pursuits.** The tree has twice written an actor's own
  interior as a consequence of his own contested act, both times as `Person.pursuits`: `determine`'s
  moving bands (v9 SC-02 `22b` step 24, `verb_table.yaml:498`) and `argue`'s Failure (B27.07). H-63
  (`hole_register.yaml:729`) records that a `Person.stance` row "names no VALUE -- no referent, sign or
  weight", and T4 refused a stance write on `tell`. `ED-IN-0261` item 1 renamed the plan's `convictions`
  to `(Person, pursuits)` (H-221's `hole:`). Inventing a stance referent would coin what H-63 says nobody
  has named.

**Rejected: the consequence rule on `speak` at `Failure`.** The rule, applied, would move a failed
speaker (lean -0.4 on `grandiose_humble`). Not proposed here because `speak`'s three other bands do not
apply it, so a Failure-only write would give one row two ladders for one quantity (§0.06 S, *calculations
consistent in methodology*), and H-221's sweep (`[0, 0.1, 0.25]`) never measured a second verb on
`pursuit_shift`; it would also make `speak` a third emitter of `pursuit.moved`, widening the reach leak
`rosters.yaml:418-420` already names ("`pursuit.moved` is a `determine` kind ... realm hearsay ... open
under H-333"). Whether `speak` gets the consequence rule at all four bands is a separate question this
item does not open.

**Falsifier (1).** On a hand-built world where a `determine` reaches `Failure` with a judge holding a
pursuit that leans on `hierarchical_equal` or `partisan_equitable`: (a) the judge's pursuits after the
fold differ from before by exactly `consequence_pursuits(judge, "determine", "Failure", 0.1)`, and equally
whether 0 or many others were present; (b) the `matter.undetermined` Event's `changes` are byte-identical
to the same run with `pursuit_shift = 0` (H-221's reason 1 dissolved), and the act is not refused for a
judge holding no leaning pursuit (reason 3 dissolved). Either half red means B27.01 did not dissolve the
stop and the arm is not built.

**Control (1).** `pursuit_shift = 0` (H-221's own control): no pursuit moves at any band, and the realm
content hash at seeds 0 to 2, one and two seasons, equals the parent commit's at the same setting.

---

## 2. Per row, the terminal write a failure seen by enough others fires — STOPPED (ID-13)

**STOPPED under ID-13 (a fact nothing reads); point 1 (H-221's Failure arm) is the buildable part of this item, and this point is
kept below as the stopped design, not built.** The terminal dismissal binds only where a row authors `ballots` ≥ 2 (this section's own
`determine` row, below: *"at `ballots` 1 (every shipped row) the first failure already dismisses, so the terminal adds nothing there"*).
No seeded row authors `ballots` (`engine/season/arrangements.yaml:66-69` names the key and no row sets it), the floor of point 3 ships
at `None`, and `determine` executes 0 times in computed play (the aperture reading in `v12_B27_person_predicate_writer.md` § (4):
`determine` 8 attempted / 0 executed at seeds 0 to 2 on `0370ba3cc`, not re-read here `[ASSUMPTION: that reading holds on this tree]`),
so a build would add a step, a setting and a NUMBER row that nothing reaches. **Its trigger:** a seeded arrangement row authors
`ballots` ≥ 2; then this point is buildable as written below, with its gate (§ 4 items 1, 3 and 4) and its mover (§ 5).

**Decided (as the stopped design): a terminal write is the write the row otherwise reaches only at its own limit; seen by enough
others, a failure reaches it at once.** One row in scope has a limit.

| row | terminal write | reading |
|---|---|---|
| **`determine`** | **the dismissal**: the `dismissed` stage on the case file and the docket item written back to `matter: None` (`_failed`'s own `:837`, `:840-844`), earning `matter.dismissed` | B27.01's limit is the file's `ballots`-th failure. A failure seen by enough others dismisses even when the file has failed fewer times. At `ballots` 1 (every shipped row) the first failure already dismisses, so the terminal adds nothing there; it binds only on a row that authors `ballots` ≥ 2. |
| `speak` | **none** | no limit: a speech disposes of nothing (`contests: "a matter"`, the matter is disposed of by `determine`); its Failure cost is the `excluded` stage, already observer-independent |
| `tell` | **none** | no limit and no write (T4); the observer set already grades a lost telling by WHO deposits `news.untold`, the only severity the row has |
| `argue` | **none** | no limit; B27.07's backstep is the whole Failure write |

**Against B27.01 and B27.02 (the item's instruction for `determine`).** B27.01 supplies both stages and
the one place the limit is decided (`:835`); the terminal adds one disjunct to that decision and reuses
its dismissal half unchanged. B27.02 cannot carry it and is not asked to: a band-mapped `disposes:` may
name only `DISPOSING_BANDS`, which Failure is not in, and a Failure that opened an edge would convict
(the `_eff_determine` trap H-162 (c) records, `hole_register.yaml:3755`). ARC-21's "a failed formal
challenge … must weaken the challenging institution" is met as far as this item reaches: the challenge
seen to fail is dismissed and cannot be re-heard on the remaining ballots. What a dismissal costs the
bench itself is point 1's consequence; nothing further is added.

**Where it runs, by the ladder.** Step 4, precedent: `_scar_witnesses`, an act's write at the fold,
gated by `observers_for` asked of the act's formed Events, called at `resolve.py:920-921`. The build:

- factors `_failed`'s dismissal half (the `dismissed` stage and the docket write, `:837`, `:840-844`) into one
  function, so the dismissal has one owner and two callers;
- adds one step in `_fold` beside `_scar_witnesses`: at a `Failure` band of a row that has a terminal,
  when the floor (point 3) is set, the act's receipt did not already dismiss and the seen count (point
  3) meets the floor, it performs that dismissal through the gate with the act's token. Which rows have a
  terminal is one map beside the effects (`determine` → the dismissal), the `EFFECTS` registry's shape
  (H-63's `default:` "one effect per verb, registered in `EFFECTS`").

**Three departures, named at the site:**

1. **RESOLVE/ENCOUNTER, not WITNESS** (the register's `owner:` says WITNESS). WITNESS writes claims only;
   the dismissal is a `Record` and `DocketItem` write, which only an act makes. `_scar_witnesses`' own
   docstring argues the same move for the same reason.
2. **A seen dismissal is a second Event.** B27.01's "one determination is one Event" holds for the
   band's own receipt; the terminal is a second write with its own receipt, as `scar.taken` is (B09.11).
   The observer set is a property of a formed Event (`observers_for` takes one), and reading it before the
   Event exists would re-derive perception outside its owner. Consequence, stated: turmoil reads both
   kinds (`rosters.yaml:6142-6143`, `sign: +1, weight: 1` each), so a seen dismissal counts two where an
   unseen one counts one. That is the severity the rule asks for, not a leak.
3. **The presence read can differ from WITNESS's**, as `_scar_witnesses` declares ("a later act can move
   someone"): the count is who stood at the actor's place when this act was folded.

**No stored count.** The count is a local of the fold step, computed and compared once, as `seen` is in
`_scar_witnesses` (`:1076`). No field, no cache key, no Event carries it.

**Falsifier (2).** On a hand-built world with a planted arrangement row authoring `ballots: 3` and the
floor set to `k`: a `determine` at `Failure` with `k` others present at the judge's place leaves the
case file with a `failed` and a `dismissed` stage, the docket item at `matter: None`, and one
`matter.dismissed` in the log; the same act with `k - 1` others present leaves a `failed` stage only, the
matter docketed, and no `matter.dismissed`. Also: the step adds a field to any carrier or a key to any
cache (the ID-13 falsifier the item names), or a `speak`, `tell` or `argue` failure, however seen,
writes anything it does not write today.

**Control (2).** The floor unset (point 3): the step never runs and the two runs above differ only in
the persons placed (their own presence edges); the case file, the docket and the log's determine kinds
are identical.

---

## 3. The floor, as a setting with a control

**Decided.** One `Fixtures` setting, `failure_seen_floor` `[ASSUMPTION: the name — basis: none in the
tree; the item names no key]`, read only by the step in point 2, with a NUMBER row in
`engine/season/hole_register.yaml` (the build's slot; this design allocates no id) and a
`[JUSTIFIED: ...]` tag, as `standing_band_floors` (`fixtures.py:531`, `H-223`) and `scar_season_cap`
(`fixtures.py:1579`, `H-465`, "swept None (control, SHIPPED)") are.

- **Shipped: `None`, the control.** No failure is terminal by its observers; B27.01's `ballots` alone
  dismisses. `scar_season_cap`'s precedent for a `None` control.
- **Sweep: `None` / 2 / 6** `[ASSUMPTION: the two points — basis: 19_PLAN step 21's artifact, "the same
  failure in a two-attendee closed room and a twelve-attendee open one writes the costly consequence in
  both and the terminal one only in the second" (`proposals/2026-09-05-proceedings-subsystem/19_PLAN.md:594-595`);
  minus the actor those rooms hold 1 and 11 others, and 2 and 6 sit between them; no source states a
  figure]`.
- **Refused at load: 0 or below, or not a whole number.** A floor of 0 makes an unseen failure terminal,
  which is the plan's own falsifier, `19_PLAN.md:597`: "A discovered lie in an empty room fires the
  terminal write."

**What is counted** `[ASSUMPTION; medium; Jordan to correct; revert: every admitted observer]`: the
persons `observers_for(w, e, fan_out_mode, everyone)` credits to the precedence head,
`WITNESS_CHANNELS[0]` (`co_located`, claim source `firsthand`), over the act's own Failure Event, **minus
the actor**. Read by roster position, not by the literal, as `observers_for`'s own docstring requires
("naming a `claim_sources` member in this function's own body is the hardcoding this repo's rule already
forbids"). Because the head channel is first in the precedence, a person present is always credited to
it, so the count does not under-report (the under-report `observers_for` warns of is for the channels
below the head). **Why not every admitted observer (ladder step 5, the architecture):** `determine` is a
`binding_decision` row and `reach` admits the whole realm to its kinds (`rosters.yaml:432`), so under the
shipped `all_five` the full count is the realm's population for every determination, and a floor over a
near-constant is crossed always or never: H-222's stop, "A band over a constant cannot be crossed"
(`hole_register.yaml:4787`). Hearing of a dismissal is not seeing it; the item's title is "who saw it". Under
`fan_out_mode="total"` (H-33's control) every person is credited to the head, so every failure in a
realm with more than `floor` others is terminal; that is the control's own maximal reading, stated.

**Known limit.** The "room" is `world_q.event_place`'s place, the actor's settlement. A bench that sits
"closed to watchers" (`arbitration`, `verb_table.yaml:455`'s note) does not narrow presence today, so the
closed and open rooms of the plan's artifact differ in this build only by who is placed there. Narrowing
presence by an arrangement row is not proposed.

**Falsifier (3).** `failure_seen_floor = 0` is admitted at load; or, at any floor, a `determine` failure
with no other person at the judge's place fires the dismissal before its `ballots`-th failure.

**Control (3).** `failure_seen_floor = None`: the realm content hash at seeds 0 to 2, one and two
seasons, equals the same reading on the build's parent commit at the same `pursuit_shift` (so the
reading separates point 2 from point 1's mover).

---

## 4. The gate

**Copied from E7** (`proposals/2026-11-12-subsystem-audit-suite/master/eval/E7.md:211`): "two runs
differing only in the observer set produce different terminal writes".

**As the build's test** (season-loop lane, game-state; names `[ASSUMPTION; the build creates them]`), in
one new file beside `engine/season/tests/test_proceedings_residue.py`, through the real fold (`_fold`,
reached by `_contest` at ENCOUNTER), each read red first and asserting it asserted (`assert checked >= 1`):

1. `test_a_failure_seen_by_enough_others_is_dismissed_at_once`: the pair of runs in falsifier (2), the
   band held at `Failure`, the floor 2, a planted row with `ballots: 3`; run A places one other person at
   the judge's place, run B two. A: one `failed` stage, matter docketed, `matter.undetermined` only. B:
   `failed` and `dismissed` stages, matter `None`, `matter.dismissed` logged. Different terminal writes.
2. `test_a_failure_moves_the_judge_alike_whoever_saw_it`: in both runs the judge's pursuits equal
   `consequence_pursuits(judge, "determine", "Failure", 0.1)`; at `pursuit_shift = 0` neither moves, and
   the `matter.undetermined` Event's `changes` are equal across the two settings (falsifier (1)).
3. `test_an_empty_room_fires_no_terminal`: the floor 1, nobody but the judge present: no `dismissed`
   stage before the `ballots`-th failure (the plan's falsifier, `19_PLAN.md:597`).
4. Control: the floor `None`, runs A and B: case file, docket and the log's determine kinds identical.

**Realm reading (not a gate on behaviour, a mover declaration):**
`PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`, the `determine` line and the
count of `matter.undetermined`/`matter.dismissed`, before and after, quoted. Point 2 moves no realm hash
while no seeded row authors `ballots` ≥ 2 and the floor ships `None`; point 1 moves the hash wherever a
computed `determine` reaches `Failure` before a judge holding a leaning pursuit, a count of 0 stated, not
hidden.

**Falsifier (4).** The test pair passes with the step removed (the runs did not differ by the observer
set), or the two runs differ in anything but the dismissal and the placed persons.

**Control (4).** Item 4 above, and control (3)'s realm hash.

---

## 5. What this design does not do, and what is left for a ruling

- It adds no carrier, no stored count, and no write to `speak`, `tell` or `argue`. It does not re-author
  any arrangement row's `ballots` (content, not mechanism). It does not narrow presence for a closed bench.
- **The item's falsifier, checked against this design:** "a design that adds a stored observer count"
  — it does not (point 2, *No stored count*); "or a failure band that writes nothing (A-81)" — it adds no
  band. The two Failure bands that write no typed field (`tell`, and a `speak` that cites nothing) are as
  shipped, and A-81 is read for them as B07.01, B21.09 and B21.14 read it (§0).
- **`needs_jordan`: none survives the ladder.** Point 1's reading of "stance" is answered by precedent
  (step 4) and H-221's stop by B27.01 (step 1); point 2's site by precedent (step 4); point 3's count by
  the architecture (step 5), flagged `[ASSUMPTION; medium; Jordan to correct]` with a revert; the floor's
  figures are a swept setting with a control, not a ruling.
- **H-219's row** is closed by the build, not by this file: its `cite:` then names the build's test and
  this file; H-221's Failure arm closes with point 1.

**Hash movers:** none here (a design file). The buildable build declares one: point 1 (where a computed
`determine` fails before a leaning judge, at `pursuit_shift` > 0). Point 2 is STOPPED and builds nothing; were its trigger met, it would
move none in the realm at the shipped `None` floor and `ballots` 1.
