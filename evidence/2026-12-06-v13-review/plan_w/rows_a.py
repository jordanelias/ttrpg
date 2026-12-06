from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)

R('D-5: B45 batch block was duplicated (two headings, four STOP rows); second copy deleted in PR #661','PLAN-DEFECT',S,v13(5),
  [ 'cmd: diff of p3b_b45a.txt/p3b_b45b.txt = 0 lines (p3b.md §4; W author diff, evidence ledger D-5)', v13(5)+':18-136 (K4: one copy remains)'],
  ['p3b.md:§4 B45 block duplicated','f3.md:D3.3','k3.md:D3.3','f4.md:D-5','k4.md:D-5 FAITHFUL','ledger_claims.md:D-5'],
  grade='RAN',verified_by=['K3:SHARPENED (four STOP rows)','K4:FAITHFUL','K5:CONFIRMED'],
  fix=CL('delete second copy (applied)',-125),carrier=['B45'],
  notes='Applied. K4: B43 (part3:50,:166) and B47 (part1:32,:156) carry the same heading+boundary STOP pair; it predates the diff.')

R('D-6: reversed arrow "B44f -> B25 and B26" in V13 §4.2 and v12 part2; gate sits on B44f','PLAN-DEFECT',S,V13,
  [V13+':640 (reopened: "B25 and B26 → B44f (one FI batch at a time")',v13(4)+':19-20 (GATE: Batch B25 and B26 on B44f)'],
  ['p3b.md:§4 B44f direction text','f3.md:D2.1','f4.md:D-6','k4.md:D-6 FAITHFUL'],
  verified_by=['K4:FAITHFUL','K5:CONFIRMED'],fix=CL('applied: arrow reversed at v13.md and v12 part2',2),carrier=['B44f'])

R('D-7: ED-IN-0406 named as B47.05 future row id but it is the v13 adoption row','PLAN-DEFECT',S,V13,
  [V13+':680 (reopened: "ED-IN-0406 is this plan\'s adoption row")','registers/editorial_ledger_in.jsonl:155','references/id_reservations.yaml (next_free)'],
  ['f3.md:D4.2','k3.md:D4.2 KEPT low','f4.md:D-7','k4.md:D-7 FAITHFUL'],
  verified_by=['K3:KEPT','K4:FAITHFUL','K5:CONFIRMED'],fix=CL('applied: item names no number; reads next_free at its open',1),carrier=['B47.05'])

R('D-8: B19.68 deleted tests/valoria/test_friction.py, already retired by a FORK row','PLAN-DEFECT',S,v12('27_cont'),
  ['cmd: ls tests/valoria/test_friction.py -> No such file (reopened)','references/restructure_ledger.md:3559 (FORK:a7a5c55e7)',v12('27_cont')+':101-120 (p3a1; F4 edit :107,:110,:111,:115)'],
  ['p3a1.md:B19.68 MISSING-SYMBOL/DONE-IN-CODE','f3.md:D1.1','k3.md:D1.1 KEPT','f4.md:D-8','k4.md:D-8 FAITHFUL','t1.md:B19'],
  grade='RAN',verified_by=['K3:KEPT','K4:FAITHFUL','K5:CONFIRMED'],fix=CL('applied: four mentions struck; live remainder (_draw_friction, MB_FRICTION) stays',4),carrier=['B19.68'],
  notes='p3a1: two comment cites at systems/mass_battle/sim/lanchester_signature.py:551 and tests/sim/gauge_mb.py:956 still name the dead file (not carried by F4).')

R('D-9: B12c.01 omitted `export_season_registries.py --build` re-derive and named a nonexistent _identifier_census.yaml','PLAN-DEFECT',S,v12('28'),
  ['engine/engine_params/season_registries.json (17 starting_pros copies; F4 Grep)','references/ci_checks_registry.yaml:374','tools/export_season_registries.py:29-31 (--build/--check; K4)',v12('28')+':98-111'],
  ['p3a1.md:B12c.01 MISSING-SYMBOL','f3.md:D1.2','k3.md:D1.2 KEPT','f4.md:D-9','k4.md:D-9 FAITHFUL'],
  verified_by=['K3:KEPT','K4:FAITHFUL'],fix=CL('applied: WHERE/GATE/DEPENDS ON name the exporter; census sentence made conditional',4),carrier=['B12c.01'],
  premise=['NERS:S'],notes='CLAUDE.md §0.05 cl.3 (edit owner, re-derive). Applied.')

