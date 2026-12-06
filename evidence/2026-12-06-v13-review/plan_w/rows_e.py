from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)
H=lambda t='':('NONE',t,None,True)

# ---- triage tallies (one HOLDS row per t file) ----
R('T1 triage of B12c, B19, B24a, B41, B11F1, B20, B11F2 (72 BUILD): KEEP 50, LOWER 4, HOLD-DEFER 18, DROP 0; F4 accepted 1 lower (B12c.28), rejected the rest','HOLDS','OPEN',v12('2'),
  ['t1.md:tally (72 positions)','f4.md:D-14 table rows B12c, B24a, B41, B20','v3.md:(1)'],['t1.md','f4.md:D-14','v3.md:(1)','ks_a.md'],
  grade='PARTIAL',verified_by=['F4:0 positions HELD; rejections rest on named readers','K5:6 of 8 rejected-deferral families CONFIRMED (B41, B37p excepted)','V3:B41 PARTIAL, B37p OVERTURN-DEFER'],fix=H(),
  notes='T1 limits: B12c.07/.08/.12/.13 rated from instruction heads; every verb row protected by R-05.b ("a row leaves the table only by a ruling"). Grounded savings only: -8 (B12c.04 prose), -30..40 (B12c.28), -20..30 (B20.12).')

R('T2 triage of B25, B27, B37, B37p, B22, B26 (77 BUILD): KEEP 61, LOWER 4, HOLD-DEFER 10, DROP 1 (B22.20), UNSURE 1 (B27.28)','HOLDS','OPEN',v12('2'),
  ['t2.md:tally (77 BUILD)','f4.md:D-14 table rows B25, B27, B37, B22, B37p'],['t2.md','f4.md:D-14','k5.md:(i)','v3.md:(2),(6)'],
  grade='PARTIAL',verified_by=['F4:accepted B25.04/.05 lowers, B37.04, B22.20, B22.33 conditionals; rejected rest','V3:B22.02/.04/.05 PARTIAL; B37p OVERTURN-DEFER'],fix=H(),
  notes='T2 KEEP rows classified by cited conjunct + consumer exists; ruling bodies A-19/21/22/35/41/63/64 unopened (ledger T-all).')

R('T3 triage of B32, B28, B21s, B35 (94 BUILD): KEEP 72, LOWER 2, HOLD-DEFER 20; ~700-900 lines "avoided" is ungrounded analogy','HOLDS','OPEN',v12('2'),
  ['t3.md:tally','f4.md:D-14 rows B32, B28, B35','v3.md:(3)'],['t3.md','f4.md:D-14','v3.md:(3)'],
  grade='PARTIAL',verified_by=['F4:B32 kit HOLD rejected, .20 LOWER rejected','V3:CONFIRMED-REJECT kit .01-.05/.08-.10 and .27/.31; .28-.30 PARTIAL'],fix=H(),
  notes='T3 claim "no pending reading selects among arms of the kit" is false for B39.24 and B40 row/clause-key writes (V3).')

R('T4 triage of B23, B30, B33, B36, B31 (102 BUILD rated): KEEP 56, LOWER 13, HOLD-DEFER 33, DROP 0; ~330 lines for the B33 set is "10-25 lines per row" analogy','HOLDS','OPEN',v12('2'),
  ['t4.md:Totals (102 rated; p3a2 new-code subset 64)','f4.md:D-14 rows B23/B30/B31/B33/B36','v3.md:(4),(5)'],['t4.md','f4.md:D-14','v3.md:(4),(5)','ks_b.md'],
  grade='PARTIAL',verified_by=['F4:B33 HOLD and CUT of .24,.32 rejected (B40 readers); B36.13-.15 rejected','V3:position level CONFIRMED-REJECT where a reader is named; cluster level PARTIAL'],fix=H(),
  notes='B33.15, .50 and B31.10 rated from SOURCE/WHERE only (T4, S4 honest limits).')

