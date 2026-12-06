from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)
H=lambda t='':('NONE',t,None,True)

# ---- saliency tallies and critic corrections ----
R('Saliency S1 (B12c, B19, B24a, B41, B11F1, B20, B11F2; 114 rows): SALIENT 27, weak 10, MAINT 59, UNANCHORED 8, UNANCHORED-in-effect 10; KS-A changed ~28 of ~100 tags','HOLDS','OPEN',v12('2'),
  ['s1.md:PER-BATCH TALLY (114 positions; plan tables list 117)','ks_a.md:Rulings table'],['s1.md','ks_a.md'],
  grade='PARTIAL',verified_by=['KS-A:~72% of ~100 rows stand; 10 UNANCHORED-in-effect rows demoted on reach (not allowed): 4 -> SALIENT (B12c.16, B20.10, B20.19, +1), 6 -> MAINT (B41.05,.07-.10,.14 conditional); B12c.09 -> MAINT-unjustified; s1 missed B12c.23, .24, .31'],
  sal='n/a',fix=H(),notes='No S1 position edits decision/choose.py::score_terms (LP-A). B41 has no Part 1 premise and no running reader; .02/.03/.04/.11/.13 carry own anchors (04 §C.12 rejection 5; naming rule).')

R('Saliency S2 (B25, B27, B37, B37p, B22, B26; 134 rows): SALIENT 54 (34 reach PARTIAL/NO), MAINT 62, UNANCHORED 18; KS-A changed B22.13, B26.14 -> SALIENT, B25.13 weak, B25.20/B27.21/B24a.06 -> UNANCHORED','HOLDS','OPEN',v12('2'),
  ['s2.md:PER-BATCH TALLY (134 rows),THE UNANCHORED ROWS (18)','ks_a.md:Rulings'],['s2.md','ks_a.md'],
  grade='PARTIAL',verified_by=['KS-A:B22.13, B26.14 MAINT -> SALIENT (R-04.c1 open, req:484-493; "met" rests on 4-season single-seed run); B25.13 -> SALIENT-weak; B25.20, B27.21 -> UNANCHORED; B26.15 -> MAINT justified (A-109); B37.18, B20.22 -> SALIENT; B27.13/.14 -> MAINT justified (A-39, ED-SC-0038)'],
  fix=H(),notes='Batch-wide pattern: the PERFORMABLE half is built; the chooser half (LP-A) is owned by B47.07/B44.04/B44.05/B43.04 which these batches do not contain; R-05.b demands "formed by the chooser" so these rows are necessary, never sufficient (s2).')

R('Saliency S3 (B32, B28, B21s, B35; 104 rows): SALIENT 34, MAINT 46, UNANCHORED 21; 55 reach NO; KS-A moved B32.19 -> UNANCHORED, B35.16 -> SALIENT-nominal','HOLDS','OPEN',v12('2'),
  ['s3.md:PER-BATCH TALLY (104 rows),UNANCHORED rows (21)','ks_a.md:Rulings'],['s3.md','ks_a.md'],
  grade='PARTIAL',verified_by=['KS-A:B32.19 SALIENT-nominal -> UNANCHORED; B35.16 UNANCHORED -> SALIENT-nominal (TW-1 cost lasting); B35.20 UNANCHORED (R-14 absent); B35.24 UNANCHORED; B28.32/.33 UNANCHORED confirmed'],
  fix=H(),notes='s3: B28 adds a 7-commit scene-access family shipping off against A-63/A-64 ("measure before it ships") plus ~9 draw conversions at control 0 against A-24; B35 proportionate to G8 except three dormant knobs and the unmeasured pool mismatch (B35.10 UNDECIDED (9)(ii)).')

