import json
W="workplans/valoria_master_workplan_"
def car(name,f,l): return f"{name} ({W}{f}.md:{l})"
B2233=car("B22.33","v12_part33_cont",251); B2234=car("B22.34","v12_part33_cont",265)
B2223=car("B22.23","v12_part33",676); B2227=car("B22.27","v12_part33_cont",127)
B2212=car("B22.12","v12_part33",399); B2229=car("B22.29","v12_part33_cont",157)
B2230=car("B22.30","v12_part33_cont",182); B2203=car("B22.03","v12_part33",165)
B2312=car("B23.12","v12_part37",264); B2318=car("B23.18","v12_part37",346); B2316=car("B23.16","v12_part37",318)
B2304=car("B23.04","v12_part37",67)
B3105=car("B31.05","v12_part39_cont",160); B3113=car("B31.13","v12_part39_cont",295)
B1971=car("B19.71","v12_part27_cont",9); B1967=car("B19.67","v12_part27_cont",82); B1968=car("B19.68","v12_part27_cont",101)
B2010=car("B20.10","v12_part30",289); B2014=car("B20.14","v12_part30",372)
B4501=car("B45.01","v13_part5",46); B9807=car("B98.07","v12_part44",314); B9814=car("B98.14","v12_part44",410)
B9839=car("B98.39","v12_part44_cont",172); B9840=car("B98.40","v12_part44_cont",184)
B3806=car("B38.06","v12_part40",275); B3807=car("B38.07","v12_part40",304)
B4707=car("B47.07","v13_part1",140); B4405=car("B44.05","v13_part4",226); B4404=car("B44.04","v13_part4",195)
B9854=car("B98.54","v12_part44_cont",315); B9891=car("B98.91","v12_part44_cont2",324)

rows=[]
def R(title,kind,sub,scale,premise,ners,grade,cites,seeds,seasons,control,sources,verified,status,owner,layer,fixform,fixtext,est,grounded,carrier,deps,sal,nj,notes=None,nv=None,conflicts=None):
    if len(title)>120: print("TITLE",len(title),title)
    if notes is not None and len(notes)>300: print("NOTES",len(notes),title[:50])
    if len(fixtext)>400: print("FIX",len(fixtext),title[:50])
    d=dict(id="",cat="WAR",title=title,kind=kind,subsystem=sub,scale=scale,premise=premise,ners=ners,
      evidence=dict(grade=grade,cites=cites,seeds=seeds,seasons=seasons,control=control),
      sources=sources,verified_by=verified,status=status,owner=owner,layer=layer,
      fix=dict(form=fixform,text=fixtext,est_lines=est,grounded=grounded),carrier=carrier,dependencies=deps,saliency=sal,needs_jordan=nj,notes=notes)
    if grade in("GREP","CLAIM"): d["needs_verification"]=True
    if nv is not None: d["needs_verification"]=nv
    if conflicts is not None: d["conflicts"]=conflicts; d["adjudicated"]=None
    rows.append(d); return d

# ---------------- WAR CHAIN (c_war) ----------------
R("Every muster-holder dislikes some rival, but none of 28 such pairs can reach a rival town: the motive is unreachable","DEFECT","governance",["slice","subsystem"],["WAR.L1","BS-7","NERS:R"],["R","S"],"RAN",
 ["c_war.md:L1 row (STATIC seed 0 tick 0: 14/14 muster-holders read >=1 rival below INDIFFERENCE, 28 pairs: Guilds 13, Altonia 7, Restoration 6, Church 2; 0 of 28 has a settlement of that rival in the holder's seat purview; landed rivals Hafenmark 10 and Varfell 10 of 38 settlements are liked by every holder)",
  "c_war.md:L1 (ACC acc.py 0 3: war_targets 0/14 at every boundary; 0 declare resolved, 0 war.declared, 0 marches, 0 fields in 3 seasons)",
  "engine/season/queries/world_q.py:4176 (def war_targets; reopened) gate opinion_of < INDIFFERENCE"],"0",3,True,
 ["c_war.md:L1,WALK step 1,BS-7"],[],"OPEN","engine/season/boot/realm.py","2; content (boot cast)","DATA",
 "Which factions start hostile to which landed neighbour is cast content (loyalty/stance in boot/realm.py): Jordan's. c_war specs no code; with BS-1+BS-2 a lost field would produce one grievance (circular until the first war).",None,False,
 ["B45.01 (cells held back; 'how often wars start is content') - "+W+"v13_part5.md:46"],["@creed","@memory"],"n/a",True,
 "c_war BS-7. WALK: a grievance on the Church head first crosses INDIFFERENCE at stance -10 (-8 not enough).")

