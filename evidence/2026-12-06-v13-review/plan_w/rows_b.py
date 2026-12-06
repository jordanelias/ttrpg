from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)

R('D-1: ED-FA-0056 (i) "content pass for the cells" had no carrier; B45.01 widened to declare, march, retain (cells held back)','PLAN-DEFECT',S,v13(5),
  [v13(5)+':46,:69,:74,:80 (V1: heading, content-pass paragraph, HASH MOVERS, LANDS IT)','registers/editorial_ledger_fa.jsonl:2-3','cmd: git log -S"ED-FA-0056 (i)\'s content pass" -> 36e16eed0 (V1)',V13+':626'],
  ['f3.md:D5.1 (ranked change 1)','k3.md:D5.1 KEPT/SHARPENED','f4.md:D-1','k4.md:D-1 FAITHFUL','k5.md:D-1','v1.md:D-1 WRONG','ledger_claims.md:D-1'],
  grade='RAN',verified_by=['K3:KEPT (widen B45.01, no new position)','K4:FAITHFUL','K5:CONFIRMED (adds a reading; cannot move R-05.b)','V1:WRONG at HEAD for the original no-carrier claim (carrier exists after amendment; F3 grep ran on pre-amendment tree)'],
  premise=['R-05.b','R-04.c4','R-07.c','ED-FA-0056'],ners=['R'],
  fix=CL('applied: B45.01 reads the three verbs cells; B98.07/.14 quote the rows; PR body holds back the cell VALUES',14),carrier=['B45.01','B22.29','B23.12','B98.07','B98.14'],
  notes='Cell VALUES (how often wars start) are Jordan content, held back ED-1094.')

R('B45.01 carrier defects: WHERE omits the declare/march/retain cells it may re-value; GATE omits the aperture rows; "seven cells" counts axes','PLAN-DEFECT','OPEN',v13(5),
  [v13(5)+':70 (reopened: WHERE lists uncelled keys and five verb keys per axis only)','engine/season/rosters.yaml tables.alignment.cells (declare numeric on 4 of 7 axes; march 4; retain 4; V1 read by yaml)',v13(5)+':72,:25 (GATE line vs REQUIREMENT)'],
  ['v1.md:D-1 small defects (a)(b)(c)'],verified_by=['V1:small defects (a),(b),(c) found in the carrier'],
  fix=CL('add the three verbs cell keys to B45.01 WHERE; add aperture rows to GATE; say "seven axes", not seven authored cells. Text only.',3),carrier=['B45.01'])

R('B45.01 widening cannot move R-05.b (whole-table "built out n of n", 21/19/21 of 70); it supplies a reading only','GAP','OPEN',RQ,
  [RQ+':657-668 (R-05.b text, n = len(VERB_TABLE))',RQ+':699 (reading 21/19/21 of 70; "this conjunct is the whole table")',v13(5)+':25 ("BUILT OUT is read after B98.07 and B98.14")'],
  ['ledger_claims.md:D-1b','k5.md:D-1 capability','v1.md:D-1b PARTIAL','f3.md:D5.1'],grade='PARTIAL',
  verified_by=['V1:PARTIAL (cannot move holds; B99 alone; clean 0 for the three, not merely att 0)','K5:CONFIRMED (plausible but unmeasured; at shipped stance cells cannot clear a stance-led top: argue/covenant up to 10 vs declare pursuit below 0 for 11 of 13)'],
  premise=['R-05.b','K1-1'],ners=['R'],
  fix=('NONE','B45.01 + B98.07/.14 dials may lift the three verbs only in combination; plan states they may stay att 0 (v13.md:613). B99 reads the cause.',None,True),carrier=['B45.01','B98.07','B98.14','B99'],
  notes='Part 1 swept dials alone: 0-3 turnover acts. No run of cells+dials together exists.')