R('Saliency S4 (B23, B30, B33, B36, B31; 122 rows): SALIENT 20, MAINT 59, UNANCHORED 42, HELD 1; reach YES 5, PARTIAL 23, NO 89; KS-B changed ~12 tags and found B23.R1 and B36.R1 missing','HOLDS','OPEN',v12('2'),
  ['s4.md:7 FINAL TALLY AND LISTS (122 rows)','ks_b.md:§1 changes,§3 coverage'],['s4.md','ks_b.md'],
  grade='PARTIAL',verified_by=['KS-B:B30.01 MAINT -> SALIENT (R-04.c5); B31.05, B31.17 MAINT-weak -> UNANCHORED; B33.09, .43 MAINT -> UNANCHORED; B33.03, .35, .49 UNANCHORED -> SALIENT-dormant weak (R-04.a requisition); B36.04 SALIENT -> MAINT; B36.07 UNANCHORED -> SALIENT reach NO; B36.14/.15 UNANCHORED -> MAINT (A-80/A-81)'],
  fix=H(),notes='s4 fact: R-04.c1 chain (B36.03/.04/.06) is the only live-observable conjunct anchor in the five batches; B23.18 (loser grudge names the victor, ~8 lines at _eff_march) is the one EDIT-shaped position; B33 does not reach its own verbs breaks (exchange/give/pardon/determine refused or never chosen).')

R('Saliency S5 (B38, B39(+a), B40, B98, B99, B42-B47; 274 ids): SALIENT 80, MAINT 181, UNANCHORED 13; KS-B: 8-10 of B40 23 MAINT rows have no ruling','HOLDS','OPEN',v12('2'),
  ['s5.md:TALLIES,UNANCHORED (13),E-RATIO','ks_b.md:§1,§2,§8'],['s5.md','ks_b.md'],
  grade='PARTIAL',verified_by=['KS-B:B38.02 -> MAINT (A-82); B38.15 -> SALIENT (R-04.c1); B38.16 -> SALIENT-weak; B38.68 -> SALIENT-weak; B38.71 -> MAINT (A-80); B38.01 "switch dead" WRONG (held_reading any stays control arm B38.17/.18/B38.71 C13); B39.19/.20 -> UNANCHORED; B40.07/.11/.13/.15/.18/.19/.23/.24/.29 -> UNANCHORED; B42.08 -> UNANCHORED; B98.47/.94/.39/.40/.67/.68 anchors false'],
  fix=H(),notes='s5 hours: B98 97 ids = 71 flips + 22 BLOCKED + 1 POINTER + 1 RETIRED + 1 READING + .99; E-ratio disproportionate: B38.71, B38.01, B38.66/.85, B39.15, B40.02, B40.21 edits 6/8, B40.10/.27, B38.84.')

R('Saliency S6 premise index: confirmed rows list; about 80% of cited lines hold; index omits ~40 carrier mappings and 3 premises; 3 of its 10 gaps overturned or rewritten','HOLDS','OPEN',v12('2'),
  ['s6.md:§1-§6','ks_c.md:Bottom line,§1,§7'],['s6.md','ks_c.md'],grade='PARTIAL',
  verified_by=['KS-C:~60 lines opened, 2 misquoted (v13p4:268 is :263; the (d) phrase); gap 6 fix, gap 10 (argue half), most of gap 1 fix overturned; two runners-up killed (R-03.c collision; edit-if-(i)-reads-0)'],
  fix=H(),notes='Confirmed premises: A1 P1 reach/answer/recall, P3 draw, P5, P6, P7; A2 S1a mechanism, S3a, S4a; A3 PC-1, SG-1, MB-1 module, XS-1, CH-1; A4 S1, S4, S7, S8. Verdict 4: every cheapest fix needs a Layer-1 check (AX-2 rules out world_q reads in decision/).')

