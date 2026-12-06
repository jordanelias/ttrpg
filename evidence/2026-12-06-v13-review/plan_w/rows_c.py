from lib import *
S='SUPERSEDED'
CL=lambda t,n=None:('CLOSE',t,n,True)

R('`succeed` has no response-side carrier: B43.04 candidate list omits it; the heir does not hold the vacancy-granting seat','GAP','OPEN',v13(3),
  [v13(3)+':60 (reopened: list establish, confer, revoke, requisition, dispatch, convene, comply, evade/defy; no succeed)','engine/season/queries/world_q.py:4672-4676,:4692-4695 (vacancies only for persons whose seat grants confer; KS-C)','architecture/meta/04_CODE_ARCHITECTURE.md:656,:1027 (decision/ does not import world_q; AX-2)','p1_A5.md:H-289 (succeed formed 3/5/5 offers, 0 executed in 9 heir-seasons)'],
  ['s6.md:gap 1','ks_c.md:gap 1 (gap upheld, fix rejected)','p3a3.md:F1 (SOFTENED by F3)','f3.md:P3a3 F1','k5.md:K1-3'],
  verified_by=['KS-C:gap upheld; S6 fix (read world_q.vacancies from choose.py) REJECTED: breaks Layer 1 AX-2 and returns nothing for an heir','F3:F1 softened (formation built, residue confer negative cells)'],
  premise=['A1.P2','R-04.c2','K1-1'],ners=['R'],layer='2; 04 §A.2 decision/ (AX-2: reads PersonInterior/View/Question only)',
  fix=('CLOSE','Add succeed to B43.04 reading and after-reading; in the (d) reader test person-side whether the subject is a seat his own ledger names vacant (person_q.vacant_named, world_q.py:4673,:4698) matched on row shape, not verb name (choose.py:451). No new term or query (KS-C).',15,False),
  carrier=['B43.04'],sal='IMPROVE',notes='Also CHOOSER/GOVERN category. v13.md:613 states the non-carry for natural-death seats.')

R('Four B98 occasion flips gate on formation (the link Part 1 measured HOLDING): B98.28, B98.14, B98.50, B98.61','PLAN-DEFECT','OPEN',v12('44'),
  [v12('44_cont')+':61,:277,:280 (B98.28 formed on goal object; B98.50 counts fight formed but its own band says attempt per seed-season :278)',v12('44')+':410 (B98.14 score-top share)',v12('44_cont2')+':9 (B98.61 march formed on a non-war occasion)','engine/season/harness/aperture.py:1015-1053 (per-verb att/ex columns only)'],
  ['s6.md:gap 2','ks_c.md:gap 2 (upheld .28/.14; sharpened .50; softened .61)','s5.md:F4'],
  verified_by=['KS-C:upheld for B98.28 and B98.14; B98.50 contradicts its own source band; B98.61 softened (occasion dial, formation is right for it); S6 fix softened to control-arm vs flipped-arm att difference'],
  premise=['A1.P3','A5.LP-A'],ners=['R'],
  fix=CL('read att/ex difference between control arm and flipped arm (B98 control-arm rule already runs) in the rules of B98.28 and B98.14; fix B98.50 band wording. Edits the items quoted-not-asserted (V2) lines; V2 binds tests only.',6),carrier=['B98.28','B98.14','B98.50','B98.61'],sal='EDIT')

R('B47.07 classifies formed-never-attempted verbs but routes an edit only for governance and travel; restore/work/found/sabotage/arrest/fight/forgive have no choice carrier','GAP','OPEN',v13(1),
  [v13(1)+':149 (B47.07 GATE sentence: classes are inputs; declare/march/retain content)',V13+':275,:613','x_aperture_4_0.txt:95-160 (restore/work/found/sabotage formed 1-20 att 0; arrest formed 2 att 0)'],
  ['s6.md:gap 3','ks_c.md:gap 3 sharpened','s2.md:SALIENT-reach-NO pattern','s3.md:head','k5.md:K1-1'],
  verified_by=['KS-C:routing gap upheld; sharpened: B12c IS-A-08 gate does observe the upkeep verbs (not silent)','K5:K1-1 travel plausible, governance likely STOP, war unmeasured'],
  premise=['K1-1','R-05.b','R-04.c6'],ners=['R'],
  fix=CL('name these verbs in V13 §3.2 non-carry and M3 risk line; if a carrier is wanted, reuse the single (d)/B44.05 slot reader (stakes the tree already holds: fabric_known, works_unmade) via question referents (AX-2)',3),carrier=['B47.07','B43.04','B44.05','B12c'],sal='IMPROVE',
  notes='Batch-wide pattern: B22/B25/B26/B27/B32/B28 build the PERFORMABLE half; chooser half owned by B47.07/B44.04/B44.05/B43.04 which they do not contain (s2, s3).')

