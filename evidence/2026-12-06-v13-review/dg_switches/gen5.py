# part 5: social / epistemic / fieldwork (x5)
OP="engine/season/decision/options.py"
S("telling_hearers","telling_hearers seen_since_move [SWITCH-ON]: argue refusals -85%/-78%, resolved acts +24% at both seeds; the give/argue/challenge fan",
  "UNREACHED","social",["X5.telling_hearers","B11.08","H-270","H-322","B98.89"],["R","S"],"RAN",
  ["x5.md:2f/2m seed 0 (2 seasons): argue refused 264->39, tell.refused 30->0, lie refused 21->0, resolved 972->1201 (+24%), give executed first time (record.given 3), argument.won 26->36",
   "x5.md:2h seed 1: argue refused 213->46, tell.refused 50->13, resolved 995->1236 (+24%), named chain-1 claims 20->55, strife 13 vs 12 (+DA)",
   "x5.md:ATTRIBUTION (telling_hearers alone, seed 0, 1 season): every formation count identical to the pair's season 1, so the whole gain is the hearer half"],
  "0-1",2,True,["x5.md:THE TABLE telling_hearers","x5.md:2f","x5.md:2m"],[],FX,"DATA",
  "telling_hearers known -> seen_since_move, one line (fixtures.py:1231; read options.py:421,480,1752). Pair it with O4 D4's 3-line refusal-memory fix or the freed scenes go to conspire (212/161 vs 130/99 attempted/refused).",1,co("B98.89"),[],False,
  "Defect rows: CHOOSER-012, SOCIAL-008 (speak forms 54 vs 27, all unheard). 0 invariant violations, 0 deaths, determinism checked.")
S("said_slant","said_slant unshared_first [KEEP-OFF]: moves no traffic, two-hop chains read 0 at seeds 0 and 1",
  "HOLDS","epistemics",["X5.said_slant","H-196","08_FI_02","B98.89"],["R"],"RAN",
  ["x5.md:2f seed 0 two seasons: two-hop chains 0 (control {0: 12,623, 1: 22} vs arm {0: 13,301, 1: 17}); news.told doubled 9->19 but named chain-1 claims did not rise",
   "x5.md:2h seed 1: two-hop 0 again (arm {0: 14,942, 1: 55}); hashes differ so the slant moves content, not traffic",
   "engine/season/data/fixtures.py:1213 (reopened: said_slant 'newest', sweep newest/valence/unshared/unshared_first)"],"0-1",2,True,["x5.md:THE TABLE said_slant","x5.md:2f","x5.md:2h"],[],FX,"NONE",
  "Keep newest; the binding attrition is witness.py's already-held dedup against the reach broadcast (O4 P2's missing mouth), a ~40-line build at epistemic._ch_reach (uncarried).",None,[],[],False,"08_FI_02's own falsifier holds. Defect rows: EPISTEMIC-001, EPISTEMIC-003.")
S("b9889_bundle","B98.89 bundles telling_hearers with said_slant behind a two-hop gate that reads 0 at seeds 0 and 1, so it flips neither",
  "PLAN-DEFECT","plan",["B98.89","B11.85","E-14"],["R"],"RAN",
  ["x5.md:2f/2h: gate (two-hop chains >= 1 held after two seasons) = 0 at seed 0 and seed 1; the hearer half works at both seeds (+24% resolved)",
   "workplans/valoria_master_workplan_v12_part44_cont2.md:304-314 (reopened: 'two settings, one commit', condition two-hop chains above 0 at two of seeds 0-2)"],"0-1",2,True,
  ["x5.md:2h VERDICTS","x5.md:RECEIPT 6"],[],C,"CLOSE","Split B98.89: flip telling_hearers alone (one line) unconditionally on its own measured reading; leave said_slant behind the gate.",1,co("B98.89"),["SWITCHES_telling_hearers"],False,
  "Two of three seeds can no longer pass the gate.")
