# part 4: economy / settlements (x4)
LOAD="x4.md:STATUS: every realm run killed (load 56-75); micro and scarce arms finished"
S("winter_terms","season_terms winter yield .25/want 1.5/illness 2.0 [Jordan's content; ship only with the hunger set]: alone it kills 9 of 12 thin towns",
  "UNREACHED","settlements",["X4.season_terms","CP-T10-03","B98.30"],["R","S"],"RAN",
  ["x4.md:E-3 micro (weight 3, 3 dwellings, seeds 0-11, 16 seasons): winter swept arm deaths 9/12 vs 1/12 shipped, shortfalls 52 vs 27; winter + hardship 1: 9/12",
   "x4.md:E-3 combo (per_head + famine 250 + mend + regrow 1 + spell + winter): 0/12 dead, 83 shortfalls, bodies dip to 400"],"0-11",16,True,
  ["x4.md:MAIN TABLE row 1","x4.md:INTERACTIONS (1)"],[],"engine/season/rosters.yaml","DATA",
  "The values are Jordan's; ship only together with hunger_loss per_head, famine_loss 250 and body_mend. B98.30 is BLOCKED (content) and agrees.",None,co("B98.30"),["SWITCHES_hunger_loss","SWITCHES_famine_loss","SWITCHES_body_mend"],True,
  "Micro scale (NOCHOOSE); the realm winter run did not finish. Defect row: ECONOMY-015.")
S("hunger_loss","hunger_loss per_head [SWITCH-ON]: slows hunger deaths and gives relief time to arrive; B98.31's two-season rule would ship nothing",
  "UNREACHED","settlements",["X4.hunger_loss","H-49","B98.31","H-305"],["R"],"RAN",
  ["x4.md:E-1/E-3 micro: per_head deaths 0/12 vs 1/12 shipped, final bodies 650-925; (10,12) a town that can never eat still dies, later",
   "x4.md:E-4 scarce fixture: per_head + mend + need term survive six seasons",
   "x4.md:LATE RESULT realm control seed 1, 2 seasons (1167 s): shortfall observations 0 in both seasons"],"0-11",16,True,["x4.md:MAIN TABLE row 2","x4.md:LATE RESULT"],[],FX,"DATA",
  "hunger_loss per_cohort -> per_head, one line; B98.31's rule ('summed hunger loss differs at some seed, seeds 0-2, two seasons') cannot fire on the shipped realm (no cohort short before season 3).",1,co("B98.31"),[],False,
  "Micro/scarce scale; the realm combined set was not measured. Defect rows: ECONOMY-006, -026.")
S("famine_loss","famine_loss 250 [SWITCH-ON, together with body_mend]: a starving town thins to what its harbour feeds instead of dying whole",
  "UNREACHED","settlements",["X4.famine_loss","H-49","B98.31"],["R"],"RAN",
  ["x4.md:E-3 (10,12): famine 250 deaths 1/12, 58 weight.changed, thins 10->4 and holds; per_head + famine 250 deaths 0/12, weights settle 3-8",
   "x4.md:INTERACTIONS (3): without body_mend a thinned fed town sits at body 0 for 8+ seasons"],"0-11",16,True,["x4.md:MAIN TABLE row 3"],[],FX,"DATA",
  "famine_loss 0 -> 250 with body_mend True; per_head masks it at weights <= 3.",1,co("B98.31"),["SWITCHES_body_mend"],False,"Defect row: ECONOMY-010.")
S("body_mend","body_mend True [SWITCH-ON]: hunger is a one-way ratchet while off; 6 of 12 micro towns sit at body 100 for 15 seasons with a full larder",
  "UNREACHED","settlements",["X4.body_mend","H-211","CP-T10-04"],["R"],"RAN",
  ["x4.md:E-1: body_mend 165 body.changed rises; E-3: bodies recover to 400-1000 in the combo vs 100 shipped; unblocks regrow (needs a FULL body)"],"0-11",16,True,["x4.md:MAIN TABLE row 4"],[],FX,"DATA",
  "body_mend False -> True, one line; B37p.05 sets it with recovery_step 50 and tend_share 0.5. No B98 row.",1,co("B37p.05"),[],False,"Defect row: ECONOMY-011.")
