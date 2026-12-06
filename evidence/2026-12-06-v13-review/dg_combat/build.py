import json
OUT="/tmp/claude-0/s/820534643000/scratchpad/digest/COMBAT.jsonl"
rows=[]
BAD=[]
WP="workplans/valoria_master_workplan_"
def ev(grade,cites,seeds=None,seasons=None,control=False):
    return {"grade":grade,"cites":cites,"seeds":seeds,"seasons":seasons,"control":control}
def fx(form,text="",est=None,grounded=False):
    return {"form":form,"text":text,"est_lines":est,"grounded":grounded}
def row(title,kind,sub,scale,premise,ners,evidence,sources,verified_by,owner,layer,fix,carrier,dependencies,saliency,needs_jordan,notes=None,status="OPEN",nv=None,**extra):
    r={"id":"COMBAT-%03d"%(len(rows)+1),"cat":"COMBAT","title":title,"kind":kind,"subsystem":sub,"scale":scale,"premise":premise,"ners":ners,
       "evidence":evidence,"sources":sources,"verified_by":verified_by,"status":status,"owner":owner,"layer":layer,"fix":fix,"carrier":carrier,
       "dependencies":dependencies,"saliency":saliency,"needs_jordan":needs_jordan,"notes":notes}
    if nv is None: nv = evidence["grade"] in ("GREP","CLAIM")
    r["needs_verification"]=bool(nv)
    r.update(extra)
    if len(title)>120: BAD.append((r["id"],"title",len(title)))
    if notes is not None and len(notes)>300: BAD.append((r["id"],"notes",len(notes)))
    if len(fix["text"])>400: BAD.append((r["id"],"fix",len(fix["text"])))
    rows.append(r); return r["id"]

# ---------------------------------------------------------------- HOLDS: module / season / adapter / dice / characters / threadwork
row("HOLDS: the personal-combat module resolves well: mirror 52/48 at n=300, monotone in endurance, skill and kit, swap flips",
 "HOLDS","combat",["subsystem"],["PC-1","FEUD.L7"],["N","S"],
 ev("RAN",["modules/combat/fight.py:313 (entry combat.fight; references/module_contracts.yaml:85)",
  "cmd: python scratchpad/a3/pc_module.py (module entry called directly, 300 fights per cell, keyed seeds H2('a3',i)): mirror end4/end4 A loses 156 vs B 144 = 52%/48% inside +-5.8%",
  "p1_A3.md:29 (end 4v2 weaker loses 201/300; swapped 2v4 211/300; skill 5v2 A loses 51/300, 2v5 239/300; undecided 0-3% at default)",
  "o5.md:PC-01 (every field the host fills is read: fight.py:192-236 _combatants; carried :223, pool_addends :220, decisiveness :299)",
  "c_feud.md:L7 (module mirror 52/48 cited as p1_A3's, not re-run)"],None,None,True),
 ["p1_A3.md:PC-1","o5.md:PC-01","c_feud.md:STEP 5 L7","p1_A5.md:175 (RETAIN)"],["KS-C:PC-1b kit row CONFIRMED (separate claim)","K1:not contested"],
 None,"2; 04 §A.2 adapter row + holonic §43/§45 (typed in/out, no state): conforms",fx("NONE"),[],[],"RETAIN",False,
 "Controls: mirror and swap pass; no-difference scores 0v0/3v3 near even. Kit choice is NOT sound (COMBAT-013). Mortal draw keyed per act.")

row("HOLDS: at season scale a fight has graded outcomes, ~10% lethality at equal stats, a real yield exit, lasting wounds, growth and closed seats",
 "HOLDS","combat",["subsystem","cross"],["PC-2","PC-1","XS-1"],["N","R","S"],
 ev("RAN",["cmd: python scratchpad/a3/pc_season.py 40 (hand-built fight through real SeasonDriver.resolve in probes.tiny_world, n=40 per cell): equal End 4: both survive 36/40, B dead 3, A dead 1, yields 23/40",
  "p1_A3.md:52 (End 6 v 2: weaker dies 14/40, stronger 0/40; swapped 12/40 vs 0/40)",
  "o5.md:PC-17 (R1: p_npc_010 body 1000 -> 209, ceiling 499 after two duels; deaths close seats via tenure.closed; body read by decision/budget.py:66, seam/wrappers/sigma.py WOUNDS, loop/matter.py:803)",
  "o5.md:PC-18 (capability.raised on both duellists; _grown shares raised_capability with _eff_train)",
  "o5.md:R5 (400 module fights: all four endings felled/yielded/prevailed/undecided occur)"],"0-2",2,True),
 ["p1_A3.md:PC-2,XS-1","o5.md:PC-17,PC-18,R5","p1_A5.md:G2 line 82","ks_c.md:PC-2"],["KS-C:PC-2 CONFIRMED","K1:H-263 text stale KEPT small"],
 None,"2; 04 §A.2 loop/resolve (ACTS rows through the gate); §C.2 write gate",fx("NONE"),[],[],"RETAIN",False,
 "The upward hand-off (body, ceiling, capability, death, seats) works; the lateral and downward ones are COMBAT-022..032. H-263/H-350 row text is stale (COMBAT-014/015).")

row("HOLDS: the combat seam adapter, mortal draw, stakes branch and display estimators are sound (o5 WORKS sites, grouped)",
 "HOLDS","seams",["subsystem"],["PC-01","PC-03","PC-06","PC-09","PC-11","PC-13","PC-14","PC-16"],["S","N"],
 ev("RAN",["engine/season/seam/wrappers/combat.py:332-409 (combat_input: ends/kits/short/scores/addends/decisiveness fill and vary; R4 20 records)",
  "o5.md:PC-09 (carried wound reaches the sampler: p_npc_010 believed odds 0.40 -> 0.217 after his wound; one ladder: _carried_of and _mortal_operands charge the band once, combat.py:207-209)",
  "o5.md:PC-11/R5 (mortal draw: at death terms 162 of 283 fellings die, 121 spared; at blood 1 of 15; key per seed,tick,pid,cause combat.py:240)",
  "o5.md:PC-03,PC-06 (opposition_rate None 20/20, one owner; DUEL_TERMS closed set checked at every duel_terms_of)",
  "c_feud.md:R4 (a challenge payload stakes: death reaches the module: B died 9/10 in every arm)",
  "o5.md:PC-13,PC-14,PC-16 (display estimate has 0 NPC-season callers by design; scene_outcome one owner; uniform seam signature stated)"],"0",2,True),
 ["o5.md:PC-01,03,06,09,11,13,14,16 + R4,R5","c_feud.md:R4"],[],None,"2; 04 §A.2 adapter row (projection -> typed record; writes nothing); §C.12 draw row",fx("NONE"),[],[],"RETAIN",False,
 "Sound as read; the defects at this seam are COMBAT-034 (unreached fields), COMBAT-040 (sampling cost) and CHOOSER-041 (stakes chosen by nobody, still None in 11/11 Records).")

row("HOLDS: a fight's body, capability, capture, tending, scar and trail outputs are written and read by real consumers (o5 WORKS sites)",
 "HOLDS","combat",["subsystem","cross"],["PC-17","PC-18","PC-21","PC-25","PC-26","PC-31","PC-32","DEC-02"],["N","R","S"],
 ev("RAN",["engine/season/loop/effects_combat.py:66-243 _eff_kill (body, exists + death_subjects cascade, body_ceiling), :271-295 _grown, :431-490 _eff_capture, :963-996 _eff_tend, :998-1033 _eff_train",
  "o5.md:PC-26 (capture 0 in 2 seasons, 7 over 3 seeds x 4 seasons per H-264; consumers world_q.restrained read it: a prisoner cannot move, migrate or be mustered)",
  "o5.md:PC-25 (_scar_witnesses fires scar.taken on 3-4 witnesses per duel; reads the VERB's alignment not the result)",
  "o5.md:DEC-02 (challenge stance term has the right sign: 381 scorings over 60 pairs, positively regarded pairs score -25.8/-16.1/-7.9)",
  "o5.md:PC-21 (fell_to_hand read by person_q.py:477 deed_doer; scene shape read by harness/chronicle.py:186-190)"],"0",2,False),
 ["o5.md:PC-17,18,21,25,26,31,32,DEC-02","p1_A3.md:XS-1"],[],None,"2; §C.2 write gate; §A.2 loop/encounter",fx("NONE"),[],[],"RETAIN",False,
 "scar.taken reads the verb not the result (a killing and a yield under one verb scar alike): minor, no fix proposed (o5 PC-25). Challenge magnitude is hundredths of a 25-point scale against draw noise (o5 DEC-02; K1 #2).")

row("HOLDS: the one dice sampler equals its closed form within 0.006, shifts the mean not the obstacle, and is monotone and bounded",
 "HOLDS","combat",["engine"],["SG-1","SG-A.4"],["S","N"],
 ev("RAN",["engine/dice_engine/sigma_leverage.py:195 net_boost, :364 band_odds; engine/dice_engine/dice_engine.py continuous_engine_sample",
  "cmd: python scratchpad/a3/dice.py (N=20,000 per cell via modules.combat.core.resolve): band_odds vs empirical e.g. pool3/ob3 F .903/.904, P .075/.074, S .021/.022; all 10 cells within 0.006",
  "p1_A3.md:71 (monotone over leverage -3..6, pool .5..10, ob 1..10; net_boost saturates 1.5 -> 1.583, 3 -> 2.004, 10 -> 2.078; sub-1D pool .5 ob 2 F .999; pool 0 F 1.0)",
  "o5.md:R6 (core.resolve pool 8, 4,000 draws: -0.25 sigma moves the mean net 3.175 -> 2.614 with Ob unchanged)",
  "g6.md:SG-A (4) (the season reads net_boost/record_odds seam/wrappers/sigma.py:31,:1214; no caller of eff_ob et al.)"],None,None,True),
 ["p1_A3.md:SG-1","o5.md:DICE-01,R6","g6.md:SG-A(4)"],["KS-C:SG-1 (Ob-shift part) CONFIRMED"],None,"2 substrate (engine/ names no subsystem)",fx("NONE"),[],[],"RETAIN",False,
 "One sampler serves duel exchange, mortal draw, mark, crisis, social roll and field roll. It is NOT the sampler threadwork rolls (COMBAT-051).")

row("HOLDS: 'pool 3 vs Ob 3 fails 90.3%' is the engine's calibrated scale, not a legibility defect (do not re-raise)",
 "HOLDS","combat",["engine"],["SG-1"],["E"],
 ev("RAN",["p1_A3.md:72 (pool3/ob3: F .903, S .021, O ~0; mean net 1.2 vs obstacle 3, MU_PER_DIE 0.4; a reader of 'pool 3 vs obstacle 3' expects a coin flip)",
  "hole rows H-420/H-421 (pool_add and floor; named by p1_A3 as the scale)"],None,None,False),
 ["p1_A3.md:SG-1"],[],None,"2 substrate",fx("NONE"),[],[],"RETAIN",False,
 "Classified DELIBERATE: odds are the calibrated scale (H-420/H-421). Legibility departure on pool = Ob only; the display odds come from band_odds, so a player sees the dealt odds.")

row("HOLDS: the live scar and crisis loop carries the conviction premise; the conviction oracle is not reached by any season",
 "HOLDS","characters",["subsystem"],["CH-1"],["N","S"],
 ev("RAN",["engine/season/loop/resolve.py:995 _scar_witnesses (scar.taken 484 events in 2 seasons, seed 0; every one of 86 persons' scar dict populated)",
  "p1_A3.md:127 (conviction_spread --words: honour leans toward accept +0.93 and fight +0.93, so duellists are the honour-minded; signature_breaks 13 of 15 pursuits, 45 clauses = known B10.17)",
  "p1_A3.md:128 / g6.md:R3 (sys.modules after a season holds no systems.characters, systems.threadwork or fieldwork knots)",
  "trace/fields.tsv Person.scar (writers resolve.py:1132/1111 via the gate; Person.conviction written at boot and by _conviction_crisis/_drawn_crisis)"],"0",2,False),
 ["p1_A3.md:CH-1","g8.md:conviction row (line 33)","o5.md:PC-25"],["KS-C:CH-1 CONFIRMED (collision with B25)"],None,"2; 04 §C.2 gate",fx("NONE"),[],[],"RETAIN",False,
 "The oracle's disposal is COMBAT-059 (conflict) / HYGIENE-049. Live scar uniformity across persons is COMBAT-062.")