R('D-10: makespan figures came from an unkept simulator on mixed bases; replaced by E-15 chain sums 177.0/108.5/164.6/91.6','PLAN-DEFECT',S,V13,
  [V13+':654 (reopened: sums + "not simulated")',v12('2')+':84-114 (E-15 column)','cmd: arithmetic re-sum by K3, K4, K5, V1'],
  ['f3.md:D3.2','k3.md:D3.2 SHARPENED','f4.md:D-10','k4.md:D-10/fix 13','k5.md:D-10','v1.md:D-10','ledger_claims.md:D-10'],
  grade='RAN',verified_by=['K3:SHARPENED (150.5 vs 151.4 are one quantity on two bases)','K4:FAITHFUL (fix 13 applied)','K5:CONFIRMED arithmetic; chain saving 12.4 h not 16.9 h','V1:CONFIRMED arithmetic, basis caveat'],
  fix=CL('applied: simulated figures withdrawn; one reproducible basis',8),carrier=['B98','B99'],
  notes='V1 caveat: using the batches own EST headers (B39 17 h, +2) the 164.6 chain is ~166.6 h; 164.6 assumes B40 closes before B38 (now "not simulated"). K5: PR-body wording only.')

R('Makespan estimates disagree across instruments: 166.0 h (p3b list schedule) vs 177.0/164.6 (E-15 chain sums) vs withdrawn 164.5/163.6/150.5/151.4','CONFLICT','OPEN',v12('2'),
  ['p3b.md:§0 (p3b_sim.py 166.0 h; chain B12c 15 > B25 11 > B32 16 > B35 17 > B36 10 > B38 14.5 > B39 19 > B40 16 > B98 42.5 > B99 5)',V13+':654 (177.0 / 164.6, E-15 formula, not simulated)','v1.md:D-10 (headers give ~166.6 h)'],
  ['p3b.md:§0','f3.md:D3.2','f4.md:D-10','v1.md:D-10'],verified_by=['V1:CONFIRMED arithmetic'],
  conflicts=[{'source':'p3b.md:§0','claim':'critical path 166.0 h of 363.7 h serial on filled-in hours (B19 13.3, B47 5.7, others 0.4h x positions + 2.5), lane rule on or off','evidence':'p3b_sim.py (scripts re-runnable); within 1.5 h of the plan\'s old 164.5'},
             {'source':'f4.md:D-10','claim':'chain on part 2 section 1.3 column = 177.0 h, tail from B38 = 108.5 h; 164.6 / 91.6 after B39a split','evidence':'arithmetic re-summed by K3, K4, K5, V1; E-15 is a 0.4 h/position formula, not a measurement'}],
  grade='RAN',fix=('NONE','Two estimates of one quantity, both formula-based; state one basis if a figure is quoted again.',None,True),
  notes='Not adjudicated. Neither is a measurement; compute-bound runs (B19.71 8.9 h) are in none of it. Plan now says "estimate, not a measurement".')

R('B12c -> B25 gate: examined and TRUE (B25.15 replaces B12c interim works stamp); batch gate stands','PLAN-DEFECT',S,V13,
  [v12('30_cont')+':326,:333 (B25.15 step 4 and DEPENDS ON Batch B12c)',V13+':647 rewritten as "examined; the gate stands"'],
  ['p3b.md:§1 B12c->B25 TRUE-NARROW','f3.md:overturned producer fix','k3.md:OVERTURNS UPHELD','f4.md:D-11','k5.md:D-11 CONFIRMED'],
  verified_by=['K3:UPHELD (sharper basis)','K5:CONFIRMED'],fix=CL('applied: V13 §6.7 closed',1),carrier=['B25.15','B12c'],
  notes='p3b alternative NOT adopted: item-level STOPS IF (1 of 22 items cites B12c); dropping the edge alone saves 0.7 h, with B20->B32 5.5 h, but frees FI at hour 0 instead of 15. See PLAN row on the 13 TRUE-NARROW edges.')