S("regrow_seasons","regrow_seasons [SWITCH-ON only at a realm-scale 4 or 8]: 1 or 2 give +38% realm population in one season (31 weight.changed)",
  "UNREACHED","settlements",["X4.regrow_seasons","H-49","B98.31 row 39"],["R"],"PARTIAL",
  ["x4.md:E-5 realm run gs1need season 0 only (x4/partial_gs1need_0.json): 31 weight.changed, cohort weight 82->113",
   "x4.md:E-3 micro (3,6): regrow 1 seed 0 grows 3->5, outgrows the 40-grain harbour, dies at tick 11; regrow 2: grows to 4, survives",
   "engine/season/data/fixtures.py:735-736 (cited by x4: sweep 0 / 1 / 2)"],"0",1,False,["x4.md:E-5","x4.md:MAIN TABLE row 5"],[],FX,"DATA",
  "Value 4 or 8 is Jordan's (a cohort is two heads at realm scale); never 1 or 2; only with per_head + famine + mend. B98.31 row 39 quotes 0/4/8, the fixture comment 0/1/2: two sweeps for one dial.",1,co("B98.31"),["SWITCHES_hunger_loss","SWITCHES_body_mend"],True,
  "Conflict row: ECONOMY-014. Only one realm season ran (killed at load).",nv=None)
S("wear_dwelling","Dwelling and garrison wear 10 [SWITCH-ON-AFTER a repair motive]: nothing reads a dwelling's condition, no repair is ever chosen",
  "UNREACHED","settlements",["X4.wear_per_season","H-307","B98.21"],["R"],"RAN",
  ["x4.md:E-3 dwell_wear: conditions 840 after 16 seasons; garrison condition reaches fortification_of, dwelling condition read by nothing (housing counts dwellings)"],"0-11",16,True,["x4.md:MAIN TABLE row 6"],[],"engine/season/rosters.yaml","NEW",
  "Wait for a repair motive (the need term reading a held condition.band_crossed) and H-307's condition-weighted capacity; else a silent monotone decline. Flipping blocks B98.21 (its STOPS IF a wear-0 kind differs).",None,co("B98.21"),[],False,"Defect row: ECONOMY-021.")
S("wear_draw","wear_draw True, pool 6, step 0.12 [SWITCH-ON]: wear drawn not fixed, mean kept (820/845 vs 840)",
  "UNREACHED","settlements",["X4.wear_draw","B98.23"],["R"],"RAN",
  ["x4.md:E-3 wear_draw (pool 6, step 0.12): harbour 820 / 845 after 16 seasons vs 840 fixed; reads 16"],"0-11",16,True,["x4.md:MAIN TABLE row 7"],[],FX,"DATA",
  "wear_draw False -> True with wear_draw_pool 6, wear_draw_ob_step 0.12; B98.23's probe picks a step from {0.06..0.24}: 0.12 is a member, not shown to be the one it picks.",3,co("B98.23"),[],False,"Defect row: ECONOMY-019. Also covers wear_draw_pool and wear_draw_ob_step (io_sites K8f.67/.68).")
S("lattice_coupling","lattice_coupling 250 + wound=True [NOT TESTED]: needs a broken Site for the pull; the realm run was killed",
  "UNREACHED","settlements",["X4.lattice_coupling","IN-35","B98.21"],["R"],"CLAIM",
  ["x4.md:MAIN TABLE row 8: NOT MEASURED (realm run killed at handback); needs wound=True (no Site starts broken)",
   "engine/season/hole_register.yaml:4949,4953,4968 (reopened by grep: lattice coupling hole row, reader matter.py::_lattice_strain)"],None,None,False,["x4.md:MAIN TABLE row 8","io_sites.md:K8f.65"],[],MT,"NONE",
  "Characterise at realm scale with wound=True before B98.21; also rupture_band reads only under non-zero coupling.",None,co("B98.21"),[],False,"No run reached it. Defect row: ECONOMY-020.",nv=True)