R('Saliency tallies of s1, s4, s5 use incompatible conventions: whether a position must touch the "broken half" and whether conjunct contribution counts','CONFLICT','OPEN',v12('2'),
  ['ks_b.md:§6 Consistency across s1-s5','s_brief.md (position serving an open conjunct is SALIENT; do not demote merely for no premise)','s4.md:key line 15 ("broken half" rule)'],
  ['ks_b.md:§6','s1.md','s4.md','s5.md'],
  conflicts=[{'source':'s4.md key (line 15)','claim':'a position is SALIENT only if it touches the broken half of the premise (B33.21/.31 MAINT under that rule)','evidence':'ks_b.md:§6'},
             {'source':'s_brief.md / s5.md','claim':'a position serving an open conjunct or IMPROVE/EDIT premise is SALIENT (B39.06, B40.08, B98.60 SAL)','evidence':'ks_b.md:§6; s_brief.md'},
             {'source':'ks_b.md','claim':'same premise tagged differently: A1.P2 succession (s4 MAINT vs s5 SAL); R-04.c1 chronicle (s4 SAL vs s5 MAINT/UNANC); requisition formation (s1 SAL vs s4 UNANCHORED); money dials; unit learning; institution edits','evidence':'ks_b.md:§6 lists; reach-based demotion by s4 on B36.07 and s5 on B40.22 contradicts the brief'}],
  grade='PARTIAL',fix=H('Fix one convention before comparing tallies across files.'),notes='Not adjudicated; KS-B verdict 5: "tallies cannot be compared until one convention is fixed". KS-A (s1-s3) found s1/s2/s3 also disagree on POINTERs, A2.S2/A2.S3, IS-MB-05 reading, B32/B35 "nominal" premise.')

R('KS-A observation: v13.md:17 carries Jordan "v11 items survive if nothing supersedes them"; no agonist weighed it as an anchor; if it counts, most UNANCHORED rows become MAINTENANCE','GAP','OPEN',V13,
  [V13+':17 (reopened: "v11 items survive if nothing supersede...")','ks_a.md:Observation, not ruled on'],['ks_a.md:Observation'],grade='FULL',verified_by=[],
  fix=H('Decide whether the v11-survival rule is an anchor before acting on any UNANCHORED list.'),notes='Not ruled by KS-A. Interacts with F4 rejections (D-18 design-first rows).')

R('Already-met grounds: s2/s3 call examine/train/surveil/thread_read/oblige/open_case "BUILT OUT at HEAD" from a 4-season seed-0 run; R-05.b own reading is 2 seasons over seeds 0-2','CONFLICT','OPEN',RQ,
  ['x_aperture_4_0.txt:218-290 (4 seasons, seed 0)',RQ+':690,:699 (R-05.b readings 2 seasons seeds 0-2; covenant 3 of 3 seeds)','ks_a.md:verdict 3'],
  ['s2.md:cross-cutting 1','s3.md:head','ks_a.md:verdict 3,Rulings B22.13/B26.14'],
  conflicts=[{'source':'s2.md:cross-cutting 1','claim':'interview, utter, oblige, open_case, research, reconstruct, examine, surveil, survey, create_record, train are BUILT OUT at HEAD: rows whose only R-05 ground is one of these (B25.04, B26.07/.08/.12-.15, B22.13) are MAINTENANCE','evidence':'x_aperture_4_0.txt:218-290'},
             {'source':'ks_a.md','claim':'the high-count verbs and covenant are safe (req 690,699) but examine 5, train 2, surveil 3, thread_read 1 are not: instrument mismatch (4-season one seed vs 2 seasons seeds 0-2); B22.13, B26.14 -> SALIENT','evidence':'ks_a.md:verdict 3; RQ:699'}],
  grade='RAN',fix=H('Re-read the low-count verbs at the R-05.b instrument before treating their carriers as MAINT.'),notes='Also B12c.04 states "R-09.b open: argue pools only" but POOLS ROLLED reads yes on 15 non-combat verbs (x_aperture:165-180).')

R('False or misnamed ruling anchors in saliency rows (~22): ED-MB-0102 (B19.73-.75, B30.01; absent from every ledger, real anchor HANDOFF_MB.md:9), A-98, AM-F cards, A-30, D-41, proposals offered as rulings','STALE','OPEN',v12('2'),
  ['cmd: ED-MB-0102 count in registers/editorial_ledger_mb.jsonl = 0; file ends ED-MB-0101 (reopened)','registers/handoffs/HANDOFF_MB.md:9 (reopened: "THE GRID IS NOMINAL (RULED, Jordan)")',v13(6)+':7 (id only reserved for B19.72)','proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md:134 (A-98 vocabulary),:184 (D-41 ladder closure),:31 (A-25 social obstacle composer)'],
  ['ks_a.md:False anchors 1-7','ks_b.md:§4 False anchors 1-15'],grade='RAN',
  verified_by=['KS-A:7 false/overstated','KS-B:15 more (B23.09 A-25 should be A-57/A-58/A-65..A-70; UMR is a proposal not Layer 1; U5d_STORY proposal; D-12 = A-12; BYZ-C, P-08, D-5 not rulings; 27_MB proposal)'],
  fix=CL('correct anchors when a position row is next edited; no sweep (reader discipline)',0),carrier=[],
  notes='Anchor ids re-checked by KS-A/KS-B against DECISIONS_ANSWERED.md and ED ledgers; s1-s5 tags built on them are corrected in the S1-S5 rows.')

