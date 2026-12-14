# Era, regime and strife: the ruled design, part 4 (sections 13.4 to 13.12, then Stage 0b and the parity round)

## Status: RATIFIED by the merge of PR #668 (ED-1094; Jordan, 2026-12-14: "ratify the design and merge entirety"); design only, resolves nothing at runtime (CLAUDE.md §0.05). Rulings R-1 to R-27 and R-15b were made on Jordan's delegation and stay his to overrule; the three calls held back at landing were ruled at ED-WR-0025. Ledger rows: ED-WR-0024, ED-WR-0025, ED-IN-0408.
## Lane: WR (Batch B51); the Layer-1 exception (R-15) is IN's (ED-IN-0408). Sequential parts, in reading order: `10_design_ruled_part1.md` to `_part4.md`. The plan text is `workplans/valoria_master_workplan_v14_part4.md`; the head and Jordan's rulings J-1 to J-6 are `00_head.md`.
## Evidence note: the measurements cited as `fable_work`, `opus_plan_work`, `parity_work` and `bias_work` were run in a session scratchpad and are not kept (CLAUDE.md §0.1 pt 3: the record is the number and the command in the text). Read counts as of the tree at `4091a14`, four seasons, seeds 0 and 1 unless stated.

---

### 13.4 Remedy 4 — factions