S("road_hazard","road_hazard on [SWITCH-ON-AFTER journeys exist]: the travel pass reads only travellers; realm journeys are ~0",
  "UNREACHED","settlements",["X4.road_hazard","H-541..545","B98.95"],["R"],"GREP",
  ["x4.md:MAIN TABLE row 9: code read matter.py:980; o7 S4 realm journeys ~0; scarce fixture 1-2 travel.ended in 6 seasons"],None,None,False,["x4.md:MAIN TABLE row 9"],[],MT,"NONE",
  "SWITCH-ON-AFTER journeys complete (B98.95 is BLOCKED, carrier: no cross-border journey completes, H-545).",None,co("B98.95"),[],False,"Defect row: ECONOMY-023.",nv=True)
S("route_pricing","route_pricing on [SWITCH-ON-AFTER journeys]: B98.27's rule needs executed moves to fall; 0 vs 0 cannot fall, so B98 ships nothing",
  "UNREACHED","settlements",["X4.route_pricing","CP-T10-01","B98.27"],["R"],"GREP",
  ["x4.md:MAIN TABLE row 10: no journey in the realm; effects_migration.py:185 (cited)","io_sites.md:K8f.277 route_pricing 'off' read 387 times a season (terrain_type_at role gated, o8 C-02)"],None,None,False,["x4.md:MAIN TABLE row 10"],[],"engine/season/loop/effects_migration.py","NONE",
  "Free once journeys exist; the plan's rule cannot read its own control.",None,co("B98.27"),[],False,"Plan-defect rows: ECONOMY-009. SEAMS-003 (gated roles).",nv=True)
S("arrival_report","arrival_report on [SWITCH-ON, free]: the pull side of migration; B98.25's rule needs an arrival Observation in two seasons, so ships nothing in the realm",
  "UNREACHED","settlements",["X4.arrival_report","H-327","B98.25"],["R"],"GREP",
  ["x4.md:MAIN TABLE row 11: only on travel.ended; scarce fixture 1-2 per 6 seasons, realm ~0 per o7; matter.py:96-109 (cited)"],None,None,False,["x4.md:MAIN TABLE row 11"],[],MT,"DATA",
  "arrival_report off -> on, one line (the destination knowledge row 20 needs); B98.25's rule (a) needs an arrival at some seed in two seasons.",1,co("B98.25"),[],False,"Plan-defect row: ECONOMY-008. Defect row: ECONOMY-024.",nv=True)
S("granary_seasons","granary_seasons 4 [KEEP]: sets the famine date (cliff at seasons 3-5); H-527's control arm (0) cannot run on the shipped realm",
  "HOLDS","settlements",["X4.granary_seasons","H-527","H-241"],["S"],"RAN",
  ["x4.md:E-2: build_realm(0, fixtures=REALM_FIXTURES.sweep('granary_seasons', 0)) then SeasonDriver raises Unspecified 'field_provisioning is on and no treasury the field reads holds one ration @H-241' (driver.py:198)"],"0",0,True,["x4.md:E-2","x4.md:MAIN TABLE row 12"],[],FX,"NONE",
  "Keep 4 (when the first famine falls is Jordan's content); flag that H-527's swept 0 point is unrunnable because REALM_SWEEP turns field_provisioning on.",None,[],[],True,"Defect row: ECONOMY-004. Realm famine clock: ECONOMY-001.")
S("weather_larder","season_factor_draw (ON) and larder_walk (through): the only shipped scarcity source and the only live relief [KEEP ON]",
  "HOLDS","settlements",["X4.larder_walk","X4.season_factor_draw","A4.S9"],["R"],"RAN",
  ["x4.md:MAIN TABLE rows 13-14: larder_walk the only automatic relief (g4 R3 cited); weather draw the only shipped source of scarcity (A4 RUN A control cited)"],"0",1,False,["x4.md:MAIN TABLE rows 13,14"],[],FX,"NONE","Keep ON.",None,[],[],False,"ECONOMY-060 holds the same weather finding.")