R('s5 F2: creed-stack score route dark -- confliction_weight ships 0 and no B98 row flips it; narrowed: faith rows stay live via doctrine in the pursuit weights','DEAD','NARROWED',v12('40'),
  ['engine/season/data/fixtures.py:997 (reopened: confliction_weight=0)',v12('40')+':68 (only workplan hit: B38.03 "stays damped")','engine/season/queries/person_q.py:1506-1530 (religious intensity scales doctrine in pursuit; KS-B)','engine/season/decision/choose.py:257-262,:1054-1055'],
  ['s5.md:F2','ks_b.md:5(e)'],verified_by=['KS-B:CORRECT that conf. weight ships 0; F2 conclusion overreaches (third live route: doctrine); caste, militarism, Altonia axes dark'],
  premise=['A2.creed'],ners=['R'],sal='CULL',fix=('NONE','B38.14, .17, .19-.25, .53 reach choice only via occasions, credit factor (B38.22) and sway draw (B38.55) unless a B98 flip is added; faith intensity is live.',None,False),carrier=['B38.03','B38.14','B38.17','B38.19','B38.20'],grade='FULL')

R('s5 F7 "B40 touches the no-player half in no position" is overbroad: B40.12-.25 are behaviour movers on the realm, not only seat-played scenarios','PLAN-DEFECT','KILLED',v12('43'),
  [v12('43')+':95-108 (B40.12-.25 content rows the realm builds; RE-PIN movers listed :43)','ks_b.md:§6 s5 F7'],['s5.md:F7','ks_b.md:§6'],verified_by=['KS-B:overbroad'],
  grade='PARTIAL',kb='KS-B',fix=H(),carrier=['B40'],notes='killed_by KS-B (partly): B40 scenarios are seat-played, but its content rows move the realm hash.')

# ---- UNANCHORED groups by lane (saliency CULL candidates; deferral rejected where a reader exists) ----
R('UNANCHORED (no premise break, open conjunct, ruling or Layer-1 row): B12c.09, .25; B24a.02, .07; B11F1.06; B20.15-.17 (+B20.10, .19, B12c.16, .26 in effect)','PLAN-DEFECT','OPEN',v12('2'),
  ['s1.md:UNANCHORED rows','ks_a.md:B12c.09,.25,B24a.02,.07,B11F1.06,B20.15,.16,.17 CONFIRMED'],['s1.md','ks_a.md','p3a1.md:C1'],grade='PARTIAL',verified_by=['KS-A:CONFIRMED (B12c.16, B20.10, B20.19 -> SALIENT reach NO; B12c.09 -> MAINT-unjustified)'],
  sal='CULL',fix=('CUT','Per-row: DESIGN-FIRST doc rows B24a.02 and B11F1.06 carry no build; F3/F4 D-18 kept them (design-first rule v13.md:133). B11F1.06: ED-IN-0352 (7) says caps out of scope, "No build follows in v12".',None,False),carrier=['B12c.09','B12c.25','B24a.02','B24a.07','B11F1.06','B20.15','B20.16','B20.17'])

