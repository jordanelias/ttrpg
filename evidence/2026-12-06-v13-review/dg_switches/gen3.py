# part 3: military / war (x3)
MB="modules/mass_battle/massbattle.py"
S("obey_arm","ORDER_OBEY arm on [SWITCH-ON-AFTER B20]: 0 obedience draws in 60 season-shaped fields; live and monotone only with scratch orders",
  "UNREACHED","massbattle",["X3.ORDER_OBEY.arm","B98.39","MB-reach"],["R","S"],"RAN",
  ["x3.md:OBEDIENCE (module resolve_field, 3v3 persons, N=30 per arm, paired seeds): on/none and on/r50 = off, 0 draws in 60 fields",
   "x3.md:attacker-only orders N=40: refusals 2/12/44/236 from trained general to realm-worst; realm best vs worst byte-identical 40/40 (outhash e649cd)",
   "x3.md:on/X/defrec 3/16/11 vs off 8/1/21 at identical rollers: obedience puts a side asymmetry into an even field",
   "modules/mass_battle/config.py:563-572 (cited by x3; ORDER_OBEY arm 'off')"],"0-2",1,True,
  ["x3.md:VERDICT TABLE ORDER_OBEY.arm","x3.md:OBEDIENCE","x3.md:RECEIPT 1-2"],[],MC,"NONE",
  "Flip only after real orders exist (B20) and a side-fairness check, with authored command skill on cast rows. Flipping now is a no-op for the game.",None,co("B98.39","B98.40")+co("B20.19"),[],False,
  "Defect rows: WAR-024, -025 (HOLDS: the draw works), -026, -027 (B98.39's HASH(2,1) control false), -022 (realm general rolls fewer dice), -021 (CONFLICT).",scale=("subsystem","cross"))
S("obey_in_contact","ORDER_OBEY.in_contact 1 [SWITCH-ON-AFTER B98.39's arm]: raises refusals 174->197 at the draw, band unchanged",
  "UNREACHED","massbattle",["X3.in_contact","B98.40"],["S"],"RAN",
  ["x3.md:OBEDIENCE onC/X/weakR 11/16/3, obey draws 66/35/197 vs on/X/weakR 12/15/3, 74/44/174"],"0",1,True,["x3.md:VERDICT TABLE ORDER_OBEY.in_contact"],[],MC,"NONE",
  "Same blocker as the arm; B98.40 is conditional on it and consistent.",None,co("B98.40"),["SWITCHES_obey_arm"],False,None)
S("retreat_at_order","Standing order retreat_at 0.5/0.25 never fires: sides rout at 15-30% losses, before any unit is down to half",
  "DEAD","massbattle",["X3.retreat_at","ROUT_ONSET"],["N"],"RAN",
  ["x3.md:on/r50/defrec = off (10/11/9) with 0 draws in 30 fields; mean survivor shares 842/853",
   "modules/mass_battle/massbattle.py:174-177 (reopened: ORDER_RETREAT_AT = ('none','0.5','0.25')); config ROUT_ONSET/CAP 0.15/0.30 (cited by x3)"],"0",1,True,
  ["x3.md:VERDICT TABLE standing order retreat_at","x3.md:OBEDIENCE"],[],MB,"DATA","Content edit: retreat_at values above the rout onset (Jordan's), else the one order a season side can hold can never fire.",None,[],[],True,"Related: WAR-031 (marshal fans the order set).")
S("marshal_withheld","withheld_verbs marshal [KEEP withheld]: released, hash identical to ship, 4,995-5,175 unchosen candidates a season",
  "HOLDS","massbattle",["X3.marshal","H-156","H-361"],["E"],"RAN",
  ["x3.md:season.py 0 1 rel2 (marshal+surrender released): content hash identical to ship 07563b79; marshal 6 persons x 4,995 candidates, best 0.104, attempted 0"],"0-1",1,True,["x3.md:VERDICT TABLE withheld_verbs: marshal"],[],FX,"NONE",
  "Keep withheld until a term or choices cells value an order and retreat_at values that can fire exist. Not in B98's table.",None,[],[],False,"Defect row: WAR-031.")
