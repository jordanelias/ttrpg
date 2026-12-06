from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)
H=lambda t='':('NONE',t,None,True)

R('F3 producer fixes overturned and kept overturned: delete 7 DESIGN-FIRST rows; B12c->B25 merge-order only; B43 gate on B23; merge B44.04 into B44.05; defer B11F2 .03/.06-.09','HOLDS','OPEN',V13,
  [V13+':17,:19,:133 (carries settled STILL-NEEDED; D-18 design first)',v12('32_cont')+':32,:46,:65 (B11F2.10 reads the arms)',V13+':504 (V13-3)',v13(4)+':194-228 (B44.04 design/B44.05 edit)'],
  ['f3.md:overturned producer fixes','k3.md:OVERTURNS UPHELD','f4.md:D-17,D-18','k5.md:(i) rightly overturned all but B43.04(d)','p3a1.md:C1 (15 DESIGN-FIRST positions queue)','p3a2.md:X1 (merge)','t1.md:B11F1.06 KEEP','p3a1.md:B11F2.03,.06-.09 SALIENCY'],
  verified_by=['K3:UPHELD (B12c->B25 TRUE; delete-7 overturn KEPT; merge B44.04->B44.05 rejected KEPT; defer B11F2 rejected KEPT)','K5:rightly overturned except B43.04(d) (reinstated as an edit in the tree)','KS-A:B24a.02 reason misapplied (CLAUDE §0 "creates work" test governs audit records, not plan DESIGN-FIRST rows)'],
  fix=H(),carrier=['B11F2.03','B11F2.06','B11F2.07','B11F2.08','B11F2.09','B44.04'],
  notes='p3a1: 15 DESIGN-FIRST positions with doc-only gates, 7 with no scheduled build (B11F1.06 + six B27 rows); F3 kept them under D-18. B11F2.03/.06-.09 ship OFF and are read only by B11F2.10 (HELD on B21s/B21b).')

R('IN-lane order of B11F2 vs B21s is not fixed while B11F2.10 trigger needs B21s closed','PLAN-DEFECT','OPEN',v12('32_cont'),
  [v12('32_cont')+':65 (B11F2.10 depends),:218-232 (rule may end "ship everything OFF and 0")',v12('35_cont')+':395 (B21s block)'],
  ['k3.md:B11F2 observation','f4.md:O-3'],grade='PARTIAL',verified_by=['K3:observation; F4:O-3 reported not ruled'],
  fix=CL('state which of B11F2/B21s opens first in the IN lane (one line)',1),carrier=['B11F2.10','B21s.01'],nv=True)

R('B22.05 adds world_q.army_strength, a name B19.68 gate 5 greps to nothing in engine/season and S-12 retires ("fighting power, not strength")','PLAN-DEFECT','OPEN',v12('33'),
  [v12('33')+':218-253 (B22.05)',v12('27_cont')+':113,:116 (B19.68 gate 5; S-12)'],['f4.md:O-2'],grade='PARTIAL',verified_by=[],
  fix=CL('owner of B22.05 may take the S-12 word; gate is one-time so nothing breaks',1),carrier=['B22.05','B19.68'],nv=True)

R('B19.16, .27, .52, .65 and 20 other HELD/POINTER/READING rows carry no work but sit in position tables the batch counts','STALE','OPEN',v12('26'),
  [v12('26')+':72-77 (B19.16 trigger "has not fired"),'+v12('27')+':81-90 (B19.27 pointer -> B20.23)','p3a1.md:C2 list (B19.16/.27/.52/.65, B12c.05/.17/.27, B41.01, B11F1.07, B20.18, B25.08/.12/.18, B27.17, B37.07, B11F2.01/.04/.10/.11, B22.10, B32.18, B28.15, B35.21/.28)'],
  ['p3a1.md:C2','p3a2.md:B23 pointers (.03/.11/.15)','s1.md:B19.52 stale (carried by B20.08)'],grade='PARTIAL',verified_by=['KS-A:B19.52 stale confirmed (p30:85 already marks it carried by B20.08)'],
  fix=CL('remove from the open-position count; keep .16 trigger in HANDOFF_MB if wanted; B19.27 is a duplicate pointer',0),carrier=[],
  notes='B19.52 (HELD on B20) is the same edit as B20.08+B20.09 (s1 correction of t1).')

R('B19.67 extends permanent instrument tests/sim/gauge_mb.py (1480 lines) with rows used by one calibration run; CLAUDE.md §0.1 pt 3 "run once and not kept"','PLAN-DEFECT','OPEN',v12('27_cont'),
  [v12('27_cont')+':82-100 (B19.67 instruction 1)','tests/sim/gauge_mb.py (1480 lines; p3a1)'],['p3a1.md:B19.67 NEW-VS-EDIT'],grade='PARTIAL',verified_by=['p3a1:not verified whether the T-rows are re-read later (B19.69 reads once at close)'],
  fix=('CUT','run sweeps from a scratch script; keep only the rows B19.69/B19.99 re-read',None,False),carrier=['B19.67'],nv=True)