R('B43.04 / B44.04 sentence "B43.04\'s edit is named from B44.04\'s design" had no edge and no basis; narrowed, lanes proceed independently','PLAN-DEFECT',S,v13(1),
  [v13(1)+':149 (B47.07 GATE sentence rewritten)',V13+':586',v13(4)+':194-197 (B44.04 scoped move/migrate)','engine/season/hole_register.yaml:4591 (reopened: H-207 cite "(A) ... a computed revoke is NOT driven")'],
  ['p3a2.md:X1','p3a3.md:F2','f3.md:D2.2/D1.3','k3.md:D2.2 NARROWED','f4.md:D-2','k4.md:D-2 FAITHFUL','k5.md:D-2 (F4 sub-claim "no (A) clause" WRONG)'],
  verified_by=['K3:NARROWED','K4:FAITHFUL (revoke clause holds; receipt cited :4596 = H-208)','K5:CONFIRMED; F4 sub-claim WRONG'],
  fix=CL('applied: classes are inputs not a design; establish, confer, requisition, dispatch, convene closed by no ruling, B43.04 is their one carrier',2),carrier=['B43.04','B44.04','B47.07'],
  notes='B43.04 (d) is now an edit at the owner (v13_part3.md LEAST CODE line), not a STOP: the F3 producer fix overturned by K3/F4 stands in the current tree.')

R('B43.04 (d): STOP replaced by an edit at the existing slot reader (rung 3); F3 producer fix overturned by K3/F4, later reinstated in the tree','CONFLICT','OPEN',v13(3),
  [v13(3)+':LEAST CODE line (reopened: "(d) is an edit at the owner (rung 3), not a STOP")',v13(4)+':226 (B44.05 itself edits a slot reader)','k5.md:(i) "Wrongly overturned: B43.04(d) STOP"'],
  ['f3.md:overturned fix','k3.md:KEPT STOP on least-code grounds','f4.md:D-2','k5.md:(i)','s5.md:F4','ks_b.md:5(a)','ks_c.md:gap 1','p3a2.md:X1'],
  conflicts=[{'source':'k3.md','claim':'B43.04(d) stays STOP on least-code grounds (C3-L10 bars a NEW term only; B44.05 itself edits a slot reader WP13.md:631)','evidence':'k3.md; f4.md:D-2'},
             {'source':'k5.md:(i)','claim':'STOP was wrongly kept: ED-FA-0056(B), H-207(A), C3-L10 cover only war verbs/revoke/new terms; B43.04 is R-04.a/R-04.c2 sole carrier and (d) is the branch Part 1 ranks predict (establish -0.13, confer +0.02 vs top 8.0)','evidence':'k5.md:(i); p1_A5.md:49-50; v13_part3.md:62'},
             {'source':'tree at HEAD','claim':'LEAST CODE line says (d) is an edit at the owner (rung 3), not a STOP; size unverified ("tens of lines", K1 ~60)','evidence':v13(3)+':LEAST CODE line (reopened)'}],
  grade='FULL',verified_by=['KS-B:upheld in mechanism (goal_lean returns 0 unless source need, choose.py:435-446; vacancies are classed referents world_q.py:4680-4681) size unverified'],
  premise=['R-04.a','R-04.c2','K1-1'],ners=['R'],layer='2; 04 §A.2 decision/ (AX-2)',
  fix=('NONE','Tree already reads edit; adjudicate whether the K3 STOP rationale is dead. Size of (d) is the plan own estimate.',None,False),carrier=['B43.04','B44.05'],
  notes='Not adjudicated by Fable; the tree text is the latest reading. Also CHOOSER category.')

R('B98.07/.14 read loyal acts and a score-top share only; R-05.b could end unread -- reading clause added (quote, not assert)','PLAN-DEFECT',S,v12('44'),
  [v12('44')+':318,:414 (D-3 appended)',v12('44_cont2')+':427',v12('44')+':321 (rule reads loyal acts)'],
  ['f3.md:D6.1','k3.md:D6.1 KEPT','f4.md:D-3','k4.md:D-3 FAITHFUL','k5.md:D-3 CONFIRMED'],
  verified_by=['K3:KEPT','K4:FAITHFUL','K5:CONFIRMED'],fix=CL('applied: probes print formed/offered/att of declare, march, retain and of establish, confer, requisition, dispatch, convene (H-615 (2)) plus oblige share; B98.99 names verbs still at att 0',3),carrier=['B98.07','B98.14','B98.99'],
  premise=['R-05.b'],notes='Collapse bound itself NOT added: see B98.07 rule row.')