R('B19.71 launch order vs B42: B19.71 re-runs the 8.9 h calibration if launched before B42 merges; now launches after B42','PLAN-DEFECT',S,v12('27_cont'),
  [v12('27_cont')+':9-24 (INSTRUCTION: launch once B42 merged; RE-RUN RULE :18,:22)','cmd: python tools/export_mb_contact.py --check -> REFUSED 675c61858ef0 vs e3394cacb70c (V1 ran)','tools/calibrate_mb_contact.py:95-110 (engine_fingerprint)'],
  ['p3a2.md:X4','f3.md:D2.3','k3.md:D2.3 KEPT softened','f4.md:D-4','v1.md:D-4 PARTIAL','k4.md:D-4'],
  grade='RAN',verified_by=['K3:KEPT softened','K4:FAITHFUL','V1:PARTIAL (B19.71 never "launched at open" in the tree; B42->B19.71 order is prose only)'],
  fix=CL('applied: launch after B42 merges, or at open if its row is expunged',2),carrier=['B19.71','B42'],
  notes='~8.9 h compute avoided once. Remnants in a separate row.')

R('Stale remnants after D-4/D-12: B42 head says "only re-measure is B31.20"; B42.04 "one re-measure"; SERIAL EDGES omit B42.08; B19 gate has no B42 line','STALE','OPEN',v13(2),
  [v13(2)+':7 (reopened: "the plan\'s only re-measure is B31.20")',v13(2)+':121 (reopened: "one re-measure scheduled after this batch")',v13(2)+':24 (reopened: SERIAL EDGES lists B42.03->.05, B42.01->.06 only)','v1.md:D-4,D-12 (B19 batch GATE has no B42 line; B39 text still says it touches modules/combat: v12 part42:99,:84,:107)'],
  ['v1.md:D-4','v1.md:D-12'],verified_by=['V1:PARTIAL'],
  fix=CL('reword three sentences; add B42.08 -> B42.04/.05 to SERIAL EDGES; reword B39 touch lines. Text only; gates behave correctly (edges live in the position table).',5),carrier=['B42.08','B42.04','B19.71'],
  notes='No gate effect (V1). B19.71 and B31.20 are the two re-measures; B37.15 carries a third RE-RUN clause.')

R('B37.15 edits fingerprinted wrapper.py/fight.py with no re-run clause (F3 wrote B37.13; the item is B37.15)','PLAN-DEFECT',S,v12('32'),
  [v12('32')+':358-365 (B37.15 WHERE names modules/combat/wrapper.py, fight.py; RE-RUN RULE added)','tools/calibrate_mb_contact.py:95-110','v1.md:D-4 (B37.15 carries RE-RUN RULE :367)'],
  ['p3b.md:§4 B37->B31','f3.md:D2.4','k3.md:D2.4 NARROWED','f4.md:D-4','v1.md:D-4'],
  verified_by=['K3:NARROWED (item is .15 not .13)','V1:PARTIAL (confirmed)','K4:FAITHFUL'],
  fix=CL('applied: RE-RUN RULE clause on B37.15; p3b B37->B31 gate not added',4),carrier=['B37.15','B31.20'],
  notes='p3b measured B37 ends 29.1 h, B31 starts 31.3 h by list order, not by gate; the clause replaces a gate.')

R('D-12: B39.23 (both blows before felling) moved to PC lane as B42.08; no cycle; only gate B15 landed','PLAN-DEFECT',S,v13(2),
  [v13(2)+':183 (B42.08 source "owed at PC\'s owner", no ruling)',v12('42')+':117 (UNDECIDED (4) rewritten, K4 fix 4)','v1.md:D-12 (10 grep hits; B42.04 gates on B42.08, B42.05 on .03+.08+B01a)'],
  ['f3.md:D2.3/§6.6','f4.md:D-12','k4.md:D-12 FAITHFUL; fixes 4,8,9,11,12,17','k5.md:D-12','v1.md:D-12'],
  verified_by=['K4:FAITHFUL (no cycle)','K5:CONFIRMED','V1:CONFIRMED with stale remnants'],
  fix=CL('applied: move + pointer row + B31.20/B39 text; WP13 §6.6 closed by placement',14),carrier=['B42.08'],
  notes='KS-B anchor ruling: B42.08 cites U5d_STORY (a proposal) and D-12 (= A-12, office modifier) -> UNANCHORED; see saliency row.')