row("HOLDS: the threadwork oracle is correct for scale order and cost, and the premise is ruled in scope (ED-WR-0010); no false N-line",
 "HOLDS","characters",["subsystem","cross"],["TW-B","TW-1","NERS:N"],["N","R"],
 ev("RAN",["systems/threadwork/sim/operations.py attempt_weaving (g6 R1 r1_oracle.py, n=400 per cell, realm persons' pools; p_npc_075 pool 15 P(Failure) .05/.17/.34/.69 by scale; mean cost -0.09/-1.23/-1.42/-2.79)",
  "p1_A3.md:134 (spirit 3 / 6 ts 60: Object Overwhelming 154/200, Structural Failure 125/200; monotone in scale for cost and failure)",
  "g6.md:cut table (registers/editorial_ledger_wr_archive.jsonl ED-WR-0010 RULED 2026-09-15 'threadwork IS in scope'; miraculous_event has no code and its contract trigger IS a thread operation, references/module_contracts.yaml:780-799)",
  "g6.md:canon guard P-03 (sensitive/non-sensitive asymmetry carried by B35.08/.17; reach 4 of 86 persons at TS>=30)"],"0",1,True),
 ["p1_A3.md:TW-1","g6.md:TW-B,cut table","o5.md:TW-01"],["KS-C:TW-1 deferral confirmed"],None,"2 (module reached by composition once B35.05 lands)",fx("NONE"),["B35 (workplans/valoria_master_workplan_v12_part36.md; spine B35.05 relocation)"],[],"RETAIN",False,
 "A CULL of the threadwork premise is overruled before it is proposed (CLAUDE.md §0). The defects are COMBAT-042..050, 054; the oracle is UNREACHED in the season (COMBAT-044).")

row("HOLDS: deliberate departures not to re-raise: grievance does not fade, absent kin hear only by tell, fight is context-gated, plot is seat-holder-only",
 "HOLDS","combat",["subsystem"],["FEUD.L3","FEUD.L11","FEUD.L4"],["N","S"],
 ev("RAN",["c_feud.md:R1 (+40 seasons, w.tick += 40: every grievance and regard reading identical, C/honour 0.314 -> 0.314; _deed_grievance docstring 'no fade is decided here', #453 R-9(a); g2 R-FADE)",
  "c_feud.md:R4 (absent kin D holds no person.died claim 9/9: A-33, route: tell)",
  "c_feud.md:R2 (fight formed 0 on A: violence-context decline, ED-IN-0337 deliberate, H-264 known)",
  "c_feud.md:R2 (conspire formed 0 even with A seated: a plot's occasion is a seat-holder read below 0, world_q.plot_targets docstring)"],"0",3,True),
 ["c_feud.md:STEP 7 'Not specced'","g2.md:M2/R-FADE","p1_A3.md:PC-3"],[],None,"2",fx("NONE"),[],[],"RETAIN",False,
 "Plot-as-political-only is [GENRE] for a private feud and the plot-never-forms cause was NOT isolated (c_feud R2); see GOVERN-042. The two-counting-rules defect between regard and grievance (o4 D3-b) is not this row's.")

row("HOLDS: the duel chain forms and executes from authored disputes: challenge 28 formed/9 attempted/9 executed, 0 refused; a 3-5 person feud web",
 "HOLDS","combat",["subsystem"],["PC-3","FEUD.L5","FEUD.L7"],["R","N"],
 ev("RAN",["x_registers.md:APERTURE 4 0 (challenge formed 28 attempted 9; accept executed; fought fields 0)",
  "p1_A3.md:62,123 (realm seed 0, 2 seasons: challenge 5, accept 2, fight 0, capture 0; seed 1: 3 challenges, 0 accepts; the same five-person web at both seeds, authored by disputes_held)",
  "o5.md:PC-27,PC-28 (challenge/accept rows execute; 5 Records)","c_feud.md:R3 (L5 challenge executes; accept forms on the held Record)"],"0-2",4,False),
 ["p1_A3.md:PC-3","o5.md:PC-27,28","c_feud.md:R3","x_registers.md:APERTURE"],["KS-C:PC-3 confirmed (consequence side)"],None,"2",fx("NONE"),[],[],"RETAIN",False,
 "The best emergent story in the slice. See CHOOSER-069 (grievance -> challenge is the one closed loop) for the formation side; what the duel leaves behind is COMBAT-022..032.")

hid=row("HOLDS: the duel-chain plan carriers exist and carry what they claim: B28.05/.06/.07, B42.01/.07/.08, B98.15",
 "HOLDS","plan",["cross"],["PC-3","FEUD.L6","FEUD.L8","FEUD.L10"],None,
 ev("FULL",[WP+"v12_part35.md:235 (B28.05 forgiveness mark honoured by the grievance reader), :260 (B28.06 challenge drawn, names stakes, reads as declined), :286 (B28.07 spent stage at _eff_kill + challenges_heard filter; its own text: 'No spent stage or filter exists (grep -n spent empty)')",
  WP+"v13_part2.md:62 (B42.01 record carries spared/left-for-dead/shaken/rallied/prevailed), :160 (B42.07 reads challenge executed 5/3/3, R-04.c5(i)), :182 (B42.08 both blows land before the felling check)",
  WP+"v12_part44.md:423 (B98.15 risk flip; reads attempts at exposed acts)",
  "cmd: grep -n spent engine/season/loop/effects_combat.py engine/season/queries/world_q.py -> no output (reopened: B28.07's premise holds at HEAD)"],None,None,False),
 ["s3.md:B28.05-.07","s5.md:B42 rows (lines 245-254),B98.15 (line 176)","s6.md:PC-3 rows","ks_c.md:PC-3","k3.md/f4.md D-12"],["KS-C:PC-3 challenge twice CONFIRMED (p35:289-292)","K1:#4 downward writes SURVIVING","F4:D-12 B39.23 -> B42.08"],
 None,"0 (plan)",fx("NONE"),["B28.05","B28.06","B28.07","B42.01","B42.07","B98.15"],[],"RETAIN",False,
 "Each exists. What none carries: BS-1/BS-2 (COMBAT-016/017), duel-settles-dispute (023), yield reach+cells (027/028), ending consumer (029), kin (031), causes grounds (032). Duplicates PLAN-060 in part.")

row("HOLDS: H-349 (none vs light armour do not differ) is still true at HEAD and its row already carries the record; tuning is Jordan's",
 "HOLDS","combat",["subsystem"],["PC-1b"],["R"],
 ev("RAN",["p1_A3.md:38,41 (cmd: python scratchpad/a3/pc_rr.py, equal stats end 4, arming both, n=100 per cell: none vs light 48 vs 46, 28 vs 30, 4 vs 3)",
  "engine/season/hole_register.yaml:6480 (H-349 row; RE-MEASURED B14.25: light armour worth 1.5 points; pointed at 16_PESSIMIST_PC_D_armour_turns_a_blade_by_a_draw.md; [INTENT UNDETERMINED]; 'Tuned values are Jordan's')"],None,None,True),
 ["p1_A3.md:PC-1b","s6.md:PC-1b row (line 64: H-349 0 workplan hits)"],["KS-C:PC-1b CONFIRMED"],None,"2",fx("NONE"),[],[],"IMPROVE",False,
 "p1_A3 floats CULL-or-merge for the light tier but only if the cost side differs, which it did not measure. Not a finding to build on; see COMBAT-013 for the dominance measure.")

row("Kit choice is not balanced: heavy armour and reach weapons dominate (96% vs none; spear .84, greatsword .90 vs arming .42); cost unmeasured",
 "DEFECT","combat",["subsystem"],["PC-1b","NERS:R"],["R","N"],
 ev("RAN",["p1_A3.md:38-39 (cmd: python scratchpad/a3/pc_rr.py; n=100/40 per cell: heavy A wins 96 vs none, 86 vs medium; weapon round-robin greatsword .90 poleaxe .85 spear .84 glaive .76 longsword .61 ... arming .42 ... dagger .10 unarmed .02)",
  "p1_A3.md:46 (heavy-v-heavy at equal stats: 77 undecided/17 yield/3+3 felled; cost at strength 4 is one point of shortfall: combat_kit.short_pair none/light/medium 0.0, heavy 1.0)",
  "p1_A3.md:46 (realm kits build_realm(0): spear/light 42, dagger/light 39, arming+dagger/medium 4: a spear-vs-dagger lottery)",
  "HANDOFF_PC R2 finding (reach-class weapons above target) CONFIRMED by p1_A3"],"0",None,True),
 ["p1_A3.md:PC-1b","s5.md:line 203","s6.md:PC-1b","ks_c.md:PC-1b"],["KS-C:CONFIRMED (s6 omits B98.38)"],"modules/combat/combat_kit.py" if False else "engine/substrate/combat_kit.py","2; data (tuning values are Jordan's, CLAUDE.md tuned-values rule)",
 fx("NONE","Evidence only: tuning is Jordan's. The cost side (carry_short at default strength) was not measured, so 'dominant' is a module-scale reading.",None,False),
 ["B98.38 (workplans/valoria_master_workplan_v12_part44_cont.md:161; CARRY_CLOSE_K swept; KS-C names it, partial)"],[],"IMPROVE",True,
 "Kit values are content (rosters.yaml arms_kinds are [ASSUMPTION; low; Jordan to correct]). H-349 light-tier flatness is COMBAT-012. No workplan position edits H-349 or the dominance.")

row("hole row H-263 still says a beaten fighter has no exit but death (200/200 lethal); at HEAD lethality is 4/40 and a yield exit exists",
 "STALE","combat",["subsystem"],["PC-2"],None,
 ev("RAN",["p1_A3.md:52,54 (cmd: python scratchpad/a3/pc_season.py 40: lethal 4/40 = 10% at equal stats; yields 23/40)",
  "engine/season/hole_register.yaml:5362 (H-263 row text, reopened)","grep H-263 workplans/ -> 0 position hits (p3a2.md:X8)"],"0",None,True),
 ["k1.md:KEPT small","p3a2.md:X8","p3a3.md:F12","s5.md:290","s6.md:65,183","ks_c.md:PC-2"],["K1:KEPT small","KS-C:CONFIRMED","F4:O-4 (apply only if the author's read confirms; F4 did not open the row)"],
 "engine/season/hole_register.yaml","0/register text",fx("CLOSE","Rewrite the row text to the 4/40 reading and add H-263 to B47.01's eight-row list (v13_part1.md:42-51).",2,True),[],[],"EDIT",False,
 "Same claim as HYGIENE-037 (dedupe at merge). B47.01 does not list it.")

row("hole row H-350 still says every person fights with the same weapon and armour; the realm now seeds kits with Endurance spread 1..6",
 "STALE","combat",["subsystem"],["PC-1b"],None,
 ev("RAN",["p1_A3.md:46 (build_realm(0) world_q.kit_of: spear/light 42, dagger/light 39, arming+dagger/medium 4, arming+spear/medium 1; attributes distinct for 86 of 86)",
  "engine/season/hole_register.yaml:6493 (H-350 row text, reopened)"],"0",None,True),
 ["k1.md:KEPT small","p3a2.md:X8","p3a3.md:F12","s5.md:290","s6.md:65,183"],["K1:KEPT small","KS-C:upheld","F4:O-4"],
 "engine/season/hole_register.yaml","0/register text",fx("CLOSE","Rewrite the row text to the seeded-kit reading and add H-350 to B47.01's list.",2,True),[],[],"EDIT",False,
 "Same claim as HYGIENE-038 (dedupe at merge).")

# ---------------------------------------------------------------- feud chain defects
row("L2 INVERTED: a beaten man is recorded as the one who declared the fight; his attacker and a bystander hold the grievance against HIM (10/10)",
 "DEFECT","epistemics",["subsystem","cross"],["FEUD.L2","FEUD.L4","PC-3"],["R","S","N"],
 ev("RAN",["engine/season/epistemic.py:219-220 claim_subjects (a write-nothing Event is deposited about the act's referent: 'IT REPLACES THE ACTOR', reopened)",
  "engine/season/queries/person_q.py:342-359 attributed_deeds (an unpaired kind's subject is its DOER, H-192 (a); reopened) and :488 deed_doer",
  "c_feud.md:R1b (cmd: python c_feud/r1b_blame.py 20, tiny_world, all at {justice: 3}: with both alive B disputes A 0/10, A disputes B 10/10, C disputes B 10/10)",
  "c_feud.md:R6 (runtime-patched prototype, no repo edit: BS-1 flips B->A 11/11, A->B 0/11, C->A 11/11)",
  "c_feud.md:R5 arm W (real chooser, 3 seasons: the only two challenges are the bystander and the attacker challenging the VICTIM; the attacker then tends the victim twice; hash 7ceb14fd vs control cbe39891 twice)"],"1",3,True),
 ["c_feud.md:L2,R1,R1b,R6,R5,BS-1,ADVERSARIAL PASS"],[],"engine/season/epistemic.py","2; 04 §C.6 (witness deposit) row",
 fx("CLOSE","BS-1: for the Declared-band kind of a violent row (fight/accept/capture .declared) that wrote nothing, deposit the claim about the ACTOR, not the act's referent. Kind set derived beside VIOLENT_VERBS in data/verbs.py. Walk test: holds_dispute(B,A) and (C,A) True, (A,B) and (C,B) False in all both-alive trials.",5,True),
 [],[],"IMPROVE",False,
 "Fires wherever violence does; realm reach is small today because fight forms 0 (COMBAT-039) and capture is rare. No carrier: grep fight.declared/claim_subjects write-nothing in workplans = none. Hash mover (declare).")