R('B98.07 rule "smallest passing stance_scale of {0.2,0.4,0.8}" has no collapse bound; smallest is the MOST damped and can select an oblige flood','PLAN-DEFECT','OPEN',v12('44'),
  [v12('44')+':314-319 (rule, tests (a)-(c), no oblige-share bound)','engine/season/decision/choose.py:82 (0.2 gentlest swept value)','p1_A5.md:62 (0.8 -> oblige 236 of 459 = 51%; 65% with need-first + aim 1)'],
  ['p3a2.md:X3','s5.md:F5','s6.md:gap 5','ks_b.md:5(c) upheld','ks_c.md:gap 5 upheld','f4.md:D-3 (quote only)'],
  grade='RAN',verified_by=['KS-B:upheld and properly hedged','KS-C:upheld','K5:ordering holds only to "after the attempt" (B44.05 can STOP, B98 still opens)'],
  premise=['K1-2','A5.G6','NERS:S'],ners=['S'],layer='2; 04 §A.2',
  fix=CL('add a clause to B98.07: modal-verb share not above control, no governance or war att below control (S6); F4 applied only a quote',3),carrier=['B98.07'],sal='IMPROVE',
  notes='F5/S6 fix is a text edit at the item; V2 binds tests, B98.15 already reads attempts (p44:426).')

R('K1-3 gate B37.10 (natural death ON) on the motive build: sources split on the remedy; plan took a reading + A-15','CONFLICT','OPEN',v12('32'),
  [v12('32')+':254-270 (B37.10 SHIPPED ON (A-15); DEPENDS ON .04,.06,.09 only)',v13(4)+':263 ("No gate; B44 does not wait on B37")',v12('32')+':262 (B37.10 step 4 reading, D-31)',v12('32')+':34 (B37 DEATH CENSUS refilled column)','p1_A5.md:64 (illness_rate 0.05: died 5 vs 0, tenure.closed 7 vs 4, 0 refills)'],
  ['p3b.md:§3 K1-3 ABSENT','p3a2.md:X2','s6.md:gap 4','f3.md:K1 table','f4.md:D-31','ks_c.md:gap 4','k5.md:K1-3'],
  conflicts=[{'source':'p3b.md:§3','claim':'ABSENT: add GATE Batch B44w (or STOPS IF) on B37.10; costs 0.4 h','evidence':'edge list p3b_edges.json; B37 gates v12 part32:18-24'},
             {'source':'s6.md:gap 4','claim':'add GATE B43 and B44w to B37 block','evidence':'p32:18-28 no gate; v13p4:268 (really :263)'},
             {'source':'ks_c.md:gap 4','claim':'B44w edge unjustified (travel, not refill); B43 edge orders confer refill but cannot save heir seats without a succeed carrier; refill is observed at p32:34','evidence':'ks_c.md §3 K1 #3, §4 gap 4'},
             {'source':'f4.md:D-31','claim':'no gate; B37.10 step 4 quotes vacated/filled before/after; "A seat emptied by a natural death may stay empty" stated at V13 §3.2','evidence':'v13.md:613 (reopened)'}],
  grade='FULL',verified_by=['K5:acceptance rests on Jordan A-15','KS-C:SOFTENED'],premise=['K1-3','A5.LP-B','R-04.c2'],ners=['R'],
  fix=('NONE','Plan accepts the limit: reading, not gate. Whether to add GATE B43 on B37 is the open call.',None,True),carrier=['B37.10','B37.99'],
  notes='Not adjudicated. A-15 is Jordan ruling (natural death on).')

