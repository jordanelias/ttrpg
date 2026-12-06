from lib import *
V13="workplans/valoria_master_workplan_v13.md"
def holds(title,sub,prem,cites,sources,deps,fixtext,ners_,vb=None,seeds="0-1",seasons=2,control=False,notes=None,grade="RAN"):
    row(title,"HOLDS",sub,["cross"],prem,ners_,grade,cites,sources,None,None,"NONE",fixtext,deps,"RETAIN",vb=vb or [],seeds=seeds,seasons=seasons,control=control,notes=notes)
# ---------------- J. HOLDS: slices that work ----------------
holds("HOLDS: the personal-combat module resolves well: mirror 52/48 at n=300, monotone in endurance, skill and kit; ~10% lethal at equal stats","combat",
 ["PC-1","PC-2","XS-1"],["p1_A3.md PC-1 (mirror 52/48 n=300; monotone in endurance, skill, kit)","p1_A3.md PC-2 (season scale EXECUTES with graded outcomes, a real yield exit and ~10% lethality at equal stats; wounds persist 209/1000 after two duels; deaths close seats)","k1.md KEPT small (fight 23/40 yield, 4/40 death at HEAD: H-263 '200/200 lethal' and H-350 text are stale)"],
 ["p1_A3.md:PC-1/PC-2","c_feud.md:L7","o5.md:PC-01..PC-28"],["COMBAT-001","COMBAT-002","COMBAT-003","COMBAT-004","COMBAT-014","COMBAT-015"],
 "Do not re-raise: the module and its season adapter are sound; the defects are in what the season does with the result (see the FEUD chain) and in kit balance (heavy 96% vs none, COMBAT-013).",["N","S"],vb=["K1:KEPT","C_FEUD:L7 FOLLOWS"],seeds="0-1",seasons=2,control=True)
holds("HOLDS: the duel chain forms and executes from authored disputes: challenge -> accept -> yield -> wound with capability.raised, 3-5 person web","combat",
 ["PC-3","A5.G10"],["p1_A3.md PC-3 (5 challenges, 2 accepts in 2 seasons seed 0; 3 challenges seed 1; same 5-person web at seeds 0 and 1; wound 1000 -> 209 + capability.raised)","x_aperture_4_0.txt (challenge formed 28 attempted 9)"],
 ["p1_A3.md:PC-3","p1_A5.md:G10","o5.md:PC-09"],["COMBAT-010","COMBAT-011"],
 "Do not re-raise: this is the one chain that fires with no player ('the best emergence in the slice'); it is authored at build (87% of hostile acts: EPISTEMIC-010), not formed in play.",["R"],seeds="0-1",seasons=4)
holds("HOLDS: larder -> hunger -> death chain at micro scale: draw-before-yield, shortfall claims, weather-draw famine 1/12 vs control 0/12","settlements",
 ["A4.S1","A4.S9"],["p1_A4.md S1/S9 (larder/subsist/produce is the one settlement chain that FIRES with no player; weather draw -> shortfall -> death 1/12 vs 0/12 control, n=12 seeds)","p1_A5.md item map (RETAIN larder/subsist/produce + weather draw)"],
 ["p1_A4.md:S1/S9","p1_A5.md:ITEM MAP","g4.md:E3/E9","o7.md:S1/S3"],["ECONOMY-059","ECONOMY-060","ECONOMY-061","ECONOMY-062","ECONOMY-064"],
 "Do not re-raise: the chain is sound and conserves; the realm-scale defect is the countdown with no flow (ECONOMY-001) and the missing answer, not the larder.",["N","R"],seeds="0-11",seasons=16,control=True)
holds("HOLDS: the one social roll is monotone in rank, swap-symmetric and burden-of-proof keeps parity below .5 (arguer win .30 -> .61, rank 0 to 8)","social",
 ["A2.S1a","SG-1"],["p1_A2.md S1a (arguer win .30 -> .61 from rank 0 to 8 at hearer 0; burden-of-proof parity below .5)","o3.md SC-01 (the roll monotone, swap-symmetric)"],
 ["p1_A2.md:S1a","o3.md:SC-01","ks_c.md:A2 S1a"],["SOCIAL-001","SOCIAL-004","SOCIAL-006","SOCIAL-025"],
 "Do not re-raise: contest monotonicity holds. Zero advantage levels in 307 resolutions is a supplier gap upstream (SOCIAL-002), not a defect of the roll; do not cut.",["N","S"],vb=["KS-C:CONFIRMED"],seeds="0-1",seasons=2,control=True)