R('T5 triage of B38, B39, B40, B98: B38 KEEP 51/LOWER 4/HOLD 4; B39 22/4/5; B40 20/3/5; B98 71 flips KEEP (DATA rung), 23 blocks collapse proposed','HOLDS','OPEN',v12('2'),
  ['t5.md:F tallies and five highest-yield rows','f4.md:D-14 rows B38, B39, B40, D-16, D-17','v3.md:(7),(8)'],['t5.md','f4.md:D-14,D-16,D-17','v3.md:(7),(8)'],
  grade='PARTIAL',verified_by=['F4:B39a split accepted; B98 collapse REJECTED; B38.71 lowering rejected','V3:B38.71 PARTIAL; B39.10/.17 CONFIRMED-REJECT; B39.15 PARTIAL; B40.02 PARTIAL'],fix=H(),
  notes='T5 claim B40 reads only three B39 symbols (p43:140,:214,:312) not opened by F4; V1 later confirmed B40 reads no non-a B39 symbol.')

# ---- rejected / confirmed deferral families ----
R('B41 behaviour-pin family (.05-.10, .14, .99; .06 slice blocks; port_oracle): sources split on defer vs keep; only reader is the external valoria-game parity job','CONFLICT','OPEN',v12('29'),
  [v12('29')+':27 (REQUIREMENT none; moves no row of the nine),:43 (RULE 1: later movers re-run --build),:175-190 (B41.06)','CLAUDE.md:455-457 (port waits on the port gate = precondition of a PORT)','cmd: grep oracle_pins|port_oracle|surface_trace over engine/ tests/ tools/ modules/ references/ .github/ registers/ -> 0 hits (V3)','architecture/meta/04_CODE_ARCHITECTURE.md:906-1010 (no pin text; V3 read)'],
  ['t1.md:B41 summary','f4.md:D-14 (B41 REJECT)','k5.md:(i) B41 row','v3.md:(1)','ks_a.md:B41.05,.07-.10,.14 CHANGED to MAINTENANCE-conditional','s1.md:B41 rows'],
  conflicts=[{'source':'t1.md','claim':'HOLD-DEFER .05-.10,.14,.99 until a port batch is scheduled or Jordan asks for the gate; est 250-400 lines','evidence':'consumer valoria-game parity job unavailable; CI line held back (v13.md:333)'},
             {'source':'f4.md:D-14','claim':'REJECT: B41 is the port gate CLAUDE.md §6 names; HANDOFF_GO.md:8; p29:27,:42-47; deferral moves code, saves none','evidence':'f4.md table'},
             {'source':'v3.md:(1)','claim':'PARTIAL: CLAUDE.md §6 and 04 §C.12 name no pin; behaviour half goes stale at first hash mover after B41 and no B38/B39/B40/B98/B99 position re-runs --build; defer behaviour half (HELD with trigger), keep contract half (.02-.04, .06 primitives, .13); ~350-600 lines','evidence':'v3.md (1) incl. comparable owner export_composition.py 286 + test 254 lines'},
             {'source':'k5.md:(i)','claim':'OVERREACH in basis but rejection defensible: nothing in this plan reads the pins; the port does; p29:43 obligation runs the other way','evidence':'k5.md B41 row'}],
  grade='FULL',verified_by=['V3:PARTIAL','K5:OVERREACH in basis','KS-A:MAINTENANCE-conditional (CLAUDE.md §6 anchor; second-owner E caveat for .08)'],
  premise=['GO-06','GO-08'],ners=['E'],sal='CULL',nj=False,
  fix=('CUT','Defer the behaviour half (HELD trigger: a port batch scheduled or Jordan asks); keep B41.02-.04, .06 primitives, .13 digest. V3 "last residual risk": Jordan may want pins before B98/B99 (11_GO_port_gate_order).',450,False),carrier=['B41.05','B41.06','B41.07','B41.08','B41.09','B41.10','B41.14','B41.99'],
  notes='Not adjudicated. CLAUDE.md §6: porting beyond combat slice waits on port gate (B41-go-port-gate).')

R('B41/B99/P15 mismatch: defer-pins moved `oracle_pins --build` to B99 but B99 has no such step; test_oracle_pins.py is not shipped_pin-marked; pins go stale at B38 with no owner','PLAN-DEFECT','OPEN',v12('44_cont3'),
  ['proposals/2026-11-26-defer-pins.md (ratified: section 2 defer to B99; section 5 step 3)',v12('44_cont3')+':(B99 block has no oracle_pins/--build/shipped_pin step; V3 grep)',v12('44')+':78 (B98 bare GATE: Batch B41-go-port-gate),:92 (RE-PIN names _realm_goldens only)',V13+':112 (P15 derives marker by what a test reads)',v12('29')+':43,:110 (B41.13 records pins artifact digest)'],
  ['v3.md:Plan defects incidentally','v3.md:(1) positions nobody rated (B41.13)'],verified_by=['V3:FULL read'],
  fix=CL('if B41.06-.10/.14 are kept as written, give the pins an owner (B99 --build step, shipped_pin mark); if deferred (previous row) the defect disappears',3),carrier=['B41.06','B41.13','B99'],
  notes='B41.13 (contract-freeze ED-GO row) is rated in none of t1..t5 or F4; B41.12 port_oracle --slice 2 half depends on the pin family. F4 anchor "04 §C.12" holds nothing on pins.')