R('B37.10 reading and "What v13 does not fix" paragraph added (vacated/filled before/after; seats may stay empty; two-season gates blind)','PLAN-DEFECT',S,V13,
  [V13+':613 (reopened)',v12('32')+':261-262 (B37.10 step 4)'],
  ['f4.md:D-31','k4.md:D-31 FAITHFUL (B98 rows 36/38/39 are season multipliers, none vacates a seat)','k5.md:K1 traceability'],
  verified_by=['K4:FAITHFUL','K5:K1-3 "seats will empty, refill likely uncarried; stated"'],fix=CL('applied',7),carrier=['B37.10','B99'])

R('M3/M4 expected readings did not state that built out n-of-n and R-04.a/R-04.c2 read no at B35/B36; risk lines added','PLAN-DEFECT',S,V13,
  [V13+':275 (reopened: "A second ... A third, the largest")',V13+':613'],
  ['k3.md:D5.1 missed (M3 promise at B35)','k5.md:fixes 2,3'],verified_by=['K3:MISSED by F3','K5:fix 2/3 applied'],
  fix=CL('applied',4),carrier=['B35.99','B43.04'],premise=['R-05.b','R-04.a','R-04.c2'],
  notes='K5 fix 8 (16 -> 17 unmet conjuncts, 20 of 37 held) also applied at v13.md:615.')

R('D-33: ED-PC-0064 (which fight A-31 window is read on) closed by ladder as OPTION A; YIELD_OB[death] listed for Jordan','PLAN-DEFECT',S,v13(1),
  [v13(1)+':94 (reopened: "ANSWERED (ladder steps 3, 4)"; test encodes it in code)','registers/editorial_ledger_pc.jsonl:4','modules/combat/config.py:276-280 (YIELD_OB owner tag)','tests/valoria/test_combat_opposed_rule_shape.py:16-18 (K5)'],
  ['p3a3.md:§5','f4.md:D-33','k5.md:D-33 CONFIRMED/OVERREACH','ledger_claims.md:D-33'],grade='PARTIAL',
  verified_by=['K4:FAITHFUL','K5:CONFIRMED step 4; sub-argument "second ladder for one quantity" OVERREACH (fixed in P1:94 text); (iii) curve test gone, only docstring :7'],
  premise=['ED-PC-0064'],ners=['S'],fix=CL('applied: P1:94 text; ledger row closes when B47.03 runs',None),carrier=['B47.03','B42.05'],
  notes='Ledger row still reads needs_jordan true until B47.03 runs (K5: "closed by the ladder" overreach in PR wording). Listed for Jordan overrule: how often a death-terms duel stops short.')

R('D-34: ED-SE-0065 (2) closed: feeding-order half superseded by B12b.39; seed/walk half = two shipped settings with owners','PLAN-DEFECT',S,v13(1),
  [v13(1)+':92','engine/season/queries/world_q.py:1925-1933 (B12b.39)','engine/season/data/fixtures.py:802-804,:811-813 (H-527, H-528)','x_aperture_4_0.txt:10,211-216 (realm seed 0, 4 seasons: settlements_empty 0, larder_draws_from_another_rung 6; K5)','registers/editorial_ledger_se.jsonl:8'],
  ['p3a3.md:§5','f4.md:D-34','k4.md:D-34','k5.md:D-34','ledger_claims.md:D-34'],grade='PARTIAL',
  verified_by=['K4:FAITHFUL','K5:CONFIRMED; F4 "four-season reading not run by anyone" WRONG (x_aperture_4_0.txt exists, one seed)'],
  premise=['ED-SE-0065'],fix=CL('applied: ledger row closes at B47.03; REOPEN if a settlement reads empty while a seated rung holds stock',None),carrier=['B47.03','B99'])

