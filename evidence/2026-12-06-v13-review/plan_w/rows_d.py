from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)

R('All 394 GATE edge lines: the 253 with a CLOSED source name real SHAs that are ancestors of HEAD; 0 unmet, 0 nonexistent (constrain nothing today)','HOLDS','OPEN',V13,
  ['cmd: p3b_sha.py -- git cat-file -e <sha> and git merge-base --is-ancestor <sha> HEAD for 253 of 253 (p3b.md:§0)','v13.md:314-318 (surrogate pins by design: B00/B01/B01a -> cbca1ad4f, B02 -> 895dc0731, B03a -> ae7955b7a, B03c -> 51f3afe00)'],
  ['p3b.md:§0','x_plan.md:§2'],grade='RAN',control=True,verified_by=[],
  fix=('NONE','Optional: strike the 253 already-met GATE lines from open batch headers (they gate nothing; v13 §7.7 reads each as an ancestor test).',-253,True),
  notes='J-05 closed (squash-merge repair). GATE SHAs in x_plan were unverified; p3b verified them.')

R('141 open-open edge pairs, 91 implied by a longer path, 50 remain: TRUE 23, TRUE-NARROW 13, MERGE-ORDER 4, UNSUPPORTED 3, STRUCTURAL 7 (B98/B99-last)','HOLDS','OPEN',V13,
  ['cmd: p3b_graph.py, p3b_overlap.py, p3b_cite.py, p3b_class.py (transitive reduction; src-handle citations in dst items) (p3b.md:§0,§2)','p3b.md:§2 table'],
  ['p3b.md:§2'],grade='RAN',verified_by=[],
  notes='Items-citing-src is a regex lower bound on real dependence. TRUE: B11F1->B11F2, B11F2->B38, B12c->B22, B12c->B37, B19->B20, B20->B22, B22->B23, B22->B31, B24a->B27, B25->B28, B26->B44f, B27->B32, B28->B33, B28->B38, B32->B33, B32->B35, B36->B38, B38->B39, B39->B40, B42->B31, B45->B28, B47->B43, B47->B44w.',
  fix=('NONE','',None,True))

R('13 TRUE-NARROW edges are batch-wide gates where 1-3 items need the source: candidates for item-level STOPS IF (precedent B25 handling of B24a/B21)','PLAN-DEFECT','OPEN',V13,
  ['p3b.md:§2 TRUE-NARROW list (B12c->B11F1 2/8; B12c->B21s 1/3; B12c->B25 1/22; B20->B41 1/15; B21s->B33 1/52; B22->B30 1/11; B23->B38 2/44; B24a->B21s 1/3; B25->B26 2/18; B27->B28 2/37; B33->B39 1/36; B35->B36 1/18; B37->B37p 2/6)',v12('30_cont')+':18,:21 (B25 handles B24a and B21 as STOPS IF, "not edges of §2.1")'],
  ['p3b.md:§2,§7(2)'],grade='RAN',verified_by=['F4:D-11 keeps B12c->B25 as a gate (TRUE read-after-write); the other 12 not ruled'],
  fix=CL('convert the item-level ones to STOPS IF at the dst item; measured makespan effect small (B12c->B25 alone 0.7 h); value is lane width (B25 could start at hour 0 not 15, FI idle 15 h)',13),carrier=[],
  notes='Not adopted by F4. B20->B41 is HASH EQUAL; plan edge note v12 part29:49-50.')

R('3 UNSUPPORTED edges (B20->B32, B26->B33, B37p->B39) and 4 MERGE-ORDER edges (B43->B28, B43->B35, B25->B32, B26->B23) cite no read-after-write','PLAN-DEFECT','OPEN',V13,
  ['p3b.md:§2 (B32 shares only hot data files with B20; B26->B33 closing-SHA read list v12 part38:59; B37p->B39 same lane 0 citations)',V13+':640 (B43->B28 "a lane-order convenience and may be dropped")',v12('36')+':30 (B43.01 vs B35.16 budget.budget)',v12('34_cont')+':217 (B25->B32 file-order chain)',v12('37')+':151 (B26->B23 one WHERE line)'],
  ['p3b.md:§2','f4.md:D-18 (rejects adding GATE edges; V13-3 "true edge only")'],grade='RAN',
  verified_by=['F4:D-18 rejects adding edges, does not rule dropping these','F3:K3 B43 gate on B23 overturned'],
  fix=CL('drop B20->B32 and the plan-droppable B43->B28; B43->B35 is a real symbol (budget.budget): keep; sensitivity: B12c->B25 + B20->B32 drops 166.0 -> 160.5 h',4),carrier=[],
  notes='V13-3 (WP13:504): a gate is a shared symbol or read-after-write, never "merges first".')