holds("HOLDS: fieldwork links 1-4 and 6: a hidden matter, a chosen inquiry, a graded draw, a finding in HIS ledger with source; Failure < Partial < Success","fieldwork",
 ["A2.S2a","H-317"],["p1_A2.md S2a RUN (EXECUTES test_fi03_trail, 60 act ids: Failure 16 -> no record.forged claim; Partial 12, Success 19, Overwhelming 13 -> inferred claim at confidence 63; Partial names the Record only, Success names the forger; 41 targeted tests pass)","p1_A2.md S2a FORMS/FIRES (finding.none 41, finding.made 17, conclusion.reached 41 in 2 seasons seed 1)"],
 ["p1_A2.md:S2a","c_justice.md:J4","o3.md:FW-01"],["SOCIAL-025","SOCIAL-026","SOCIAL-033","SOCIAL-032"],
 "Do not re-raise links 1-4/6. Link 7 (use of a finding, H-317, 2 of 20 seasons) and aim (82 inquiries -> 1 trail item) are open; Overwhelming == Success is deliberate (rosters.yaml:4425).",["N","R"],vb=["K1:KILLED Overwhelming edit"],seeds="0-1",seasons=2)
holds("HOLDS: decree reach and answer: issue -> proclamation -> comply/defy/construe chosen by the real chooser, with no scripting","governance",
 ["A1.P1","R-04.c2"],["p1_A1.md SLICE SUMMARY 1 and 4 (the pipeline formation -> fold -> witness -> next question runs end to end for a decree; reach and answer HOLD)","p1_A1.md P1 (issue 25 attempted -> dispensation.issued 7 / ignored 10 -> compliance.given 2, terms.distorted 2)"],
 ["p1_A1.md:P1","ks_c.md:A1 P1 reach/answer/recall","o2.md:B15/D1"],["GOVERN-006","GOVERN-066","GOVERN-007"],
 "Do not re-raise reach and answer; 'obey does what was ordered' is NARROWED (A-24 no-op, data via B43.04/B28.03) and ~60% of writs die at the standing roll (GOVERN-005).",["N","S"],vb=["K1:NARROWED comply (ruling A-24)"],seeds="0-1",seasons=4)
holds("HOLDS: the season clock and the creed row: one writer, 9 seasons spring..spring, same seed same hash; stripping creed removes 81 -> 1 creed acts","worldclock",
 ["A4.S8","A3"],["p1_A4.md S8 (the season clock: one writer, RETAIN)","g3.md RECEIPT (creed strip s0: creed acts 81 -> 1, conspire +103; creed binds, FIRES, controlled)"],
 ["p1_A4.md:S8","g3.md:RECEIPT","o7.md:K1/K2"],["ECONOMY-058","GOVERN-066"],
 "Do not re-raise: keep the clock; decide the season values (Jordan's). Readers (chronicle, storybar, arc) observe and never drive (hash unchanged).",["N","S"],vb=["K1:KILLED the season_terms cull (keep the clock)"],seeds="0",seasons=2,control=True)
holds("HOLDS: governance structure: the write gate is the one write path, seat/office layer, arrangements loader and the proceeding are sound as structure","governance",
 ["04 §C.1","A1.P6"],["o2.md WORKS rows (D1, D3, D4, E1-E3, F1-F2: write gate, release, faction layer resolve/weight, arrangements loader)","p1_A1.md P6/P7 (arrangements loader HOLDS; pipeline HOLDS)","o8.md Family G (write gate and write matrix: 32 of 44 rows WORKS, gate path WORKS)"],
 ["o2.md:TALLY","o8.md:FAMILY G","p1_A1.md:P6"],["GOVERN-062","GOVERN-061","GOVERN-060","SEAMS-031","SEAMS-032"],
 "Do not re-raise structure: what fails is that the verbs that write these rows are never chosen (orphaned write-matrix rows: GOVERN-033) and a verdict writes nothing (SEAMS-006).",["S"],seeds="0-1",seasons=4)