R('ED-IN-0405 (2) (rival_precedence ships draw; two calls) stays needs_jordan: survives all five ladder steps','HOLDS','OPEN','registers/editorial_ledger_in.jsonl',
  [v13(1)+':93','engine/season/data/fixtures.py:600 (rival_precedence="draw"; p3a2 B47 HOLDS)','x_registers.md (open needs_jordan: ED-IN-0405, ED-PC-0064, ED-SE-0065)'],
  ['p3a3.md:§5','f4.md:D-32','x_registers.md'],verified_by=[],nj=True,fix=('NONE','not re-litigated (Jordan: CLAUDE.md v13 §6)',None,True),carrier=['B47.04'],
  notes='ED-IN-0405 (1) answered by B47.04 (a value). Only live needs_jordan after D-33/D-34.')

R('PR #661 held-back list (ED-1094): ED-IN-0405 (2), cell VALUES of declare/march/retain, J-03/J-07/J-10, B98 split, one-batch-per-lane, PLAN.md','HOLDS',S,V13,
  [V13+':344 (reopened: "§6.4, §6.5 and §6.8" held; §6.6 and §6.7 closed and listed for overrule)','f4.md:D-35','k4.md fix 5'],
  ['f4.md:D-35','k4.md:fix 5 applied','k5.md:fix 9 (PR wording)'],verified_by=['K4:FAITHFUL (fix 5)','K5:OVERREACH wording ("closed by the ladder")'],nj=True,
  fix=('NONE','applied; decided by ladder and listed for overrule, not held: ED-PC-0064 A, ED-SE-0065 closed, §6.6 by B39.23 move, B39a/M5 at B39',None,True),
  notes='Held: B98 split (Jordan lever for tail, V13 §6.4), relaxing one open batch per lane (§6.5), architecture/PLAN.md (§6.8).')

R('Named teller on hearsay (H-271, H-272) has no carrier: now stated as a non-carry','PLAN-DEFECT',S,V13,
  [V13+':613 (reopened: "A named teller on hearsay (H-271, H-272) has no carrier")','p1_A2.md (20 of 9,108 told_by claims name a teller; retell 0)'],
  ['k5.md:fix 3 and emergence row','s5.md:F3','s6.md:gap 7'],verified_by=['K5:applied'],premise=['A2.S3','K1-6'],fix=CL('applied',1),carrier=['B44.01','B98.17'])

R('R-05.b whole-table "built out n of n" cannot plausibly reach yes by the named batches; plan P5 "yes" unsupported','GAP','OPEN',RQ,
  [RQ+':657-668',RQ+':699 (21/19/21 of 70)','x_registers.md (built out 25 of 70; 45 unbuilt)'],
  ['p3a3.md:F4','k5.md:(ii) R-05.a/.b/.c','s6.md:§2 R-05.b','ks_c.md:§3'],grade='PARTIAL',
  verified_by=['K5:whole table cannot plausibly reach n of n; P5:161 "yes" unsupported','KS-C:gate sees it (BUILT OUT block counts only chooser-formed acts)'],
  premise=['R-05.a','R-05.b','K1-1'],ners=['R'],
  fix=('CLOSE','Name verbs no batch BUILT OUT line carries (succeed, arrest, fight, capture, forgive, restore/work/found choice) in V13 §3.2 non-carry and M3 risk line.',3,False),carrier=['B43.04','B44.05','B45.01','B12c','B32.25','B22.30'],
  notes='p3a3 F4: six verbs named by no BUILT OUT line (capture, declare, retain, ...); declare/march/retain now carried by B45.01.')

R('R-04.a and R-04.c2 have one carrier (B43.04); branch (d)/STOP or an edit that does not clear leaves both "no"; revoke undriven (H-207 (A))','GAP','OPEN',RQ,
  [RQ+':434-445 (R-04.a names requisition; revoke)','engine/season/hole_register.yaml:4591 (H-207 (A))',v13(3)+':65 (test requires an attempt through a seat)','p1_A5.md:49-50 (establish -0.13, confer +0.02 vs top 8.0)'],
  ['p3a3.md:F2/§4','k5.md:R-04.a,R-04.c2','s6.md:§2','ks_c.md:§3 R-04.c2 sharpened (responded needs revoke/open_case/arrest attempted; revoke undriven, arrest no carrier)'],
  verified_by=['K5:cannot plausibly hold','KS-C:sharpened'],premise=['R-04.a','R-04.c2','K1-1'],ners=['R'],
  fix=('CLOSE','State at M4 that both read no if B43.04 closes as READING; R-04.a also holds only if revoke is chosen unaided. Text added at v13.md:275 (applied).',None,True),carrier=['B43.04'],
  notes='Partly applied (v13.md:275). Remaining: the carrier is conditional.')