**R-21 | Should a member's act move what his faction stands for, its cohesion or its standing? (R-13 revisited with the evidence read.) | (a) add a term to `faction_q.standing`; (b) nothing new: the routes exist | RULING: (b), now with evidence; R-13 stands and its "least evidence" note is withdrawn.** | Derivation, each read at the source this round: `world_q.opinion_of(w, p, faction)` (`world_q.py:4053`) is computed when asked on [-3, +3] from the faction's present head and from **every doer `p`'s own ledger names who is a live member**: a member's deed therefore already moves each witness's opinion of the faction, person by person, with no aggregate. `faction_q.standing` (`faction_q.py:120`) is footprint, density and sovereign share, and `faction_q.weight` (`:210`) is summed member weight times territory: both move only when an edge or a holding moves. What a faction stands for is its Proposition and creed (T-h); a member's act cannot rewrite it, and should not: members who cannot abide it leave (B38.53's `held_edge_declines`, a `commit` that declines on the creed), and that leaving is the faction's loss of cohesion, read as live edges. So the premise "a member's act moves his faction" is met on the witness side today and on the cohesion side when B38.53 lands; it is unmet only as a single world-held score, which T-a forbids and which I do not recommend an exception for, because nothing would read it. | Reverses if wrong: a reader that needs a world-side figure; then `standing` gains `weight`, one field. |

*What J-3 requires of the receivers, concretely:*

| receiver | of the era | of the regime (the constitution in force) | of strife |
|---|---|---|---|
| a seat | its vacancy opens the `vacancy` and `heir` occasions; a change of holder at a head seat closes the era (B38.60 to .62) | the head seat's holder decides which constitution is in force (R-5) | a seat's holder is the referent of `Aggrieved` and of the gathering; the seat's purview is the gathering's scope |
| an office | the era's name is on every act its holder records (`era_known`) | which venues and acts are lawful for it (`_lawful`, R-6); its weight in a proceeding (`_power`) | its hearings read the era's standing conditions through the `context.strife` row (R-8) |
| a faction | none directly; it is named in the era's record by what its members did | whether its authority is the top power, through its member on the head seat (`AUTHORITY_BY_FACTION`) | its members hold the strand's stakes (`flow_stakes`); their `turmoil` bands lean their stance (R-9); witnesses' `opinion_of` it moves with what its members do in the strife |

*Conformance:* nothing built. *Falsifier (for the premise, to run when B38.07 lands):* a planted member commits a condemned deed before three witnesses; each witness's `opinion_of` the faction falls and a non-witness's does not. **After this remedy, in play:** nothing changes; the table is what the builders of Stages 1, 4 and 5 are held to.

### 13.5 Remedy 5 — activation

**R-22 | In what order do the dials flip, on what evidence, and what should a first playable build ship? | RULING: the order below; the first playable default is rows 1 to 4.** Each row is read against the row above (R-20's protocol). "Measured" means this round ran it; "owed" means the mechanism is not built and the evidence is the falsifier already named for it.

| # | dial | drafted value | parent | evidence that it may stay flipped | status |
|---|---|---|---|---|---|
| 1 | `occasion_steps` (B49) | 4.5 `[ASSUMPTION; medium; revert: 0.0]` | shipped | a planted vacant head seat is claimed within two seasons; opener Events above 0; at least one office hold opened | measured: claimed in season 2 (seed 0) and season 3 (seed 1); 6 to 7 openers; 1 to 3 holds. Hashes `59633710…`, `be9bf668…` |
| 2 | `choice_temperature` | 0.02 (R-17) | 1 | outvoted at or under 0.20; openers not below row 1 | 0.02 measured without row 1 (0.11 to 0.17); 0.01 measured with rows 1 and 4 (0.04 to 0.05; openers 7 and 9). The pair 4.5 with 0.02 is owed |
| 3 | `grievance_fades` (R-4) | True | 2 | F10's falsifier: an unrepeated wrong's reading falls season on season | owed |
| 4 | `aggrieved_threshold` (R-1, R-3) | 1.0 | 3 | R-1's dose falsifier; the stamped persons choose an answer on the occasion | measured by emulation: those past 1.0 stamped; they chose `conspire` 21 to 23, `petition` 7 to 24, `evade / defy` 2; openers equal to row 1's |
| 5 | `strife_reach` (R-23) | True | 4 | persons with non-empty `flow_stakes` above 1 | owed |
| 6 | `gathering_band`, `_join`, `_floor` (R-15, R-16) | 1/3, 0.5, 3 | 5; needs B38.84 | R-15's three tests and its dose falsifier | owed; share measured read-only |
| 7 | `court_reads_strife` (R-8) | True | 6 | F17's | owed |
| 8 | `strand_lapse` (B51.05) | the plan's sweep | 7 | a strand nobody acts on leaves by the drafted season | owed; cannot be seen in four seasons |
| — | `era_mandatory_vacancy` (B38.61) | **stays False** | — | — | measured: no effect (R-25) |

*`occasion_steps` (B49):* 4.5 is the middle of B49.08's sweep (0, 4.5, 8) and is the one value I ran; it is sufficient for every effect in row 1. I did not run 8, so I do not know whether it is too strong; B49.08's own reading decides between them, and this report asks only that the value be above 0 before any B51 dial is read, because every B51 answer is formed through the occasion term.
*Hash story:* the shipped build's stored hashes stay as they are until B99 (P15). Each flip is a declared MOVER; the flip's commit prints the new four-season hashes for seeds 0 and 1 beside the parent's and stores neither. A first playable build that ships rows 1 to 4 therefore differs from every stored golden from its first season, and says so once, at B99, when the goldens are re-recorded once.
*Conformance:* fixture values and an order; no code. **After this remedy, in play (rows 1 to 4):** offices are conferred and founded, orders are sometimes refused, a vacant throne is claimed, the wronged turn on those who wronged them and say why, and a lead in a person's own reckoning usually decides what he does.

### 13.6 Remedy 6 — Stage 2 tested in play

**What a person with an Aggrieved stamp can form** (enumerated at season 4 over the aggrieved pairs at bar 0.5: 32 pairs and 18 persons in seed 0, 33 and 18 in seed 3; the stamp emulated by overriding `_questions_at_barrier`, the occasion by adding one row to `OCCASION_ANSWERS` in the scratch process).

| | finding |
|---|---|
| opener verbs in the table | `arrest`, `evade / defy`, `requisition`, `march`, `sabotage`, `raze`, `seize` |
| already offered to the aggrieved with no stamp | `requisition` 18 pairs, `march` 14, `raze` 14, `evade / defy` 11, `sabotage` 1: these aggrieved are mostly seat-holders, and the offers come from their seats |
| new verbs by the class stamped | `Person`: petition, tend. `Target`: conspire. `Disputant`: challenge. `Proposition`: commit, argue. `Rung`: move, migrate. `Site`: work, examine, restore, and `sabotage` for named persons. `Office`: oblige |
| a cohort, under any class | petition, tend, commit, argue, and `conspire` only as a joiner. **No opener verb at all** |
| at season 1 | no aggrieved person is offered any opener verb |

**What they chose, and what landed** (`occasion_steps` 4.5; holder stamped as `Target`, three Sites of the settlement stamped, answers `sabotage`, `conspire`, `evade / defy`, `petition`).

| arm | chosen by the stamped | `sabotage.refused` | `site.damaged` | `compliance.withheld` (parent: 7, 6) | persons holding a strand |
|---|---|---|---|---|---|
| seed 0, tau 0.05 | conspire 23, petition 7, sabotage 6, evade / defy 2 | 13 | 0 | 7 | 0 |
| seed 1, tau 0.05 | sabotage 7 among them | 10 | 0 | 7 | 1 |
| seed 0, tau 0.01 | petition 24, conspire 21, establish 8, sabotage 7, challenge 4 | 10 | 0 | 7 | not read |
| seed 1, tau 0.01 | sabotage 9 among them | 12 | 0 | 9 | not read |

*Why every `sabotage` was refused* (`sab.py`, 23 individuals at build, one act each): on a Site at the actor's **own** rung with the payload key `site`, 12 land `site.damaged` and 11 `sabotage.failed`; on a Site at the settlement above a hearth-homed person, 23 of 23 are refused; with the key `subject`, 23 of 23 are refused. 46 of 86 persons are homed at a hearth, and 211 of 291 Sites are on hearths. So the answer was unformable for two reasons, one mine (the emulated occasion filled `subject`) and one the row's (the actor must be at the Site's rung, and the Sites worth striking are not at his hearth).

**R-23 | Which strife answers does the Aggrieved occasion offer, and how does what they start reach anyone? | RULING, three parts.**
1. **`occasion_answers.aggrieved` is `conspire`, `evade / defy`, `petition`, and `riot` once B38.84 lands; `sabotage` is withdrawn from it.** R-1's list read `conspire, evade / defy, petition, riot`, so this confirms R-1 and corrects the emulation I ran, and it records that `sabotage` must not be added without a Site stamped at the actor's own place. A person who is at the place of a Site he would strike is already offered `sabotage` by the `Site` class when a Site is on his Question; the occasion does not need to carry it.
   **[REVISED, parity round]** `occasion_answers.aggrieved` becomes `{answered_by: [petition], steps: 2.0}` `[ASSUMPTION; medium; Jordan to correct; revert: no steps key]`. The holder is stamped through the splice's plain `terms`, so his class is `Person`, not `Aggrieved`. Why the other answers go:
   - **`conspire`.** D-8 (rosters.yaml:4793) says an occasion whose worth regard already carries is never rostered. `plot_targets` already carries the holder as `Target` for every person past 1.0. Rostering `conspire` counts the grievance twice, and it is the only listed answer the routing reliably reaches. Measured, it adds nothing once `petition` forms (resist share 0.27 and 0.03 with it, 0.26 and 0.03 without).
   - **`evade / defy`.** Its subject is a `Record` and can never be the holder's id. It already answers `writ`.
   - **`riot`.** Its subject is a place, not the holder. It answers R-15's `gathering`, through the place's id.

   Measured, four seasons, seeds 0 and 1, occasion live, row absent against present:
   - Resist share 0.68 → 0.35 and 0.17 → 0.05 at `steps` 2.0.
   - At the global 4.5 it goes to 0.26 and 0.03, with voice 0.49 and 0.89.
   - No tested arm raised resistance. The placebo tolerance is 0.12 and 0.00.

   The value of `steps` is how far a wronged person leans to voice. It is content, drafted per D-19: it ships at 2.0 with B51.04 and is listed in the PR body (ED-WR-0025 (2)).
2. **`riot` is the one opener a cohort or a hearth-homed commoner can form, so B38.82 to B38.84 are prerequisites of Stage 2's claim to reach the common people**, and B38.51's design owes two lines: `riot.made` is a member of `strife_kinds.opens` and of the `turmoil` feeders (R-1 said this), and the row's presence test is the settlement above the actor's home, not the exact rung, or the cohort homed at a hearth meets `sabotage`'s refusal again. I did not read B38.51's design body, so this is a requirement on it, not a correction of it.
   **[REVISED, parity round]** Three more lines are owed by B38.51.
   - **One subject per place.** `riot` forms on one subject per (cohort, place): the place's rung. A Site is an operand or the fold's choice. Noise is keyed by `(verb, subject)` (choose.py:1022), so each distinct subject is a separate draw group. In a toy at equal scores, five subjects against one `petition` take 0.83 of the draw. Operand copies take none (0.51 at any count).
   - **Both outcomes are feeders.** `riot.put_down` is a `turmoil` feeder beside `riot.made`, as `field.won` sits beside `field.lost`.
   - **No private term.** No term, gain or roster lean names `riot`. B38.84's own text already says so ("an ordinary contested row").
3. **Reach: `rosters.yaml: event_reach` gains one row carrying the `strife_kinds.opens` kinds to the settlement where they happened, behind `Fixtures strife_reach=False`.** Today `from_unrest: settlement` carries only `stability`'s dominance kinds, which include neither `compliance.withheld` nor `site.damaged`, and that is why 6 to 9 openers leave 0 to 1 persons holding a strand. The kinds are not added to the unrest roster itself, because `stability` reads that roster and would move with it: two effects from one edit.
| Derivation: the tables above; `rosters.yaml:404-432`. This supersedes Stage 3's "No new mechanism" and F14's resolution ("WITNESS already carries"): it does not. | Reverses if wrong: the switch; the roster member. |
*The honest result of the verification:* the trigger's answers form and are chosen (about 40 to 65 acts by the stamped per run), but **none of them emitted a strife opener that the parent arm did not already emit.** `conspire` and `petition` emit none; `evade / defy` needs a standing order and fired where one stood, with or without the stamp. Until `riot` exists, Stage 2 changes who is plotted against and why, and does not raise strife.
*Conformance:* roster rows and one switch; Lens A and B clean (reach is WITNESS's channel; no new reader). *Hash:* EQUAL at control. *Falsifier:* with `strife_reach` on and `occasion_steps` 4.5, four seasons, seeds 0 and 1: persons with a non-empty `flow_stakes` exceed 1 in both; if not, `flows_known` does not read the claim the row writes, and that is the defect. *Control:* off reproduces 0 to 1. *Stage:* 3 (the reach row), 2 (the answers).
**After this remedy, in play:** when a steward's order is refused in a town, the town knows, and the refusal is on their tables as a quarrel they may join; when cohorts can riot, the refusal has company.

### 13.7 Remedy 7 — the threshold, read as the mechanism reads it

**Measured person-side** (`holders_named` then `grievance_against(...).deeds`, the seat reaching the person's home; season 4; seeds 0, 1, 2, 3).

| bar | persons past it, person-side | cohorts among them | world-side (R3's method) | overlap |
|---|---|---|---|---|
| 0.5 | 18, 12, 11, 18 | 2, 0, 1, 3 | 19, 14, 12, 19 | all but 1 to 2 |
| 1.0 | 6, 6, 6, 9 | 0, 0, 0, 0 | 6, 6, 6, 10 | complete in three seeds, 9 of 10 in one |
| 1.5 | 4, 5, 5, 5 | 0 | 4 (seed 0) | complete (seed 0) |

85 of 86 persons name a seated holder and 81 to 85 name one whose seat reaches home, so naming is not the gap. R-3's "8 and 9" was read on `.total`; on `.deeds`, as ruled, it is 6 and 6.
**`legitimacy`, as `plot_targets` reads it** (toward a named holder whose seat reaches home): below 0 for 28, 21, 19, 27 persons (cohorts 7, 2, 1, 7), 14 of them already at season 1 in seed 0; q10 0.00, q50 0.00, q90 0.26 to 0.35. Every person past 1.0 on `.deeds` is also below 0 on `legitimacy`; the reverse is not true.
**Cost:** my emulation of `aggrieved_at` for all 86 persons takes 0.66 s at season 1 rising to 1.5 to 1.6 s at season 4 per barrier, about what `questions_for` itself takes for everyone (0.45 s rising to 1.7 to 2.0 s). A season's wall is 12 s at season 1 and 31 to 42 s at season 4 over four laps, so computed at every lap and unoptimised it adds roughly 15 to 20 percent. It scans 34 offices against the ledger per person; one pass over the ledger, and once per season, is the form to build.

**R-24 | Which reading is the threshold on, and at what value, now that it is measured person-side? | (a) `.deeds` at 1.0 (R-3); (b) `legitimacy` below 0; (c) both | RULING: (a) stands; `legitimacy` is not the trigger.** | Derivation: `legitimacy < 0` selects a quarter to a third of the realm and 14 persons in the first season; it is a signed opinion with a median of exactly 0, so "below 0" is "any net wrong at all", which is a mood and not a breaking point. `.deeds` at 1.0 selects 6 to 9 and is a strict subset of it, so the sign is already satisfied. `plot_targets` keeps `legitimacy` for what it does (who may be plotted against); the trigger keeps `.deeds`. The value 1.0 is unchanged; its cost at the common people is recorded in the head (no cohort passes it), and R-16's 0.5 in company is the answer to that, not a lower personal bar, which at 0.5 would stamp 11 to 18 persons alone and unprompted. | Reverses if wrong: the fixture. |
*Build note, binding on B51.04:* compute once per season at the first barrier, in one ledger pass per person; `aggrieved_toward` is the single predicate for R-1 and R-15. *Falsifier:* the predicate's count at 1.0 on the null arm at season 4 is 6, 6, 6, 9 for seeds 0 to 3, or the build reads something other than what was measured.

### 13.8 Remedy 8 — a head seat changes hands

**Measured** (`fm2.py`: the king, `p_npc_020`, releases `off_king` as his first chosen act of season 1, so WITNESS carries it; four seasons).

| arm | heard the throne empty | may claim, carry the `heir` occasion, can form `succeed` | chose `succeed` | holder at the end | hash |
|---|---|---|---|---|---|
| shipped dials, seed 0 | 5 of 5 claimants | 5, 5, 5 | 0 | none, all four seasons | `9c42deb0…` |
| shipped dials, seed 1 | 5 of 5 | 5, 5, 5 | 0 | none | `f6f71993…` |
| mandatory mark emulated on the heir Question, seed 0 | same | same | 0 | none | `9c42deb0…`, identical to shipped |
| `occasion_steps` 4.5, seed 0 | same | same | 3 claimants; `succession.claimed` 1, `succession.refused` 3 | `p_npc_031` by season 2; he then confers (`tenure.opened` 4 by season 3) | differs |
| `occasion_steps` 4.5, seed 1 | same | same | yes | `p_npc_052` by season 3 | differs |
| 4.5 with the mandatory mark, seed 0 | | | | | identical to the 4.5 arm |

**R-25 | How does a head seat change hands with nobody steering? (R-11 revisited.) | (a) flip `era_mandatory_vacancy` (R-11); (b) `occasion_steps` above 0, B43.07's `heir` occasion doing the work | RULING: (b). R-11 is reversed: `era_mandatory_vacancy` stays False and is not in B98's list.** | Derivation: the mark changes nothing in either direction (identical hashes with and without it, at both values of `occasion_steps`); the claim forms, is heard and is answerable in every arm, and is chosen only when the occasion term is live. This also removes a dependency: Stage 5 no longer waits on B38.61. | Reverses if wrong: B38.61's switch is still there. |
*What this does not show:* that a throne ever falls vacant by play. I planted the vacancy. In the null arms one death occurred (seed 2) and left a seat unfilled; no head seat fell vacant in any arm. Ageing and illness ship at 0 (F29), so vacancy by death waits on those dials, and vacancy by deposition waits on `riot`, the gathering and the court. *Falsifier:* row 1 of R-22's table. *Control:* the shipped arm's empty throne. **After this remedy, in play:** when a king dies or goes, his heirs hear it, three of them claim, one is taken and two are refused, and the new king fills his household.

### 13.9 Remedy 9 — the inputs not verified before

| input | read this round | what it changes |
|---|---|---|
| `30_GO_F` (reason trail; the six chooser channels) | lines 38 to 69 | adopted as the record's requirement (R-18): ten items per act, and `era`, `story`, `left` on the chronicle line. Its "there is no era branch in `decision/`" agrees with R-9; nothing in the design contradicts the six-channel table |
| `proposals/2026-11-04-strife-flows/00_MASTER.md` (RATIFIED, ED-IN-0316) | §1, §6 | "Every kind of strife … must be able to occur in the season loop, none of it triggered" is overwritten for two occasions by J-4 (R-1, R-15), and listed. Its other limits hold in both: no stored flow, phase or counter; no date or firing condition; the flow names no next move (the occasions offer answers and force none). Its measured guard is adopted as R-20's noise floor and as R-15's regression control |
| upload `1a3d989f…` (typology) | §J, §K | §J's trigger ("the event that set a standing grievance in motion": rumour, omen, a ruler's death, an enforcement action, an exemplary outrage) is met by R-10's cited deed, not by a separate trigger event. §K's twelve forms are the check on coverage: with `riot`, `evade / defy`, `petition`, `conspire`, `succeed`, `seize` and `march` the loop can express riot, tax refusal, magnate plot, a contested succession and a seizure; it has no verb for a strike as distinct from refusal of an order, for mutiny, or for secession, and I rule none into B51 |
| upload `a45f5c20…` (Mechanics and flowcharts, 3,554 lines) | **headings only** (primitives; the links the cases share; families A to I by cause; cases that stay off the flow) | nothing claimed. I do not know whether its primitives contradict a ruling here; it was the master's source and the master is what I checked |
| B51.52 and B51.01, .02 (v14 part 4) | the positions | see R-26 |
| B51's UNDECIDED list | (2) checked against the rulings; the others read, not re-decided | (2) (the trigger composes on B21d.06's family, term `strife_trigger`, no `occasion_answers` row) is superseded by R-1 and R-15: the trigger is an occasion with a roster row |
| B38's remaining positions | index rows; bodies of .51 (in part), .57, .58, .59, .61, .82 to .84 (rows) | B38.82 to .84 become prerequisites of Stages 2 and 3b (R-23); B38.61's switch is no longer flipped (R-25). The other positions were read as index rows only and I rely on the plan for them |

**R-26 | R-5 derives the constitution from the head seat's holder; the plan ships an authored default and leaves change to B51.52's Records. Which? | RULING: both, in one order, with one owner.** `constitution_in_force` reads, first, a Record that changes the law if B51.52's design ever lands one (DESIGN-FIRST, unchanged, not built by this report); otherwise the authority of the head seat's holder (R-5); otherwise, when the head seat is vacant, the authored default of B51.01 and .02. | Derivation: the plan's default and R-5 answer different cases (nobody rules; somebody rules), and the Record is a third (somebody changed the law by an act). One Query, three branches in a fixed order, is one owner; two Queries would be two. | Reverses if wrong: drop the middle branch and the plan's text is restored exactly. |
*Conformance:* a Query computed when asked; no stored regime. *Falsifier:* R-5's, plus: with the throne planted vacant (13.8) the reading is the authored default for the seasons it stands empty and the new holder's authority from the season he is taken.

### 13.10 Remedy 10 — the findings deferred

**R-27 | Do R-12's missing owner, F20, F29 and F28 block the goal? | RULING, one line each.**
- **R-12 (the lowest body band removes self-started contests): does not block.** I searched `workplans/` for `withdrawal_only` and found no position that owns it. It is placed as **B51.10**, in this batch, because an unowned ruling is a ruling nobody builds; `sonnet`, `medium`; EQUAL at control behind its switch.
- **F20 (the draw share): blocked arcs, not strife; remedied** by R-17 and R-18. What remains is the tie share, which is a reading owed, not a ruling.
- **F29 (reach): the part that blocks is remedied** by R-23 part 3 (a strife opener reaches the settlement). The rest (a death's `event_place` is None; `stores.changed` carries no amount; ageing and illness ship 0) does not block era, regime or strife as mechanisms, but it does bound what play shows: with no deaths there are no vacancies (13.8), and with natural news reaching one person there is no rumour, which is the first of the study's triggers. Not remedied here; it belongs to the lanes that own WITNESS and the body dials.
- **F28 (`transfer` open over any rung's stores): does not block; not remedied.** It is a treasury defect. It will distort R-20's concentration reading if stores are ever read into it, so that reading is defined on seats and weight only.

### 13.11 The stage order, revised

| stage | content | change in this round |
|---|---|---|
| 0 | B38 lands | B38.82 to .84 (`cohort_moves`, `riot`) are named prerequisites of 2 and 3b; B38.51's design owes `riot.made` as an opener and feeder and a presence test at the settlement; B38.61's switch is left off. **[REVISED, parity round]** B38.51 also owes: one `riot` subject per (cohort, place), the place's rung; `riot.put_down` as a feeder; no term naming `riot`. B38.84's test counts one `riot` draw group per place |
| 1 | the law in force | `constitution_in_force` has three branches in a fixed order (R-26) |
| 2 | a person's own grievance is the trigger | answers confirmed without `sabotage` (R-23); the predicate is `aggrieved_toward`, built once per season in one ledger pass (R-24); it adds direction, not volume. **[REVISED, parity round]** Answered by `petition` alone, `steps` 2.0 (draft); holder stamped through `terms` (`Person`); `conspire` and `evade / defy` unrostered (D-8; the slot) |
| 3 | what a person started reaches the others | **no longer "no new mechanism"**: one `event_reach` row and `strife_reach` (R-23). **[REVISED, parity round]** `turmoil` feeders made neutral: + `compliance.withheld` +1, + `arrest.made` +1 (both outcomes of a contest of force count), + `detention.ended` −1, `ban.ended` −1 (draft). EQUAL at shipped dials, unverified |
| **3b (new)** | **the gathering** | `aggrieved_share`, the `gathering` occasion, three fixtures, the Layer-1 hunk, three tests (R-15, R-16). **[REVISED, parity round]** The ids are the holder (`Person`) and his place's rung; the answers are `petition` and `riot`; `evade / defy` is dropped |
| **3c (new) [REVISED, parity round]** | **the holder's side** | R-15b. `occasion_of` takes a list `slot` (EQUAL); `defiance_known` and the `defiance` occasion, concession and force alike, behind `defiance_floor=None`. No Layer-1 hunk. After R-22 row 3 (`grievance_fades`) and B38.84 |
| 4 | era and strife reach the court and the draw | unchanged. **[REVISED, parity round]** The turmoil consumer switched on here is `turmoil_violence_relief_on` alone (side-neutral, keyed on the prize `the body`). `turmoil_vassal_war_on` stays off in B51 and is kept (ED-WR-0025 (3): ED-IN-0339, ED-IN-0341); its flip is B98's |
| 5 | things end, and seats change hands | seat change is no longer a Stage 5 flip: it comes with `occasion_steps`, the first dial (R-25). Stage 5 keeps the strand lapse and the era's closing |
| 6 | dials and the reading | the order is R-22's eight rows; the reading is R-20's four-arm instrument; `era_mandatory_vacancy` is struck from the list. **[REVISED, parity round]** The arms gain the parity reading, paired by seed with C (occasion live, row absent), T and a placebo P (`tend`). A revolt lean is shown if T − C in the resist share exceeds |P − C| |

In the plan's form, added to §10's list (not written into `workplans/`): **B51.10** the body band (R-12, R-27); **B51.11** the gathering, in two commits, the Layer-1 hunk first and alone, then the code and its three tests (`opus`, `high`: it amends Layer 1); **B51.12** the reach row and `strife_reach` (`sonnet`, `medium`); **B51.13** the `harness/arms.py` edit (`sonnet`, `high`); **B51.14** the `harness/arc.py` `--threads` reading (`sonnet`, `medium`). B51.07's dose reading is run through B51.13.
**[REVISED, parity round]** New positions:
- **B51.15**: the holder's side, R-15b. Two commits: the `occasion_of` list slot first (EQUAL), then `defiance_known`, the occasion row and its tests. `opus`, `high`. Waits on R-22 row 3 and B38.84.
- **B51.16**: the neutral `turmoil` feeders. `sonnet`, `medium`.

B51.13 also carries the placebo arm and the paired-by-seed sign rule.

### 13.12 Ledger, overwrites, what it accomplishes, what it does not

**The ruling ledger, revised** (all RULED-BY-FABLE; values are drafts for Jordan to correct).

| # | ruling | state after this round |
|---|---|---|
| R-1 | a person's own grievance is the trigger, person-side | stands; answers confirmed (R-23). **[REVISED, parity round]** answers cut to `petition`, holder stamped `Person` (R-23) |
| R-2 | no cross-holder aggregate | **REVERSED by R-15** |
| R-3 | threshold on `.deeds`, 1.0 | stands; re-measured person-side (R-24) |
| R-4 | grievance fades through `present_confidence` | stands; now also what keeps the gathering from being a ratchet |
| R-5 | constitution from the head seat's holder | stands as the middle branch of R-26 |
| R-6 to R-10 | lawful at formation; renames; court reads strife; turmoil bands; cited cause | stand |
| R-11 | flip `era_mandatory_vacancy` | **REVERSED by R-25** |
| R-12 | lowest body band | stands; owner assigned (B51.10) |
| R-13 | faction standing unchanged | stands, with evidence (R-21) |
| R-14 | strand lapse kept | stands |
| R-15 | the gathering, by one Layer-1 exception | new. **[REVISED, parity round]** answers `petition`, `riot`; ids the holder and the place; the exception is unchanged and is not extended to the holder |
| R-15b | the holder's `defiance` occasion, read off his own ledger | **new, parity round**; no Layer-1 hunk; values are drafts |
| R-16 | join 0.5, band 1/3 of weight under the seat, floor 3 ledgers | new, drafts |
| R-17 | `choice_temperature` 0.02 | new, draft |
| R-18 | arcs: existing terms, the reason trail, a reader; no carrier | new |
| R-19 | a storyline is a strand; the era is its chapter | new |
| R-20 | the balance reading: four arms on `harness/arms.py`; bands | new, bands are drafts |
| R-21 | factions: the routes exist; the receivers' table | new |
| R-22 | activation order; first playable is rows 1 to 4 | new, drafts |
| R-23 | answers without `sabotage`; `riot` as the commoner's opener; `strife_reach` | new. **[REVISED, parity round]** `aggrieved` answered by `petition` alone at `steps` 2.0; B38.51 owes one subject per place and `riot.put_down` |
| R-24 | `.deeds` not `legitimacy` | new |
| R-25 | seats change through `occasion_steps` | new |
| R-26 | constitution: Record, then holder, then authored default | new |
| R-27 | deferred findings placed | new |

**Overwrites ratified or ruled text, revised** (one line each):
- **`holonic_ARCHITECTURE.md` §22.4 clause 2 and `04_CODE_ARCHITECTURE.md` §B.2 ("the ledger is never read by ANOTHER person"): one exception, a fourth clause and a second carve-out, text in 13.1 (R-15). Layer 1; authorized by Jordan 2026-12-09.**
- `09_WORKED_EXAMPLES` §2: "There is no ambient anger" is qualified for the persons the gathering counts (R-15).
- The strife master (ED-IN-0316): §1's "none of it triggered" and ruling R1's "Nothing is triggered" are overwritten for the `aggrieved`, `gathering` and `defiance` occasions, by J-4 (R-1, R-15, R-15b).
- ED-IN-0352 (3): the court is excepted, by J-3 (R-8). Unchanged.
- B21d.05's stored-confidence weigh (CR-88 (2); not ED-IN-0322, whose ruling stands): grievance may read present confidence, behind a switch (R-4). Unchanged.
- J-4 as the 2026-12-07 proposal read it (a per-rung sum across persons, a held clock, a Rung stamped on everyone): replaced by a per-seat weighted share that asks only those it counts (R-15); the earlier line "narrowed to an aggregate inside the holder (R-2)" is withdrawn.
- B51's UNDECIDED (2): superseded (13.9).
- v14 part 4, Batch B51: positions .02, .04, .06, .07 rewritten; .08 added; **.10 to .14 added; §16.12's "Layer 1. None is proposed" is no longer true and must be rewritten with the hunk.**
- B38.51's design gains its lines (the opener, the feeder, the presence test for `riot`). B38.61's switch stays off.
- Nothing in P-01..P-15.
- **[REVISED, parity round]**
  - R-1's and R-15's answer lists are cut. D-8 is followed, not overwritten.
  - R-9's Stage 4 is narrowed to the side-neutral consumer.
  - The `turmoil` feeder roster gains four rows, and B38.84's commit gains two more.
  - `occasion_of`'s `slot` accepts a list.
  - Nothing more in Layer 1: R-15b needs no hunk.

**What the system accomplishes when complete, in play, and how far.** With rows 1 to 4 of R-22 (buildable now but for R-4 and R-1's splice): offices are founded and conferred, some orders are refused, a vacant throne is claimed by one of its heirs and the others are refused; a person wronged past a point finds the one who wronged him on his table and plots or petitions, and what he does names the wrong; a lead in his own reckoning decides what he does about three times in four where there is a lead (0.70 to 0.83 at the drafted temperature). With Stages 1, 3 and 3b: the law in force follows who rules, and an act the law does not allow is declined before it is tried; a refusal or a riot is known in its town and is a quarrel the town may join; when a third of those a holder governs hold his deeds against him, they are asked together and some answer together, and the holder learns of it from what they do. With Stages 4 and 5: a court in a realm at war sits differently; quarrels nobody pursues pass; a change of ruler closes a chapter with a name, and the next chapter may be under another law. A reader of the chronicle can follow a person through a quarrel line by line, each line naming the one before, under a story and a chapter.

**What still will not be accomplished, and why.**
1. **A popular rising.** The common people hold almost no grievance toward those who govern them (no cohort past 1.0; 0 to 3 past 0.5 with reach), because rulers do nothing to them: `requisition` is offered to every aggrieved seat-holder and `requisition.taken` occurs 0 times in every arm, as does `arrest.made`. I do not know why those are never chosen; I did not measure it. Until they are, the gathering fires at Church seats in one settlement. This is the largest gap and it is a gap of supply, not of trigger.
2. **Any strife from the common people before `riot` exists.** A cohort can form no opener today (13.6).
3. **A storyline that ends, and an era that turns, observed.** No strand concluded and no era ended in any four-season arm. The mechanisms are B38.60 to .62 and B51.05; four seasons cannot show them and P10 bars a longer gate before B99.
4. **A vacancy that arises by play.** Deaths are near absent (one in sixteen season-runs of the null arm); the seat change I showed was planted.
5. **Ties.** A quarter to two fifths of choices are between options the person's state does not tell apart. Not remedied; R-18's reader is the next step.
6. **Refusal that teaches.** A refused plot is laid again (87 to 147 refusals per run). It waits on B51.51, which is design-first.
7. **Faction balance and anything past four seasons.** R-20 reads levers, not balance between factions; the campaign-level instrument has no successor (CLAUDE.md §7).
8. **A guard against a second cross-person aggregate.** None exists and none can observe it by behaviour; the exception rests on one sentence and on review.
9. **Strike, mutiny, secession as distinct forms** (typology §K): no verb, none ruled.
10. **Rumour as a trigger:** natural news reaches one person (F29); not remedied.
11. **The 3,554-line mechanics upload** was not read past its headings.
12. **Untested pairs:** `occasion_steps` 4.5 with `choice_temperature` 0.02 was not run together; `occasion_steps` 8 was not run; `grievance_fades`, `strife_reach`, the gathering and `constitution_in_force` do not exist and were measured only by read-only emulation or not at all.

**Change log (in-place revisions to sections 1 to 12, this round).**
- Verdict and §9 head: "No Layer-1 bypass is adopted" replaced by a pointer to the one exception (R-15); the audit-1 row's decision amended.
- §7 Stage 2: R-2 marked reversed by R-15; R-3 gains the person-side counts; the "In play" paragraph's untested `evade / defy` note replaced by the result of 13.6.
- §7 Stage 3: "No new mechanism" replaced by the reach row (R-23).
- §7 Stage 5: R-11 marked reversed by R-25; R-13's "least evidence" note replaced by a pointer to R-21; R-12's "I did not locate the owning batch" replaced by B51.10.
- §7 Stage 6: the flip list replaced by a pointer to R-22.
- §6: F14's and F20's rows point to R-23 and R-17.
- §12: the ledger and the overwrites line point to 13.12.
- Verdict: a bracketed note points to section 13's head; the first round's sentence is kept behind it.
- Section 13 itself is new; nothing in sections 1 to 12 other than the lines above was changed, and no earlier resolution was re-audited.

---

# Stage 0b and the parity round (Opus, 2026-12-09 and 2026-12-12; read with sections 13.11 and 13.12)

## PART D — THE PLAN, REVISED

### What the measurements changed in Part A

- **A1 (a popular rising).** Fable's "gap of supply" splits into four measured breaks for `requisition` (knowledge of larders, no occasion, the consent wall, 1 grain) and one for `arrest` (no act in computed play makes a warrant naming an accused). With the larder row and the licence conjunct dropped, rulers take, at season 4, 4 and 6 times, all by court officers from court towns, 1 grain each; the victims barely notice (max deed grievance 0.37). So supply is necessary and not sufficient: a rising also needs the refusal to be trouble people believe in (M2 link 6), the gathering (3b) and `riot` (B38.84). The new **Stage 0b** below carries the supply.
- **A2 (cohort strife before `riot`).** Cohorts form `evade / defy` (2 cohorts) and fire it 0 times; they petition heavily (83 / 173 acts). Unchanged: the honest substitute is a cohort's `evade / defy` of an order addressed to it, which needs an order addressed to a cohort; I did not measure whether one is ever issued.
- **A3.** M2(b): the planted strand leaves without a terminal move by season 2 or 3; one era, never concluded, in every arm. Unchanged.
- **A5 (ties).** I did not print rulers' tied pairs as planned; owed to B51.14.
- **A6 (refusal that teaches).** Not measured.
- **A9.** The proxy withholdings cite the taking in their causes, so a classification by the refused act is possible for planted Events; I did not check what shipped `compliance.withheld` Events cite.
- **A10.** M3: binding decisions (writs, orders) reach the whole realm by `told_by`; acts of force reach by presence and the seat only. Natural news unchanged.
- **A11.** Read in part (summary and primitives): its authority moves "New burden" (IM), "Punishment" (PU) and "Mobilization" (MO) are exactly the moves M1 shows the engine cannot make in play (`requisition`, `arrest`) or makes rarely (`march`).
- **A12.** Measured: 4.5 with 0.02, hashes `704f8a6040b59b67be4b51f8973e907d` / `c6f02445fb9e23b54a9b07e55b27cd79`; `compliance.withheld` 10 / 9, `petition.filed` 66 / 230, `plot.refused` 114 / 120 over four seasons. `occasion_steps` 8 not run.

### Stage 0b (new): rulers' acts of authority, before Stage 2

| order | item | owner and cost | hash | falsifier and control | waits on |
|---|---|---|---|---|---|
| 0b.1 | `occasion_answers.larder: {answered_by: [requisition], slot: subject, needs: none, steps: null}` | `rosters.yaml` B48.02 block; one row | MOVER at `occasion_steps` > 0; EQUAL at 0 (the term multiplies `occasion_steps`), unverified | measured: S4 `requisition` chosen 9 / 13 (`m1b_L_*`). Control: the row absent, 0 / 1 | nothing |
| 0b.2 | read whether MATTER's stock crossing reaches `governors_of` (so rulers know larders before S4) | a reading over `loop/witness.py:755-786` | none | rulers knowing a stocked larder at S1 above 0 | nothing |
| 0b.3 | the licence stays (ED-WR-0025 (1)); takings in computed play wait on B50-sc-licence-route (B50.02) | none in B51 | — | before B50, a labelled PROXY arm may empty `consent_acts.rung_kinds` in-process; never shipped | B50.02 |
| 0b.4 | a computed `open_case` against a person whose deed the opener holds condemned names the arrangement that disposes `detain`, so the court detains; the same case answers a refusal (M2 link 8) | `decision/options.py` `operands_for`; design-first | MOVER | planted: an official holding a refuser's `compliance.withheld` opens a case and `determine` detains, within two seasons; control: no held refusal, no case | 0b.1; B50.02 |
| 0b.5 | `event_reach` row `arrest.made: settlement` | `rosters.yaml:427-430`; one row | expected EQUAL at shipped dials (no arrest is made), unverified | the M3 high plant: settlement band holders above 1 of 11 at S1 in both seeds. Control: no row, 1 of 11 | lands with B51.12 |

**The 13.11 table, extended:**

| stage | content | change in this round |
|---|---|---|
| 0 | B38 lands | unchanged |
| **0b (new)** | **rulers' acts of authority** | 0b.1 to 0b.5 above |
| 1 | the law in force | unchanged |
| 2 | a person's own grievance is the trigger | unchanged; now has supply from 0b |
| 3 | reach | adds 0b.5's row beside R-23's; adds `compliance.withheld` (with `riot.made`) to the `turmoil` feeders |
| 3b | the gathering | unchanged; M2 shows it is what must move the band, since a village's refusals alone stay under `tension` |
| 4 | era and strife reach the court and the draw | **must name the one person-side band consumer it switches on** (every one ships off today) |
| 5, 6 | endings; dials | R-22's row 2 is now measured with row 1 (hashes above) |

### What still will not be accomplished (revised)

1. **A popular rising within four seasons.** Stage 0b gives takings and, by design, arrests; takings are 1 grain from court towns and leave victims barely aggrieved; the band and the gathering are later stages. The amount (H-94's owner) and the gathering decide it.
2. **Strife from the common people before `riot`.** Unchanged.
3. **A storyline that ends and an era that turns, observed.** Unchanged (P10).
4. **A vacancy that arises by play.** Unchanged (B98's body dials).
5. **Ties.** Unchanged; the tied-pairs reading is owed (B51.14).
6. **Refusal that teaches.** Unmeasured; B51.51 stays design-first.
7. **Faction balance and anything past four seasons.** Unchanged; no campaign instrument (CLAUDE.md §7).
8. **A guard against a second aggregate.** Closed as "accept, build no guard" (CLAUDE.md §0.1 pt 5); not a gap.
9. **Strike, mutiny, secession.** A reading over existing Events by what they refuse; shipped citations unchecked.
10. **Rumour as a trigger.** Unchanged for natural news; writs reach everyone, force reaches by presence (M3).
11. **The upload.** Read in part.
12. **Untested:** `occasion_steps` 8; every edit in 0b except 0b.1 and 0b.3 (and those only in-process); the turmoil feeder row.
13. **New: an arrest in computed play.** No act makes a warrant naming an accused; 0b.4 is design-first and its cost is unknown.

### Fable rulings to change, with evidence

- **R-9 (amend, not reverse):** the route through `turmoil` bands is right but is dead at two points today: the feeders omit refusals (`rosters.yaml:6085-6097`), and every consumer is switched off (`person_q.py:1036`, `fixtures.py:2066-2068`). R-9 should name the feeder row and the consumer Stage 4 switches on. Evidence: M2(b) link 6, no band for anyone in any arm.
- **13.12 item 1 (refine):** "a gap of supply" becomes the five breaks above. Evidence: M1.
- **R-22 (insert):** 0b.1 belongs before row 3 (`grievance_fades`), since rows 3 and 4 read grievance that only 0b supplies; 0b.3 is withdrawn (ED-WR-0025 (1)). Evidence: M1 L / LC.
- **R-23 part 3 (stands; one caveat added):** "the settlement where they happened" is the actor's settlement (`event_place`), which for a refusal is right and for a taking from afar is not. Evidence: M2(b) link 2.

### Layer-1 exceptions

**None recommended.** Every edit above is a roster row, a cell's declared revert, or an edit inside an existing owner (`operands_for`); Fable's `aggrieved_share` exception is not touched.

## Parity round (M2: revolt possible, not favoured)

The full adjudication is in `opus_parity_report.md`. This section records only what it changes in the plan above; the text above is left as written.

- **Rule 1, no private term for `riot` / `evade / defy`: ACCEPT AMENDED.** Shipped code and B38's `riot` hold no such term (it is fine). The lean is in the routing of Fable's occasions: `conspire` was the only listed answer that reliably formed on the holder, and regard already carries it (D-8, rosters.yaml:4793).
- **Rule 2, one candidate per referent: ACCEPT AMENDED.** Noise is keyed by `(verb, subject)` (choose.py:1022), so operand fan-out is inert in the draw. In play, no `(verb, subject)` group of 25 verbs had any score spread. Fan-out over *subjects* is not inert, so `riot` gets one subject per place (B38.51).
- **Rule 3, answers that form on the holder: ACCEPT AMENDED.** `aggrieved` is answered by `petition` alone at `steps` 2.0 (draft), with the holder stamped `Person` through `terms`. B51.04's answer list (R-1, R-23) changes to this.
- **Rule 4, the holder's side: ACCEPT AMENDED.** The `defiance` occasion is read off the holder's own ledger (R-15b, new B51.15). It needs a list `slot` in `occasion_of`. There is no Layer-1 hunk, and it lands after `grievance_fades`.
- **Rule 5, `turmoil`: ACCEPT AMENDED.** The feeders become neutral (new B51.16). Stage 4 switches on `turmoil_violence_relief_on` alone; `turmoil_vassal_war_on` stays off.
- **Rule 6, falsifier: ACCEPT AMENDED.** The arms are paired by seed: C (occasion live, row absent), T, and placebo P. The tolerance is |P − C|, measured at 0.12 and 0.00. B51.13 carries it.

**What this changes in the earlier text above.**
- **Link 6 and the Stage 3 row (line 282).** The single `compliance.withheld` feeder becomes the neutral set: `compliance.withheld` +1 and `arrest.made` +1 now, with `detention.ended` −1 and `ban.ended` −1 as drafts. B38.84 lands `riot.put_down` beside `riot.made`. A feeder that counts only the resister's win (`arrest.resisted`) and the risers' success leans the clock's construction toward disorder from below.
- **Link 7 and the R-9 amendment (line 305).** The consumer Stage 4 switches on is named: `turmoil_violence_relief_on`, keyed on the prize, not the side. `turmoil_vassal_war_on` stays off and is kept: it is the lever for ED-IN-0339 and ED-IN-0341 and adds no score term; its flip is B98's, read through B51.13's paired arms (ED-WR-0025 (3)).

**Layer-1 exceptions:** still none.

**Hash:** every change is EQUAL at control and a MOVER when flipped, and nothing is re-pinned before B99. The null hashes reproduced with the instrument attached.