R('B37p.01-.03 (kin_roles, heir_of, estates_named, World.estates): no symbol reader outside B37p; F4 rejected on a batch GATE line; entry test now in V13 §2.4','DEAD','NARROWED',v12('34_cont'),
  [v12('34_cont')+':234 (B37p.03 gate expects estate succeed at "All zero"),:268 (marry SUPERSEDED by B39)','cmd: grep kin_roles|heir_of|estates_named|World.estates over engine/ tests/ modules/ tools/ references/ registers/ -> 0 (V3)',V13+':564 (reopened: B37p .01-.03 entry-candidate row)',v12('42')+':71 (B39 GATE: Batch B37p)'],
  ['t2.md:B37p.01-.03 HOLD-DEFER','f4.md:D-14 (REJECT: B39 GATE)','k5.md:(i) UNSUPPORTED, fix 5','v3.md:(2) OVERTURN-DEFER','ks_a.md:B37p.02 UNANCHORED, .03 anchor corrected (A-15 only)'],
  verified_by=['K5:UNSUPPORTED (F4 reader is a batch line)','V3:OVERTURN-DEFER (reader: none; ~150-200 source + 3 test files)','KS-A:anchor weak'],
  premise=['A1.P2'],ners=['E'],sal='CULL',
  fix=('CUT','HELD(trigger: an authored kin graph beyond the one canon marriage) via the V13-1 entry greps (applied at v13.md:564); B37p.04/.05 keep B39 batch gate met.',-170,False),carrier=['B37p.01','B37p.02','B37p.03'],
  notes='A-15 "inheritance becomes reachable" is a ruling that natural death is on (B37.10), independent of B37p. Estimate from comparable owners, not measured.')

R('B32 form kit (.01-.05, .08-.10; dignities .12/.13) has real readers (B39.24-.26, B33.19/.23/.35/.42/.48/.49, B40.02/.03/.06/.15/.18-.25); deferral rejected','HOLDS','OPEN',v12('34'),
  ['v3.md:(3) readers B39.24 (marriage row in instruments.yaml), B33.35/.42, B40.02 lines instruments/bonds/certificates',v12('34')+':47 (tables ship {}),:102-147','cmd: ls engine/season/instruments.yaml data/instruments.py -> neither exists (V3)'],
  ['t3.md:R1/R2 B32 HOLD','f4.md:D-14','k5.md:B32 CONFIRMED','v3.md:(3)','s3.md:B32 UNANCHORED (16)','ks_a.md:B32.01-.05,.09-.13,.15-.17,.28-.30 UNANCHORED CONFIRMED'],
  verified_by=['K5:CONFIRMED (p43:36,:48,:98/:101)','V3:CONFIRMED-REJECT (only land_grant form row has no reader outside B32: data, ~0 code)','KS-A:UNANCHORED (no ruling demands a registry)'],
  sal='RETAIN',fix=H('No edit required. Saliency note: 16-24 B32 positions have ADVANCES "none of the nine"; their anchor, if any, sits in B33/B39/B40 readers (s3 caveat).'),carrier=['B32.01','B32.02','B32.03','B32.04','B32.05','B32.08','B32.09','B32.10','B32.12','B32.13'],
  notes='s3 E-ratio: ~25 B32 positions whose controls say "nothing reads it" vs 7 touching a measured gap.')