row("L2/L4: the struck man does not see who struck him, so the defence violence context never opens for the victim (B attackers_of = () in 7/7)",
 "DEFECT","epistemics",["subsystem"],["FEUD.L2","FEUD.L4"],["R","S"],
 ev("RAN",["engine/season/epistemic.py:1092 seen_subject (one seen per witness per event, anchored on the first changed thing = the attacker's own body when both are hit, reopened)",
  "c_feud.md:R2b (cmd: python c_feud/r2b_answer.py, real attack both wounded, 7 trials both alive: B's attackers_of = () 7/7; B forms only speak on A; the attacker A forms challenge + speak on his victim 7/7)",
  "c_feud.md:R6 (BS-1 + BS-2: attackers_of names A in 11/11, ship 1/11)"],"1",3,True),
 ["c_feud.md:R2,R2b,R6,BS-2","c_feud.md:STEP 3/4 L2"],[],"engine/season/epistemic.py","2; 04 §C.6",
 fx("CLOSE","BS-2: seen_subject returns the witness himself when he is among the Event's changed subjects (before the 'first held object' rule), so the victim's body.changed pairs with who = attacker and options._defence_context opens. Still one seen per (witness, event).",2,True),
 [],["COMBAT-016"],"IMPROVE",False,
 "Residue not covered: a bystander still pairs no doer to the victim's wound when both are hit. B15.14's design (proposals/2026-11-24-b15-14-survivors-grudge.md, PROPOSED) is the named owner of that half; it has no plan position (COMBAT-033).")

row("The premise's entry act is absent: no verb insults, shames or humiliates, and 'answer with words' is court speech needing a docket",
 "GAP","combat",["subsystem"],["FEUD.L1","FEUD.L4"],["R","N"],
 ev("PARTIAL",["c_feud.md:R2/STEP 5 L1 (grep insult/affront/slander/defam/revenge/vendetta: 0 code hits; verb_table.yaml has 70 rows, none named so)",
  "c_feud.md:L4 (speak contests 'a matter', argue 'a proposition'; speak needs a docket: 'a live occasion ... whose docket names the subject'; no verb is a retort, demand or apology)"],"1",3,False),
 ["c_feud.md:L1,L4,'Not specced'"],[],"engine/season/verb_table.yaml","2; design call (an insult is a verb or a band of an existing one)",
 fx("NONE","Design call before any build: whether insult/humiliation is a verb or a band of an existing one, and whether a retort/apology exists as an act. c_feud does not spec it.",None,False),
 [],[],"IMPROVE",True,
 "Only a wrong that is a condemned deed claim (e.g. fight) enters the chain. The feud premise names insult/humiliation first; a live design choice with materially different games.")

row("Relative strength is not an input to challenging: a clerk (End 1) challenges a champion (End 6) at the same score as an equal (8.99 = 8.99)",
 "DEFECT","chooser",["subsystem"],["FEUD.L4","FEUD.L6","NERS:R"],["R"],
 ev("RAN",["c_feud.md:R2 (cmd: python c_feud/r2_answer.py: B End1/Str1 vs A End6/Str6 scores challenge 8.99 identical to the even arm; risk 0.0, fit/aim/duty 0.0 in every scoring)",
  "engine/season/decision/choose.py:514 risk_term (0.0 at risk_gain 0; fixtures.py:1620 risk_gain=0.0, reopened)",
  "c_feud.md:BS-3 (c) (challenge is not counted 'exposed': bodily_prizes is keyed on contests:, which challenge lacks until B28.06 gives it one)"],"1",3,True),
 ["c_feud.md:R2,BS-3,STEP 5 L4","p1_A3/o5 DEC-01 (accept side)"],[],"engine/season/decision/choose.py","2; 04 §C.3 decision/",
 fx("CLOSE","BS-3 (c): count challenge as exposed via a roster line beside bodily_prizes read by risk_term's `exposed`, ~3 lines, after risk_term reads the believer's own bands (CHOOSER-019). Walk test: End1-vs-End6 scores challenge below the even arm.",3,False),
 ["B98.15 (workplans/valoria_master_workplan_v12_part44.md:423; flips risk_gain on exposed acts; does not make challenge exposed)"],["CHOOSER-019"],"IMPROVE",False,
 "The accept-side half is CHOOSER-019 (P(self hurt) not an input). This is the challenge-side half: nothing marks challenge as exposed. Carrier covers the dial only.")

row("accept ranks 76 of ~77 by temperament and a regard of the challenge PAPER: a -5 row toward the challenger moves it by 0.00",
 "DEFECT","chooser",["subsystem"],["FEUD.L6"],["R","S"],
 ev("RAN",["c_feud.md:R3 (A's accept -0.81 = pursuit -0.90 + stance +0.09, rank 76/77; identical in four arms: even, A End1 v B End6, A End6 v B End1, A body 200/1000)",
  "c_feud.md:R8 (cmd: python c_feud/r8_accept_stance.py: regard(A, rec:ch0) = judged +0.045; attributed_deeds(A.ledger,'rec:ch0') = [('rec:ch0','challenge.issued')] -- the Record is read as the DOER of its own challenge; control: stored row (B,-5,1) in A leaves accept's terms unchanged)",
  "engine/season/decision/choose.py:85 stance_term, :207 _stance_arm (VIOLENT_OPPONENT_VERBS excludes accept)",
  "H-255 (the hostile-stance branch never reaches accept: its opponent is `to`)"],"1",3,True),
 ["c_feud.md:R3,R8,BS-3(e),STEP 5 L6"],[],"engine/season/decision/choose.py","2; 04 §C.3 decision/",
 fx("CLOSE","BS-3 (e): stance_term reads the row's counterparty operand (`to`) where the subject is a Record and the row declares `counterparty: to` (accept), so the CR-87 hostile gain reaches it. ~4-6 lines. Walk test: the -5 row must move accept's stance term (today 0.00).",5,True),
 [],[],"IMPROVE",False,
 "No carrier: H-255 is the register row only. A correction inside c_feud: R3's term order was misread once (accept is pursuit -0.90, stance +0.09) and fixed by R8.")

row("Refusing a challenge costs nothing: no event, no claim, no regard move; nothing reads an unanswered Record",
 "DEFECT","combat",["subsystem"],["FEUD.L6","PC-3"],["R","N"],
 ev("RAN",["c_feud.md:R3 (refusal emits nothing; nothing reads an unanswered Record)",
  "c_feud.md:R5 arm P (B challenges A once a season, 3/3 seasons; A never accepts; unanswered challenges cost nobody anything and nothing marks them declined)",
  "p1_A3.md:62 (p_npc_033 -> p_npc_006 challenge unanswered twice; nothing follows)",
  "engine/season/queries/world_q.py:4951 challenges_heard (no spent or declined filter, reopened)"],"0-1",3,True),
 ["c_feud.md:R3,R5 arm P,BS-3(d)","o5.md:PC-27","p1_A3.md:PC-3"],[],"engine/season/loop/effects_information.py","2; §C.2 (Record, stages)",
 fx("CLOSE","B28.06's 'reads as declined' (deed:challenge.declined cells) is the planned closer; no new code needed beyond the plan item.",None,False),
 ["B28.06 (workplans/valoria_master_workplan_v12_part35.md:260)"],[],"IMPROVE",False,
 "s3 reads B28.06 as MAINTENANCE and 'not where the chain breaks' (challenge 28/9/9, 0 refused); c_feud/o5 find the break is the answer side (accept never chosen, refusal free). Both hold.")

row("A challenge Record is not spent by the duel it licensed: the same challenge is accepted and fought again (realm: same man yielded twice)",
 "DEFECT","combat",["subsystem"],["PC-3","FEUD.L6","FEUD.L10"],["R","N"],
 ev("RAN",["engine/season/verb_table.yaml:1174 (accept referent_class_note: 'RESIDUE: nothing consumes an answered challenge, so a challenge is accepted again while it stands (seed 1: one challenge fought three times, the last to a death)', reopened)",
  "o5.md:R1,R2 (build_realm(0), 2 seasons, ship and no-odds arms: rec:9896e3c4 accepted twice by p_npc_010, yielded both times, body 1000 -> 209)",
  "c_feud.md:R3 (tiny_world, n=10: challenges_heard(A) still lists the fought Record 10/10; A forms accept again 10/10; a second hand-built accept of the SAME Record resolves into a second duel 10/10, one a killing)",
  "cmd: grep -n spent engine/season/loop/effects_combat.py engine/season/queries/world_q.py -> empty (reopened)"],"0-1",2,True),
 ["p1_A3.md:PC-3","o5.md:PC-22","c_feud.md:L10,BS-4","k1.md:#4","s3.md:B28.07"],["K1:#4 SURVIVING (small edit at the owner)","KS-C:CONFIRMED (p35:289-292)"],"engine/season/loop/effects_combat.py","2; 04 §B.8 ('what an act can open, an act can close'); §C.2 (Record, stages)",
 fx("CLOSE","B28.07 as planned: _eff_kill writes the Record's `spent` stage at the fight's band; challenges_heard skips spent. ~12 lines at two sites.",12,True),
 ["B28.07 (workplans/valoria_master_workplan_v12_part35.md:286; depends on B28.06 -> B28.05 per the batch's SERIAL EDGES, :74)"],[],"EDIT",False,
 "Carried. Hash mover. The plan's test is hand-built (planted accepted challenge). The edge B28.06 -> B28.07 is the plan's own, not a code dependency of the spent stage.")

row("A duel settles no dispute: holds_dispute stays True 10/10 whoever won; ED-IN-0336 ('a martial means to resolve a dispute') is unimplemented",
 "DEFECT","social",["subsystem","cross"],["FEUD.L10","PC-3","XS-1"],["N","R","S"],
 ev("RAN",["c_feud.md:R3 (cmd: python c_feud/r3_duel.py 10, L2 planted past: disputes (B->A, A->B) before (True, False), after (True, False) in 10/10; B forms a fresh challenge on A 10/10)",
  "o5.md:R3,PC-23 (realm seed 0, one season: holds_dispute 007->010 False before, True after the duel)",
  "engine/season/queries/person_q.py:190 holds_dispute, :207 _deed_grievance (deed half of grievance > 0, one deed counts once); rosters.yaml:3424 cites 'RULED: a duel settles a dispute' (ED-IN-0336 records a HEDGED direction)",
  "o5.md:R2 (the winner 007 issues a SECOND challenge to the loser the next season, rec:e426cae0)"],"0",2,True),
 ["c_feud.md:L10,BS-5","o5.md:PC-23,PC-24","p1_A3.md:PC-3","p1_A5.md:G2/lines 83-84"],["KS-C:PC-3 consequence side upheld"],"engine/season/queries/person_q.py","2; 04 §A.2 queries/person_q row (PersonInterior only)",
 fx("REUSE","BS-5: on the duel's Wounded/Felled bands the fold appends B28.05's forgiveness mark for both parties (factor 0) so the one grievance reader (holds_dispute/_deed_grievance via forgiven_since) closes the dispute both ways. ~6-8 lines + the verb-table writes cell (accept gains Person.stance).",8,True),
 ["B28.05 (workplans/valoria_master_workplan_v12_part35.md:235; the mark exists only as forgiveness; its use by the duel is carried by nothing)"],["B28.05"],"IMPROVE",True,
 "Ladder: ED-IN-0336 answers all but an `undecided` duel (Untouched band runs no effect); whether that settles is Jordan's. No stance write at the duel: PC-20/PC-23's owners are leaner (o5 PC-24).")

row("CONFLICT: does a duel CREATE the reverse dispute? realm run says yes (010->007 True after); tiny_world {justice: 3} does not reproduce it",
 "CONFLICT","social",["subsystem"],["FEUD.L10","PC-3"],["S"],
 ev("RAN",["o5.md:R3 witness1.py (build_realm(0), seed 0, one season: holds_dispute 007->010 False before, True after; 010->007 True after; regard(007,010) = -0.275)",
  "c_feud.md:R3 (L10: 'o5's reverse dispute A->B is NOT reproduced at {justice: 3}: it is temperament-dependent -- whether the challenged's pursuits condemn challenge.issued -- so it is not claimed here')"],"0",1,True),
 ["o5.md:PC-23,R3","c_feud.md:R3,ADVERSARIAL PASS"],[],"engine/season/queries/person_q.py","2",
 fx("NONE","Not adjudicated. Both runs agree the original dispute survives; they differ on whether a reverse one appears and why (a challenged man's own pursuits judging challenge.issued, vs the L2 inversion COMBAT-016).",None,False),
 [],[],"n/a",False,
 "Both sources agree on the non-settlement itself (COMBAT-023). Left for Fable.",
 conflicts=[{"source":"o5.md:PC-23 / R3","claim":"the duel CREATES the reverse dispute (loser's grievance against winner True after, False before)","evidence":"realm seed 0, one season, witness1.py; p_npc_007 -> p_npc_010 and back"},
            {"source":"c_feud.md:R3","claim":"reverse dispute not reproduced at {justice: 3}; temperament-dependent, not claimed","evidence":"tiny_world n=10, A->B False before and after; B->A persists"}],adjudicated=None)

