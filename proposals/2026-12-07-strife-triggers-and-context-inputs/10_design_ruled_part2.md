# Era, regime and strife: the ruled design, part 2 (sections 8 to 12: the account, bypasses, the sequence, conformance, the ruling ledger; 13 head)

## Status: RATIFIED by the merge of PR #668 (ED-1094; Jordan, 2026-12-14: "ratify the design and merge entirety"); design only, resolves nothing at runtime (CLAUDE.md §0.05). Rulings R-1 to R-27 and R-15b were made on Jordan's delegation and stay his to overrule; the three calls held back at landing were ruled at ED-WR-0025. Ledger rows: ED-WR-0024, ED-WR-0025, ED-IN-0408.
## Lane: WR (Batch B51); the Layer-1 exception (R-15) is IN's (ED-IN-0408). Sequential parts, in reading order: `10_design_ruled_part1.md` to `_part4.md`. The plan text is `workplans/valoria_master_workplan_v14_part4.md`; the head and Jordan's rulings J-1 to J-6 are `00_head.md`.
## Evidence note: the measurements cited as `fable_work`, `opus_plan_work`, `parity_work` and `bias_work` were run in a session scratchpad and are not kept (CLAUDE.md §0.1 pt 3: the record is the number and the command in the text). Read counts as of the tree at `4091a14`, four seasons, seeds 0 and 1 unless stated.

---

## 8. One account of how it works together

**Season order (`loop/driver.py:324-406`) and where each resolution sits.**