S("surrender_withheld","withheld_verbs surrender [KEEP withheld]: forms 111-115 candidates at best 0.000; needs a siege that cannot exist",
  "HOLDS","massbattle",["X3.surrender","O6-11"],["N"],"RAN",
  ["x3.md:rel2 arm: surrender 6 persons x 111 candidates, best 0.000, attempted 0; hash identical; march_postures [storm] only (rosters.yaml:1234)"],"0",1,True,["x3.md:VERDICT TABLE withheld_verbs: surrender"],[],FX,"NONE",
  "Keep withheld until a besiege posture and a term exist (O6-11).",None,[],[],False,"Defect row: WAR-049.")
S("army_verbs_withheld","Six army verbs [KEEP withheld]: release forms 13-21 persons x 33-50 candidates, every attempt refused (no command payload)",
  "HOLDS","massbattle",["X3.army_verbs","F-04","B22.23"],["N"],"RAN",
  ["x3.md:relarmy+presets arm: form_unit/assign_troops/disband_unit/order_unit 13 persons x 33 candidates, recruit/discharge 6 x 30; one NPC order_unit attempted and refused (rosters.yaml army_verbs note)"],"0-1",1,True,
  ["x3.md:VERDICT TABLE withheld_verbs: 6 army verbs"],[],FX,"NONE","Keep withheld until a Candidate can carry a command (B22).",None,co("B22.23"),[],False,"Defect rows: WAR-028, WAR-029.")
S("army_presets","Army presets [SWITCH-ON-AFTER B22]: install gives 4 armies and 0 marches; nothing moves them",
  "UNREACHED","massbattle",["X3.army_presets","MB-08","B22.23"],["R"],"RAN",
  ["x3.md:season.py 0 1 presets: army.recruited 24, army.assigned 17, army.formed 4; 0 resolve_field calls, 0 march; hash-stable across PYTHONHASHSEED 1/2",
   "engine/season/harness/army_presets.py:12 (cited by x3: 'SHIPPED OFF BY CONSTRUCTION')"],"0-1",1,True,["x3.md:VERDICT TABLE army presets"],[],"engine/season/harness/army_presets.py","NEW",
  "Move to boot/ with movement (B22.23); installing now is inert.",None,co("B22.23"),[],False,"Defect row: WAR-030; O8 H-02 (instrument playing the world's part).")
S("field_provisioning","field_provisioning True in REALM_SWEEP [KEEP-OFF: revert]: levy no longer sets force size; one shipped value that is harmful when a field is fought",
  "DEFECT","massbattle",["X3.field_provisioning","H-241","O6-01","B12b.47"],["R","S"],"RAN",
  ["x3.md:module hand-fold O6 S1: troops 8v8 at 30v12, 100v12 and 10v36, all field.drawn, vs control off: 30v12 Won, 10v36 Lost",
   "x3.md:war+mterm20 arms: provoff = on, all four hashes identical 2c11fd38 (no field fought)",
   "engine/season/data/fixtures.py:2090-2094 (reopened: REALM_SWEEP = ('field_provisioning', True); revert 'REALM_FIXTURES = DEFAULT_FIXTURES')"],"0-2",1,True,
  ["x3.md:VERDICT TABLE field_provisioning","x3.md:SHIP-SET #1","x4.md:E-2"],[],FX,"DATA",
  "Revert REALM_SWEEP (one line, revert documented in the fixture comment) so force size follows the levy; SWITCH-ON-AFTER the treasury source reads stores the economy fills (O6-01 (2), LF-2). Season unchanged today (0 fields).",1,[],[],True,
  "Also makes H-527's granary_seasons 0 control unrunnable (x4 E-2). Defect rows: WAR-010..014, ECONOMY-004. needs_jordan: LF-2 ratification (x3).",scale=("subsystem","cross"))