row("forgive cannot end a duel feud: it removes stance rows, a duel grievance is deed-made, and nothing writes a stance row for a duel",
 "DEFECT","social",["subsystem"],["FEUD.L10","PC-3","M7"],["R","N"],
 ev("RAN",["engine/season/loop/effects_combat.py:1035-1055 _eff_forgive (removes the actor's held_against stance rows only)",
  "o5.md:PC-33 (R1: forgive 0; duels write no stance rows; B28.05's own SOURCE says so, v12_part35.md:236)",
  "g2.md:C4/M7 (a deed-made grudge has no act, no fade and no eviction that ends it; stance rows static in play 85 -> 85)",
  "c_feud.md:R3 (forgive forms on A for B (the stored row) at -8.9, near last, H-340)"],"0",3,True),
 ["o5.md:PC-33,PC-24","g2.md:C4,line 98","c_feud.md:L10","o1.md:B4"],[],"engine/season/loop/effects_combat.py","2; §C.2 (Person, stance)",
 fx("CLOSE","B28.05's mark (forgiven_since factors deeds judged no later than the mark) is the primitive; forgive then forms on holds_dispute (step 1). Choice-side pricing is CHOOSER-014.",None,False),
 ["B28.05 (workplans/valoria_master_workplan_v12_part35.md:235)"],["CHOOSER-014"],"IMPROVE",False,
 "Carried by B28.05 for the mechanism; whether anyone CHOOSES forgive is CHOOSER-014 (forgive scored max -2.0). Two readers of one deed (regard counts copies, grievance noisy-OR) is o4 D3-b.")

row("B28.05's gate 'forgive attempted above 0' cannot pass unless a motive build values forgive; forgive is formed 13, attempted 0",
 "PLAN-DEFECT","plan",["subsystem"],["R-05.b","FEUD.L10"],["R"],
 ev("PARTIAL",["workplans/valoria_master_workplan_v12_part35.md:GATE of B28.05: 'aperture 2 0 -> forgive attempted above 0 (the base reads 0, reading @<sha>), quoted' (reopened)",
  "x_aperture_4_0.txt:120 (forgive formed 13, att 0; seed 0, 4 seasons)","s3.md:B28.05 row (reach N for the break; the grievance reader honouring a mark is Y once chosen)",
  "s3.md:line 155 (the plan's own fix for the family is B43.04, which reads comply/evade but not forgive)"],"0",4,False),
 ["s3.md:B28.05, lines 60,155","o1.md:B4"],[],"workplans/valoria_master_workplan_v12_part35.md","0 (plan)",
 fx("CLOSE","State in the gate that attempted-above-0 depends on the forgive scoring (CHOOSER-014), or move the reading to where the motive build lands; today the gate cannot pass from B28.05 alone.",None,False),
 ["B28.05 (workplans/valoria_master_workplan_v12_part35.md:235)"],["CHOOSER-014"],"EDIT",False,
 "Source for the gate text is the plan; the verdict 'cannot pass unless B43.04/B44.05 values it' is s3's reading, not run.")

row("duel.yielded is told only to the room: no event_reach row, so neighbours learn the wound (body.changed reaches the settlement) and not the yield",
 "DEFECT","combat",["subsystem","cross"],["FEUD.L8","PC-3"],["R","N"],
 ev("RAN",["engine/season/rosters.yaml:419-423 event_reach (from_unrest: settlement carries unrest kinds; duel.yielded is not one; reopened)",
  "c_feud.md:R3 (body.changed held by all four incl. D in the settlement 10/10; duel.yielded held by the three in the room only 6/6 yields, D 0)",
  "o5.md:R3 (duel.yielded held firsthand by 2 parties + 1 in-room witness; 8 body.changed claims held by non-parties)",
  "p1_A3.md:123 (0 non-party duel.yielded claims; o5 corrects: the in-room witness p_npc_086 was himself a challenger and was counted as a party)"],"0",1,True),
 ["o5.md:PC-20,R3","c_feud.md:L8,BS-6","p1_A3.md:PC-3 addendum","k1.md:#4 (yield told)"],["K1:#4 SURVIVING","KS-C:PC-3 yield not told UPHELD"],"engine/season/rosters.yaml","2; data (04 §A.2 data/): witness_channels.event_reach",
 fx("DATA","BS-6: event_reach gains `duel.yielded: settlement` (the wound already travels). ~1-4 lines of data.",4,True),
 [],[],"IMPROVE",False,
 "B42.01 makes the record carry who prevailed; it does not add reach for duel.yielded (o5 PC-20). p1_A3's '0 non-party claims' is superseded by o5's classification fix; the reach gap stands.")

row("A yield is valued 0 on all seven axes as a deed, so no regard, standing or grievance reader values a man giving way",
 "DEFECT","combat",["subsystem","cross"],["FEUD.L9","PC-3","XS-1"],["R","N"],
 ev("RAN",["cmd: python (reopened by digester): from engine.season.data import verbs; verbs.KIND_VERB.get('duel.yielded') -> None (body.changed -> None as well; both resolve through the verb's cells)",
  "o5.md:PC-20 (align_kind('duel.yielded', axis) = 0 on every axis while body.changed aligns +0.3/-0.3)",
  "c_feud.md:R3,R4 (witness regard toward victor/loser moved in 3/10 yield duels (C's judged half only), D's 0/10, no stance row; R4 deaths move C's judged regard -0.18)",
  "engine/season/loop/resolve.py:995 _scar_witnesses (scar reads the verb not the result)"],"0",1,True),
 ["o5.md:PC-20,PC-24","c_feud.md:L9,BS-6","p1_A3.md:XS-1"],["KS-C:PC-3 UPHELD (s6 omits B38.67, B23.18 for the downward-regard half)"],"engine/season/rosters.yaml","2; data tables.alignment `deed:<kind>` cells (04 §A.2 data/)",
 fx("DATA","BS-6: author `deed:duel.yielded` cells (Jordan's content, BA1) after checking person_q.deed_doer's pairing: the yielder may be the challenger, so the doer rule needs the yielder from the Event's Subject. ~4 data + ~8 doer lines.",12,False),
 [],["COMBAT-027"],"IMPROVE",True,
 "Cells are content values (Jordan's). B98.10 (deed -> regard) is adjacent but its gate reads give/tend vs sabotage/lie, not fight (s6). A duel's social meaning reaches no regard reader.")

row("Event.ending (who prevailed) has no game consumer: only harnesses, the content hash and a witness path that returns [] for it read it",
 "DEAD","combat",["subsystem"],["XS-1","FEUD.L8","PC-3"],["R","S"],
 ev("RAN",["engine/season/loop/effects_combat.py:407 fight_ending (writer; reopened)",
  "engine/season/queries/world_q.py:790 _tagged filters by a proceeding tag, x[0] == tag: a fight ending's (pid, band) pairs never match (reopened)",
  "engine/season/loop/witness.py:1299 -> _sitting_claims returns [] when ending_sitting is None (:482-484; reopened)",
  "trace/fields.tsv Event.ending (readers: resolve.py:1658/1659, witness.py:1299, world_q.py:790/879, world.py:1969/1970 content_hash)",
  "o5.md:PC-19 (no reader in decision/, queries/ or a loop step reads 'who won a fight'; harness/play_surface.py:240, harness/chronicle.py read it)"],"0",1,False),
 ["o5.md:PC-19","trace/fields.tsv:Event.ending","g8.md:VE7 (grades FOLLOWS: the record exists)","p1_A3.md:XS-1"],[],"engine/season/loop/effects_combat.py","2; 04 §B.9 Event; §C.6 witness",
 fx("NONE","The consumer belongs at the readers COMBAT-023 (person_q.holds_dispute) and COMBAT-028 (deed valence): read the ending there; do not add a second reading at the writer.",0,True),
 ["B42.01 (workplans/valoria_master_workplan_v13_part2.md:62; makes the record right, adds no consumer)"],["COMBAT-030"],"IMPROVE",False,
 "g8 VE7 grades the ending FOLLOWS (a record exists); o5 grades it ORPHANED in the game: same fact, different bar (a record vs a reader). world_q.rattled_since reads proceeding endings only.")

row("A spared felling reads `undecided` for BOTH parties: 121 of 121 at death terms, and 4 of 10 season blood duels with a wound",
 "DEFECT","combat",["subsystem"],["FEUD.L8","PC-3"],["R","N"],
 ev("RAN",["o5.md:R5 (cmd: python o5/mortal3.py, 400 module fights, cause-keyed mortal draws: war/death: prevailed/felled 162, prevailed/yielded 107, yielded/prevailed 10, undecided/undecided 121; every spared felling reads undecided for both)",
  "c_feud.md:R3 (season n=10 equal blood duels: 4 ended `undecided` for both despite a body.changed: a first wound with no yield is nobody's win)",
  "engine/season/loop/effects_combat.py:407-428 fight_ending (reads a band the mortal draw already overwrote; s5.md:245 'H-577: 263 of 263 spared scenes read undecided')"],"0",1,True),
 ["o5.md:PC-19,R5","c_feud.md:L8,BS-6","s5.md:B42.01","p1_A5.md:163"],["K1:#4 (yield told, H-577) SURVIVING"],"engine/season/loop/effects_combat.py","2; §B.9 Event",
 fx("CLOSE","B42.01 as planned (left_for_dead / prevailed over a spared man) plus c_feud BS-6's first-blood case: record `prevailed` over a first-blood wound with no yield.",22,True),
 ["B42.01 (workplans/valoria_master_workplan_v13_part2.md:62; +22 lines; the first-blood-no-yield case is not named in it)"],[],"EDIT",False,
 "Carried for the spared-felling case. Whether B42.01 covers 'wound without yield at blood stakes' is c_feud's reading and was not checked against the item body.")

row("Kin and friends take up no quarrel: bond:kin is read by no grievance or regard owner; a stranger in the room avenges exactly as a kinsman would",
 "DEFECT","social",["subsystem"],["FEUD.L11","FEUD.L12"],["R","N"],
 ev("RAN",["c_feud.md:R4 (cmd: python c_feud/r4_kin.py 10, death-stakes duel, B weak: C (present) holds a dispute with the killer in 9/9 in k0 stranger, k1 kin and k2 kin+love arms; regard judged -0.18 in k0 and k1 identical; -0.216 with a +5 love row)",
  "c_feud.md:R4 (L12: C forms challenge + speak on the killer 9/9 in every arm; the stranger exactly as the kinsman)",
  "engine/season/rosters.yaml relation_grounds ('nothing reads a ground as a rule (kin is no eligibility)'); person_q.py:761 _bond reads the stored stance only; sworn_bond ships 0.0"],"1",2,True),
 ["c_feud.md:L11,L12,R4,BS-7"],[],"engine/season/queries/person_q.py","2; 04 §A.2 person_q row",
 fx("NEW","BS-7: _bond adds a kin allegiance where the judge holds a bond:kin claim of the patient, as the sworn_bond arm adds an oath's (a += kin_bond); kin_bond in data/fixtures.py beside sworn_bond (:1545), NUMBER row control 0.0. ~12-15 lines.",14,True),
 [],[],"IMPROVE",True,
 "kin_bond's value is Jordan's. Absent kin ignorance of a death stays A-33 (COMBAT-009). B10.62 seeded the grounds and states nothing reads one as a rule.")

row("The log does not link the story: every Event's causes holds only its own act id, so challenge -> accept -> fight cannot be read as one chain",
 "DEFECT","combat",["subsystem"],["FEUD.L13"],["E","R"],
 ev("RAN",["c_feud.md:R7 (cmd: python c_feud/r7_causes.py: fight.declared/body.changed -> ['wrong0']; challenge.issued -> ['ch0'] (not the wrong); accept.declared/body.changed -> ['acc0'] (not the challenge); the Record content {'terms','to','stakes': None,'challenger'} carries no grounds)",
  "engine/season/loop/effects_information.py:354 _eff_challenge (Record content written here)"],"1",3,True),
 ["c_feud.md:L13,R7,BS-8"],[],"engine/season/loop/effects_information.py","2; §B.9 Event",
 fx("CLOSE","BS-8 (lowest priority): _eff_challenge writes the dispute's deed-claim ids (the distinct triples _deed_grievance counted) under a `grounds` content key (rosters.yaml record_kinds.challenge). ~8 lines + one roster key.",8,True),
 [],[],"IMPROVE",False,
 "E10 narrative traceability; a reader cannot tell from the log that the challenge answered the wrong. Ordered last in c_feud's build list.")

row("The survivor's-grudge design (B15.14) is held for 'a later batch' that no workplan position names",
 "GAP","plan",["subsystem"],["FEUD.L2","PC-3"],["R"],
 ev("GREP",["registers/handoffs/HANDOFF_PC.md:16 (CP-T03-06: 'a later batch builds Stage 1 on the design's merge')",
  "proposals/2026-11-24-b15-14-survivors-grudge.md (PROPOSED; its plan row file workplans/valoria_master_workplan_v12_part18.md is not in workplans/; fight-caused regard is zero in 8 of 12 survivors)",
  "cmd: grep -rln 'CP-T03-06|B15.14|survivors-grudge' workplans registers/handoffs CURRENT.md HANDOFF.md -> v12_part2_cont2.md:418 (a pointer row), HANDOFF_PC.md only"],"0-2",2,False),
 ["c_feud.md:BS-2 (Carrier: B15.14 PROPOSED, partial)"],[],"proposals/2026-11-24-b15-14-survivors-grudge.md","0 (plan/handoff)",
 fx("NONE","Name the carrying position or retire the design; c_feud treats it as the owner of the bystander half of BS-2.",None,False),
 [],["COMBAT-017"],"n/a",False,
 "Carrier searched: no v12/v13 position carries B15.14. HANDOFF_PC row is the only live pointer.")