R('B25.01 adds test_the_oracle_raises_on_a_failed_lateral_import (monkeypatches an import; observes no game state) beside the planned cut of two try/except','PLAN-DEFECT','OPEN',v12('30_cont'),
  [v12('30_cont')+':(B25.01)','systems/fieldwork/sim/knots.py:351,:368,:377,:381'],['p3a1.md:B25.01','t2.md:B25.01 DROP the new test','f4.md:D-14 entry candidate (.01 the new test)'],grade='PARTIAL',verified_by=['F4:entry candidate'],
  fix=('CUT','drop the new test (CLAUDE.md §0.1 pt 3: a test is committed only if it observes game state); keep the cut',-25,False),carrier=['B25.01'],nv=True)

R('K2-N1: cut of systems/overview (~110 lines) is not free: SEASONS_PER_YEAR exports through sim_params.json to the Godot constants export','PLAN-DEFECT','KILLED','tools/export_game_constants.py',
  ['tools/export_game_constants.py:77 (reopened: SEASONS_PER_YEAR -> overview.SEASONS_PER_YEAR)','modules/ms_track.py:49 (K3)','references/module_contracts.yaml:548 (module dir; K3)'],
  ['f3.md:K2-N1 upheld, ranked change 8','k3.md:KILLED','k5.md:F3 upheld; K3 killed it'],verified_by=['K3:KILLED (export chain; build() fails loudly)'],kb='K3',
  fix=H('No cut.'),grade='FULL',notes='F3 ranked change 8 (systems/overview cut in B47) killed with it; F4 did not adopt it.')

R('K2-N2: engine/reference/degree-sweep is not a clean cut: 8 proposals scripts path-seam into it; kept under the ED-IN-0231 precedent','HOLDS','OPEN','engine/reference/degree-sweep/__init__.py',
  ['engine/reference/degree-sweep/__init__.py:1-7 (reopened: exists)','proposals/2026-09-04-degree-sweep/*.py (8 scripts insert path and import sweep_core/arm9_*; nothing executes them: __init__.py:1-2)'],
  ['f3.md:K2-N2 FALSE no importer','k3.md:KEPT','p3a2.md:§3 (no plan WHERE/DEPENDS touches the kept cuts)','p3a1.md:C3(c)'],verified_by=['K3:KEPT (8 scripts path-seam)'],
  fix=H('No cut; plan touches neither degree-sweep nor systems/overview (grep of 23 scope files, p3a2).'),grade='FULL')

R('B99 gate names test_check_requirements and test_register_reading "at the plan text" but derives the set by grep -rl; the 271-line K2 C1-07 cut would not break it but those tests pin register.py:786-800','HOLDS','OPEN','engine/season/harness/register.py',
  ['engine/season/harness/register.py:790-797 (reopened: met requires every conjunct holds == yes)',v12('44_cont3')+':86 (grep -rl requirements.yaml)','p3a2.md:B99 (e)'],
  ['f4.md:D-30 KEEP','p3a2.md:B99 K2 #3 conflict','k5.md:D-30 CONFIRMED'],verified_by=['F4:KEEP (load-bearing on a Jordan decision: the register met rule; B45.02 exists because that rule blocks a row with an unread conjunct)','K5:CONFIRMED (register.py:792-797)'],
  fix=H('271 test lines kept; no edit.'),carrier=['B99.01','B45.02'])

R('p3a3 gap-fold: plan carries hole rows by setting/verb/design-doc key, not by id (0 of 359 ids cited); no 359 pointers should be minted; 48 of 359 serve a Part 1 premise, all carried or cost-only','HOLDS','OPEN',v12('2_cont3'),
  ['p3a3.md:§1 class tally (359 rows),§2 F0,§3 (48 intersect; IMPROVE/EDIT: H-49,150,155,160,170,251,270,308,337,477,568)','p3a3.md:§7 id lists'],['p3a3.md:F0,§3'],grade='RAN',verified_by=[],
  fix=H('State the carrying rule once in the head (V13-4 extension), no pointers.'),notes='Carriers: H-337 -> B98.16 (disputed, see conflict row); H-477 aim_gain -> B98 settings (K1 killed the dark-term cut); H-49/H-160/H-170 hunger chain B12c/B98.')

