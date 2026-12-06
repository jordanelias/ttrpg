# part 1 of SWITCHES generator: helpers + chooser dials (x1)
import json,re,glob
WP="workplans/"
A=WP+"valoria_master_workplan_v12_part44.md"; B=WP+"valoria_master_workplan_v12_part44_cont.md"; C=WP+"valoria_master_workplan_v12_part44_cont2.md"
HEAD={}
for f in sorted(glob.glob("/home/user/ttrpg/workplans/valoria_master_workplan_v12_part44*.md")):
    for n,l in enumerate(open(f),1):
        m=re.match(r"### (B98\.\d+) ",l)
        if m: HEAD[m.group(1)]=(f.split("/")[-1],n)
def cb(*ids):
    return [f"{i} (workplans/{HEAD[i][0]}:{HEAD[i][1]})" for i in ids]
OTHER={
 "B37.08":"B37.08 (workplans/valoria_master_workplan_v12_part32.md:219)",
 "B37.10":"B37.10 (workplans/valoria_master_workplan_v12_part32.md:255)",
 "B37p.05":"B37p.05 (workplans/valoria_master_workplan_v12_part34_cont.md:333)",
 "B43.01":"B43.01 (workplans/valoria_master_workplan_v13_part3.md:76)",
 "B44.07":"B44.07 (workplans/valoria_master_workplan_v13_part4.md:210)",
 "B44.05":"B44.05 (workplans/valoria_master_workplan_v13_part4.md:226)",
 "B47.07":"B47.07 (workplans/valoria_master_workplan_v13_part1.md:140)",
 "B45.01":"B45.01 (workplans/valoria_master_workplan_v13_part5.md:46)",
 "B20.19":"B20.19 (workplans/valoria_master_workplan_v12_part30.md:442)",
 "B25.20":"B25.20 (workplans/valoria_master_workplan_v12_part30_cont.md:443)",
 "B22.23":"B22.23 (workplans/valoria_master_workplan_v12_part33.md:676)",
 "B27.25":"B27.25 (workplans/valoria_master_workplan_v12_part31_cont.md:123)",
 "B27.28":"B27.28 (workplans/valoria_master_workplan_v12_part31_cont.md:158)",
 "B33.51":"B33.51 (workplans/valoria_master_workplan_v12_part38_cont.md:586)",
 "B38.61":"B38.61 (workplans/valoria_master_workplan_v12_part41.md:250)",
 "B39.24":"B39.24 (workplans/valoria_master_workplan_v12_part42_cont.md:70)",
 "B27.05":"B27.05 (workplans/valoria_master_workplan_v12_part31.md:175)",
 "H-191":"H-191 (workplans/valoria_master_workplan_v13_part4.md:125)",
}
def co(*ids):
    out=[]
    for i in ids:
        out.append(cb(i)[0] if i in HEAD else OTHER[i])
    return out
FX="engine/season/data/fixtures.py"; CH="engine/season/decision/choose.py"; PQ="engine/season/queries/person_q.py"
SIG="engine/season/seam/wrappers/sigma.py"; MC="modules/mass_battle/config.py"; MT="engine/season/loop/matter.py"
RE="engine/season/boot/realm.py"; WQ="engine/season/queries/world_q.py"; RS="engine/season/loop/resolve.py"
ROWS=[]; TAGS={}; PROBS=[]
def S(tag,title,kind,sub,premise,ners,grade,cites,seeds,seasons,control,sources,vb,owner,fixform,fixtext,lines,carrier,deps,nj,notes,status="OPEN",scale=("subsystem",),layer="2",nv=None,conflicts=None,saliency="n/a"):
    if len(title)>120: PROBS.append((tag,"title",len(title)))
    if len(fixtext)>400: PROBS.append((tag,"fix",len(fixtext)))
    if notes is not None and len(notes)>300: PROBS.append((tag,"notes",len(notes)))
    r={"id":None,"cat":"SWITCHES","title":title,"kind":kind,"subsystem":sub,"scale":list(scale),"premise":premise,"ners":ners,
       "evidence":{"grade":grade,"cites":cites,"seeds":seeds,"seasons":seasons,"control":control},
       "sources":sources,"verified_by":vb,"status":status,"owner":owner,"layer":layer,
       "fix":{"form":fixform,"text":fixtext,"est_lines":lines,"grounded":True},
       "carrier":carrier,"dependencies":deps,"saliency":saliency,"needs_jordan":nj,"notes":notes}
    if grade in("GREP","CLAIM") or nv: r["needs_verification"]=True
    if conflicts: r["conflicts"]=conflicts; r["adjudicated"]=None
    r["_tag"]=tag
    assert tag not in TAGS,tag
    TAGS[tag]=len(ROWS)+1
    ROWS.append(r)