R('Teller-weighting apparatus (B25.20 tie term, B38.22, B98.16 row 17, B98.47, B98.72) grows on 20 of 9,108 hearsay claims the plan says it does not feed','PLAN-DEFECT','OPEN',v12('30_cont'),
  ['engine/season/queries/person_q.py:3214-3218 (teller_weight returns 1.0 on empty chain)',v12('30_cont')+':443 (B25.20 new tied term)',v12('40_cont')+':124 (B38.22 new code, per KS-C)',V13+':613 (named-teller path has no carrier)','p1_A2.md (A2.S3 IMPROVE `tell`, else CULL; 20 of 9,108 told_by name a teller, retell 0)'],
  ['s5.md:F3','s6.md:gap 7 + §5','ks_c.md:gap 7 (premise upheld; details softened)','ks_a.md:B25.20 UNANCHORED','p3a3.md:F13 (H-272)'],
  verified_by=['KS-C:premise upheld; B38.22 also new code so B25.20 is not "the only new code"; B25.20 cite should be person_q.py:3214 not options.py; holding B25.20 means holding B98.47','KS-A:B25.20 MAINTENANCE -> UNANCHORED'],
  premise=['A2.S3','K1-6'],ners=['E'],sal='CULL',
  fix=('CUT','Mark B25.20 (and B98.47) HELD with trigger "tell forms and retells" (V13-1 rung 1); avoids the only new code of the five.',40,False),carrier=['B25.20','B38.22','B98.16','B98.47','B98.72'],
  notes='S6 "false-N-line risk": no K1 kill for the teller cull. Only B44.01 and B98.17 touch tell formation.')

R('B31.13 premise "field_provisioning ships off (H-241), line changes nothing" is false for the shipped realm; undeclared MOVER stated EQUAL','STALE','OPEN',v12('39_cont'),
  [v12('39_cont')+':298 (reopened: "`field_provisioning` ships off (`H-241`), so the line changes nothing at landing")','engine/season/data/fixtures.py:2090-2096 (reopened: REALM_SWEEP = ("field_provisioning", True); build_realm reads it)','engine/season/seam/wrappers/mass_battle.py:394-397 (docstring says off)'],
  ['s6.md:gap 8','s4.md:§6.6','t4.md:B31.13 LOWER','ks_c.md:gap 8 upheld (softened: hash-equal while no field fought)','ks_b.md:B31.13 confirmed','p3a2.md:X8'],
  grade='RAN',verified_by=['KS-C:upheld; softened mover claim','KS-B:stale premise holds (fixtures.py:2094)'],premise=['K1-5','A3.MB-1s'],ners=['R'],
  fix=CL('relabel B31.13 premise and HASH line; order after B22.33 readings; optionally drop field_provisioning from REALM_SWEEP or add stores per side (data)',3),carrier=['B31.13','B22.33'],
  notes='B22.03 already takes the stale `_fed` docstring (V13 §2.4 per s1). Docstring at mass_battle.py:394-397 also stale (p3a2 X8).')

R('Grudge polarity (H-337): carrier disputed -- S6/KS-C find 0 plan hits; P3a3 lists B98.16 stance_polarity as its carrier','CONFLICT','OPEN',v12('44'),
  ['engine/season/verb_table.yaml:52-53,:562,:1750 (regard_sign -1 on 2 rows; loader gives -1 to rows done against subject: verbs.py:1004-1006)',v12('44')+':291 (CHAR lane content)'],
  ['s6.md:gap 9','ks_c.md:gap 9','p3a3.md:§3 (H-337 -> B98.16)','s5.md:B98.16 P/N "not H-337 polarity"'],
  conflicts=[{'source':'p3a3.md:§3','claim':'H-337 -> B98.16 (stance_polarity) is a verified carrier','evidence':'p3a3 section 3 intersection of gap ids with Part 1'},
             {'source':'s6.md:gap 9 / ks_c.md:gap 9','claim':'0 plan hits for H-337; A grudge lowers 12 of 13 hostile rows; B37.13/B98.50 and B98.61 inherit the inversion','evidence':'ks_c.md: upheld; fix softened (loader already gives -1; check loaded sign first; values are CHAR lane/Jordan p40:291)'},
             {'source':'s5.md','claim':'B98.16 reach P/N: not H-337 polarity','evidence':'s5.md tally row'}],
  grade='PARTIAL',premise=['A2.S4a','NERS:S'],sal='EDIT',fix=('DATA','regard_sign: -1 cells on hostile rows (forge, conceal, sabotage, raze, seize, lie), [ASSUMPTION; Jordan to correct]; check each rows loaded sign first.',12,False),carrier=['B98.16'],
  notes='Not adjudicated.')