R('Critical-path tail is width 1 for the last ~90 h (B38->B39->B40->B98->B99); B98 alone 42.5 h; B39a split moves B40 beside B38 but B98 stays one lane','PLAN-DEFECT','NARROWED',V13,
  ['p3b.md:§0 width table (5 at hour 0, peak 7, 1 from 75.8 h to 166 h)',V13+':654 (tail 108.5 -> 91.6 h after B39a)','f3.md:D3.1'],
  ['p3b.md:§0','f3.md:D3.1','f4.md:D-16','k3.md:D3.1 KEPT'],grade='RAN',
  verified_by=['K3:KEPT (108.5 h at width 1)','F4:D-16 moves B40 beside B38; B98a split stays Jordan lever (V13 §6.4)'],
  nj=True,fix=('NONE','B98a/B98 split by owner readiness is Jordan call held back in PR body (D-35); first examine whether B40 (FA) truly needs B39 (WR) done by D-16.',None,True),carrier=['B98','B39a'],
  notes='p3b: lane rule alone gives 132.1 h; gates give 166.0 h; dropping every NO-CITE edge plus 1-2-cite edges 150.5 h with lane rule, 133.5 h without.')

R('B98 EST 42.5 h applies 0.4 h to every row including 22 BLOCKED and POINTER/READING/RETIRED rows the loop does not run; tail over-stated by the plan formula','PLAN-DEFECT','OPEN',v12('2'),
  [v13(5)+':266 (F4 [V])',V13+':54','v12 part2 section 1.3 B98 row 42.5 h'],['f4.md:D-20 observation'],grade='PARTIAL',verified_by=[],
  fix=('NONE','Observation only (F4: amount not re-derived); quote only E-15 sums.',None,False),carrier=['B98'])

R('B98: collapse of 23 no-work BLOCKED/RETIRED/POINTER blocks into one table (T5, p3a2) rejected: blocks carry owner and trigger copied at expunge','HOLDS','OPEN',v12('44'),
  [v12('44_cont')+':308-313',v12('44_cont2')+':199-209,:221-227','p3a2.md:B98 (24 blocks, 188 plan lines)'],
  ['t5.md:E B98 block','p3a2.md:B98 (d)','f4.md:D-17 REJECT'],verified_by=['F4:REJECT (reading cost only; transcription risk in the batch that sets shipped values)'],
  fix=('NONE','No edit required.',None,True),carrier=['B98'],
  notes='T5 itself lists live branches inside B98.34, .41, .52. The 71 flips are one-value edits at the DATA rung (nothing lower).')

R('`GATE: Batch B43` on B44w (K1-1) and `GATE: Batch B47` on B23/B30/B31 and B43 on B23 rejected: no symbol or read-after-write edge (V13-3)','HOLDS','OPEN',V13,
  [V13+':504 (V13-3: a gate is a shared symbol or read-after-write, never "merges first")',v13(1)+':150 (B47.07 is a READING with no commit)','p3b.md:§3 K1-1','t4.md:ORDER edge; s4.md:§6.1; p3a2.md:X5,X6'],
  ['p3b.md:§3 K1-1','p3a2.md:X5,X6','t4.md:top','s4.md:§6.1','f3.md:B43 gate on B23 overturned','f4.md:D-18 REJECT'],
  verified_by=['F4:REJECT (V1 re-base at entry covers a moved scene budget; no symbol edge)','K3:B43 gate on B23 overturn KEPT'],
  premise=['K1-1'],fix=('NONE','No edit required.',None,True),carrier=['B23','B30','B31','B44.05'],
  notes='s4 fact stands: mover code of B23 .02-.11/.13/.14/.17/.18, B30 .03/.10 and B31 (but .14) reaches nothing while fought fields 0 and march att 0 (x_aperture_4_0.txt:290,:128). Ordering by lane (FA: B47->B43->..) holds it.')