R('R-04.c7 not met by B44.02 on its own figure: only 4 of 20 runs end with `determine` in CUT_A_VERBS','GAP','OPEN',v13(4),
  [V13+':596 (K5/KS-C: "4 of 20 runs end")',RQ+':625 (20-run test stays red)'],
  ['ks_c.md:§3 R-04.c7','s6.md:§2'],grade='PARTIAL',verified_by=['KS-C:gate sees it but the carrier is not enough'],premise=['R-04.c7'],ners=['R'],
  fix=('NONE','B44.02 is a one-roster-symbol edit; the 20-run condition needs more endings.',None,False),carrier=['B44.02','B44.R2'])

R('R-04.c6 (valley + found/build/work built out): B12c own gate probably reads red; works route needs cells P11 bars','GAP','OPEN',v12('28'),
  [v12('28')+':22,:25 (REQUIREMENT: restore, work, sabotage, requisition, found, build built out)',RQ+':602-609 (R-04.c6 text)',RQ+':697-699 (Jordan re-scoped declare/march/retain at B21b)','x_aperture_4_0.txt:95-160 (found/restore/sabotage/work formed 1-20, attempted 0)'],
  ['k5.md:R-04.c6 RISK','s6.md:gap 3','ks_c.md:gap 3 sharpened','t1.md:B12c'],grade='PARTIAL',
  verified_by=['K5:UNVERIFIED RISK','KS-C:B12c gate (IS-A-08) would fail today on the upkeep verbs; same pattern as B21b'],premise=['R-04.c6','R-05.b','K1-1'],ners=['R'],
  fix=('CLOSE','Re-scope B12c REQUIREMENT as Jordan re-scoped declare/march/retain at B21b, plus a V13 §3.2 line.',2,False),carrier=['B12c.19','B12c.20','B12c.21','B12c.22','B12c.28'],
  notes='B12c is on the critical path (15-16.9 h).')

R('R-04.c4 / R-04.c5(ii) / R-07.c: no batch moves them; B19/B20/B22 only read field.won+lost; march formed 11 attempted 0, fought fields 0','GAP','OPEN',v12('33_cont'),
  [v12('33')+':32 (B22 REQUIREMENT "expected above 0 [UNVERIFIED]")',V13+':541','x_aperture_4_0.txt:128,:290 (march att 0; FOUGHT FIELDS 0)','x_registers.md'],
  ['p3a3.md:F3/§4','f3.md:cross-lane obs (B22.29)','k5.md:R-04.c4 "needs march chosen; true movers are B98 dials"','s6.md:§2'],
  grade='RAN',verified_by=['K3:cross-lane observation','K5:UNVERIFIED'],premise=['R-04.c4','R-04.c5','R-07.c','K1-5'],ners=['R'],
  fix=('CLOSE','Plan states "march may stay att 0" (v13.md:613); B99 reads the cause. No batch edit moves it.',None,True),carrier=['B22.33','B19.99','B20.11','B98.61'],
  notes='F3: B22.29 lets march form only on a Field; realm has no war at seeds 0-2 so R-04.c4 reach may rest on declare (B45.01).')