S("notice_arm","notice_arm on at notice_ob plain [SWITCH-ON, Jordan's magnitude]: co-present bystanders miss 56-60% of non-public deeds; knowledge -36..-57% a season",
  "UNREACHED","epistemics",["X5.notice_arm","H-496","B98.18","B98.19"],["R"],"RAN",
  ["x5.md:2e plain seed 0 (1 season): draws 1,511, Failure 67%, covert 91% missed vs open 67%; claim.deposited 4,897 vs 10,320, persons at 5+ scars 41 vs 82, 0 invariant violations",
   "x5.md:2a routine: Failure 83% of draws, fails B98.19's 80%-dominance bound; deposits 4,456 vs 10,320 (-57%)",
   "x5.md:2h seed 1 plain: Failure 61%, deposits 5,048 vs 7,882 (-36%); 2l ship-set A seed 0: lost challenge/accept/issue (4->1, 1->0, 2->0), seed 1 not"],"0-1",1,True,
  ["x5.md:THE TABLE notice_arm","x5.md:2a","x5.md:2e","x5.md:SHIP-SET RECOMMENDATION"],[],FX,"DATA",
  "notice_arm off -> on, notice_ob routine -> plain; the ordering (covert < open, presence < report) works as written. B98.19's rule picks plain on what ran; gates 2 and 4 of B11.67 not run. Whether a realm this blind is the game is content.",2,
  co("B98.18","B98.19"),[],True,"Defect rows: EPISTEMIC-007, SOCIAL-027. Seeds 0-1 only (B98 gates name 0-2).")
S("crisis_arm","crisis_arm drawn at crisis_obstacle plain [SWITCH-ON]: the silent rule arm moved 6 convictions with no Event; drawn emits 8-12 conviction.moved",
  "UNREACHED","characters",["X5.crisis_arm","H-472","B98.12"],["R"],"RAN",
  ["x5.md:2d control seed 0, 2 seasons: _conviction_crisis asked 484 times, 6 persons' convictions changed, 0 conviction.moved Events",
   "x5.md:2h drawn/routine: 8 crisis rolls in season 2 -> 8 conviction.moved (bands F3 P1 S3 O1); plain: 8 moved, 7 persons; seed 1 shipA: 12 rolls, 8 persons moved (rule arm moved 0)",
   "engine/season/loop/resolve.py:1158-1300 (cited by x5, drawn requires crisis_obstacle else raises at :1263-1265; not reopened)"],"0-1",2,True,
  ["x5.md:THE TABLE crisis_arm","x5.md:2d","x5.md:2h","x5.md:2j"],["V4:PARTIAL (the silent writer CONFIRMED: conviction_after_crisis writes p.conviction at arm rule with no Event)"],RS,"DATA",
  "crisis_arm rule -> drawn, crisis_obstacle None -> plain (lowest passing level; routine also passes). B98.12's STOPS IF (harness readers of Event.degree; _refuse_after_the_fact) was not checked here and must be before the flip. Does not relieve scar saturation (82/86 stay at 5+).",2,
  co("B98.12"),[],False,"Defect rows: EPISTEMIC-013, SEAMS-012, EPISTEMIC-012. First observable in season 2; seed 1 seeds 2-3 of the probe not run.")
S("npc_decider_proceeding","npc_decider_roles += social_contest.proceeding [KEEP-OFF]: NPCs concede by lot (6 concessions with nothing behind them) until cells exist",
  "UNREACHED","social",["X5.npc_decider_roles","B98.90","IS-B2-CHAR-02"],["R"],"RAN",
  ["x5.md:2c seed 0, 1 season: 71 NPC-decider calls inside 52 sittings; moves argue 51, rest 12, concede 6, press 2; hashes move; won 15 vs 16, lost 26 vs 25",
   "engine/season/seam/wrappers/sigma.py:2209-2256 (cited by x5: _npc_decider prices over keys with no CHOICE_RANGES row, so pursuit is 0 and the keyed draw picks; replaces the policy's grudge term)"],"0",1,True,
  ["x5.md:2c","x5.md:THE TABLE npc_decider_roles"],[],"engine/season/data/verbs.py","NEW",
  "Loader edit (hearing_move and argument_ground into CHOICE_RANGES, admitted in _check_choice_cells) AND authored cells (CHAR content, Jordan's), then flip; B98.90 BLOCKED agrees.",None,co("B98.90"),[],True,"Defect rows: SOCIAL-014, CHOOSER-026. O8 F-05.")