NOTE_HEAD="x-runs at a676f9e17/2d205a843; engine+modules unchanged since 744ff2a92 (git diff empty, reopened at HEAD 2aded4cdb)."

# ---------------- A. chooser dials (x1)
S("regard_unit","regard_unit [SWITCH-ON stance]: the one dial that moves the choice off the draw; learned regard is 9-65x below stored while raw",
  "UNREACHED","chooser",["X1.regard_unit","O8-F-01","O4.regard-units","B98.09"],["R","S"],"RAN",
  ["x1.md:INSTRUMENT I re-rank, 86 first season-2 deliberations per seed: draw-decided 73->59 (s0), 72->68 (s1); 14/7 draw tops now decided by stance",
   "x1.md:INSTRUMENT II regard_stance (hash 401fb6d4, one season): conspire +12, commit +4, speak +33 all refused, invariants 0",
   "engine/season/data/fixtures.py:1592 (reopened: regard_unit='raw' shipped; sweep raw/stance)"],
  "0-1",2,True,["x1.md:PER-SWITCH TABLE regard_unit","x1.md:INSTRUMENT I","v4.md:O4 learned-regard row"],
  ["V4:CONFIRMED (learned regard 24.95x/65.2x below stored, seed 1; ratio conditional on both nonzero, stored nonzero in 30 of 365 pairs)"],
  FX,"DATA","regard_unit raw -> stance, one line. Under the ship-set learned regard is 9-10x below stored (from 25-65x). B98.09's own gate (median computed half >= 0.5) reads 0.25-0.37 so B98 would not ship it (see the B98.09 gate row).",1,
  co("B98.09"),[],False,"The one S1 duel death under this arm is a keyed-draw divergence, one event. Defect rows: CHOOSER-037, CHOOSER-004. "+NOTE_HEAD)
S("stance_clamp","stance_clamp [SWITCH-ON True]: hash EQUAL, no shipped row stacks regard past the 25 bound",
  "UNREACHED","chooser",["X1.stance_clamp","O8-F-01","B98.11"],["S"],"RAN",
  ["x1.md:INSTRUMENT II clamp: 07563b79 EQUAL to control, RR first/top differences 0 at both seeds",
   "x1.md:PER-SWITCH TABLE stance_clamp: nothing stacks past 25"],"0-1",1,True,["x1.md:PER-SWITCH TABLE stance_clamp","x1.md:INSTRUMENT II"],
  ["V4:PARTIAL (a boolean arm, not a weight; 82,904 is candidate scorings, not computed-and-multiplied-by-zero)"],
  FX,"DATA","stance_clamp False -> True, one line; B98.11 expects hash EQUAL and the measurement agrees.",1,co("B98.11"),[],False,"B98.11's rule would pick this value (EQUAL is its target).")
S("scar_group","scar_season_cap element + scar_lean_floor 0.2 + scar_vindication on [SWITCH-ON]: scars bounded and heal, but 82/86 still reach count 2",
  "UNREACHED","characters",["X1.scar_group","O8-F-01","O4.M3","B98.08"],["R","S"],"RAN",
  ["x1.md:INSTRUMENT II scarcap: scar.taken 252->78 (-69%), no act moved; scargroup: 91 + scar.healed 53 (vindication fires)",
   "x1.md:SHIP-SET REC2 seeds 0,1: scar.taken 484->168 / 508->190, healed 55 / 26",
   "x1.md:SHIP-SET REC: scar max per person after 2 seasons = 2 for 82 of 86 even with cap+floor+vindication"],
  "0-1",2,True,["x1.md:PER-SWITCH TABLE scar_season_cap","x1.md:SHIP-SET REC/REC2"],
  ["V4:PARTIAL (82/86 at 5+ CONFIRMED uncapped; 'nothing reads the count' WRONG: conviction_after_crisis reads >=3 at crisis_arm rule)"],
  FX,"DATA","Three one-line data edits at B98.08's owner. B98.08 is BLOCKED (A-114: target 8 seasons) but at two seasons the saturation it waits for is already measured, and the cap holds everyone below crisis (3): '0 by construction at two' (HD-26) holds.",3,
  co("B98.08"),[],False,"Defect row: EPISTEMIC-012 (saturation). Scars feed no score at scar_weight_shift 0, so no act moves.")