R('K1-2: B98.07 (stance_scale) follows B44.05 at batch level (B98 GATE B44w) but only "after the attempt": B44.05 can STOP and B98 still opens','HOLDS','NARROWED',v12('44'),
  [v12('44')+':82 (GATE: Batch B44w-wr-motive for B44.07/H-550 and B98.28)',v13(4)+':226 (B44.05 STOPS IF)','p3b.md:§3 K1-2'],
  ['p3b.md:§3 K1-2','p3a2.md:X3','f4.md:K1 table','k5.md:K1-2'],verified_by=['K5:ordering met; S defect not fixed (ruled C3-L10, ED-FA-0056 (B)); flood risk only read'],
  premise=['K1-2'],fix=('CLOSE','Optional: add B44.05 to B98.07 DEPENDS ON (p3b).',1,True),carrier=['B98.07','B44.05'])

R('B30 vs B31 unordered and B30.09 premise "neither is in the tree today" is false (fight.py:60-67 already reads the opposition rate); B30.09 step 0 makes it test-only','HOLDS','OPEN',v12('37_cont'),
  [v12('37_cont')+':238-240 (B30.09 step 0)','modules/combat/fight.py:60-67','modules/combat/core.py:105 (SL.opposed_ob)','modules/social_contest/proceeding.py:614'],
  ['p3b.md:§4 B30 vs B31','s4.md:§6.6','t4.md:B30.09 LOWER','f4.md:D-29 NO EDIT','ks_b.md:B30.09 one-owner claim holds'],
  verified_by=['F4:NO EDIT (its own step 0 already makes each half "the test only")','KS-B:confirmed fixtures.py:1417, core.py:39,:105'],
  fix=('NONE','No edit required; V13 text now says B30.09 edits fingerprinted files only if step 0 finds the rate unread (applied with D-12).',None,True),carrier=['B30.09','B31.20'],
  notes='p3b asked for one line on order of B30/B31; D-12 (d) rewrote the B31.20 precondition to name movers.')

R('Hot files: rosters.yaml (25 batches, 5 contested keys), world_q.py::questions_for (10 editors), verb_table.yaml, hole_register.yaml, fixtures.py: sequencing rules, no file split','HOLDS',S,V13,
  ['cmd: p3b_hot.py (293 of 528 batch pairs concurrent; 272 share a file; 107 share file and symbol)','p3b.md:§5 table',V13+':643 (rule 5 (a)-(e) as amended)'],
  ['p3b.md:§5,§7','f4.md:D-19'],grade='RAN',verified_by=['F4:D-19 adopted; K4/K5 corrections applied'],
  fix=('NONE','Rules applied; per-lane registry splits are new code and dissolve nothing the sequencing lines do not.',None,True),carrier=['B22','B25','B26','B28','B32'],
  notes='.gitattributes has no merge driver and rerere unset (p3b git config read): every "keep both" is a by-hand merge. hole_register: 104 new rows in pre-allocated H-499..H-855 blocks, no id collision; text conflicts only at tail.')

R('tests/_realm_goldens.py is named in 20 batches but P15 voids re-records until B99; "HASH MOVER, one re-pin" still heads 28 batches and V13 §7.4 "re-pins once" is stale against P15','STALE','OPEN',V13,
  [V13+':112 (P15)',V13+':41 (reopened: heading template "HASH <EQUAL | MOVER, one re-pin>")',V13+':187 ("re-pin happens once per batch, at .99 (E-1; P15)")',v12('42')+':46 (B39 heading "HASH MOVER, one re-pin" reopened)','cmd: grep -c "HASH MOVER, one re-pin" workplans/valoria_master_workplan_v12_part*.md (>=1 in parts 26,28,28_cont,29_cont,30,30_cont,31,32,33,33_cont,...)'],
  ['p3b.md:§5 tests/_realm_goldens.py'],grade='RAN',verified_by=[],
  fix=CL('read "re-pin" in headings as "void until B99 (P15)" -- P15 already states that rule; a text-only note, no edit to 28 headings required',1),carrier=['B99'],
  notes='p3b: file docstring records 5 merge re-pins before P15 (B24p twice, B11, B21b, B12b).')