row("Fighting identity never reaches a season fight: traditions, techniques, axes and dispositions are empty in 20 of 20 records",
 "UNREACHED","combat",["subsystem"],["PC-02","NERS:R"],["R"],
 ev("RAN",["engine/season/queries/inputs.py:780-783 (PersonalCombatInput fields); modules/combat/fight.py:214-215 _extras_kw",
  "o5.md:R4 (cmd: python o5/module.py, build_realm(0), 20 combat_input records on the first 40 sorted persons: traditions/techniques/axes/dispositions = () in 20/20)",
  "cmd (o5): rg 'traditions=' -> only systems/combat/combat_engine_v1/workbench/fight_record.py:59 and a test; modules/combat/traditions.py (51 l) + ability_primitives.py (215 l) never reach a season fight"],"0",None,True),
 ["o5.md:PC-02"],[],"engine/season/seam/wrappers/combat.py","2; 04 §A.2 adapter row; a new Person field is a §B.2 type change (Layer 1, Jordan ratifies)",
 fx("NEW","Design call first: which persons hold which tradition (the roster names are real-world schools, modules/combat/traditions.py:15-23). If supplied from an existing carrier (Person.capability ranks -> techniques levels via a data roster read by combat_input): ~10 lines + roster.",10,False),
 [],[],"IMPROVE",True,
 "Customization (R) absent at the scale where NPC duels happen. Workplans grep: only B18.07 workbench overlay (v12_part44_cont.md:164).")

row("DuelRoundInput.plans and fight_round `deciders` are declared and read by no round",
 "DEAD","combat",["subsystem"],["PC-07"],["E"],
 ev("FULL",["modules/combat/fight.py:279-280 ('deciders ... consulted by no round yet; inp.plans is read by no round yet'); :365 passes plans=({}, {})"],None,None,False),
 ["o5.md:PC-07"],[],"modules/combat/fight.py","2; holonic §43",
 fx("CUT","Keep until B30.09 decides; else cut both fields.",-4,True),["B30.09 (workplans/valoria_master_workplan_v12_part37_cont.md; conditional)"],[],"CULL",False,
 "~4 lines. The composition role combat.round that would call it is test-only; its cut was KILLED by K2 (C3-15; see HYGIENE-026).")

row("A played person cannot concede a duel: ROUND_CHOICES offers engage, withdraw and switch only; the declared-Yield path is dead",
 "DEFECT","combat",["subsystem"],["PC-08","NERS:R"],["R","E"],
 ev("FULL",["modules/combat/wrapper.py:659-668 ROUND_CHOICES = engage/withdraw/switch; check_choice refuses anything else (:665)",
  "modules/combat/wrapper.py:560-578 Yield, :757-797 yield_decl (reached only by systems/combat/combat_engine_v1 workbench; registers/editorial_ledger_pc_archive.jsonl:78 'nothing in the season loop plants a Yield')",
  "o5.md:PC-08","p2_C2.md:C2-07"],None,None,False),
 ["o5.md:PC-08","p2_C2.md:C2-07","k2.md:KEPT #11"],["K2:KEPT #11 (~34 lines, risk 4, route to ners; a mechanic)"],"modules/combat/wrapper.py","2; 04 §A.2 adapter row A-4 (person-supplied decider)",
 fx("CLOSE","Add `yield` to ROUND_CHOICES routed to the same _emit('yield', ...) settle_round uses (wrapper.py:746) so fight._surrender lifts it unchanged; delete the yield_decl path in the same commit (one path).",-22,False),
 [],[],"IMPROVE",False,
 "Dead-path half = HYGIENE-017. K2 routes the cut to a ners pass because it changes what wrapper.fight can do; o5 proposes the add-and-delete form. B42.04 adds text to the three choices only.")

row("combat resolve provider outputs `rounds` and `trace`, read by nobody (rounds duplicates shape.rounds)",
 "DEAD","combat",["subsystem"],["PC-15"],["E"],
 ev("GREP",["engine/season/seam/wrappers/combat.py:635-640 (docstring :637-639 'trace is read by none')",
  "o5.md:PC-15 (rg over engine/modules non-test: no reader; rounds duplicates shape.rounds read by scene_observed effects_combat.py:383)",
  "o8.md:S-01 (trace: 'a display output nobody folds')"],None,None,False),
 ["o5.md:PC-15","o8.md:S-01"],[],"engine/season/seam/wrappers/combat.py","2; §A.2 adapter returns typed output",
 fx("CUT","Drop `rounds` (second copy of shape.rounds); keep `trace` only if the grid display (REM-31) reads it.",-2,False),[],[],"CULL",False,
 "Tiny. Named harmless by o8. The grid display's reading of trace was not checked.")

row("combat.resolve as a host-called role is unreached at shipped dials (body_mark_model deepest_gate, crisis_arm rule)",
 "UNREACHED","combat",["subsystem"],["PC-05"],["S"],
 ev("PARTIAL",["engine/season/loop/effects_combat.py:517 _mark_degree (only under body_mark_model='drawn', fixtures.py:868 ships deepest_gate); loop/resolve.py:1235 _crisis_band (only under crisis_arm != rule, fixtures.py:1637 ships rule)",
  "o5.md:PC-05 (in-module calls of core.resolve are direct, not via the role)"],None,None,False),
 ["o5.md:PC-05"],[],"modules/combat/core.py","2; §A.2 seam/module",
 fx("NONE","None while the arms are sweeps; B98's body_mark_model and crisis_arm flips own it.",0,True),["B98 body_mark_model flip (workplans/valoria_master_workplan_v13_part2.md:38 cites part44 :271); crisis_arm B98"],[],"RETAIN",False,
 "Consumers are characters (crisis) and the lasting mark: both dark today.")

row("fight forms 0 times in every computed season: violence is licensed only by war, a warrant-addressed crime, or defence, none of which arises",
 "UNREACHED","combat",["subsystem","cross"],["PC-29","H-264"],["R"],
 ev("RAN",["o5.md:R1 (fight 0 formed in 2 seasons; capture 0)","x_registers.md:APERTURE 4 0 (0 wars in 4 seasons; fought fields 0)",
  "engine/season/decision/options.py:731-800 VIOLENCE_CONTEXT_READERS war/crime/defence (ED-IN-0337: rare in civil society, deliberate; reopened by c_feud R2)",
  "c_feud.md:R2 (defence context reads attackers_of, which needs the doer pairing COMBAT-017 shows missing)"],"0-2",4,False),
 ["o5.md:PC-29","p1_A3.md:PC-3 (H-264 'FIRES 0' stale for duels)","c_feud.md:R2"],[],"engine/season/decision/options.py","2",
 fx("NONE","Rarity is deliberate (ED-IN-0337); suppliers are faction war and governance warrants (GOVERN rows) and, for defence, COMBAT-017.",0,True),[],["COMBAT-017"],"n/a",False,
 "Not a combat defect. Duels (challenge/accept) are the only violence that fires. Plot as a violence context: GOVERN-042.")

row("An NPC's belief-odds for accept sample 3,960 module fights for 2 duels (12% of run time), recomputed in identical triples, read as a ~0.14 factor",
 "DEFECT","combat",["subsystem"],["PC-12","H-251","H-568"],["E","R"],
 ev("RAN",["o5.md:R1,R2 (cmd: python o5/realm.py 0 2 ship vs noodds, build_realm(0), probes.chooser, 2 seasons: modules.combat.fight.fight executed 3,962 times = 2 dealt + 66 believed asks x 60 samples; 31.2 s of 264 s; R2 control (believed_estimate returns None): the same two accepts, same Record, same yielder)",
  "engine/season/seam/wrappers/combat.py:418-465,503-514 (believed_estimate returns subject bands only; the believer's own actor_felled tally combat.py:456-461 is discarded)",
  "engine/season/data/fixtures.py:1140 odds_weighting='believed', :1166 believed_fight_samples=60 (H-568, swept 30/60/400)",
  "p1_A3.md:62 (~3,960 belief-sampling fights per 2 duels)"],"0",2,True),
 ["o5.md:PC-12,R1,R2","p1_A3.md:cut table row 'belief-odds sampling'","p3a3.md:H-251/H-568 'cost only'","p1_A5.md:209"],[],"engine/season/seam/wrappers/combat.py","2; §C.3 (decision holds a callable, no World): conforms",
 fx("CLOSE","(1) memo the believed figure per (believer, act shape, tick) keyed on the picture's inputs (body, kit), ~6 lines at sigma.believed_odds_query/believed_chance; (2) return the believer's own band shares beside the subject's from the same loop (no new sampling), ~8 lines, so CHOOSER-019 can read them.",14,True),
 ["H-568 (carries the sample count only)"],["CHOOSER-019"],"IMPROVE",False,
 "No premise lost: an NPC's informed accept/decline is N. The p1_A3 cut table says IMPROVE cost only. Part (2) is what CHOOSER-019 needs; not carried by B98.15.")

row("A person's kit is fixed at build: no site yield produces any arms_* or harness_* kind, so nothing in play re-arms or disarms anyone",
 "GAP","settlements",["cross"],["PC-1b","XS-1"],["R"],
 ev("GREP",["o5.md:section H (rg: 0 site_yield rows produce an arms_* or harness_* kind; kits only through arms_at_build, boot/realm.py:1357)",
  "cmd: grep -rn 'arms_spear|harness_plate' --include=*.py --include=*.yaml --include=*.json engine modules references (non-test) -> only the roster definitions and the exported registry copy (reopened)"],"0",None,False),
 ["o5.md:section H (hand-offs walked down)"],[],"engine/season/rosters.yaml","2; data (kits are Jordan's content, rosters.yaml arms_kinds)",
 fx("NONE","Whether kit should change in play (smithing, loss, capture) is a design call; not specced by any source.",None,False),
 [],[],"IMPROVE",True,
 "ECONOMY-adjacent (settlements supply kits). The seam reads stores (world_q.kit_of); only the build seeds them. The absence claim is grep-grade.")

# ---------------------------------------------------------------- threadwork / characters
row("No score term reads an actor's own Thread creed: 4 sensitive persons are offered thread_read 4/4 and choose it 0 times in 8 person-seasons",
 "DEFECT","characters",["subsystem"],["TW-D","TW-A.3"],["R","N"],
 ev("RAN",["g6.md:R3 (cmd: python g6/r3_season.py 0 1, build_realm(0), real chooser, 1 season: exactly the four TS>=30 persons form thread_read; thread_read acts 0 of 457 resolved)",
  "g6.md:R5 (cmd: aperture 1 --seeds 1, PYTHONHASHSEED=0: thread_read formed 4, offered 4, attempted 0; control line content_hash EQUAL)",
  "g6.md:R7 (crowding control, chooser over resolvable_verbs() minus oblige: thread_read 1 of 22 sensitive acts without the flood vs 0 of 18 with it; the thread_truth-5 holder p_npc_001 never)",
  "engine/season/decision/choose.py:576-633 score_terms (six terms; creed enters only through confliction's damp, control 0); loop/resolve.py:985 and person_q.py:1383-1402 read tables.affiliation_engagement witness-side only"],"0-1",1,True),
 ["g6.md:TW-D,S2,R3,R5,R7"],[],"engine/season/decision/choose.py","2; no 04 text change (04 does not enumerate score terms); overrides C3-L10 where decisions run on nothing",
 fx("NEW","S2: one actor-side creed term: sum_a conviction[a]/AFFILIATION_CEILING x engagement(c.verb, a) at a swept gain (control 0), reusing data/affiliations.py::engagement and tables.affiliation_engagement; named in TERM_NAMES/ATTRIBUTED_TERMS. Lands before B35's rows so they are chosen.",None,False),
 ["B35.13 (workplans/valoria_master_workplan_v12_part36_cont.md:85; celled deed, witness side only)"],["CHOOSER-002","CHOOSER-003"],"IMPROVE",True,
 "Self-authored by g6 ([SELF-AUTHORED - bias risk] on S2). n = one season per seed; crowding (H-493) co-causes and R7 cannot size either. Licensing a new term is CHOOSER-002/003's open conflict.")

row("thread_read carries no Thread content and ignores sensitivity above the gate: TS 30, 50, 75, 100 give the same result",
 "DEFECT","characters",["subsystem"],["TW-A.3","H-331"],["R"],
 ev("RAN",["engine/season/verb_table.yaml:2420-2448 thread_read (writes [], rolls the untrained pool_default; 'P-01 CO-MOVEMENT ... NOT EXPRESSED HERE ... carried on ED-FI-0009')",
  "g6.md:TW-A (R3: 'pools rolled [7.0]'; H-331's 560 runs: TS 30=50=75=100)",
  "g6.md:R3 control (exactly the 4 sensitive persons form it; non-sensitive none; E1 standing holds, refusal keyed inquiry.refused)"],"0",1,True),
 ["g6.md:TW-A,line 35","p1_A3.md:TW-1","o5.md:TW-02"],[],"engine/season/verb_table.yaml","2",
 fx("CLOSE","Carried: B35.07 (graded reading, two bands) and B35.17 (what thread_read finds; every-band cost).",None,False),
 ["B35.07 (workplans/valoria_master_workplan_v12_part36.md:255)","B35.17 (workplans/valoria_master_workplan_v12_part36_cont.md:150)"],[],"IMPROVE",False,
 "The verb row's pointer to ED-FI-0009 is stale: its last row is `resolved` (2026-11-24) and carries no co-movement (g6). H-331 known limit confirmed.")