R('B32.27-.31 (list/lot/audit/warrant/eligibility): .27 and .31 have readers (B33.18/.19, B40.12); .28-.30 live or die with the Venice cluster (B33.39-.42, B40.17, B40.29)','DEAD','NARROWED',v12('34'),
  [v12('34')+':108-183 (B32.27-.31),:47 (tables ship {})',v12('38')+':532-546 (B33.18/.19 read audit_at_exit and audits_due)',v12('43')+':429-452,:539 (B40.12, B40.17)','v3.md:(3)'],
  ['t3.md:B32.27-.31 HOLD-DEFER','f4.md:D-14 REJECT','v3.md:(3)'],verified_by=['V3:.27/.31 CONFIRMED-REJECT; .28-.30 PARTIAL (~100 lines, T3 own sizes .28 ~40, .29 ~15, .30 ~45)'],
  sal='CULL',fix=('CUT','Hold .28-.30 only together with the Venice cluster (B33.39-.42, B40.17, B40.29).',-100,False),carrier=['B32.28','B32.29','B32.30'],grade='FULL')

R('B32.20 conclave/quorum_share/matter.undetermined: T3 LOWER to generic election row rejected (symbols named in p31, p38c, p43; A-14)','HOLDS','OPEN',v12('34'),
  [v12('34')+':479-491 (B32.20; A-14 ruling :479)','cmd: grep conclave|quorum_share|matter.undetermined over workplans -> p31 (3), p38c (3), p43 (1) (F4 count)'],
  ['t3.md:B32.20 LOWER','f4.md:D-14,D-29'],verified_by=['F4:NO EDIT'],grade='PARTIAL',fix=H(),carrier=['B32.20'])

R('B33 23-row HOLD set: position level CONFIRMED-REJECT where a reader is named (B40.29/.13/.24/.04/.02/.03, B98.68); cluster level PARTIAL','HOLDS','OPEN',v12('38'),
  [v12('43')+':374-391 (B40.29 DEPENDS ON B33.39-.42),:453-478 (B40.13 reads B33.50),:269-271 (B40.04 roga reads upkeep_owed/bills_due)',v12('44_cont2')+':94-107 (B98.68 flips B33.28/.34/.38)','v3.md:(4)'],
  ['t4.md:B33 HOLD-DEFER (23) + CUT .24/.32','f4.md:D-14 REJECT','k5.md:B33 23-row CONFIRMED','v3.md:(4)','s4.md:29 UNANCHORED rows','ks_b.md:B33.09/.43 -> UNANCHORED; B33.03/.35/.49 -> SALIENT-dormant weak (R-04.a requisition)'],
  verified_by=['K5:CONFIRMED','V3:CONFIRMED-REJECT at position level','KS-B:B33.34 stale reason (B98.68 unblocks the dials); B33.42 evidence false (32 of 52 exchange refusals have stock above zero, AP:303,:329)'],
  sal='RETAIN',fix=H('Dropping the whole set is consistent only if B40.13/.24/.29, B40.04 bills gates, B40.02 bonds/sanctions lines and B98.68 are dropped too: a scope decision, no ruling or conjunct blocks it (V3).'),
  carrier=['B33.02','B33.03','B33.20','B33.25','B33.28','B33.34','B33.35','B33.38','B33.50'],
  notes='Plan: REQUIREMENT "none ... No conjunct moved"; 51 of 52 ADVANCES "none of the nine"; the rows serve rulings/cases, not conjuncts (p3a2).')

R('B33 cluster {B33.28, B33.38} + B98.68 settings (85-87) has only the B98.68 flip as reader; leaf rows B33.14, .27, .49 and B33.20 + B40.24 have none','DEAD','OPEN',v12('38_cont'),
  [v12('44_cont2')+':94-107 (B98.68 STOPS IF pardon/bond/debt_suit "its reading is B99\'s")','cmd: grep border_hops -> 0 in code and plan (V3)',v12('43_cont')+':83 (B40.24 reads B33.20 prescription_seasons)','v3.md:(4)'],
  ['v3.md:(4) cluster level','t4.md:B33.14,.27,.49,.20'],verified_by=['V3:PARTIAL (~40-60 lines pair; leaves ~20+~20+~15+~25)','KS-B:B33.14 cites A-22 (weak ruling)'],
  sal='CULL',ners=['E'],fix=('CUT','Hold the {B33.28,B33.38,B98.68} pair and the four leaves with a named trigger; B33.34 stays (B40.29 falsifier arm and B33.45 read obligation_level).',-120,False),
  carrier=['B33.28','B33.38','B33.14','B33.27','B33.49','B33.20','B40.24','B98.68'],grade='FULL')