S("season_spell_draw","season_spell_draw (-1,0,+1) [SWITCH-ON]: a regional year-long pressure; B98.29's gate (4) cannot fire inside two seasons",
  "UNREACHED","settlements",["X4.season_spell_draw","R-27","B98.29"],["R"],"RAN",
  ["x4.md:E-3 spell (-1,0,1): deaths 2/12 vs 1/12, shortfalls 32 vs 27, reads 64","x4.md:LATE RESULT: no shortage before season 3 at seed 1"],"0-11",16,True,["x4.md:MAIN TABLE row 15"],[],FX,"DATA",
  "season_spell_draw () -> (-1, 0, +1), one line; B98.29 needs a territory short two consecutive seasons inside two seasons, so it ships nothing.",1,co("B98.29"),[],False,"Plan-defect row: ECONOMY-007. Defect row: ECONOMY-017.")
S("endurance_yieldscale","season_endurance 2 and territory_yield_scale (Feldmark) [KEEP 0 / ()]: endurance moves the ruled mean; yield scale is set by tensions, not by hand",
  "HOLDS","settlements",["X4.season_endurance","H-549","B98.28"],["S"],"RAN",
  ["x4.md:E-3 endur2: shortfalls 25 vs 27 (mean moves against H-549's ruled mean of one); tys075: 8/12 dead vs 1/12"],"0-11",16,True,["x4.md:MAIN TABLE rows 16,17"],[],FX,"NONE","Keep: a per-place endurance is unbuilt; the yield scale is a tensions card output.",None,[],[],False,None)
S("econ_absent","price_of/price_base/price_horizon, labour_mode, store_spoil, upkeep_lead, effect_rate_gain, craft, prologue, B39 world cards: no code at HEAD",
  "DEAD","settlements",["X4.absent","B98.33","B98.34","B98.35","B98.36","B98.37","B98.81"],["N"],"GREP",
  ["x4.md:MAIN TABLE rows 18,23,25,27: grep 0 hits; no economic verb is withheld; every economy verb is resolvable (python check)"],None,None,False,["x4.md:MAIN TABLE rows 18,23,25,27"],[],FX,"NONE",
  "Nothing to switch. B98.33/.35/.36 are BUILD flips on keys that do not exist; B98.34/.37/.81 are BLOCKED and agree.",None,co("B98.33","B98.35","B98.36"),[],False,"Defect rows: ECONOMY-050, ECONOMY-051.",nv=True)
S("transfer_dials","default_transfer_amount/default_store_kind/default_return_kind/stock_report [KEEP]: the claim-sourced transfer carries the claim's amount (35)",
  "HOLDS","settlements",["X4.transfer_dials"],["S"],"RAN",
  ["x4.md:E-4: transfer.made in 16 relief transfers carries amount 35, so the dial binds only non-claim moves; the formation and the score are the bottleneck"],"0-1",6,True,["x4.md:MAIN TABLE row 19"],[],FX,"NONE","Keep; not swept.",None,[],[],False,"Defect rows: CHOOSER-033, -034.")
S("need_term","Hunger switches alone relieve nobody (0 of 11 transfers reach the hungry town); with a person-side need term 16 are made",
  "UNREACHED","settlements",["X4.need_term","H-168","O7-D1"],["R","N"],"RAN",
  ["x4.md:E-4 scarce fixture (harness.scarce.governed, weight 4, hunger set ON, real chooser, seeds 0-1, 6 seasons): no term 0 transfers made (10 attempted); need weight 5: 6 + 10 made; weights 2/5/10 identical (saturates)",
   "x4.md:E-4 sensitivity: shipped hunger settings + need 5: 9/11 transfers made, town dies one season later at per_cohort"],"0-1",6,True,["x4.md:E-4","x4.md:MAIN TABLE row 26"],[],CH,"NEW",
  "Build the person-side need term (~40 lines, 04 C.3 conformant); ship together with the hunger set. Migration still refused (no destination known to the cohort).",40,co("B44.05"),[],False,
  "Scarce fixture, not the realm (realm arm killed after season 0). Defect rows: ECONOMY-029, CHOOSER-033.",scale=("subsystem","cross"))