S("field_walls_dr","field_walls_dr 3 with garrison grading [SWITCH-ON, keep 3]: halves the attacker's wins at even force; dr >= 6 only zeroes defender losses",
  "HOLDS","massbattle",["X3.field_walls_dr","H-150"],["R"],"RAN",
  ["x3.md:walls.py 24 3 3 (even force, paired seeds): open W13 L8 D3; dr 3 W7 L13 D4 share 941; dr 6 and dr 12 identical bands, defender share 1000",
   "x3.md:walls.py 24 6 3: Won 21 Lost 3 in EVERY arm at 2:1; dr 0 = open ground byte for byte"],"0",1,True,["x3.md:field_walls_dr section","x4.md:MAIN TABLE row 22"],[],FX,"NONE",
  "Keep 3; the strength is Jordan's content. Measured consequence: dr 0 = open ground, dr 3 halves wins at even force, dr >= 6 = no defender casualties.",None,[],[],True,"No field fought at season scale. ECONOMY-056 (stale 'None' reading) SUPERSEDED.")
S("morale_loyalty_gain","field_morale_loyalty_gain 0.4/1 [KEEP-OFF]: double-counts the stance row while loyalty_toward_creed is True",
  "HOLDS","massbattle",["X3.loyalty_gain","H-148","H-256"],["S"],"RAN",
  ["x3.md:inline _morale_start table: morale 7 even after two lost fields; stance 0.6: gain 0 -> 6, 0.4 -> 7"],"0",1,False,["x3.md:VERDICT TABLE field_morale_loyalty_gain"],[],FX,"NONE",
  "Keep 0; a SWITCH-ON only with H-256's revert (loyalty_toward_creed False, fixtures.py:1196; other lanes read it; Jordan).",None,[],[],True,"Defect row: WAR-020.")
S("march_gate","The march decision is the gate every field switch sits behind: a +20 scratch term gives 6 executed marches, all Unopposed, 0 fields",
  "UNREACHED","massbattle",["X3.march","O6-21","B98.61"],["R"],"RAN",
  ["x3.md:war+mterm2: march best -0.114/0.047 -> 1.886 still never top, 0 resolve_field; war+mterm20 x4: attempted 8, executed 6, field.unopposed 4, army.arrived 4, march.refused 4, 0 resolve_field; strife PT -> PT,SZ,WN; seize forms 0 after 4 arrivals",
   "x3.md:ctr_check.py: the counter sees a field whenever one is fought (1 fought field -> counter 1)"],"0",1,True,["x3.md:VERDICT TABLE march decision","x3.md:Falsifier for the 0 fields reading"],[],CH,"NEW",
  "Build (a) the licensed march term, (b) defenders mustered at the target (every resolved march was Unopposed), (c) the declare term, (d) B20 orders, in that order; not switches.",None,co("B98.61","B44.05"),[],True,
  "Defect rows: WAR-005, WAR-006. 4 of 8 marches in the +20 arm refused, cause not traced. The march term's size is Jordan's.",scale=("subsystem","cross"))
S("declare_creed","Rival-creed seed at build opens declare's formation (81->282 candidates) and one war at seed 1, but declare is never top: [SWITCH-ON-AFTER the declare term]",
  "UNREACHED","governance",["X3.declare","O6-20","O6-22","ED-FA-0056"],["R"],"RAN",
  ["x3.md:season.py 0 1 creed: war_targets non-empty for 13/13 holders, declare formed 282 candidates best 0.443 never top, attempted 0; seed 1: one NPC war declared (declare 249 candidates, attempted 1, executed 1)",
   "x3.md:determinism break attributed to the scratch seed iterating the frozenset FACTIONS (rosters.py:2106-2110), not the game"],"0-1",1,True,["x3.md:VERDICT TABLE declare + rival-creed knowledge"],[],RE,"NEW",
  "Needs the declare term (O6-22; B45.01 re-reads declare/march/retain). The seed is Jordan's content and must iterate sorted.",None,co("B45.01"),[],True,"Defect rows: WAR-002, -003, -004.")