# ---------------- K. what the plan will not fix (v13.md:613 and :275) ----------------
def nofix(title,cites,sources,deps,fixtext,notes,nj=False,carrier=None,vb=None,seasons=None):
    row(title,"GAP","plan",["cross"],["v13 §3.2","K1-1","M3","M4"],["R"],"FULL",cites,sources,V13,"0 (plan text)","CLOSE",fixtext,deps,"n/a",carrier=carrier or [],vb=vb or [],nj=nj,notes=notes,seasons=seasons)
nofix("Plan will not fix: 'No score term is added' (C3-L10; ED-FA-0056 (B)): a verb formed, above zero and outranked stays unattempted if B43.04 (d)/B44.05 do not lift it",
 ["workplans/valoria_master_workplan_v13.md:613 (reopened: 'What v13 does not fix. No score term is added ... a verb that is formed, scores above zero and is outranked stays unattempted if the edit at B43.04 (d) or B44.05 does not lift it, or B44.05 stops on supply.')"],
 ["v13.md:613","k5.md:(ii)","o1.md:brief override"],["CHOOSER-001","CHOOSER-002","CHOOSER-049","CHOOSER-050","PLAN-031"],
 "Reconcile v13 §3.2 with Jordan's override (a new decision term is licensed where decisions run on nothing); state at B43.04/B44.05 what lifts and what does not.",
 "K5: B43.04 (d)'s STOP -> slot-reader edit overturn was on rulings that do not cover the other five governance verbs; the war/travel/governance carriers differ in strength.",
 nj=True,carrier=["B43.04","B44.05","B47.07"],vb=["K5:UPHELD weakest call in the chain"])
nofix("Plan will not fix: how often wars start is content (B45.01 cells held back + B98's two dials); declare/march/retain may stay at att 0",
 ["workplans/valoria_master_workplan_v13.md:613 (reopened: 'How often wars start is content ... the three verbs may stay at att 0, and then R-04.c4, R-07.c and R-05.b read that cause at B99')","k5.md (iii) fix 3 (the evidence ED-FA-0056 was ruled on: argue/covenant on one's own creed score up to 10 where declare forms, declare's pursuit below 0 for 11 of 13)"],
 ["v13.md:613","k5.md:(iii)","c_war.md:BS-7"],["WAR-001","WAR-004","WAR-005","PLAN-029","PLAN-043","CHOOSER-057"],
 "State at B98 which of the two dials (B98.07, B98.14) is expected to lift march; the data form is falsified (aim/stance/cells 0-3 turnover acts); war needs BS-1/2/4 plus motive content.",
 "G10 does not change this: no war, rising or succession in 10 seasons of 3 seeds (strife_10 UNOBSERVED OW/SZ/OP/WN).",nj=True,carrier=["B45.01","B98.07","B98.14","B22.29","B23.12"],seasons=10)
nofix("Plan will not fix: a seat emptied by a natural death may stay empty (B37.10 refill unowned): at 10 seasons a vacated seat stays vacant",
 ["workplans/valoria_master_workplan_v13.md:613 (reopened: 'A seat emptied by a natural death may stay empty')","g10.md 10-SEASON TABLES (seed 2 off_guild_comptroller vacant s1-s10, seed 0 s8-s10, seats refilled 0)","g10/lite_s0/seasons.jsonl (reopened: seats_held 33 at s8, s9, s10)"],
 ["v13.md:613","k1.md:3","g10.md:SEASONS 7-8"],["GOVERN-016","GOVERN-019","CHOOSER-059","PLAN-034","PLAN-051"],
 "Name the refill route per seat basis (inheritance -> succeed; appointed -> confer; elected -> bench) before B37.10's rate goes live; the plan's own refill reading is B37's DEATH CENSUS 'refilled' column.",
 "KS-C: the failing link IS observed (B37 batch gate reads refilled per death, p32:34) but only after the death dial is on.",carrier=["B37.10","B43.04","B38.61"])