R("No lord knows a rival's creed at build, and after 3 seasons 13 of 14 know only creeds they like","DEFECT","epistemics",["slice","subsystem"],["WAR.L2","BS-1","O6-20"],["R","S"],"RAN",
 ["c_war.md:L2 (W0/STATIC tick 0: heard rival creeds 0/14; ACC: heard >=1 rival creed 11/14 after season 1, 13/14 after seasons 2-3, all of factions they like; none of a faction they read below indifference)",
  "o6.md:S3 (s3_declare.py: war_targets () for all 13 muster-seat holders at tick 0, heard faction Propositions 0 for all 13; hand-built declare 12/12 war.declared)",
  "engine/season/queries/world_q.py:5119 (def propositions_heard; reopened), engine/season/boot/realm.py:848 (def seed_seat_news; reopened, the precedent)"],"0",3,True,
 ["c_war.md:L2,BS-1","o6.md:O6-20,S3","x3.md:WAR DECLARATION"],[],"OPEN","engine/season/boot/realm.py","2 (boot)","NEW",
 "seed_creed_news(w) beside seed_seat_news (A-32): every muster-seat holder starts knowing each rostered faction's creed; same channel, same when floor, same value-1 shape. Hash mover.",15,True,
 [],["@motive"],"n/a",False,
 "o6 says Jordan ratifies the knowledge seed (content); c_war BS-1 says precedent A-32 answers it (ladder step 4, not escalated). Sources differ on the ruling, not the fact. ED-FA-0056(i) names it; 0 workplan hits.")

R("Seeding rival-creed knowledge alone opens declare's formation but starts no war (282 candidates, best 0.443, never top)","DEFECT","chooser",["slice","subsystem"],["WAR.L2","WAR.L4","BS-1","O6-22"],["R","N"],"RAN",
 ["x3.md:WAR DECLARATION (season.py 0 1 creed, SCRATCH: 126 told claims; war_targets non-empty 13/13; declare formed 13 persons, 282 candidates v 81 shipped, best 0.443 unchanged, never top, attempted 0; hash 9045f559...; invariants 0; control = ship, hash 07563b79...6723)"],"0",1,True,
 ["x3.md:WAR DECLARATION"],[],"OPEN","engine/season/decision/choose.py","2; 04 §A.2 decision row","NONE",
 "x3 verdict SWITCH-ON-AFTER the declare term: the seed alone is EQUAL in effect on wars (0 to 0) and costs 201 more candidates a season. Sequence BS-1 after the war term (WAR-004).",None,True,
 [B4501],["@declare","@creed"],"n/a",False,"One seed, one season, scratch plant (a labelled proxy of BS-1), not the shipped build.")

