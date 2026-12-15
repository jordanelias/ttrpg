# Opus check of PROPOSAL_v16_approach.md (workplan v15 improvements and the PR #682-687 fold)

## 1. Verdict

The proposal does not address everything found, and three of its eight changes are unsound as written: its direction is right (observers before mechanisms, one edit at the owner before new apparatus, unowned clauses named or cut), but the track re-cut (B4) leaves one of the five merge-order cycles intact and lengthens the critical path; "wave 0" (B2) mixes slate-touching hash movers into a step it calls single edits and sets no position relative to T0 and S-R08; and the new definition of "closed" (B3) is a change to a Jordan rule (P8) presented as a maintainer change, and its chain instrument cannot see the regard links four of its six chains depend on. About 45 of the 72 findings below are not addressed or are addressed too weakly; most are small card-text defects, but eight matter (section 2a). [CONFIDENCE: high on the cycle, the regard blindness and the ordering conflicts, each checked at the file; medium on the completeness of the matrix, which groups about 150 report lines into 72 rows.]

Evidence marks: **(mine)** = I opened the file or ran the read-only command in this pass; otherwise the source report is named and was not re-run.

## 2. Coverage matrix

Status: **NOT** = not addressed; **WEAK** = addressed too weakly (why given); **OK** = addressed (where). Proposal sections: A, B1-B8, C1-C4, D.

### 2a. The eight NOT/WEAK rows that matter most