R('v13 §9 "~70 SUPERSEDED rows" is not reproducible: SUPERSEDED token finds 5 rows; 67 rows have a cite starting CLOSED/DISCHARGED/BUILT/EXECUTED BY/LANDED/RESTORED/FILLED AT','STALE','OPEN',V13,
  ['cmd: re.search(SUPERSEDED, cite[:200]+hole[:200]+default[:200]) over engine/season/hole_register.yaml -> H-40, H-61, H-90, H-156, H-218 (p3a3.md:F11)','p3a3.md:F10 (six CLOSED IN CODE rows H-05,133,137,143,220,291 verified at code sites)'],
  ['p3a3.md:F11,F10'],grade='RAN',verified_by=[],fix=CL('treat the 67 closed-headed rows as class ii (close); no individual opens',0),carrier=[],
  notes='F10: state/world.py:1051 effect_body_observed; state/log.py:17,37,71-77 Forbidden; loop/predicates.py:337, queries/world_q.py:5243; loop/predicates.py:227; loop/resolve.py:809-831; populated.build_realm.')

R('24 fold_* Fixtures rows (H-915..H-938): 14 have no read site by name; readers are B27.28 and B33.51','HOLDS','OPEN','engine/season/hole_register.yaml',
  ['p3a3.md:F15 (grep fold_carried engine modules -> harness/flat_fold.py only unrelated)',v12('31_cont')+':158 (B27.28)',v12('38_cont')+':586 (B33.51)'],['p3a3.md:F15'],grade='PARTIAL',verified_by=[],
  fix=H('They are the cost of those two positions: if either is cut or merged the 24 rows become unread config.'),carrier=['B27.28','B33.51'],nv=True)

R('v13 §6/§7 checks with new evidence: J-09 arrest governing attrs and J-SC-2 proceeding.py:554,:640 behaviour hold; J-03/J-07/J-10, ED-IN-0405(2) not re-litigated','HOLDS','OPEN',V13,
  ['engine/season/verb_table.yaml:156 (arrest governing)','modules/social_contest/proceeding.py:554 (return -0.5),:640 (fitted = min(fitted, 0.0))'],['p3a3.md:§6'],grade='FULL',verified_by=[],fix=H(),
  notes='J-04/05/06/08: no new evidence found.')

R('Every v13 position (B42, B43, B44f, B44w, B45, B47) cites symbols that exist at the cited owners; B43.01/.03 are genuine cuts; B98 71 flips are one-value DATA edits at control','HOLDS','OPEN',v13(3),
  ['p3a2.md:B42-B47 HOLDS (fight.py::scene_shape :125, queries/inputs.py::SceneShape :901, loop/effects_combat.py::fight_ending :407, combat_systems.py::switch_wanted :280, config.py READ_K :116, rosters.yaml fight_endings :948)','p3a2.md:B98 (14 SETTING dials checked against fixtures.py: confer_fit_weight 0.0, connection_chance 0.0, regard_unit raw, stance_clamp False, temper_gain 0.0, aim_gain 0.0, risk_gain 0.0, ...)'],
  ['p3a2.md:§1,§3'],grade='FULL',verified_by=[],fix=H(),
  notes='B47.01 eight rows verified (epistemic.py:270, effects_migration.py:64-71, predicates.py:496-506, fixtures.py:620, :600). B43.04 step 1 repeats B47.07 wrapper for 2 persons x 2 states: acceptable as before/after control. B45.01 serves R-06.a/R-08.a (13 cells).')

R('p3a1 cross-batch checks: none of ~140 symbols the plan says it will create already exists; every EXISTS-IN-TREE token resolves; every REQUIREMENT naming an open conjunct is open at x_registers','HOLDS','OPEN',v12('2'),
  ['p3a1.md:C3(a)(b),C4 (git grep -w over ~140 names)','x_registers.md (R-04 2/9, R-05 0/3, R-06 2/5, R-07 2/4, R-08 2/3, R-09 4/5)'],['p3a1.md:C3,C4'],grade='RAN',control=True,verified_by=[],fix=H(),
  notes='Exceptions annotated by the plan itself: harness/populated.py::mint_planned_works is boot/realm.py:1068 (NAMES line p28c:38); seat_cohorts; tests/test_strife_flows.py::revert_cr78. Batches with REQUIREMENT "none" (B11F1, B11F2, B21s, B27, B37, B37p, B41) cite rulings or Layer-0 obligations.')

R('Plan does not mandate a standing funnel instrument: B47.07 is a reading with no commit; B40.02 and B38.68 attempts reader are the same kind (v13 §3.2 rejected)','HOLDS','OPEN',v13(1),
  [V13+':611 (reopened: rejects a per-verb funnel instrument)',v13(1)+':140-150','CLAUDE.md §0.1 pt 5'],['p3a2.md:B40.02 (c)','ks_b.md:B40.02 (v13 §3.2 rejects a per-verb funnel, not an institution report)','ks_b.md:B38.68 (attempts_on lists one actors attempts, not a per-verb funnel)'],
  grade='FULL',verified_by=['KS-B:s5 misapplied §3.2 to B40.02 and B38.68'],fix=H('Entry test at open for B40.02 (see its MISOWNED row); B38.68 -> SALIENT-weak (R-04.c1 chronicle half).'),carrier=['B40.02','B38.68','B47.07'])