S("absent_mb_keys","B98.53/.54/.55/.56/.61 flip keys that do not exist: fatigue.carry, aftermath.recuperation, standing_ration, leaderless thinning, grievance march",
  "PLAN-DEFECT","plan",["B98.53","B98.54","B98.55","B98.56","B98.61"],["N"],"GREP",
  ["x3.md:Rows verified by opening the code: troops.yaml:149-150 holds only lull_recover; grep carry_laps references engine/season -> 0",
   "x3.md:VERDICT TABLE rows fatigue.carry... : no key, no reader"],None,None,False,["x3.md:Inventory","x3.md:VERDICT TABLE"],[],C,"NONE",
  "Ordering, not a value edit: each flip waits on its build (B22/B31/B23). B98.53 is BLOCKED and consistent; .54/.55/.56/.61 are flips planned on keys not yet built.",None,co("B98.54","B98.55","B98.56","B98.61"),[],False,"entry_stamina (inputs.py:1111) has a reader and no writer: its own row.",nv=True)
S("entry_stamina","entry_stamina (1.0, 1.0): reader exists (massbattle.py:706 _enter_tired), no host writer; a march never tires the army",
  "DEAD","massbattle",["X3.entry_stamina","O6-08","B98.54"],["N"],"GREP",
  ["x3.md:Rows verified by opening the code: inputs.py:1111, read massbattle.py:706; O6-08 grep"],None,None,False,["x3.md:rows entry_stamina"],[],"engine/season/queries/inputs.py","NEW",
  "field_input writes it once fatigue.carry exists (B22/B31).",None,[],[],False,"Defect row: WAR-058.",nv=True)
S("field_decide","npc_decider_roles for the field (decide=): resolve_field never reads it; the wrapper never calls decides_for",
  "DEAD","massbattle",["X3.field_decide","B20","B98.91"],["N"],"GREP",
  ["x3.md:Rows verified: fixtures.py:1649 (); massbattle.py:570 takes decide, body never reads it; grep decides_for engine/season/seam/wrappers -> sigma.py only"],None,None,False,["x3.md:VERDICT TABLE field decide"],[],MB,"NEW",
  "SWITCH-ON-AFTER B20 builds table + loader + commander decider; B98.91 is BLOCKED and consistent.",None,co("B98.91","B20.19"),[],False,"Defect row: CHOOSER-026 covers the role list in general.",nv=True)
S("engineconfig_tactics","EngineConfig tactical switches (volley, feigned retreat, reserve, envelopment, yield rally/pocket...) ship ON but unreached in a season",
  "UNREACHED","massbattle",["X3.EngineConfig","B20","B22"],["R"],"RAN",
  ["x3.md:obey P2 F arms: the feint order fires 90/90 and changes 0 of 30 fields; a season field is one infantry stand-in line with no orders (massbattle.py _MVP_SUBUNIT_SHAPE)",
   "modules/mass_battle/config.py:20-97 (cited by x3: every boolean ships True)"],"0",1,True,["x3.md:Rows verified EngineConfig","x3.md:OBEDIENCE"],[],MC,"NONE","Nothing to flip; reach is the army-record / orders build (B20/B22).",None,[],[],False,"Defect rows: WAR-037 (feigned retreat inert), WAR-034.")
S("field_casualty_model","field_casualty_model scaled_by_degree: not judged at season scale, read by nothing in 0 fields",
  "UNREACHED","massbattle",["X3.casualty_model","H-148"],["R"],"RAN",
  ["x3.md:war+mterm20+provoff+castot arm: all four hashes identical; no field fought"],"0",1,True,["x3.md:VERDICT TABLE field_casualty_model"],[],FX,"NONE","Content (Jordan); judge when a field is fought.",None,[],[],True,"Defect row: WAR-016/-017.")
