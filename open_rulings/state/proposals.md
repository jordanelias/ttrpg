# Proposals written since 22 December 2026

Collected on 26 December 2026 against `main` at `303638db5`. **How status was judged:** from each document's status
line, the ledger, merged pull-request titles and the coordination records; a few items were opened in the code, and
those say "read". "Built" from a pull-request title is not proof that the behaviour happens in play; `issues.md` records
what was checked. Paths under `proposals/` are on `main` unless a branch is named.

## 1. The plans

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| **Workplan v17**: tracks for the season in days, verbs, content, instruments | `workplans/valoria_workplan_v17.md`, parts 2 to 5 | Adopted (ED-IN-0519); the one active plan. Its round ended 25 December. Most cards merged; open ones are in `issues.md` section 3 | v18 and the next-steps report would replace it |
| **Workplan v18**: five sentences a player would say (a starving town gets fed; a wrong gets judged; a war ends; a defied order gets its answer; what I am told can be doubted). Cards with owners and a file split; approved-for-now choices A1 to A16 | `claude/fable-next-steps`: `workplans/valoria_workplan_v18.md`, `_part2` (#893, open) | Proposed, not adopted. Partly overtaken: DAYS/1, FOOD/1, WAR/1, INST/1 and others have since merged, and its first hunger cards predate ED-SE-0097 | v17; the next-steps report amends it; its FOOD cards against the fed-or-not ruling |
| **Assessment behind v18**: where the nine stand and why; six steps; four decisions for Jordan | same branch: `proposals/2026-12-24-coordination/31_next_steps.md` | Proposed; run on `main` of 25 December (`b13c5e1b`), now stale in its figures | |
| **Next steps after the round**: builds cards LAND, HEAR, FEED, DAYS, SEAT, WAR, PINS, then TRADE, CASE, PEACE, SEAT/2, SMITHS, LIES, FIELD, then DEFY, SENTENCE, MARCH, DOUBT, TRUTH, CHOICE; a disposition for every open v17 card; five questions | `claude/next-steps-1798244597`: `proposals/2026-12-26-next-steps.md` | Unadopted draft. **Built since:** LAND (#924, #928), HEAR (#926), FEED/1 (#925, part since retired by ED-SE-0097), DAYS/1 (#813), SEAT/1 (#927), WAR/1 (#907). **Not built:** PINS, TRADE, CASE, PEACE, SEAT/2, SMITHS, LIES and the third wave. Its author's later corrections (running list): READ/A items 3 and 5 stay open; strike FEED/1 step 3; the instruments `ns_arms.py` and `ns_supply.py` must be committed (they are not); LAND/2 blocks TRADE and PEACE | v17; v18 |
| **Next-plan draft** (stages A, B, C; 23 December answers) | `claude/bold-gauss-sswsdx`: `proposals/2026-12-24-next-plan.md` (#768, closed) | Superseded by v17 | |

## 2. The season, time and verbs

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The season as ninety days: five meetings or fights, five written pieces, travel, letters, orders; five spans (era, regime, strife, arc, story) and the ending | `2026-12-23-season-time-model_part2.md` to `_part12.md`; part 1 only on `claude/bold-gauss-sswsdx` | Rulings R1 to R33 recorded; the design's days built by #813; spans and ending built (v17 S-cards). Part 12 is the current statement and is otherwise proposed | parts 7 and 8 (turns) are superseded by days |
| Jordan's three kinds of act, adjudicated: keep them, make the slate a plan, no single reconciliation phase | `2026-12-24-season-idea-adjudication.md` | Answered and built with #813; rest proposed | |
| Making the 75 verbs work in play: 25 numbered changes (a court is called, a warrant reaches its officer, regard moves obedience, peace by letter) | `2026-12-23-verb-design/` (8 files) | Proposed input; taken into v17 parts 3 and 4; most cards merged | |
| Time, cost and wiring of all 75 verbs: one day column on the verb row; nine shared wiring faults; one question (are official acts free?) | `2026-12-24-verb-interrogation/` | Input to v17 and #813. The question was answered as free by the approved-for-now build | |
| Collation and adjudication for v17: rulings, verbs, planning inputs, content, time, days design, reconciliation, state for Fable, failures, known reds | `2026-12-24-coordination/00_` to `40_`, `claims.md`, `known_reds.md` | Records. `20_reconciled.md` settles clashes for v17 cards | |
| Ten questions of the ninety-day season, built at the recommended option | `open_rulings/pr813_days.md` | Built, approved for now; being decided (brief section D) | |

## 3. Content

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The content the game lacks, how it reaches play and in what order: event decks, hearings, institutions, orders and Parliament, settlements, custom, leaders, geography and threadwork | `2026-12-23-content-and-events/` `00_head.md` to `11_` | Proposed. **Built from it:** weather, sickness and grievance decks, the season's draw, charters and decrees, memories, seats and electors, names, three ruins (pull requests 860 to 900). **Not built:** threadwork and foreign-power events, the spread card (SPR-1), found things (CLM-3), known by standing (KNW-1), two outside cards (DEC-4) | ED-IN-0517 asks for threadwork events while the threadwork verbs stay held |
| Three open questions there: how far Parliament binds the sovereign; whether the Holy See is the head or above the Confessor; whether Hafenmark is on the sea | same, `00_head.md` section 5 | Open | the built rule (Parliament can block) against the early text |
| Unit roster: armoured foot, hammermen, light foot on the flank; a second weapon costs fatigue and speed | `2026-12-25-unit-roster.md` | Built in `references/troops.yaml` (read); everything an assumption for Jordan | |

## 4. The player's seat and Godot

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| **Gameplay read**: how a season plays from one seat; thirteen ranked gaps (fate of a pick silent; own scenes do not open; a king offered 1,275 to 2,818 rows; no readable names; no map) | `2026-12-25-gameplay-read.md` | Proposed reading. Gap 1 is closed in part by #927 (fates), gap 8 by #813 (days). The rest open | written before #813 and #927 |
| **Interface solutions**: seven rules of the interface; a season screen; person or place, then act, then terms; one scene shape for hearing, duel, battle and inquiry; the map as the person holds it; death and ending; what the engine must hand out; order of work | `2026-12-25-interface-solutions.md`, `_part2.md` | Proposed design; nothing built from it except what #927 overlaps | decision D10 (rooms or panels) |
| **Godot capability review**: what Godot 4.7 supplies by subsystem; rules stay in Python; bespoke work Godot makes unnecessary; seven things the model must send | `2026-12-25-godot-supply.md` | Proposed. Of its section 9 list: (1) what the person learned: **partly sent** since #927 (`account`); (2) the map as held: not sent; (3) keys instead of sentences: partly (#927 sends keyed rows); (4) snapshot and resume messages: not sent; (5) numbers Godot can read: **not fixed** (73 whole numbers of 2^53 or more in `oracle_pins.json`, counted); (6) a message at each choice inside a scene: not sent (`play_surface.py` calls `d.season(choose, None, ...)`, read); (7) streams a scene plays back: not checked | |
| Additive wire change for what a seat is told | ED-GO-0061; `open_rulings/pr927_seat.md` | Built (#927); three assumptions being decided (D8) | |

## 5. Mass battle and movement

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| Movement and routes: four defects; six held questions | `2026-12-25-mb-movement-and-routes.md`, `_part2`, `_part3` (ED-MB-0165) | Four defects built (#923); questions decided by delegation | |
| Movement, formation and frontage audit against Jordan's ten statements, with rulings by delegation and an order of ten landings; four questions held for Jordan | `2026-12-25-mb-movement-formation-frontage-audit.md`, `_part2` to `_part5` (ED-MB-0166, 0167) | Row 2 of part 4 section 6 built (#923), per-cell casualties (#934). Rows 3 to 10 not built. Part 5: what restoring per-cell work takes | ED-MB-0167 overrules part 4's C5 and part of C4 |
| The unit as a network of cells: three links, two new things a cell holds, five rules; four places the model says no | `2026-12-26-mb-cells-as-a-network.md` | Proposed; runs are from before per-cell rolling | distance between contacts and a pincer do not behave as the statements say in its paper model |
| **The v19 mass-battle card** (what decides a battle and how long): five choices (raise thresholds; army holds while a formed unit has not fought; a unit breaks in depth with relief; slower tempo; keep the short shock) and a bar to meet | `open_rulings/running_list.md`, "v19 CARD (mass battle)" | Open; being decided (A8). Needs one Opus critic before Jordan sees it | |
| Per-cell standing, built and held (ED-MB-0168) | `claude/mb-standing` | Held: see `unmerged.md` | rout thresholds; Cannae bar |

## 6. From the audits and the running list

| what it proposes | where | status | conflicts with |
|---|---|---|---|
| The repairs for the twelve most damaging faults, thirteen decisions for Jordan, and ten things "settled unless you object" | `open_rulings/audit/whole-game-audit.md` parts 2, 5, 6 | The decisions are being decided (brief); part 6 is question D13 | ED-WR-0079 (Altonia), A-125, A-20, A-55, A-75, A-81, A-103, A-116 (the critic's list v19 must respect) |
| Three changes that would most improve play; three for stories | `open_rulings/audit/findings_play.md`, `findings_story.md` | Proposed | the two disagree on wounds (audit part 7) |
| Land and food: a fully worked place does not wear, crowds may mend, no self-recovery, riot cost separate, each storm costs alike | running list "LAND TRIAL DONE"; `claude/trial-worked-upkeep` | Proposed from a trial; being decided (B1 to B3) | invented storm floors (H-08) |
| Food yields: both foods x1.5 and places keep themselves in ordinary repair | running list "Realm decline" | Proposed; the critic preferred a rule to a tuned number; being decided | |
| Who hears requests when the King is away: any member of Parliament whose seat covers the land sits for them (recommended) | running list "From HEAR/2" | Design card owed; being decided (B4). Later figures weaken the case (the King does decide in seasons 6 to 8 on the merged tree) | changes who holds power |
| Card owed: the same men as two units against one wins 0 to 5% or 100% depending on shape | running list "Per-cell standing HELD" | Owed; nobody on it | five red partition tests |
| Cards owed: R30 (ending told per person), R31 (terms accept sentences) | running list | Owed | |
| Jordan's answers owed a card: the accused may cite papers (and `world_q.proofs` reads 0 when the opponent is the actor); a peace binds only its parties; do not offer to hide nothing; do not tell a person what you know they saw; a battle on the road against one army turning back; do yields cover arrest and self-defence | running list | Owed (last two also being decided) | |
| Holonic 25.1 "three licensed clocks" disagrees with AX-5 since the card draw was built | running list | Text change owed | |
| Season speed: a v19 item | running list (#813) | Owed; being decided (D11) | |
| Test caps: retire or raise; one pruning pass | running list | Owed | Jordan's 23 November ruling |