R("A planted motive plus a heard creed still leaves declare unchosen: it forms 10x and ranks 1550 of 1574 (score -0.115)","DEFECT","chooser",["slice","subsystem"],["WAR.L3","WAR.L4","BS-4","O6-22","K1-1"],["R","N"],"RAN",
 ["c_war.md:L4 row (W1-plant: King given a stance -10 on the Church head and the Church creed heard; declare on the Church forms 10x, best -0.115, rank 1550/1574, top 10.0 (argue on own creed); the grievance is on the head so stance on the creed id is 0; W0 control: declare FO 81 (11 persons) best 0.443 rank 0 never; FI 0)",
  "x_aperture_4_0.txt:108 (declare elig 13 formed 13 offered 13 att 6 ex 0 ref 6; 0 war.declared in 4 seasons)",
  "engine/season/decision/choose.py:576 (score_terms: six terms, none reads force, odds, stores, prize; reopened by c_war :576-634)"],"0",1,True,
 ["c_war.md:L3,L4,BS-4","o6.md:O6-22,S4","g5.md:FORMS declare row","x_registers.md:APERTURE 4 0"],["K1:CONFIRMED (response-side break, conclusion 1)","V2:PARTIAL (K1-1: 'values nothing achieved' too strong; pursuit reads odds, no term reads what an act writes)"],"OPEN","engine/season/decision/choose.py","2; 04 §A.2 decision row (term reads the Question; World side stamps it)","NEW",
 "BS-4: one war term beside duty_term (+ ATTRIBUTED_TERMS name) reading only what questions_for stamps: (a) declare by hostility x reach x force ratio, (b) march by force ratio, (c) dispatch of an absent sworn man, (d) seize of an occupied town, (e) release by ratio/peace offer. Magnitudes are Jordan's.",40,True,
 [B4501,B9807,B9814,B4707,B2312],["CHOOSER-015","CHOOSER-004","@creed","@memory"],"IMPROVE",True,
 "Chooser half is CHOOSER-015 (march/declare tie); this row is the war-chain measurement. C3-L10 'no seventh term' overridden by Jordan's licence (CHOOSER-002 holds the conflict). Lower rungs cannot restore it: cells are verb-level.")

R("A +2 war term lifts march from 0.047 to 1.886 and it is still never top; only +20 makes march win a deliberation","DEFECT","chooser",["slice","cross"],["WAR.L4","BS-4","CHOOSER-004"],["R","S"],"RAN",
 ["x3.md:WAR AT SEASON SCALE (season.py 0 1 war+mterm2 and war+mterm2+obey+provoff: hand-declared King->Hafenmark, SCRATCH +2 on duty slot of a march in war_fields; march candidates 111 to 211, best -0.114/0.047 to 1.886, never top, attempted 0, 0 resolve_field; hashes identical 84f22b05...)",
  "x3.md:'season.py 0 1 war+mterm20 x4 arms' (+20: march top-of-list 5 times, attempted 8, executed 6, march.declared 6, field.unopposed 4, march.refused 4; 636-645 s each)"],"0",1,True,
 ["x3.md:WAR AT SEASON SCALE"],[],"OPEN","engine/season/decision/choose.py","2","NONE",
 "Evidence for sizing BS-4: a term must clear stance-led tops of 8-10 (two scales in one sum, CHOOSER-004). x3 proposes no magnitude; magnitudes are Jordan's. Scratch term, not shipped.",None,False,
 [B9807,B9814],["@declare","CHOOSER-004"],"n/a",True,"Scratch scoring edit (labelled proxy). One seed, one season per arm.")

R("A war on the landed factions meets no defender: every march is Unopposed, so no field is fought and field switches idle","DEFECT","massbattle",["slice","subsystem"],["WAR.L6","WAR.L9","O6-11a"],["R","S"],"RAN",
 ["c_war.md:L6 row (probe: King v Hafenmark -> 10 settlements, 0 defenders in any; all 4 Hafenmark members live in Valorsmark-held towns; STATIC: Hafenmark and Varfell hold 20 of 38 settlements with none of their own members present)",
  "x3.md:'war+mterm20 x4 arms' (every resolved march met no mustered defender: Unopposed; 0 resolve_field calls; all four arms hash-identical 2c11fd38...: provisioning, obedience, casualty model read by nothing; seize forms 0 after 4 arrivals)"],"0",1,True,
 ["c_war.md:L6,WALK step 4","x3.md:WAR AT SEASON SCALE"],[],"OPEN","engine/season/boot/realm.py","2; content (boot cast)","DATA",
 "Cast placement: members of the two largest landed factions live in other factions' towns, so a war on them is a walk-in. c_war lists it as EDGE; no code spec. The Unopposed branch itself is correct (O6-11a).",None,False,
 [],["@motive"],"n/a",True,"Cast content is Jordan's (c_war BS-7). Related GOVERN-048 (war_fields purview).")