R('UNANCHORED in s2 (18): B25.08/.12/.18, B22.10 pointers; B27.14/.19/.20/.22, B26.16 design-first; B25.11, B27.13/.26/.27, B37.06/.16, B37p.02, B22.17, B26.17 carry code or tests with no premise','PLAN-DEFECT','OPEN',v12('2'),
  ['s2.md:THE UNANCHORED ROWS (18)','ks_a.md:B25.11,B27.19,.20,.22,.26,.27,B37.06,B37.16,B37p.02,B22.17,B26.16,.17 CONFIRMED; B27.13/.14 changed to MAINT justified; pointers follow target'],['s2.md','ks_a.md'],grade='PARTIAL',
  verified_by=['KS-A:CONFIRMED except B27.13 (A-39) and B27.14 (ED-SC-0038)'],sal='CULL',fix=('CUT','B37.06 re-asserts B37.04 arm (b): keep only the dearth test; B37.16 duplicates B32.16 edit 1 (NPC-021 home -> b_s_036_cathedral, p32:377 vs p34:424).',None,False),
  carrier=['B25.11','B27.19','B27.20','B27.22','B27.26','B27.27','B37.06','B37.16','B37p.02','B22.17','B26.16','B26.17'],
  notes='KS-A missed defect: B37.16 and B32.16 edit the same fact (NPC-021 home). Pointers B25.08/.12/.18, B22.10 carry no saliency of their own.')

R('B37.16 and B32.16 both set NPC-021 home to b_s_036_cathedral (duplicate edit in two batches)','MISOWNED','OPEN',v12('32'),
  [v12('32')+':377 (B37.16)',v12('34')+':424 (B32.16 edit 1)'],['ks_a.md:B37.16 missed defect'],verified_by=['KS-A:CONFIRMED + missed defect'],
  fix=CL('keep one of the two edits (the owner batch of the NPC)',2),carrier=['B37.16','B32.16'],layer='2; CLAUDE.md §8 (one owner)')

R('UNANCHORED in s3 (21): B32 (16: kit .01-.05,.09-.13,.15-.17,.28-.30,.19), B28.32/.33, B35.16/.20/.24; F4 rejects deferral of the kit (real readers)','PLAN-DEFECT','OPEN',v12('2'),
  ['s3.md:UNANCHORED rows (21)','ks_a.md:B32.01-.05,.09-.13,.15-.17,.28-.30,B28.32/.33,B35.20,.24 CONFIRMED'],['s3.md','ks_a.md','t3.md'],grade='PARTIAL',
  verified_by=['KS-A:CONFIRMED (B32.19 added; B35.16 -> SALIENT-nominal)','F4:kit .01-.05/.08-.10 HOLD (readers B33/B39/B40)'],sal='CULL',fix=H('Anchor, if any, sits in downstream B33/B39/B40 rows (s3 caveat); not evaluated.'),
  carrier=['B32.01','B32.12','B32.15','B32.16','B32.17','B28.32','B28.33','B35.16','B35.20','B35.24'])

R('UNANCHORED in s4 (42): B33 (29), B36 (7), B31 (5), B23.15; each cites no ruling stating what it builds and none repairs a refused or unchosen verb','PLAN-DEFECT','OPEN',v12('38'),
  ['s4.md:UNANCHORED ROWS AND WHY (42)','ks_b.md:§2 confirmed B33 UNANCHORED .01,.02,.11,.13,.15,.20,.24,.26-.28,.32,.33,.36-.41,.44-.46,.48,.50'],['s4.md','ks_b.md'],grade='PARTIAL',
  verified_by=['KS-B:CONFIRMED; B33.09, .43, B31.05, .17 added; B33.03/.35/.49 removed (SALIENT-dormant weak)'],sal='CULL',
  fix=H('Not demoted for lacking a premise: restore by trigger (a ruling, or its consumer executing). False-N-line check: the verb each feeds already exists and forms; the lost possibility is nothing that runs today (s4).'),
  carrier=['B33.01','B33.02','B33.11','B33.24','B33.32','B36.05','B36.11','B36.13','B31.11','B31.12','B31.13','B31.15','B31.18','B23.15'])

R('B23.15 is a POINTER whose own UNDECIDED (2) says E3 has no target; plan counts it as an open position','PLAN-DEFECT','OPEN',v12('37'),
  [v12('37')+':(B23.15 UNDECIDED (2))','v12 part37.md:313-316 (KS-B reopened; confirms B23.15 anchor)'],['s4.md:B23.15','p3a2.md:B23 pointers'],grade='PARTIAL',verified_by=['KS-B:B23.15 confirmed UNANCHORED'],
  fix=CL('fold B23.03/.11/.15 pointers into their targets (plan text only, closes 3 positions)',0),carrier=['B23.15','B23.03','B23.11'],nv=True)