R('B40.29 DEPENDS ON lists B33.41 and B33.42 but its scenario text (building seat, list seat, council rows, bonds) uses neither the secret bench nor the staple','STALE','OPEN',v12('43'),
  [v12('43')+':374-391 (B40.29 DEPENDS ON "B33.39, .40, .41, .42"; scenario text :378)','v3.md:(4)'],['v3.md:(4)','v3.md:plan defects incidentally'],verified_by=['V3:FULL read'],
  fix=CL('strike B33.41/.42 from B40.29 DEPENDS ON (B33.39/.40 are real)',1),carrier=['B40.29','B33.41','B33.42'])

R('B36.13-.15 (overlaps, story count, switches): readers are B38 gate (storybar --overlaps), B38.71, B40 (--pin-rolls); `--seat` leaf has none','HOLDS','OPEN',v12('39'),
  [v12('40')+':44-56 (B38 BATCH GATE runs storybar --arms basis_off on --overlaps --executed-only),:46',v12('43')+':47,:132,:175 (B40 imports --pin-rolls)','v3.md:(5)'],
  ['t4.md:B36.13-.15 HOLD','f4.md:D-14 REJECT','k5.md:B36.13-.15 CONFIRMED','v3.md:(5)','ks_b.md:B36.14,.15 UNANCHORED -> MAINTENANCE via A-80/A-81'],
  verified_by=['K5:CONFIRMED','V3:CONFIRMED-REJECT; `--seat PID` leaf PARTIAL (~15-25 lines)','KS-B:B36.14/.15 MAINT (A-80 entrenched arm; B38.71 built on --pin-rolls)'],
  sal='RETAIN',fix=H('Only the `--seat` flag and its test (B36.15 edit 4; consumer: held port S-73) are reader-less: defer with the port.'),carrier=['B36.13','B36.14','B36.15'])

R('B22.02/.04/.05 recuperation cluster: structure and last_field have readers (B22.14/.18/.22, B98.54); the keyed-draw bodies read nothing and nothing can turn recuperation on','DEAD','OPEN',v12('33'),
  [v12('33')+':147-254 (B22.02-.05),:467,:482,:545-564 (readers of absent/army_strength)','A-78 (DECISIONS_ANSWERED.md:103: rate and window not stated, not assumed)',v12('44_cont')+':308-325 (B98.53 BLOCKED, no owner)','v3.md:(6)'],
  ['t2.md:B22.02,.04,.05 HOLD-DEFER','f4.md:D-14 REJECT; D-28','k5.md:B22.02/.04/.05 CONFIRMED','v3.md:(6) PARTIAL'],
  verified_by=['K5:CONFIRMED (F4 reader claims)','V3:PARTIAL: reject for structure/last_field/army_strength; OVERTURN-DEFER candidate (moderate confidence) for B22.04 step 1 (a)/(b) draw bodies and B22.05 steps 1-2 (~130-190 lines + 200-seed tests)','KS-A:B22.02-.05 MAINT (A-69/A-78) confirmed'],
  premise=['A3.MB-2'],ners=['E'],sal='CULL',nj=False,
  fix=('CUT','Hold the dark draw bodies (injured_share/fled_share draws, per-season graded return draws, window strike, desertion Observation); keep keys, ops, last_field write, army_strength as assigned. Scope call on implementing Jordan A-69/A-78 (§0.2: arm cannot execute in this plan).',-160,False),carrier=['B22.04','B22.05'],grade='FULL',
  notes='s2: ~200+ dark lines, B22.02/.04/.05 have no scheduled consumer (B98.53 BLOCKED content). Estimates from comparable owners.')

R('B22.17 training_endowment (~60-70 lines, authored [ASSUMPTION] table): no dial setter, no B98 row; plan lines p33c:234 and p2c2:39 name it','HOLDS','OPEN',v12('33'),
  [v12('33_cont')+':234 (F4: named)',v12('2_cont2')+':39','s2.md:B22.17 UNANCHORED'],
  ['t2.md:B22.17 HOLD-DEFER','f4.md:D-14 REJECT','s2.md','ks_a.md:B22.17 UNANCHORED CONFIRMED'],verified_by=['F4:REJECT (named by two plan lines)','KS-A:UNANCHORED'],
  grade='PARTIAL',sal='CULL',fix=H('F4 rejected on plan-line naming; s2/KS-A find no ruling, no B98 row, no setter. Entry candidate rather than held.'),carrier=['B22.17'])