R("No summons verb: the army is who stands at the marcher's town; the King's sworn lords elsewhere do not come","DEFECT","governance",["slice","subsystem"],["WAR.L7","O6-26"],["R","S"],"RAN",
 ["c_war.md:L7 row (WALK: King's army = [King, cohort_guard_off_king] sum weight 5; his 3 sworn lords elsewhere do not come; commits to the WAR: the King only)",
  "c_war.md:L7 (CALL EX: dispatch -> WITNESS -> Duke's comply -> he stands at set_s_002 and is in the King's army; W0 dispatch FO 6 best 0.24 never chosen; W1-war FO 3 best 0.24 rank 66)",
  "engine/season/queries/world_q.py:2801 (def seat_people_at; reopened); engine/season/loop/effects_governance.py:45 (def _eff_dispatch; reopened)"],"0",1,True,
 ["c_war.md:L7,CALL","o6.md:O6-21"],[],"OPEN","engine/season/decision/choose.py","2","NEW",
 "BS-4(c): the war term values dispatch of a sworn man absent from the war seat's origin during a live war. The summons itself EXECUTES (dispatch+comply); only its choice is missing.",None,True,
 [B4501],["@declare","GOVERN-009"],"n/a",False,"Refusal cost n/a: no summons is offered. dispatch never-chosen in general is GOVERN-009.")

R("The rally commit to a witnessed war forms 304 and fires 16 times but adds no man to the army or keeps the war alive","DEAD","governance",["slice"],["WAR.L7","WAR.L8"],["R","S"],"PARTIAL",
 ["c_war.md:L7 row (W1-warw, declare witnessed: commit to the WAR FORMS 304, rank 0 x66, best 0.619, FIRES 16: 15 settlement cohorts (populations of Hafenmark-held towns) and p_npc_010; none is a Valorsmark member or the King's sworn man at set_s_002)",
  "engine/season/queries/world_q.py:2801 (seat_people_at reads faction membership or oath plus presence, not the commit; reopened line)"],"0",1,True,
 ["c_war.md:L7,STEP 5"],[],"OPEN","engine/season/queries/world_q.py","2","NONE",
 "No fix specced: c_war read seat_people_at and ran no march after this season, so 'adds no man' is by reading. at_war counts seated wagers only, so cohort commits keep nothing alive.",None,False,
 [],["@declare"],"n/a",False,"Evidence PARTIAL: the firing is run, the no-effect on the army is by reading seat_people_at.")

R("An ally gets a side by covenant on the war but no targets: side_in holds, war_fields is empty (purview)","DEFECT","governance",["slice","subsystem"],["WAR.L7","O6-24"],["R","S"],"RAN",
 ["c_war.md:L7 (CALL: covenant(WAR->King) -> give refused until co-presence planted -> record.given -> side_in = Valorsmark -> commit -> war_fields () (purview does not reach); FO: covenant on the WAR forms 647, best 0.104, 0 resolved on the WAR)",
  "engine/season/queries/world_q.py:5420 (def side_in; reopened)"],"0",1,True,
 ["c_war.md:L7"],[],"OPEN","engine/season/queries/world_q.py","2","NONE",
 "Same purview filter as GOVERN-048 (war_fields). No separate fix specced by c_war.",None,False,[],["GOVERN-048"],"n/a",False,"Overlaps GOVERN-048; recorded here for the ally leg of the call to arms.")

