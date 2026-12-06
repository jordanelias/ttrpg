exec(open('/tmp/claude-0/s/820534643000/scratchpad/dg_war/gen1.py').read())
KEYS1=['motive','creed','seed_alone','declare','mterm','walkin','summons','rally','ally','king0','levy','empties','phantom','units','contracts','casual','magnitude','grudge0','morale','loygain','cmd_conflict']
for r,k in zip(rows,KEYS1): r['_key']=k
def key(k): rows[-1]['_key']=k
B2930=car("B29-pc-custody batch gate","v12_part26",29)
B2013=None

R("A realm general rolls fewer dice than no general: all 46 persons are untrained at command (pool 8 v default 10)","DEFECT","massbattle",["slice","subsystem"],["WAR.L11","O6-05","CMD"],["R","S"],"RAN",
 ["x3.md:OBEDIENCE (build0.out, build_realm(0), all 46 non-cohort persons: command score 2 untrained for 46/46, addends 0, levels -1.25..+1.0 sigma; pool_pair (6,5), obey_task 3.2; a side with no record rolls the module default 4+6=10)",
  "x3.md:'OBEDIENCE, attacker-only orders' (P3 N=40, PYTHONHASHSEED=0: off/none/weakR and off/none/strongR both 11/21/8, outhash e649cd byte-identical 40/40)",
  "engine/season/seam/wrappers/mass_battle.py:188 (def command_record; reopened)"],"0",1,True,
 ["x3.md:OBEDIENCE,P3","o6.md:O6-05"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","NONE",
 "x3 proposes no fix. Either the cast's 'command' capability is content (every realm person untrained) or the record should not fall below the module default; neither is specced.",None,False,
 [],["@cmd_conflict"],"IMPROVE",False,"Jordan's 'at most 2 in 150' reading is confirmed and sharpened by x3: the realm's best and worst commanders give identical fields at shipped settings. Cast capability is content.")
key('cmd_realm')

R("A headcount defender never gets a command record: in the season the defence always fights at the module default","DEFECT","massbattle",["slice","subsystem"],["WAR.L11","AC","B19.70"],["R","S"],"PARTIAL",
 ["g7.md:AC (season scale: the attacker's record is the marching actor's (B19.70); a headcount DEFENDER never has one per the field_input docstring)",
  "g7.md:NERS #12 (COMMANDER RECORD on a headcount field: S asymmetric)"],None,None,False,
 ["g7.md:AC,NERS #12,SALIENCY #12"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","REUSE",
 "Reuse command_record for the defending side's highest seat at the target (g7 saliency #12, IMPROVE).",None,False,[],["@cmd_realm"],"IMPROVE",False,"Read from the docstring and the module; E7 (commander killed mid-battle) was not examined by g7.")

R("Turning obedience ON changes nothing on any field the season builds: 0 draws in 60 fields, outcomes byte-identical","UNREACHED","massbattle",["slice","subsystem"],["WAR.L11","O6-05","B98.39"],["R","N"],"RAN",
 ["x3.md:OBEDIENCE (obey.py N=30 x arms: on/none/strongR 8/15/7 = off, 0 obey draws; on/r50/defrec 10/11/9 = off: a retreat-at-half order never fires, sides rout at 15-30% losses (ROUT_ONSET/CAP 0.15/0.30) before a unit is down to half, mean shares 842/853)",
  "x3.md:P3 (N=40: on/XA/* arms change only when a scratch order is given; 'ON has no fired order to draw on')",
  "modules/mass_battle/config.py:563-572 (ORDER_OBEY arm off; per x3 inventory)",
  "o6.md:O6-05 (orders.obey.arm off, v12 part26.md:47: only rally/recall/feint read the record)"],"0",1,True,
 ["o6.md:O6-05","g7.md:NERS #2,AC","x3.md:OBEDIENCE"],[],"OPEN","modules/mass_battle/core/contact.py","2","NONE",
 "Do not flip B98.39's arm expecting a commander to matter: with the season's own inputs (marshal withheld, retreat_at unreachable) it is a no-op. g7: DEFER the obedience stack (cull only if B20 drops orders).",None,True,
 [B9839,B9840],[],"RETAIN",False,"No season side carries an order but a standing order's retreat_at. Real orders arrive with B20 (doctrine rows); obedience amplifies an order's value, it does not by itself make skill win (x3).")
key('obey_noop')

R("The obedience draw works as written where an order fires: refusals rise 2, 12, 44, 236 from best general to worst","HOLDS","massbattle",["subsystem"],["WAR.L11","O6-05","B98.39"],["N","R"],"RAN",
 ["x3.md:'OBEDIENCE, attacker-only orders' (P3 N=40 paired seeds: on/XA/extreme 2, strongR 12, defrec 44, weakR 236 not carried out, monotone)",
  "x3.md:OBEDIENCE (on/X/weakR 174 not carried out v extreme 39 of ~240)"],"0",1,True,
 ["x3.md:OBEDIENCE,P3"],[],"OPEN",None,"2","NONE","Mechanism sound; do not re-raise. The band effect is not monotone in skill at n=30-40 because a disobeyed order is only bad if the order was good (the scratch order is bad when all obey: 30/40 lost).",None,True,[],[],"RETAIN",False,"Scratch doctrine (labelled proxy for B20 orders no season field carries).")

R("With orders live, obedience ON makes an even field side-unfair: 8/1/21 becomes 3/16/11 at identical rollers","DEFECT","massbattle",["slice","subsystem"],["WAR.L11","B98.39","B19.68"],["S","R"],"RAN",
 ["x3.md:OBEDIENCE (off/X/defrec 8/1/21 -> on/X/defrec 3/16/11, 130/36/69 obey draws; identical rollers both sides, scratch doctrine 'stance aggressive once the enemy is within 8 cells'; cause not isolated: advancing side's units stand farther from their post, _distance_steps)",
  "x3.md:'onC' (in_contact 1 raises refusals 174 -> 197; band ~unchanged)"],"0",1,True,
 ["x3.md:OBEDIENCE"],[],"OPEN","modules/mass_battle/core/contact.py","2","NONE",
 "B98.39's own falsifier is 'an even field that is not side-fair'; this is it, observed with scratch orders. Isolate the asymmetry before the arm ships (x3 did not).",None,False,
 [B9839],["@obey_noop"],"n/a",False,"One scratch doctrine, N=30, paired seeds; 'in_contact' arm (B98.40) barely moves the band.")

R("B98.39's control 'HASH(2,1) a fought field at seed 2' does not hold: seed 2 fights no field in one season","PLAN-DEFECT","plan",["cross"],["B98.39"],None,"RAN",
 ["x3.md:'Season control' (season.py 2 1 ship: resolved 487, hash a479693b...54d0, 0 resolve_field calls, march 102 candidates best -0.114 att 0)",
  "workplans/valoria_master_workplan_v12_part44_cont.md:172-183 (reopened: FALSIFIER and CONTROL 'HASH(2, 1) (a fought field at seed 2, CIP part 2 §5 note 3) at off equal to its pre-flip reading')"],"2",1,True,
 ["x3.md:Season control"],[],"OPEN","workplans/valoria_master_workplan_v12_part44_cont.md","0 (plan text; CLAUDE.md §2)","CLOSE",
 "Name a control world that fights a field (a hand-built war with provisioning off, per x3's +20 arms) instead of seed 2 / 1 season.",2,False,
 [B9839],["@obey_noop"],"n/a",False,"Reading of '(2, 1)' as seed 2, 1 season is x3's; the CIP part 2 §5 note was not opened by x3. One seed, one season.",nv=None)
key('plan9839')

R("No army Record exists in default play: build_realm(0) holds 0, nothing mints one, un-withheld verbs form on territories","UNREACHED","massbattle",["slice","subsystem"],["WAR.MO","D-24","O6-07","ED-IN-0306"],["R"],"RAN",
 ["v2.md:D-24 (RAN d24.py/d24b.py: build_realm(0) records by kind: works 2 only; army_of None for all 8 holding factions; 4 computed seasons seed 0: 0 create_record army acts, 0 army Records at season end, 0 _order_of_battle calls)",
  "g5.md:MO row (e1 unwithheld: recruit 30, form_unit 33, assign_troops 33, order_unit 33, every one on a TERRITORY subject; build_realm(0) 0 army Records; FO shipped 0; FI 0 over 4 s x seeds 0,1)",
  "x_registers.md:APERTURE 4 0 (recruit/form_unit/assign_troops/order_unit/disband_unit/discharge_troops formed 0 shipped)"],"0-1",4,True,
 ["v2.md:D-24","g5.md:MO,SALIENCY MO","o6.md:O6-07,O6-28","o8.md:F-04","o1.md:B8","p1_A3.md:MB-reach","c_war.md:L7"],["V2:CONFIRMED (D-24: every fielded side is a headcount side)"],"OPEN","engine/season/data/fixtures.py","2; 04 §A.2 registered-module row; holonic §43","DATA",
 "B22.33 flips armies_at_build off -> mustered (data); the producer exists (verbs, menu, presets) and is withheld by fixture. Un-withholding first only adds wrong-class candidates (g5): flip after the producer.",None,True,
 [B2233,B2223,B2227],["WAR-030"],"RETAIN",False,"g5: withholding hides the wrong-class formation un-withholding would make. Army verbs withheld are a plan decision, not a decision-input defect (o1 B8).")
key('producer')

R("Un-withholding the army verbs buys FORMS not FIRES: 30-33 candidates a season, 1 attempt (refused) in ~5,400","UNREACHED","chooser",["slice","subsystem"],["WAR.MO","K1-1","B22.34","ED-IN-0306"],["R","N"],"RAN",
 ["g7.md:FORMS (forms.py, build_realm(0), ONE season seed 0, un-withheld: recruit 30/6, form_unit 33/13, assign_troops 33/13, order_unit 33/13, disband_unit 33/13, discharge_troops 30/6, marshal 4,995/6, surrender 111/6; attempted order_unit 1; march 0 of 111 in both arms)",
  "x3.md:'season.py 0 1 rel2' (released verbs marshal+surrender: content hash identical to ship 07563b79...6723); 'relarmy+presets' (13 persons x 33 candidates, one NPC order_unit attempted and refused: no command payload; hash b9a9a5df...)",
  "g5.md:unwithheld arm (resolved: one order_unit folded to a refusal; 11,382 events vs control 11,388)"],"0",1,True,
 ["g7.md:FORMS","x3.md:Season control","g5.md:MO","k1.md:1"],[],"OPEN","engine/season/data/fixtures.py","2","NONE",
 "g7: do the withheld_verbs flip (B22.23/.27/.34) AFTER the response-side fix (K1 #1: B47.07/B44.04) or it measures nothing: FORMS yes, FIRES no.",None,True,
 [B2223,B2227,B2234,B4707],["CHOOSER-001","@producer"],"n/a",False,"One season, one seed per arm. 0 attempts is NOT OBSERVED at FIRES, with FORMS > 0 beside it (g7).")
key('unwithheld')

R("Installed army presets never move: 4 armies exist after install and the season still has 0 marches and 0 fields","UNREACHED","massbattle",["slice","subsystem"],["WAR.MO","O6-07","O6-28","MB-08"],["R","S"],"RAN",
 ["x3.md:'season.py 0 1 presets' (harness/army_presets.install(w) before season 0: 4 armies (Church, Hafenmark, Valorsmark, Varfell): army.recruited 24, recruit.failed 15, army.assigned 17, assign_troops.refused 22, army.formed 4; then the season: 0 resolve_field, 0 march, every season kind identical to ship; hash 15b00707...)",
  "o6.md:O6-07,O6-28 (army_preset needed_by harness/army_presets.py only: 'shipped off: nothing in the season loop calls it')",
  "o8.md:C-04 (army_preset MISOWNED to an instrument; army_options WORKS as a play-surface role)"],"0",1,True,
 ["x3.md:Season control","o6.md:O6-07,O6-28","o8.md:C-04"],[],"OPEN","engine/season/harness/army_presets.py","2; harness (instrument)","NONE",
 "The armies exist and nothing moves them (the docstring's 'does not yet move itself', MB-08). Digester reading: B22.33's GATE asks army.recruited/formed/assigned out of the never-emitted list; x3 shows install alone emits them, with 0 marches.",None,False,
 [B2233],["@unwithheld"],"n/a",False,"Digester inference on the gate is flagged as such; x3 states only the install result.")

R("When un-withheld, marshal fans 4,995 candidates a season (15 roles x 3 retreat_at) for 6 persons, best 0.104, never top","DEFECT","chooser",["slice","subsystem"],["WAR.MO","H-361","B22.34"],["E","R"],"RAN",
 ["g7.md:FORMS (marshal 4,995 candidates / 6 persons un-withheld)",
  "x3.md:'season.py 0 1 rel2' (marshal formed for 6 persons, 4,995 candidates, best 0.104, never top-of-list, attempted 0; hash unchanged)",
  "g5.md:unwithheld arm (marshal 4,995 candidates (fanned))",
  "engine/season/rosters.yaml:3089-3090 (choices note per x3: the 15 roles x 3 retreat_at fan; H-361)"],"0",1,True,
 ["g7.md:FORMS","x3.md:rel2","g5.md:unwithheld arm"],[],"OPEN","engine/season/rosters.yaml","2","NONE",
 "No fix specced (sources note the fan; H-361 records the menu as cosmetic). It inflates the draw's candidate count when marshal is released (CHOOSER-008 effect).",None,False,[B2234],["CHOOSER-008"],"n/a",False,"marshal ships withheld so the season is EQUAL at shipped (fixtures.py:1375 note).")

R("A standing order's role moves the field against its orderer: a Pursue order to the defender doubles attacker wins","ARBITRARY","massbattle",["subsystem"],["WAR.L11","H-361","FR"],["R","S"],"RAN",
 ["g7.md:FR side finding (mod.py feint/feint2 n=20, headcount 2v2 T1: none/none 7/10/3; none/B Pursue 14/4/2 hash a171edc184; A Hold v B Pursue 14/6/0; A Push v B Hold 7/13/0)"],"0",1,True,
 ["g7.md:FR"],[],"OPEN","modules/mass_battle/orchestration.py","2","NONE",
 "g7 notes this as the known limit H-361 confirmed; no fix specced. Unreachable at season scale until marshal/doctrine rows reach a field.",None,False,[B2010],["@unwithheld"],"n/a",False,"n=20 per cell; one stratum (headcount line, open ground).")

R("Season reach of mass_battle: C2 says 20 of 479 defs, A3 278 (201 unreached), g7 23 / 250-263 / 366 by entry","CONFLICT","massbattle",["subsystem"],["MB-reach","O6-10"],None,"RAN",
 ["g7.md:COVERAGE TRACE (sys.monitoring PY_START per code object: import + build_realm(0) + SeasonDriver 23; one march fold shipped 250 / person arm 256, union 263; army-record battles 278-338; 8-arm union 366 of 479, 113 unreached = 1,338 def-lines)",
  "p2_C2.md:C2-16 (20 of 479 called; one seed, weak instrument per C5)",
  "p1_A3.md:MB-reach (sys.setprofile over one march fold on build_realm(1): 278 reached, 201 not)"],"0",1,True,
 ["g7.md:COVERAGE TRACE","p1_A3.md:MB-reach","p2_C2.md:C2-16"],[],"OPEN","modules/mass_battle/massbattle.py","2","NONE",
 "g7 reconciles it: C2's 20 reproduced by the same instrument class (no field fought); A3's 278/201 is one march fold. 'The right figure depends on the entry.' Left unadjudicated here.",None,True,[],["@army_stack"],"n/a",False,"g7 verified C2's own called.json. Same facts, different entries; not a disagreement about the code.",
 conflicts=[{"source":"p2_C2.md:C2-16","claim":"modules/mass_battle 20 of 479 functions called; seam/wrappers/mass_battle.py 21 functions, 0 called","evidence":"sys.setprofile, headless.run(2 seasons, seed 0) + populated.run(1 season); no field fought (g7 reproduced: 23)"},
  {"source":"p1_A3.md:MB-reach","claim":"278 reached by one march fold, 201 unreached; C2's 20/479 NOT reproduced","evidence":"sys.setprofile over a real march fold on build_realm(1)"},
  {"source":"g7.md:COVERAGE TRACE","claim":"23 (no field) / 250-263 (one march fold) / 366 (hand-built army arms); both earlier figures right for their entry","evidence":"8 arms, per code object, 479 defs"}])
key('reach')

R("The army-command stack is unreached from the season loop: 89 defs reached only by a hand-built army, 113 by no arm","UNREACHED","massbattle",["subsystem"],["MB-reach","ED-IN-0306","MB-08"],["R","N","E"],"RAN",
 ["g7.md:COVERAGE TRACE (89 defs only by an army-record battle: armyrecord 18, volley 8 of 10, charge, pursuit/capture, envelop goals, polygon lookup, presets plan, recruit_limit; 113 by no arm: obedience 18, troop-file validators, shape builders, perimeter 5/5, kite/sweep goals, standoff, degrade_discipline, rekey_cells, armyrecord disband/discharge/release/options/set_strategy/set_commander_post, config.rebind, equipment accessors)",
  "g7.md:NERS CUT TABLE #1 (CARRY: ED-IN-0306, Jordan, rules it IN: a cull overwrites ratified canon; two gates: response side, calibration)"],"0",1,True,
 ["g7.md:COVERAGE,NERS #1,SALIENCY #1","p1_A3.md:MB-reach","o6.md:O6-07,O6-28"],["K1:CONFIRMED (cull collides with plan; use as evidence)"],"OPEN","modules/mass_battle/armyrecord.py","2; 04 §A.2 registered-module row + §C.5.1 (amended by ED-IN-0306)","NONE",
 "g7: CARRY (defer the cull; RETAIN code). Cull is licensed only for objects whose possibility survives: feint if its premise is dropped, role shapes. Do not un-withhold before the response-side fix.",None,True,
 [B2233,B2223],["@unwithheld"],"RETAIN",False,"Cull would need Jordan (overwrites ED-IN-0306). Validators (table.check) are the loader refusals CLAUDE.md §0.05 licenses: RETAIN.")
key('army_stack')

R("Forest is byte-identical to open ground on the headcount and the army path (cavalry present): a dead value","DEAD","massbattle",["subsystem"],["TE","O6-10","B31.05"],["R","E"],"RAN",
 ["g7.md:TE (mod.py forest 12: headcount 2v2 on T6, T13 (forest_broken) and T1 (open): all three hash 3957ef116a over 12 seeds, W3 L7 D2; army path T1 and T6 hash 3a19083158 with cavalry; T9 uphill differs 2dfa87189b)",
  "p1_A3.md:MB-1 module (FOREST (T6) byte-identical to the open field, 797/801 same counts)",
  "o6.md:O6-10 (known limit stated in massbattle._run_and_grade docstring: FOREST speed half inert)"],"0",1,True,
 ["g7.md:TE,NERS #6","p1_A3.md:MB-1 module","o6.md:O6-10"],[],"OPEN","modules/mass_battle/terrain.py","2","REUSE",
 "Give FOREST a term something reads: the contact draw's exposure cover (the WALLS precedent, troops.yaml contact.exposure.cover) or B31.05's pace at a non-control value; data edit, no new code.",None,True,
 [B3105],[],"IMPROVE",False,"B31.05 ships the pace column at control 1.0, so forest stays inert after it lands. Premise (forest hampers horse) is genre-standard.")
key('forest')

R("A garrison under one third condition fights as open ground: a weak garrison erases the hill (attacker wins 1/20 to 8/20)","DEFECT","massbattle",["subsystem"],["GF","H-150","H-308","K1-leftover"],["R"],"RAN",
 ["g7.md:GF (mod.py walls 20, equal 2v2, T9 uphill: fort 0.0 1/16/3 hash cbfb6a8ee6; fort 0.2 (walls_dr 0) 8/11/1 hash 3b68099eb4 = control T1 open fort 0 3b68099eb4; fort 0.7 0/20/0; fort 1.0 0/20/0; Fisher two-sided p ~0.02)",
  "modules/mass_battle/terrain.py:190-191 (reopened: if fort_level > 0: return WALLS, replacing the geography row)",
  "x3.md:'field_walls_dr / garrison grading' (walls.py 24 6 3, T1 6v3: Won 21 Lost 3 in EVERY arm; the WALLS row with dr 0 is byte-for-byte open ground; a garrison under one third gives dr 0)"],"0",1,True,
 ["g7.md:GF,NERS #7","p1_A3.md:MB-1 module (binary)","x3.md:field_walls_dr","ks_c.md:graded walls leftover"],["K1:NARROWED (graded-walls collapse KILLED; leftover terrain.py:190 same defect)","KS-C:CONFIRMED no owner"],"OPEN","modules/mass_battle/terrain.py","2 (module + seam adapter)","CLOSE",
 "One condition at the existing owner: take the WALLS row only when walls_dr >= 1 (or let walls ADD cover to the geography row). Two owners each right (floor in field_input, priority in terrain_row_for_territory).",2,True,
 [],["PLAN-059"],"EDIT",False,"Unreachable at shipped play: realm garrisons ship 1.0 at 37 of 38 settlements, wear 0, besiege withheld (binary in reach). A3's 'binary' and ECONOMY-056 superseded. PLAN-059 holds the plan GAP. x3 also: at 2:1 walls change no outcome.")
key('walls')

R("Feigned retreat is inert: its only effect, 'overextended', is written and read by nothing","DEAD","massbattle",["subsystem"],["FR","B20.10"],["N","E"],"RAN",
 ["g7.md:FR (mod.py feint 20 + feint2 20, headcount 2v2 T1: A Feint, B none 7/10/3 hash 95675fa644 = control; A Feint v B Pursue 14/4/2 hash a171edc184 = none v Pursue; the lure resolved 3 times, overextended once, changes no byte)",
  "modules/mass_battle/orchestration.py:1253-1254 (reopened: pursuer.overextended = True written); modules/mass_battle/hierarchy/units.py:2523 (field declared); grep modules/ engine/ (non-pyc): no reader"],"0",1,True,
 ["g7.md:FR,NERS #3,SALIENCY #3"],[],"OPEN","modules/mass_battle/orchestration.py","2","REUSE",
 "Make overextended read where the module already cuts a unit's pool/exposure (the contact draw that reads cover), or drop the flag and the menu text ('Show weakness to lure the enemy forward'). Feint is on no troop type's role menu (B17.07).",None,True,
 [B2010],["@plan2010"],"IMPROVE",False,"g7: a false N-line (cutting loses nothing today); CULL only if the premise is dropped. R-VARIETY and narrative value of the premise survive.")
key('feint')

R("B20.10's gate counts 'overextended > 0', a flag no code reads, so the gate cannot observe the missing effect","PLAN-DEFECT","plan",["cross"],["B20.10","CLAUDE.md §0.1 pt 2"],["R"],"FULL",
 ["workplans/valoria_master_workplan_v12_part30.md:310 (reopened: TESTS: test_feigned_flight_three_outcomes: 'the pursuer is overextended in some fields, recognises the feint in some, and the bait's flight turns real in some. All three counts above zero')",
  "g7.md:SALIENCY #3 / NERS #3 (B20.10 plans doctrine rows whose gate counts overextended > 0)"],None,None,False,
 ["g7.md:NERS #3,SALIENCY #3"],[],"OPEN","workplans/valoria_master_workplan_v12_part30.md","0 (plan text; CLAUDE.md §2)","CLOSE",
 "Fix B20.10's gate to read an EFFECT (the pursuer's losses after the lure) not the flag count.",3,True,
 [B2010],["@feint"],"n/a",False,None)
key('plan2010')

R("Role shapes are inert: Shock+Push on a line army is byte-identical to strategy 'advance'; cells_for overrides role shape","DEAD","massbattle",["subsystem"],["FM","E11"],["E","R"],"RAN",
 ["g7.md:FM (mod.py strat 6, MIX v MIX: strategy advance 2/4/0 hash acde97696e = roles cavalry Shock + heavy inf Push strategy line hash acde97696e)",
  "g7.md:NERS #5 (coverage: under role Shock (shape Arrowhead) geometry.arrowhead_cells is never called; orderofbattle._spec_for sets the role but cells_for's explicit width/depth drive the footprint; cause read from _spec_for, not separately run)"],"0",1,True,
 ["g7.md:FM,NERS #5,SALIENCY #5"],[],"OPEN","modules/mass_battle/orderofbattle.py","2","CLOSE",
 "Either honour ROLE_SPEC shape in _spec_for when a row sets no width/depth, or drop shape from roles whose shape is never built and correct the battle_orders text ('arrowhead') at ORDER_ROLES/export_battle_orders.",None,False,
 [],[],"EDIT",False,"Builders themselves are not free (workbench + 5 tests read them). Strategies are distinct (five outcome streams, no dominance at n=6). Army-path only: season-unreached.",nv=None)

R("Perimeter (5 defs) has no producer: Flanker is on cavalry menus only and a slow body's envelop falls to the legacy wrap","UNREACHED","massbattle",["subsystem"],["PE"],["N","E"],"PARTIAL",
 ["g7.md:NERS #4 (perimeter.py 5/5 unreached; only caller units.py::_envelop_goal for a SLOW body; Flanker on cavalry/light_cavalry menus only, both wheels_fast)",
  "g7.md:COVERAGE TRACE (perimeter.py 5/5 in the 113 reached by no arm)"],"0",1,False,
 ["g7.md:NERS #4"],[],"OPEN","modules/mass_battle/hierarchy/units.py","2","DATA",
 "g7: DEFER. A one-row data edit (Flanker on an infantry menu in references/troops.yaml) would give it a producer: a design call.",1,False,[],[],"n/a",False,"Envelopment survives in cruder geometry (_envelop_goal_legacy).")

R("Combined arms are no better than one arm and cavalry beats heavy infantry 14/1/3 at ~0% loss (J-19's question)","DEFECT","massbattle",["subsystem"],["CA","J-19","R-CHOICE"],["R"],"PARTIAL",
 ["g7.md:CA + arms2 (SC=0.334 mod.py arms 6 / arms2 6, 2,000 a side, n=6 per cell, open T1: CAV v HI 16 W / 6 L over both orders; HI3 v CAV3 0/4/2, CAV3 v HI3 5/0/1; infantry routs on the charge at 0-0.6% loss, shares 999/1000; at equal unit count MIX and crossbow are even, 6 W each in 12)",
  "registers/handoffs/HANDOFF_MB.md:12 (reopened: remaining Tier-3 call: the cavalry charge recoil (J-19)... ED-MB-0041, ED-MB-0045)"],"0",1,True,
 ["g7.md:CA,arms2,NERS #1"],["G7:SELF-CORRECTED (first read 'mixed is worst' was the unit-size effect, arms2 control)"],"OPEN","modules/mass_battle/massbattle.py","2","NONE",
 "Measured as evidence, not re-raised as a ruling: J-19 is held for Jordan (HANDOFF_MB). Calibration carriers are B19.67/B19.68 (B19.71 re-measure first).",None,True,
 [B1967,B1968],["@contact_table"],"IMPROVE",True,"n=6 per cell, one strategy, one size: an instance, not a balance verdict (CLAUDE.md §7). Season scale UNREACHED (stand-in line is light infantry). g7 suggests re-run at n>=30 and 6,000 a side.")
key('cavalry')

R("At equal troops fewer, larger units beat more, smaller ones: crossbow in 2 units beat MIX 9/12, in 3 units 6/12","ARBITRARY","massbattle",["subsystem"],["CA","unit-size"],["R","S"],"PARTIAL",
 ["g7.md:CA control (arms2: single arms cut into three units of 667 like MIX: MIX v XB3 2/4/0, XB3 v MIX 2/4/0; 'XB beats MIX 9/12' was the unit-size effect)"],"0",1,True,
 ["g7.md:CA control,NERS #1"],[],"OPEN","modules/mass_battle/orderofbattle.py","2","NONE",
 "No fix specced; calibration reading for B19.67/B19.68 (g7 names the unit-size effect as a calibration input).",None,False,[B1967],["@cavalry"],"n/a",False,"n=6 per cell: PARTIAL.")

R("Pursuit and capture are unreached at season scale: a light-infantry stand-in chases no rout, captives reach nobody","UNREACHED","massbattle",["slice","subsystem"],["PU","O6-27","B19.60"],["R","S"],"RAN",
 ["g7.md:PU (coverage: pursuit_damage, pursuit_z, captured_share reached only by army-record arms; taps in mod.py arms: pursuit_damage 31-128 calls and captured_share 5-19 per cell wherever cavalry is on a side; headcount runs 0 taps; _HEADCOUNT_LINE_TYPE = 'light_infantry', orchestration.may_pursue needs mounted or Pursue role)",
  "o6.md:O6-27 (capture formed 0 (aperture); custody from a field NOT WIRED per _eff_march docstring; march.nth <= march.cap never evaluated in play)"],"0",1,True,
 ["g7.md:PU,OUT","o6.md:O6-27","g5.md:CA row"],[],"OPEN","engine/season/loop/effects_combat.py","2","NONE",
 "Named captives into custody is carried by the B29-pc-custody batch gate (B19.60); a won field moving the beaten is B20.14 (A-80). No new fix.",None,True,
 [B2930,B2014],["@casual"],"n/a",False,"Pursuit EXECUTES on the army path (cavalry cells).")
key('pursuit')

R("'75% of equal battles time out Drawn' is stale: at the shipped 6 bouts 0 time out; draws are double routs (36-38%)","STALE","massbattle",["subsystem"],["TD","O6-13","MB-1"],["R"],"RAN",
 ["o6.md:M1 (m1_draws.py 60, module entry, shipped max_bouts 6: 1v1 Drawn 23 / Lost 21 / Won 16, ended rout 60/60, time-out 0; control at A3's settings (max_bouts 1, side): Drawn 42, time 40)",
  "g7.md:TD (draws.py: 0 of 60 by time; addendum 0 of 140 headcount fields ended by time; on the ARMY path equal fields still time out: MIX v MIX 4/6, MIX v HI 6/6, envelopment 5/6)",
  "references/troops.yaml:168 (reopened: max_bouts: 6)"],"0",1,True,
 ["p1_A3.md:MB-1 module (75%)","o6.md:O6-13,M1","g7.md:TD"],[],"SUPERSEDED","modules/mass_battle/massbattle.py","2","NONE",
 "Part 1's 75% measured the max_bouts 1 / side control (the MassBattleInput defaults), not the shipped field. Residual [GENRE]: at 1,000 a side 45% of equal fields are double routs (g7).",None,True,[B1967],[],"n/a",False,"The claim lived in the Part 1 scratch report; no repo file carries it.")

R("resolve_field holds at module scale: bigger side wins, ground and morale monotone, equal sides split evenly by rout","HOLDS","massbattle",["subsystem"],["MB-1","O6-13","TD","GF"],["N","R","S"],"RAN",
 ["o6.md:M1/M2 (2v1 Won 45/60, 1v2 Lost 44/60, swap flips; morale stance +2/-2 Won 36 -> 109 of 150; 0 time-outs at 6 bouts)",
  "g7.md:'MAY BE CLAIMED' (4v2 attacker 17/20, swap 4/20; mirror within +-2sqrt(.25/n); walls graded and monotone above 1/3; volleys fire only where missiles stand, 0 calls in the zero-missile cell; 1v1..8v8 0 of 80 by time)",
  "o6.md:O6-10,O6-29,O6-31 (ground rows, terrain_type_at, config.rebind variant-only; HYGIENE-052 KILLED the rebind cut)"],"0",1,True,
 ["o6.md:O6-10,O6-13,O6-29,O6-31","g7.md:MAY BE CLAIMED","p1_A3.md:MB-1 module"],["K1:KILLED graded-walls collapse"],"OPEN",None,"2","NONE",
 "Do not re-raise. Caveat (o6 M2, cause not isolated): the 150-field mirror gave attacker W36 v L60 (37.5% of decided, +-0.10): g7's mirror runs were inside noise. Validators (table.check) RETAIN.",None,True,[],[],"RETAIN",False,None)

R("Mass-battle contact draws read a stale calibration: export_mb_contact --check refuses (675c61858ef0 v e3394cacb70c)","STALE","massbattle",["subsystem","cross"],["O6-30","B19.71"],["S"],"RAN",
 ["o6.md:X1 (python tools/export_mb_contact.py --check -> exit 1 'STALE CALIBRATION: duel engine fingerprint 675c61858ef0 is not the table's e3394cacb70c')",
  "v1.md:D-4 (ran export_mb_contact.py --check at HEAD: REFUSED, 675c61858ef0 vs e3394cacb70c)",
  "references/ci_checks_registry.yaml:345-352 (reopened: 'WIRED locally only ... and by tests/valoria/test_export_mb_contact.py; NO CI step runs it')"],None,None,True,
 ["o6.md:O6-30,X1","v1.md:D-4","f3.md:D1"],["V1:CONFIRMED (--check REFUSED at HEAD)","K2:KILLED cutting the literal (A-25)"],"OPEN","tools/export_mb_contact.py","2","CLOSE",
 "Re-run calibration (B19.71: calibrate_mb_contact.py run in chunks, merge, export, export_sim_params --build) before B19.67 reads it. B19.71 launches at B19 open yet B42 edits fingerprinted combat files (v1 D-4 PARTIAL).",None,True,
 [B1971],[],"EDIT",False,"Two ladders for one quantity (a man's chance to fell a man) across scales. The 7,083-line literal stays (K2/A-25).")
key('contact_table')

R("Siege is unreachable (roster [storm]); by proxy one besiege act zeroes the walls and the larder is untouched","UNREACHED","massbattle",["slice","subsystem"],["SI","O6-11","SB","CP-T04-06"],["R"],"RAN",
 ["g7.md:SI (PROXY MARCH_POSTURES patched to (storm, besiege), 2v2, prov off: besiege #1 -> siege.pressed, garrison 1000 -> 0 in ONE act (fortification_of 1.0 -> 0.0); besieges #2-#4 march.refused; target stores untouched; a storm afterwards fights the now-unwalled uphill row (lost))",
  "engine/season/rosters.yaml:1234-1250 (reopened: march_postures shipped [storm]; a one-member roster fans nothing; 'at a rung with one person present a single besiege act zeroes the walls')",
  "g5.md:WN row (PROXY besiege -> siege.pressed Invested)"],"0",1,True,
 ["g7.md:SI,NERS #10","o6.md:O6-11","g5.md:WN,SB,M5"],[],"OPEN","engine/season/loop/effects_combat.py","2","NONE",
 "g7: DEFER, leave withheld (roster note: besiege-then-storm dominates storm). When carried: scale _fall by besiegers present and give the besieged's larder a draw (H-212 is the neighbour row). Starvation is ASSERTED: _siege writes Site condition only.",None,True,
 [B2212],[],"n/a",False,"Proxy labelled (roster patched in-process), not shipped behaviour.")

R("A hand-built 'besiege' act raises an UNSPECIFIED exception at the shipped roster instead of a refusal event","DEFECT","seams",["subsystem"],["SI","CP-T04-06"],["R","S"],"RAN",
 ["g7.md:SI (shipped roster is ('storm',): a besiege act RAISES '[UNSPECIFIED] march posture 'besiege' is not in the roster' (not even a refusal event); out.py)",
  "engine/season/seam/wrappers/mass_battle.py (resolve reads march_postures; per o6 O6-11 / g7)"],"0",1,False,
 ["g7.md:SI"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2; 04 §A.2 adapter row","CLOSE",
 "Not specced by g7: a typed refusal (a march.refused kind) instead of an unspecified raise; only reachable by a hand-built act since the roster fans nothing.",None,False,[],[],"n/a",False,"Single run, single source; reachable only by hand-built acts. Digester has not reopened the raise site.",nv=None)

R("Surrender is unreachable at FORMS (withheld, and no siege exists to answer) and no repo test executes place.surrendered","UNREACHED","governance",["slice","subsystem"],["SB","CP-T04-07","B22.34"],["R"],"RAN",
 ["g5.md:SB row (EX shipped: King surrenders set_s_001 with no siege -> surrender.refused; PROXY besiege rostered: siege.pressed -> King's surrender -> place.surrendered, holder -> fac_varfell; un-withheld: 111 candidates on territories score 0; give (rung.ceded) forms 245 candidates max 0.49, 0 chosen (A5: 5 att, all with=False); grep engine/season/tests for the kind and _eff_surrender: 0 files)",
  "engine/season/loop/effects_information.py:1281 (def _eff_surrender; reopened)",
  "engine/season/data/fixtures.py:1375 (reopened: withheld_verbs includes marshal, surrender)"],"0",1,True,
 ["g5.md:SB,M5,SALIENCY M5"],[],"OPEN","engine/season/data/fixtures.py","2","NONE",
 "g5: RETAIN (withheld) until a motive exists; when flipped add the first test that executes place.surrendered. strife.py reads neither surrender nor place.surrendered (GOVERN-049).",None,True,
 [B2234],["GOVERN-049"],"RETAIN",False,"EX under the besiege proxy only (labelled).")

R("The defender cannot end a war: only the attacker's commit holds it, a peace offer needs an in-person hand-over","DEFECT","governance",["slice","subsystem"],["WAR.L13","BS-6","E12"],["R","S"],"RAN",
 ["c_war.md:L13 row (WALK off 12: the King's release -> at_war False (EX); a Church member's release -> release.refused (holds no commit); peace offer by hand covenant(WAR->King) -> give (co-presence planted) -> King releases -> at_war False; FO: W1-war release FO 5 best -0.126 rank ~1560; at_war True at season end)",
  "engine/season/queries/world_q.py:5380 (def at_war; reopened), :5420 (side_in)",
  "c_war.md:BS-6 (peace.py: the route exists; give needs co-presence)"],"0",1,True,
 ["c_war.md:L13,BS-6"],[],"OPEN","engine/season/loop/effects_information.py","2","NEW",
 "BS-4(e) (value release by ratio / on holding the enemy's peace covenant) plus covenant delivering to its 'to' as dispatch delivers its order (WITNESS proclaims it; side_in reads held=True), ~5 lines in _eff_covenant. Jordan's call whether an envoy (give) is the intended route.",5,True,
 [B2316],["@declare"],"IMPROVE",True,"o6/c_war: a war with no exit in play. Tribute, ransom, treaty terms: no owner (WAR-053). carrier B21b.14 also named by c_war.")
key('peace')

R("Conquest executes by hand but never forms: a won town is taken by nobody (seize forms 0 after 4 arrivals)","UNREACHED","governance",["slice","subsystem"],["WAR.L13","O6-17","BS-4"],["R"],"RAN",
 ["c_war.md:L13 row (WALK off 12: after two won fields seize -> rung.seized, holder Church -> Valorsmark (EX); FO: seize FO 0 in W0/W1)",
  "x3.md:'war+mterm20 x4 arms' (seize forms 0 candidates after 4 arrivals)",
  "x_aperture_4_0.txt:147 (seize elig 17/0 formed 7 offered 7 att 1 ex 0 ref 1 seize.unauthorized)",
  "o6.md:O6-17 (title only by a later seize: R-6 'presence, never title')"],"0",1,True,
 ["c_war.md:L13","o6.md:O6-17","x3.md:mterm20","g5.md:SZ row"],[],"OPEN","engine/season/decision/choose.py","2","NEW",
 "BS-4(d): the war term values seize of an occupied enemy town. Authority seize EXECUTES after occupation; a rebel cannot (GOVERN-047).",None,True,
 [B2304],["@declare","GOVERN-047"],"n/a",False,None)

R("A rising can raze under occupation but its requisition and seize are refused as unauthorized (lawful-purview gate)","DEFECT","governance",["slice","subsystem"],["VI","SZ","WAR.L13"],["R"],"RAN",
 ["g5.md:EXECUTES-2 / VI row (Varfell duke at set_s_003, 0 defenders: march.declared + march.refused (Unopposed), seize.unauthorized, requisition.unauthorized, raze -> rung.razed Partial; set_s_001/016/terr_T1/own set_s_026 raze.refused; after a WON rising march requisition unauthorized even after occupying)",
  "g5.md:VI (raze succeeds only where the razer's seat faction is mustered on another faction's settlement: the effect's licence _eff_raze occupation)"],"0",1,True,
 ["g5.md:VI,SZ rows"],["G5:SELF-CORRECTED (VI first said 'only where the razer stands'; corrected to the effect's occupation licence)"],"OPEN","engine/season/verb_table.yaml","2","CLOSE",
 "Same basis reader as GOVERN-047: replace purview with a purview-or-occupation basis for the Rung half of seize/requisition (~10 lines, g5 saliency M3). Check #453's R-6 lineage first.",10,True,
 [B2304],["GOVERN-047"],"EDIT",False,"raze-a-person (the violence actually chosen) is CHOOSER-013 (g5 M4: false N-line for the person half).")

R("No owner for tribute, ransom, indemnity or treaty terms: a war ends with no terms (code grep: 0 hits)","GAP","governance",["slice"],["WAR.L13","GENRE"],["R"],"GREP",
 ["c_war.md:STEP 2b ENDING (grep tribute|ransom|indemn in engine/season .py: 0 code hits)",
  "cmd: grep -rn -i -E 'tribute|ransom|indemn' engine/season --include=*.py (digester, non-test: only 'attribute' substrings in manifest/registry.py, harness/register.py, aperture.py, scenarios.py)"],"0",None,False,
 ["c_war.md:L13,STEP 2b"],[],"OPEN","engine/season/loop/effects_information.py","2","NONE",
 "c_war lists it, does not spec it: ASSERTED [GENRE]. Content for Jordan if wanted.",None,False,[B2316],["@peace"],"n/a",True,"Absence by grep; the digester's grep matches only 'attribute'.")

R("A lost field's grudge names the winning faction but opinion_of ignores it: no revenge war forms, no defection moves","DEFECT","governance",["slice","subsystem","cross"],["WAR.L14","BS-2","O6-16","H-342"],["S","R"],"RAN",
 ["c_war.md:L14 row (WALK off 12: defenders' stance toward Valorsmark 0 -> -2.0; opinion_of(Valorsmark) identical 0.75, 0.184, 0.746, 0.683, 0.265, 0.873 before/after; war_targets () for all 6 with the victor's creed heard; joinable unchanged; MEMORY memory.py: revenge declare score from -0.107..-0.203 to +1.80..+1.89 while war_targets stays (); control arm King loses: rows and scores unchanged)",
  "o6.md:S2/O6-16 (opinion_of(church) identical before and after; opinion_of = pursuit cosine + affiliation + mean regard of the faction's head and member PERSONS)",
  "engine/season/queries/world_q.py:4044 (def opinion_of), :4159 (joinable), :4176 (war_targets); reopened"],"0",1,True,
 ["c_war.md:L14,BS-2","o6.md:O6-16,S2","p1_A3.md:XS-1","o4.md:M1"],[],"OPEN","engine/season/queries/world_q.py","2; 04 §A.2 world_q row (World half) + person_q row","REUSE",
 "Let opinion_terms' regard term count stored stance toward the faction id (stance_toward(p, faction)) beside the regarded persons: one owner, no second ladder (~3-5 lines). Hash mover for any world with a fought field. Magnitude (field_grudge_weight v regard mean) is Jordan's tuning.",4,True,
 [B2318],["@levy"],"EDIT",False,"Two ladders for 'hostility to faction F'. H-342 / B23.18 (victor named) is the neighbour, not this fix. Winners remember nothing (CR-24, control arm).")
key('memory')

R("The Royal Marshal's and Guard Captain's seats cannot reach the realm's war targets: only the King's purview can wage it","GAP","governance",["slice"],["WAR.L6","GENRE"],["R"],"RAN",
 ["c_war.md:L6 row (war_fields: the Royal Marshal (terr_T1) and Guard Captain have () : their seats' purview does not reach set_s_036; seat purview/grants STATIC)",
  "engine/season/queries/world_q.py:4211 (def war_fields; reopened)"],"0",1,False,
 ["c_war.md:L6,side items"],[],"OPEN","engine/season/offices.yaml","2; content","DATA",
 "Content in offices.yaml ('the Royal Marshal cannot be offered the realm's war' [GENRE]); Jordan's. Related GOVERN-048 (purview filter).",None,False,[],["GOVERN-048"],"n/a",True,None)

R("retain forms for cohorts it refuses and is never valued: 18 candidates, best <=0.363 v tops 6-10, attempted 0","DEFECT","chooser",["slice","subsystem"],["O6-26","O2-B16","ED-FA-0056"],["R"],"RAN",
 ["o6.md:O6-26 (S4: retain 18 candidates, subjects include cohorts (cohort_guard_off_king) its own 'individual' conjunct refuses; score <=0.363 v tops 6-10; aperture formed 4, attempted 0)",
  "o2.md:O2-B16 (gov1: 9 instances rank median 190 gap 8.0; 0 in run4; retain.accepted 0 string readers in core)",
  "x_aperture_4_0.txt:144 (retain elig 4/0 formed 4 offered 4 att 0)"],"0",2,True,
 ["o6.md:O6-26","o2.md:O2-B16"],[],"OPEN","engine/season/decision/choose.py","2","NEW",
 "Inside BS-4's term family (no separate build); the mustered() consumer of a retainer in the field was not traced by o6.",None,False,[B4501],["@declare","GOVERN-034"],"n/a",False,"retain's tenure effect on a field is untraced (o6).")

R("NPCs never read their win chance for a march: believed_chance is None for the five field bands (odds_weight 1.0)","DEFECT","chooser",["slice","subsystem"],["O6-12","O6-21","S5"],["R","S"],"RAN",
 ["o6.md:S5 (s5_war.py none|war: believed_chance(march, Won/Lost/Unopposed/Invested/Drawn) = None in both arms; field bands not in _BAND_PLACE; best march 0.047 v top 10.089 in both arms)",
  "o6.md:O6-12 (docstring :537-538 'no NPC reads it'; 400 sampled battles per candidate (estimate_samples) not affordable inside deliberation)"],"0",1,True,
 ["o6.md:O6-12,S5"],[],"OPEN","engine/season/seam/wrappers/sigma.py","2; 04 §A.2 decision/adapter rows","REUSE",
 "Fold into BS-4's term: a force-ratio reading on _fed's numbers (closed form), not a sampled estimate. CHOOSER-022 holds the general odds_weight scope.",None,True,
 [B4501],["@declare","CHOOSER-022"],"n/a",False,"Player display (field_estimate) was not run by o6 (UNTESTED).")

R("entry_stamina has no host writer: a march's journey tires nobody and an army arrives fresh (default (1.0, 1.0))","DEAD","massbattle",["subsystem"],["O6-08","B98.54","T-17"],["S"],"GREP",
 ["o6.md:O6-08 (grep -rn entry_stamina engine/season outside tests: only inputs.py)",
  "engine/season/queries/inputs.py:1084 (reopened: entry_stamina doc; the only non-test hit by digester grep)",
  "x3.md:inventory (fatigue.carry key absent from troops.yaml; reader _enter_tired massbattle.py:706)"],None,None,False,
 ["o6.md:O6-08","x3.md:inventory,rows verified"],[],"OPEN","engine/season/seam/wrappers/mass_battle.py","2","NONE",
 "Plan-carried: B22.03 (battle returns stamina) then B98.54 flip. The key fatigue.carry does not exist yet (x3: SWITCH-ON-AFTER B22/B31; recorded in the SWITCHES category).",None,True,
 [B2203,B9854],[],"n/a",False,"Absence by grep; digester's grep reproduced the single non-test file.")

R("The field's decider seam is dead: resolve_field ignores decide/duel, decides_for has no caller here, no window_responses","DEAD","massbattle",["subsystem"],["O6-09","B20.19","B98.91"],["E"],"GREP",
 ["o6.md:O6-09 (resolve_field body never reads decide/duel, only docstring lines 597/620/658; npc_decider_roles=() fixtures.py:1649)",
  "x3.md:inventory (grep -rn decides_for engine/season/seam/wrappers -> sigma.py only)",
  "x5.md:section 1 (git grep window_responses -> 1 docstring hit decision/decider.py:52; no table, loader or reader)",
  "engine/season/seam/wrappers/sigma.py:2242 (reopened: the only decides_for caller)"],None,None,False,
 ["o6.md:O6-09","x3.md:inventory","x5.md:window_responses"],[],"OPEN","modules/mass_battle/massbattle.py","2; 04 §A.2 adapter row","NONE",
 "Plan-carried: B20 (field commander decider, B20.19 builds table+loader+decider) then B98.91 (BLOCKED, content). Nothing to switch now.",None,True,
 [B9891],[],"n/a",False,"Absence by grep (digester reopened decider.py:52 and the single decides_for caller).")

R("The war spine EXECUTES by hand through the real fold: declare, march, battle, seize, release, summons, peace offer","HOLDS","governance",["slice"],["WAR.premise","L5","L6","L7","L9","L11","L13"],["N","R"],"RAN",
 ["c_war.md:WALK (build_realm(0) seed 0, HEAD 2d205a843: King declare -> war.declared, at_war True, 82 persons hold a claim when witnessed; war_fields King v Church -> set_s_036 with 6 defenders; two marches field.won/lost by force; seize -> rung.seized; King release -> at_war False)",
  "c_war.md:CALL (dispatch -> WITNESS -> comply puts the Duke in the army; covenant -> give -> commit)",
  "g5.md:EXECUTES-1 (167 repo tests passed in 7m42s: raze, seize, levy through the seat, capture, arrest, strife execution, give of a rung, declare, dispensation answer, establish, founding, allegiance, conspire)",
  "o6.md:S3 (hand-built declare 12/12 war.declared), O6-24, O6-25",
  "c_war.md:Controls (N-controls: unseated Valorsmark member's declare via off_king -> declare.refused; Church member's release -> release.refused; surrender with no siege refused; give without co-presence refused)"],"0",1,True,
 ["c_war.md:WALK,CALL,STEP 5","o6.md:S3,O6-24,O6-25","g5.md:EXECUTES-1,NERS pass"],[],"OPEN",None,"2","NONE",
 "Do not re-raise: the break is formation and choice, not the effects (c_war, g5 'MAY BE CLAIMED'). Keyed refusals are visible. March spine is hand-built preconditions: a proxy for FIRES.",None,True,[],[],"RETAIN",False,"One seed (0); every count is an instance. Plants are labelled proxies (grievance -10, heard-creed claim, weights 12, co-presence).")

R("Deliberate, not defects: instant march (R-7/#453), body floor 1 (a wound cannot kill), title only by seize (R-6)","HOLDS","massbattle",["slice","subsystem"],["WAR.L9","WAR.L12","R-6","R-7","O6-15","O6-17"],["N","S"],"RAN",
 ["c_war.md:L9 (WALK off 12: march.declared, field.won, army.arrived in one fold; no intermediate position, no interception: DELIBERATE R-7/#453; time is [GENRE])",
  "o6.md:O6-15 (scaled_by_degree floors body at 1, effects_combat.py:845-849, DELIBERATE on wound_harm_model's precedent; so person.died/tenure.closed cannot fire on the shipped arm)",
  "o6.md:O6-17 / g7.md:OUT (presence WORKS: army.arrived, contain; title DELIBERATE R-6 'presence, never title'; safeguard seize exists)"],"0",1,True,
 ["c_war.md:L9,L12","o6.md:O6-15,O6-17","g7.md:OUT"],[],"OPEN",None,"2","NONE",
 "Record so they are not re-raised as defects. With WAR-016 (casualties never reach weight) the war leaves no strategic trace: that is the defect, not the floor.",None,True,[],[],"RETAIN",False,"c_war marks the instant march a genre surprise (Y) but DELIBERATE.")

R("Rival government is ASSERTED: establish and found make an office or town, not a second claimant body (strife RG row)","GAP","governance",["slice"],["RG","H-101"],["R"],"PARTIAL",
 ["g5.md:RG row (EX: establish (test_cr25), found (test_works_founding) pass; FO establish 100 candidates rank .82 max 0.21, found 15; CH 0; establish founds an office in the establisher's own purview (_eff_establish), found makes a settlement from a works)",
  "g5.md:NERS #RG mapping (instrument row: ASSERTED; no verb makes a second claimant body)"],"0",1,True,
 ["g5.md:RG row,SALIENCY RG mapping"],[],"OPEN","engine/season/harness/strife_moves.yaml","instrument (harness)","CLOSE",
 "State the RG row as an upper bound with no carrying verb; a rival-government mechanism is unbuilt and no premise claims it exists in code (listed, not a defect). Establish as a rival court inferred from the docstring, not hand-folded.",None,False,[],["GOVERN-049"],"n/a",False,"Inference from effect docstrings and 0 forms/choices (g5 could not examine).")

R("A lost field writes no flight: the beaten stay put; move/migrate form 123 candidates each, never chosen","GAP","governance",["slice","subsystem"],["FA/RT","H-545","H-168"],["R"],"RAN",
 ["g5.md:FA/RT row (e2: field.lost, no travel.moved for the loser; FO: move/migrate 123 candidates each, rank .38/.93, max 0.19; CH 0 in every arm; seed 1 4 s FA/RT kind-only 1 = an ordinary move)",
  "g5.md:PROXY (after two seasons of WON risings the beaten do not flee: residence.changed of a beaten party 0)"],"0",2,True,
 ["g5.md:FA/RT,M8,PROXY"],[],"OPEN","engine/season/loop/effects_combat.py","2","NEW",
 "Carried: B44.04/.05 (move/migrate design/build) and B20.14 (a won field moves the beaten, A-80); no new finding beyond A4/A5 (g5 M8).",None,True,
 [B4404,B4405,B2014],[],"n/a",False,None)

R("Leader death or capture in war is unreached: fight forms 0-2 (score 0.057), one arrest cannot reach capture, capture 0","UNREACHED","combat",["slice","subsystem"],["KL","CA","XE","H-264"],["R"],"RAN",
 ["g5.md:KL/CA/XE rows (fight formed 0 control / 2 war arm score 0.057; arrest by the Varfell duke on the King 12 ids: resisted 10, refused 2, detain 0; the King on the Restoration leader: resisted 7, refused 5; capture 0 in season 1; under the proxy capture 1 refused; test_strife_execution fight on a held party kills 60/60)",
  "x_aperture_4_0.txt:96 (capture formed 0 att 0), :93 (arrest formed 2)"],"0",1,True,
 ["g5.md:KL,CA,XE rows,M9"],[],"OPEN","engine/season/rosters.yaml","2","NONE",
 "RETAIN the chain: arrest/capture -> detain -> fight-as-crime EXECUTES in tests; FORMS rare. Plot is no violence context (GOVERN-042); instrument blind to capture (GOVERN-049).",None,True,[],["GOVERN-042","GOVERN-049"],"RETAIN",False,"Duel route live but thin (duel deaths ~4/40, A3).")

R("Defection does not happen: two leavings in four seasons, neither joins another faction (a leaving, not a defection)","UNREACHED","governance",["slice"],["DA","WAR.L14"],["R"],"PARTIAL",
 ["g5.md:LONG HORIZON DA (read from G2's run of the same world: confessor p_npc_021 leaves the Church season 2; p_npc_071 leaves Hafenmark season 4; neither commits to another faction afterwards; faction commits 13, 7 by cohorts of Varfell or Hafenmark towns to fac_valorsmark, prior membership not checked)",
  "c_war.md:L14 (joinable unchanged after a lost field)"],"0",4,False,
 ["g5.md:DA row,LONG HORIZON"],[],"OPEN","engine/season/queries/world_q.py","2","NONE",
 "Depends on WAR-054 (grudge into opinion_of -> joinable). 4 seasons x 1 seed read from G2's pkl: NOT OBSERVED beyond that.",None,False,[],["@memory"],"n/a",False,None)

R("With a hated holder the ladder lights at march and field, then stops: 10 marches, 8 wins, 0 title/flight/yield","GAP","governance",["slice","cross"],["WAR.premise","OP","WN","B38.06"],["R","S"],"RAN",
 ["g5.md:PROXY (proxy195 e1.py seed 0, TWO seasons, grievance + Varfell's declared war + un-withheld army verbs + H-195's holder operand stood in by WORLD TRUTH: march RESOLVED 10 (0 in every non-proxy arm), field.won 8, field.unopposed 2, army.arrived 9; still 0 rung.seized, place.surrendered, person.died, arrest.made, person.captured, residence.changed)",
  "g5.md:§9 self-audit (9a: 'a motive lights OP/WN/WR and exposes the next breaks')"],"0",2,True,
 ["g5.md:PROXY,REPAIRS,RECEIPT 3-4"],["G5:SELF-AUDIT (narrowed from 'a motive would light the ladder')"],"OPEN","engine/season/decision/choose.py","2; 04 §A.2 decision row","NONE",
 "Reading: the motive is the FIRST break for OP/WN/WR; the next breaks are composition rows (title WAR-051/052, flight WAR-063, surrender WAR-049, leader WAR-064). Proxy is world-truth holder, labelled, not shipped.",None,False,
 [B3806,B3807],["GOVERN-045"],"n/a",False,"One seed, two seasons, planted grievance at the bound; a second seed and holder_gain 0.5 were not run (g5).")
key('proxy')

R("B38.06's holder term alone is necessary, not sufficient: regard for holders is positive (156 marches form, 0 resolve)","PLAN-DEFECT","plan",["cross"],["B38.06","B38.07","H-195"],["R"],"RAN",
 ["g5.md:proxyonly (e1.py proxyonly 0 1: NO plant, NO war; world-truth holder operand only: march formed 156 (8 actors) max 5.825, mean stance -11.3; march resolved 0; move 14 and migrate 4 resolved (0 in control); convene 5; requisition 3 refused; raze-on-person still tops 25.06)",
  "workplans/valoria_master_workplan_v12_part40.md:275 (reopened: B38.06 heading 'a seat's believed holder enters the stance term, at a gain shipped 0'); :304 (B38.07 heading)"],"0",1,True,
 ["g5.md:proxyonly,REPAIR 1,SALIENCY M6"],[],"OPEN","workplans/valoria_master_workplan_v12_part40.md","0 (plan text; CLAUDE.md §2)","DATA",
 "Ship B38.06's holder gain AND B38.07's dues valence above 0 together (two data flips after their batches land): the first alone lights travel, not war; with every planned carrier at shipped value the armed ladder stays 0 by construction.",2,True,
 [B3806,B3807],["GOVERN-045","@proxy"],"IMPROVE",False,"B38.06 ships its gain at 0 (HASH EQUAL). 1 season, 1 seed; world-truth holder overstates reach vs the real believed_holder carrier (B38.04/.05 unbuilt).")

R("H-264 says march resolved 96 and capture 7 (3 seeds x 4 seasons); at HEAD the same realm resolves march 0 and capture 0","CONFLICT","governance",["cross"],["H-264","WAR.L9","KL"],["R"],"PARTIAL",
 ["engine/season/hole_register.yaml:5377 (reopened: H-264 hole text: 'resolved counts were fight 0, capture 7, challenge 489, accept 0, march 96' over 3 realm seeds x 4 seasons)",
  "g5.md:CA row / RECEIPT 10 (at HEAD the same realm resolves march 0 and capture 0 in seeds 0-1 x 4 seasons; cause not isolated)",
  "x_aperture_4_0.txt:96,:128 (capture formed 0 att 0; march formed 11 offered 11 att 0, seed 0 4 seasons)"],"0-1",4,False,
 ["g5.md:CA row,NERS M1,RECEIPT 10","x_aperture_4_0.txt"],[],"OPEN","engine/season/hole_register.yaml","2 (register)","NONE",
 "Not adjudicated. g5: 'the tree has since moved the war verbs from fired to unfired; H-264's counts are stale text.' Whether it is a regression or a different count basis (resolved acts v executed) is unchecked.",None,False,[],[],"n/a",False,"Cause not isolated by g5. 'resolved' in H-264 is SeasonDriver.resolved (includes refused acts).",
 conflicts=[{"source":"engine/season/hole_register.yaml:5377 (H-264)","claim":"march 96 and capture 7 resolved over 3 seeds x 4 seasons (2026-11-07 tree)","evidence":"premise-check run, PR 578; author re-confirmed anchor facts only"},
  {"source":"g5.md:CA row; x_aperture_4_0.txt:96,128","claim":"at HEAD march resolves 0 and capture 0 (seeds 0-1 x 4 seasons); march formed 11 offered 11 attempted 0","evidence":"long.py seeds 0,1 4 seasons; aperture 4 0 realm seed 0"}])

R("test_dispatch_sends' docstring says no dispatch forms in realm play; the realm forms 5-6 a season","STALE","governance",["subsystem"],["WAR.L7","B21.55"],None,"FULL",
 ["engine/season/tests/test_dispatch_sends.py:6 (reopened: 'since B21.55 no dispatch forms in realm play (no ledger holds a duty.taken claim)')",
  "c_war.md:W0 (dispatch FO 6 best 0.24 never chosen); x_aperture_4_0.txt:113 (dispatch formed 5 offered 5 att 0)"],"0",1,True,
 ["c_war.md:STEP 2b"],[],"OPEN","engine/season/tests/test_dispatch_sends.py","2 (test docstring)","CLOSE",
 "Correct the docstring; the later observation stands (STALE-PROSE, test docstring only).",1,True,[],["GOVERN-009"],"n/a",False,"c_war: W0 counts 6 formed.")

# ---------- resolve keys -> ids
for i,r in enumerate(rows,1): r['id']=f"WAR-{i:03d}"
kmap={r['_key']:r['id'] for r in rows if '_key' in r}
for r in rows:
    r['dependencies']=[kmap[d[1:]] if d.startswith('@') else d for d in r['dependencies']]
    r.pop('_key',None)

DEPS={"WAR-002":[],"WAR-006":[],"WAR-011":["ECONOMY-001"],"WAR-021":[],"WAR-023":[],"WAR-028":[],"WAR-030":[],"WAR-032":[],"WAR-033":[],"WAR-037":[],"WAR-038":[],"WAR-042":[],"WAR-043":[],"WAR-054":[]}
for r in rows:
    if r['id'] in DEPS: r['dependencies']=DEPS[r['id']]
# textual WAR-nnn references inside text fields are checked manually below
import re,os
out=open('/tmp/claude-0/s/820534643000/scratchpad/digest/WAR.jsonl','w')
for r in rows: out.write(json.dumps(r,ensure_ascii=False)+"\n")
out.close()
print(len(rows)); print({k:v for k,v in kmap.items()})