S("scar_weight_shift","scar_weight_shift 0.5 [SWITCH-ON-AFTER a scar bound]: moves 82/86 persons together at count 2 by season 2 under every scar arm",
  "UNREACHED","characters",["X1.scar_weight_shift","O8-F-01","B98.08"],["R","S"],"RAN",
  ["x1.md:INSTRUMENT II scarshift05: +38 resolved acts, draw-decided 74.7% (lowest single flip), commitment.made 5->16",
   "x1.md:SHIP-SET REC vs REC2: season 1 byte-identical (c38a5287) with and without the shift under the cap; count 2 reached by 82/86 at season 2",
   "engine/season/queries/person_q.py:1487 (cited by x1: shift acts at a count of 2; not reopened)"],
  "0-1",2,True,["x1.md:PER-SWITCH TABLE scar_weight_shift","x1.md:INTERACTIONS #2"],["V4:PARTIAL (crisis_weights early-returns at scar_weight_shift 0)"],
  FX,"NEW","Value 0.5 is fine once a scar bound keeps count 2 rare (owner loop/resolve.py::_scar_witnesses + scar_lean_floor); until then it moves nearly the whole cast together, which is not the premise (a man scarred twice shifts weight).",None,
  co("B98.08"),["SWITCHES_scar_group"],False,"Left out of REC2 for this reason.")
S("scruple","refusal_axis deontological_instrumental + scruple_temperature 0.2 [SWITCH-ON-AFTER BA1 cells]: at shipped cells it bans lie/forge",
  "UNREACHED","chooser",["X1.scruple","O8-F-01","B98.88","B10.32"],["R","S"],"RAN",
  ["x1.md:INSTRUMENT II scruple: lie 13->0, forge 8->2, scruple.overridden 0->1; SHIP-SET A: overridden 0->5 per seed",
   "x1.md:INSTRUMENT I scruple: top_d 2/3, draw 73/73"],"0-1",2,True,["x1.md:PER-SWITCH TABLE refusal_axis","x1.md:INTERACTIONS #6"],["V4:PARTIAL (dial census CONFIRMED; early-return at weight 0)"],
  FX,"DATA","Content edit first (BA1's alignment cells: forge 0.8, lie 0.5 on the axis sit above the cast's max share 0.69, so nearly everyone refuses), then two data lines. B98.88's licence step reads red at shipped cells and ships nothing.",2,
  co("B98.88"),[],False,"CHOOSER-023 is the dark-gate defect row. 'Everyone moves together' is B98.88's own falsifier.")