R("At the shipped setting the King fields 0 troops: his seat rung r_valoria holds no grain","DEFECT","settlements",["slice","subsystem"],["WAR.L8","O6-01","LF-2"],["R","S"],"RAN",
 ["c_war.md:L8 row (WALK ship: troops fed (0, 6): r_valoria holds no grain so the attacker is at the crash floor; WALK off: (5, 6); off 12: (24, 6))",
  "o6.md:S1b (attacker treasuries by seat: King -> r_valoria no grain; five seats terr_T1 80; Duke Valorsmark/Varfell duchy 160, Duchess Hafenmark 560)",
  "engine/season/seam/wrappers/mass_battle.py:350 (def _seat_treasury), :393 (def _fed); reopened"],"0",1,True,
 ["c_war.md:L8,BS-3","o6.md:O6-01,S1b,S7"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","DATA",
 "(a) REALM_FIXTURES = DEFAULT_FIXTURES (one-line documented revert, fixtures.py REALM_SWEEP) restores 'the levy decides'; (b) quality fix: each side eats the stores the economy fills (origin larder, target stores), provision.py untouched, ~8 lines. (b) changes delegated LF-2: Jordan ratifies.",8,True,
 [B2233],["@levy"],"EDIT",True,"LF-2 treasury ruling is Jordan's. Carrier B22.33 (ii) is a reading only (K5).")

R("Per-side treasuries cap a field at 80 grain / 10 = 8 weights: 8 v 8 at any levy; K1's shared-treasury cause is false","ARBITRARY","settlements",["slice","subsystem"],["WAR.L8","MB.SU","MB.WB","O6-01","K1-5","LF-2"],["R","S"],"RAN",
 ["o6.md:S1 (build_realm(0), one march fold: troops (8,8) at weights 30v12, 100v12, 10v36; treasuries terr_T1 (attacker) and terr_T9 (defender), 80 grain each, ration (grain,10) -> min(weight, 80//10); control field_provisioning False: (30,12) field.won)",
  "g7.md:RUN 1 (levy.py: A1 attacker treasury x10 only -> 30 v 8 won; A2 defender x10 only -> 8 v 12 lost; A3 both x0.5 -> 4 v 4; A5 provisioning OFF -> 30 v 12 won; A6 tiny levy 5 v 6 -> 5 v 6; seed 0, 157 s; census: of 1,004 (seat, foreign-held settlement) pairs only 12 share one treasury)",
  "v2.md:K1-5 (RAN seeds 0 and 1: shipped 8v8 for three weight pairs; halved grain 4v4; 10000 per side -> troops = weights)",
  "engine/season/data/fixtures.py:960,2094 (reopened: field_provisioning False class default; REALM_SWEEP flips True for build_realm)"],"0-1",1,True,
 ["p1_A3.md:MB-1 season","k1.md:5","v2.md:K1-5","o6.md:O6-01","g7.md:SU+WB","c_war.md:L8","ks_c.md:MB-1 levy","k5.md:K1-5"],
 ["K1:CONFIRMED (cap; cause not isolated)","V2:CONFIRMED cap, A3 cause WRONG (two different treasuries)","KS-C:CONFIRMED (upheld; B22.33 (ii) a reading)","K5:CONFIRMED (carried as reading only)"],"OPEN","modules/settlements/provision.py","2; 04 §A.2 adapter row","DATA",
 "Either the documented revert REALM_FIXTURES = DEFAULT_FIXTURES (1 line) or each side eats from the stores the economy writes (WAR-010 spec (b)). provision.py's rule is right; the projection's choice of store is the defect.",1,True,
 [B2233,B3113],["@king0","ECONOMY-001"],"EDIT",True,
 "Supersession: A3's 'both sides draw on ONE treasury' and K1 #5's 'shared treasury' are false for the realm (only 12 of 1,004 pairs share one; _fed docstring ONE-TREASURY clause describes that 1% case). Per-side reading holds. LF-2 is Jordan's.")

R("One field empties both territory treasuries and the next march between them is refused 0 v 0 (one-shot budget)","DEFECT","settlements",["slice","subsystem"],["WAR.L10","MB.SU","O6-01","O6-18"],["R","S"],"RAN",
 ["o6.md:O6-01 addendum S7 (s7_twice.py: field 1 troops (8,8) -> field.drawn and the debit takes all 80 grain from both treasuries; field 2 next tick troops (0,0) -> march.refused)",
  "g7.md:RUN 2 (levy2.py: folds 1 and 2 field 0 v 0 and are refused: massbattle._refusal PARTY-GAP)",
  "c_war.md:L10 (WALK ship: defender treasury terr_T9 80 -> 20 -> 0 over two fields; attacker debited nothing; target stores identical before/after)"],"0",1,True,
 ["o6.md:O6-01 addendum,O6-18","g7.md:RUN 2,NERS #8","c_war.md:L10"],[],"OPEN","engine/season/loop/effects_combat.py","2; 04 §A.2 loop/resolve row","NONE",
 "Fixed by the treasury-source change (WAR-010/011), not at the debit (_ration_debits :905 writes the right store type, the wrong store is read). Debit lands on territory/duchy treasuries, not the settlement larders people eat from.",None,True,
 [B2233],["@levy","ECONOMY-001"],"EDIT",True,"ECONOMY-001 holds the missing refill (no treasury writer at volume).")

R("33 of 38 settlements are defended by crash-floor phantoms: their treasury holds no grain, so 1 troop a man","DEFECT","massbattle",["slice","subsystem"],["WAR.L8","O6-01"],["R"],"RAN",
 ["o6.md:S1b (defender treasury via governing_hold of 38 settlements: territory with 80 grain x4, territory with none x33, none x1; of 18 territories only 2 hold grain, 16 none; Sites sit only on settlements 80 and hearths 211, 0 on any territory/duchy/realm rung)",
  "o6.md:S6 (set_alt_1, Altonia: shipped troops (5, 0) -> defender at _MIN_TROOPS crash floor -> field.won shares 1000/1000, nobody hurt; control prov off (5,3) -> won 934/872)",
  "modules/mass_battle/massbattle.py:141 (_MIN_TROOPS = 1.0, the crash floor; reopened)"],"0",1,True,
 ["o6.md:O6-01,S1b,S6","g7.md:SU"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","DATA",
 "Same single fix as WAR-011 (stores the economy fills). A16 treats the floor as 'a floor, not a refusal': the realm consequence is the phantom garrison.",None,True,
 [B2233],["@levy"],"EDIT",True,"LF-2 is Jordan's.")

R("The ration is a whole weight's per 1,000 men: a field eats ten times its soldiers' share and empties a granary at once","DEFECT","settlements",["slice","subsystem"],["MB.SU","B17.01","LF-3"],["R","S"],"PARTIAL",
 ["g7.md:SU UNITS (bound in population weights: one weight = 10,000 people TROOPS_PER_WEIGHT; men fielded a tenth, MUSTER_FRACTION; 1,000 men eat 10 grain = 10,000 people's ration; read at the owners, consistent with the runs)",
  "modules/mass_battle/troop_types/recruitment.py:10-11 (reopened: place of weight w holds w*TROOPS_PER_WEIGHT people, at most MUSTER_FRACTION under arms)"],"0",1,False,
 ["g7.md:SU,NERS #8"],[],"OPEN","modules/settlements/provision.py","2; 04 §A.2 adapter row","CLOSE",
 "Bound and debit in troops, not weights: one expression in provision/provision_input (ration x MUSTER_FRACTION per weight, or bound under_arms_cap). g7: [INTENT UNDETERMINED for the x10 ration; LF-1..3 delegated-ruled ASSUMPTIONs].",1,False,
 [B2233],["@levy"],"EDIT",False,"Single source (g7), read not run end to end. The provision docstring ('a field eats as the people it is made of eat') predates B17.01's rescale. Not named in any row g7 found.")

R("module_contracts' settlements.provision needed_by says 'Shipped OFF' while the shipped realm runs provisioning ON","STALE","settlements",["subsystem"],["O6-14"],None,"FULL",
 ["references/module_contracts.yaml:139 (reopened: '...Shipped OFF: with the fixture False the entry returns troops = weight')",
  "engine/season/data/fixtures.py:2094-2095 (reopened: REALM_SWEEP = ('field_provisioning', True))"],None,None,False,
 ["o6.md:O6-14","k1.md:KEPT small"],["K1:KEPT small (docstring half)"],"OPEN","references/module_contracts.yaml","2 (registry prose in a code-read YAML)","CLOSE",
 "Edit the three stale sentences (module_contracts needed_by, v12 B31.13 instruction, the _fed docstring) in B22.03's commit.",3,True,
 [B2203,B3113],["HYGIENE-034","PLAN-055"],"n/a",False,"HYGIENE-034 holds the docstring half, PLAN-055 the B31.13 half; this is the registry-YAML half.")

R("Casualties lower body, never weight: a beaten army fields the same size next season and no seat or levy feels a loss","DEFECT","massbattle",["slice","subsystem","cross"],["WAR.L12","MB-2","K1-4","D-24","O6-02"],["R","S"],"RAN",
 ["o6.md:S2 (two lost fields: bodies 1000 -> 969-988 -> 936-975; weights 2 -> 2 -> 2)",
  "g7.md:OUT (WON 6v2: bodies defenders 994/998/1000, winners 978-996 of 1000; every weight, store, Site unchanged)",
  "p1_A3.md:MB-2 (build_realm(2), 6 v 2: bodies fall mean 9.3 of 1000, sum weight 42 -> 42)",
  "v2.md:D-24 (RAN d24.py/d24b.py: build_realm(0) holds 0 army Records; 4 computed seasons 0 create_record army, 0 _order_of_battle calls; every fielded side is a headcount side)",
  "engine/season/seam/wrappers/mass_battle.py:311 (weights()), :248 (fit = body/full in _order_of_battle; reopened); engine/season/loop/effects_combat.py:825 (def _casualties; reopened)"],"0-1",4,True,
 ["p1_A3.md:MB-2,XS-1","k1.md:4","v2.md:K1-4,D-24","f4.md:D-24","o6.md:O6-02,S2","g7.md:OUT,NERS #9","c_war.md:L12,BS-5","ks_c.md:MB-2","k5.md:K1-4"],
 ["K1:CONFIRMED (#4)","V2:CONFIRMED (both lines; 'Record path already scales' true of code, not of reach)","KS-C:CONFIRMED B22.33 (i); 'edit if (i) reads 0' OVERTURNED","K5:CONFIRMED (carried B22.33 (i))","K4:FAITHFUL"],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row + census row (fix at the reader, not the writer)","REUSE",
 "weights = weight x clamp(body/scale) through one helper shared with _order_of_battle's fit rule (:247-248); tend then becomes the recovery verb. A weight write from _eff_march would cross the census row. Hash mover.",5,True,
 [B2233,B2014],["PLAN-020"],"EDIT",False,
 "The B22.33 gate edits only if sides with no army Record > 0: V2 shows that is every side in the shipped realm. Jordan's docstring clause (b) 'casualties only...' was read by g7 as to be read first; o6 judges reader-side fix conformant.")

R("A decisive season field costs 0.2-3% of body and no weight: early rout, no pursuit, person split, body-only write","DEFECT","massbattle",["slice","subsystem"],["WAR.L12","MB-2","O6-15"],["R"],"RAN",
 ["g7.md:OUT link 1 CAUSE (why.py, n=6, 600 s: AS BUILT L6 shares 973/992, 11.7 ticks; one member a side 934/972, 20.5 ticks; ALL neutralised 931/929; even neutral an 8,000-a-side field routs at ~7% loss)",
  "o6.md:O6-15 (S1/S6 routs leave shares 992-999, <=1% on rout fields)"],"0",1,True,
 ["g7.md:OUT,why.py","o6.md:O6-15"],[],"OPEN","modules/mass_battle/massbattle.py","2","NONE",
 "Cause only: stand-in line is light infantry so may_pursue is false; person split (H-359) halves fight length. No fix specced; pursuit reach is WAR-044.",None,False,
 [B2014],["@casual","@pursuit"],"n/a",False,"n=6 per arm, one seed set: an instance, not a balance verdict (CLAUDE.md §7).")

R("A 'lost' field with 0 fed troops hurts nobody yet still writes the King's grudge rows against the Church","DEFECT","massbattle",["slice"],["WAR.L12","E10","O6-16"],["R","S"],"RAN",
 ["c_war.md:L12 row (WALK ship: a field with 0 v 6 troops, shares 1000/1000, still wrote the King's grudge rows)",
  "o6.md:S6 (defender crash floor, shares 1000/1000, nobody hurt on either side)",
  "engine/season/loop/effects_combat.py:796-797 (field_morale_weight / field_grudge_weight stance writes; reopened)"],"0",1,True,
 ["c_war.md:L12","o6.md:S6"],[],"OPEN","engine/season/loop/effects_combat.py","2; 04 §A.2 loop/resolve row","NONE",
 "No fix specced; follows from the treasury edit (WAR-011) since a fed field is a fought field.",None,False,[],["@levy"],"n/a",False,None)

R("The ruled morale cost of a first defeat is a dead write: morale-start saturates at 7 (7 -> 7 -> 6 over two lost fields)","DEFECT","massbattle",["slice","subsystem"],["WAR.L12","O6-03","H-256","ED-IN-0279"],["R","S"],"RAN",
 ["o6.md:S2 (s2_morale.py, build_realm(0), prov off: side stance 2.6 -> 1.6 -> 0.6; morale-start 7 -> 7 -> 6; defender 3.83 -> 7 throughout; weights 2 -> 2 -> 2)",
  "o6.md:M2 control (morale stance +2/-2 moves Won 36 -> 109 of 150: the module reads morale hard)",
  "engine/season/seam/wrappers/mass_battle.py:139 (_side_stance; reopened); modules/mass_battle/massbattle.py:135 (stated limit; per ks_b)"],"0",1,True,
 ["o6.md:O6-03,S2"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2","DATA",
 "H-256's documented revert: loyalty_toward_creed False separates the referents (build-time loyalty vs battle history); else a ruling. Known limit confirmed and now measured.",1,True,
 [],[],"EDIT",False,"H-256 has no workplan hit (o6).")

R("field_morale_loyalty_gain ships 0: the second morale term is dead (and would double-read the stance row)","DEAD","massbattle",["subsystem"],["O6-04","H-148"],["E","S"],"FULL",
 ["engine/season/data/fixtures.py:926 (reopened: field_morale_loyalty_gain=0, H-148, swept 0 SHIPPED / 0.4 / 1)",
  "o6.md:O6-04 (S2 read attacker loyalty 2.6 = the stance term's 2.6: the same row read twice if raised)"],"0",1,True,
 ["o6.md:O6-04"],[],"OPEN","engine/season/data/fixtures.py","2","NONE",
 "A swept control is licensed (H-148); no edit unless H-256's decision (WAR-018) is taken.",None,True,[],["@morale"],"n/a",False,None)

R("Does commander quality change a field? o6: <=2/150, g7: monotone 17/6/4 (n=30), x3: 6 of 30 at an extreme only","CONFLICT","massbattle",["slice","subsystem"],["WAR.L11","O6-05","AC","CRN"],["R","S"],"RAN",
 ["o6.md:M2 (m2_cmd.py n=150: none/none W36 L60 D54; strong A/none W37 L60 D53, 99/150 byte-identical; strong v weak W37 L62 D51; morale control Won 36 -> 109)",
  "g7.md:AC (mod.py command 30, headcount 2v2 T1: none 17/6/7; score 1 levels -1 11/17/2; score 7 addends 3 levels +2 19/4/7)",
  "x3.md:OBEDIENCE (N=30: extreme score 12 addends 3 levels +2.0 moves 6 of 30, 23/30 identical; strongR v weakR identical counts, shares, bouts)"],"0",1,True,
 ["o6.md:O6-05,M2","g7.md:AC,NERS #12","x3.md:OBEDIENCE,P3"],[],"OPEN","modules/mass_battle/core/contact.py","2","NONE",
 "Not adjudicated. The probes vary different ranges (o6: none vs trained; g7: score 1 vs 7 vs default; x3: realm range vs one extreme); all use command_roll with obedience off.",None,False,[],["@cmd_realm"],"RETAIN",False,
 "Same-seed paired designs, different n and ranges; effect size, not direction, is disputed.",
 conflicts=[{"source":"o6.md:O6-05,M2","claim":"commander skill moves the bands by <=2/150: DEAD at shipped settings; command_roll effect nil","evidence":"m2_cmd.py n=150, 99/150 outcomes byte-identical, W36 v W37"},
  {"source":"g7.md:AC","claim":"HOLDS monotone at module scale: attacker commander score 1/default/7 gives W/L 11/17, 17/6, 19/4 (n=30); a bad commander costs more than a good one gains","evidence":"mod.py command 30, hashes 0d168d6279 / c1c01f19ee / 467414b7ca"},
  {"source":"x3.md:OBEDIENCE","claim":"the realm's best and worst commanders give identical fields (40/40); a trained general moves 6 of 30","evidence":"obey.py N=30/40 paired seeds, outhash e649cd equal for weakR and strongR"}])
