from lib import *
CL=lambda t,n=None:('CLOSE',t,n,True)
H=lambda t='':('NONE',t,None,True)

R('B33.31 builds three seats VACANT and B23.04 adds a verb row while the loop executes confer/succeed 0 times; each new verb is an unmet R-05.b term; ruled (A-35/A-58) so not a cull, but should follow B44.05','PLAN-DEFECT','OPEN',v12('38_cont'),
  [v12('38_cont')+':183 (B33.31)',v12('37')+'(B23.04 seize_place row)',RQ+':R-05.b denominator n=len(VERB_TABLE)','x_aperture_4_0.txt:102,:145,:149 (confer/succeed/revoke att 0)'],
  ['s4.md:§6.5','p3a2.md:B23.04,B38.84 note','t4.md:B33.31,B23.04'],grade='PARTIAL',verified_by=['KS-B:B33.31 anchors confirmed (MAINT rows .05-.08...)'],
  premise=['K1-3','R-05.b'],ners=['R'],fix=CL('order B33.31 and B23.04 after B44.05 (text only); same for B38.84 (riot row)',1),carrier=['B33.31','B23.04','B38.84','B44.05'],
  notes='s4 fact: mover code of B23/B30/B31 reaches nothing while fought fields 0 and march att 0; rejected as a gate edge (V13-3), see GATE row.')

R('B35.10 pool-range mismatch is unmeasured: oracle integer pool and Ob 1-8 ship unchanged beside continuous season pools; no batch gate reads host pool range vs aperture POOLS ROLLED; B98 re-expression has no target','GAP','OPEN',v12('36'),
  [v12('36')+':(B35.10 UNDECIDED (9)(ii))','x_aperture_4_0.txt:165-180 (POOLS ROLLED)'],
  ['s3.md:PARTIAL/NO reach (A5-G9 two ladders iii)','t3.md:B35.10 LOWER add reading R3','ks_c.md:§1 TW-1 confirmed deferred'],grade='PARTIAL',verified_by=['KS-C:TW-1 deferral confirmed'],
  premise=['A5.G9','A3.TW-1','NERS:S'],ners=['S'],
  fix=CL('add a pool-range reading to B35.10 GATE (T3 R3): host pool range vs POOLS ROLLED',2),carrier=['B35.10'],
  notes='s3: the only Part 1 S defect in these four batches with no owner after the plan runs.')

R('B26.15 steps 4-5 add a sixth witness channel against the five channels of architecture/meta/04_CODE_ARCHITECTURE.md:826-832; Layer-1 amendments are on the held-back list','MISOWNED','OPEN',v12('33_cont'),
  ['architecture/meta/04_CODE_ARCHITECTURE.md:826-832 (reopened: five channels co_located, document_key, witness_key, post_remit, reach)',v12('34_cont')+':244 (AM-F-01; B37p.01 cut the kin channel on this basis)',v12('2_cont2')+':(section 7 held-back Layer-1 amendments)'],
  ['s2.md:cross-cutting 5','f4.md:O-1','ks_a.md:B26.15 -> MAINT justified (A-109) but Layer-1 flag stands'],verified_by=['KS-A:flag stands'],layer='1-amend',nj=True,
  fix=('CLOSE','Rule at B26.15 open: add the channel via a Layer-1 amendment (Jordan ratifies) or implement within the five.',None,False),carrier=['B26.15'],
  notes='F4 O-1: reported, outside lane; nothing changes the held-back status.')

R('B28.13 is labelled MOVER "at sitting_exchanges above 0 only" but the shipped value is 1: it moves the realm wherever a covenant executes (144 per 4 seasons)','PLAN-DEFECT','OPEN',v12('35'),
  [v12('35')+':93 (reopened: "MOVER(behaviour), at sitting_exchanges above 0 only")','engine/season/data/fixtures.py:1934 (reopened: sitting_exchanges=1 SHIPPED)','x_aperture_4_0.txt (covenant via 144)'],
  ['s3.md:PARTIAL/NO "Mover that is live, not dormant"'],grade='RAN',verified_by=[],
  fix=CL('relabel the HASH line: B28.13 is a live mover at the shipped setting',1),carrier=['B28.13'])