| step | what the assemblage does there | reads | writes |
|---|---|---|---|
| CALENDAR, MATTER | nothing new. No clock is wound by the season; T-c holds | — | — |
| DELIBERATE, at the barrier | `questions_for` (world side) builds each person's question: `aggrieved_at` over **his own** ledger and tenures (R-1); `constitution_in_force` once, onto his `View` (R-6); `believed_bands` (R-9, existing); `flow_stakes` (existing). `decision/` receives a `Question` and a `View` and no `World` | the person's ledger; `w.tenures`, `w.offices`; the log for a vacancy | nothing |
| RESOLVE | the fold: the `lawful` backstop refuses and emits `<verb>.unlawful`; an answer on `Aggrieved` cites its Event (R-10); the answers emit `compliance.withheld`, `plot.laid`, `petition.filed`, `riot.made`; the court wrapper reads `constitution_in_force` and, at Stage 4, the era's conditions | world, resolver side | Events, through the one gate, with the verb's existing token |
| WITNESS | unchanged: `co_located`, `reach` (`from_unrest: settlement`) and the rest deposit claims. This is the only way one person's grievance reaches another | Events | claims |
| CENSUS, endings read | the strand and era readings (B38.57, .64; B51.05's lapse, read at the present) | the log | nothing |
| tick | nothing: fading is a function of the tick (`present_confidence`), not a write | — | — |

**Currency.** Event is the only thing that passes between persons, and only through WITNESS as a Claim. Tenure carries the structural facts the world may count (`hold`, `commit`, `contain`). **No position adds a state field, a write-matrix row, a token or a store**: the constitution, the grievance, the era and the strand are all Queries. New Event kinds: `<verb>.unlawful` on the rows a constitution can name, through `emits_on_refusal` (so `EVENT_KINDS` derives them), and `riot.made`, B38.84's. New roster members: `referent_classes: Aggrieved`; `occasion_answers` rows for it; `standing_occasion_opened_by.Aggrieved`; one `opens` member and one `turmoil` feeder; one condition-to-row map in `arrangements.yaml`. New dials: `aggrieved_threshold`, `grievance_fades`, `court_reads_strife`.

**Owners.**

| quantity | owner | readers | writers | currency |
|---|---|---|---|---|
| how a claim fades | `state/ledgers.py::present_confidence` | its listed readers, plus `_deed_grievance` and `belief_contradicts` (R-4) | none (a function) | Claim |
| what a person holds against another | `person_q.grievance_against` (`_deed_grievance`) | `options.py` (the betrayal decline); `world_q.aggrieved_at` (R-1). Hazard for B51.08: every caller of `_deed_grievance` moves with `grievance_fades`; list them by `ast` at the item's open | none | Claim |
| the threshold | `data/fixtures.py`: `aggrieved_threshold`; `betrayal_band` for one's own side | `aggrieved_at` | — | a dial, with a NUMBER row in `hole_register.yaml` |
| who is believed to hold a seat | `person_q.holders_named`; `believed_holder` (B38.04) | `plot_targets`, `aggrieved_at`, `era_known` | WITNESS | Claim |
| the constitution in force | `world_q.constitution_in_force` (R-5) | `questions_for` (the View slot); `seam/wrappers/sigma.py` | none | Tenure (the head seat's `hold`), the log for a vacancy |
| what a constitution forbids | `arrangements.yaml: context.constitutions.<row>.unlawful` | `_lawful`; the formation decline | — | registry |
| the camp test | `world_q.commensurate`; `accord` behind `credit_form` (B38.22) | `_credit` at WITNESS | none | Person convictions |
| the era | `world_q._eras`, `era_turns` (B38.57) | harness; `sigma.py` at Stage 4 (conditions only); `era_known` person side | none | Event |
| how troubled, as a person believes it | `tables.clocks.turmoil` with `person_q.believed_clock` | `believed_bands`, `choose` | none | Claim |
| a strand and its state | `world_q.flows_in`, `strand_state` (B38.64, B51.05) | `flows_known`, `flow_stakes`, the era's `troubled` | none | Event |
| which kinds are strife | `rosters.yaml: strife_kinds` | both readings | — | registry |
| a plot | the Proposition `plot:<seat>` and its commit edges (`gate.is_plot`) | `plot_held`, `plot_targets` | `conspire`'s fold | Proposition, Tenure |

**Collisions checked.** "Trouble" has two readers and they are two quantities: the era's conditions say which trouble stands (world reading), the `turmoil` bands say how bad a person believes it (R-9); neither is a second ladder for the other. Grievance and `legitimacy` both read a holder's deeds from the same ledger: grievance scores wrongs done to the reader, legitimacy scores the holder's deeds at large, and they answer different occasions (`Aggrieved`, `Target`); I did not measure `legitimacy` (R-3). `conspire` is answered on both classes; it forms once per referent, by the class the row names.

**Cost per lap.** At control, zero (`aggrieved_threshold is None` returns before any read). With the dial on: one pass of the person's ledger for `holders_named`, then one `grievance_against` per named holder whose seat reaches his home; audit 2's histogram puts the holders over a settlement at 4 to 14, so at most 86 × 14 calls per barrier, each one ledger pass. I did not time it; my `griev.py` made the same calls once per season without a visible change in run time. `constitution_in_force` is one read per barrier (a barrier cache is allowed, T-a).

**Hash.** The hashed state is persons, rungs, offices, sites, records, propositions, dates, docket, tenures and the log (`state/world.py:1913-1918`, audit 2). No position adds to it. Every position is EQUAL at control, where control means the **shipped** values, including the ones that are not zero (`refusal_memory` 0.5, `regime_gain` 0.5, `stamp_flow_stakes` True, `standing_occasion_cause` True, `betrayal_band` 2.0). Each mover has its own switch and is flipped alone in B98. `Scene.decided` stays outside the log (accepted: the record's "why" is `causes[]`).

---

## 9. Bypasses

**REVISED (remedy round): one Layer-1 exception is adopted, R-15 (13.1), under Jordan's authorization of 2026-12-09; its hunk, guards and tests are there, and `architecture/` needs that one edit. The table below is the first round's; its first row's decision is superseded by R-15.**

| the law | who proposed a bypass | why it was said to block the goal | the hunk | what the law protects, and what guards it now | cheapest alternative | decision |
|---|---|---|---|---|---|---|
| `holonic` §22.4 clause 2; §20; `04` §B.2 ("the ledger is never read by ANOTHER person") | audit 1, as the narrowest form: *"a resolver-side Query may count persons (by `weight`) whose OWN person-side reading (a `person_q` function taking the holder as asker, no World) meets a threshold, over the containment subtree, at a barrier, never summing the readings themselves"* | J-4 read as a count across persons of a state held in their ledgers | the quoted sentence, appended to §22.4 clause 2, with matching exceptions at §20 and `04` §B.2 | that what one person privately holds never changes what another is offered ("There is no ambient anger", `09` §2). Guarded by signature: ledger readers take the asker's own ledger (`04` §B.2 grades it STRUCTURAL) | R-1 and R-2: the threshold is read inside the holder, and tellings carry it between holders | **Rejected.** It would knowingly fail the §B.2 signature rule; I did not locate a test that would go red, which is itself a reason not to open the exception |
| ED-IN-0352 (3), a ruling in the ledger, not Layer 1: no flow reading touches an obstacle, pool or draw | the plan (B51.06, BLOCKED) | J-3 names the court | none to Layer 1; one ledger row recording J-3 as the exception the ruling reserves | that a reading of the log does not move a proceeding's difficulty. Guarded now by one switch at control and one map with one reader | leave `STRIFE` constant, which fails J-3's words | **Adopted as a supersession (R-8)**, not a bypass |
| ED-IN-0322's reading that grievance uses the stored confidence | this report (R-4) | strife cannot end while grievance cannot fall (measured) | none to Layer 1; `_deed_grievance`'s docstring and one ledger row | that corroboration firms a deed permanently. Guarded now by `grievance_fades=False` at control | read `legitimacy`'s window instead, which is a second ladder for fading | **Adopted (R-4)** |

**Overwrites ratified or ruled text** (one line each):
- ED-IN-0352 (3): the court is excepted, by J-3 (R-8).
- ED-IN-0322: grievance may read present confidence, behind a switch (R-4).
- J-4, as the 2026-12-07 proposal read it (a per-rung aggregate across persons): narrowed to an aggregate inside the holder (R-2). The proposal is PROPOSED, but J-4 is Jordan's, so it is listed.
- v14 part 4, Batch B51: positions .02, .04, .06, .07 rewritten; .08 added; §16.12's "Layer 1. None is proposed" stays true.
- B38.51's design file gains one line (the opener and the feeder for `riot.made`).
- Nothing in `architecture/`, nothing in P-01..P-15.

---

## 10. The sequence, in the plan's form (not written into `workplans/`)

Lane order is unchanged: **B49 → … → B38 → B51 → B39**, B40 before B39; B32 before B51 on `seam/wrappers/sigma.py` (hot file); B11F2 reaches B51 through B38's gate. One dependency inside B38's gate is named because B51.04 fails silently without it: **B38.04 → B51.04** (a commoner must believe who holds the seat over him, or `aggrieved_at` is empty).

| position | title | source | kind | hash | depends on | ruled first |
|---|---|---|---|---|---|---|
| B51.51 | what he believes the odds to be | J-3 | DESIGN-FIRST | EQUAL | B38 | kept |
| B51.52 | as written (not re-read in this pass) | — | DESIGN-FIRST | EQUAL | — | kept |
| B51.01 | the constitution in force, one reader; the two key renames | J-1; R-5, R-7 | BUILD | EQUAL | B38.57; B32 | R-5, R-7 |
| B51.02 | an unlawful act is not offered, and is refused if formed | J-1, J-5; R-6 | BUILD | EQUAL | B51.01 | R-6 |
| B51.08 | grievance fades through the owner of fading | R-4 | BUILD | EQUAL (`grievance_fades` False) | — | R-4 |
| B51.04 | a person's own grievance is the trigger | J-4, J-5; R-1, R-2, R-3, R-10 | BUILD | EQUAL (`aggrieved_threshold` None) | B51.08; B38.04; B38.84 for the `riot` row; B49 for the mover | R-1, R-2, R-3 |
| B51.05 | a strand lapses | J-2 | BUILD | EQUAL (`strand_lapse` None) | B51.04; B38.64 | kept |
| B51.06 | the court reads the era's conditions | J-3; R-8 | BUILD (was BLOCKED) | EQUAL (`court_reads_strife` False) | B51.01; B38.59 | R-8 |
| B51.07 | the dose of each channel | J-3 | READING | — | all above | rewritten to the five dials |
| B51.99 | close | — | — | — | — | kept |

**Dropped from B51:** the held clock, its trigger row and `verbs:`, the Rung stamp, the `mandatory` mark on the trigger. The batch's UNDECIDED list is re-read at its open against R-1 to R-13; I did not re-read the seven items in this pass, and those about the clock, the mark and the court are closed by R-1, R-2 and R-8.
**Added to B98:** the five flips of Stage 6, in that order, one at a time. **Outside B51:** R-12, in the lane that owns `decision/options.py`.

Per position, the lines the plan's form asks for that are not already in §7:

- **B51.01** · WHERE: `queries/world_q.py` (new `constitution_in_force`), `seam/wrappers/sigma.py` (the constant goes; `ERA` to `AGE`), `arrangements.yaml` (two keys). TESTS: game-state, lane `season_loop`: a planted Church holder of the head seat reads `theocracy`; a vacancy reads the last holder's; rename falsifier. STOPS IF: two rows share a top authority. LAYER: Lens A, the value is derived from registries the loop opens; Lens B, `04` §A.2's `seam/` and `queries/` rows, both halves, columns `may read` and `token` read; engine names no subsystem by import (unchanged). COST and TIER: edit; `sonnet`, `high`.
- **B51.02** · WHERE: `state/carriers.py::View` (one slot), `queries/world_q.py::questions_for`, `decision/options.py` (person-side eligibility), `verb_table.yaml` (`emits_on_refusal`). TESTS: not offered under a planted constitution; refused at the fold with the decline stubbed; equal at the shipped realm. STOPS IF: a constitution's `unlawful` names something that is not a rite, an arrangement row or a verb row. LAYER: AX-2 by path (`decision/` imports no `World`; the existing scan in `engine/season/tests/test_season_shape.py`); AX-7 scope clause. COST and TIER: edit; `sonnet`, `high`.
- **B51.08** · WHERE: `queries/person_q.py::_deed_grievance`, `::belief_contradicts`; `data/fixtures.py`. TESTS: F10's; a claim at present confidence 0 contradicts nothing. HAZARD: callers of `_deed_grievance` (list by `ast`). LAYER: one owner (§8). COST and TIER: edit; `sonnet`, `high`.
- **B51.04** · WHERE: `queries/world_q.py` (`aggrieved_at`; one splice term; the line at `:6544` deleted), `data/verbs.py` (the class), `rosters.yaml` (`referent_classes`, `occasion_answers`, `standing_occasion_opened_by`), `data/fixtures.py`, `hole_register.yaml` (one NUMBER row). TESTS: Stage 2's five falsifiers; `assert checked >= N` on each loop. CHECK AT OPEN: at four seasons, seeds 0 and 1, with B38.04 landed, count persons with a non-empty `aggrieved_at` at threshold 1.0; my world-side measure is 8 and 9; **STOPS IF 0**. LAYER: D-6 (own-ledger producer, rostered); D-8 (sign only); `04` §B.2 by signature (`aggrieved_at` passes `p` and reads `p.ledger` only); §22.4: no cross-holder sum exists to check. COST and TIER: edit and a deletion; `opus`, `high`.
- **B51.06** · WHERE: `seam/wrappers/sigma.py`, `arrangements.yaml` (the map), `data/fixtures.py`. TESTS: F17's. STOPS IF: B38.59's condition names differ from the map's keys. LAYER: the wrapper reads a world Query (resolver side). COST and TIER: edit; `sonnet`, `high`.

---

## 11. Conformance checklist for the builders

Per unit (`layer-conformance`, THE CONTROL):
```
python3 -m engine.season.harness.headless --case NPC-088 --seasons 2 --seed 0
python3 -m engine.season.harness.report && python3 -m engine.season.harness.delta HEAD
python3 tools/valoria_local.py
GITHUB_EVENT_NAME=pull_request GITHUB_BASE_REF=main python3 tools/ci_sim_fabrication_check.py   # B51.01's renames; every new dial
python3 -m pytest <the one file covering the unit> -q
```
At the batch close, once: `python tools/tests_for_diff.py` for the lanes; `layer-conformance` Lens B over the batch's diff, reading `04` §A.2's `queries/`, `decision/` and `seam/` rows (both halves), §B.2, §C.11 and PART D at the row, and `holonic` §22.4.

Checks that must stay green and that these positions touch: `tests/test_strife_kinds.py` (a kind in exactly one list; the `concludes` derivation); the import-time checks `_check_strife_kinds`, `check_strife_openers`, `_check_standing_occasion_opened_by`, and the `occasion_answers` and `referent_classes` loaders' refusals; `test_season_shape.py`'s by-path AX-2 scan (plant a `World` import under `decision/` in a new file and see it go red before relying on it); the test-lane ratchet.

Assertions the builder makes and shows: no diff adds a `World.write` call or a `write_matrix.yaml` row (`git diff | rg 'World.write|write\('`); no diff adds a field to a hashed carrier; no value appears in prose only (each dial is in `data/fixtures.py` with its `hole_register.yaml` row). No new guard is proposed: every check above exists, and the two new behaviours (the decline, the occasion) are pinned by tests of behaviour, which are mechanisms, not guards.

---

## 12. The ruling ledger (revised state of every ruling: 13.12)

Ordered by the number of later rulings and stages that depend on each.

| R | ruling, in one line | depends on it | overrulable by |
|---|---|---|---|
| R-1 | The trigger is each holder's own grievance, read person-side, stamping the one he is aggrieved against; the Rung stamp, the held clock and the trigger's `mandatory` mark are dropped | R-2, R-3, R-4, R-10; Stages 2, 3 | removing one splice term |
| R-5 | The constitution in force is a Query: the row whose top authority is that of the realm head seat holder's faction | R-6, R-8, R-11; Stages 1, 4, 5 | one function |
| R-2 | No cross-holder aggregate is built; the cohort and the tellings carry it; `09` §2's Query is the only lawful form if one is wanted; audit 1's hunk is rejected | R-3; §9 | building `standing_against` (draft band: 3 persons and one third) |
| R-4 | Grievance fades through `present_confidence`, behind `grievance_fades` | Stage 2's mover; Stage 5 | the switch |
| R-3 | The threshold reads `.deeds`; draft 1.0; `betrayal_band` for one's own side | Stage 2's mover | one number |
| R-6 | An unlawful act is declined at formation and refused at the fold | Stage 1 | dropping the View slot |
| R-8 | The court reads the era's conditions; J-3 is the exception ED-IN-0352 (3) reserves | Stage 4 | the switch |
| R-11 | `era_mandatory_vacancy` goes on at Stage 5 | Stage 1 becoming visible | the dial |
| R-9 | Era and strife reach the draw through the `turmoil` believed bands only; channel 6 stays design-first | Stage 4 | nothing was built |
| R-10 | An answer on the grievance occasion cites the latest deed Event about its referent, by the existing roster | Stage 2 | one roster member |
| R-7 | `context.regimes` to `context.constitutions`; `context.eras` to `context.ages`; the constant stays `plain` | Stage 1 | a rename |
| R-12 | At the lowest body band a person is not offered a contest he would start | Stage 5 | the switch |
| R-13 | A member's deed does not move his faction's standing except through regard and edges | — | a term in `standing` |
| R-14 | Strand lapse stays as B51.05 writes it | Stage 5 | — |

**Overwrites ratified or ruled text (revised list, with the Layer-1 exception: 13.12):** ED-IN-0352 (3) (R-8); ED-IN-0322 (R-4); J-4 as the proposal read it (R-2); Batch B51's positions .02, .04, .06, .07 and new .08; one line in B38.51's design. Nothing in `architecture/`.

**If Jordan does nothing:** B51 lands as written, and he loses control of what J-4 means, because the plan's version (a sum across persons that Layer 1 forbids, stamped as a journey on everyone under a rung) would be built in place of a threshold anyone holds.

---

## 13. Remedies (the remedy round; RULED-BY-FABLE on Jordan's delegation)

**Head.** Ten remedies, thirteen rulings (R-15 to R-27). One Layer-1 exception is adopted, under Jordan's authorization of 2026-12-09: a single resolver-side share over persons' own grievance readings (R-15), which reverses R-2. One earlier ruling is reversed on measurement (R-11: the mandatory mark does nothing; a seat changes hands through `occasion_steps`). One formed answer is withdrawn (`sabotage` on the Aggrieved occasion: refused at the fold in every arm). The measurements say three things a reader should hold before the detail:

1. **The dial that makes the realm move is `occasion_steps`, not any B51 switch.** At 4.5 alone, four seasons: 6 to 7 `compliance.withheld`, 4 to 6 strands, new offices, 1 to 3 holds opened after build, a planted vacant throne claimed within one or two seasons. At the shipped 0.0: none of these in four seeds.
2. **The Aggrieved trigger adds direction, not volume.** With it on, the wronged choose `conspire` and `petition` against the one who wronged them; the count of strife openers equals its parent's (7 and 7 to 9 against 7 and 6).
3. **No trigger of any form produces a popular rising in the realm as it stands, because the common people hold almost no grievance against those who govern them.** No cohort is past 1.0 toward anyone in any arm (maximum 0.63 to 0.75); 0 to 3 cohorts are past 0.5 toward a holder whose seat reaches their home; `requisition.taken` and `arrest.made` occur 0 times in every arm, `occasion_steps` 4.5 included. The exception is built so that it is correct when that supply exists; what it produces first, on these readings, is a chapter's revolt against a cardinal.

**Sub-agents:** none. No agent-spawning tool is in this session's toolset (`ToolSearch select:Agent,Task` returned nothing), so every measurement below was run by me; no blind prediction was taken. **Instruments** (scratch only, read-only on the tree; seeds 0 and 1 reproduce R2's null hashes `49883d71…` and `a0f4e2b3…` after every reading pass): `fm1.py` (decider and margin through `P.chooser(watch=)` and `deciding_term`; offer enumeration; stamp and occasion emulation), `fm2.py` (planted vacancy), `fm3.py` and `fm4.py`/`fm5.py` (weighted share by settlement and by seat purview), `sab.py` (the `sabotage` fold at build), all under `fable_work/`. Every run is four seasons or fewer.