row("Thread use, cost, knots and ruin are ASSERTED in the season: no Person.coherence carrier and no thread operation verb exist",
 "GAP","characters",["subsystem","cross"],["TW-A.4","TW-A.5","TW-A.9","G8","H-47"],["R","N"],
 ev("RAN",["g6.md:R3 (sys.modules systems.* after a season = []; calls into systems/ = none; tenure kinds contain/reside/oblige/commit/hold only: no knot)",
  "engine/season/data/rosters.py:2081-2085 (thread_operations roster: 'NO SHIPPED ROW NAMES ONE YET'); engine/season/state/world.py:1584-1590 (gate refuses a non-Seam writer of a field that does not exist)",
  "trace/summary.md section 0 (write-matrix rows Person.coherence ... name no field and are never written)","p1_A3.md:TW-1 (oracle 1,598 lines unread by the game, H-47 absent)"],"0-1",1,True),
 ["p1_A3.md:TW-1","g6.md:TW-A,TW-B","o5.md:TW-01,TW-03","p1_A5.md:G8"],["V4:O8 coherence-row finding CONFIRMED (HYGIENE-045)","KS-C:TW-1 deferral confirmed"],"systems/threadwork/sim/operations.py","2 (to move to modules/threadwork via B35.05)",
 fx("NONE","Carried: B35 (B35.10 the one working host and sole Person.coherence writer; .11 weave/lock; .14 mend; .19 ward). No source proposes anything beyond the plan.",None,False),
 ["B35.10 (workplans/valoria_master_workplan_v12_part36_cont.md:5)"],[],"IMPROVE",False,
 "Premise ruled in scope (ED-WR-0010). Row-level overlap: HYGIENE-045 (the matrix row). p1_A3 tags DEFER by plan.")

row("Oracle: DEPTH_TS_MINIMUM is read by nothing and a Leap Partial/Failure is charged -1 against the Leap's own docstring",
 "DEFECT","characters",["subsystem"],["TW-B","C-TW-3"],["R"],
 ev("RAN",["systems/threadwork/sim/params.py:51 DEPTH_TS_MINIMUM ('read by nothing until CR-13 (B35)'; reopened)",
  "systems/threadwork/sim/operations.py:210-213 (blanket `if degree in ('Partial','Failure') and operation != 'Mending': effective_coh -= 1`; 'The broader C-TW-3 defect ... is NOT fixed here'; reopened)",
  "g6.md:TW-B (cmd: python g6/r1_oracle.py, n=400: p_npc_005 Leap Partial 62 x -1, Failure 78 x -1; TS-0 control rolls Structural weavings)"],"0",None,True),
 ["g6.md:TW-B","p3a1.md:B35.03","t3.md:B35.03"],[],"systems/threadwork/sim/operations.py","2 oracle (reference)",
 fx("CLOSE","Carried: B35.03 (a Leap is not charged for failing; the depth gate's reader; ts_minimum honoured), edited in place before the move.",None,True),
 ["B35.03 (workplans/valoria_master_workplan_v12_part36.md:145)"],[],"EDIT",False,
 "Known and carried. Canon gives sensitivity REACH (depth), not odds: TS//10 dice in _actor_pool make a TS-35/Spirit-1 person fail more than a TS-0/Spirit-4 control (g6 WORD note).")

row("The whole elastic range returns each season (ELASTIC_RETURN_PER_SEASON = ELASTIC_RANGE = 6), so the cost bites only as an in-season budget",
 "DEFECT","characters",["subsystem"],["TW-B","C-2"],["R"],
 ev("RAN",["systems/threadwork/sim/coherence.py:115 ELASTIC_RANGE = 6, :133 ELASTIC_RETURN_PER_SEASON = 6 ([JUSTIFIED ... rate invented, ED-WR-0010]; reopened)",
  "g6.md:TW-B (over 8 seasons k Relational weavings a season leave permanent set 0 for k<=3 at pool 15 and pool 8; 7/32 crossed at k=6; control with no equilibrium k=1 ends Fractured)"],"0",8,True),
 ["g6.md:TW-B,S14"],[],"systems/threadwork/sim/coherence.py","2 oracle (reference)",
 fx("NONE","RETAIN [OPEN - Jordan tuning]: state the limit (the elastic half is invisible across season ticks) where B35.15 reads it; no change proposed.",None,False),
 ["B35.15 (workplans/valoria_master_workplan_v12_part36.md; recovery as a projection)"],[],"RETAIN",True,
 "RULINGS C-2 'must bite' holds only past about three Relational workings per season. B35.10 step 3 sets in_equilibrium True until B35.12, so the no-rest arm cannot occur at ship. Rate calibrated on §7.4 'a month later, rested'.")

row("check_coherence_failure_transition reports the Coherence-0 crossing and nothing reads it: ruin has no consequence",
 "GAP","characters",["subsystem"],["TW-B.6","P-15"],["R"],
 ev("RAN",["systems/threadwork/sim/coherence.py:411 check_coherence_failure_transition (P-15's FAIL-test surface); cmd: grep -rn check_coherence_failure_transition --include=*.py -> only coherence.py and evidence/.../g6/r1_oracle.py (no engine, module or season caller)",
  "g6.md:TW-B (6) (coherence.py docstring: post-crossing routing 'has NO carrier'; rendering.apply_rs_strain struck)"],"0",None,True),
 ["g6.md:TW-B(6),canon guard P-15"],[],"systems/threadwork/sim/coherence.py","2",
 fx("NONE","Plan carries only B35.25's legibility curve shipped `()` (no consequence) and B35.18's crossing draw; routing on TS is in nothing.",None,False),
 ["B35.18 (workplans/valoria_master_workplan_v12_part36_cont.md:176)","B35.25 (workplans/valoria_master_workplan_v12_part36_cont.md:267)"],[],"IMPROVE",False,
 "P-15 clause: Coherence 0 is never consequence-free. The curve is BLOCKED (content: Jordan's curve, B98).")

row("B35 as written has no temporal-dimension effect anywhere (P-01/P-11/P-14): Temporal Disjunction has no carrier and is scheduled by nothing",
 "GAP","characters",["subsystem","cross"],["P-01","P-11","P-14","TW-A.4"],["R","N"],
 ev("PARTIAL",["g6.md:canon guard (grep systems/threadwork/sim and engine/season for disjunction/co-movement finds only a comment collective.py:188; grep -i co-movement over every v12/v13 plan file: 0 hits)",
  "proposals/2026-10-16-verbs/2026-10-16-verbs-13-lexicon-threadwork.md:629 (M12: 'co-movement writes nothing ... Temporal Disjunction has no carrier')",
  "canon/philosophy/10_constraints.md P-01/P-11/P-14 (every operation co-moves in three dimensions)"],"0",None,False),
 ["g6.md:canon guard,S7"],[],"workplans/valoria_master_workplan_v12_part36.md","0 (plan) / canon",
 fx("NONE","Two defensible forms make different games: a stored mark on the operated record vs a drawn penalty on the target's next becoming. One term on an existing field, shape = design call [EDITORIAL: requires user approval].",None,False),
 [],[],"IMPROVE",True,
 "g6 did not file the row (read-only run). Philosophy governs mechanics (valoria-canon-guard): not rescued by the oracle's soundness. canon reads: 10_constraints.md only, not 06/07 in full.")

row("B35.03 swaps a uniform Leap charge for a uniform zero, so the Leap stays uniformly risky regardless of environment and operation type (P-15 clause 3)",
 "PLAN-DEFECT","plan",["subsystem"],["P-15","TW-B"],["R"],
 ev("PARTIAL",["workplans/valoria_master_workplan_v12_part36.md:145 (B35.03; HR-6: a Leap Failure writes no Coherence change)",
  "systems/threadwork/sim/operations.py attempt_leap (Ob set by TS band alone)","canon/philosophy/10_constraints.md:39 (the violation test)",
  "g6.md:canon guard P-15 row; B35.12's in_equilibrium Query exists in the same batch"],"0",None,False),
 ["g6.md:S6,canon guard"],[],"workplans/valoria_master_workplan_v12_part36.md","0 (plan)",
 fx("NEW","One Leap term reading B35.12's in_equilibrium Query and the working's depth (two existing reads); magnitude [EDITORIAL / OPEN - Jordan tuning].",None,False),
 ["B35.03 (workplans/valoria_master_workplan_v12_part36.md:145)","B35.12 (workplans/valoria_master_workplan_v12_part36.md; in equilibrium decided by place)"],[],"IMPROVE",True,
 "A proposal by g6, not run. Magnitudes are Jordan's.")

row("B35 ships P-10/P-15(1) failing: legibility_curve and coherence_band_floors are `()`, so R-07/R-08 'ADVANCES' claims cannot hold at close",
 "PLAN-DEFECT","plan",["subsystem"],["P-10","P-15","R-07","R-08"],["R"],
 ev("PARTIAL",["workplans/valoria_master_workplan_v12_part36_cont.md:135 (B35.16 `()` 'every arm equals today'), :267 (B35.25 legibility 1.0 for all)",
  "g6.md:canon guard P-10/P-15; t3.md:HOLD-DEFER B35.16/.20/.25 (B98 BLOCKED, no target)","ks_a.md:B35.16 UNANCHORED -> SALIENT-nominal; B35.20 'R-14' does not exist in requirements.yaml"],"0",None,False),
 ["g6.md:S16","t3.md:line 20","ks_a.md:lines 41-43"],["KS-A:B35.16 CHANGED to SALIENT-nominal","KS-A:B35.20 CONFIRMED UNANCHORED","KS-A:B35.24 CONFIRMED (inconsistent)"],"workplans/valoria_master_workplan_v12_part36_cont.md","0 (plan)",
 fx("CLOSE","State at B35's close that R-07/R-08 do not ADVANCE while the curve and floors are `()` (receipts at B35.25/.16) instead of letting them read ADVANCES.",None,False),
 ["B35.16","B35.25"],[],"EDIT",False,
 "Overlaps PLAN-124 (UNANCHORED rows). No code; claim-honesty edit. No source ran the closing arms.")

row("The d10 integer sampler and the one continuous sampler deal different odds for the same (pool, Ob): up to 0.085 in a band at integer obstacles",
 "DEFECT","combat",["engine","cross"],["SG-A.1","SG-A.5","TW-1"],["S"],
 ev("RAN",["cmd (reopened by digester): python /tmp/.../scratchpad/g6/r2_engine.py -> 'max over grid: 0.085'; pool 7/Ob 3 P(Failure) discrete .453 vs continuous .538; pool 15/Ob 5 .318 vs .373",
  "g6.md:SG-A (R2b sampled at n=20,000 on the real code paths: pool 15/Ob 5 .317 vs .371, 2-sigma +-.007)",
  "engine/dice_engine/dice_engine.py:211 continuous_engine_sample vs :199 roll_pool (integer d10 face rule); no continuity correction at the band edge"],"0",None,True),
 ["g6.md:SG-A,R2,S4,S5,cut table 'INTEGER sampler'","p1_A3.md:TW-1 (S defect noted)","p1_A5.md:G9 (iii)"],["KS-C:TW-1 integer-pool-vs-continuous CONFIRMED deferred"],"engine/dice_engine/dice_engine.py","2 (engine)",
 fx("NONE","Whether the one sampler should carry a +0.5 continuity correction is A-5's joint calibration (B98, Jordan's): evidence, not a fix. Moving the oracle to the one sampler is a behaviour mover.",None,False),
 ["B35.10 UNDECIDED (9)(ii) -> B98 'BLOCKED (design: no target reading)' (workplans/valoria_master_workplan_v12_part36.md:78); no row for the sampler gap (g6: 'continuity' 0 hits in engine/, modules/, hole register, references/)"],[],"IMPROVE",True,
 "Magnitude at pools 15-21 is 0.026-0.058 per band and ~0.08 at pool 7-10 (the realm pool-8 practitioner). The continuous form is harsher by about half a success at every edge.")

row("continuous_engine_sample's docstring says 'statistically equivalent to discrete'; it holds for mean and variance only",
 "STALE","combat",["engine"],["SG-A.1"],["S","E"],
 ev("RAN",["engine/dice_engine/dice_engine.py:218 ('Canon: params/core.md §Continuous Engine -- statistically equivalent to discrete.'; reopened)","COMBAT-051's measurement (max band-probability gap 0.085)"],None,None,True),
 ["g6.md:S5"],[],"engine/dice_engine/dice_engine.py","2 (engine)",
 fx("CLOSE","One docstring line: 'same mean and variance; at integer obstacles its band odds run up to 0.085 harsher than the d10 lattice it is drawn from (no continuity correction)'.",1,True),
 [],["COMBAT-051"],"EDIT",False,
 "The docstring is the claim the gap contradicts; the engine itself is Jordan's (A-5).")