S("sitting_exchanges","sitting_exchanges 1 [ON already, realm-inert]: read only for bench/declared closes; the realm reaches only hearers closes",
  "HOLDS","social",["X5.sitting_exchanges"],["N"],"RAN",
  ["x5.md:2b inert bundle (fault_step minor, sitting_exchanges 0, self_told_floor 0.5): hash 07563b79 = baseline; 52 sittings all conversation (44) / rally (8)",
   "engine/season/seam/wrappers/sigma.py:1772 (cited by x5: sole reader _rite_of)"],"0",1,True,["x5.md:THE TABLE sitting_exchanges"],[],SIG,"NONE","Already ON; inert until a bench/declared sitting runs.",None,[],[],False,"Hash-equal reverse test.")
S("hearing_settings","fault_step minor and HEARING_SETTINGS (6) [SWITCH-ON-AFTER hearings are reached]: no realm rite lists a fault; the hearing half never resolves",
  "UNREACHED","social",["X5.fault_step","X5.HEARING_SETTINGS","B98.90","B98.96"],["R"],"RAN",
  ["x5.md:2b inert bundle: fault_step minor hash-equal, 0 faults recorded (proceeding.py:316,921-927; arrangements.yaml:157-158,218 only inquisition/default list faults)",
   "x5.md:THE TABLE HEARING_SETTINGS: speak 27-54 formed all speech.unheard, determine/interrogate/open_case 0"],"0",1,True,["x5.md:THE TABLE fault_step, HEARING_SETTINGS"],[],SIG,"NONE",
  "Then fault_step minor (Jordan to size); evidence_cap B98.96 BLOCKED. Needs a docket supply to hearings (SC-06, H-270/H-322).",None,co("B98.90","B98.96"),[],False,"Defect rows: SOCIAL-007, SOCIAL-016, SOCIAL-008.")
S("proceeding_settings","PROCEEDING_SETTINGS (54) [KEEP ON]: live, they make a realm argument harder to win (arguer win share 39% vs 49% at control)",
  "HOLDS","social",["X5.PROCEEDING_SETTINGS","B24p.23","B98.87"],["R"],"RAN",
  ["x5.md:2i liveness ablation (15 B24p.04 values back to control, seed 0, 1 season): argument.won 20 vs 16, lost 23 vs 25, pursuit.moved 16 vs 11, one more strife code (PC); 0 invariant violations"],"0",1,True,
  ["x5.md:2i","x5.md:THE TABLE PROCEEDING_SETTINGS"],[],SIG,"CUT","Keep the values (assumption-grade, Jordan's to correct); cut 4 unread host names (start_step, presume_step, strain_fade, recuse_at) from the module tuple (CONVENTION, ~2 lines).",2,[],[],False,"Defect rows: SOCIAL-006 (HOLDS), SOCIAL-015.")
S("bears_hook","Argument-topic reader (bears = {}) [SWITCH-ON-AFTER world_q.matter_bears]: consumer live, bounded ~15% of realm verdicts at seed 0",
  "UNREACHED","social",["X5.bears","B27.05","O3.SC-08"],["R"],"RAN",
  ["x5.md:2g synthetic +-0.6 profile: 98 _Sitting builds, argument.won 16=16 lost 25=25; upper bound (all interests +1): won 22 vs 16, lost 19 vs 25, 6 of 41 verdicts flip, win share 39->54%",
   "engine/season/seam/wrappers/sigma.py:1998 (cited: bears assigned once as {})"],"0",1,True,["x5.md:2g","x5.md:THE TABLE argument topic reader"],["V4:PARTIAL (bears={} zeroes want/hold; bond remains)","V4:CONFIRMED (topic unread by _argued)"],"engine/season/queries/world_q.py","NEW",
  "Build world_q.matter_bears (~35 lines; faction/creed->tag mapping is Jordan's content) consumed at sigma.py:1998; build _argued's topic half first (a won argument moves ALL held pursuits).",35,co("B27.05"),[],True,"Defect rows: SOCIAL-011, SOCIAL-012, EPISTEMIC-022.")
