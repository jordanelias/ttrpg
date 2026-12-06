KS-B, the antagonist pass on the saliency tags in /tmp/claude-0/s/820534643000/scratchpad/s4.md and /tmp/claude-0/s/820534643000/scratchpad/s5.md. Read-only. I edited nothing and wrote no file. Every line ref below was opened by me.

Paths: W = /home/user/ttrpg/workplans/valoria_master_workplan_ ; DA = /home/user/ttrpg/proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md ; AP = /tmp/claude-0/s/820534643000/scratchpad/x_aperture_4_0.txt

## 1. Rows where my ruling changes the tag or the evidence

| row | agonist tag | my ruling | evidence |
|---|---|---|---|
| B30.01 | MAINT (ED-MB-0102) | WRONG → SALIENT (R-04.c5) | W v12_part37_cont.md:71 "ADVANCES: R-04.c5 (the grid), by fixing what B30.05 builds". s4 tagged sibling B30.04 SALIENT on the same conjunct. ED-MB-0102 is in no ledger: editorial_ledger_mb.jsonl ends at ED-MB-0101 (:50), and W v13_part6.md:7 shows the id is only reserved for B19.72. The ruling itself is real at registers/handoffs/HANDOFF_MB.md:9. |
| B31.05 | MAINT-weak | WRONG → UNANCHORED (none) | W v12_part39_cont.md:161-162: no ruling, ADVANCES "none". "MAINT-weak" cannot be derived under the brief: MAINT needs a ruling. |
| B31.17 | MAINT-weak | WRONG → UNANCHORED | W v12_part39_cont.md:346. D-19 is a rule about landing content, not a ruling on the mechanic. |
| B33.09, B33.43 | MAINT (A-44) | WRONG → UNANCHORED (canon/NPC need only) | DA:52: A-44 rules the generated cast and its cap. W v12_part38_cont.md:476 calls these rows "authored content outside A-44's generated cap". s4 tagged B33.40, which cites A-44 the same way, UNANCHORED (s4.md:124). |
| B33.03, B33.35, B33.49 | UNANCHORED (none) | WRONG → SALIENT-dormant, weak (R-04.a) | All three form or level `requisition`. R-04.a names requisition and holds "no" (requirements.yaml:434-445). s1 tags the same shape SALIENT (s1.md:25, B12c.13). s4 tagged B33.04 SALIENT on requisition even though its ADVANCES says "none of the nine". |
| B33.14 | UNANCHORED (none) | suffix wrong → UNANCHORED (weak ruling) | W v12_part38.md:411 ADVANCES cites A-22. |
| B33.34 | UNANCHORED (weak) | tag holds; s4's reason is stale | s4 says the three dials are "BLOCKED, unmeasurable as specified". W v12_part44_cont2.md:94-103 (B98.68) unblocks them with a stated rule. s4's citation p1_A5.md:213-214 for the 828/1,573 figure is wrong: the text is at p1_A5.md:228-229. |
| B33.42 | UNANCHORED (weak) | tag holds; s4's evidence is false | s4 says every exchange refusal is an empty store. AP:303: 32 of 52 last read `stores:salt=>0` (stock above zero). AP:329: "exchange post-admission 32 of ref 52". |
| B36.04 | SALIENT (via .06) | WRONG → MAINT (A-45; a G10 instrument) | W v12_part39.md:153 names no conjunct. Meanwhile B36.01, whose ADVANCES does name R-04.c1 (:89), is tagged MAINT. s4 contradicts itself here. |
| B36.07 | UNANCHORED (consumer held) | WRONG → SALIENT (R-04.c1, supplementary), reach NO | W v12_part39.md:217 "a case can be retold (R-04.c1's chronicle, supplementary)". s4 demoted it on reach, which the brief does not allow. |
| B36.14 | UNANCHORED (consumer held) | WRONG → MAINT (A-80, A-81) | DA:107: A-80 is "checked by the story census (23_STORY_D) with an 'entrenched-world' arm". DA:109: A-81 (3) gives the story census a no-null-scene reading. B36.14 is 23_STORY_D (W v12_part39.md:326-328). |
| B36.15 | UNANCHORED | WRONG, arguable → MAINT via A-80 | B38.71's entrenched arm is built on "the mechanism of STORY-D's --pin-rolls" (W v12_part41.md:428). |
| B23.09 | MAINT | tag holds; anchor id wrong | s4 cites A-25, which is the social obstacle composer (DA:31). The plan cites A-1, A-3, A-57, A-58, A-65..A-70 (W v12_part37.md:226). |
| B23.11, B30.05 | "L1 UMR" | label false; tags hold | UMR is proposals/U5b_MB_rulings_in_the_field.md (W v12_part37.md:11), not Layer 1. B30.05's real Layer-1 row is §44.3 (v12_part37_cont.md:157). |
| B38.02 | UNANC | WRONG → MAINT (A-82, via B38.03's gate 2) | W v12_part40.md:202 cites A-82. s5 tagged B38.12, the same kind of gate measurement, MAINT. |
| B38.15 | MAINT (A2.S4 RETAIN) | WRONG → SALIENT (R-04.c1) | It adds the ground to the chronicle's `why` line (W v12_part40.md:511). s4's live run found exactly the reason half missing (s4.md:141). |
| B38.16 | UNANC | WRONG → SALIENT-weak (R-04.c1 chronicle line) | s5's rebuttal of A-24 is overstated: DA:30 says A-24 "Answers D-27 (crisis of faith drawn and seen)". |
| B38.68 | UNANC | WRONG → SALIENT-weak (R-04.c1, the chronicle half) | W v12_part41.md:383. s5's "§0.1 pt 5" governs guards, not readers. "Duplicates B47.07" is false: attempts_on lists one actor's attempts on one aim (:382); B47.07 is a per-verb funnel. |
| B38.71 | SAL (C9), rest UNANC | WRONG for the entrenched arm and C8 → MAINT (A-80) | DA:107 demands an entrenched-world arm. C8 is also asserted, and the batch STOPS on it (W v12_part41.md:437). So "~150-250 lines against one asserted zero" is wrong. |
| B38.01 | E-ratio "switch dead after B38.03 flips it" | WRONG | `held_reading: any` stays the control arm for B38.17's test (W v12_part40.md:558), B38.18's falsifier (:580) and B38.71's C13 (W v12_part41.md:432). |
| B38.06 | MAINT [A-32/80] | anchor ids wrong; tag holds | The plan cites A-22, A-37, A-103 (W v12_part40.md:276). |
| B38.20 | reach N (from F2) | reach P; tag holds | Religious intensity scales `doctrine` in the pursuit term (engine/season/queries/person_q.py:1506-1530). Faith cells are therefore not dark. |
| B38.70 | [L0 ID-16] | mislabel | The plan says "Layer 1 ID-16" (W v12_part41.md:400). |
| B39.19, B39.20 | MAINT (no ruling) | WRONG → UNANCHORED | W v12_part42_cont.md:13 and :29: no ruling. For .20, s5's own premise column names A4.S9, which is IMPROVE; MAINT is unsupported either way. |
| B39.31 | MAINT, "no ruling named" | tag holds; the "no ruling" claim is false | W v12_part42_cont.md:192 cites A-15, A-50, A-51, A-54, A-56. |
| B39.14 | MAINT [A-47] | anchor not in the source | W v12_part42.md:490 cites CORE_case and D-19 only. |
| B40.07 | MAINT (no anchor) | WRONG → UNANCHORED | W v12_part43.md:334. |
| B40.11 | MAINT [BYZ-C] | WRONG → UNANCHORED | BYZ-C is a proposal (W v12_part43.md:416). |
| B40.13 | MAINT [R] | WRONG → UNANCHORED (consumer held) | W v12_part43.md:454. This also matches s4's tags for its carrier B33.50 and B33.24. |
| B40.15, .18, .23, .24 | MAINT [R] | WRONG → UNANCHORED | No ruling at W v12_part43.md:501, :547 or v12_part43_cont.md:61, :75. The batch line (v12_part43.md:30) only permits; it rules none of these mechanics. |
| B40.19 | MAINT [R] | WRONG → UNANCHORED (weak) | The D-5 it cites is not a Jordan ruling (W v12_part43.md:582). |
| B40.29 | MAINT [R] | anchor is P-08, a plan patch (W v12_part43.md:374) | UNANCHORED, unless the batch's "plays alone" requirement (:30) counts as a ruling. |
| B40.22 vs B40.25 | UNANC vs MAINT | inconsistent pair | Both cite "the land rulings" (W v12_part43.md:38, v12_part43_cont.md:89). .22 was demoted on reach. Tag both UNANCHORED (weak). |
| B40.20, B40.27 | UNANC | tags hold; reasons wrong | .20 cites A-14 (W v12_part43.md:606). .27 cites A-35 and A-36 (v12_part43_cont.md:125), and its sibling B40.26 on A-36/A-37 is tagged MAINT. |
| B42.08 | MAINT [U5d_STORY §5; D-12] | WRONG → UNANCHORED | U5d_STORY is a proposal, and D-12 is A-12, the office modifier (DA:18). W v13_part2.md:183 has no ruling. |
| B42.05 | MAINT [B01a] | anchor is a batch, not a ruling | W v13_part2.md:129. |
| B98.47 [IN-32], B98.94 [H-483] | MAINT | false anchors | An intake item and a hole-register row are not rulings. |
| B98.39/.40 [27_MB] | MAINT | anchor misnamed | 27_MB is a proposal; the actual ruling would be A-59(1) (DA:73). |
| B98.67, B98.68 | MAINT | cross-file inconsistency → UNANCHORED (weak) | They flip dials of code s4 tagged UNANCHORED (B31.10-.12; B33.28/.34/.38). B98.68 was "decided by lane D3, ladder steps 3 and 4", not by a ruling (W v12_part44_cont2.md:95). |

## 2. Confirmed

The tag is derivable and the cited anchor exists at the source line:
- **B23:** .01, .02, .04, .05, .08, .10 (A-73 at DA:96 is the direct raze anchor and was not cited), .12, .13, .14, .15 (W v12_part37.md:313-316), .16, .17, .18, .19.
- **B30:** .02-.08, .09 and .10. On .09, s4's one-owner claim holds: fixtures.py:1417, modules/combat/core.py:39 and :105, combat wrapper :394.
- **B31:** .01-.04, .06-.16, .18-.20. On .13, the stale premise holds: fixtures.py:2094.
- **B33, MAINT rows:** .05-.08, .10, .16-.19, .21-.23, .31, .47 (anchors at DA:19, 27, 28 and the plan's SOURCE lines).
- **B33, other rows:** .04, .12, .25, .29, .51.
- **B33, UNANCHORED rows:** .01 (A-13 miscited; DA:19), .02, .11, .13, .15, .20, .24, .26-.28, .32, .33, .36-.41, .44-.46, .48, .50.
- **B36:** .01-.03, .05, .06, .08-.13, .16, .17, .99.
- **B38:** .03-.05, .07-.13, .14, .17, .19-.25, .52-.67 (except .68, above), .72-.89, .99.
- **B39:** .01-.13, .15 (A-50 at DA:60), .17, .21-.30, .32-.36.
- **B40:** .01-.06, .08-.10, .12, .14, .16, .17, .21, .26, .28.
- **Later batches:** B42.01-.04, .06, .07; B43 (all); B44 (all); B45.01-.04; B47 (all, apart from the NERS note in section 7); B98 groups A-E, G, H and K; B99.01.

## 3. Coverage

- **Every UNANCHORED row, opened** at its SOURCE and ADVANCES lines: s4's 42 and s5's 13.
- **Every SALIENT row with reach NO or PARTIAL, opened** at its plan line, except these B98 flips, which I rated on s5's text only: .17, .21, .25, .27, .29, .31, .33, .35, .36, .38, .48, .50, .55, .61, .71, .75, .80, .84-.86, .95.
- **MAINT sample: 47 s4 rows and about 59 s5 rows.** This includes all 17 MAINT rows in B33 (the largest code), B38.01-.20, B39.15 and B40.02. B40.02's tag holds as UNANCHORED-weak, but s5's v13 §3.2 citation is misapplied: W v13.md:611 rejects a per-verb funnel instrument, not an institution report.
- **Code opened:** choose.py:82, :240-263, :395-492, :1042-1060; world_q.py:4671-4720 and :6330-6409; carriers.py:553-567; test_in53_vacancy_need.py:1-34; fixtures.py:960, :997, :1417, :1547-1552, :2094; person_q.py:1506-1530; data/tensions.py:1-40; calendar.py:45; storybar.py:105; chronicle.py:253; play_surface.py:166; strife.py:390; config.py:439, :448; massbattle.py:135; combat.py:364, :394; requirements.yaml R-04 to R-06.
- **Rows missing from s4:** B23.R1 (W v12_part37.md:82, IS-MB-05 reading) and B36.R1 (W v12_part39.md:82, the story-bar readings and C9's baseline). Both are in the plan's position tables. s5 covers every id: B98 is 96 ids plus .99, all mapped.

## 4. False anchors

1. **s4 B30.01:** ED-MB-0102 does not resolve in any ledger. It is reserved, and the ruling text is real at HANDOFF_MB.md:9.
2. **s4 B23.09:** cites A-25. It should be A-57, A-58 or A-65..A-70.
3. **s4 B23.11 and B30.05:** call UMR "Layer-1"; it is a proposal (U5b). s4 itself calls U5b "a proposal" at B31.11.
4. **s4 B33.34:** cites p1_A5.md:213-214; the content is at :228-229.
5. **s4 B33.14:** "no ruling", but A-22 is cited.
6. **s5 B38.16:** the rebuttal of A-24 contradicts DA:30.
7. **s5 B38.06:** cites A-32/A-80; the plan cites A-22, A-37, A-103.
8. **s5 B38.70:** labels ID-16 as Layer 0; it is Layer 1.
9. **s5 B39.14:** A-47 is not in its source.
10. **s5 B39.11:** A-44/A-47 are not in its source (W v12_part42.md:419).
11. **s5 B39.31:** "no ruling", but five rulings are cited.
12. **s5 B40.11, .13, .15, .18, .19, .23, .24, .29:** "[R]" with no ruling behind it. The anchors offered are proposals, D-5 or P-08.
13. **s5 B40.20 and B40.27:** the cited rulings are misreported.
14. **s5 B42.05 and B42.08:** B01a is a batch, U5d_STORY is a proposal, and D-12 is A-12.
15. **s5 B98.39/.40, .47, .68, .94:** a proposal, an intake item, a lane decision and a hole row offered as rulings.

## 5. The five load-bearing claims

**(a) s5 F4, B43.04(d) needs a new branch: correct in mechanism; the size is not s5's.**
- goal_lean returns 0 unless the question's source is `need` and its subject is a live goals.yaml commit (choose.py:435-446).
- Vacancies are spliced onto the person's first question as classed referents, and that question keeps its id and source (world_q.py:4680-4681, :6371; test_in53_vacancy_need.py:7-8, 16-18).
- So reading "a vacancy" needs a conditional on the candidate's operand. It cannot be done by changing a value.
- "Tens of lines" is the plan's own unverified estimate (W v13_part3.md:70), not a measurement by s5.
- A person-side read of the question's classed referents (carriers.py:558-567) avoids a World read, so the branch may be smaller. The size is unverified either way.

**(b) s4, "economy verbs are attempted and refused at admission": partly overturned.**
- The split holds. requisition is formed 14, attempted 0 (AP:141); march is formed 11, attempted 0 (AP:128). exchange, give, pardon, determine, raze and seize are attempted with 0 executed (AP:110-147).
- "At admission" is false for 32 of 52 exchange refusals and 2 of 3 raze refusals (AP:325-332, "the act cleared its requires").
- "Every refusal an empty store" is false: 32 last read stock above zero (AP:303).
- Observation outside my lens, not ruled: s1.md:24 reads transfer the same way, and AP:335 shows 61 of 75 transfer refusals are post-admission.

**(c) s5 F5, B98.07's rule can select the oblige flood: upheld, and properly hedged.**
- The rule ships the smallest passing value (W v12_part44.md:316); its tests (a)-(c) at :319 have no bound on oblige share.
- The oblige share is "quoted beside the control, not asserted" (:318).
- 0.2 is "the gentlest swept value" (choose.py:82).
- At 0.8 oblige is already 236 of 459 acts, 51% (p1_A5.md:62).
- B44.05 can STOP (W v13_part4.md:226), and B98 still opens after it.

**(d) s5 F8, B39.15 versus the tension deck as two owners: upheld as a plan omission.**
- data/tensions.py:1-3 already calls itself "THE TENSIONS DECK'S ONE LOADER".
- B39.15 adds world_cards.yaml with `draw: {tension: 1}` and a new loader (W v12_part42.md:525-527).
- It states the intent to "re-aim CL-EVENTS commits (3)–(4) ... at one receiver" (:521), but no step migrates or retires the existing loader.
- The pools ship empty, so the second owner is dormant at landing.

**(e) confliction_weight ships 0: correct, but F2's conclusion overreaches.**
- fixtures.py:997 ships 0, and no B98 row flips it (the only workplan hit is W v12_part40.md:68).
- F2 says conviction reaches the score only through that damp and the stance term. It omits a third, live route: religious intensity scales `doctrine` in the pursuit weights (person_q.py:1506-1530; choose.py:1054-1055).
- So faith rows are not dark. The caste, militarism and Altonia axes are.

## 6. Consistency across s1-s5

**Same premise, different tags:**
- A1.P2 succession: s4 tags B33.21 and B33.31 MAINT under its "broken half" rule (s4.md:15). s5 tags B39.06, B40.08 and B98.60 SAL. s4's rule is narrower than the brief (s_brief.md:4).
- R-04.c1 chronicle: s4 tags B36.03/.06 SAL. s5 tags B38.15/.16/.68 MAINT or UNANC but B38.76 SAL.
- Requisition formation: s1 SAL, s4 UNANCHORED.
- Money dials: s4 UNANCHORED on the code, s5 MAINT on the flip.
- Unit learning: B31.11/.12 UNANCHORED in s4, B98.67 MAINT in s5.
- Institution edits with no ruling: s4 UNANCHORED, s5 MAINT.

**Demoting on reach**, which the brief does not allow: s4 on B36.07; s5 on B40.22.

**s5 F7 is overbroad.** It says B40 touches the no-player half in no position, but B40.12-.25 are behaviour movers on the realm, not only seat-played scenarios (W v12_part43.md:95-108).

## 7. NERS and E-ratio

**NERS, 20 attributions checked.** Upheld: B23.12, .13, .18; B30.02, .08; B31.13; B33.12, .51; B36.09; B38.01, .60, .61; B42.01, .03; B98.07 (p1_A5.md:223). Wrong:
- s4 B36.03 and B36.06 attribute "E (legibility)". §0.06 forbids scoring E as an independent axis.
- s4 B31.08 calls a live-caller defect S. It is R ("error-free, complete").
- s5 B38.14 calls a dark term S. That is an N or R question.
- s5 B47.07 assigns S to a measurement. NERS judges design, not instruments.

**E-ratio, 20 BUILD rows checked.** Sound: B23.19 is net-negative (W v12_part37.md:91); B31.04 and B31.14 net cuts are verified at config.py:439/448 and massbattle.py:135; B30.09's code half is not needed; B39.15 really is four new files. Wrong or unsupported:
- B38.71 and B38.01: wrong, as in section 1.
- B33.34: rests on "BLOCKED" dials that B98.68 has since decided.
- s4's B33 line counts (~15 to ~40 lines) and B31.11's "~23": no instrument or source behind them.
- s5's counts are mostly marked "(t5)" or "unmeasured", which is more honest.

## 8. Verdict

1. The evidence layer is mostly bankable. Nearly every file:line I opened says what s4/s5 claim. The exceptions are the exchange refusals (AP:303/:329), the doctrine route F2 missed, s4 relying on a superseded B33 dials line instead of B98.68, and two wrong line numbers.
2. s4's tags for B23, B30, B31 and B36 mostly hold. About 12 change: B30.01, B31.05, B31.17, B33.09, B33.43, B33.03, B33.35, B33.49, B36.04, B36.07, B36.14, B36.15. s4 is also missing B23.R1 and B36.R1.
3. s5's tags for B38, B39, B42-B47 and most of B98 hold. The B40 MAINT column does not: 8 to 10 of its 23 MAINT rows have no ruling behind them.
4. About 22 anchors are false or misnamed (section 4). The ruling tables in DA and the ED ledgers show it. No row was graded on a Part 1 premise that K1 killed.
5. The tallies cannot be compared across s1, s4 and s5 until one convention is fixed: whether a position must touch the "broken half", and whether conjunct contribution counts.
6. Of the five load-bearing claims, three are upheld (B98.07, B39.15, confliction 0); B43.04(d) is upheld in mechanism with its size unverified; the economy-refusal claim is partly overturned. Use s4/s5 as triage only once the rows above are corrected.