nofix("Plan will not fix: two-season gates (P10) cannot see four-season drift, and no campaign-level balance instrument exists (CLAUDE.md §7)",
 ["workplans/valoria_master_workplan_v13.md:613 (reopened: 'Two-season gates (P10) cannot see four-season drift before B99, and no campaign-level balance instrument exists (CLAUDE.md §7)')","g10.md SEASON 5-6 (events x3.8 at s5; famine deaths s6-s8; none visible inside a two-season window)","x4.md receipt 7 (B98.25/.27/.29/.31 two-season rules have nothing to read: no shortage before season 3; confirmed at a second seed)"],
 ["v13.md:613","g10.md:SEASON 5","x4.md:RECEIPT 7","k5.md:K1-6"],["ECONOMY-006","ECONOMY-007","ECONOMY-008","ECONOMY-009","PLAN-070","PLAN-048"],
 "G10 turns this from a stated limit into a measured one: the first physical famine, the duty wave and the first duel death all fall after season 4. Quote horizons with every verdict; A-114 is the plan's cap.",
 "No campaign-level instrument has a live successor (tools/balance_oracle.py RETIRED); arms.py compares one mechanic only.",carrier=["B98.25","B98.27","B98.29","B98.31","B99"],seasons=10)
nofix("Plan will not fix: a named teller on hearsay (H-271, H-272) has no carrier, while B25.20/B38.22/B98.16/.47/.72 weight that path",
 ["workplans/valoria_master_workplan_v13.md:613 (reopened: 'A named teller on hearsay (H-271, H-272) has no carrier.')","s6.md 6 gap 7 (B25.20 tied term new code p30c:443, B38.22 p40c:124, B98.16 row 17, B98.47, B98.72 build on the 0.2% path)"],
 ["v13.md:613","s6.md:gap 7","ks_c.md:gap 7","o4.md:P2"],["EPISTEMIC-001","EPISTEMIC-003","EPISTEMIC-004","PLAN-041","PLAN-054"],
 "Either build the teller deposit (epistemic._ch_reach, reuse Claim.chain, ~40 lines, uncarried) or hold the weighting positions with trigger 'tell forms and retells' (KS-C: holding B25.20 means holding B98.47 too).",
 "KS-C softened: B38.22 is also new code, so B25.20 is not the only new code; its cite says options.py but the owner is person_q.py:3214.",carrier=["B25.20","B38.22","B98.16","B98.47","B98.72"])
nofix("Plan will not fix: R-05.b 'built out n of n' and R-04.a/c2 may read att 0 / no at M3-M4: B43.04 (d), B44.05 on supply and revoke (H-207 A) can end without an edit",
 ["workplans/valoria_master_workplan_v13.md:275 (reopened: 'A third, the largest: built out n of n needs every verb, and verbs whose one carrier may end without an edit ... read att 0 at B35 too. Against M4: R-04.a and R-04.c2 have one carrier, B43.04 ... R-04.a also names revoke, which H-207 (A) leaves undriven')","k5.md (iii) fix 2 (applied at HEAD)"],
 ["v13.md:275","k5.md:fix 2","v1.md:D-1b"],["PLAN-036","PLAN-042","PLAN-043","PLAN-029"],
 "The risk is now stated (PLAN-036 SUPERSEDED); what remains is that no mechanism can make n of n true while the response-side term is undecided.",
 "Stated at M3/M4 only after K5's fix 2 landed in the tree.",carrier=["B43.04","B44.05","B45.01","B99"])
nofix("Plan will not fix, and does not state: oblige re-formed while in force (101 duty.already), argue to an absent hearer (536/665), H-263/H-350 text, terrain.py:190 residue",
 ["k5.md (ii) Premises with no carrier and no stated non-carry (G6 oblige formed while in force 101 duty.already; H-270 argue to absent hearer 536/665; settlement_layer row module_contracts.yaml:598-611; H-263/H-350 text; terrain.py:190 residue)","ks_c.md gap 10 (argue half OVERTURNED: B22.09 and B98.89 carry it; oblige half upheld: 0 plan hits for duty.already)"],
 ["k5.md:(ii)","ks_c.md:gap 10","s6.md:gap 10"],["CHOOSER-010","CHOOSER-012","PLAN-057","PLAN-058","PLAN-059","HYGIENE-019"],
 "Small stale-text items may be dropped under §0 but are unlisted; the oblige formation trim is a person-side decline on his own live oblige (conformant); the argue fix is data (telling_hearers -> seen_since_move on its own reading).",
 "53% of all attempts are refused (1,578 of 2,969): the churn costs scenes, not state.",carrier=["B22.09","B98.89"])