S("teller_weighting","Teller weighting (told_weight, rank_/regard_/record_gain 0.5) [ON already, reach ~0]: acts on 14-55 named-teller claims, 0.1-0.4% of hearsay",
  "UNREACHED","epistemics",["X5.teller_weight","O4.P2"],["R"],"RAN",
  ["x5.md:THE TABLE teller weighting: chain claims held 14-55 per realm; rises with telling_hearers (seed 1 20->53)"],"0-1",2,True,["x5.md:THE TABLE teller weighting"],["V4:CONFIRMED (told_by chains {0: 9088, 1: 20} of 9,108)"],"engine/season/queries/person_q.py","NEW",
  "Build the reach mouth at epistemic._ch_reach + witness told deposit (~40 lines, uncarried).",40,[],[],False,"Defect rows: EPISTEMIC-001, EPISTEMIC-004.")
S("tie_gain","tie_gain 0.5 [DEAD: no Fixtures key, no tied()]: B98.47 flips a setting B25.20 has not built",
  "DEAD","epistemics",["X5.tie_gain","B25.20","B98.47"],["N"],"GREP",
  ["x5.md:0 Static: git grep -c tie_gain -- *.py *.yaml hits hole_register.yaml only; cmd: grep -rn tie_gain engine modules (non-hole_register) -> 0 (reopened)"],None,None,False,["x5.md:rows 1 tie_gain","x5.md:THE TABLE tie_gain"],[],FX,"NONE",
  "Ordering: B98.47 waits on B25.20 (a tie weighs the teller, behind tie_gain at 0).",None,co("B98.47","B25.20"),[],False,"Plan row, not a defect in code.",nv=True)
S("window_responses","window_responses: no table, no loader, no reader; the setting is a docstring (decision/decider.py:52)",
  "DEAD","massbattle",["X5.window_responses","B20.19","B98.44"],["N"],"GREP",
  ["x5.md:git grep window_responses -- *.py *.yaml *.json -> 1 docstring hit; cmd: grep (reopened) -> 1 hit"],None,None,False,["x5.md:rows 1","x5.md:THE TABLE window_responses"],[],"engine/season/decision/decider.py","NEW",
  "B20.19 builds table + loader + commander decider and CHAR authors rows; B98.44 BLOCKED (content) agrees.",None,co("B98.44","B20.19"),[],False,None,nv=True)
S("told_inputs_absent","telling_privacy 0, self_told_floor 0, record_concluders 0 [inert: their inputs never exist in realm play]",
  "UNREACHED","epistemics",["X5.telling_privacy","X5.self_told_floor","X5.record_concluders","H-197","H-483","B98.94"],["N"],"RAN",
  ["x5.md:2b: self_told_floor 0.5 hash = baseline, 0 told self: claims; telling_privacy: all 17-22 tellings carry in_confidence (always False), 0 circles",
   "x5.md:2j: held told concluded: claims 0 at seeds 0 and 1 (2 seasons) though conclusion.reached fires 23-24 times"],"0-1",2,True,["x5.md:2b","x5.md:2j","x5.md:THE TABLE"],[],FX,"NONE",
  "Keep all three at 0; ship self_told_floor 0.5 only when told self-claims exist (B98.94 STOPS IF), record_concluders when a conclusion is passed on. Not run: record_concluders 1.",None,co("B98.94"),[],False,"Defect rows: EPISTEMIC-006 (no confidence made or broken).")
S("small_keeps","ledger_cap 3200, scar_excludes_actor False, Overwhelming == Success finding row [KEEP]: each measured or read and left",
  "HOLDS","epistemics",["X5.ledger_cap","X5.scar_excludes_actor","H-326"],["N"],"RAN",
  ["x5.md:2k ledger_cap 100 (seed 0, 1 season): median 100 = cap, candidates -38%, 0 invariant violations; shipped 3,200 never binds in two seasons (binds ~season 25)",
   "x5.md:rows 1: scar_excludes_actor False is the premise-sane arm (fixtures.py:967-977); Overwhelming row KEPT as ruled (H-326, K1 killed the one-row edit; rosters.yaml:4407-4426)"],"0",1,True,["x5.md:2k","x5.md:rows 1"],[],FX,"NONE","Keep.",None,[],[],False,"SOCIAL-032 (Overwhelming == Success) is KILLED; EPISTEMIC-008/-021 live on the same facts.")