R('D-16: B39a-case-runner split so B40 (FA) runs beside B38 (WR); five positions moved; B39 gates on B39a and B40','PLAN-DEFECT',S,v12('42'),
  [v12('42')+':17-44 (B39a block)',v12('43')+':25 (GATE: Batch B39a-case-runner)',v12('42')+':74 (GATE: Batch B40)','v1.md:D-16 (no B40 position reads a non-a B39 symbol)'],
  ['f4.md:D-16','k4.md:D-16 DRIFT + fixes 1,2,3,8-12,14-18','k5.md:D-16 DEFECT (B40.03) fix 1','v1.md:D-16','t5.md:B39a/B39b'],
  verified_by=['K4:DRIFT (18 fixes)','K5:DEFECT (B40.03 DEPENDS ON fired RE-BASE)','V1:CONFIRMED; K4/K5 "B40.03 depends on B39 prologue" SUPERSEDED at HEAD'],
  fix=CL('applied: split + K4 fixes 1-3, 8-12, 14-18 + K5 fix 1 (B40.03 reads B39a at prologue=0)',45),carrier=['B39a','B40','B39'],
  notes='F4 confidence low on D-16; fallback RE-BASE clause (p43:53, deadlock removed). Chain 177.0 -> 164.6 h on E-15 hours.')

R('B40 still carries B39 labels and merge order after the split: file census "B39 -> B40", build_case (B39), B40.07 path via B38->B39','STALE','OPEN',v12('43_cont'),
  [v12('43_cont')+':184 (reopened: instruments.yaml B32 -> B33 -> B39 -> B40; corpus_run.py B39 -> B40; person_q.py ... B39 -> B40; rosters.yaml ... B38 -> B39 -> B40)','v1.md:D-16 (p43:118 build_case (B39), :137, :313 "B39 realm"; B40.07 DEPENDS ON :344 stale path)',v12('42')+':107 (B39 side corrected)'],
  ['v1.md:D-16','k4.md:observations (B40 written against "B00 to B39", p43:5,:47,:63,:118,:313)'],
  verified_by=['V1:CONFIRMED','K4:observation'],
  fix=CL('reword B40.99 file census to B40 -> B39 and B39a labels. Text only; gates are right (B39 gates on B40; corpus_run is B39a -> B40).',6),carrier=['B40.99','B40.07'])

R('D-19 (e): "(a) to (c) are the whole of their coupling" was false: B38/B40 share corpus_run.py and verb_table.yaml/person_q.py','PLAN-DEFECT',S,V13,
  [V13+':643 (reopened, clause (e) rewritten)',v12('2_cont')+':155 (B38.68 and B40.01 both edit corpus_run.py)',v12('42')+':107'],
  ['f4.md:D-19','k4.md:D-19 fix 6'],verified_by=['K4:FAITHFUL (F4 claim false; fix 6)'],fix=CL('applied (K4 fix 6)',2),carrier=['B38.68','B40.01'])

R('D-19 (a): "Item: commit reaches main before another batch commits" serialises whole batches; contradicts the re-apply rule','PLAN-DEFECT',S,V13,
  [V13+':643 (reopened: "a batch\'s commits reach main only with its PR ... re-applies its splice")',v13(4)+':116 (B44.04 PARALLEL line); v12 part34_cont:219 (K5)',V13+':86'],
  ['f4.md:D-19','k5.md:D-19 OVERREACH, fix 4'],verified_by=['K5:OVERREACH (fix 4 applied)'],fix=CL('applied: hot-file rule reads as merge order, rebase and re-apply',2),carrier=['B25','B28','B22','B26'],
  notes='questions_for is edited by 10 batches (p3b hot-file census); rule is a reader discipline, no guard (§0.1 pt 5).')

R('V13-1 LEAST CODE rule unapplied to carried v12 items (42 hits in 7 files, none on carried BUILD items); entry test added','PLAN-DEFECT',S,V13,
  [V13+':510 (reopened: "V13-1 at entry, for a carried item")',V13+':502 ("Every item carries a LEAST CODE: line")','f3.md:D4.1 (413 BUILD positions)'],
  ['f3.md:D4.1','k3.md:D4.1 NARROWED (43 hits/7 files; 27 rows/577 B)','f4.md:D-22','k4.md:D-22 FAITHFUL'],
  verified_by=['K3:NARROWED','K4:FAITHFUL'],fix=CL('applied: producer writes the LEAST CODE line at entry after two greps; reader discipline, no guard',1),
  notes='F3 count 19 rows/413 BUILD corrected by K3 to 27 rows/577. Rung (1) only where grep (ii) names no reader or only a BLOCKED B98 position.')