R('B38.71 cascade census: fork_lift, CASCADES, --cascade, C7 and the L15 reading have no reader; the entrenched arm and C8 do (A-80 asserted, STOPS the close)','DEAD','NARROWED',v12('41'),
  [v12('40')+':44-56 (BATCH GATE asserts C9 and C8; C7, C10-C13 "read at its item and quoted")',v12('41')+':437 (C8 STOPS the close, KS-B),:428 (entrenched arm uses --pin-rolls)','DECISIONS_ANSWERED.md:107 (A-80 entrenched-world arm),:109 (A-81)','cmd: grep fork_lift|CASCADES|--cascade over B39-B44/B98/B99/WP13 -> 0 (V3)'],
  ['t5.md:B38.71 LOWER to C9','f4.md:D-14 (lowering rejected: A-80 closed J-row)','k5.md:B38.71 CONFIRMED conclusion, F4 basis weaker','v3.md:(7) PARTIAL','ks_b.md:B38.71 -> MAINT (A-80); "~150-250 lines against one zero" WRONG','s5.md:E-ratio'],
  verified_by=['K5:conclusion confirmed; real reader is C8 STOPS the close, not a closed J-row','V3:PARTIAL (T5 overreaches by dropping A-80 C8); overturn-defer fork_lift/CASCADES/--cascade/C7/L15 ~100-170 lines','KS-B:entrenched arm and C8 are demanded by A-80'],
  sal='CULL',fix=('CUT','Defer fork_lift, CASCADES, --cascade, clause C7 and the L15 reading; keep entrenched arm, E-13, E-08, C8/C9 asserts. E-01..E-06/E-10/E-12 and C10-C13 are quoted-only instruments of rulings: owner decides. UNVERIFIED: effect on B38.99 step 2 text.',-135,False),carrier=['B38.71'],grade='FULL')

R('B39.15 builds a second card owner (world_cards.yaml, data/world_cards.py, tension family) beside data/tensions.py "THE TENSIONS DECK\'S ONE LOADER"; no step migrates or retires it','MISOWNED','OPEN',v12('42'),
  [v12('42')+':521,:525-527 (reopened by KS-B: re-aim CL-EVENTS commits (3)-(4), draw {tension: 1}, new loader)','engine/season/data/tensions.py:1-3 (reopened: "THE TENSIONS DECK\'S ONE LOADER (B12b.45, CL-EVENTS commit (3))")',v13(4)+':B44.07 (move draw_tension to data/tensions.py)',v12('44_cont')+':61-64 (B98.28 flips the tension deck)'],
  ['s5.md:F8','ks_b.md:5(d) upheld','s6.md:gap premise P3 note','ks_c.md:§1 P3'],verified_by=['KS-B:upheld as a plan omission (pools ship empty, so dormant at landing)','KS-C:omits B39.15 re-aim'],
  premise=['A1.P3'],ners=['S'],layer='2; CLAUDE.md §8 (every rule lives once)',sal='CULL',
  fix=('REUSE','B39.15 adds its tension family to the existing tensions.yaml/data/tensions.py (or states the migration) instead of a second loader.',-60,False),carrier=['B39.15','B44.07','B98.28'],grade='FULL')

R('B39.15 variety.py + test_variety_of_one_world_twice have no reader except B98.82, which STOPS by its own text (pools hold no Tensions/set-piece rows)','DEAD','OPEN',v12('42'),
  [v12('42')+':520-540 (B39.15),:525',v12('44_cont2')+':221-250 (B98.82 STOPS IF; B98.81 BLOCKED A-114)','v3.md:(7)'],
  ['t5.md:B39.15 HOLD-DEFER','f4.md:D-14','v3.md:(7) PARTIAL','s5.md:MAINTENANCE reach N'],verified_by=['V3:PARTIAL (keep schema/loader/cards flag; defer variety.py leaf ~40-80 lines; T5 ~200-300 overstated)'],
  sal='CULL',fix=('CUT','Defer harness/variety.py and its test; keep schema, loader and the cards flag B39.17 case rows and the redraw bar need.',-60,False),carrier=['B39.15','B98.82'],grade='FULL',
  notes='UNVERIFIED: whether reachable_deeds >= 1 can be met in a generated realm without case cards.')

