# Contradictions among the source rows, and what is owed on adoption

Counts per disposition, the top ten clusters and the critique of APPROACH_v16_r2.md are in `HARMONISED_NOTES.md`, next to this file.
Each X-id below is tagged in the `contradiction` column of `HARMONISED.tsv`.
RUN means the source executed the engine or a test and quotes the output. READ means it read code, plan text or a register.
"Jordan's?" is decided by working through CLAUDE.md §0's five-step ladder first.

---

## X-01 B43.11: is the writ still answered twice? (H217)
- **Claim A:** #683 F-03a (p683a:300) says B43.11's falsifier observes the failure "Yes, exactly". READ.
- **Claim B:** the S-R08 reader (R-S-R08-3, -4) ran B43.11's edit and found 1 of 8 spine worlds (seed 5) still gives both answers, on both arms, confidence high. RUN.
- **Resolution:** take the run.
  - B43.11's falsifier fails on its own edit.
  - Trace the second answer-former before writing the line; S-R08's note says why it was not traced.
  - compliance.withheld stays in ED-IN-0316's opens list (DR-compliance).
- **Jordan's?** No.

## X-02 accept and the duel (H148, H149)
- **Claim A:** #684's H2 and DR-F3F4 say "accept, then a duel" is already true at seeds 1, 3 and 4 by seasons 2 to 5, so the c5 line is vacuous. RUN (seeds 1 to 4 at 8 seasons; seed 0 never run, per #684's note).
- **Claim B:** v15:384 and the S-R04d reader (R-S-R04d-1) say accept is formed 1 and attempted 0 at seed 0, 2 seasons. RUN.
- These are different horizons and seeds, so the two runs do not refute each other.
- **Resolution:**
  - Re-read at the line's own horizon (4 seasons, seeds 0 to 2).
  - Rewrite the c5 line to observe a duel's ending, cited by a later non-deposit Event, with no challenge accepted twice.
  - Give accept's effect one owner: S-R04.c5.01 or S-R08.03, with the other cross-referencing.
- **Jordan's?** No.

## X-03 Does hunger cause the gathering? (H043)
- **Claim A:** #683 F-20a (p683a:325) says S-R01 falsifier (2) observes hunger: "Yes". READ.
- **Claim B:** the S-R01 reader (R-S-R01-21, -13) says dearth has no emitter (season_spell_draw ships `()`), "precedes" is time not cause, and hunger was not observed at 2 seasons. READ plus grep, with a 2-season reading.
- **Resolution:**
  - Take S-R01: the emitter's absence is checkable in the tree.
  - Rewrite the falsifier to read a cause (causes[] reaching the hunger), not an order in time.
  - Re-run at 4 seasons.
- **Jordan's?** No.

## X-04 Direction of R04.c3 against R01.motion (H035, H108, H127)
- **Claim A:** APPROACH B4, #684's BR-2, OC-1 and OC-2 order c3 before motion.
  - B51.15 waits on B51.20 and B50.02.
  - BR-2's B51.06 waits on S-R04.c3.01.
  - BR-1 step 4 merges after B28.09.
- **Claim B:** #687's SCPC-2 (p687:105) says it should "serialise after R01.motion" if proceeding_input hands `_items_of` the act. R-XCHECK-5 found a c3/motion cycle.
- All READ. I checked by hand: sigma.py:1942 holds the ERA/REGIME/STRIFE constants; proceeding_input is at :2193 and reads them at :2218; `_items_of` is at :2086 and is called from the Present builder at :2152.
- SCPC-2's edge is a same-file serialisation on sigma.py, so its direction is free.
- BR-2 is a read-gate: it lands behind nothing, and only S-R01's close must not delete B51.06 for a 0 reading.
- **Resolution:** c3 first, then R01.motion. SCPC-2 (S-R04.c3.07) lands inside c3, and R01.motion rebases on it.
- **Jordan's?** No (ladder step 5).

