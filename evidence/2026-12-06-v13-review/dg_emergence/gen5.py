from lib import *
RQ="engine/season/requirements.yaml"
# ---------------- F. THE NINE: conjunct status and which gate observes ----------------
row("THE NINE read 3 of 9 met, 20 of 37 conjuncts held, DOC-DERIVED from status strings, not an execution reading",
 "GAP","plan",["cross"],["R-01","R-02","R-03","R-04","R-05","R-06","R-07","R-08","R-09","§0.2"],["N"],"RAN",
 ["x_registers.md THE NINE (R-01 3/3; R-02 2/2; R-03 3/3 but R-03.c pin red; R-04 2/9; R-05 0/3; R-06 2/5; R-07 2/4; R-08 2/3; R-09 4/5 with R-09.a pin red; 20/37 DOC-DERIVED; m1_acceptance: stub 0 PASS, same-seed hash PASS, nine 3/9 FAIL, 24 seeds x4 seasons zero invariant violations)","engine/season/requirements.yaml (holds: lines; register --requirements)"],
 ["x_registers.md:THE NINE","s6.md:0","ks_c.md:3"],RQ,"2 (register: mechanism by §0.05 only where code reads it)","NONE",
 "The count is process reference; the reading that counts is each conjunct's own argv (aperture, governance_spine play, corpus_run, chronicle). 'm1_acceptance' says so itself (DOC-DERIVED row).",
 ["PLAN-042","PLAN-043","PLAN-044","PLAN-045","PLAN-046","PLAN-047","PLAN-049"],"n/a",seeds="0",seasons=4,
 notes="v13.md:615 'THE NINE after v13' reads 17 conjuncts unmet (20 of 37); R-03.c/R-09.a counted held but their pin tests are red at HEAD (P15 deselects them until B99).")
row("R-04.a and R-04.c2 have ONE carrier (B43.04); branch (d) may close as a reading; revoke is undriven (H-207 (A)) so neither plausibly reads yes",
 "GAP","governance",["cross"],["R-04.a","R-04.c2","K1-1"],["R"],"FULL",
 ["workplans/valoria_master_workplan_v13.md:275 (reopened: 'R-04.a and R-04.c2 have one carrier, B43.04 ... R-04.a also names revoke, which H-207 (A) leaves undriven')","ks_c.md 3 R-04.a (B43 gate quotes aperture att/ex/via before/after v13p3:26; aperture.py:1015,1053) and R-04.c2 (governance_spine.py:557-569 loop line)","g10/spine/play_*.txt (reopened: responded 0 in all 9 plays)"],
 ["s6.md:2 R-04.a/c2","ks_c.md:3","k5.md:(ii)","v1.md:D-1b"],"engine/season/loop/effects_governance.py","2","NEW",
 "Gate CAN observe both (aperture att rows; spine loop line). 'responded' needs revoke/open_case/arrest vs a withholder, 'filled' counts any opened seat-hold (so confer counts); heir claims still need the outcome term.",
 ["PLAN-043","PLAN-036","CHOOSER-051","GOVERN-007","GOVERN-064"],"IMPROVE",carrier=["B43.04","B47.07"],
 vb=["KS-C:SHARPENED","K5:UPHELD (M4 expected reading did not say so; now stated at v13.md:275)"],seeds="0-2",seasons=12,
 notes="Gate sees it; the carrier is the weak link. After the v13 amendment M3/M4 state the risk (v13.md:275), so PLAN-036 is superseded; the substantive gap (a verb outranked stays unattempted) stays.")
row("R-04.c1/c4/c5/c6/c7 (unread): every gate observes its conjunct, but c4/c5(ii) need a chosen march, c6 B12c's own gate will read red, c7 ends 4 of 20 runs",
 "GAP","plan",["cross"],["R-04.c1","R-04.c4","R-04.c5","R-04.c6","R-04.c7"],["R","S"],"FULL",
 ["s6.md 2 (c1 B36 chronicle --seed 0 --seasons 2; c4/c5/R-07.c aperture 1 s at B22 close v13.md:541 [UNVERIFIED]; c6 valley + BUILT OUT, B12c gate p28:22,25; c7 B44.02, 4 of 20 runs end, v13.md:596)","ks_c.md 3 (c6 B12c REQUIREMENT treats any of restore, work, sabotage, requisition, found, build not built out as failed: 'will probably read red'; c7 20-run test stays red requirements.yaml:625)"],
 ["s6.md:2","ks_c.md:3","k5.md:(ii)"],RQ,"2","CLOSE",
 "Re-scope B12c's REQUIREMENT the way B21b was re-scoped by Jordan (declare/march/retain), plus the v13 §3.2 line; c7 is not met by B44.02 on its own figure; c4 may stay att 0 and read that cause at B99.",
 ["PLAN-044","PLAN-045","PLAN-046","WAR-029","ECONOMY-047","GOVERN-031"],"IMPROVE",carrier=["B12c","B22.33","B44.02","B36.06"],
 vb=["KS-C:CONFIRMED (gate sees each)","K5:R-04.c6 RISK; R-04.c1 UNVERIFIED"],notes="train is already built out at 4 seasons (s2.md:126) so B22.13/B45.01 add no reach for c1.")