R('B39.10 (prologue, cache, history page) and B39.17 (c)(d) `generated_case`: CONFIRMED-REJECT; readers are B98.81/.83; T5 "B98.83 has a realm-seed fallback" is false','HOLDS','OPEN',v12('42'),
  [v12('44_cont2')+':221-250 (B98.81, B98.83 INSTRUCTION: generated_case seeds 0-19 prologue=2 from cache; rule needs (a) and (b))',v12('42')+':520-540,:544'],
  ['t5.md:B39.10,.17','f4.md:D-14 HOLD','k5.md:B39.10/.15/.17 CONFIRMED','v3.md:(7)'],verified_by=['K5:CONFIRMED','V3:CONFIRMED-REJECT'],fix=H(),carrier=['B39.10','B39.17'],sal='RETAIN',
  notes='B98.81 BLOCKED (A-114 target twenty seasons; ship-on is Jordan P10); B98.82 STOPS by construction.')

R('B40.02 new harness/institution.py (second season-loop runner + CLI + three arm options) beside governance_spine.digest/play; folds are real, runner is not','MISOWNED','OPEN',v12('43'),
  [v12('43')+':114-185 (B40.01/.02)','engine/season/harness/governance_spine.py:458-497 (digest 40 lines),:519-529 (standing_lines),:641- (play),:908-931 (main)',V13+':556 (reopened: B40 .02 entry candidate)'],
  ['t5.md:B40.02 LOWER','p3a2.md:B40.02 (c)','f4.md:D-14 entry candidate','v3.md:(8) PARTIAL','s5.md:B40.02 UNANCHORED as a NEW module','ks_b.md:B40.02 UNANCHORED-weak'],
  verified_by=['V3:PARTIAL (keep fold readers; overturn second runner/CLI ~60-120 lines; plan rejected a standing funnel instrument at v13 §3.2 -> KS-B: that clause rejects a per-verb funnel, not an institution report)'],
  layer='2; CLAUDE.md §0 (build bottom-up, reuse primitives)',sal='EDIT',ners=['E'],
  fix=('REUSE','Put folds as pure readers beside digest/standing_lines, hook into _run per-season out, main gains --bands/--hold/--control; no parallel institution.py entry.',-90,True),carrier=['B40.02'],grade='FULL')

R('B12c.16 (price_of) and B12c.25 (craft verb): deferral rejected because B24a.02 design names both as landed; B12c.25 UNANCHORED, B12c.16 SALIENT reach NO','HOLDS','OPEN',v12('28'),
  [v12('28_cont')+':353 (B24a.02 step (2) cites .16/.25 as landed; F4 [V prior])',v12('28')+':430-445 (B12c.16),'+v12('28_cont')+':96-114 (B12c.25 ships withheld, ADVANCES none)',v12('44_cont')+':125-134 (B98.34, B98.35 conditional)'],
  ['t1.md:B12c.16,.25 HOLD-DEFER','f4.md:D-14 REJECT','s1.md:B12c.16/.25','ks_a.md:B12c.25 CONFIRMED UNANCHORED; B12c.16 CHANGED to SALIENT reach NO'],
  verified_by=['F4:REJECT (reader B24a.02)','KS-A:.16 SALIENT (ADVANCES R-04.c6, G3 IMPROVE; GATE expects the hash to move p28:438), .25 UNANCHORED (R-04.c6 measures found/build/work only)'],
  grade='PARTIAL',sal='CULL',fix=H('B24a.02 is itself DESIGN-FIRST with a doc gate; the reader is a design file (KS-A: CLAUDE §0 "creates work" test is about audit records, not plan DESIGN-FIRST rows, D-18).'),carrier=['B12c.16','B12c.25','B24a.02'],
  notes='B12c.25 adds a verb row: R-05 denominator n=len(VERB_TABLE) rises; a withheld row reads never-attempted to R-05.a until flipped (T1).')