## X-05 Placement of R09.mb (H231, H233)
- **Claim A:** #686 (p686-Pa) keeps R09.mb merging before R04.c4, with its pin boundary at S-R09's close. READ.
- **Claim B:** the S-R09 reader (R-S-R09-13) says GO.03, GO.04, B19.67, B19.69 and B98.92 are idle for Jordan's sentence. READ.
- **Resolution:**
  - Keep the placement (ladder step 1: v15 §4; step 3: #686).
  - The card adds "also moves R-04.c4" and a FIRES realm line (R-S-R09-8).
- **Jordan's?** No.

## X-06 Who owns aim_gain (H053, H054)
- **Claim A:** #685's W3 and D4 put aim_gain in R02.ch (S-R02.01). READ.
- **Claim B:** v15 places B98.14 in S-R06 (R-S-R06-13: inert at 0.0; when on, only org goals lean). The reader's figures are RUN.
- **Resolution:** one owner, in R02.ch. S-R06's card cross-references it with "also moves R-06".
- **Jordan's?** No (§1.2 pt 7: a position sits in one slice).

## X-07 The c4 war line (H135)
- **Claim A:** v15:383's control, "the hostility rows removed, 0 wars, as today". READ.
- **Claim B:** #684's H1 and the S-R04c reader (-9, -10, -14) found war.declared already above 0 today. RUN.
- **Resolution:**
  - Gate on field.won plus field.lost, with field.unopposed in the control.
  - S-R04.c4.01's hostility has no reader: re-aim it or cut it.
- **Jordan's?** No.

## X-08 Hunger deaths and famine_loss (H163)
- **Claim A:** v15's c6 line, "hunger deaths above 0 with famine_loss on (control: off, 0)", and #684's H3 amended line. READ, with H3 partly RUN on seeds 1 to 4.
- **Claim B:** the S-R04d reader (-10, -19) says the shipped 0 kills a short cohort whole (17 of 17), and deaths occur with it off (12 to 13 at 8 seasons). The direction is inverted. RUN.
- **Resolution:**
  - Re-run both arms on the realm at 4 seasons, seeds 0 to 2.
  - The line reads survivors and body, not deaths.
- **Jordan's?** No. The famine values are authored content under D-19 (v15:35).

## X-09 Revoke: narrow or widen? (H084)
- **Claim A:** #684's H5 and #683's WO-02 narrow it: revoke formed at peers and at vacant seats should not form. H5 is RUN (seeds 1 to 4); WO-02 is READ.
- **Claim B:** v15 composes revoke with B32.21 and B98.60, which widen it. READ.
- **Resolution:** H5 governs. B32.21 sits on the deferred B32.19 (ladder step 1).
- **Jordan's?** No.

## X-10 Retry after refusal, H-943 (H066)
- **Claim A:** the S-R03 reader (R-S-R03-4) reads H-943 as a Jordan RULING (delay against denial). READ of the register.
- **Claim B:** #684's BR-4, RD-ladder and APPROACH (3) send it through the ladder to S-R03.01's design item. READ.
- **Resolution:**
  - Ladder step 3: S-R03.01's design item decides delay against denial.
  - Escalate only if that item finds two defensible games.
  - First fix which row "H-943" names: the id is held twice (X-21).
- **Jordan's?** Not unless S-R03.01's design survives the ladder.

## X-11 B98.08 row 9, scar_weight_shift (H051)
- **Claim A:** the fork text (`git show 81e389745`, v12_part44, B98.08) has row 9 as "BLOCKED (design: no bound keeps a count of 2 rare)", and says "Whether to flip row 9 ... is Jordan's (P10)". READ by me.
- **Claim B:** v15:336 ships it on, and v15 was adopted by ED-IN-0411. #685 found the premise (the cap keeps count 2 rare) false: 82 of 86. #685 READ the fork; its figure is RUN at seed 0.
- **Resolution:**
  - Ladder step 1: Jordan's adoption of v15 is the later act, and it ships the flip on.
  - Apply W3's one repair round (scar_hold as primary), else revert. List it for overrule.
  - If Jordan does not read ED-IN-0411 as deciding row 9, it goes to him. #685 states this assumption itself.
- **Jordan's?** No by the ladder, with one confirmation line. This challenges APPROACH's decision (7).

## X-12 Is regard fixed at build? (H200)
- **Claim A:** v15's S-R07 Outcome says "regard is fixed at build", and #684's RD-b and DR-F1 call stance stasis an expected stage. READ.
- **Claim B:** the S-R07 reader (R-S-R07-1) found 769 of 7,310 pairs move; regard is computed when read (person_q.py:990). RUN.
- **Resolution:**
  - Take the run.
  - The observer reads RegardParts per pair, season against season (APPROACH B1(b) agrees).
  - Drop the stance.moved line, which only forgive declares.
- **Jordan's?** No.

## X-13 R-06.e "n of n" (H190)
- **Claim A:** v15 says it holds. READ.
- **Claim B:** the S-R06 reader found 83 of 86 hold a vector at seeds 0 to 2, with 3 guard cohorts holding none. RUN.
- **Resolution:** take the run. New position S-R06.04.
- **Jordan's?** No.

## X-14 R-03.c "holds today" (H004)
- **Claim A:** v15 says it holds. READ.
- **Claim B:** the S-R03 reader found test_scene_sequence.py:47 red, 1 failed. RUN.
- **Resolution:** take the run. T0 repairs or re-pins it under §7's pin rule (show the code moved first).
- **Jordan's?** No.

## X-15 Provisional handle S-R04.c2.04 claimed twice (H087, H100)
- **Claim A:** #683's D1a takes S-R04.c2.04 (_req_confer, re-conferring a banned man).
- **Claim B:** #684's BR-6 takes S-R04.c2.04 (the plot terminal). Both READ.
- **Resolution:** D1a keeps .04; BR-6 becomes .06. The fold confirms handles against the card (N683-3).
- **Jordan's?** No. BR-6's substance is Jordan's (H100), but its handle is not.

## X-16 #686 F-2, the worth of high ground (H238)
- **Claim A:** #686 asks Jordan (ED-MB-0116). READ.
- **Claim B:** v15 §1.2 pt 2 and D-19 (v15:35): authored values are drafted, shipped and marked `[ASSUMPTION; Jordan to correct]`.
- **Resolution:**
  - Ladder step 4: B19.67 sweeps a drafted share against S-R09.04's readings.
  - ED-MB-0116 records it with needs_jordan false, listed for overrule.
- F-1 is not like this. Its options are three different models of envelopment, so it stays for Jordan (H237).
- **Jordan's?** F-2 no; F-1 yes. This challenges APPROACH's decision (6) for F-2.

## X-17 rival_gain deleted and flipped (H187)
- **Claim A:** S-R05.01 deletes rival_gain (v15:455).
- **Claim B:** B98.16 flips it from 0.0 to 0.5 (v15:500). Both READ (R-S-R07-17).
- **Resolution:** ladder step 5. rival_gain leaves S-R05.01's list, and B98.16 keeps it on. Add it to the §1.4.9 hot keys.
- **Jordan's?** No.

## X-18 Where B37p.05 (named persons mend) lives (H151)
- **Claim A:** APPROACH B2 moves B37p.05 into T0 as a "named hash mover with T0's closer".
- **Claim B:** T0's Outcome (v15:252) is "Nothing new happens in the realm". The S-R04d reader's evidence (R-S-R04d-4) is that named persons do not mend today, so mending them is new behaviour in the realm.
- APPROACH's claim is READ; the reader's is RUN (realm hash equal with body_mend on and off).
- **Resolution:**
  - Keep B37p.05 in R04.c5, serialised with c2d on matter() (H104).
  - If T0 is to absorb movers, rewrite T0's Outcome. That is a plan change APPROACH did not make.
- **Jordan's?** No.

## X-19 J1 conditional (H091, H092)
- **Claim A:** Jordan's words (2026-12-15): "Set J1 to option B in the PR".
- **Claim B:** #683 keeps a condition on the flip ("ASSUMPTION: condition on flip kept"). It also corrects itself: option B is not a one-line revert, because larder_draw accepts only "first" or "through" and raises ValueError on anything else.
- I verified the larder_draw behaviour in modules/settlements/larder.py.
- **Resolution:**
  - Record his words verbatim on ED-SE-0065 call (2).
  - Build the third walk value (S-R04.c6.05, WO-11) before the flip.
  - Keep the PR's condition as a listed-for-overrule ASSUMPTION, not as a gate on his ruling.
- **Jordan's?** Already ruled.

## X-20 SCPC ids (H112)
- **Claim A:** #687 uses placeholder ids for SCPC-1, -2 and -3.
- **Claim B:** v15 §3 reserves SC-0057 for the warrant row in R04.c3's block SC-0057..0066.
- **Resolution:** the SCPC rows take SC-0058 onward, after the block exists (X-22). Handles are S-R04.c3.06 and .07.
- **Jordan's?** No.

## X-21 Hole-register duplicates (H008)
- **Claim A:** the rows (R-S-R04b-23, N684-8) and APPROACH B5 say only H-944 is held by two rows. #683's own note (N683-4) already renumbers four ids to H-952..955, which agrees with the tree.
- **Claim B:** I read hole_register.yaml. All four ids, H-943 to H-946, are each held twice:
  - first set at :9300 (H-946), :9313 (H-943), :9326 (H-944, a RULING about a slight to a judge) and :9339 (H-945);
  - second set at :9391 (H-943), :9404 (H-944, "determine NEVER FORMS"), :9417 and :9430.
- **Resolution:** B52.02 renames by line, not by id: four renames (H-952..955), not one.
- **Jordan's?** No.

## X-22 Id blocks against next_free (H009)
- **Claim A:** v15 §3 (B52.02) assigns track blocks: T0 IN-0412..0421; R04.c6 SE-0066..0075; R04.c3 SC-0057..0066; R04.c4 MB-0105..0114; R09.mb MB-0115..0124; R06.ch IN-0462..0471; R01.readers WR-0026..0035.
- **Claim B:** references/id_reservations.yaml has no `track_blocks` entry, and next_free is still MB 105, IN 412, SE 66, SC 57 and WR 26.
  - Every block therefore starts at the live next_free.
  - #686 cites ED-MB-0115 and -0116 from a block that does not exist.
- **Resolution:** the adopting commit lands the block table and bumps next_free past every block, before any row cites a block id (CLAUDE.md §4).
- **Jordan's?** No.

---

## OWED ON ADOPTION

The commit that adopts v16 owes these, as one `[design]` commit citing ED-IN-0411, with no re-audit of the fold.

1. **J1 on ED-SE-0065 call (2).**
   - Write a ledger row quoting Jordan: **"Set J1 to option B in the PR"** (2026-12-15). Option B means the larder walk stops at the nearest seated rung above the town's home.
   - Take the id from R04.c6's SE block (SE-0066..0075) once that block exists (item 7), never from a bare next_free.
   - Write the row before the #683 files are deleted.
   - The build that ships it is S-R04.c6.05: a third larder_walk value, because larder_draw raises on anything but first or through. S-R04.c6.03 then reads the shipped arm.
2. **The threadwork ruling.**
   - One IN ledger row records Jordan's ruling that threadwork is left dead for now.
   - Every R05.thread row is THREADWORK-HELD (H179, H180), not counted as a defect.
   - Hold or delete stays open for him (H245).
   - If he revives threadwork, S-R05.05's revert of B25.19 and S-R05.01's deletion of confidence.broken collide with B35.
3. **Retire v15 and the seven proposal files**, each deleted with an exact-file `FORK:` row in references/restructure_ledger.md (`git show <adopting-parent-sha>:<path>`):
   - workplans/valoria_workplan_v15.md
   - proposals/2026-12-14-premise-governance-offices-settlements.md (#683)
   - its part 2 (#683; exact filename [ENTRY])
   - proposals/2026-12-14-four-seed-narrative-findings.md (#684)
   - proposals/2026-12-14-four-seed-resolution-plan.md (#684)
   - #685's proposal [ENTRY: filename not in the PR text I hold]
   - #686's proposal [ENTRY]
   - #687's proposal [ENTRY]

   Also update CURRENT.md's plan row in the same commit (CLAUDE.md §2: one active plan per lane).
4. **S-R04.c5.04 drops** once PR #682 closes H-350 (H157). I could not verify #682 here, neither that it is EQUAL on the realm (APPROACH C-7) nor that it closes H-350. If #682 has not merged, S-R04.c5.04 stays, with its owner [ENTRY] named.
5. **ED-MB-0115 and ED-MB-0116.**
   - 0115 is #686's F-1, envelopment shock size, written with needs_jordan true (H237).
   - 0116 is F-2, high ground, written as a drafted share under D-19 with needs_jordan false and listed for overrule (X-16).
   - Both come from R09.mb's MB block, which must exist first (item 7).
6. **SCPC placeholders replaced.**
   - SCPC-1 becomes S-R04.c3.06; SCPC-2 becomes S-R04.c3.07.
   - SCPC-3 is a §7 item 8 text edit (argue_backstep).
   - Ids come from SC-0058 onward (SC-0057 is the warrant row).
   - Also: BR-6 becomes S-R04.c2.06 (X-15); PR provisional handles are confirmed against the card at fold.
7. **Id collisions against v15's §3 blocks.**
   - B52.02 has not landed: there is no track_blocks entry, and every block starts at the live next_free.
   - The adopting commit's own rows (J1 on SE, threadwork on IN, W6's R06.ch IN row, ED-MB-0115 and 0116) would collide with the blocks if allocated at next_free.
   - v16 re-derives the §3 table and lands it, with next_free bumped past every block, in the adopting commit or ahead of it on main.
   - The hole-register renames cover four ids, H-943..H-946 (X-21), with new blocks from H-1101.