R('Least-code candidates table (V13 §2.4) lists entry candidates, not rulings; F4 accepted 3 lowers, conditional 3, HELD 0','HOLDS',S,V13,
  [V13+':556 (reopened: "Each is a candidate ... Nothing here is held, cut or lowered until those greps say so")',V13+':564 (B37p row, K5 fix 5)','f4.md:D-14 table'],
  ['f4.md:D-14','k5.md:fix 5','t1.md..t5.md'],verified_by=['K5:OVERREACH on F4 generalisation (6 of 8 families have a real reader; B41 and B37p.01-.03 do not)','V3:see rows on B41, B37p'],
  notes='Accepted now: B12c.28, B25.04, B25.05. Conditional: B37.04, B22.20, B22.33. F4 rejected 30+ T1-T5 deferrals on a named reader; V3 re-opened eight families (rows below).')

R('B37.04 inline roll vs new modules/bodies package: decided at open by one Layer-1 read (A-25 shape vs host-side draw)','PLAN-DEFECT',S,v12('32'),
  ['engine/season/loop/matter.py:289,329 (host-side draws, imports :20-21)','modules/settlements/exposure.py:1-29; references/module_contracts.yaml:123-126',v12('32')+':164 (UNDECIDED (2))'],
  ['t2.md:B37.04 LOWER','f4.md:D-23','k4.md:D-23 FAITHFUL','s2.md:cross 7','ks_a.md:B37.04 precedent verified'],
  verified_by=['K4:FAITHFUL','KS-A:CONFIRMED (matter.py:289,329)'],fix=('CLOSE','applied conditional LEAST CODE line; ~40 lines at stake if inline rung taken',40,True),carrier=['B37.04'],layer='2; 04 §A.2',
  notes='T2 unconditional inline OVERTURNED by F4 (extends an exception on no Layer-1 read). 04 row not opened by F4.')

R('K1 (4)/(5): casualties write body only, headcount path weights() reads bare weight; levy->field cap -- folded into B22.33 as readings','PLAN-DEFECT',S,v12('33_cont'),
  ['engine/season/seam/wrappers/mass_battle.py:311-312 (weights() bare weight) vs :247-248 (army path scales body)','engine/season/loop/effects_combat.py:601-604',v12('33_cont')+':258 (B22.33 GATE readings (i),(ii))'],
  ['p3a1.md:unhomed IMPROVE premise (K1 #4)','p3a2.md:X7','f4.md:D-24','k4.md:D-24','ks_c.md:runner-up (i)','s6.md:runner-ups','k1.md'],
  verified_by=['K4:FAITHFUL','KS-C:CONFIRMED B22.33 (i),(ii); "edit if (i) reads 0" OVERTURNED (army Record path already scales)','K5:CONFIRMED'],
  premise=['K1-4','K1-5','A3.MB-2','A3.MB-1s'],ners=['R','S'],
  fix=('CLOSE','applied: two readings in B22.33 gate; edit only if fielded sides with no army Record > 0 (~3 lines + 1 test)',3,True),carrier=['B22.33'],
  notes='s4 §6.3 "no position" was stale (grepped v13 only). B31.13 rests on a false premise: see its own row.')

R('B12c.28 wrote a season loop that B12c.29 deletes; now writes run() once as scenarios.run caller, with interim ending/kinds','PLAN-DEFECT',S,v12('28_cont'),
  [v12('28_cont')+':156 (reopened: run() calls scenarios.run; interim ending lambda and kinds)',v12('28_cont')+':172 (B12c.29 (1),(2) done in .28; (3) replaces interim)','engine/season/harness/scenarios.py:78,:235 (Scenario.ending required; run refuses name kinds lacks, K4)'],
  ['t1.md:B12c.28 LOWER','f4.md:D-25','k4.md:D-25 fix 7'],verified_by=['K4:FAITHFUL; F4 gap closed by fix 7'],
  fix=('CLOSE','applied; ~30-40 lines of unwritten loop avoided (T1 estimate, ungrounded)',-35,False),carrier=['B12c.28','B12c.29'],
  notes='valley.main kept (R-04.c6 argv names python -m ...harness.valley).')