row("B35.10 says 'parity holds' across moving the oracle onto a different sampler; the move is an undeclared behaviour mover",
 "PLAN-DEFECT","plan",["subsystem"],["TW-1","SG-A"],["S"],
 ev("PARTIAL",["workplans/valoria_master_workplan_v12_part36.md:78 UNDECIDED (9)(ii) ('the module's pool arithmetic stays the oracle's (parity holds)'); workplans/valoria_master_workplan_v12_part36_cont.md:12 (B35.10 step 4: 'one sampler, one pool rule')",
  "g6.md:SG-A (R2: 0.026-0.058 per band at pools 15-21; ~0.08 at pool 7-10)"],"0",None,False),
 ["g6.md:S4,cut table"],[],"workplans/valoria_master_workplan_v12_part36_cont.md","0 (plan)",
 fx("CLOSE","Declare the move a behaviour mover with R2's table instead of 'parity holds' (B35.10 step 4 / UNDECIDED (9)).",None,False),
 ["B35.10"],["COMBAT-051"],"EDIT",False,
 "g6 did not open B35.10's step 4 gate in code. Also see PLAN-144 (pool-range reading missing from the batch gate).")

row("Threadwork and knots run three pool rules and two obstacle scales beside the season's one rule and one scale",
 "DEFECT","characters",["subsystem","cross"],["SG-A.2","SG-A.3","TW-1"],["S"],
 ev("RAN",["systems/threadwork/sim/operations.py:127-139 _actor_pool = 2 x Spirit + 3 + TS//10 (22/15/16/8 for the four realm persons); systems/fieldwork/sim/knots.py form_knot pool = 2 x Spirit (no +3, H-182)",
  "engine/dice_engine/sigma_leverage.py:226 pool_of (the season's one rule); systems/threadwork/sim/params.py DEPTH_OB Fibonacci 1/2/3/5/8/13 vs rosters.yaml obstacle_terms even line 2.4 + level 0/0.8/1.6/2.4",
  "g6.md:SG-A (K1 measured season pools 7-16.5; A3's '2-6' retracted)"],"0",None,True),
 ["g6.md:SG-A","p1_A3.md:TW-1","s3.md:line 14","k1.md:NARROWED A3 pool 2-6 wrong"],["K1:A3 season pool '2-6' WRONG, measured 7-16.5","KS-C:TW-1 CONFIRMED deferred"],"systems/threadwork/sim/operations.py","2",
 fx("NONE","Deferred by the plan: B35.10 UNDECIDED (9)(ii) keeps the oracle's arithmetic, re-expression parked at B98 'BLOCKED (design: no target reading)'. g6 supplies the target reading: R1's per-person band table at the four realm persons' pools.",None,False),
 ["B35.10 UNDECIDED (9)(ii) (workplans/valoria_master_workplan_v12_part36.md:78)","PLAN-144 (batch gate lacks a pool-range reading)"],[],"IMPROVE",False,
 "s3 calls this the only Part 1 S defect in its four batches with no owner after the plan runs. The ladders overlap at the oracle's low end.")

row("B35's BATCH GATE names three parity test files deleted at 43da21c37; only test_threadwork_mending_parity.py exists",
 "PLAN-DEFECT","plan",["subsystem"],["TW-1"],None,
 ev("RAN",["workplans/valoria_master_workplan_v12_part36.md:34 (BATCH GATE: python -m pytest tests/valoria/test_threadwork_resilience.py tests/valoria/test_threadwork_mending_parity.py tests/valoria/test_coherence_elastic_plastic.py engine/tests/test_thread_mending_ed871.py)",
  "cmd: ls tests/valoria/test_threadwork_resilience.py tests/valoria/test_coherence_elastic_plastic.py engine/tests/test_thread_mending_ed871.py tests/valoria/test_threadwork_mending_parity.py -> the first three: No such file; the fourth exists (reopened)"],None,None,True),
 ["g6.md:S3,receipt 4"],[],"workplans/valoria_master_workplan_v12_part36.md","0 (plan)",
 fx("CLOSE","Re-point or drop the three deleted files (the 'parity gate of the move' is then only test_threadwork_mending_parity.py); the deletion commit is 43da21c37 (#627, 2026-11-22) per g6.",1,True),
 ["B35 BATCH GATE (workplans/valoria_master_workplan_v12_part36.md:34)"],[],"EDIT",False,
 "The commit id and date are g6's; not re-derived. g6 also names B35.10 step 4's `attr.mind.will`: the descriptor registry still resolves it as an alias (references/descriptor_registry.yaml:54), so that sub-claim is NOT carried here.")

row("hole row H-332 edge (1) says a self-knot formed 216 of 300; form_knot refuses oneself at HEAD (0 of 300)",
 "STALE","fieldwork",["subsystem"],["TW-C","H-332"],None,
 ev("RAN",["systems/fieldwork/sim/knots.py:182-184 form_knot first branch `if actor_a == actor_b: return None` (reopened)",
  "g6.md:R4 (cmd: python g6/r4_knots.py: form_knot('a','a') formed 0 of 300; Close 83 / Distant 101 / none 116 of 300 with every prerequisite)",
  "engine/season/hole_register.yaml:6236 (H-332 row text: 'form_knot('a','a') formed a knot in 216 of 300')"],"0",None,True),
 ["g6.md:TW-C,S11"],[],"engine/season/hole_register.yaml","0/register text",
 fx("CLOSE","Narrow the row: refused at HEAD, 0 of 300 (g6 S11).",1,True),[],[],"EDIT",False,
 "Edges (2) and (3) of H-332 (apply_knot_loss caller, retired bonds) were not re-checked here.")

row("knots.py COHERENCE_BAND_STRAIN_PACING is keyed on the retired `Severed` band and read by no code",
 "DEAD","fieldwork",["subsystem"],["TW-C","S10"],["E"],
 ev("RAN",["systems/fieldwork/sim/knots.py:102 COHERENCE_BAND_STRAIN_PACING (reopened)",
  "cmd: grep -rn COHERENCE_BAND_STRAIN_PACING --include=*.py --include=*.json -> knots.py:102, engine/engine_params/sim_params.json:52180 (exported only), .audit census (reopened)",
  "g6.md:TW-C,S10"],None,None,False),
 ["g6.md:TW-C,S10"],[],"systems/fieldwork/sim/knots.py","2 oracle (reference)",
 fx("CUT","Delete the constant and re-derive sim_params.json (export_sim_params --build).",-8,False),[],[],"CULL",False,
 "Tiny; the row is exported to the port's sim_params.json, so the export re-derive is part of the cut.")

row("knots.py gate and pool read Attunement-less retired `bonds` (silent getattr default); strain is one scalar gauge",
 "DEFECT","fieldwork",["subsystem"],["TW-C","P-12"],["R","S"],
 ev("RAN",["systems/fieldwork/sim/knots.py:189-194 (bonds_a = getattr(actor_a_obj, 'bonds', 0): a silent default; reopened)",
  "references/descriptor_registry.yaml:314 (bonds retired from the season roster, CR-84) per g6",
  "g6.md:TW-C (a carried knot could not read bonds from a season Person); P-12 failure shape: 'a single generic strain value'"],"0",None,True),
 ["g6.md:TW-C,canon guard P-12","p3a1.md:B25.01 step 2"],[],"systems/fieldwork/sim/knots.py","2 oracle (reference)",
 fx("CLOSE","Carried for the bonds read: B25.01 step 2 (gate and pool read Attunement; KNOT_ATTUNEMENT_MIN 5 [ASSUMPTION; Jordan to correct]; module_contracts fieldwork unplugged.state loses its Bonds row). Strain-as-scalar: B35.02/B35.24 design 'the kinds'.",None,False),
 ["B25.01 (workplans/valoria_master_workplan_v12_part30_cont.md:88)","B35.02/B35.24 (workplans/valoria_master_workplan_v12_part36_cont.md)"],[],"EDIT",False,
 "B35.28 (`knot` effect) is HELD on B35.30; tie / knot is not in resolvable_verbs() (trace edges A0647-A0649 DEAD), 86 formed / 0 offered.")

row("CONFLICT: B25.01 step 1 makes knots.py's conviction import load-bearing (raise) vs delete both lateral writes and cut conviction.py",
 "CONFLICT","fieldwork",["subsystem"],["CH-1","TW-C","B25.01"],["S"],
 ev("RAN",["workplans/valoria_master_workplan_v12_part30_cont.md:92 (B25.01 step 1: delete both try/except; the oracle should raise)",
  "systems/fieldwork/sim/knots.py:351-369,377-382 (late import of apply_conviction_scar inside try/except (ImportError, AttributeError): pass; reopened)",
  "g6.md:R4 (proxy cut, import blocked: the break still reports conviction_scar = 1, nothing lands, nothing raised; the un-cut path writes conviction.py's module-level store, e.g. {'honour': 1}, which no season code reads)",
  "workplans/valoria_master_workplan_v12_part36.md B35.05 module rule ('no world argument, no module store; the delta is returned')"],"0",None,True),
 ["s2.md:B25.01 (line 25)","s6.md:CH-1 (lines 79,163)","ks_c.md:CH-1","t2.md:B25.01","k1.md:NARROWED conviction.py","g6.md:CV-K,S8,S9","o5.md:CH-01"],["K1:NARROWED (cull FALSE as filed)","KS-C:CONFIRMED collision with B25","G6:NARROWED (free for the game, not for knots.py)"],
 "workplans/valoria_master_workplan_v12_part30_cont.md","0 (plan) / 2 oracle",
 fx("NONE","Not adjudicated. Two readings of one plan step: drop the cull because B25.01 makes the import load-bearing, or re-aim B25.01 to delete the lateral writes then cut conviction.py (256 lines). HYGIENE-049 records g6's form.",None,False),
 ["B25.01 (workplans/valoria_master_workplan_v12_part30_cont.md:88)"],[],"n/a",False,
 "Same facts, different disposal. Related: PLAN-132 (the new test observes no game state), PLAN-065. Left for Fable.",
 conflicts=[{"source":"s2.md B25.01; s6.md; ks_c.md; t2.md; k1.md","claim":"cull dropped: B25.01 deletes the try/except so the conviction.py import becomes load-bearing (the K1-correct disposal)","evidence":"p30c:96 step 1; knots.py:348/365,374/378 as read by s2"},
            {"source":"g6.md CV-K/S8/S9; o5.md CH-01","claim":"B25.01 as written entrenches a lateral write into a second owner of the scar (the module-global store); delete both lateral writes instead, then cut conviction.py","evidence":"g6 R4 (3)/(4): un-cut path lands in conviction.py's private store that no season reads; B35.05's module rule forbids it for the sibling oracle"}],adjudicated=None)

row("The five Ob-shift display functions (eff_ob, effective_ob, sigma_space_ob_shift, eff_sigma, p_success) have no game caller",
 "DEAD","combat",["engine"],["SG-1","SG-A.4"],["E","S"],
 ev("FULL",["engine/dice_engine/sigma_leverage.py:156 eff_sigma, :165 sigma_space_ob_shift, :174 eff_ob, :185 effective_ob, :319 p_success (reopened)",
  "o5.md:DICE-02 (rg -w over engine/season, modules, substrate non-test: a docstring mention modules/combat/core.py:110-111 and a fixtures comment)",
  "g6.md:S13 (callers re-confirmed: engine/tests/test_sigma_leverage_parity.py, tools/gen_sigma_parity_goldens.py, tests/sim/v32-*, engine/reference/)","io_sites.md:K9p.29 (effective_ob: test-only-caller)"],None,None,False),
 ["p1_A3.md:SG-1","p1_A5.md:196","k1.md:NARROWED","o5.md:DICE-02","g6.md:S13","s6.md:69,162","ks_c.md:SG-1"],["K1:NARROWED (~40 lines + 2 CI tests engine/tests/test_sigma_leverage_parity.py:184-228 + golden rows; no game value)","KS-C:Confirmed uncarried"],
 "engine/dice_engine/sigma_leverage.py","2 (engine)",
 fx("CUT","Cut the five functions with their parity-golden rows and the two CI tests in one commit; the golden re-pin is then intended (CLAUDE.md §7).",-40,True),[],[],"CULL",False,
 "Same claim as HYGIENE-050 (dedupe at merge). The retracted Ob-shift form is kept 'display only' beside the live mu-shift; band_odds/net_boost/record_odds give the displayed odds.")