| # | finding (source) | status | why it matters |
|---|---|---|---|
| 1 | Regard is computed when read and never written (`queries/person_q.py:990`, mine), so dues, sentences and judged deeds leave no Event and no `causes[]` entry (S-R07 F1) | NOT | B1's fix ("who emits `stance.moved`") and B3's chains through `causes[]` both rest on an Event that read-time regard never makes. Both instruments stay blind to the links they were chosen to see. |
| 2 | c3 and R01.motion form a merge-order cycle: B51.21 (c3) "lands with B51.12" (motion); B51.15 (motion) waits on "B51.20's build" and B50.02 (c3) (`git show 81e389745:...v14_part4.md` lines 58, 64, 332, mine; XCHECK 1c) | WEAK (B4 claims to break every cycle) | B4's moves (law = c2 + c3; B51.13/.14 to one owner) leave it as law ⇄ motion. #684's BR-2 adds a second motion-after-c3 edge (B51.06 read after S-R04.c3.01). |
| 3 | B98.88 against §1.2 pt 1: with the scruple rule armed, 46 of 46 cast refuse `forge`, so B98.88's own rule ships nothing, which the gate rule forbids; no position edits the `refusable` list (S-R06 B4-4, B4-5; FABLE B.4, E.R) | NOT | Two of the plan's own rules collide; the R-06 slice cannot close as written. |
| 4 | GO.04's fallback (oracle mix to SHA-256) edits `engine/dice_engine/draw.py` and `state/ids.py`, moving every seeded hash, with no write set and no closer (S-R09 B4-1) | NOT | The largest hash mover in the plan has no owner under §1.3 (b), (c). |
| 5 | T0.02's arcs reading calls `read_arcs` with `on_thrust` defaulting to `None`, which reads false for every person, so T0's base is 0 by construction and every closer's delta against it is vacuous (#684 H6, `harness/arc.py:49-53`) | NOT | An observer defect in the trunk itself, missing from B1's list. |
| 6 | `decision_spread`'s common set has size 2 at every referent, so R-06.d's margin (367 vs 357 of 516) sits inside the noise band and `--signatures` cannot report a violation (#685 F6, defect 7) | NOT | Another blind observer, on a conjunct that already reads "holds". |
| 7 | Two of the proposal's wave-0 items are owned by S-R08's slate repair first: new `occasion_answers` rows, and SCPC-1's edit to `decision/options.py::opening_set` (v15 §1.4.9 :85-91; #687 SCPC-1 "Depends on: S-R08's slate repair merged") | NOT | Wave 0 as placed contradicts the plan's serialisation and reads a baseline still swamped by `oblige` (48-60% of acts, S-R08). |
| 8 | Pause and zoom between scales: the requirements header says the loop implements none of the transitions (FABLE E.S, F) | NOT | NERS S names "pauses correctly", and Jordan set the nine for a NERS-compliant game. C1's two proposed requirements omit it. |

### 2b. The rest, grouped by source

| # | finding (source) | status | where / why |
|---|---|---|---|
| 9 | `stance.moved` has one emitter, `forgive` (`verb_table.yaml:794`, mine) | OK | B1, B2. The fix direction is questioned in §3 B1. |
| 10 | The aperture counter reads `Receipt.field == "stance"` (`aperture.py:601`, mine); the loser's receipt is labelled `body`; winners' are `stance`, so it can read above 0 for the wrong side (S-R07 F2) | WEAK | B1, B2 name the line, not the wrong-side reading; a relabel alone would pass on winners. |
| 11 | "Regard fixed at build" is false (769 of 7,310 pairs move; S-R07) | OK | B5. |
| 12 | S-R07 F3: a told claim differing from the teller's own reads above 0 at the control (16 of 26) | NOT | Not in B1. |
| 13 | Losers of a duel, an argument, a case or an election leave no mark; "relationships" reach at most 4 of 86 (S-R07) | NOT | Not in B7. |
| 14 | `rival_gain` deleted by S-R05.01 and flipped by B98.16 (S-R07 B4-1) | NOT | Breaks §1.4.9 :88. |
| 15 | `_eff_succeed` edited by B32.33 (R07.ch) and B37p.03 (c2) (S-R07 B4-2) | WEAK | B4 moves B37p.01, not the shared function. |
| 16 | R07.ch and R07.fi hot-key lists omit four and three keys their positions edit (S-R07 B4-4) | NOT | — |
| 17 | B98.17, .89, .94 carry "ship nothing" rules against §1.2 pt 1; B98.94 is realm-inert by its own record (S-R07 B4-7) | NOT | Same class as row 3. |
| 18 | The temperature falsifier (`test_cr17`) reads a two-verb set and goes green with no slate repair (S-R08) | OK | B1. |
| 19 | B43.11 leaves 1 of 8 spine worlds answering both ways (S-R08) | OK | B5; D lists the contradiction with #683 F-03a. |
| 20 | S-R08.02's owner is a `narrows:` roster row, not `options.py`; no occasion named (S-R08 B4-5) | NOT | — |
| 21 | S-R08.03's `tend`, `retain` are cells, not occasions (S-R08 B4-6) | NOT | — |
| 22 | B47.04 depends on cut B47.03 and orders rival acts, not choice ties; the zero-tie clause has no owner (S-R08 B4-1 to B4-3) | NOT | Not in B7. |
| 23 | Removing `oblige` sends its share to `move` (2 of 82 execute); nobody owns the destination (S-R08) | NOT | Not in B7. |
| 24 | S-R08's five falsifiers are reachable only separately; 24% needs near-removal of `oblige` (S-R08) | NOT | — |
| 25 | B51.17's gate assumes `occasion_steps` 0.0; it ships 4.5 (S-R08 B4-7; XCHECK 2b) | NOT | — |
| 26 | `score_parts.py` in R08.in's write set has no production caller (S-R08 B4-8) | NOT | — |
| 27 | S-R03.02 does not load; a new Failure-band kind is needed; collides with S-R02's `admission_weight` (S-R02_03 defects 1, 2) | OK | B5, B4. |
| 28 | R-03.c "holds today" is false (1 of 7 fails); `test_scene_sequence.py` is not in T0's write set (S-R02_03 defect 8) | WEAK | B5 says R-03.c does not hold; no owner named for the red. |
| 29 | R-03.a's argv names three tests none of which observes the conjunct (S-R02_03 defect 9) | NOT | — |
| 30 | B36.09's realm falsifier reads 0 by construction (S-R02_03 defect 10) | NOT | Not in B1. |
| 31 | H-943 (delay or denial) held for Jordan, absent from §7 (S-R02_03 defect 11) | WEAK | C3 poses it without the ladder; #684 BR-4 routes it to S-R03.01's design item first. |
| 32 | "Scar" is not a term of the choice (`choose.py:1099`, mine) | OK | B1. |
| 33 | B98.08's cap leaves 82 of 86 at count 2; the fork text left the flip to Jordan and v15's adoption decided it (S-R02; #685 defect 2, note (b)) | NOT | #685 asks the fold to name this conflict. |
| 34 | B98.15 is conditional on B49.06 (b), not landed; no bodily act is ever a first pick (S-R02) | NOT | — |
| 35 | `aim_gain` in two slices (S-R02.01, B98.14) | OK | B5. |
| 36 | R02.ch hot keys omit `scar_lean_floor`, `scar_vindication`, `scar_hold`, `scar_primary_mass`; `scar_hold` is then exposed to S-R05's deletion (#685 defect 3) | NOT | — |
| 37 | "A person continues his own line" has no owner | OK | B7. |
| 38 | Hunger to petition has no owner | OK | B7. |
| 39 | #683 F-20a says S-R01's falsifier (2) addresses hunger to a gathering; S-R01 shows it cannot (`dearth` has no emitter, "precedes" is time, not cause) | NOT | D lists one PR contradiction (B43.11), not this one. |
| 40 | Strand conclusions: no position raises them (S-R01); `concludes` lists `covenant.offered` and `dispensation.issued`, so at 8 seasons the line is already met by unanswered offers (#684 F14, H4) | WEAK | B7 treats it as "no owner"; the defect is also in what counts as a conclusion. |
| 41 | S-R01's story count can pass on the three control shapes; "above T0's count" has no T0 reading; three counters answer "a story" (S-R01 F1, R5) | NOT | Not in B1. |
| 42 | B36.01's `weather` arm equals the shipped value; B36.04's `CLOSE_CELLS` counts openings as closes; B36.06 says `anchor_of` names the subject, it names the actor (S-R01 defects 1, 7) | NOT | Not in B5. |
| 43 | B38.71 (readers) depends on B38.57, .64 (motion) while §1.4.9 forces readers first (S-R01 defect 3) | NOT | A cycle edge B4 leaves in place (§3 B4). |
| 44 | B51 position texts gate each dial "at control" while the card says "built on"; an executor reading the FORK text meets the opposite instruction (S-R01 defect 6) | NOT | A class affecting every carried v14 row. |
| 45 | 5 of 9 seat verbs read 0 via a seat; R-04.a's pass rule (per seed, pooled, 2 of 3) is unwritten (S-R04a) | NOT | — |
| 46 | c1's two-policy falsifier cannot separate a seat's power from any person's choice (S-R04a; FABLE B.6) | NOT | Not in B1. |
| 47 | c2d's death control reads 0 only until c5 or c6 deaths land (S-R04a B4-6) | NOT | Not in B1. |
| 48 | `succession.claimed` rests on one authored king dying (S-R04a) | NOT | Matters for B3's "death -> claim -> grudge" chain. |
| 49 | B98.32 reuses a v14 handle for the opposite change; `management_orders` is `[BLOCKED: CONTENT -- CL-MGMT's list, A-104]` (`rosters.yaml:1767`, mine) with no realm line | WEAK | B2 lists it as a single edit; it is Jordan's content under a reversed handle. |
| 50 | Two owners of the oracle-pins files; c1 ⇄ COUNT via B41.06 | OK | B4. |
| 51 | B32.14, .21, B98.60 hang on deferred rows; B23.08, .10 on B23.05; 40 unplaced targets (XCHECK 1b) | OK | B5, B6 (count overstated, §4). |
| 52 | 26 cross-track edges no rule enforces (XCHECK 1d), e.g. B28.06/.37 (c5) on c3, B37.16 (c2d) on c5, B98.92 (R09.engine) on c3, B39.37 (S-R06) on c1 | NOT | B4 treats only the five cycles; B6 only unplaced targets. |
| 53 | 34 two-track function candidates: `_eff_march` (c4, c6, c4w, plus c5 per card), `_eff_give`, `contest_input` (four tracks), `matter()` (c5 and c2d) (XCHECK 1e; S-R04d B4-6) | WEAK | B4's merges absorb some; c5 and c6 on `_eff_march`, c5 and c2d on `matter()` remain. |
| 54 | `open_case` refused on scope; nothing docketed (S-R04b; #687 SCPC-1) | OK | D (SCPC-1), with an ordering conflict (row 7). |
| 55 | "An inquiry ends": 0 `concluded:` claims against 63 `conclusion.reached`; H-497 is named by no row; B44.02's gate reads `{None: 20}` today (S-R04b) | NOT | Missing from B7's unowned clauses. |
| 56 | c7's two test files pass 17 before any work | OK | B1. |
| 57 | S-R04.c3.03's first clause is already true; S-R04.c7.01's owner file is wrong; the `research` control is not 0; H-944 is two rows (S-R04b B4-3, -4, -6, -9) | NOT | Not in B5. |
| 58 | `war.declared` already fires (2/1/2); the war clause is idle | OK | B5. |
| 59 | The retreat has no owner; S-R04.c4.02 would delete `field_aftermath` and `_withdrawal` | OK | B5, B7, B1's rule. |
| 60 | No lord raises an army: no realm falsifier names `army.recruited`; B22.33 makes armies a build install, not an act (S-R04c) | NOT | — |
| 61 | Named persons never mend: the mend loop runs over ration rows (`loop/matter.py:833`, mine) | OK | B2; already placed as B37p.05 in c5, which the proposal does not say it moves. |
| 62 | c5's lines: `fight` passes with no challenged man; "wounded" undefined; the c5 accept line is already true at seeds 1, 3, 4 by seasons 2-5 (S-R04d; #684 H2) | NOT | Not in B1; D does not list the H2 contradiction with S-R04d's seed-0, 2-season reading. |
| 63 | c6: `transfer.made` counts any transfer; the `valley` test passes while the valley empties; the hunger-death line runs backwards on the fixture (S-R04d; #683 F-19) | WEAK | B1 names only the direction. |
| 64 | B11F1.08's gate names orphaned `09d331a`; B98.29, .31 read on retired HZ-B; c6 merges "any" though it edits `choose.py`, `options.py` (S-R04d B4-1 to B4-3) | NOT | — |
| 65 | The grid half of R-04.c5 has no owner | OK | B7. |
| 66 | S-R05: S-R05.05's revert names no separable commit (squash `81e3897`); S-R05.03's blast radius and "two report functions"; S-R05.04's "13" is at most 9; `Act.changes` has readers; `Rung.dates/sites/records` needs a Layer-1 edit to match code (§0.05) (S-R05 B4) | NOT | — |
| 67 | The verb ledger's LIVE set is a seed-0 snapshot; nine rows cross the line at seed 1 (S-R05; FABLE C.4) | NOT | — |
| 68 | Dead threadwork: strike S-R05's "threadwork reaches a season", the thread falsifier and `coherence.changed`; hold `knot`, `thread_read`, the new thread rows from §2's deletion test (FABLE G4) | WEAK | C2 asks hold or delete; the card edits that follow either answer are not stated. |
| 69 | S-R06: three vectorless guard cohorts (R-06.e 83 of 86); a refusal leaves no trace; B98.12's gate test does not exist and no realm line reads `conviction.moved`; B38.14 collides with `FACTION_CREED`; S-R06.01 names the wrong file (S-R06; #685 defect 6) | WEAK | B5 says R-06.e is false; owners and the rest are not given. |
| 70 | `argue` reads one pool for 21 actors; the riders (Godot bit-exactness, MB calibration) serve other requirements; R09.mb's write set omits files (S-R09) | WEAK | D notes the #686 placement tension only. |
| 71 | #686 G1 (`_arc_of`) must land after T0 (B52.05, .06) and before B19.67; F-1 (envelopment shock) and F-2 (high ground) are two new `needs_jordan` rows; the shock is untraced (G4) | WEAK | D puts G1 in wave 0 with no position against T0; C omits F-1, F-2. |
| 72 | PR housekeeping: #682 closes H-350, so S-R04.c5.04 leaves the plan; #687 SCPC-2 (a spoken lie never brings its false item to the sitting); #684 F13 (staffing reads as strife; `strife_kinds` not a hot key), H5 (narrow `revoke`'s formation, do not widen authority), F2 (new evidence for the plot terminal: `conspire` about 1 act in 10, no reader); J1 option B needs a third walk value (`larder.py` accepts only `first`, `through`) and waits as S-R04.c6.05; adopting v16 retires v15 in the same commit (CLAUDE.md §2) | WEAK | D's table would catch SCPC-2, F13, H5 generically; it names none of these, nor v15's retirement. |

Scope rows FABLE raised (procedural generation, settlement economy, character creation, an end of a run, saving, onboarding, P-01..P-15 under dead threadwork): C1 covers the first three and an ending; saving, onboarding and the canon consequence are not mentioned (WEAK; all Jordan's).

## 3. Soundness of B1-B8 and D

**B1, observers first.** Follows the evidence; I confirmed four of its six cites (`verb_table.yaml:794`, `aperture.py:601`, `TERM_NAMES`, `unit._friction` written at `orchestration.py:835,837` and read nowhere in `modules/` or `engine/`). It is not a guard in disguise so long as it stays a card-writing rule: CLAUDE.md §0.1 pt 2 applied before the build, with the planted positive run once and quoted, not kept as a test (§0.1 pt 3). It turns into one if anyone builds a checker that each card carries a validated observer (§0.1 pt 5 forbids that). Three faults:
- The list misses at least ten blind observers (rows 5, 6, 12, 30, 41, 46, 47, 55, 62, 63).
- "Never revert the mechanism" needs a bound: one observer-repair round, then §1.2 pt 4 applies. Without it, B1 is a standing exemption from Jordan's "nothing ships inert" (CLAUDE.md §0.2, RULED).
- The `stance.moved` repair points the wrong way. Adding emitters is a hash mover that changes the game's log to suit an instrument, and it still cannot reach dues, sentences or judged deeds, which are read-time (row 1). The observer should read regard itself: `RegardParts` per pair, season against season, on the pairs a mechanism touched. That is an EQUAL harness edit.

**B2, wave 0.** "Refine before you build" is the right rule (CLAUDE.md §0). Four faults:
- **Position.** No track merges before T0 (§1.4.3 pt 1), and today's base is red (R-03.c, `test_cr27_lie`). Wave 0 after T0 makes T0's L and D base and its re-recorded pins stale on arrival; "re-read the baseline" then means a second base. The plan's own fix is to put wave 0 inside T0, so T0's one closer re-records once (§1.3 (b)).
- **Pin rule.** Five of its eight items are movers (`verb_table.yaml:794`, the mend loop, new occasion rows, `management_orders`, `_arc_of`). §1.3 (c) lets a track read, never re-record. A wave with movers needs a named closer, and the proposal names none.
- **Owner order.** Occasion rows and SCPC-1 sit behind S-R08 (row 7), and a re-read before the slate repair is confounded by `oblige`.
- **"Single edit".** `management_orders` is Jordan's blocked content (row 49). The need row is B11F1.08, a multi-file item behind a dead gate (row 64). The mend loop is B37p.05, already placed in c5. `_arc_of` fixes three readers.

So "if the realm moves, re-cut" also conflates two things: cycles are edges in plan text, and no realm reading changes them.

**B3, redefine "closed".**
- **Whose call.** It is a change to the stopping rule, which v15 marks (J) (§1.5, P8 row :162). Fable marked the same recommendation "(Jordan: it raises the bar the plan set)" (G6). The proposal lists it as a maintainer change.
- **What the instrument can see.** Read through `causes[]`, four of the six chains have a link the instrument cannot see: "verdict -> regard -> later choice", "loser's regard", "later duel" (a choice's scoring terms are not causes) and "grudge" where it is a dues reading (row 1).
- **What it costs.** The chains cross slices, so a slice's close waits on others' merges, which is more serialisation. "Death -> claim" in 2 of 3 seeds rests on the king's authored age (row 48).
- **What survives.** "Above 0 in 2 of 3 is a floor, not proof" is sound. A chain followed by hand at one seed and recorded in the commit is a reader's discipline, not a ceremony. It needs a regard-delta reader beside `chronicle --chains` and Jordan's word.

**B4, re-cut along chains.** Against XCHECK 1c:
- **Broken:** c2 ⇄ c3 (merged into the law track); c1 ⇄ COUNT (B41.06 into c1; `oracle_pins` is already in §1.3 (b)'s re-record list, so no new pin class); R07.ch ⇄ c2 (B37p.01 into c2; B32.33 → B32.14 is then one-way).
- **Broken only in part:** R01.readers ⇄ R01.motion (B51.13 into motion clears it, but B38.71 still needs motion's B38.57 and .64 while readers merges first, row 43).
- **Not broken:** c3 ⇄ R01.motion (row 2).

The cut also creates serialisation:
- **The slate track.** It bundles S-R08's slate repair, which must merge second and gates every track touching `choose.py`, `options.py` or `questions_for`, with S-R03.01 (design first) and S-R02's flips. Under "one PR per track" the earliest gate now waits on a design.
- **The memory track.** It inherits "close after S-R04" for S-R06.
- **The order that results.** It is close to a chain: T0 → slate → motion ⇄ law → war (after law, c6, R09.mb) → memory → S-R05.

The cheaper repair is the one XCHECK and Fable name: move single rows or let a track land in two PRs. Concretely:
- B28.03 or B98.58 to one side of c2/c3;
- B51.13 and B38.71 to motion;
- B51.21 to motion (it "lands with B51.12");
- B41.06 to c1;
- B37p.01 to c2.

That breaks all five cycles without merging tracks [ASSUMPTION: no further edge among these rows; XCHECK read `DEPENDS ON` lines only]. The six-or-nine question is Jordan's (C4; his adoption words were "nine parallel slices as per the nine requirements"), and B4 is written as a change, not a question. Under any re-cut, the amended A-114 (one closer flips its own row) needs restating for tracks that carry several requirements.

**B5, text corrections.** Sound and needs no ruling. I confirmed that B98.44 and .53 are `BLOCKED` at `81e389745` (headings at `v12_part44_cont.md:226,311`). Two errors (§4), and about 25 omissions (rows 14-17, 20-22, 25-26, 29, 34, 36, 42, 44, 57, 64, 66, 69).

**B6, the unplaced dependencies.** Sound; overstated count (§4); silent on the 26 unenforced edges (row 52).

**B7, unowned clauses.** Sound; incomplete (rows 13, 22, 23, 55, 60, 69).

**B8, noise band and 4-season reading in T0.** Sound. Both baseline files exist (`baseline/aperture_2seasons_seeds012.txt`, `aperture_4seasons_seeds012.txt`, mine), and T0.02 already prints the spread. One addition: the "0 today" controls were read at 2 seasons and seed 0 (#684); each needs a re-read at its line's horizon.

**D, integration.** Sound:
- the dedupe key (#683 §7 (c));
- merge commits, so `FORK:` shas stay reachable (§1.4.4);
- recording J1 and the threadwork ruling before any file dies;
- "each folded finding lands as v16 text";
- #682 before T0 (T0 trims `hole_register.yaml` afterwards).

Faults:
- "EQUAL on the realm" for #682 is unverified here [GAP: description only]; an `arms_kinds` re-rank moves any realm in which a duel is fought (#684 records duels at seeds 1, 3, 4).
- Wave 0's PR items have ordering conflicts (rows 7, 71).
- The contradiction list is incomplete (rows 39, 40, 62).
- v15's retirement in the adopting commit is missing (row 72).
- C omits #686's two `needs_jordan` rows (row 71).

## 4. Factual claims checked

| claim | result |
|---|---|
| A: the six kept devices are ones "Fable's check found each sound" | Overstated. Fable named four (T0, the realm line beside a control, the verb ledger, nothing ships at control; FABLE A). It did not judge "merge commits only". On "closers re-record the union" it wrote "it cannot make the pinned state a meaningful one" (D.3). |
| B1: `stance.moved` declared by `forgive` only, `verb_table.yaml:794` | True (mine). |
| B1: `aperture.py:601` counts the wrong label for losers | True that it counts `c.field == STANCE_FIELD` (mine). The `body` label of the loser is the reader's (planted fold). |
| B1: "scar" not a term of the choice | True (`choose.py:1099`, mine). |
| B1: B19.68's control varies `unit._friction`, read nowhere | True (mine; #686 agrees). |
| B1: c7's files pass 17 before any work | True per S-R04b (17 passed); not re-run. |
| B2: `management_orders` empty, `rosters.yaml:1761-1769` | True (mine), but marked `BLOCKED: CONTENT`, so "single edit" is wrong. |
| B2: mend loop skips weight-1 persons, `matter.py:826-846` | True by reading: the loop runs over `sub.draw.rows` (mine). |
| B2: no `occasion_answers` row names petition or need | True (mine). `petition_held` exists, answered by `transfer`, `open_case`; no row answers with `petition`. |
| B4: the five cycles | Match XCHECK 1c. I confirmed c3 ⇄ motion's edges myself. The claim that the re-cut gives "each cycle's edge to one owner" is false for that pair. |
| B5: "`scruple_temper` appears nowhere in v14" | True but misleading. The setting is `scruple_temperature` (`fixtures.py:1040`, mine; S-R06 B4-9), so the correction is a rename on the card. |
| B5: B43.11's owner "is the pick, not the roster row" | Overstated. S-R08 shows the two answers are acts of one scene, and tags why the second forms as `[ASSUMPTION ... I did not trace]`. |
| B5: B98.44, .53 BLOCKED, not "drafted and on" | True (mine). |
| B5: "0 wars as today" false (2/1/2) | True per S-R04c and FABLE's re-run. |
| B6: "the 40 dependencies on unplaced rows" | Overstated. XCHECK: 8 target `B98.99` (a cut close) and 3 target cut pointer rows, so about 29 need a decision. |
| B8: a 4-season baseline exists | True (mine). |
| C2: "plan 1.2 pt 1 deletes anything without justification" | Misattributed. §1.2 pt 1 is the gate rule. Deletion without justification is CLAUDE.md §0.2's ruling, carried out through v15 §1.2 pt 5, §2's deletion test and S-R05.06. |
| D: seven proposal files | True (#683 2, #684 2, #685, #686, #687). |
| D: #682 EQUAL on the realm | Not checkable here [GAP]. |

## 5. What the proposal should do differently, ranked

1. **(Jordan) Put B3 to him as a ruling, with an instrument that can see regard.** Evidence: v15 §1.5 marks P8 (J); FABLE G6; `person_q.py:990`. *For the game:* a slice closes only when a story a player could follow ran, and the regard links in it are read from regard, not from an Event that is never written. *Maintainer half:* specify the reader (`chronicle --chains` plus a per-pair `RegardParts` delta).
2. **(Maintainer) Repair B4's arithmetic before offering it.** Move rows, not tracks: B51.21 and B38.71 to motion, plus the other four moves in §3. Do not bundle the slate repair with S-R03.01. Print the partial order that results. *(Jordan: the track count, C4.)* Evidence: rows 2, 43; v14 B51 lines 58, 64, 332. *For the game:* the merge train has an order, and no track's realm line reads 0 for want of a sibling.
3. **(Maintainer) Make wave 0 a T0 extension.** Wave 0 should hold the EQUAL observer repairs plus at most the one-owner movers that touch no S-R08 surface (the mend loop as B37p.05, moved from c5). T0's closer re-records once. The occasion rows and SCPC-1 go immediately after the slate repair; `_arc_of` goes at R09.mb's head after T0; `management_orders` leaves wave 0 (Jordan's content). Evidence: rows 7, 49, 61, 71; §1.3 (c); §1.4.3 pt 1. *For the game:* every later reading starts from one true base.
4. **(Maintainer) Complete B1 from the table, and bound it.** Add rows 5, 6, 12, 30, 41, 46, 47, 55, 62, 63. Allow one observer-repair round, then §1.2 pt 4 applies. Read regard rather than adding `stance.moved` emitters. *For the game:* working mechanisms are not deleted by blind counters, and inert ones are not spared by endless observer work.
5. **(Maintainer) Add the self-contradictions the plan's own rules forbid.** Rows 3, 4, 14, 15, 17, 36, 52, 53. *For the game:* R-06 and S-R09 can close at all; no unowned hash mover lands.
6. **(Jordan) Complete C.** Add #686 F-1 and F-2; the B98.08 scar flip conflict (#685); pause and zoom between scales (NERS S); saving and onboarding as scope. Run H-943 through the ladder first: #684 routes it to S-R03.01, whose design may settle it. Say that the thread rows' card edits follow either answer to C2. Evidence: rows 8, 31, 33, 68, 71.
7. **(Maintainer) D's fold duties.**
   - Retire v15 in v16's adopting commit, with its `FORK:` row, an adoption ED and `CURRENT.md` (CLAUDE.md §2).
   - Drop S-R04.c5.04 after #682.
   - Carry J1 option B as S-R04.c6.05 with the third walk value it needs.
   - List rows 39, 40 and 62 as contradictions to re-read at the line's own horizon, not settle by text.
8. **(Maintainer) B5, B6 hygiene.** Rename `scruple_temper` to `scruple_temperature`; count about 29, not 40; add the omitted text defects from the table.

The proposal is right, as I checked, on:
- keeping T0, the control arm, the verb ledger and nothing at control;
- the six B5 corrections I verified;
- using #683's dedupe key;
- merge commits;
- recording J1 and the threadwork ruling before any file is deleted;
- moving B41.06 and B37p.01;
- flagging the B43.11 contradiction.

## 6. Order of work

The proposed sequence (observers → wave 0 → re-cut → chain closes; #682 before T0, merge #683-687, then v16) has the right first and last steps and a wrong middle.

- The re-cut is plan text and does not depend on any realm reading.
- Wave 0 cannot precede T0 or the slate repair for half its items.

A sound order:

0. **The one dedupe table.** It covers the nine reports, XCHECK, FABLE and #683-687, keyed by (owner file::function, wrong observable). Re-derive B1, B2, B7 and the cycle list from it.
1. **Jordan rules on B3 and C4**, with C's other items, which this order runs in parallel.
2. **#682 lands, #683-687 merge** with merge commits, and v16 is written. v16 retires v15 and the seven files in one commit.
3. **T0 with the observer repairs inside it**, then the baseline, the noise band and the 4-season reading.
4. **S-R08's slate repair**, then the slate-touching single edits.
5. **The tracks.**

**The one thing that must happen first is step 0.** The proposal's lists were drawn before the PRs were folded, and four PR findings change them:
- #684 H6 adds a blind observer in T0 itself;
- #684 BR-2 adds a motion-after-c3 edge to the cycle B4 leaves;
- #687 SCPC-1 must follow S-R08;
- #686 E1 must follow T0.

Writing v16 from the unfolded lists would carry those errors into the plan.

[GAP: I did not open all 329 placed rows, the PR #682 diff, or #683's work orders (Part 2 §8); no realm season or pytest file was run, by instruction.]