R('Formation churn: argue to an absent hearer refused 536/665 (H-270) and oblige re-formed while in force (101 duty.already); carrier split','PLAN-DEFECT','NARROWED',v12('33'),
  [v12('33')+':362-370 (B22.09 refusal on `with` teaches the actor)',v12('44_cont2')+':306-307 (B98.89 telling_hearers -> seen_since_move; two-hop gate)','engine/season/data/verbs.py:309; engine/season/decision/options.py:1752; queries/person_q.py:2728-2734'],
  ['s6.md:gap 10','ks_c.md:gap 10 (argue half OVERTURNED; oblige upheld)','p3a2.md:X8/F13','p3a3.md:F13'],
  verified_by=['KS-C:argue half OVERTURNED (B22.09 + B98.89; S6 grepped the hole id not the mechanism); oblige upheld: 0 plan hits for duty.already'],
  premise=['A2.S1a','A5.G6'],ners=['R'],
  fix=('DATA','argue: flip telling_hearers on its own reading separate from B98.89 two-hop condition; oblige: person-side decline on his own live oblige (conformant, unlike a truth-based decline).',6,False),carrier=['B22.09','B98.89'],
  notes='53% of attempts refused per S6; oblige half has no carrier.')

R('H-263 and H-350 hole-register text stale (K1 KEPT small) but absent from B47.01 stale-row list; 0 workplan hits','STALE','OPEN',v13(1),
  ['cmd: grep -n "H-263\\|H-350" workplans/*.md -> 0 hits (reopened)',v13(1)+':42-51 (B47.01 eight rows)','engine/season/hole_register.yaml (H-263 "loser got person.died in 200 of 200"; H-350 "all 83 persons resolve to arming/light")'],
  ['p3a2.md:X8','p3a3.md:F12','f3.md:K1 table','f4.md:O-4 (apply only if author confirms)','k5.md:(ii) "F12 not applied"','s6.md:runner-ups'],
  grade='RAN',verified_by=['KS-C:upheld (H-263/H-350 text)','K5:listed as premise with no carrier, unlisted'],
  fix=CL('add H-263, H-350 (and mass_battle.py:394-397 docstring) to B47.01 table; ten strings, one file',0),carrier=[],
  notes='F4 left it conditional on opening each row; nobody opened them.')

R('Graded-walls leftover: terrain.py:190 WALLS row for any fort_level > 0 vs field_walls_dr; K1 narrowed, no plan item','GAP','OPEN',v12('33'),
  ['modules/mass_battle/terrain.py:128,:190 (terrain_row_for_territory returns WALLS for fort_level>0; H-308)','p1_A4.md:66'],
  ['p3a3.md:F14','s2.md:cross-cutting 4','ks_c.md:runner-ups confirmed'],grade='PARTIAL',verified_by=['KS-C:CONFIRMED no owner','K1:KILLED graded-walls cut, leftover NARROWED'],
  premise=['A4.walls'],fix=CL('optional 2-line edit when B19/B22 next touch MB files (not worth a position, p3a3)',2),carrier=[],
  notes='s2 B22.11 named as the nearest; no position touches terrain.py:190.')

R('Duel -> regard and dispute closure (H-338/H-577) and yield told: carried by B42.01 (yield told) and B28.07 (challenge consumed on accept)','HOLDS','OPEN',v13(2),
  [v13(2)+':B42.01 (H-576,H-577)',v12('35')+':286-292 (B28.07 spent stage)'],
  ['f3.md:K1 table conclusion 4','f4.md:K1 table','k5.md:K1-4 "carried"','ks_c.md:PC-3'],verified_by=['K5:carried','KS-C:PC-3 challenge accepted twice confirmed carried B28.07; yield told B42.01,B98.10, omits B38.67, B23.18'],
  premise=['K1-4','A3.PC-3'],carrier=['B42.01','B28.07','B38.67','B23.18'],fix=('NONE','',None,True))