S("duel_stakes","Duel stakes (challenge Record) [SWITCH-ON-AFTER B28.06 + choices.stakes cells]: 5/5 Records stakes None; challenge/accept work",
  "UNREACHED","combat",["X3.duel_stakes","B98.78","B28.06"],["R"],"RAN",
  ["x3.md:season.py seed 0: challenge 4/4 executed, accept 1/1; o5.md R1: 5/5 Records stakes None"],"0",1,True,["x3.md:VERDICT TABLE duel stakes"],[],"engine/season/loop/effects_combat.py","NEW",
  "Stakes cells are Jordan's content; B98.78 is BLOCKED (carrier: no item declares stake cells) and consistent.",None,co("B98.78") if "B98.78" in HEAD else [],[],True,"Defect row: CHOOSER-041.")
S("mb_no_switch","config.rebind, STAND arm 'on', kit/armour options: no season switch to flip",
  "HOLDS","massbattle",["X3.rebind","X3.STAND"],["E"],"RAN",
  ["x3.md:rebind: resolve_field refuses a foreign cfg (massbattle.py:664-666), only systems/mass_battle/sim/variant.py calls it; STAND ships ON (troops.yaml:227-228); kit: grep fixtures for kit/loadout -> 0"],"0",1,False,["x3.md:Rows verified rebind/STAND/kit"],[],MC,"NONE","Oracle tool / already ON / build-time kit (B31/B32); nothing to switch.",None,[],[],False,None)
S("no_field_season","No season run fights a field: 0 resolve_field calls in 21 runs over seeds 0-2, even with a hand-declared war and a +20 march term",
  "UNREACHED","massbattle",["X3.no_field","B98.39"],["R"],"RAN",
  ["x3.md:RECEIPT 3: 21 season runs, resolve_field called 0 times; every one invariant violations 0",
   "x3.md:Falsifier: ctr_check.py hand-folded march on set_s_036 -> 1 fought field -> counter 1 (the counter sees a field when one is fought)",
   "x3.md:season.py 2 1 ship: resolved 487, 0 resolve_field calls (B98.39's 'HASH(2,1) a fought field at seed 2' does not hold)"],"0-2",1,True,
  ["x3.md:Season control","x3.md:RECEIPT 3"],[],"engine/season/seam/wrappers/mass_battle.py","NEW",
  "Every field switch (obedience, provisioning, walls, casualty model, morale gain) is read by nothing at season scale until marches meet a mustered defender; judge them at module scale meanwhile.",None,[],[],False,
  "Defect rows: WAR-006, WAR-024, WAR-027, WAR-033 (conflict on season reach).",scale=("subsystem","cross"))
S("ship_x3","Military ship-set measured: revert REALM_SWEEP, keep everything else; literal 'everything on' gives one war at seed 1, 0 battles, 0 deaths",
  "HOLDS","massbattle",["X3.SHIP-SET"],["R"],"RAN",
  ["x3.md:season.py 1 1 relmil+presets+creed+obey+gain04+tvw (run twice): never-attempted 39->34, an NPC declared a war (declare 249 candidates, attempted 1), 0 resolve_field, deaths 0, strife PT only, invariants 0",
   "x3.md:SHIP-SET #1-3: provoff = on (hash 2c11fd38); rel2 hash = ship"],"1",1,True,["x3.md:SHIP-SET","x3.md:RECEIPT 4-5"],[],FX,"DATA",
  "Revert REALM_SWEEP; leave the other military switches at shipped values (released verbs change no state). What makes war emerge is four builds (march term, mustered defenders, declare term, B20 orders), not switches.",1,[],[],True,
  "One season, seeds 0-2 one run each; the two relmil runs differed in hash by a scratch-seed iteration artifact, not the game.",scale=("slice","cross"))
