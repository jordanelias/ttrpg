KS-A, the antagonist pass over s1–s3. Read-only: nothing was edited and no file was written.

## What I checked
- **Rules:** CLAUDE.md, s_brief.md and k1.md.
- **Part 1 tags:** p1_A1 (all rows), p1_A2 (all rows), p1_A5 (G-rows, item map, NERS), plus the TAG lines of p1_A3 and p1_A4.
- **Rulings and Layer-1:**
  - DECISIONS_ANSWERED.md, every row A-1..A-146 and D-*.
  - requirements.yaml: every `holds:` line, plus the texts of R-04, R-05, R-06.a–c, R-07.c/d, R-08.a and R-09.b.
  - 04_CODE_ARCHITECTURE.md:173, 196, 331, 826-832, 961, 1065, 1072; 01_AXIOMS.md:616.
  - The ledgers: ED-IN-0352 (editorial_ledger_in.jsonl:132), ED-SC-0038, ED-MB-0028/0041/0045 (and searched for ED-MB-0102); H-672 (hole_register.yaml:8844); HANDOFF_MB.md:9; CURRENT.md:20.
- **Plan text:** the item text of every UNANCHORED row and of most changed rows (part28, 28_cont, 29_cont, 30, 30_cont, 31, 31_cont, 32, 33, 33_cont, 34, 34_cont, 35, 36_cont).
- **Code:** sigma.py:1330-1481, choose.py:323-339, matter.py:282-334, fixtures.py lines, rosters.py:153, calendar.py and effects_governance.py:531, carriers.py (Office). x_aperture_4_0.txt:91-304.