S("rank_step","rank_step 0.25 [SWITCH-ON]: prices acts on/for a person above your rank; listed in 63 of 6,847 obstacle compositions",
  "UNREACHED","chooser",["X1.rank_step","O8-F-01","A-105","B98.20"],["R"],"RAN",
  ["x1.md:Obstacle census (seed 0, 1 season): rank_gap listed in 63 of 6,847 compositions",
   "x1.md:INSTRUMENT II rank025: hash 83edb057, +1 resolved, argue +2 lie -2 oblige -2 train +2"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE rank_step","x1.md:Obstacle census"],[],
  FX,"DATA","rank_step 0 -> 0.25, one line. Per-band shift on the 63 acts not measured; B98.20 row 23's rule needs band counts and test_vb_a_formation A3, not run.",1,co("B98.20"),[],False,"Direction verified, magnitude unmeasured.")
S("cross_faction_steps","cross_chain_step 1.0 and faction_power_step 1.0 [SWITCH-ON-AFTER stakes term]: price acts the chooser never attempts",
  "UNREACHED","chooser",["X1.cross_chain","X1.faction_power","O8-F-01","A-105","B98.20"],["R","S"],"RAN",
  ["x1.md:Obstacle census: cross_chain listed in 0 of 6,847 compositions, faction_power 0 (confer attempted 0)",
   "x1.md:INSTRUMENT II cross1, fpow1: hash 07563b79 EQUAL"],"0",1,True,["x1.md:PER-SWITCH TABLE cross_chain_step/faction_power_step"],[],
  FX,"DATA","Ship the two values with the stakes term (B44.05/B47.07) in one commit; flipping now changes nothing. B98.20 rows 25/26 rule (a) k >= 1 fails, so B98 would not ship them.",1,
  co("B98.20")+co("B44.05"),[],False,"Defect rows: CHOOSER-001, CHOOSER-056.")
S("temper_gain","temper_gain -0.5 [SWITCH-ON]: a focused man strays less; the sign is negative, B98.13 plans a positive value that raises",
  "UNREACHED","chooser",["X1.temper_gain","O8-F-01","H-476","B98.13"],["R"],"RAN",
  ["x1.md:INSTRUMENT II temper05: -29 acts, outvoted 142->134, ties untouched; RR firsts 6/5",
   "x1.md:Plan defect found: temper(None, REALM_FIXTURES.sweep('temper_gain', 0.5)) -> ValueError outside (-1, 0] (ran)",
   "engine/season/decision/choose.py:823-827 (reopened: raises when not -1 < gain <= 0)",
   "engine/season/data/fixtures.py:1605 (reopened: sweep 0 / -0.5 / -0.75)"],"0-1",1,True,
  ["x1.md:PER-SWITCH TABLE temper_gain","x1.md:Plan defect found B98.13"],["V4:PARTIAL (dial read 1,548 times a season; CONFIRMED)"],
  FX,"DATA","temper_gain 0 -> -0.5, one line (the fixture sweep and H-476 name -0.5).",1,co("B98.13"),[],False,"A temperature cannot break a tie. The B98.13 plan defect is its own row. CHOOSER-027 is the dead-dial row.")
S("confliction_weight","confliction_weight 0.2 [SWITCH-ON]: religious strain damps the pursuit pull for persons holding an incompatible pair",
  "UNREACHED","characters",["X1.confliction_weight","O8-F-01"],["R"],"RAN",
  ["x1.md:INSTRUMENT II confl02: +9 acts, tend +12, train +7, draw-decided 84.4%; RR firsts 3/3"],"0-1",1,True,
  ["x1.md:PER-SWITCH TABLE confliction_weight"],[],FX,"DATA","confliction_weight 0 -> 0.2, one line; no B98 row exists for it (workplans grep: only part40.md:68 notes it stays damped).",1,[],[],False,
  "Not in REC2. CHOOSER-025 questions the all-axes damp.")
S("intent_disclosure","intent_disclosure 0.5 [SWITCH-ON]: a teller may tell an act he has chosen before doing it; no B98 position exists for it",
  "UNREACHED","epistemics",["X1.intent_disclosure","O8-F-01","H-190","H-191"],["R"],"RAN",
  ["x1.md:INSTRUMENT II intent05: -5 acts, speech.unheard +2, claim.deposited -85",
   "workplans/valoria_master_workplan_v13_part4.md:282 (reopened: 'H-190 has no B98 position in v12; H-191's trigger can never fire under the plan')"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE intent_disclosure"],[],FX,"DATA","intent_disclosure 0 -> 0.5, one line; H-191 (reconciling a declared intent) is its follow-on and its trigger can never fire until the flip exists.",1,co("H-191"),[],False,
  "CHOOSER-024 is the dead-dial row.")
S("connection_chance","connection_chance 0.6 [SWITCH-ON]: content only, nothing decides on the 'why' a witness attaches",
  "UNREACHED","epistemics",["X1.connection_chance","O8-F-01","B98.06"],["R"],"RAN",
  ["x1.md:INSTRUMENT II connect06: hash moved, 0 acts moved, 0 event-kind counts moved; readers: chronicle threads, decision/sheet.py:400 display only"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE connection_chance"],[],FX,"DATA","connection_chance 0 -> 0.6, one line (B98.06's value; its rule picks the same).",1,co("B98.06"),[],False,"Harmless and per premise, but no game reader: the emergence delta is 0.")
S("competence_gain","competence_gain 0.5 [SWITCH-ON-AFTER CR-83's separator]: scales confidence by attunement whatever the truth",
  "UNREACHED","epistemics",["X1.competence_gain","O8-F-01","H-200","CR-83"],["R"],"RAN",
  ["x1.md:INSTRUMENT II comp05: hash c666e6ca, 0 acts and 0 event-kind counts moved","x1.md:PER-SWITCH TABLE competence_gain: H-200 no lie/truth separator"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE competence_gain"],["V4:PARTIAL (dial read 16,358 times; early-return at weight 0)"],FX,"NONE","Hold until the lie/truth separator (CR-83) exists; flipping now scales confidence by attunement regardless of truth, which is not the premise.",None,[],[],False,"No B98 row.")
S("sworn_bond","sworn_bond 0.5 [SWITCH-ON, inert until a killing]: a judge sworn to the victim's seat regards the killer worse",
  "UNREACHED","characters",["X1.sworn_bond","O8-F-01","B98.93","H-459"],["R"],"RAN",
  ["x1.md:INSTRUMENT II sworn05: hash 07563b79 EQUAL; needs a killing and a judge sworn to the victim's seat (none at control)"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE sworn_bond"],[],FX,"DATA","sworn_bond 0 -> 0.5, one line; harmless and inert at control. B98.93 ships it only 'if the realm shows it', so B98 ships nothing.",1,co("B98.93"),[],False,"Inert until killings occur.")
S("rival_gain","rival_gain 0.5 [SWITCH-ON, inert until rumour has named mouths]: a rival's report is discounted",
  "UNREACHED","epistemics",["X1.rival_gain","O8-F-01","B98.16"],["R"],"RAN",
  ["x1.md:INSTRUMENT II rival05: hash 07563b79 EQUAL (rides the named-teller channel: 17-20 claims per 86 ledgers)"],"0",1,True,
  ["x1.md:PER-SWITCH TABLE rival_gain"],[],FX,"DATA","rival_gain 0 -> 0.5, one line; B98.16's rule (a) k >= 1 likely fails so B98 would ship nothing. Does not carry H-337's polarity (CHOOSER-040 conflict).",1,co("B98.16"),[],False,"Inert until the reach mouth exists (EPISTEMIC-001).")
S("risk_gain","risk_gain 0.5 [SWITCH-ON]: an act that may cost the body weighs less; the season's one duel is declined",
  "UNREACHED","combat",["X1.risk_gain","O8-F-01","B98.15","PC-3"],["R"],"RAN",
  ["x1.md:INSTRUMENT II risk05: hash 488a12ec, accept -1, duel.yielded -1, body.changed -1; RR risk nonzero in 8/6 deliberations, decides none",
   "x1.md:SHIP-SET REC2 s0: accept 2->0 (both duels declined)"],"0-1",2,True,["x1.md:PER-SWITCH TABLE risk_gain"],["V4:PARTIAL (risk_term returns 0.0 before computing at weight 0)"],
  FX,"DATA","risk_gain 0 -> 0.5, one line. B98.15's rule needs 'exposed attempts by the wounded fall at every seed' which cannot fall from 0 at control seed 1, so B98 would likely ship nothing.",1,co("B98.15"),[],False,"CHOOSER-019 is the P(self hurt) defect.")
S("nerve_gain","nerve_gain -0.25 [DEAD]: no reader exists, judgement_rows(CHOICE_EXPOSURE) is empty",
  "DEAD","chooser",["X1.nerve_gain","O8-F-01","H-480","B98.15"],["N"],"RAN",
  ["x1.md:INSTRUMENT II risk05+nerve: hash 488a12ec = risk05","x1.md:INSTRUMENT I risk05+nerve identical at every row; judgement_rows(CHOICE_EXPOSURE) = [] (ran)"],"0-1",1,True,
  ["x1.md:PER-SWITCH TABLE nerve_gain","x1.md:INTERACTIONS #3"],["V4:PARTIAL (nerve_gain read 0 times; 'computed and multiplied by 0' WRONG)"],
  FX,"NEW","Needs one choice_exposure roster row (content, H-480) before the dial can do anything; with risk_gain on and the row absent it is still a no-op.",1,[],[],False,"CHOOSER-027 holds the defect row; B98.15 leaves it for want of the row.")
S("aim_gain","aim_gain 1.0 [SWITCH-ON-AFTER stakes term]: fires on 12 candidates, decides none; needs a goals.yaml need question plus a live commit",
  "UNREACHED","chooser",["X1.aim_gain","O8-F-01","B98.14","O2-A2"],["R"],"RAN",
  ["x1.md:INSTRUMENT II aim1: hash 07563b79 EQUAL, aim nonzero on 12 candidates; RR aim in 0 deliberations",
   "x1.md:SHIP-SET A/REC2: aim nonzero 0 at s0, 159-162 candidates at s1, decides 0"],"0-1",2,True,["x1.md:PER-SWITCH TABLE aim_gain"],["V4:PARTIAL (aim_term returns 0.0 at weight 0)"],
  FX,"DATA","Harmless at 1.0 now; ship with the stakes term (B44.05) and O2-A2's occasion stamp. B98.14's share rule does not move, so B98 ships nothing.",1,co("B98.14","B44.05"),[],False,"CHOOSER-016 is the shape defect; CHOOSER-055 the gate defect.")
S("confer_fit_weight","confer_fit_weight 0.5 [SWITCH-ON-AFTER stakes term]: fit is computed on 3,785-9,110 confer candidates a run and decides none",
  "UNREACHED","chooser",["X1.confer_fit_weight","O8-F-01","B98.01"],["R"],"RAN",
  ["x1.md:INSTRUMENT II fit05: hash 07563b79 EQUAL, fit nonzero on 3,785 confer candidates; SHIP-SET A: 9,110, decides none (confer attempted 0)"],"0-1",2,True,
  ["x1.md:PER-SWITCH TABLE confer_fit_weight","x1.md:INTERACTIONS #4"],["V4:PARTIAL (fit_term returns 0.0 at weight 0)"],FX,"DATA",
  "Ship with B44.05 in one commit: fit is the one dial that reads an operand (the `to` of confer, choose.py:405) and so the one reader that can break same-seat ties. B98.01's rule needs k >= 1 contested confers (k = 0).",1,
  co("B98.01","B44.05"),[],False,"CHOOSER-018, CHOOSER-056.")
S("stance_scale","stance_scale 0.8 [KEEP-OFF until the stakes term]: undoes regard_unit, floods oblige, reaches dark verbs only as refusals",
  "HOLDS","chooser",["X1.stance_scale","O8-F-01","B98.07","K1#2"],["S","R"],"RAN",
  ["x1.md:INSTRUMENT I scale08/04/02: draw-decided 69-78 against base 73/72, ties 47->33 at 0.2, oblige 40/86 and 48/86 first picks vs 25/32",
   "x1.md:INSTRUMENT II scale08: argue -125, oblige +70, confer/dispatch/move/revoke now attempted",
   "x1.md:SHIP-SET C (seed 0, 2 seasons): confer attempted 104 made 0, succeed 5 made 0, move 2 made 2, dispatch 1 made; oblige 318->469; acts -11%"],
  "0-1",2,True,["x1.md:PER-SWITCH TABLE stance_scale","x1.md:SHIP-SET C","x1.md:INTERACTIONS #1"],[],FX,"NONE",
  "Keep at STANCE_MAX (25). The value is a content reading once the stakes term exists (K1 #2 already orders B98.07 after B44.05). The only dial that reaches dark verbs reaches them as refusals.",None,co("B98.07"),[],False,
  "Defect rows: CHOOSER-047, CHOOSER-045, CHOOSER-068 (stance is an N-line).")
S("duty_weight","duty_weight 1.0 [KEEP ON]: shipped, reaches 1 act in 457; raising it reaches nothing more",
  "HOLDS","chooser",["X1.duty_weight","O8-F-01","B21d.05"],["R"],"RAN",
  ["x1.md:INSTRUMENT II duty0 (revert): -1 act (one oblige->reconstruct); duty2 hash EQUAL; RR duty in 0 deliberations"],"0-1",1,True,["x1.md:PER-SWITCH TABLE duty_weight"],[],
  FX,"NONE","Keep 1.0; reach belongs to the stakes term (O2-A3 folds it in).",None,[],[],False,"Same routing gap as aim_gain.")
S("refusal_memory","refusal_memory 0.5 [KEEP ON]: raising to 1.0 fires weakly because the factor scales only the pursuit slot",
  "HOLDS","chooser",["X1.refusal_memory","O4.D4"],["R"],"RAN",
  ["x1.md:INSTRUMENT II refmem1: hash 6a4ba9ae, 0 net acts; transfer -2 argue +2 conspire -1"],"0-1",1,True,["x1.md:PER-SWITCH TABLE refusal_memory"],["V4:CONFIRMED (score_terms scales the pursuit slot only, ~1/37 of stance)"],
  CH,"CLOSE","Keep 0.5. The fix is a build (~3 lines at choose.py:626-628: apply the factor to the score total), not a switch; ship it with telling_hearers or the freed scenes go to failed plots.",3,[],[],False,"CHOOSER-020 holds the defect row.")
S("choice_temperature","choice_temperature 0.05 [KEEP ON]: hotter (0.1) decides more by draw and does less; at 0 the ties go to the alphabet",
  "HOLDS","chooser",["X1.choice_temperature","K1#2"],["S"],"RAN",
  ["x1.md:INSTRUMENT II temp01: -44 acts, draw-decided 91.3%; INSTRUMENT I temp01 draw 81/82; temp0 draw 0 with tiebreak 47/39"],"0-1",1,True,["x1.md:PER-SWITCH TABLE choice_temperature"],["V4:CONFIRMED"],
  FX,"NONE","Keep 0.05; a temperature cannot break a tie (fixtures.py:340-342, cited by x1).",None,[],[],False,"CHOOSER-063 holds the sampler.")
S("order_backwards","B98.07 (stance_scale) lands before B98.09 (regard_unit) and B98.11 (clamp); measured order is the reverse",
  "PLAN-DEFECT","plan",["B98.07","B98.09","B98.11","X1.INTERACTIONS#1"],["S"],"RAN",
  ["x1.md:INTERACTIONS #1: B98 values with stance unscaled -> draw 58/68; same with stance_scale 0.8 -> 72/76",
   "workplans/valoria_master_workplan_v12_part44.md:325 (cited by x1; B98.07 'DEPENDS ON ... B98.09 and B98.11 land after it and read the term at this scale', reopened at :314-327)"],"0-1",2,True,
  ["x1.md:INTERACTIONS #1","x1.md:RECEIPT plan defects"],[],A,"CLOSE","Land regard_unit and stance_clamp first; move B98.07 after B44.05 (K1 #2 already orders it so at batch level). B98.07's own rule would also pick the smallest passing value with no bound on a verb's share (CHOOSER-047).",None,
  co("B98.07","B98.09","B98.11"),[],False,"Defect rows: CHOOSER-047, CHOOSER-048.")
S("ties_operand","No dial of the chooser group reads an operand except fit: the leftover ties are operand ties the ship-set cannot reach",
  "GAP","chooser",["X1.INTERACTION","K1#2","O4.ties"],["R","N"],"RAN",
  ["x1.md:INSTRUMENT I all_on: draw 77/75 vs base 73/72, tied tops 42/26 vs 47/39; still tied under all_on: argue 20/10, commit 17/0, oblige 0/8, confer 3/4",
   "x1.md:INTERACTIONS and ORDER: flipping every dial together does not take the choice from the draw; only regard_unit stance cuts it"],"0-1",2,True,
  ["x1.md:INSTRUMENT I","x1.md:SHIP-SET RECOMMENDATION against the real break"],[],CH,"NEW",
  "The stakes term must (a) sit on regard's scale (tops ~8, O2-A8) and (b) read the operand the occasion carries (which seat is vacant, which hearer present, which creed); the dials cannot do this.",None,co("B44.05"),[],False,
  "Defect rows: CHOOSER-001, -006, -007, -008. This row owns the dial-side measurement only.")
S("ship_rec2","Chooser ship-now set REC2 (16 flips) measured: draw-decided 84.1->82.8% (s0), 80.7->69.1% (s1); 0 of 28 dark verbs opened",
  "HOLDS","chooser",["X1.SHIP-SET REC2","B98.07-.20"],["R","S"],"RAN",
  ["x1.md:SHIP-SET REC2 seeds 0,1, 2 seasons: resolved 948 (ctl 972) / 1115 (995, +12%); tied tops 486/726 (459/787) / 345/767 (372/796); dark verbs attempted 0 of 28 / 0 of 26; deaths 0; invariants 0; determinism EQUAL (c38a5287)",
   "x1.md:SHIP-SET RECOMMENDATION and its measured result"],"0-1",2,True,["x1.md:SHIP-SET REC2","x1.md:SHIP-SET RECOMMENDATION"],[],FX,"DATA",
  "One data commit of ~16 lines at fixtures.py: regard_unit stance, stance_clamp, scar cap/floor/vindication, rank_step 0.25, temper_gain -0.5, connection_chance 0.6, intent_disclosure 0.5, confliction_weight 0.2, plus inert risk/aim/fit/cross/faction/sworn/rival. Hold stance_scale, scar_weight_shift, scruple pair, competence, nerve.",16,
  [],["SWITCHES_regard_unit","SWITCHES_stance_clamp","SWITCHES_temper_gain"],False,
  "Not additive and seed-dependent: draw share -1.3 pts at s0, -11.6 at s1. Buys: learned grudges act (challenge 5->8, conspire +35/+53), persons join/leave creeds (release 4->24). Realm, 2 seasons.",scale=("slice","cross"))
S("ship_a","Chooser ship-set A (REC2 + scruple pair + temper etc.) measured at two seeds: draw 84.1->83.1% (s0), 80.7->70.5% (s1); 0 dark verbs",
  "HOLDS","chooser",["X1.SHIP-SET A"],["R","S"],"RAN",
  ["x1.md:SHIP-SET A seed 0 (hashes 090111d8/9147e46c; determinism EQUAL): acts 658+714, draw-decided 601/723, release made 4->25, lie 35->6, scar.taken 484->157, scruple.overridden 0->5",
   "x1.md:SHIP-SET A seed 1: resolved 1107 vs 995 (+11%), draw-decided 539/764, challenge 3->15 (13 made)"],"0-1",2,True,["x1.md:SHIP-SET A"],[],FX,"NONE",
  "Superseded as the recommendation by REC2 (the scruple pair removed). Kept as the measurement of B98's every flip of this group at B98's own values, plus scar cap.",None,[],[],False,"B98.09 reading under A: computed median 0.371 (s0 and s1), max 3.87/3.18.",scale=("slice","cross"))
S("ship_rec","Chooser ship-set REC (REC2 + scar_weight_shift 0.5): two seasons, 82 of 86 persons at count 2 even with cap, floor and vindication",
  "HOLDS","chooser",["X1.SHIP-SET REC"],["R"],"RAN",
  ["x1.md:SHIP-SET REC seeds 0,1: draw-decided 582/731 (79.6%) and 535/775 (69.0%); scar max 2 for 82 of 86; B98.09 median 0.370/0.250"],"0-1",2,True,["x1.md:SHIP-SET REC"],[],FX,"NONE",
  "REC2 drops scar_weight_shift for exactly this reason (see the scar_weight_shift row).",None,[],[],False,"Season 1 byte-identical with REC2 (c38a5287).",scale=("slice","cross"))
S("ship_c","Chooser ship-set C (set B + stance_scale 0.8): the one set that reaches dark verbs reaches them as refusals and floods oblige",
  "UNREACHED","chooser",["X1.SHIP-SET C","H-493"],["R","S"],"RAN",
  ["x1.md:SHIP-SET C seed 0, 2 seasons (hash 9c302804/cac63260): acts 575+631 vs control 1352 (-11%); draw-decided 675/800 (84.4%); confer attempted 104 made 0 (confer.unauthorized 44, confer.held 23); succeed 5 made 0 (succession.refused 5); oblige 318->469; argue 333->75"],"0",2,False,
  ["x1.md:SHIP-SET C"],[],FX,"NONE","Not recommended. Shows that valuing an act is separate from making it possible: confer.unauthorized and succession.refused name the refusing clauses.",None,[],[],False,"One seed only.",scale=("slice","cross"))
S("b9813_value","B98.13 plans temper_gain 0.5, else 1.0; the code raises ValueError for any positive gain, so the position ships nothing or fails",
  "PLAN-DEFECT","plan",["B98.13","H-476"],["R"],"RAN",
  ["x1.md:Plan defect found: temper(None, REALM_FIXTURES.sweep('temper_gain', 0.5)) -> ValueError 'temper_gain 0.5 is outside (-1, 0] (H-476)' (ran)",
   "engine/season/decision/choose.py:823-827 (reopened: the check)",
   "workplans/valoria_master_workplan_v12_part44.md:395 (reopened B98.13 SETTING: New value 0.5, else 1.0)"],"0",1,True,["x1.md:Plan defect found","x1.md:RECEIPT"],[],A,"CLOSE",
  "Change B98.13's value to -0.5 (the fixtures.py:1605 sweep and H-476 name -0.5; -0.75 is the swept alternative) and its rule step 3 accordingly.",2,co("B98.13"),[],False,"The code, not the plan text, binds (CLAUDE.md 0.05).")
S("b9809_gate","B98.09's gate (median computed regard half >= 0.5) fails at every seed under every set: 0.25-0.37",
  "PLAN-DEFECT","plan",["B98.09","X1.regard_unit"],["R"],"RAN",
  ["x1.md:SHIP-SET A: computed half n 1,464, median 0.371 (s0), 0.371 (s1), max 3.87/3.18; REC: 0.370/0.250; REC2: 0.365/0.270, max 2.98/2.90",
   "workplans/valoria_master_workplan_v12_part44.md:339 (reopened: rule 'median >= 0.5 and no pair above STANCE_MAX')"],"0-1",2,True,["x1.md:SHIP-SET A/REC/REC2 B98.09 reading","x1.md:RECEIPT"],[],A,"DATA",
  "The 0.5 threshold is a content reading ('half a valence step', from proposals/02_CHAR_scar_cap_and_regard_unit.md): either Jordan rules a lower threshold or B98.09 ships nothing while regard_unit stance is the measured winner.",None,co("B98.09"),[],True,
  "The upper bound (<= 25) holds at every seed.")
S("b98_rules_pick","B98's own rules would ship only 3 of the chooser group's recommended flips (B98.11, B98.06, likely B98.20 row 23)",
  "PLAN-DEFECT","plan",["B98.01-.20","B98.88","B98.93"],["R"],"RAN",
  ["x1.md:SHIP-SET RECOMMENDATION last paragraph: B98's rules ship stance_clamp B98.11, connection_chance B98.06, likely rank_step B98.20",
   "x1.md:PER-SWITCH TABLE last column per dial: .01 NO (k=0), .09 NO (gate), .13 NO (positive value), .14 NO, .15 unlikely, .16 likely nothing, .20 rows 25/26 NO, .88 ships nothing, .93 nothing at control"],"0-1",2,True,
  ["x1.md:SHIP-SET RECOMMENDATION","x1.md:PER-SWITCH TABLE"],[],A,"CLOSE",
  "Each rule needs an event the shipped realm does not produce (a contested confer, a wounded exposure, a killing) or a threshold the measurement fails; the value edits are right where the rule is wrong. Re-state each rule on a reading the realm can give, or ship the measured value with its measurement.",None,
  co("B98.01","B98.09","B98.13","B98.14","B98.15","B98.88","B98.93"),[],False,"Defect rows: CHOOSER-055, CHOOSER-056.")
S("v4_f01","O8 F-01's mechanism ('computed and multiplied by 0') is wrong for fit/aim/risk: they early-return 0.0; nerve_gain is read 0 times",
  "STALE","chooser",["O8-F-01"],None,"RAN",
  ["v4.md:O8 first row: census identical (82,904 = candidate scorings, one get each); choose.py:390-540 return 0.0 before computing at weight 0; stance_clamp is a boolean arm; nerve_gain 0 reads",
   "engine/season/decision/choose.py:818-836 (reopened temper: other dial checks are at the same file)"],"0",1,True,["v4.md:O8 first row","o8.md:F-01"],["V4:PARTIAL"],CH,"NONE",
  "Cite as: dials read every candidate and contribute exactly nothing; the consequence (choice falls to regard-or-draw) is unchanged. Wording correction only.",None,[],[],False,"Duplicates HYGIENE-066's wording note; recorded here as the switch-side statement.")