R('R-04.c1 chain: B36.03/.04/.06 are the only live-observable conjunct anchor in B23/B30/B33/B36/B31; chronicle lines name no subject (reproduced); R-04.c4 is not carried by B23','HOLDS','OPEN',v12('39'),
  [v12('39')+':28 (B36 REQUIREMENT chronicle --seed 0 --seasons 2)',v12('39')+':196 (B36.06)','s4.md:§6.7,§6.8 (reproduced break)',RQ+' R-04.c1,c4'],
  ['s4.md:§6.7,§6.8','p3a2.md:B36 (d)','ks_b.md:B36.03/.06 NERS E attribution wrong'],grade='RAN',verified_by=['KS-B:B36.03/.06 NERS attributes "E (legibility)": forbidden (§0.06 never score E independently); B36.04 -> MAINT; B36.01 MAINT despite naming R-04.c1'],
  premise=['R-04.c1','K1-6'],fix=H(),carrier=['B36.03','B36.06','B36.04'],
  notes='B23.09 "R-04.c4 contributor" does not move c4 (reads field.won+lost, changed only by a fought field).')

R('NERS attributions in saliency rows: of 20 checked 15 hold; E named as the break for B12c.01, B12c.11, B19.73, B41.04, B27.16/.25 and B36.03/.06; S misapplied to B31.08, B38.14, B47.07','PLAN-DEFECT','OPEN',v12('2'),
  ['ks_a.md:NERS and E checks (5 name E as the break a cut fixes, §0.06 forbids)','ks_b.md:§7 (s4 B36.03/.06 E; B31.08 S->R; s5 B38.14 S; B47.07 S: NERS judges design not instruments)'],
  ['ks_a.md','ks_b.md:§7'],grade='PARTIAL',verified_by=['KS-A:15 of 20 hold','KS-B:upheld B23.12/.13/.18, B30.02/.08, B31.13, B33.12/.51, B36.09, B38.01/.60/.61, B42.01/.03, B98.07'],
  fix=CL('rescore at next edit; E is scored last as a ratio, never an independent axis (CLAUDE.md §0.06)',0),carrier=[],
  notes='E-ratio line counts in s2/s4/s5 mostly lack an instrument (§0.1 pt 4): B37.15 ~130, B22.02-.05 ~200+, B37p ~130-180, B27.12/.13/.28 ~180-270, s4 B33 ~15-40/row, B31.11 ~23; s3 and s5 flag theirs.')

R('B30.01 anchor ED-MB-0102 does not resolve in any ledger yet (B19.72 creates it); B19.73-.75 and B30.01 anchor to HANDOFF_MB.md:9 (RULED) instead','STALE','OPEN',v12('37_cont'),
  ['registers/editorial_ledger_mb.jsonl (ends ED-MB-0101; 0 hits for ED-MB-0102; reopened)','registers/handoffs/HANDOFF_MB.md:9 (reopened)',v13(6)+':7',v12('37_cont')+':71 (B30.01 ADVANCES R-04.c5)'],
  ['ks_a.md:false anchor 1','ks_b.md:B30.01 WRONG -> SALIENT (R-04.c5)'],grade='RAN',verified_by=['KS-A:CONFIRMED','KS-B:CONFIRMED'],
  fix=CL('anchor to HANDOFF_MB.md:9 until B19.72 lands the ledger row',0),carrier=['B19.72','B30.01'])

R('B25.02 code half is already in the tree: the opening_set edit for relation:with subjects landed as B11.69 (options.py:409-424, VerbRow.with_operands)','STALE','OPEN',v12('30_cont'),
  ['engine/season/decision/options.py:408-424 (reopened: with_subject = "subject" in row.with_operands(); filtered through telling_hearers)','engine/season/data/verbs.py:305-320 (reopened: with_operands, one reader of the with conjunct)',v12('30_cont')+':54 (SERIAL EDGES B25.02 -> B25.03, -> B25.14)'],
  ['t2.md:B25.02 LOWER (code half CLOSED)','f4.md:D-14 entry candidate B25.02 (code half [C])'],verified_by=['F4:entry candidate (cited [C], not opened by F4; reopened here)'],grade='FULL',
  fix=CL('shrink B25.02 to the half not yet built; the position is a mover (B25.99 re-pin list names it)',-20),carrier=['B25.02'],
  notes='s2: B25.02 present-person half dark at shipped telling_hearers: known (fixtures.py:1231) so reach PARTIAL.')