S("ship_econ_micro","Economy ship-set (per_head + famine 250 + body_mend + spell + wear_draw + arrival_report) measured: 0 of 12 micro towns dead vs 1 of 12",
  "HOLDS","settlements",["X4.SHIP-SET"],["R","S"],"RAN",
  ["x4.md:SHIP-SET RECOMMENDATION: micro combo W3 D6, 12 seeds x 16 seasons: 0/12 dead (1/12 shipped, 9/12 winter alone), 83 shortfall reports, 0 invariant violations",
   "x4.md:INTERACTIONS (1)-(5): winter alone 9/12; regrow without famine overshoots and kills; famine without mend leaves towns at body 0; per_head masks famine at weights <= 3; regrow needs a FULL body"],"0-11",16,True,
  ["x4.md:SHIP-SET RECOMMENDATION","x4.md:E-3"],[],FX,"DATA","Turn on together; regrow only at 4 or 8 (Jordan); winter values only with the set. Micro-scale grade.",6,[],[],False,
  "MICRO (NOCHOOSE) world: not a realm grade. B98 flips one value at a time on two-season rules (ECONOMY-026); ECONOMY-027 records the same result.",scale=("slice",))
S("ship_econ_realm","Economy combined set at realm scale: NOT MEASURED; every realm run was killed (load 56-75 on 4 cores), one season of gs1need and a seed-1 control only",
  "GAP","settlements",["X4.realm"],["R"],"PARTIAL",
  ["x4.md:STATUS: EVERY REALM RUN WAS KILLED; no realm control, combined set, determinism or invariant result for the set is claimed",
   "x4.md:LATE RESULT realm control seed 1, 2 seasons: 0 deaths, 0 shortfalls, treasury grain 777->516, realm grain 2574->3106; transfer 43/8, exchange 37/0, requisition 0",
   "x4.md:E-5 gs1need season 0: 31 weight.changed"],"0-1",2,False,["x4.md:STATUS","x4.md:LATE RESULT","x4.md:E-5"],[],FX,"NONE",
  "Run the combined set on the realm (seeds 0-2, the realm's own famine date from season 3) before any B98 economy flip is judged; targeted pytest also killed unfinished (67 dots, no failure printed, no pass claimed).",None,[],[],False,
  "Related: ECONOMY-001 (treasury countdown), ECONOMY-004, ECONOMY-026.",scale=("subsystem","cross"))
S("b98_horizon","B98.25/.27/.29/.31 judge at two seasons but the shipped realm has no shortage before season 3, so their rules ship nothing",
  "PLAN-DEFECT","plan",["B98.25","B98.27","B98.29","B98.31"],["R"],"RAN",
  ["x4.md:RECEIPT 7 and LATE RESULT: realm control seed 1: shortfall observations 0 in seasons 0 and 1; o7 run: short 0,0,0,3,27 for seasons 0-4",
   "workplans/valoria_master_workplan_v12_part44_cont.md:31-40,50-58,72-82,91-104 (reopened: each rule reads two seasons, seeds 0-2)"],"0-1",2,True,
  ["x4.md:RECEIPT 7","x4.md:MAIN TABLE rows 2,10,11,15"],[],B,"CLOSE",
  "Judge on the realm at the horizon the source needs (or on the scarce fixture), or ship the micro-measured value with its measurement; rule (a) of each cannot read a control that is 0.",None,co("B98.25","B98.27","B98.29","B98.31"),[],False,
  "Rollup: defect rows ECONOMY-006, -007, -008, -009. B98.31's regrow sweep 0/4/8 vs H-49's 0/1/2 is ECONOMY-014.")