R('B12c.28 GATE (iii) needs a sheet for every season; run now returns only the end state -- source of per-season sheets not traced','PLAN-DEFECT','OPEN',v12('28_cont'),
  ['k4.md:observations (B12c.28 GATE (iii)); '+v12('28_cont')+':156'],['k4.md:observations'],grade='CLAIM',verified_by=[],
  fix=('CLOSE','At B12c.28 open, name where per-season sheets come from (scenarios.run callback or valley.run wrapper).',None,False),carrier=['B12c.28'],
  notes='K4 did not trace it; plausible gap, unconfirmed.')

R('B25.04/.05 kept the old behaviour as a fixture arm plus a kept control test; arms dropped (control = parent-commit hashes)','PLAN-DEFECT',S,v12('30_cont'),
  [v12('30_cont')+':139,:143-149,:160-163 (F4 edits)','cmd: grep oblige_admission|petition_addressee engine/ -> 0 (F4)'],
  ['t2.md:B25.04,B25.05 LOWER','f4.md:D-26','k4.md:D-26 FAITHFUL'],verified_by=['K4:FAITHFUL (no residue in p30c or engine/)'],
  grade='RAN',fix=('CLOSE','applied: two fixture arms and one kept test dropped; CLAUDE.md §0.1 pt 3',-15,False),carrier=['B25.04','B25.05'],
  notes='F4 did not open VRES §6 whose reconciliation says the fiat arm "stays"; treated as prose under §0.05, A-24 rules the draw.')

R('B22.20 filter and B25.15 qualified class are two owners of one fact (a row forms only on a Record of its kind)','MISOWNED',S,v12('33'),
  [v12('33')+':592,:597 (B22.20 filter for carry, comply, found, build)',v12('30_cont')+':323-325 (B25.15 qualifies class)','v12 part30_cont B25.15 step 5 appended (delete options.held_record_kinds if present)'],
  ['t2.md:B22.20 DROP/CLOSE','f4.md:D-27','k4.md:D-27 FAITHFUL','ledger_claims.md:D-27 PARTIAL'],verified_by=['K4:FAITHFUL'],grade='PARTIAL',
  fix=('REUSE','applied: RE-BASE reading first; B25.15 deletes the helper if B22.20 landed first',None,True),carrier=['B22.20','B25.15'],
  notes='Equivalence read from two texts, not run (ledger D-27 PARTIAL).')

R('D-28: last_field written under recuperation:on (BLOCKED) but read under fatigue.carry; write moved under reader arm','PLAN-DEFECT',S,v12('33'),
  [v12('33')+':189,:206 (reopened by V1: "write alone is not under recuperation")','engine/season/loop/effects_combat.py:600-660 (no last_field at HEAD: plan text only; V1)',v12('44_cont')+':315-325 (B98.54)'],
  ['t2.md:B22.02/.04 DEFECT NOTE','f4.md:D-28','k4.md:D-28 FAITHFUL','k5.md:D-28 sharper','v1.md:D-28 PARTIAL','v3.md:(6)'],
  verified_by=['K4:FAITHFUL','K5:CONFIRMED sharper (B22.03 own test needs last_field)','V1:PARTIAL (nothing built; mechanism U4 vs B98.54)'],
  fix=CL('applied: parenthesis in B22.04 steps 1 and 5 and B31.09 pointer'),carrier=['B22.04','B22.03'],
  notes='F4 mechanism slightly off: B98.54 STOPS IF concerns B31 entry_stamina writer; failure comes through B22.03 U4.')

R('fatigue.carry_laps has no named reader: B98.54 sweeps it over 1..scene_budget but T-17 is a same-lap clause step 4 already serves','PLAN-DEFECT','OPEN',v12('33'),
  [v12('33')+':173 (reopened: carry_laps created by B22.03 step 5, control 0)',v12('44_cont')+':316-317 (reopened: B98.54 sweeps carry_laps)','references/troops.yaml:146 ("each a bare number" vs carry: off|on string; V1)'],
  ['v1.md:D-28 (3)'],verified_by=['V1:PARTIAL'],
  fix=('CLOSE','Name a carry_laps reader in B22.03 step 4 (later-lap carry) or drop it from B98.54s domain; reconcile troops.yaml fatigue block shape at B31.06 loader.',None,False),carrier=['B22.03','B98.54','B31.06'],
  notes='Grep over workplans: carry_laps only at B22.03:173, B31:179/:192, B98.54:316-322, part2 row 64. Vacuous sweep if no reader.')