S("no_switch_surfaces","interrogate/pardon formation and the explain surfaces are not switches: no prisoner supplier, pardon formed on faction Propositions, no consumer outside tests",
  "HOLDS","governance",["X5.interrogate","X5.pardon","X5.explain","G1.J3","G1.J4"],["N"],"PARTIAL",
  ["x5.md:rows 1 (cited g1.md:32,72,77; o4.md X1/X2, not re-run): interrogate formed 0 fired 0 (no detainee); pardon = data edit referent_class Detainee; explain(stance) ~2% of the deciding value"],None,None,False,["x5.md:rows 1","x5.md:THE TABLE"],[],"engine/season/verb_table.yaml","NONE",
  "No switch exists; pardon is a data edit, interrogate waits on a prisoner supplier + B25.10, explain on the port surface (B41).",None,[],[],False,"Defect rows: SOCIAL-039, CHOOSER-043.")
S("said_choices","said_choices (B98.17) was not run by x5: tellings are 6-18 a season",
  "GAP","epistemics",["X5.said_choices","B98.17","B11.10"],["R"],"CLAIM",
  ["x5.md:THE TABLE said_choices: NOT RUN"],None,None,False,["x5.md:2j","x5.md:THE TABLE said_choices"],[],FX,"NONE","Measure when tellings are frequent enough to read.",None,co("B98.17"),[],False,"x5 calls B98.17 BLOCKED; the position table says BUILD (flip) (part44.md:450, reopened). Rule: smallest of {2,3} with k>=1 off-top tells.",nv=True)
S("ship_x5_b","Social ship-set B (telling_hearers + crisis_arm drawn/plain) measured: resolved +24% at both seeds, refusals -27/-33%, 0 deaths",
  "HOLDS","social",["X5.SHIP-SET B"],["R","S"],"RAN",
  ["x5.md:2m seed 0 (2 seasons): resolved 1,201 vs 972, refusals 446 vs 612 of 1,352, argue refused 39 vs 264, give executed, strife 12=12; seed 1: resolved 1,232 vs 995, 11 conviction.moved (7 persons), strife +DA",
   "x5.md:2m cost: freed scenes re-spent on conspire 212/161 vs 130/99 and 157/128 vs 116/92 attempted/refused (D4)"],"0-1",2,True,["x5.md:2m","x5.md:SHIP-SET RECOMMENDATION"],[],FX,"DATA",
  "Ship telling_hearers seen_since_move + crisis_arm drawn + crisis_obstacle plain; pair with O4 D4's 3-line fix (admission_weight on the total, choose.py:626-628).",3,co("B98.12","B98.89"),["SWITCHES_telling_hearers","SWITCHES_crisis_arm"],False,
  "Realm, seeds 0-1, 2 seasons; determinism: season-1 hashes equal sibling arms where the differing switch cannot act.",scale=("slice","cross"))
S("ship_x5_a","Social ship-set A (B + notice_arm plain): knowledge halves, seed 0 loses the duel loop (challenge 5->0, accept 2->0) and six executed verbs, seed 1 loses none",
  "HOLDS","social",["X5.SHIP-SET A"],["R"],"RAN",
  ["x5.md:2l seed 0 (2 seasons, run twice identical 66bacb37/73ef3691): resolved 1,225 vs 972, claim.deposited 11,175 vs 21,216, ledger median 161 vs 261, verbs executed 21 vs 26 (lost accept, challenge, construe, issue, tend, train)",
   "x5.md:2l seed 1: resolved 1,281 vs 995, 12 conviction.moved, verbs executed 27 vs 25, tenure.closed 1 vs 3"],"0-1",2,True,["x5.md:2l"],[],FX,"NONE",
  "Jordan's option (content): add notice_arm on at plain to set B; the mechanism is correct, whether a realm this blind is the game is a content call. Direction inconsistent across the two seeds, n small.",None,[],[],True,"Realm, 2 seasons.",scale=("slice","cross"))