row("dice_engine.BandExtension (the ED-SC-0032 injection seam) has no production injector: tests and a proposals script only",
 "DEAD","combat",["engine"],["SG-A"],["E"],
 ev("PARTIAL",["engine/dice_engine/dice_engine.py:90 BandExtension, :230 degree_from_net(extension=...); engine/dice_engine/sigma_leverage.py:417-420 (the SC05 kernel degree_extension.py is retired (B24.33); a test-local double carries the rule)",
  "cmd: grep -rln BandExtension --include=*.py . -> engine/tests/test_sigma_leverage_parity.py, tests/valoria/test_dice_engine_properties.py, tests/valoria/test_band_extension_seam.py, tests/valoria/test_degree_ladder_single_owner.py, proposals/2026-09-04-degree-sweep/arm5_social.py (reopened); grep 'extension=' non-test: docstrings only",
  "io_sites.md:K9p.2 (R {in_file 0, ext test 12, engine_season_core_files 0}; test-only-caller)"],None,None,False),
 ["io_sites.md:K9p.2"],[],"engine/dice_engine/dice_engine.py","2 (engine)",
 fx("NONE","No production injector remains; the seam is kept by ED-SC-0032 and enrolled by test_degree_ladder_single_owner ('a named, declared policy'). A cut needs its own control; not proposed here.",None,False),
 [],[],"IMPROVE",False,
 "Flagged only by the I/O inventory (name-token based: nonzero counts are upper bounds, zeros firm); the zero here was re-run by grep.")

row("Live scars are nearly uniform across persons: three duellists carry identical scar counts, because scars come from acts everyone witnessed",
 "DEFECT","characters",["subsystem"],["CH-1","NERS:R"],["R"],
 ev("RAN",["p1_A3.md:127 (cmd: realm seed 0, 2 seasons: p_npc_007, p_npc_010 and p_npc_086 carry IDENTICAL scar counts: individuality 16, liberty 19, love 18, justice 16 ...; scar.taken 484 events)",
  "engine/season/loop/resolve.py:995-1050 _scar_witnesses (per-observer scar per violated pursuit, magnitude by the verb's cells and the observer's affiliation)"],"0",2,True),
 ["p1_A3.md:CH-1,line 130"],["KS-C:CH-1 (conviction.py cull part) CONFIRMED"],"engine/season/loop/resolve.py","2; §C.2",
 fx("NONE","Tagged IMPROVE by p1_A3 ('scars nearly uniform across persons'); no repair specified. A degree-reading (result not verb) would be a design change; H-468 scar_vindication is the nearest arm (o5 PC-25).",None,False),
 [],[],"IMPROVE",False,
 "One seed, two seasons. The identical counts may reflect 86 persons witnessing the same few acts rather than a flaw in the per-observer rule; p1_A3 does not separate them.")

row("Oracle reach: a whole season makes 0 calls into systems/threadwork, systems/characters or fieldwork knots (sys.modules check)",
 "HOLDS","characters",["cross"],["TW-1","CH-1","G8"],["S"],
 ev("RAN",["p1_A3.md:62,128 (after the two-season realm run sys.modules holds no systems.threadwork or systems.characters)",
  "g6.md:R3 (calls into systems/ = NONE; sys.modules systems.* = [] after one season; find called 16x)",
  "references/module_contracts.yaml / p2_C3.md:modules table lines 32-33 (systems/threadwork/sim 'unwired - TRUE'; systems/characters/sim 'unwired - TRUE')"],"0",2,True),
 ["p1_A3.md:CH-1,TW-1","g6.md:R3","p2_C3.md:roster rows"],["K2:C3 roster rows TRUE"],None,"2 oracle (CLAUDE.md §7: reference the port validates against)",fx("NONE"),[],[],"RETAIN",False,
 "Oracle files are reference, not a work list (HYGIENE-060). Not-reached is the checked fact; whether each is cut or carried is COMBAT-059/060/044.")

row("HOLDS: module <-> season is one typed record each way, and a duel pauses and resumes inside RESOLVE",
 "HOLDS","seams",["cross"],["G9","XS-1"],["S"],
 ev("RAN",["p1_A5.md:117,225 (PAUSES: the duel pauses and resumes inside RESOLVE (HOLDS); TRANSITIONS: module<->season is one typed record each way, 'the best-built property of the whole game'; the court opens and never resumes: GOVERN/SOCIAL)",
  "p1_A3.md:XS-1 (typed-outcome seam: module returns a record, host reads it; no scripting of who wins, Jordan 2026-09-04)","o5.md:PC-01,PC-09 (PersonalCombatInput in, CombatOutcome out, adapter writes nothing)"],"0",2,False),
 ["p1_A5.md:G9","p1_A3.md:XS-1","o5.md:PC-01,PC-09"],[],None,"2; 04 §A.2 / holonic §43",fx("NONE"),[],[],"RETAIN",False,
 "The scene returns but its verdict does not re-enter the strategic layer (COMBAT-029): the seam is sound, the consumer is missing.")

TM={2: 'HOLDS: season-scale fights have graded outcomes, ~10% lethality at equal stats, a yield exit, lasting wounds, closed seats', 4: "HOLDS: a fight's body, capability, capture, tending, scar and trail outputs are written and read by real consumers", 5: 'HOLDS: the one dice sampler equals its closed form within 0.006, shifts the mean not the obstacle, is monotone and bounded', 8: 'HOLDS: the threadwork oracle is right on scale order and cost; the premise is ruled in scope (ED-WR-0010); no false N-line', 9: 'HOLDS: deliberate departures: no grievance fade, absent kin hear by tell, fight is context-gated, plot is seat-holder-only', 10: 'HOLDS: the duel chain forms and executes from authored disputes (challenge 28 formed/9 attempted/9 executed, 0 refused)', 12: "HOLDS: H-349 (none vs light armour do not differ) still true at HEAD; its row already carries the record; tuning is Jordan's", 13: 'Kit choice is unbalanced: heavy armour and reach weapons dominate (heavy 96% vs none; spear .84 vs arming .42); cost unmeasured', 14: 'hole row H-263 says a beaten fighter has no exit but death (200/200 lethal); at HEAD lethality is 4/40 and a yield exit exists', 15: 'hole row H-350 says every person fights with the same weapon and armour; the realm now seeds kits (Endurance spread 1..6)', 16: 'L2 INVERTED: a beaten man is recorded as having declared the fight; his attacker and a bystander hold the grievance against HIM', 17: 'L2/L4: the struck man does not see who struck him, so the defence violence context never opens for the victim (7/7)', 18: "The premise's entry act is absent: no verb insults or humiliates, and 'answer with words' is court speech needing a docket", 19: 'Relative strength is not an input to challenging: a clerk (End 1) challenges a champion (End 6) as readily as an equal', 20: 'accept ranks 76 of ~77 by temperament and the regard of the challenge PAPER: a -5 row toward the challenger moves it 0.00', 22: 'A challenge Record is not spent by the duel it licensed: the same challenge is accepted and fought again', 23: "A duel settles no dispute: holds_dispute stays True 10/10 whoever won; ED-IN-0336 ('a martial means to resolve') unimplemented", 24: 'CONFLICT: does a duel CREATE the reverse dispute? realm run says yes; tiny_world at justice 3 does not reproduce it', 25: 'forgive cannot end a duel feud: it removes stance rows, a duel grievance is deed-made, and no duel writes a stance row', 26: "B28.05's gate 'forgive attempted above 0' cannot pass unless a motive build values forgive (formed 13, attempted 0)", 27: 'duel.yielded is told only to the room: no event_reach row, so neighbours learn the wound and not the yield', 29: 'Event.ending (who prevailed) has no game consumer: only harnesses, the content hash and a witness path returning [] read it', 30: 'A spared felling reads `undecided` for BOTH parties: 121 of 121 at death terms; 4 of 10 season blood duels with a wound', 31: 'Kin and friends take up no quarrel: bond:kin is read by nothing; a stranger in the room avenges exactly as a kinsman', 32: "The log does not link the story: every Event's causes holds only its own act id, so challenge -> accept -> fight is not a chain", 34: 'Fighting identity never reaches a season fight: traditions, techniques, axes, dispositions are empty in 20 of 20 records', 36: 'A played person cannot concede a duel: ROUND_CHOICES is engage/withdraw/switch only; the declared-Yield path is dead', 39: 'fight forms 0 times in every computed season: violence is licensed only by war, a warrant-addressed crime or defence', 40: 'Belief-odds for accept sample 3,960 module fights for 2 duels (12% of run time), recomputed in identical triples', 41: "A person's kit is fixed at build: no site yield produces any arms_* or harness_* kind, so nothing in play re-arms anyone", 42: "No score term reads an actor's own Thread creed: 4 sensitive persons offered thread_read 4/4, chose it 0 times in 8 person-seasons", 44: 'Thread use, cost, knots and ruin are ASSERTED in the season: no Person.coherence carrier, no thread operation verb', 46: 'The whole elastic range returns each season (ELASTIC_RETURN_PER_SEASON = ELASTIC_RANGE = 6): cost bites only in-season', 48: 'B35 as written has no temporal-dimension effect (P-01/P-11/P-14): Temporal Disjunction has no carrier and no schedule', 49: 'B35.03 swaps a uniform Leap charge for a uniform zero: the Leap stays uniformly risky whatever environment/type (P-15 cl.3)', 50: "B35 ships P-10/P-15(1) failing: legibility_curve and coherence_band_floors are `()`, so R-07/R-08 'ADVANCES' cannot hold", 51: 'The d10 integer sampler and the one continuous sampler deal different odds at the same (pool, Ob): up to 0.085 in a band', 59: "CONFLICT: B25.01 makes knots.py's conviction import load-bearing (raise) vs delete both lateral writes and cut conviction.py", 60: 'The five Ob-shift display functions (eff_ob, effective_ob, sigma_space_ob_shift, eff_sigma, p_success) have no game caller', 62: 'Live scars are nearly uniform across persons: three duellists carry identical scar counts (scars come from witnessed acts)', 63: 'HOLDS: oracle reach: a whole season makes 0 calls into systems/threadwork, systems/characters or fieldwork knots'}
for i,t in TM.items():
    rows[i-1]['title']=t
    if len(t)>120: BAD.append((rows[i-1]['id'],'newtitle',len(t)))
TT=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/dg_combat/titles.json'))
for i,t in TT.items(): rows[int(i)-1]['title']=t
BAD2=[(r['id'],len(r['title'])) for r in rows if len(r['title'])>120]
print('BAD2',BAD2)
rows[34]["evidence"]["cites"][0]+=" (reopened: docstring :277-281, plans=({}, {}) at :365)"
rows[35]["evidence"]["cites"][0]+=" (reopened)"
rows[36]["evidence"]["cites"][0]+=" (reopened: trace-is-read-by-none comment confirmed; the absence of readers is o5's rg)"

k=row("KILLED: 'every mortal draw degree reads partial (284/284)' was a probe artifact of one constant mortal key, not a finding",
 "DEFECT","combat",["subsystem"],["PC-11"],None,
 ev("RAN",["o5.md:R5 (cmd: python o5/mortal3.py, cause-keyed mortal draws: mortal degrees fail 162 / partial 49 / success 46 / overwhelming 26 of 283 fellings; the predecessor module.py (b) with ONE constant key gave 284/284 partial)"],"0",None,True),
 ["o5.md:R5 (self-correction)"],["O5:self-corrected (R5 supersedes module.py (b))"],None,"2",fx("NONE"),[],[],"n/a",False,
 "killed_by: o5's own re-run with cause-keyed draws. Noted so nobody re-reads the fixed-key figure as a finding.",status="KILLED",killed_by="O5:R5")
k=row("KILLED: 'season pools are 2-6, threadwork 15-21 dice' (A3's ladder claim): measured season pools are 7-16.5",
 "DEFECT","characters",["engine"],["SG-A.2","TW-1"],["S"],
 ev("RAN",["p1_A5.md:32 (K1's measurement: season pools 7-16.5; argue 10.0, forge 7.5-13.5, survey 8.0-16.5, lie 8.6-15.8 = pool_add 6 + attribute, H-420/H-421)",
  "k1.md:NARROWED ('A3 season pool 2-6 wrong, measured 7-16.5')","t3.md:line 19 (the ladders OVERLAP at the oracle's low end)"],"0",None,False),
 ["p1_A3.md:TW-1 line 136","k1.md:NARROWED","t3.md:line 19","s3.md:line 14"],["K1:KILLED (the 2-6 range)","KS-C:TW-1 confirmed deferred (the sampler/Ob-scale defect remains: COMBAT-051/054)"],None,"2",fx("NONE"),[],[],"n/a",False,
 "killed_by: K1. What survives is the sampler type and the Ob scale, not the pool-size gap.",status="KILLED",killed_by="K1")
k=row("KILLED: 'a yield is held by 0 non-party witnesses' was a classification artifact: the in-room witness was himself a challenger",
 "DEFECT","combat",["subsystem"],["PC-3","FEUD.L8"],None,
 ev("RAN",["o5.md:PC-20 ('p1_A3's \"0 non-party duel.yielded claims\" was a classification artifact: the in-room witness p_npc_086 is himself a challenger and was counted as a party')","o5.md:R3 (duel.yielded held firsthand by the 2 parties + 1 non-party in the room)"],"0",1,False),
 ["p1_A3.md:PC-3 addendum (line 123)","o5.md:PC-20","s6.md:line 134 (carries the A3 figure forward)"],["O5:CORRECTED p1_A3's count"],None,"2",fx("NONE"),[],[],"n/a",False,
 "killed_by: o5. The gap itself stands (the yield reaches the room only, COMBAT-027); s6.md:134's 'bystander deposit unobserved (A3: 0 ...)' repeats the corrected figure.",status="KILLED",killed_by="O5:PC-20")

with open(OUT,"w",encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows)); print(BAD)