row("R-05.a/b/c: b is the whole table ('built out n of n', 21/19/21 of 70): B45.01 adds a reading and cannot move it; a corpus_run did not finish in 30 min",
 "GAP","plan",["cross"],["R-05.a","R-05.b","R-05.c","R-06.a"],["R","N"],"FULL",
 ["v1.md D-1b (R-05.b is the whole-table conjunct, n=len(VERB_TABLE); reading records 21/19/21 of 70; holds is unread and B99's alone A-114; B45.01 cannot move R-05.b's holds)","x_registers.md (corpus_run did not complete in >30 min CPU, killed: R-06.a/R-08.a read by its first question only per s6)","ks_c.md 3 (R-05.a/b/c gates: corpus_run class line, BUILT OUT block counts only acts the chooser formed requirements.yaml:657-668, NULL SCENES)"],
 ["v1.md:D-1b","k5.md:D-1","ks_c.md:3","s6.md:2"],RQ,"2","CLOSE",
 "State at M3/M4 that n of n cannot plausibly read yes by the named batches; verbs whose one carrier may end without an edit (B43.04 (d), B44.05 on supply) read att 0 at B35 too. Fix the plan's words, not the table.",
 ["PLAN-042","PLAN-029","PLAN-032","CHOOSER-053","CHOOSER-057"],"n/a",carrier=["B45.01","B98.07","B98.14","B99"],
 vb=["V1:D-1 WRONG at HEAD (carrier exists B45.01), D-1b PARTIAL","K5:CONFIRMED R-05.b cannot plausibly reach yes"],notes="Carrier for declare/march/retain cells exists since v13 (B45.01); the whole-table claim in P5:161 ('yes') is unsupported (K5).")
row("R-06.a/R-08.a: corpus_run reads only each case world's first question of p_a, so the rank line can clear while 85% of tops stay drawn",
 "GAP","chooser",["cross"],["R-06.a","R-08.a","R-06.d","K1-2"],["S","R"],"FULL",
 ["s6.md 2 R-06.a (harness/corpus_run.py:1150-1170 samples each case world's FIRST question of p_a; 16 other verbs stay uncelled: argue, covenant, tell, forgive, arrest, pardon, raze, marshal)","ks_c.md 3 R-06.a (confirmed Partial; tell is uncelled by design rosters.yaml:5513-5518; argue/covenant cells a 'judgment the build position does not own' :5446-5456; pursuit cells cannot move tops won on stance 8.0; after B45.01 17 verbs stay uncelled, not 16)","ks_c.md R-06.d (argv scores a built realm with no season played decision_spread.py:468; 'holds: yes' rests on one seed clearing 0.5 by 6 of 516)"],
 ["s6.md:2/6","ks_c.md:3/gap 6","p1_A5.md:L0"],"engine/season/harness/corpus_run.py","2 (instrument)","CLOSE",
 "State the instrument's scope at B99 and read the deciding term's share with choose.deciding_term (choose.py:981) instead of extending cells (s6 gap 6 fix OVERTURNED by KS-C).",
 ["PLAN-047","PLAN-048","CHOOSER-006","CHOOSER-067"],"EDIT",carrier=["B45.01","B99"],
 vb=["KS-C:OVERTURNED the DATA fix (cells cannot move stance-won tops); gate narrowness CONFIRMED"],notes="R-06.b/c: B45.02 corrects a false sentence and deletes c (always passes); nothing owed.")
row("R-07.c/d, R-08.a, R-09.a/b: gates observe (aperture 1 s + stance receipt; B99 reading; control not yet run for R-09.b); c needs a fought field",
 "GAP","plan",["cross"],["R-07.c","R-07.d","R-09.b","R-09.a","R-03.c"],["S"],"FULL",
 ["s6.md 2 (R-07.c aperture 1 s + _eff_march stance receipt, same march risk as c4; R-07.d passes on its argv @9962cb7 B99 closes; R-09.b aperture prints yes @8d32955 B99; R-03.c/R-09.a stale pins)","ks_c.md 3 (R-09.b: conjunct's default-pool control never run requirements.yaml:1102-1106; R-03.c OVERTURNED collision: stored hash constant test marked shipped_pin, P15 deselects it until B99 v13.md:112,114)"],
 ["s6.md:2","ks_c.md:3","k5.md:(ii)"],RQ,"2","NONE",
 "B99 owes the R-09.b default-pool control and the R-03.c/R-09.a re-pin; there is no collision with B28's gate (P15 reads green as 'green but for carried reds').",
 ["PLAN-049","PLAN-050","PLAN-135"],"n/a",carrier=["B99"],vb=["KS-C:R-03.c collision OVERTURNED"],
 notes="C3 found R-03.c/R-09.a pin tests red at HEAD while holds: yes: the 'holds' lines for them are false on HEAD until B99.")