R('K1 conclusions 1-6 carriers after amendment: response side per verb class; regard-or-draw B98 after B44w; vacancies B37.10 reading; downward writes B22.33/B28/B42; levy reading; no-player half read at B99','HOLDS','OPEN',V13,
  [V13+':611-613','f4.md:(E) table'],['f3.md:K1 table','f4.md:D-31 table','k5.md:(ii) traceability','s6.md:§3','ks_c.md:§3 K1 conclusions'],
  verified_by=['K5:K1-4 carried; K1-5 reading only; K1-1 travel plausible, governance likely STOP, war unmeasured','KS-C:#2 confirmed; #3 refill observed (p32:34) but conditional; #6 SOFTENED (B38.13 rows 4,6; B98.06 gate 4; B98.77 C7 observe chains conditionally)'],
  premise=['K1-1','K1-2','K1-3','K1-4','K1-5','K1-6'],carrier=['B43.04','B44.05','B98.07','B37.10','B22.33','B99'],
  fix=('NONE','',None,True),notes='Still uncarried: succeed/restore/work (no edit carrier by design C3-L10), the draw-share of tops, refill if B43.04 ends (d), four-season drift before B99.')

R('P2 legitimacy (lawful heir over usurper), `revoke`, and G9 court-never-resumes premises missing from S6 premise index; carriers do not reach choice','GAP','OPEN',v13(3),
  ['ks_c.md:§1 A1 P2 link 7; A5 G9','s3.md:24,31; s5.md:228,270','engine/season/hole_register.yaml:4591 (revoke undriven)'],
  ['ks_c.md:§1,§7 verdict 5','s6.md:§1'],grade='PARTIAL',verified_by=['KS-C:omissions found'],premise=['A1.P2','A5.G9'],ners=['R'],
  fix=('NONE','Carriers: legitimacy B32.07,B98.60,B44.R1,B32.14,B27.19; G9 court B25.03,B27.01/.18/.28,B32.22-.24,B28.31/.36. None reaches the choice (s5: B98.60 presumption_gain; no score reads legitimacy).',None,False),carrier=['B32.07','B98.60','B25.03','B27.18'],
  notes='KS-C: about 40 carrier mappings and 3 premises missing; completeness not verdicts.')

R('S6 cull table: tension deck, aim/fit/risk, strife strands, Overwhelming row, housing/exposure, season_terms are consistent with K1 and the plan','HOLDS','OPEN',V13,
  ['s6.md:§5 CULL table','p1_A1..A5.md CULL tags','k1.md KILLED/NARROWED'],['s6.md:§5','ks_c.md:§5 (confirmed rows)'],
  verified_by=['KS-C:confirmed'],fix=('NONE','',None,True),notes='Contradictions: fieldwork indirection vs B35 (next row), conviction.py cull dropped (B25.01).')

R('Fieldwork-indirection cull dies at B35: B35.17 adds a second tenant to the seam (inquiry_modules.findings."thread.read") while find.py has one caller','MISOWNED','OPEN',v12('36_cont'),
  [v12('36_cont')+':154-163 (B35.17)','engine/season/seam (find.py one caller; s6)'],
  ['s6.md:§5','ks_c.md:§5 confirmed'],verified_by=['KS-C:CONFIRMED','K1:fieldwork indirection NARROWED (Jordan, L1)'],premise=['A2.S2'],sal='CULL',
  fix=('NONE','Drop the cull premise (the plan builds on it); no code action.',None,False),carrier=['B35.17'],grade='PARTIAL')

R('conviction.py cull dropped: B25.01 deletes the try/except around knots.py:351-381 so the import becomes load-bearing','HOLDS','NARROWED',v12('30_cont'),
  ['systems/fieldwork/sim/knots.py:351,:368,:377,:381 (try/except ImportError, p3a1)','k1.md (cull NARROWED false: knots.py:352 late-imports apply_conviction_scar)'],
  ['p3a1.md:B25.01','t2.md:B25.01 LOWER (drop new test)','s6.md:§5','ks_c.md:§5','f4.md:D-14 (B25.01 entry candidate: the new test)'],
  verified_by=['KS-C:CONFIRMED (drop the cull)'],sal='RETAIN',fix=('NONE','Keep the cut of both try/except; the new monkeypatch test observes no game state (CLAUDE.md §0.1 pt 3): entry candidate.',-15,True),carrier=['B25.01'])