R('Entry candidates (V13 §2.4) with an observed lower rung but unverified yield: B12c.04 step 4, .15; B20.15-.17, .19; B24a.06, .07; B27.26, .28; B35.16, .20, .25; B28.32','DEAD','OPEN',V13,
  [V13+':556-564 (§2.4 entry candidates; reopened)',v12('30')+':386-461 (B20.15-.19; B98.44 "window_responses stays empty ... BLOCKED")',v12('36')+'(B35.16/.20/.25 ship () / gain 0 / legibility 1.0; B98 BLOCKED no target)',v12('35')+'(B28.32 STOPS IF Layer-1 Lens B and IF covenant executed 0)'],
  ['t1.md:B20.15-.19,B24a.06/.07','t2.md:B27.26,.28','t3.md:B35.16/.20/.25,B28.32','f4.md:D-14 entry candidates','s1..s3.md UNANCHORED lists','ks_a.md:B20.15/.16/.17,B24a.06,.07,B35.20,.24,B28.32,.33 UNANCHORED CONFIRMED'],
  verified_by=['F4:entry candidates, test at open by two greps','KS-A:UNANCHORED confirmed (B35.20 cites R-14 which does not exist in requirements.yaml p36c:208)'],
  grade='PARTIAL',sal='CULL',nv=True,fix=('CUT','Producer tests each at open (V13-1 at entry); hold where grep (ii) names no reader.',-300,False),
  carrier=['B20.15','B20.16','B20.17','B20.19','B24a.06','B24a.07','B35.16','B35.20','B35.25','B28.32'],notes='Line counts ungrounded (T1-T3 analogy: B20.15-.19 ~125-200; B35 knobs ~100-130; B28.32 ~40).')

R('Rejected lowerings with a named reader: B20.05/.06 (B20.11 reads FieldOutcome.report), B20.12 (CLI is read), B24a.08 (own overlap rule), B28.28 (text-only), B27.12/.13 (B39.17 reads verdict ladder), B37.15 (D-41 ruled B)','HOLDS','OPEN',V13,
  [v12('30')+':76-101,:331,:348,:503 (B20.05/.06/.11/.12/.21)',v12('28_cont')+':441 (B24a.08 overlap rule); engine/season/verb_table.yaml:219 (comply exists)',v12('42')+':528 (B39.17 depends on Batch B27 verdict ladder)',V13+':285; '+v12('32')+':352 (D-41 B ruled)'],
  ['t1.md:B20.05/.06,.12,B24a.08','t2.md:B27.12/.13,B37.15','t3.md:B28.28','f4.md:D-14,D-29','ks_a.md:B27.13 -> MAINT A-39, B27.14 -> MAINT ED-SC-0038, B37.15 "D-41 is a ladder closure not a Jordan ruling"'],
  verified_by=['F4:NO EDIT REQUIRED (readers named)','KS-A:B20.07 SOFTEN (R-29 audit row)'],grade='PARTIAL',fix=H(),
  carrier=['B20.05','B20.06','B20.12','B24a.08','B28.28','B27.12','B27.13','B37.15'],sal='RETAIN',
  notes='B37.15 (~130 lines, consumer B98.51 conditional on B98.50): s2 E-ratio concern; F4 kept it on D-41.')

R('B31 LOWER set and B23 LOWER set (merge flips into parents, fold test-only positions): .05+.17, .09, .13, .17-.19; B23.05 steps 2-3, .07, .08; B31.11/.12/.15 HOLD-DEFER','DEAD','OPEN',v12('39_cont'),
  [v12('39_cont')+':161-162 (B31.05 no ruling),:346 (B31.17),:298 (B31.13)',v12('37')+'(B23.05 steps 2-3, .07 entry_draw flip, .08 docstring)','x_aperture_4_0.txt:290 (fought fields 0)'],
  ['t4.md:B31,B23 LOWER/HOLD','f4.md:D-14 entry candidates (B23.05 steps 2-3,.07,.08; B31.05,.09,.11-.13,.15,.17-.19)','s4.md:B31 UNANCHORED 5; B31 SALIENT 0','ks_b.md:B31.05/.17 -> UNANCHORED (no ruling)'],
  verified_by=['F4:entry candidates','KS-B:B31.05, B31.17 MAINT-weak WRONG -> UNANCHORED'],
  grade='PARTIAL',sal='CULL',nv=True,fix=('CUT','Entry test at open; flips become B98 table rows; B31.09 test folds into B31.07.',-80,False),carrier=['B31.05','B31.09','B31.11','B31.12','B31.15','B31.17','B31.18','B31.19','B23.05','B23.07','B23.08'],
  notes='T4: ~55 lines (B31.11 ~23, .12 ~6, .15 ~25) plus ~30-50 (B23.05 steps 2-3). 89 of 122 s4 positions reach NO while fields 0.')