## Rulings
| row | agonist tag | ruling | evidence |
|---|---|---|---|
| B12c.09 | UNANCHORED | CHANGED to MAINTENANCE-unjustified | s1's own column says RETAIN (G5). R-07.c/d and R-09.b text names no notice draw (requirements.yaml:896-914,1080) |
| B12c.16 | UNANCHORED-in-effect | CHANGED to SALIENT (reach NO) | ADVANCES R-04.c6 (p28:430) plus G3 IMPROVE; being dormant is reach, not saliency. s1's "par = no-op" is contradicted by the plan's GATE, which expects the hash to move (p28:438) |
| B12c.25 | UNANCHORED | CONFIRMED | Ships withheld (p28c:104); R-04.c6 measures found/build/work only (req:605-608) |
| B12c.26 | UNANCHORED-in-effect | CONFIRMED as UNANCHORED | "none at the control" (p28c:117) |
| B24a.02 | UNANCHORED | CONFIRMED | CR-67, no ruling (p28c:350-352). s1's reason is misapplied: CLAUDE §0's "creates work for a future session" test is about audit records, not plan DESIGN-FIRST rows (the plan's rule is D-18, v13.md:133) |
| B24a.07 | UNANCHORED | CONFIRMED | CR-64, HASH EQUAL "until computed play forms it" (p28c:431) |
| B11F1.06 | UNANCHORED | CONFIRMED | ED-IN-0352 (7): caps "out of scope (no position…)" (ledger_in:132) |
| B20.10 | UNANCHORED-in-effect | CHANGED to SALIENT (reach NO) | Plan ADVANCES R-04.c5(iii) (p30:291), which is open (req:586-601) |
| B20.15 | UNANCHORED | CONFIRMED | Plan cites A-59 (p30:387), but A-59 permits this, it does not demand it; read by the menu only |
| B20.16 | UNANCHORED | CONFIRMED | Cites 04 D-42, a forbidden-row constraint (04:1072), not a demand |
| B20.17 | UNANCHORED | CONFIRMED | CHO 27D-3 (p30:423-431) |
| B20.19 | UNANCHORED-in-effect | CHANGED to SALIENT (reach NO; poor E) | s1's own column says G10. `window_responses` ships empty (p30:448,456) |
| B41.05, .07, .08, .09, .10, .14 | UNANCHORED-in-effect | CHANGED to MAINTENANCE-conditional | Same anchor s1 gives B41.06: CLAUDE.md §6 names B41 as the port gate. The second-owner E caveat for .08 stands |
| B25.08, .12, .18, B22.10 | UNANCHORED | CHANGED to "follows target" | POINTERs carry no saliency of their own. s1 tags pointers MAINTENANCE and s3 tags them n/a, so the three files disagree |
| B25.11 | UNANCHORED | CONFIRMED | "hand-built acts only" (p30c:264) |
| B27.13 | UNANCHORED | CHANGED to MAINTENANCE justified (A-39) | Plan cites A-39 and A-37 (p31:308). A-39 is "appeal on new grounds only" (DA:46) |
| B27.14 | UNANCHORED | CHANGED to MAINTENANCE justified (ED-SC-0038) | ED-SC-0038 is a "JORDAN RULED" row (sc ledger:2), cited at p31:328 |
| B27.19, .20, .22, .26, .27 | UNANCHORED | CONFIRMED | p31c:30, 45, 76, 139, 153 |
| B37.06 | UNANCHORED | CONFIRMED | Re-asserts B37.04's arm (p32:199) |
| B37.16 | UNANCHORED | CONFIRMED, plus a missed defect | It duplicates B32.16 edit 1: NPC-021's home → b_s_036_cathedral (p32:377 vs p34:424) |
| B37p.02, B22.17, B26.16, B26.17 | UNANCHORED | CONFIRMED | p34c:286; p33:518; p33c:814, 835 |
| B32.01-.05, .09-.13, .15-.17, .28-.30 | UNANCHORED | CONFIRMED | ADVANCES "none" at p34:104-461; tables ship `{}` (p34:47) |
| B32.19 | SALIENT-nominal | CHANGED to UNANCHORED | Same basis as .12/.13. s3's own reach column says "the break is valuation, not eligibility" |
| B28.32, .33 | UNANCHORED | CONFIRMED | p35c:282, 299 |
| B35.16 | UNANCHORED | CHANGED to SALIENT-nominal (reach NO) | s3 lists TW-1 "cost lasting" for it and tags .13/.19/.22 SALIENT on that same basis (p36c:137) |
| B35.20 | UNANCHORED | CONFIRMED | The "R-14" it cites does not exist in requirements.yaml (p36c:208) |
| B35.24 | UNANCHORED | CONFIRMED, but inconsistent | B35.02 is MAINTENANCE (A-28) yet designs .24's kinds and threshold (p36c:254) |
| B22.13 | MAINTENANCE | CHANGED to SALIENT | R-04.c1 is open and names `train` built out (req:484-493). s2's "met" rests on clean 2 in a 4-season, single-seed run |
| B26.14 | MAINTENANCE | CHANGED to SALIENT | The REQUIREMENT line names `examine` (p33c:354). "Met" rests on clean 5, again off-instrument (see verdict line 3) |
| B25.13 | MAINTENANCE | CHANGED to SALIENT-weak | A2.S3's IMPROVE is `tell` (p1_A2:56). Treating it like B25.06 keeps s2 consistent with itself |
| B25.20 | MAINTENANCE | CHANGED to UNANCHORED | It extends teller_weight, which Part 1 puts on the cull side (p1_A5:194,237) |
| B26.15 | MAINTENANCE-unjustified | CHANGED to MAINTENANCE justified (A-109) | A-109 gives "surveil's Exposure effect … its carrier" (DA:145). The Layer-1 sixth-channel flag stands (04:826-832) |
| B27.21 | MAINTENANCE (A-98) | CHANGED to UNANCHORED | A-98 is a vocabulary ruling (DA:134). R-04.c3 is already held |
| B37.18 | MAINTENANCE | CHANGED to SALIENT | s2's own serves column lists R-04.c5, which is open. It duplicates B42.07's reading |
| B20.22 | MAINTENANCE | CHANGED to SALIENT | It is the same IS-MB-05 reading s2 tags SALIENT at B22.R1 (p30:530; p33c:300) |
| B24a.06 | MAINTENANCE | CHANGED to UNANCHORED | A-26/A-79 replace the absentee rule; they do not demand the plea reward (p28c:411) |
| B20.07 | MAINTENANCE | SOFTEN to unjustified | R-29 is an audit row, not a ruling |
| B37p.03 | MAINTENANCE | anchor corrected | AM-F-02/-20 are intake cards. The only ruling is A-15's "inheritance becomes reachable" (DA:21), which is weak |

**MAINTENANCE rows confirmed, with their anchors checked:**
- B12c.10 (A-109); B12c.30/.32/.33/.35 (A-116).
- B19.16 (ED-MB-0045); B19.52 (stale; p30:85 already marks it carried by B20.08); B19.65 (A-1); B19.71; B19.72–.75 (HANDOFF_MB:9, RULED).
- B24a.03 (A-39); B24a.04/.05 (A-120).
- B41.02/.03 (04:961); B41.04/.06/.11.
- B11F1.01/.03; B11F2.02/.05 (ID-16)/.06.
- B20.20; B22.02–.05 (A-69/A-78); B22.35 (A-23).
- B25.01; B25.04 (A-24/D-31 correctly cited).
- B27.29 (H-672); B28.06; B28.16–.30 (A-63/A-64, 04:1065).
- B32.06; B32.21 (A-35); B32.27 (04:331; `Office` lacks the field); B32.32 (04:173; written at :531, read nowhere).
- B35.09 (04:196); B35.25 (A-43); B37.11/.12/.14 (A-96); B37.15 (D-41 is a five-step-ladder closure, not a Jordan ruling); B37p.01 (A-75); B21s.01/.02.

**SALIENT rows with reach NO or PARTIAL:** the tags hold. I confirmed every aperture count they cite against x_aperture:91-160 and :219-302. s1's correction of t1 on B20.13 also holds: for a field there is no believed estimate, so `believed_chance` falls through to `odds_of`, which returns None, and the odds weight is 1.0 (sigma.py:1333, 1464, 1480; choose.py:333).

## Coverage
- **Missing from s1:** B12c.23 (G-05 reading, serves R-04.c6), B12c.24 (W2 reading, serves R-05.a) and B12c.31 (SE-03 settlement motion, G3). All three are in the position table (p28:81-82, 89) and the Readings block (p28c:266-268). s1 counted only `###` headings: it has 114 rows where the plan tables have 117.
- s2 has 134 of 134 and s3 has 104 of 104. There are no duplicate rows.

## False anchors
1. B19.73–.75 cite ED-MB-0102, which does not exist yet: no registers file has it, and B19.72 creates it. The real anchor is HANDOFF_MB:9.
2. B20.14 credits A-80 with "a won field moves the world for the beaten". That gloss is the plan's (p30:374); A-80 itself is about entrenchment (DA:107).
3. B27.21 cites A-98, a vocabulary ruling.
4. B37p.03 and .05 rest on AM-F cards, which are not rulings.
5. B22.13 gives "A-30 drawn". A-30 is about keyed port randomness; the rule that consequential acts are drawn is A-24.
6. B37.15 calls D-41 a "ruling". It is a ladder closure (DA:184).
7. B12c.04 says "R-09.b open: argue pools only". POOLS ROLLED reads "yes" on 15 non-combat verbs (x_aperture:165-180).

Missed anchors run the other way: B27.13 (A-39), B27.14 (ED-SC-0038), B26.15 (A-109), B20.10 (R-04.c5(iii)), and B28.13/B25.14 (A-119, DA:155; their tags are unchanged).

## NERS and E checks
- **NERS (20 rows checked):** 15 hold. Five name "E" as the break a cut or rename fixes, which is the case §0.06 forbids (removing something satisfies E on its own): B12c.01, B12c.11, B19.73, B41.04, B27.16/.25.
- **E-ratio (20 BUILD rows checked):** they are written as ratios. B37.04's precedent claim is verified (matter.py:289, 329). The line counts s2 copies from t2 have no instrument behind them (§0.1 pt 4): B37.15 ~130, B22.02–.05 ~200+, B37p.01–.03, B27.12/.13/.28. s3 flags its own estimates as such.
- No row claims N, so nothing needed the six-direction check.

**Observation, not ruled on:** v13.md:17 carries Jordan's "v11 items survive if nothing supersedes them". None of the three agonists weighed it as an anchor. If it counts as one, most UNANCHORED rows become MAINTENANCE.

## Verdict
1. Most tags hold: the measurements behind them (aperture counts, `holds:` states, the code reads I opened) check out by hand.
2. s1's "UNANCHORED-in-effect" (10 rows) demotes on reach, which the brief keeps separate from saliency. Four of the ten become SALIENT and six become MAINTENANCE.
3. s2 (B22.13, B26.14) and s3 (thread_read) call grounds "already met" from a 4-season, seed-0 run; R-05.b's own reading is 2 seasons over seeds 0–2. The high-count verbs and covenant are safe (req:690, 699 read covenant 3 of 3 seeds). The low counts are not: examine 5, train 2, surveil 3, thread_read 1.
4. Four ruling anchors were missed (A-39, ED-SC-0038, A-109, R-04.c5(iii)) and seven anchors are wrong or overstated.
5. The files disagree with each other on POINTERs, A2.S2/A2.S3, the IS-MB-05 reading, and the "nominal" premise in B32/B35. Three s1 positions have no row, and the B32.16/B37.16 duplicate edit went unseen.
6. Of the ~100 rows I ruled on directly, about 72% stand. The rest are the ~28 corrections in the table above, all of which the orchestrator can apply mechanically.

**Not done:** I did not open the plan body of every SALIENT-PARTIAL enabler (most of B22.18–.32, B28.02–.05, B35.07–.14); those I checked against their cited lines and the aperture data only. I ran no instrument.

Source files: /tmp/claude-0/s/820534643000/scratchpad/s1.md, /tmp/claude-0/s/820534643000/scratchpad/s2.md, /tmp/claude-0/s/820534643000/scratchpad/s3.md, /home/user/ttrpg/proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md, /home/user/ttrpg/workplans/valoria_master_workplan_v12_part28.md, /home/user/ttrpg/workplans/valoria_master_workplan_v12_part28_cont.md, /home/user/ttrpg/workplans/valoria_master_workplan_v12_part31.md, /home/user/ttrpg/workplans/valoria_master_workplan_v12_part32.md, /home/user/ttrpg/workplans/valoria_master_workplan_v12_part34.md.