R('R-06.a/R-08.a gate narrower than the claim: corpus_run reads each case p_a first question only; 17 verbs stay uncelled after B45.01','GAP','OPEN',v13(5),
  ['engine/season/harness/corpus_run.py:1150-1170','engine/season/rosters.yaml:5432-5518 (uncelled; 17 after B45.01, KS-C)',RQ+' R-06.a/R-08.a'],
  ['p3a3.md:F5','s6.md:gap 6','ks_c.md:gap 6 (fix overturned)','k5.md:R-06.a/R-08.a'],
  verified_by=['KS-C:observability upheld; S6 fix (extend cells to argue/covenant/tell) OVERTURNED: tell uncelled by design (rosters.yaml:5513-5518; P12), argue/covenant cells "a judgment the build position does not own" (:5446-5456)'],
  premise=['R-06.a','R-08.a','K1-2'],ners=['R'],
  fix=('CLOSE','State the instrument scope at B99; read deciding term share with choose.deciding_term (choose.py:981); add decision_spread --decisions to B45 gate quote (p3a3).',2,True),carrier=['B45.01','B99.01'],
  notes='Part 1: argue/covenant/tell make the >=4 realm tops at pursuit 0; pursuit-scale cells cannot move tops won on stance 8.0.')

R('R-06.d reads yes at 0.506 per referent; Part 1 RUN L reads 85% of tops decided by the draw per deliberation: instruments define "decided" differently','CONFLICT','OPEN',RQ,
  [RQ+':793,:802 (R-06.d reading 261/516, one seed, bar 0.5 [ASSUMPTION], seeds 1-2 and control not re-read)','engine/season/harness/decision_spread.py:468 (scores a built realm with no season played)','p1_A5.md RUN L0 (draw 329 of 387)'],
  ['s5.md:F9','s6.md:§2 note','ks_c.md:§3 R-06.d sharpened'],
  conflicts=[{'source':'requirements.yaml R-06.d','claim':'holds: yes at strict-top share 261/516 = 0.506 vs bar 0.5 (per referent, built realm, no season played)','evidence':RQ+':793,:802'},
             {'source':'p1_A5.md RUN L0','claim':'decider table: draw decides 329 of 387 deliberations (85%) in played seasons','evidence':'p1_A5.md RUN L0; s5.md:F9'}],
  grade='RAN',verified_by=['KS-C:CONFIRMED, sharpened (argv cannot see the stance term that builds in play)'],premise=['R-06.d','K1-2'],ners=['S'],
  fix=('NONE','B45.02 designates R-06.d the executing reading; B99.01 re-takes both. Flag, not resolved.',None,True),carrier=['B45.02','B99.01'])

R('R-03.c and R-09.a stale pins (holds: yes but pin tests red at HEAD) are carried by the first .99 re-pin and B99; P15 deselects shipped_pin tests','HOLDS','OPEN',RQ,
  [RQ+' R-03.c, R-09.a','tests/valoria/test_scene_sequence.py:247-251 (stored hash on built realm)','conftest.py:64-72,:133-137 (shipped_pin)',V13+':112 (P15),:114 (P17(1))'],
  ['p3a3.md:F7','s6.md:§2 R-03.c/R-09.a','ks_c.md:§3 R-03.c OVERTURNED collision'],verified_by=['KS-C:R-03.c collision claim OVERTURNED; carriers agree'],
  fix=('NONE','Red until first mover .99 re-pins by plan EXPECTED RED rule.',None,True),carrier=['B25.99','B26.99','B99.01'])

R('S6 runner-up: R-03.c red pin collides with B28 gate requiring test_scene_sequence.py green; no EXPECTED-RED line','PLAN-DEFECT','KILLED',v12('35_cont'),
  [v12('35_cont')+':113 (B28 gate)','conftest.py:64-72,:133-137','tests/valoria/test_scene_sequence.py:247-251',V13+':112'],
  ['s6.md:§6 runner-ups'],verified_by=['KS-C:OVERTURNED (shipped_pin mark; P15 deselects until B99; P17(1) "green but for carried reds")'],
  fix=('NONE','killed',None,True),kb='KS-C',notes='killed_by KS-C: the red test compares a stored hash on a built realm so conftest marks it shipped_pin; P15 deselects it until B99.')