R('Lane declarations: every one of 33 open batches names exactly one lane and one IN-FLIGHT row in that lane HANDOFF file (B12c names SE+WR, D-21)','HOLDS','OPEN',V13,
  ['cmd: script over 34 batch headings (p3b.md:§6)','CURRENT.md:19 ("the one active plan for every lane; no carve-out")'],
  ['p3b.md:§6'],grade='RAN',verified_by=[],
  fix=('NONE','',None,True),notes='Lane counts: IN 7, WR 6+B12c, FA 5, MB 5, SC 3, FI 3, SE 1+B12c, GO 1, PC 1. B44 split into B44f (FI)/B44w (WR) keeps one batch per lane (v13_part4.md:19).')

R('Startable at hour 0 by gates: B19, B12c, B24a, B42, B47, B45 (B45 and B47 share IN, so 5 by lane rule); lanes with no startable batch: FI, FA, GO, SE-alone','HOLDS','OPEN',V13,
  ['p3b.md:§0 (p3b_sim.py width table; B19 in flight HANDOFF_MB.md "PARTIAL CLOSE, PR #657")',V13+':624 (five batches open at hour 0)'],
  ['p3b.md:§0','f4.md:D-20'],grade='RAN',verified_by=[],fix=('NONE','',None,True),
  notes='Lane-rule list schedule within 1.5 h of the plan own 164.5 h; width 5 at hour 0, peak 7 at 29.1-34.1 h.')

R('B44.02 (one roster symbol, serves open R-04.c7) waits behind B25 (22 items) and B26 (18) via B44f gating for batch-shape reasons though it touches no file they edit','PLAN-DEFECT','OPEN',v13(4),
  [v13(4)+':19-20,:31 (GATE B25 and B26 on B44f; PARALLEL ITEMS distinct files)','engine/season/harness/scenarios.py:412 (CUT_A_VERBS lacks determine)'],
  ['p3a2.md:B44.02'],grade='FULL',verified_by=[],premise=['R-04.c7'],
  fix=CL('let B44.02 ride the first open batch (B47, IN, hour 0) or relax the gate to B44.01/.03 only',1),carrier=['B44.02'],
  notes='Not adopted; F4 D-6 only reversed the arrow. Mixed with R-04.c7 gap (4 of 20 runs).')

R('B44.06 (H-429 design) serves no conjunct and no Part 1 premise; may conclude "no further fact"; close H-429 by the ladder','PLAN-DEFECT','OPEN',v13(4),
  [v13(4)+':47,:40 (net lines 0; ADVANCES OBS gate 4 realm read)'],
  ['p3a2.md:B44.06','s5.md:UNANCHORED B44.06'],grade='FULL',verified_by=['KS-B:not among changed rows'],sal='CULL',
  fix=('CLOSE','close H-429 by the ladder unless B98 "one item per member" is wanted; saves an opus+ners design position and a proposals file',0,True),carrier=['B44.06'])

R('B47.07 table duplicates B44.04 re-measure for move/migrate (same wrapper, seeds, HEAD 9dd9455b7 median -0.044 vs 8.0)','PLAN-DEFECT','OPEN',v13(4),
  [v13(4)+':194 (B44.04 re-measure)',v13(1)+':140-150 (B47.07)','p1_A5.md:rank percentiles; v13_part4.md:194 (median -0.044 max 0.187 vs top 8.0, CHOOSER-001 cite)'],
  ['p3a2.md:B47.07'],grade='PARTIAL',verified_by=[],fix=CL('B44.04 cites B47.07 table instead of repeating it (text only)',0),carrier=['B44.04','B47.07'],nv=True)
