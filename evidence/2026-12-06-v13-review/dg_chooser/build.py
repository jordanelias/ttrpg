import json
P4="workplans/valoria_master_workplan_v13_part4.md"; P3="workplans/valoria_master_workplan_v13_part3.md"; P1="workplans/valoria_master_workplan_v13_part1.md"
P5="workplans/valoria_master_workplan_v13_part5.md"; V44="workplans/valoria_master_workplan_v12_part44.md"; WP13="workplans/valoria_master_workplan_v13.md"
CH="engine/season/decision/choose.py"; OP="engine/season/decision/options.py"; SP="engine/season/decision/score_parts.py"; WQ="engine/season/queries/world_q.py"; PQ="engine/season/queries/person_q.py"
FX="engine/season/data/fixtures.py"; APE="x_aperture_4_0.txt"
RESP=[f"B44.05 ({P4}:226, STOPS IF)",f"B43.04 ({P3}:53, branch (d))",f"B47.07 ({P1}:140, reading only)",f"B45.01 ({P5}:46, war cells)",f"B98.07 ({V44}:314)",f"B98.14 ({V44}:410)"]
rows=[]
def R(n,title,kind,sub,scale,prem,ners,grade,cites,sources,vb,status,owner,layer,ff,ft,est,gr,carrier,deps,sal,nj,notes,seeds=None,seasons=None,control=False,**extra):
    d=dict(id=f"CHOOSER-{n:03d}",cat="CHOOSER",title=title[:120],kind=kind,subsystem=sub,scale=scale,premise=prem,ners=ners,
      evidence=dict(grade=grade,cites=cites,seeds=seeds,seasons=seasons,control=control),sources=sources,verified_by=vb,status=status,owner=owner,layer=layer,
      fix=dict(form=ff,text=ft[:400],est_lines=est,grounded=gr),carrier=carrier,dependencies=deps,saliency=sal,needs_jordan=nj,notes=(notes or "")[:300])
    if grade in("GREP","CLAIM"): d["needs_verification"]=True
    d.update(extra); rows.append(d)

# ---------- THE RESPONSE-SIDE BREAK ----------
R(1,"No score term values what an act achieves: 18 turnover verbs are formed and offered and attempted 0 times","DEFECT","chooser",["subsystem","cross"],
 ["A5.G1","A5.G3","A5.G4","A5.G7","K1-1","R-04.a","R-04.c2","R-05.b","NERS:R"],["R","N","S"],"RAN",
 [f"{CH}:576-633 (score_terms; reopened: pursuit, stance, fit, aim, risk, duty only)",f"{APE}:102,105,113,114,128,131,141,144,145,149 (reopened: confer, convene, dispatch, establish, march, move, requisition, retain, revoke, succeed formed=offered, att 0)",
  "cmd: PYTHONHASHSEED=0 python -m engine.season.harness.aperture 4 0 (x_aperture_4_0.txt; seed 0, 4 seasons)","cmd: o1w/anat.py ship <seed> (seeds 0-2, 1 season; o1w/ship_0.txt reopened: 0 of 18 attempted, turnover Events 0)",
  "p1_A5.md RUN L1 (rank percentile march .81, migrate .88, succeed .50, confer .25 vs deliberation top 8.0)",f"{P4}:194 (B44.04 re-measure: move median -0.044 max 0.187 vs top 8.0)"],
 ["p1_A5.md:RUN L0-L2/LP-A/summary 1","k1.md:SURVIVING 1","o1.md:THE 18, A1, F1","o2.md:O2-A1,O2-A8","o8.md:TOP 2 (line 179)","o6.md:O6-21","o7.md:D1,M1,M2","s6.md:K1 #1 row","s5.md:F4","ks_c.md:P7","k5.md:(ii) K1-1","g4.md:E8"],
 ["K1:CONFIRMED (conclusion 1 survives; dark-term culls killed)","KS-C:CONFIRMED (P7)","K5:CONFIRMED (K1-1 traced: travel plausible, governance likely STOP at B43.04 (d), war unmeasured)","O1:REPRODUCED (seed 0 equals A5 RUN L0; seeds 1-2 same signature)"],
 "OPEN",CH,"2; 04 §A.2 decision/ (AX-2: reads PersonInterior/View/Question only)","NEW",
 "One term valuing what a candidate's fold achieves for a stake the person holds, read person-side (Question classed referents, own ledger), on stance's scale, priced by the same odds/refusal factors, named in ATTRIBUTED_TERMS. Data-only routes were run and failed: aim_gain 1/10, need-first attention, stance_scale 0.8, alignment cells (bound 2.04 vs top 8.0).",
 70,False,RESP,["CHOOSER-002"],"IMPROVE",False,
 "Plan carries it only as conditional slot-reader edits (B43.04 (d), B44.05) plus readings and dials; no unconditional term. Stake term itself is UNTESTED (does not exist to flip).",seeds="0-2",seasons=1)

R(2,"Is a new score term licensed? Plan text says no seventh term; the evaluation briefs say Jordan overrode C3-L10","CONFLICT","chooser",["subsystem","plan"] and ["subsystem","cross"],
 ["C3-L10","ED-FA-0056(B)","K1-1"],None,"FULL",
 [f"{WP13}:613 (reopened: 'No score term is added (C3-L10; ED-FA-0056 (B))')",f"{WP13}:663 (reopened: B44.05 edits an existing score_terms slot reader, 'no seventh term')",f"{P3}:70 (B43.04 LEAST CODE: no new score term, C3-L10)","io_brief.md RULES (quotes the override: 'if the choices require a new score term, so be it')","x_brief.md GOAL"],
 ["k5.md:B43.04(d)","k3.md:KEPT/SHARPENED","f4.md:D-2","t4.md:E4","io_brief.md:RULES","x_brief.md:GOAL","o2.md:O2-A1","o4.md:T1","o6.md:O6-21","o8.md:TOP 2","o3.md:SC-13"],
 [],"OPEN",WP13,"0 (plan text) vs 2 (decision/)","NONE","Rule which text governs before any score-term build: the plan's C3-L10 ('no seventh term', B44.05/B43.04 edit a slot reader only) or the briefs' override. The override is quoted only in the evaluation briefs; no repo file records it (grep 'so be it' finds only evidence/2026-12-06-v13-review/io_brief.md).",None,False,
 [f"B44.05 ({P4}:226)",f"B43.04 ({P3}:53)"],[],"n/a",True,"Whichever text loses must be edited: either WP13:613/:663 and B44.05/B43.04 LEAST CODE, or the briefs' premise. Digest does not pick.",
 conflicts=[{"source":"workplans v13 (WP13:613,:663; part3:70) + k3.md/k5.md/f4.md D-2 + t4.md E4","claim":"No score term is added; B44.05/B43.04(d) are edits to an existing slot reader (goal_lean/duty_term)","evidence":"WP13:613 and :663 reopened by the digest; K3 and K5 both keep the ruling in force"},
  {"source":"io_brief.md RULES, x_brief.md GOAL; o2.md O2-A1, o4.md T1, o6.md O6-21, o8.md line 179, o3.md SC-13","claim":"C3-L10 and ED-FA-0056(B) are overridden by Jordan; a new decision (score) term is licensed where decisions run on nothing","evidence":"quoted in the briefs ('if the choices require a new score term, so be it'); not found in the repo outside the evidence copy"}],adjudicated=None)

R(3,"Does a new score term need a Layer-1 amendment? o2/o4/o7 say no; g4 says it would be a Layer-1 question","CONFLICT","chooser",["cross"],["AX-2","04 §A.2","ATTRIBUTED_TERMS"],None,"PARTIAL",
 ["architecture/meta/04_CODE_ARCHITECTURE.md:142,656 (reopened: decision/ row; 'does not import state/, world_q or loop/'; no cap on term count in these rows)","architecture/meta/04_CODE_ARCHITECTURE.md:751 (reopened: 'a seventh column' concerns verb-table columns, not score terms)",f"{SP}:28,90-91 (reopened: score_parts refuses a term not named in ATTRIBUTED_TERMS)","o6.md:O6-21 ('no 04 row fixes the term count (checked §A.2's decision row only)')"],
 ["o2.md:O2-A1","o4.md:T1/ANSWER","o7.md:D1","o6.md:O6-21","g4.md:line 77 (E8 row)"],[],"OPEN","architecture/meta/04_CODE_ARCHITECTURE.md","1-amend if g4 is right; else 2","NONE","If a term reads only Question/PersonInterior it conforms (decision/ row), and the only code-side gate is one line in ATTRIBUTED_TERMS (score_parts.py:28). Whether 'seventh term' is a Layer-1 matter or only a v12 plan ruling is unresolved between the sources.",None,False,[],["CHOOSER-002"],"n/a",False,"g4 cites 'no seventh term' (WP13:663, C3-L10) as a Layer-1 question; the digest found the phrase only in plan text and 04:751 (columns). Adjudication left to Fable.",
 conflicts=[{"source":"o2.md O2-A1; o4.md T1; o7.md D1","claim":"A stakes/information/need term reading only Question/PersonInterior is conformant: no Layer-1 amendment; +1 line in score_parts.ATTRIBUTED_TERMS","evidence":"04 §A.2 decision/ row, §C.3 (cited); ATTRIBUTED_TERMS check at score_parts.py:90-91"},
  {"source":"g4.md (row at line 77)","claim":"A seventh term WOULD be a Layer-1 question ('no seventh term', WP13:663, B44.05; C3-L10)","evidence":"cites the plan text, not a 04 row; the digest's grep of 04 for 'seventh' finds only 04:751 (verb-table columns)"}],adjudicated=None)

R(4,"Two scales in one sum: stance (regard x2, 4-10) against pursuit (<= 2.04 by bound, ~0.3 median top)","DEFECT","chooser",["subsystem"],
 ["A5.G6","A5.G9","K1-2","R-08.a","NERS:S"],["S","R"],"RAN",
 [f"{FX}:1180 stance_gain=1.0, :1190 hostile_stance_gain=2.0, :1552 stance_scale=STANCE_MAX (reopened)","p1_A5.md RUN L0 (every candidate scoring >= 4 is the stance term; mean |terms| share pursuit .478 / stance .474)","o1.md BOUND (pursuit <= 2.044 max, median 0.841, over build_realm(0)'s 86 persons)","o4.md PI-0 (|stance| > |pursuit| at 43 of 86 tops; stance mean 2.945 vs pursuit 0.104)","o3.md SC-13 (paired run: 8 hearers moved, 3/8 changed course vs 24/74 bystanders)"],
 ["p1_A5.md:G9 S(i), PARTNER, summary 3","k1.md:SURVIVING 2","o1.md:A1,A2,BOUND","o4.md:D3,PI-0","o3.md:SC-13","p1_A2.md:S4 verdict (i)","s6.md:S4a row","ks_c.md:S4a","g2.md:STEP 0 M3"],
 ["K1:CONFIRMED (conclusion 2)","KS-C:CONFIRMED (S4a stance ~10x pursuit)","O1:REPRODUCED"],"OPEN",CH,"2; 04 §A.2 decision/","DATA",
 "Retune stance_scale only beside the outcome term: stance_scale 0.8 alone leaves pursuit .80 of terms but hands 51% (65% with need-first) of acts to oblige. Any stake term must sit on the stance ladder (rank share x STANCE_MAX).",3,False,
 [f"B98.07 ({V44}:314)"],["CHOOSER-001"],"IMPROVE",False,"Tuned values are Jordan's; reported as a ratio. Regard-driven persuasion (o3 SC-13) is SOCIAL's consequence of this ratio.",seeds="0-2",seasons=1,control=True)

R(5,"Acts on a seat, place or record start 6-8 points behind any act on a person: stance reads 0 for non-person subjects","DEFECT","chooser",["subsystem"],
 ["A5.G1","K1-1","R-04.a","NERS:S"],["S","R"],"RAN",
 [f"{CH}:85-139 (reopened: stance_term docstring 'A Rung subject reads 0 at G1's control'; nobody holds stance about a rung)","o2.md O2-A8 run: o2w/gov1.py 0 1 (seed 0, 1 season, 1129 rows; median gap to the deliberation top: succeed 5.90, confer 8.21, establish 8.15, revoke 8.15, requisition 8.13, convene 8.08)","o2.md O2-A8 CONTROL: 4-season counts reproduced byte-for-byte at 744ff2a92"],
 ["o2.md:O2-A8","o1.md:A2,A18","p1_A5.md:L0"],["O2:RAN with control (the instrument sees governance verbs chosen when they score)"],"OPEN",CH,"2; 04 §A.2 decision/","NEW",
 "Dominance is built into the term's shape, not tuning: no shipped gain lets confer beat covenant on a liked man. The outcome term must put a seat's/place's value on regard's scale (rank share x STANCE_MAX).",None,False,RESP,["CHOOSER-001"],"IMPROVE",False,"Same cause as CHOOSER-001 seen from the subject-class side; kept separate because its fix scale (same ladder as stance) differs from the data routes tried.",seeds="0",seasons=1,control=True)

R(6,"The draw decides the top in 85% of deliberations: exact ties at the top in 47-51%, outvoted a further 28-37%","ARBITRARY","chooser",["subsystem"],
 ["A5.G6","K1-2","NERS:S","NERS:E"],["S","E"],"RAN",
 [f"{CH}:839-962 (_sample_order; score/tau + Gumbel)",f"{FX}:361 choice_temperature=0.05 (reopened)","o1w/ship_0.txt (reopened: decider draw:tie 187, draw:outvoted 142, pursuit 39, pursuit+stance 16, stance 2, overdetermined 1; 387 deliberations)","o1.md control table seeds 0-2 (tie 187/187/191; outvoted 142/147/103; mean tied at top 11.0/11.0/12.1)","o4.md PT-0 (47 of 86 first deliberations tie at the top; 37 within one verb)","o1.md A9 (Gumbel sd 1.28 at tau .05 = a score gap of .064, the size of most pursuit gaps)"],
 ["p1_A5.md:L0","k1.md:SURVIVING 2","o1.md:A9,control run","o4.md:T1,PT-0","o8.md:F-04/line 194"],["K1:CONFIRMED","O1:REPRODUCED (seed 0 = A5 L0; seeds 1-2 same)"],"OPEN",CH,"2; 04 §A.2 decision/; 04 PART D row 41a CONFORMS","NEW",
 "Fix upstream, not at the draw: supply a valued input (CHOOSER-001) so fewer decisions are ties; where nothing separates candidates the draw is honest indifference. o4 proposes an 'information term' (held support for candidate premises) for the 26 same-subject ties.",30,False,RESP,["CHOOSER-001"],"IMPROVE",False,"o4's information term is a second licensed-term proposal (~30 lines), not adopted by any other source.",seeds="0-2",seasons=1,control=True)

R(7,"The counterparty of an act is chosen by sorted person id: the draw key omits it and ties fall to formation order","ARBITRARY","chooser",["subsystem"],
 ["A5.G6","H-96","NERS:R","NERS:E"],["R","E"],"RAN",
 [f"{CH}:954 (reopened: draw keyed 'choice:{{verb}}:{{subject}}', counterparty absent) and :957-958 (stable sort; formation order breaks the tie)","o1w/cparty_0.txt (reopened: argue 239 tied groups, slot hearer index 0/1/2 = 85/78/76, never >= 3; chosen index-0 member is the alphabetical minimum in 85/85; conspire 16/16, covenant 9/9, lie 7/7, tell 5/5, issue 2/2)","o1.md A10 (build_realm(0), 1 season, watch hook only)"],
 ["o1.md:A10"],[],"OPEN",CH,"2; 04 §A.2 decision/","CLOSE",
 "Keep the group's (verb, subject) draw and add a second keyed draw choice:{verb}:{subject}:{counterparty} as the sort key inside an exact tie, in place of formation order; plus data flip telling_hearers to seen_since_move so absent hearers are not offered.",3,True,[],[],"IMPROVE",False,"H-96 closed the alphabet for verbs only. Single source (o1) but RAN with a control-free count; grounded because the key is read in code.",seeds="0",seasons=1)

R(8,"A tie is won per distinct (verb, subject), so the verb with the most subjects wins indifference (oblige ~28 tickets)","ARBITRARY","chooser",["subsystem"],
 ["A5.G6","H-493","NERS:S"],["S","R"],"RAN",
 [f"{CH}:954 (reopened: one Gumbel per (verb, subject); fanned members share it)","o1.md A17 (seed 0 mixed-verb exact ties: covenant 8 observed vs 17.2 candidate-share expected, argue 26 vs 18, oblige 12 vs 7.5)","o8.md line 194 (a verb with more targets draws more samples)"],
 ["o1.md:A17","o8.md:decisions-arbitrary table"],[],"OPEN",CH,"2; 04 §A.2 decision/","NONE",
 "Not fixable at the draw: give oblige a reason to prefer a seat (CHOOSER-009) and turnover verbs a value (CHOOSER-001); ties then shrink. Explains A5 L2's oblige 51-65% when stance is damped.",None,False,[f"B47.07 ({P1}:140, H-493 context)"],["CHOOSER-001"],"n/a",False,"H-493 'oblige 2690 in tied tops' is the hole row's figure (k1 cites it).",seeds="0",seasons=1)

R(9,"oblige binds a person to a seat chosen by noise: stance reads regard of the seat id (0), 36% of executed acts","ARBITRARY","chooser",["subsystem"],
 ["A5.G6","H-195","NERS:R","NERS:E"],["R","E"],"RAN",
 [f"{CH}:114 (reopened: '# ABSENT: H-195 holder' marker; stance reads regard toward c.subject = the seat id)",f"{APE}:132 (oblige att 477, ex 374, ref 103; seed 0, 4 seasons)","o1.md A18 (seed 0, 1 season: oblige 'p.....' on 10,235 of 10,657 candidates; 166 of 457 resolved acts = 36%; duty.taken 164/164/164 at seeds 0-2)"],
 ["o1.md:A18","p1_A5.md:G6","o2.md:O2-B10"],[],"OPEN",CH,"2; 04 §A.2 decision/","CLOSE",
 "Read regard toward the seat's believed holder in _stance_arm (reuse person_q.holders_named / B38.04's believed_holder) and ship holder_gain above 0; ~6 lines, hash mover.",6,True,
 [f"B38.06 (workplans/valoria_master_workplan_v12_part40.md:275; ships holder_gain 0)"],[],"IMPROVE",False,
 "o1 recorded the carrier as 'none in v13'; the digest found v12 B38.04-.06 build believed_holder and holder_gain (ships 0). A B98 flip for holder_gain is not found (grep: only part40 hits), so the effect stays dark.",seeds="0-2",seasons=1)

R(10,"oblige is re-formed on a seat already bound: 101 of 477 attempts refused duty.already","DEFECT","chooser",["subsystem"],
 ["A5.G6","NERS:E"],["E"],"RAN",
 [f"{APE}:132,310 (oblige att 477, ex 374; ref 103 = clause:one_edge 101 + clause:own_seat 2; seed 0, 4 seasons; reopened)","p1_A5.md G6 (101 of 477 refused duty.already)"],
 ["p1_A5.md:G6,ITEM MAP","k5.md:Premises with no carrier","o2.md:O2-B10"],[],"OPEN",OP,"2; 04 §A.2 opening_set","CLOSE","Stop forming oblige on a seat the person is already bound to (formation edit, person-side own tenures).",5,False,[],[],"EDIT",False,"k5 lists this among premises with no carrier and no stated non-carry; small stale-text class.",seeds="0",seasons=4)

R(11,"The Office class floods formation: confer fans ~9,000 candidates a season over held seats the fold refuses","DEFECT","chooser",["subsystem"],
 ["A5.G1","NERS:E"],["E","S"],"RAN",
 [f"{WQ}:4740-4756 (seats_named, ~31 told-of seats per person)",f"{WQ}:5827-5842 (reopened: _stamped carries (id, class) only)","o1.md B2 (confer 8,490-9,148 candidates/season in ~20 deliberations, ~19% of all scored candidates; oblige 10,657)","o1.md B3 (march forms 102-114/season while war.declared = 0 on place/larder/holding/matter tiers)"],
 ["o1.md:B2,B3","o2.md:O2-C2,O2-B10"],[],"OPEN",WQ,"2; 04 §A.2 queries/world_q","CLOSE",
 "Carry the occasion name on the stamp (CHOOSER-031) so confer forms only on the vacancies occasion and march only on war fields: an opening_set filter by occasion (~5 lines).",5,False,[f"B43.04 ({P3}:53, option (c))"],["CHOOSER-031"],"EDIT",False,"B43.04 step 2 (c) patches one lane (issue/dispatch operand fan) only.",seeds="0-2",seasons=1)

R(12,"argue (and tell, lie) form on hearers who are not present: 536 of 665 argue attempts refused at admission","DEFECT","chooser",["subsystem","cross"],
 ["A2.S1","H-270","H-272","NERS:R"],["R","E"],"RAN",
 [f"{APE}:92,296 (argue att 665, ex 129, ref 536; 'last-read with=False 532 · with=UNKNOWN 4'; seed 0, 4 seasons; reopened)",f"{FX}:1231 telling_hearers=\"known\" (reopened)","o1.md B5 (seed 0, 1 season: argument.refused 131 vs 41 resolved)","p1_A2.md S1 (264 refused vs 69 resolved, 2 seasons)"],
 ["p1_A2.md:S1","p1_A5.md:ITEM MAP","o1.md:B5","k5.md:Premises with no carrier","p3a3.md:F13"],[],"OPEN",OP,"2; 04 §A.2 opening_set (decision/ reads no World, so formation cannot read co-location from World state)","DATA",
 "Flip telling_hearers to seen_since_move (a swept arm, B11.08) so absent hearers are not offered; formation stays person-side (person_q.present_persons).",0,True,[f"B98.89 (workplans/valoria_master_workplan_v12_part44_cont2.md:304; conditional on the two-hop gate, flips telling_hearers)"],[],"EDIT",False,
 "K5 found no carrier; the digest found B98.89 would flip telling_hearers but only if the retell gate reads (it read {0,0,0}). Also an EPISTEMIC/SOCIAL premise.",seeds="0",seasons=4)

R(13,"Formation offers acts on the wrong referent class: declare (266 of 317 on non-faction Propositions), raze on persons, pardon, give","DEFECT","chooser",["subsystem"],
 ["A5.G4","NERS:E","NERS:R"],["E","R"],"RAN",
 ["o6.md S4 (s4_forms.py 0 2: seed 0, 2 seasons; declare 266 of 317 on plot:*/prop:*; _eff_declare declines all, effects_information.py:1509-1512)","o6.md O6-23 (raze 178 candidates, subjects mostly persons, hostility score up to 25.8; row verb_table.yaml:1899-1932 has no referent_class)",f"{APE}:312 (pardon att 4, ref 4: 'last-read exists:Person=0'), :305 (give att 5: with=False), :137 (raze att 4, ex 0; reopened)","p1_A5.md STRIFE table (AM/SB/VI: WRONG KIND rows)"],
 ["o6.md:O6-20,O6-23","p1_A5.md:STRIFE CODES, ITEM MAP","o1.md:B4 (forgive)"],[],"OPEN",OP,"2; 04 §A.2 opening_set / data","DATA",
 "Declare row referent_class and raze row referent_class: Rung (march's precedent, verb_table.yaml:1271) so they stop forming on classes the fold refuses; pardon/give likewise. Hash movers.",5,False,[f"B22.30 (raze; per s6 R-05.b row)"],[],"EDIT",False,
 "Aperture WRONG-KIND is only 42 of 2,969 attempts (1.4%, x_aperture_4_0.txt:431-433), so the pardon/give share is small; declare and raze are the large instances.",seeds="0",seasons=2)

R(14,"forgive is priced against by construction: formed only on a grudge, scored stance = +1 x regard < 0","DEAD","chooser",["subsystem","cross"],
 ["A3.PC-3","NERS:R"],["R"],"RAN",
 ["o1.md B4 (seeds 0-2: forgive formed 9/29/23, attempted 0; score max -2.0, median -2.0/-8.0/-8.0, every candidate '.s....')",f"{OP}:274-275 (own_stance_declines via person_q.held_against) and verb_table.yaml:731 (no regard_sign, no cells; per o1)",f"{APE}:120 (forgive formed 13, att 0; seed 0, 4 seasons; reopened)"],
 ["o1.md:B4","s3.md:K1.1 list (forgive 13/13/0)"],[],"OPEN","engine/season/verb_table.yaml","2; verb table declaration","DATA",
 "regard_sign: 0 on the forgive row plus 2-3 alignment cells so temperament, not the grudge, decides.",0,False,["B28 REQUIREMENT 'BUILT OUT for forgive' (workplans/valoria_master_workplan_v12_part35.md:37; the mechanism is not named)"],[],"IMPROVE",False,
 "Grudges never end by choice; _eff_forgive is unreachable. verb_table.yaml:731 cite is o1's, not reopened.",seeds="0-2",seasons=1)

R(15,"march and declare are scored on no input the war supplies: every march target ties at one score (-0.114 with a live war)","ARBITRARY","chooser",["subsystem","cross"],
 ["A5.G4","R-04.c4","R-07.c","ED-FA-0056","NERS:N","NERS:R"],["N","R"],"RAN",
 ["o6.md S4 (seed 0, 2 seasons: 256 march candidates / 6 persons, pursuit the only nonzero term on all, -0.244..-0.114, never rank 0)","o6.md S5 (seed 0, 1 season, war declared by hand: 120 march candidates on Hafenmark settlements all score -0.114, equal to the King's no-war march; 0 marches either arm)",f"{APE}:128 (march formed 11 att 0; reopened)","o6.md O6-22 (declare pursuit -0.288..0.126, stance -0.056..0.661)"],
 ["o6.md:O6-21,O6-22","p1_A5.md:G4","k5.md:D-1 capability"],["K5:CONFIRMED as unmeasured ('plausible but unmeasured; true movers are the B98 dials')"],"OPEN",CH,"2; 04 §A.2 decision/","NEW",
 "Value a candidate whose subject the Question carries as the war's target, scaled by a closed-form force ratio the World side stamps; magnitude and war frequency are Jordan's (B45.01 cells held back).",25,False,
 [f"B45.01 ({P5}:46)",f"B98.07 ({V44}:314)",f"B98.14 ({V44}:410)",f"B22.29 (workplans/valoria_master_workplan_v12_part33_cont.md:157)",f"B23.12 (workplans/valoria_master_workplan_v12_part37.md:264)"],["CHOOSER-001"],"IMPROVE",True,
 "How often wars start is content (how often wars start is a Jordan call). Overlaps WAR; chooser half only.",seeds="0",seasons=2,control=True)

# ---------- DARK TERMS / DIALS ----------
R(16,"aim, duty and goal_lean are shaped like pursuit (goal flavour), not the goal's object: aim_gain 1/10 moved 0 turnover acts","DEFECT","chooser",["subsystem"],
 ["A1.P3","A1.P5","H-477","H-635","NERS:S"],["S","R"],"RAN",
 [f"{CH}:430-447 (reopened: goal_lean returns 0 unless q.source == 'need' and the goal is a live commit)",f"{CH}:455-492 (reopened: duty_term; office lean via goal_lean only on a need question)","p1_A1.md RUN GOAL (seed 0, 1 season: ship 457 acts; duty_weight 0 changes 1 act; aim_gain 1.0 changes 0)","p1_A5.md L2 (aim_gain 1 and 10 with need-first: 0 turnover acts; aim share .043)",f"{FX}:1612 aim_gain=0.0, :2039 duty_weight=1.0 (reopened)","o1.md A4,A6 (aim nonzero on 0 candidates; duty on 7 of ~40,000)"],
 ["p1_A1.md:P5,RUN GOAL","p1_A5.md:L2 reading","o1.md:A4,A6","o2.md:O2-A3","s5.md:F4","ks_b.md:(a)"],["K1:NARROWED (data-flip falsified; dark-term CULL killed)","KS-B:UPHELD (goal_lean is need-gated; a vacancy needs a conditional)"],"OPEN",CH,"2; 04 §A.2 decision/","REUSE",
 "Fold the office lean and aim into one reader of the goal's object (its referents, the occasion), not its pursuits; keep the challenge price in duty_term. Cut aim_term + aim_gain only once the outcome term lands (o1 A4).",-25,False,[f"B98.14 ({V44}:410)",f"B44.05 ({P4}:226)",f"B43.04 ({P3}:53, branch (d))"],["CHOOSER-001"],"IMPROVE",False,
 "o1 estimates -25 lines (cut aim) and ~-10 (duty office half). Conditional on CHOOSER-001; K1 killed the standalone cull.",seeds="0",seasons=1,control=True)

R(17,"Cull the dark terms (aim, fit, risk, confer_fit_weight, aim_gain, risk_gain) now","DEFECT","chooser",["subsystem"],
 ["A1.P5","K1-1","NERS:N"],["N"],"RAN",
 ["p1_A5.md NERS CUT TABLE (aim/fit/risk 'YES false N-line as shipped and as swept; replace by LP-A or cut')","k1.md KILLED (every dark-term CULL: B98.01 confer_fit_weight, B98.14 aim_gain, risk_gain row)","p3a2.md line 68 (K1 culls killed: B98.01/.14/.15 stand)"],
 ["p1_A5.md:CUT TABLE","p1_A1.md:SALIENCY P5","k1.md:KILLED","p3a2.md:flip-positions note","s5.md:F4","o1.md:F2"],["K1:KILLED (the dark terms are options awaiting a value; B98 flips them)"],"KILLED",CH,"2","CUT","(Killed.) o1 re-proposes cutting aim_term + aim_gain only after the outcome term lands; that is CHOOSER-016.",-25,False,
 [f"B98.14 ({V44}:410)",f"B98.01 ({V44}:232)"],[],"RETAIN",False,"killed_by K1 (k1.md: every dark-term CULL: B98.01, B98.14, risk_gain row). Row kept so the cull is not re-raised.",seeds="0",seasons=1,killed_by="K1")

R(18,"confer's fit term is dark and its inputs have no supplier: all conferees of one seat tie","ARBITRARY","chooser",["subsystem"],
 ["R-04.a","A1.P2","H-414","NERS:R"],["R"],"RAN",
 [f"{CH}:390-411 (fit_term; returns 0.0 at confer_fit_weight 0)",f"{FX}:1394 confer_fit_weight=0.0 (reopened)","o1.md A3 (fit 0 on every candidate; confer 8,490-9,148 candidates fanned over to x Office seats)","o2.md O2-A4 (offices.yaml capability: absent on all 34 seats; believed_capability returns None in a built realm)","o4.md PI-0 (fit nonzero at 0 of 86 tops)"],
 ["o1.md:A3","o2.md:O2-A4,D1","o4.md:D11","s6.md:P2 row"],["K1:KILLED the cull (design option awaiting a value)"],"OPEN",CH,"2; 04 §A.2 decision/","DATA",
 "Ship confer_fit_weight > 0 AFTER confer is chosen at all, and author seat capability: data; flipping now moves nothing (confer never reached).",0,False,[f"B98.01 ({V44}:232; rule needs an executed contested confer)"],["CHOOSER-001"],"IMPROVE",False,
 "Skill half has no supplier: 0 of 34 seats carry capability (o2 count).",seeds="0",seasons=1)

R(19,"risk is dark and accept's self-preservation is not an input: the figure used is P(opponent hurt), not P(self hurt)","DEFECT","chooser",["subsystem","cross"],
 ["A3.PC-3","H-478","NERS:R","NERS:S"],["R","S"],"RAN",
 [f"{CH}:514-546 (risk_term; 0.0 at risk_gain 0), :323 odds_weight, :455 duty_term",f"{FX}:1620 risk_gain=0.0 (reopened)","o5.md DEC-01 (R1: all 66 accept scorings read risk 0.0, duty 0.0; p_npc_010's believed odds fell 0.40 to 0.217 after a wound yet he accepted the same challenge again and lost again, body to 209)","o5.md line 153 (missing: P(self Felled|Wounded) from the believer's own sampled bands, through the existing risk slot)"],
 ["o5.md:DEC-01,PC-12","o1.md:A5"],[],"OPEN",CH,"2; 04 §A.2 decision/","DATA",
 "Feed P(self Felled|Wounded) from fight_estimate's sampled bands through the existing risk slot and flip risk_gain together with the outcome term; no new term.",None,False,[f"B98.15 ({V44}:423)"],["CHOOSER-001"],"IMPROVE",False,
 "Primary owner COMBAT (accept) but the term is chooser's. Without a risk term an outcome term would make war and duel free (o1 A5).",seeds="0",seasons=2)

R(20,"Remembered refusal (admission_weight) discounts the pursuit term only; stance-led and all-zero-cell acts are never discounted","DEFECT","chooser",["subsystem"],
 ["H-456","A2.S4","NERS:R","NERS:E"],["R","E"],"RAN",
 [f"{CH}:626-628 (reopened: `if pursuit != 0.0: pursuit *= odds_weight; pursuit *= admission_weight`)",f"{CH}:364-387 (admission_weight)",f"{FX}:1507 refusal_memory=0.5 (reopened)","o1.md A8 (seed 0, 1 season: argue has all-zero cells so its refusal memory is never read; refused 131 of 172 attempts and retried by stance)","o4.md D4/PI-1 (36 of 87 refused act tuples refused 2-6+ times in two seasons: conspire 67, transfer 25, exchange 21)","g4.md R1 (cohort_set_s_013 attempted transfer set_s_013 -> set_s_013 7 times in 2 seasons, each refused)"],
 ["o1.md:A8","o4.md:D4,M4","g4.md:R1 repetition read"],[],"OPEN",CH,"2; 04 §A.2 decision/","CLOSE",
 "Apply admission_weight to the candidate's total (score_total) or to stance as well: one line at make_ranker.score.",3,True,[],[],"IMPROVE",False,"No plan carrier (o4: B09.03 landed, B09.05 set the value). MOVER.",seeds="0-1",seasons=2)

R(21,"The refusal-memory claim is wiped by ANY newer claim about the refused subject","DEFECT","chooser",["subsystem"],
 ["H-456","NERS:R"],["R"],"PARTIAL",
 [f"{PQ}:1074-1100 (refused_before; supersession at :1098)","o4.md M4 (with ~120 deposits/person/season any news of the subject clears the memory)","o1.md A8"],
 ["o4.md:M4"],[],"OPEN",PQ,"2; 04 §A.2 queries/person_q","CLOSE",
 "Supersede only on a claim that bears on the refused conjunct (the row's emits_on_refusal reason), at the one owner.",5,False,[],["CHOOSER-020"],"EDIT",False,"Single source; code line not reopened by the digest. Also EPISTEMIC.",seeds="0-1",seasons=2)

R(22,"Believed chance (odds_weight) prices the pursuit term only: a grudge-driven act is taken at any odds","DEFECT","chooser",["subsystem","cross"],
 ["CR-17","NERS:S","NERS:R"],["S","R"],"RAN",
 [f"{CH}:323-361 odds_weight; :626-628 (reopened: applied inside `if pursuit != 0.0`)","o1.md A7 (stance unpriced: a regard-led contested act is chosen at any chance)","o5.md PC-12 (R1 vs R2: removing the believed odds moves the hash 7f3e21fe vs fab1b4f3; figure read, factors 0.22..1.0)","o4.md D5 (believed_capability/kit/body answer None for every person in a built realm; no capability depositor)"],
 ["o1.md:A7","o4.md:D5","o5.md:PC-12,DEC-01","o3.md:SC-04"],[],"OPEN",CH,"2; 04 §C.11 B4 note at loop/deliberate.py:150 (CONVENTION)","CLOSE",
 "Multiply the factor into every value-bearing term (the total), as the outcome term will; a capability depositor at WITNESS is separate new code (~25 lines).",3,True,[],["CHOOSER-001"],"IMPROVE",False,"Two methods for one expected value (S). Believed-fight sampler cost ~12% of a 2-season run (o5 PC-12) is COMBAT.",seeds="0",seasons=2,control=True)

R(23,"Scruple gate is dark: refusal_axis None means Scene.forgone is always () and scruple.overridden never fires","DEAD","chooser",["subsystem"],
 ["H-146","NERS:R"],["R"],"RAN",
 [f"{FX}:1017 refusal_axis=None, :1023 scruple_temperature=0.0 (reopened)",f"{CH}:1091-1135 (strike_scruples); {OP}:876-918","o1.md A12 (refusal_tolerance(p, None) returns candidates untouched, :1119-1121; loop/resolve.py:928-935 reader idle)"],
 ["o1.md:A12,F2","o8.md:F-01"],[],"OPEN",FX,"2","DATA","Jordan-tuned value flip; not a decision-arbitrariness cause.",0,False,[f"B98.88 (workplans/valoria_master_workplan_v12_part44_cont2.md:290)"],[],"RETAIN",False,"Dial group; SWITCHES owns the flip evidence.",seeds="0",seasons=1)

R(24,"intent_disclosure ships 0: declared intents never reach hearsay","DEAD","chooser",["subsystem"],
 ["H-190","NERS:R"],["R"],"RAN",
 [f"{FX}:1106 intent_disclosure=0.0 (reopened)",f"{CH}:1253-1308 (declare_intents returns at rate == 0, :1282)","o1.md A13"],
 ["o1.md:A13,F2"],[],"OPEN",FX,"2","DATA","Data flip of a Jordan-tuned value; told intents would seed hearsay chains.",0,False,[],[],"RETAIN",False,"No B98 carrier found by o1 (H-190 row).",seeds="0",seasons=1)

R(25,"confliction_weight ships 0: conviction strain never damps a choice, and its all-axes damp may be the wrong form","DEAD","chooser",["subsystem"],
 ["H-188","NERS:S"],["S"],"RAN",
 [f"{FX}:997 confliction_weight=0 (reopened)",f"{CH}:249-263 (deliberation_memo: k == 0 returns damp 1.0, :262)","o1.md A16","g3.md F confliction damp (at k>0: 147 act-key changes a season at seed 0, by damping every pursuit axis)"],
 ["o1.md:A16","g3.md:F confliction damp"],[],"OPEN",CH,"2; 04 §A.2 decision/","CLOSE",
 "g3 proposes a one-line scope edit applying the damp to the faith axis only; INTENT UNDETERMINED (H-188 grades the all-axes form its own ASSUMPTION).",2,False,[],[],"EDIT",False,"g3 not cleared by a critic. Not KILLED by K1 (no B98 flip exists for it).",seeds="0",seasons=2)

R(26,"npc_decider_roles ships (): NPC choices inside a duel or hearing use each module's interim policy, not the person","DEAD","chooser",["subsystem","cross"],
 ["B24.13","NERS:R"],["R"],"RAN",
 [f"{FX}:1649 npc_decider_roles=() (reopened)","engine/season/decision/decider.py:39 (make_decider; decides_for false for every role at ())","o1.md D3 (only harness/governance_spine.py:780 sweeps it on)"],
 ["o1.md:D3,F2","x3.md:inventory (field decider role)"],[],"OPEN",FX,"2","DATA","Jordan's value; B98.90 records it BLOCKED (design) at control.",0,False,["B98.90 (workplans/valoria_master_workplan_v12_part44_cont2.md:316; BLOCKED, design: no hearing choice cell, B24.13)"],[],"RETAIN",False,"decider.py:39 cite is o1's. B24.13 is a v12 table row (part2:313), not a ### position; the live carrier is B98.90.",seeds="0",seasons=1)

R(27,"temper_gain and nerve_gain ship 0 with no rows: the person's Focus never steadies a choice","DEAD","chooser",["subsystem"],
 ["H-476","H-480","NERS:R"],["R"],"GREP",
 [f"{FX}:1605 temper_gain=0.0, :1631 nerve_gain=0.0 (reopened)",f"{CH}:811-838 (temper, own_temperature)","io_sites.md B.ships-0/off K8f.177,.181 (temper_gain R get[0+in-file 0]; nerve_gain R get[0]; sets in tests only)","o1.md A9 ('temper_gain 0, no rows')"],
 ["o1.md:A9,F2","o8.md:F-01","io_sites.md:B.ships-0/off"],[],"OPEN",FX,"2","DATA","Jordan's values; B98.13 flips temper_gain.",0,False,[f"B98.13 ({V44}:393)"],[],"RETAIN",False,"io_sites counts are name-token based; zero readers is a lower bound.",seeds=None,seasons=None)

R(28,"The Sensation channel computes standing every deliberation and no term reads it","DEAD","chooser",["subsystem"],
 ["REM-44","04 §B.10","NERS:E"],["E","N"],"GREP",
 [f"{CH}:1056 (reopened: 'the Sensation, which no term reads since REM-44')","o2.md O2-A5 (grep of decision/*.py for .standing / sensation.: 0 readers)","architecture/meta/04_CODE_ARCHITECTURE.md:455,171 (Sensation := (standing); named as a decision/ input)"],
 ["o2.md:O2-A5"],[],"OPEN","engine/season/loop/deliberate.py","1-amend (retiring the channel); 2 (giving it a reader)","REUSE",
 "Either give Sensation.standing a reader in the outcome term (a man whose standing gap is wide petitions/defies more; ~5 lines) or retire the channel by Layer-1 amendment (~10 lines); o2 prefers the reader.",5,False,[],["CHOOSER-001"],"IMPROVE",True,
 "Retiring the channel is a Layer-1 amendment (Jordan ratifies, CONVENTION grade per o2).",seeds=None,seasons=None)

R(29,"View.claim_ids (view_ids) is written for every question and read by no term or formation","DEAD","chooser",["subsystem"],
 ["04 §C.3","H-53","NERS:E"],["E"],"GREP",
 ["engine/season/decision/questions.py:85-112 (view_ids)","engine/season/state/carriers.py:470-474","o1.md C4 (readers: harness/probes.py asserts and decision/sheet.py:243 only; opening_set and score_terms read p.ledger whole)"],
 ["o1.md:C4"],[],"OPEN","engine/season/decision/questions.py","2; 04 §C.3 (CONVENTION-grade conformance gap)","CUT",
 "Leave (no behaviour), or cut the 3-rule roster; report to Jordan because 04 §C.3 promises a View the chooser does not use.",-30,False,[],[],"CULL",True,"Single source; grep claim, not reopened.",seeds=None,seasons=None)

R(30,"Question.bands and the three believed-clock triggers ship off: realm mood never reaches a choice","DEAD","chooser",["subsystem"],
 ["B21d.06","NERS:R"],["R"],"GREP",
 [f"{CH}:153-199 (band_stance, band_pursuit_gain; q.bands stays ())","engine/season/queries/person_q.py:1036 (docstring: every consumer is behind a switch that ships off)","o4.md D8 (switch names turmoil_violence_relief_on, ci_church_decline_on, ci_pursuit_gain_on)","o1.md C5"],
 ["o1.md:C5","o4.md:D8"],[],"OPEN",FX,"2","DATA","Data flip of tables.clocks.triggers switches after the motive build.",0,False,[],[],"RETAIN",False,"Flip evidence belongs to SWITCHES.",seeds=None,seasons=None)

# ---------- QUESTION / OCCASION FORMATION ----------
R(31,"The occasion stamp loses its NAME: Question.classes keeps (id, class), so formation and score cannot tell a stake from an option","DEFECT","chooser",["subsystem"],
 ["H-207","IN-53","NERS:S","NERS:R"],["S","R"],"FULL",
 [f"{WQ}:5827-5842 (reopened: _stamped writes (o, w.class_of(o)) only)",f"{WQ}:6410-6428 (reopened: occasions ride out[:1], the head question)","o1.md B1 (25 occasion producers collapse to (id, CLASS); six share Rung, three share Office)","o2.md O2-A2 (a vacancy stamped on a claim_landed question is answered under that question's about, so aim/duty cannot lean on it)"],
 ["o1.md:B1,E1","o2.md:O2-A2"],[],"OPEN",WQ,"2; 04 §C.3 In: Question[] (Question fields are not tabled in 04)","CLOSE",
 "Carry the occasion name at the one stamp site: Question.stakes ((id, occasion), ...) beside the B21d.06 `bands` precedent (~15 lines + ~5 in carriers.py).",20,False,[f"B43.04 ({P3}:53, options (a)-(c) patch single lanes)"],[],"IMPROVE",False,
 "Prerequisite to a stake term that reads the Question (decision/ may not read World).",seeds=None,seasons=None)

R(32,"A fallback need question is labelled by sort order: 60 of 96 need questions are 'about' off_archbishops_rep","ARBITRARY","chooser",["subsystem"],
 ["04 §C.11","NERS:E"],["E","S"],"RAN",
 [f"{WQ}:6420-6425 (reopened: `first = added[0] if added else held[0][0]`; head = Question(f'q:need:{{first}}', 'need', (), first))","o2.md O2-C1 (run4, seed 0, 4 seasons: 96 of 1605 questions are need; 60 about off_archbishops_rep, the alphabetically first seat id)","engine/season/decision/score_parts.py:98-101 (aim and duty voices own q.about; per o2)"],
 ["o2.md:O2-C1","o2.md:TOP 10 #10"],[],"OPEN",WQ,"2; 04 §C.11 (CONVENTION grade)","CLOSE",
 "Give the synthetic head a source that is not 'need' and about=None; ~3 lines.",3,True,[],[],"EDIT",False,"A 'need' source makes aim/duty treat a sort artefact as a goal if the id ever were a goals.yaml row.",seeds="0",seasons=4)

R(33,"A held shortfall claim orders attention first but no score term reads it: a hungry steward chats about it","DEFECT","chooser",["subsystem","cross"],
 ["A4.S5","H-545","H-168","K1-1","NERS:R"],["R","S"],"RAN",
 [f"{WQ}:5848-5997 (attention_key tier 1 orders a held shortfall claim first, :5931-5939,:5990)",f"{OP}:1368,1542 (_from_shortfall_claim: operand amount only)","o7.md D1 (o7/p_hunger_dec.py seed 0, 6 seasons: steward 28 deliberations, 2 about a shortfall; claim-sourced transfer ranked 17 of 19; 13 resolved transfers, 0 to set_hungry, 0 claim-sourced, transfer.made 0)","o1.md C2,E3","g4.md E8 (grep of choose.py for hunger|shortfall|stores: only an operand comment at :1386)"],
 ["o1.md:C2,E3","o7.md:D1,M2","g4.md:E8","p1_A5.md:L2 need-first arm"],[],"OPEN",CH,"2; 04 §A.2 decision/ (AX-2: read the claim from the own ledger)","NEW",
 "The outcome term's need gate: weight x amount the act moves toward a rung / the shortfall the actor's own ledger holds about that rung, through person_q (o7 D1).",30,False,[f"B44.05 ({P4}:226)",f"B44.04 ({P4}:194)"],["CHOOSER-001"],"IMPROVE",False,
 "Need-first attention alone moved 0 turnover acts (A5 L2), so ordering is not the lever.",seeds="0",seasons=6)

R(34,"Migration formation is inverted: a fed outsider is offered migration INTO the famine; the starving cohort is offered none","DEFECT","chooser",["subsystem","cross"],
 ["A4.S5","H-168","H-545","NERS:R"],["R"],"RAN",
 [f"{WQ}:5082 (places_named excludes the actor's residence and ancestry; per o7)","o7.md M1 (o7/p_hunger_dec.py seed 0: populace (weight 2, starving) has 0 migrate/move candidates in every deliberation; its ledger names only its home; p_steward (fed) offered migrate set_hungry at rank 6-7 and resolved one migrate toward the starving town)","x_aperture_4_0.txt:130-131 (migrate formed 50 att 1; move formed 50 att 0; reopened)"],
 ["o7.md:M1","p1_A4.md:S5 run"],[],"OPEN",WQ,"2; 04 §A.2 queries/world_q","CLOSE",
 "Give a person a destination he can believe in: a destination larder in his own ledger beside the home dearth (B44.04's design reading); formation needs places_named to name a non-home place.",None,False,[f"B44.04 ({P4}:194)",f"B44.05 ({P4}:226, STOPS IF supply ~0)"],["CHOOSER-001"],"IMPROVE",False,
 "Also SETTLEMENTS. B44.04 stated limit: supply likely ~0 in the realm (grain +42%).",seeds="0",seasons=6)

R(35,"A settlement cohort (46% of deliberations) decides by 0.03-0.05 near-ties: petition wins by a 0.045 verb cell","ARBITRARY","chooser",["subsystem","cross"],
 ["A5.G3","NERS:R","NERS:S"],["R","E"],"RAN",
 ["o2.md O2-A7 (o2w/run4.py 0 4: seed 0, 4 seasons, 1605 deliberations; 737 cohort deliberations; first-sampled cohort choices oblige 294, petition 229, tend 73, transfer 28; petition p_npc_009 (0.045, 0.579) vs tend (0.0, 0.579); top1==top2 exactly in 726 of 1605)","o2.md O2-A7 CONTROL (per-tick top-subject share tracks whom cohorts regard, not what a petition asks)"],
 ["o2.md:O2-A7,TOP 10 #4"],[],"OPEN",CH,"2; 04 §A.2 decision/","NEW",
 "The outcome term with the cohort's own need as input (believed shortfall at its hearth, a burden it holds) plus O2-B9 (a petition that asks for something); folded into CHOOSER-001's estimate.",None,False,[f"B44.05 ({P4}:226)"],["CHOOSER-001"],"IMPROVE",False,"Also SOCIAL/ECONOMY (petition churn 142 of 146 strand moves).",seeds="0",seasons=4,control=True)

R(36,"Guard cohorts carry an empty pursuit vector, so every candidate scores 0.0 and writ answers are a zero-score draw","ARBITRARY","chooser",["subsystem","cross"],
 ["A1.P1","NERS:R","NERS:S"],["R","S"],"RAN",
 ["o2.md O2-A9 (run4 seed 0, 4 seasons: 61 of 1605 deliberations have a top of exactly 0, 60 guard cohorts; every resolved comply (2) and construe (2) was cohort_guard_off_duchess_hafenmark; gov1 one season: all three answers scored (0,0,0,0,0,0) at ranks 30/31/32 of 79)","o2.md O2-A9 (verified at build: cohort_guard_off_king, _duchess_hafenmark, _duke_varfell have pursuits == {})",f"{APE}:100,104,115 (comply att 2, construe att 2, evade/defy att 0; reopened)"],
 ["o2.md:O2-A9","p1_A1.md:RUN 2 (tiny-world contrast)"],["O2:RAN (A1 RUN 2 read the tiny world as a real choice; at realm scale it is a zero draw)"],"OPEN","engine/season/boot/realm.py","2; 04 §A.2 boot/ (the World at construction)","DATA",
 "Seed guard-cohort pursuit weights at build (data/boot edit) and let the outcome term read legitimacy(p, issuer) for comply/evade/construe.",10,False,[f"B43.04 ({P3}:53)",f"B28.03 (workplans/valoria_master_workplan_v12_part35.md:169)"],["CHOOSER-001"],"IMPROVE",False,
 "o2: grep of cohort_guard in workplans was 'not run - UNVERIFIED' for a guard-motive carrier. Overlaps GOVERN.",seeds="0",seasons=4)

# ---------- REGARD / STANCE ----------
R(37,"Learned regard is 25-65x smaller than build-time stance, and stance rows never change in play","DEFECT","chooser",["subsystem","cross"],
 ["A2.S4","G6","H-192","NERS:S","NERS:R"],["S","R"],"RAN",
 ["o4.md D3 (PI-0/PI-1: at the top's subject stored mean 1.44 vs judged 0.029 vs told 0.004; over 365 pairs stored 4.37 vs judged 0.175 vs told 0.067; ablating stored stance changes the top for 28 and 29 of 86, ablating deeds for 13 and 6)","g2.md FIRES interim (seed 0: stance rows 85 at build, 85 after 3 seasons, unchanged in every snapshot)","p1_A2.md S4 RUN FIRES (7 -> 166 of 2,917 pairs gain a nonzero judged regard; 0 stance.*/forgive events in 2 seasons)"],
 ["o4.md:D3,TOP 10 #1","g2.md:FIRES interim","p1_A2.md:S4"],[],"OPEN",PQ,"2; 04 §B.2 stance[] read by decision; §C.11","DATA",
 "regard_unit: stance (B10.09's arm: each deed one valence step) puts deeds on the stance rows' unit; then read the ratio.",0,False,[f"B98.09 ({V44}:338; conditional on median computed half >= 0.5)"],[],"IMPROVE",False,"Units: stance rows to +-25; regard_unit raw sums pursuit-dot deeds (~+-0.3 each). g2 not yet complete (its horizon arms absent).",seeds="0-1",seasons=2)

R(38,"regard counts every copy of a deed and ignores confidence, teller and age; grievance_against counts distinct origins","MISOWNED","chooser",["subsystem"],
 ["H-192","ED-IN-0322","NERS:S"],["S","R"],"RAN",
 ["o4.md D3-b DUP (tiny_world: 3 anonymous copies -> regard.told -0.450 vs grievance 0.382; 1 told conf 5 -> regard -0.150 vs grievance 0.019; named teller == anonymous in regard)","g2.md R-FADE (judged regard -0.84 at ticks 0, 4, 10, 20, 40 while the claim's confidence falls 100/80/50/0/0; told k copies: -0.84 -> -17.64 at k = 20)",f"{PQ}:162-180 (_split_deeds) vs :207-233 (_deed_grievance) (per o4)"],
 ["o4.md:D3-b","g2.md:R-FADE"],[],"OPEN",PQ,"2; CLAUDE.md §8 (every rule lives once; CONVENTION)","REUSE",
 "_split_deeds groups by triple and weighs by LedgerReader._support as _deed_grievance does (~10 lines, declared hash mover); or record that regard's no-confidence rule is deliberate (docstring cites §3 'regard never calls weigh').",10,False,[],[],"EDIT",False,"Primary owner EPISTEMIC (memory/fade); kept here because regard is the stance term's input.",seeds="0",seasons=3)

R(39,"A grudge LOWERS 12 of 13 verbs offered on its object and raises only speak (H-337 polarity inverted)","DEFECT","chooser",["subsystem","cross"],
 ["A2.S4","H-337","H-282","NERS:R"],["R"],"RAN",
 ["p1_A2.md S4 RUN (c): stance -10 gives -20 to 12 of 13 verbs, +20 to speak only; control stance 0 all 0.0","g2.md R-POL (re-run of a2/stance.py at HEAD: reproduced 12/13; regard_sign -1 on 13 rows, +1 on 57 incl. forge, conceal, lie, tell, surveil, interview, sabotage, seize, raze, requisition, destroy_record)",f"{CH}:207-239 (_stance_arm), :85-139 (stance_term)"],
 ["p1_A2.md:S4","p1_A5.md:ITEM MAP","g2.md:R-POL","s6.md:S4a polarity row"],["G2:REPRODUCED at HEAD (H-337 row text partly stale: 'every row but seven' is now 'but thirteen')"],"OPEN","engine/season/verb_table.yaml","2; data (regard_sign column, B10.11)","DATA",
 "regard_sign cells on the covert/harmful +1 rows (data at the owner); no new code.",0,False,[f"B98.16 ({V44}:434; disputed, see CHOOSER-040)"],[],"EDIT",False,"g2 lists stance_polarity arms; the hostile-act sign itself is a regard_sign column question.",seeds="0-1",seasons=2)

R(40,"Does B98.16 carry H-337's polarity inversion? p3a3 says yes; s5 and s6 say it is a different arm","CONFLICT","plan",["cross"],
 ["H-337","B98.16"],None,"FULL",
 [f"{V44}:434-444 (reopened: B98.16 step 2 flips stance_polarity declared -> beneficiary, 'regard is read for whom an act is done'; reads BENEFICIARY chosen n moved k)","p3a3.md line 20 (i-other: H-337 carried by B98.16 stance_polarity, code choose.py:86-92, 208-210)","s6.md line 56 (B98.16 row 18 is who benefits, not the hostile-act sign; regard_sign -1 exists on declare and conspire only per s6)"],
 ["p3a3.md:i-other","s6.md:S4a polarity","s5.md:B98.16 row"],[],"OPEN",V44,"0 (plan text)","NONE","Name whether B98.16's `beneficiary` arm is the H-337 repair or a different arm; the digest does not pick.",None,False,[f"B98.16 ({V44}:434)"],[],"n/a",False,"Reopened B98.16 text supports neither reading outright; its SOURCE rows are 17-18 and W4, not H-337.",
 conflicts=[{"source":"p3a3.md (i-other row)","claim":"H-337 is carried under another handle: B98.16 stance_polarity","evidence":"cites part44:434-444 and choose.py:86-92,208-210"},
  {"source":"s6.md line 56; s5.md (B98.16 P/N)","claim":"B98.16 row 18 stance_polarity=beneficiary is a different arm (who benefits), not H-337's hostile-act sign; no carrier for the polarity","evidence":"regard_sign -1 on 2 rows only per s6 (verb_table.yaml:562, :1750); g2 now counts 13 rows -1"}],adjudicated=None)

R(41,"Choice-sourced operands with no alignment cells tie: every NPC duel is fought at accept: blood, stakes None","ARBITRARY","chooser",["subsystem","cross"],
 ["A3.PC-3","B28.06","NERS:R"],["R"],"RAN",
 ["o5.md PC-10 (R1 5/5, R2 6/6 challenge Records carry stakes: None; every NPC duel at duel_terms.accept: blood, rosters.yaml:1063)","o5.md line 145 (B28.06 adds the choice but without choices.stakes cells the three candidates tie and the draw decides)","io_sites.md K4e.9 (choice-sourced requisition: payload key amount_share ranged by the chooser; options.py::operand_bags/_fanned_choices)"],
 ["o5.md:PC-10,line 145","io_sites.md:K4e.9"],[],"OPEN","engine/season/rosters.yaml","2; data (rosters.yaml choice_sourced, tables.alignment.choices)","DATA",
 "choices cells for the stakes key (the marshal precedent) read by decision/options.py::operand_bags.",0,False,["B28.06 (workplans/valoria_master_workplan_v12_part35.md:260)"],[],"EDIT",False,"Primary owner COMBAT; the operand-bag side is chooser's.",seeds="0",seasons=2)

# ---------- OTHER OWNERSHIP / CONFORMANCE ----------
R(42,"budget keeps an office-bonus term that 04 §A.3 row 15 refuses; the King's budget is 14 against 5 releasable laps","MISOWNED","chooser",["subsystem"],
 ["04 §A.3 row 15","H-92","H-330"],["E"],"FULL",
 ["engine/season/decision/budget.py:51-53 (reopened: b = k + live holds * budget_office_bonus); engine/season/data/fixtures.py:635 budget_office_bonus=1 (reopened)","architecture/meta/04_CODE_ARCHITECTURE.md:202 (reopened: row 15 'budget includes an office_bonus | refused')","workplans/valoria_master_workplan_v13_part3.md:53 (B43.04 reading: King's budget 14 over 9 live holds vs scenes_per_lap 1)"],
 ["o1.md:D1","s5.md:B43.01","p3a2.md:B43 HOLDS (a)/(b)"],["P3A2:HOLDS (budget_office_bonus is in fixtures, budget.py, deliberate.py, sim_params.json, hole_register.yaml)"],"OPEN","engine/season/decision/budget.py","2 vs 1 (CONVENTION; the CODE moves, not the spec)","CUT",
 "Delete the term (B43.01's instruction).",-3,True,[f"B43.01 ({P3}:76)"],[],"EDIT",False,"Carried and cut-shaped; recorded so the Layer-1 direction (code changes to match 04) is not reversed.")

R(43,"explain(stance) accounts for ~2% of the value that decides: stored stance rows are not claims","DEFECT","chooser",["subsystem"],
 ["04 §C.11","NERS:E"],["E"],"RAN",
 [f"{PQ}:3494-3534 (explain; stance branch derives from deed claims only, :3507-3508)","o4.md X1 (PI-0: at the top's subject stored mean 1.44 vs deeds 0.033)","o4.md X1 (git grep: only decision/sheet.py builds a Value and only tests call explain)"],
 ["o4.md:X1,X2"],[],"OPEN",PQ,"2; 04 §C.11 (explain signature, no World; CONFORMS)","REUSE",
 "explain's stance branch adds the holder's bond: claims of v.subject (boot/realm.py::seed_relations :944-956, reopened, already deposits one beside every stance row); ~5 lines at one owner.",5,False,[],[],"IMPROVE",False,"No surface calls explain today (the port's B41 gate); K2 killed cutting explain (CHOOSER-046).",seeds="0-1",seasons=2)

R(44,"decision/__init__ names five members and omits decider.py and score_parts.py","STALE","chooser",["subsystem"],
 ["04 §A.2"],None,"FULL",
 ["engine/season/decision/__init__.py:1-30 (reopened; names questions, options, choose, budget, sheet; grep decider|score_parts = 0 hits)","p2_C3.md C3-19"],
 ["p2_C3.md:C3-19"],[],"OPEN","engine/season/decision/__init__.py","2","CLOSE","Add the two members to the docstring.",3,True,[],[],"EDIT",False,"The AX-2 claim in the same docstring holds (CHOOSER-064).")

R(45,"choose.py restates stance_scale's lowest swept value as _STANCE_SCALE_LOW = 0.2","MISOWNED","chooser",["subsystem"],
 ["CLAUDE.md §0.05 cl.3"],None,"PARTIAL",
 [f"{CH}:82 (reopened: _STANCE_SCALE_LOW = 0.2, comment names fixtures.py §stance_scale H-464)",f"{FX}:1552 (swept 25 / 0.2 / 0.4 / 0.8; reopened)"],
 ["p2_C2.md:hard-coded game numbers note"],[],"OPEN",CH,"2","NONE","C2: 1 line, its comment names the owner; 'not worth an edit'.",1,False,[],[],"EDIT",False,"Recorded as found-and-declined by C2.")

R(46,"Cut explain, score_parts and other callers-only-in-tests helpers (C2-05)","DEAD","chooser",["subsystem"],
 ["04 §C.11"],None,"GREP",
 ["p2_C2.md C2-05 (explain person_q.py:3494, score_parts decision/score_parts.py:83: no non-test caller)","k2.md KILLED (explain is 04 §C.11; score_parts v13_part3; RETREAT_AT live via getattr)"],
 ["p2_C2.md:C2-05","k2.md:KILLED"],["K2:KILLED (most of C2-05)"],"KILLED",SP,"2","CUT","(Killed.) Kept so it is not re-raised: explain is the 04 §C.11 contract and score_parts is read by the plan.",-350,False,[],[],"RETAIN",False,"killed_by K2 (k2.md: 'most of C2-05'); the explain coverage defect is CHOOSER-043.",killed_by="K2")

# ---------- PLAN / CARRIERS ----------
R(47,"B98.07's rule ships the smallest passing stance_scale and has no bound on a verb's share, so it can select the oblige flood","PLAN-DEFECT","plan",["subsystem"],
 ["K1-2","R-08.a","B98.07"],["S","R"],"FULL",
 [f"{V44}:314-326 (reopened: rule (a) k >= 1 differs, (b) k < n/2, (c) test green; 'smallest of {{0.2, 0.4, 0.8}}'; oblige share 'quoted beside the control, not asserted')","p1_A5.md L2 (stance_scale 0.8: oblige 236 of 459 = 51%; 65% with need-first + aim 1)",f"{FX}:1552 (reopened)"],
 ["p3a2.md:X3","s5.md:F5","s6.md:gap 5","ks_b.md:(c)","ks_c.md:gap 5","t5.md:line 192","k5.md:D-3"],["KS-B:UPHELD (properly hedged)","KS-C:UPHELD (no collapse bound)","K5:CONFIRMED D-3 applied (oblige share quoted, not asserted)"],"OPEN",V44,"0 (plan text)","CLOSE",
 "Add a clause to B98.07: the modal verb's share is not above the control's and no governance or war att falls below the control's; ks_c: 'a CLOSE clause is fine, as an amendment to the item's V2 choice'.",6,True,[f"B98.07 ({V44}:314)"],[],"EDIT",False,"B98.07 reads LOYAL acts only (K3 D6.1 KEPT), not the 85%-by-draw break.")

R(48,"B98 opens after the motive build's attempt, not its success: B44.05 can STOP and B98 still opens","PLAN-DEFECT","plan",["subsystem"],
 ["K1-2","B44.05","B98"],["S"],"FULL",
 [f"{V44}:82 (reopened: GATE: Batch B44w-wr-motive, justified by B44.07/H-550 only)",f"{P4}:226 (B44.05 STOPS IF (a) supply ~0, (b) B44.04 STOPPED)"],
 ["p3a2.md:X3","p3b.md:K1-2","s5.md:F5","ks_b.md:(c)","k5.md:K1-2 row"],["K5:order met at batch level; S defect not fixed"],"OPEN",V44,"0 (plan text)","CLOSE","Optional: add B44.05 to B98.07's DEPENDS ON (p3b); the ordering holds whenever B44.05 is built but not when it stops.",1,False,[f"B98.07 ({V44}:314)"],[],"EDIT",False,"p3b: 'PRESENT, structurally, for a different stated reason'.")

R(49,"B43.04 (d) and B44.05 edit the same slot reader (goal_lean/duty_term) in two lanes with no edge between them","PLAN-DEFECT","plan",["subsystem"],
 ["K1-1","R-04.a","R-04.c2","B43.04","B44.05"],["S","R"],"FULL",
 [f"{P3}:62 (reopened: (d) edits the ONE existing slot reader duty_term or goal_lean, 'the readers B44.05 edits for move/migrate'; B43 gates only on B47)",f"{P4}:226-228 (B44.05: 'edit the existing slot reader')","p3b.md K1-1 (B43 (FA) and B44w (WR) are different lanes with no edge; B44.05 reads tables.alignment.choices while B43.04 (b) may edit tables.alignment)"],
 ["p3a2.md:X1","p3b.md:K1-1","k3.md:D2.2","f4.md:D-2","k5.md:fix B43.04","s5.md:F4"],["K3:NARROWED (no B44w->B43 edge; closure covers revoke and declare/march/retain only)","K5:CONFIRMED D-2; B43.04(d) is R-04.a/R-04.c2's sole carrier"],"OPEN",P3,"0 (plan text)","CLOSE","Either an edge (B43.04 reads after B44.05's reader edit) or a statement that the two edits merge by hand; f4 D-2 narrowed the sentence and added no gate.",6,False,
 [f"B43.04 ({P3}:53)",f"B44.05 ({P4}:226)"],[],"EDIT",False,"Different lanes (FA, WR) can run concurrently; v13 merge rule is by-hand census at choose.py / options.py.")

R(50,"B43.04 (d) is a new branch beside goal_lean, not a value edit: goal_lean is need-gated and vacancies arrive as classed referents","PLAN-DEFECT","plan",["subsystem"],
 ["R-04.a","R-04.c2","B43.04"],["R","S"],"FULL",
 [f"{CH}:430-447 (reopened: returns 0.0 unless q.source == 'need' and a live goals.yaml commit)",f"{WQ}:4671-4682 (reopened: vacancies returns () for a person granted no confer; stamped as classed referents)",f"{P3}:62 (reopened: '(d) ... on the order of tens of lines ... K1's estimate ~60, unverified')"],
 ["s5.md:F4","ks_b.md:(a)","s6.md:P7 row"],["KS-B:UPHELD in mechanism (size unverified)"],"OPEN",CH,"2; AX-2 binds (no world_q import)","NEW",
 "A person-side read of the question's classed referents (carriers.py:558-567) or his own ledger (person_q.vacant_named) avoids a World read, so the branch may be smaller; wins only where no stance-led top is offered (RUN L0: sampled tops oblige 157 (< 4), argue 71 (>= 4)).",None,False,[f"B43.04 ({P3}:53)",f"B44.05 ({P4}:226)"],["CHOOSER-052"],"IMPROVE",False,"Size 'tens of lines' is the plan's own unverified estimate.",seeds="0",seasons=1)

R(51,"succeed has no response-side carrier: B43.04's list omits it and (d)'s 'a vacancy in a seat the holder fills' means held seats","GAP","plan",["subsystem","cross"],
 ["A1.P2","R-04.c2","H-207","H-253","H-289","NERS:R"],["R"],"RAN",
 [f"{P3}:37,61 (B43.04's reading lists establish, confer, revoke, requisition, dispatch, convene, comply, evade/defy; no succeed)",f"{WQ}:4671-4682 (reopened: vacancies is the APPOINTER's view; () for a non-conferrer, so it would never name an heir's seat)","p1_A1.md RUN C (a1_throne2.py 0: heir's 3 deliberations rank succeed 75/89, 101/119, 60/119; heir took argue twice, never succeed)",f"{APE}:149 (succeed formed 5 att 0; reopened)","o1.md THE 18 (succeed 38/0, 37/0, 41/0 at seeds 0-2)"],
 ["p3a3.md:F1","s6.md:P2 link5,gap 1","ks_c.md:gap 1","k3.md:P3a3 F1 SOFTENED","p1_A1.md:P2"],["KS-C:UPHELD gap; fix 'reuse world_q.vacancies' REJECTED as written"],"OPEN",P3,"0 (plan text)","CLOSE",
 "Add succeed to B43.04's reading and after-reading; in the (d) reader test person-side whether the candidate's subject is a seat his own ledger names vacant (person_q.vacant_named, matched on the row's shape, never the verb's name).",8,False,[f"B43.04 ({P3}:53, omits succeed)"],["CHOOSER-052"],"EDIT",False,"WP13:613 states the non-carry ('a seat emptied by a natural death may stay empty'). F3: formation built (world_q.py:4671); H-207(A) bars driving revoke only.",seeds="0",seasons=4)

R(52,"Feeding the outcome term from world_q.vacancies (A5 LP-A; s6 gap 1 REUSE) breaches AX-2: decision/ imports no world_q","DEFECT","chooser",["subsystem"],
 ["AX-2","04 §C.3"],["S"],"FULL",
 ["architecture/meta/04_CODE_ARCHITECTURE.md:656 (reopened: 'decision/ imports person_q and data/. It does not import state/, world_q or loop/.')",f"{CH}:50-70 (reopened imports: person_q, data, state.carriers only)",f"{WQ}:4671-4682 (reopened: vacancies is resolver-side and read-only; takes a World)","p1_A5.md LP-A ('read from EXISTING queries (world_q.vacancies IN-53...)')"],
 ["ks_c.md:gap 1","p1_A5.md:LP-A","s6.md:gap 1"],["KS-C:REJECTED the form as written (Layer 1 AX-2); conformant form is person_q.vacant_named"],"KILLED",CH,"1 (AX-2)","REUSE","(Killed form.) Read person-side: Question classed referents or person_q.vacant_named(ledger, obj) (person_q.py:2684, reopened).",8,False,[],[],"n/a",False,"killed_by KS-C (ks_c.md gap 1). The AX-2 constraint stands for any stake term and is the reason Question.stakes (CHOOSER-031) is its prerequisite.",killed_by="KS-C")

R(53,"B47.07 routes an edit only for governance and travel: restore, work, found, sabotage, arrest, fight, forgive, succeed have no choice carrier","PLAN-DEFECT","plan",["subsystem"],
 ["K1-1","R-05.b","R-04.c6"],["R"],"FULL",
 [f"{P1}:149 (reopened GATE sentence: classes are inputs; B43.04 reads governance, B44.04 reads travel; 'declare, march and retain are content and dials')","s6.md gap 3 (B12c.07/.19-.22, B98.36 give formation work; v13:275 covers only B43.04/B44.05)",f"{APE}:122,143,146,160 (found att 0, restore att 0, sabotage att 0, work att 0; reopened)","o1.md THE 18"],
 ["s6.md:gap 3","ks_c.md:gap 3","p3a3.md:F4,F13"],["KS-C:UPHELD, sharpened (B12c IS-A-08 gate will fail on the upkeep verbs on the critical path)"],"OPEN",P1,"0 (plan text)","CLOSE",
 "Name these verbs in v13 §3.2's non-carry and M3's risk line; re-scope B12c's REQUIREMENT as Jordan re-scoped declare/march/retain at B21b (requirements.yaml:697-699); or reuse the one (d)/B44.05 reader.",6,False,[f"B47.07 ({P1}:140)"],[],"EDIT",False,"k3 sharpened: B45.01 widening carries declare/march/retain only.")

R(54,"B44.04 names 'world_q.hunger's Event, already deposited' as the motive reading: no such Event exists and hunger() has no game caller","STALE","plan",["subsystem"],
 ["H-168","H-545","B44.04"],["R"],"FULL",
 [f"{P4}:197 (B44.04 SOURCE: 'a shortfall: claim ... (world_q.hunger's Event, already deposited)'; DEPENDS ON EXISTS-IN-TREE world_q::hunger)","grep (digest, reopened): non-test callers of hunger( are engine/season/harness/populated.py:109,137 only","o7.md D2 (core callers 0; fixtures.py:528 'Read ONLY by world_q.hunger, a report the loop never reads'; the deposited fact is the shortfall Observation)"],
 ["o7.md:D2"],[],"OPEN",P4,"0 (plan text)","CLOSE","Correct B44.04's text to name the shortfall claim (plan edit); a decision/ reader could not call world_q.hunger anyway (AX-2).",2,True,[f"B44.04 ({P4}:194)"],[],"EDIT",False,"Plan edit only.")

R(55,"Four B98 occasion flips (B98.28, .50, .61, .14) gate on formed counts or a score-top share, the links Part 1 measured as holding","PLAN-DEFECT","plan",["subsystem"],
 ["K1-1","B98.14","B98.28","NERS:R"],["R"],"FULL",
 [f"{V44}:410-418 (reopened: B98.14 rule reads the one-top-verb share across need vs claim_landed; aperture rows 'quoted beside the control, not asserted')","s6.md gap 2 (B98.28 p44c:61, B98.50 p44c:277, B98.61 p44c2:9, B98.14 p44:410)","p1_A5.md L2 (aim_gain 1.0 and 10: 0 of 457 acts differ)"],
 ["s6.md:gap 2,P5 row","ks_c.md:gap 2","s5.md:B98.14","f4.md:D-3"],["KS-C:UPHELD for B98.28 and B98.14; sharpened for B98.50; softened for B98.61 (formation is right for an occasion dial)"],"OPEN",V44,"0 (plan text)","CLOSE",
 "Read the att/ex columns aperture already prints in place of formed, or the att difference between control and flipped arm; edits the items' own 'quoted, not asserted (V2)' lines.",8,False,[f"B98.14 ({V44}:410)"],[],"EDIT",False,"D-3 (f4) already added the aperture rows to the B98.07/.14 probes as quoted, not asserted.")

R(56,"B98.01's rule needs an executed contested confer, and confer is attempted 0, so it ships nothing unless B43.04 lifts it","PLAN-DEFECT","plan",["subsystem"],
 ["B98.01","H-414","NERS:R"],["R"],"PARTIAL",
 [f"{V44}:232 (B98.01 heading)","s6.md line 159 (B98.01 self-limits: needs executed confer, k=0 today)","s5.md F4 (reach N: B98.01, .13, .14, .15, .28 per Part 1 RUN L2)"],
 ["s6.md:aim/fit/risk row","s5.md:F4,line 323","t5.md:B98 flips"],[],"OPEN",V44,"0 (plan text)","NONE","Self-limiting by design: the flip is data after the outcome term; no edit proposed by any source.",0,False,[f"B98.01 ({V44}:232)"],["CHOOSER-001"],"n/a",False,"Recorded so B98.01's inertness is not mistaken for progress. B98.01 body not reopened by the digest.")

R(57,"ED-FA-0056 (i) (declare, march, retain) had no carrier; B45.01 now re-reads them, which adds a reading and cannot move R-05.b","PLAN-DEFECT","plan",["subsystem"],
 ["ED-FA-0056","R-05.b","R-06.a","R-08.a"],["R"],"FULL",
 [f"{P5}:39,46 (reopened: B45.01 'the five uncelled verbs get alignment cells; declare, march, retain re-read (ED-FA-0056 (i))')","registers/editorial_ledger_fa.jsonl:3 (ruling (i), per f4/k5)","requirements.yaml R-05.b (whole table, n of n; last reading 21/19/21 of 70 per k5)","k5.md D-1 ('at shipped stance, cells cannot clear a stance-led top ... declare's pursuit below 0 for 11 of 13')"],
 ["f3.md:D5.1","k3.md:D5.1","f4.md:D-1","v1.md:D-1,D-1b","k5.md:D-1"],["K3:KEPT/SHARPENED","V1:PARTIAL (D-1b: widening adds a reading, cannot move whole-table R-05.b)","K5:CONFIRMED as faithful; capability to make war fire plausible but unmeasured"],"NARROWED",P5,"0 (plan text)","CLOSE","Carried by widening B45.01 (done in the tree); the yield is decided only at B98.07/.14 after M3; how often wars start is held back to Jordan.",None,False,[f"B45.01 ({P5}:46)",f"B98.07 ({V44}:314)",f"B98.14 ({V44}:410)"],["CHOOSER-001"],"IMPROVE",True,"Hold-back: changing an authored cell is a Jordan question (how often wars start). Overlaps WAR/PLAN.")

R(58,"Merge B44.04 into B44.05 (the design is only the first paragraph of the build's commit)","PLAN-DEFECT","plan",["subsystem"],
 ["D-18","B44.04","B44.05"],None,"FULL",
 [f"{WP13}:133 (reopened: D-18 'design first': a DESIGN-FIRST item precedes its build in the same batch)",f"{P4}:194-198 (B44.04 design; 0 net lines)","p3a2.md line 102 (merge saves a position, a proposals file, a dispatch)"],
 ["p3a2.md:B44.04 (c) merge","f3.md:overturned list","k3.md:merge rejected KEPT"],["F3:OVERTURNED (D-18 ruling)","K3:KEPT overturn"],"KILLED",P4,"0","CUT","(Killed.) D-18 is a ruling; B44.04 stays a design-first item.",-1,False,[f"B44.04 ({P4}:194)"],[],"RETAIN",False,"killed_by F3 (D-18; K3 kept). Small side note kept from p3a2: B44.04 should cite B47.07's table instead of repeating its re-measure (text only).",killed_by="F3/K3")

R(59,"Occasion dials vacate seats with nothing to refill them: does B37.10 gate on the motive build? Sources disagree","CONFLICT","plan",["cross"],
 ["K1-3","A-15","R-04.c2","B37.10"],None,"FULL",
 ["workplans/valoria_master_workplan_v12_part32.md:255-262 (B37.10 step 4 names B43.04 as the refill owner)",f"{P4}:263 (reopened per ks_c: 'No gate (B44 does not wait on B37)' is the opposite direction)","p1_A5.md L2 mortal arm (illness_rate 0.05, 2 seasons: person.died 5 vs 0; tenure.closed 7 vs 4; 0 succeed/confer/establish in s2)"],
 ["k1.md:SURVIVING 3","p3a2.md:X2","f3.md:K1 table (3 no edge needed)","f4.md:D-31,line 103","ks_c.md:gap 4","k5.md:K1-3 row"],[],"OPEN",WP13,"0 (plan text)","CLOSE","F4 added a reading clause at B37.10 step 4 (governance_spine play s 2: vacated and filled quoted); the edge question stays open.",None,False,[f"B43.04 ({P3}:53)","B37.10 (workplans/valoria_master_workplan_v12_part32.md:255)"],["CHOOSER-051"],"n/a",False,"A-15 (natural death on) is Jordan's; K5: 'seats will empty; refill likely uncarried; stated (WP13:612)'. Overlaps GOVERN/SWITCHES.",
 conflicts=[{"source":"k1.md #3; p3a2.md X2","claim":"B37.10 must gate its reading on the motive build; dials vacate seats with nothing to refill them","evidence":"x_registers STRIFE line (DN has no route); RUN L mortal arm"},
  {"source":"f3.md K1 table; ks_c.md gap 4","claim":"No edge needed: the census refilled column is in B37's gate and A-15 is a ruling; a B44w edge is unjustified (travel, not refill)","evidence":"ks_c: 'upheld that it is not applied; softened'; the citation (v13p4:268) is really :263"}],adjudicated=None)

R(60,"The travel motive's supply is ~0 in the realm: B44.05 STOPS IF supply ~0 and move/migrate may stay dark","GAP","chooser",["subsystem","cross"],
 ["H-545","H-168","R-05.b","A4.S5"],["R"],"PARTIAL",
 [f"{P4}:194-196,226 (B44.04 (3): supply at two seasons, 'H-545 records 1 of 85 persons below his body ceiling after two seasons and a believed destination stock in 19 of 283 Candidates'; B44.05 STOPS IF (a) supply ~0)","p1_A4.md RUN C (realm seed 0, 3 seasons: grain 2160 -> 3066 (+42%), 0 eaters short each season)","s6.md S5 row ('supply likely ~0 (no realm scarcity)')"],
 ["s6.md:S5","s5.md:B44.05 row","p1_A4.md:RUN C"],[],"OPEN",P4,"0 (plan text)","NONE","If supply is ~0 B44.05 builds nothing and records the horizon in H-545; flight then depends on an occasion dial (LP-B famine/season_terms) that ships 0.",None,False,[f"B44.04 ({P4}:194)",f"B44.05 ({P4}:226)"],["CHOOSER-034"],"n/a",False,"Reasoned, not run, for the travel supply at two seasons (B44.04 will re-read). Overlaps SETTLEMENTS/SWITCHES.",seeds="0",seasons=3)

# ---------- HOLDS ----------
R(61,"HOLDS: temperament x witnessed deed -> regard -> choice is one computed path that responds symmetrically to personality","HOLDS","chooser",["subsystem"],
 ["A2.S4","A5.G6","NERS:R"],["R","N"],"RAN",
 ["p1_A2.md S4 RUN (a) tiny_world, 30 pursuit vectors (+-3 on each of 15): 8 distinct top verbs; no-pursuit baseline all 0.0; (b) trail_world: judged regard of the forger flips sign with the pursuit's sign, 30 of 30, no-pursuit control 0.0; (c) stance -10 changes stance_term by -20 for 12 of 13 verbs","g2.md R-POL (stance -10/0/+10 re-run at HEAD)","p1_A5.md G6 EXECUTES HOLDS"],
 ["p1_A2.md:S4","p1_A5.md:G6,ITEM MAP","g2.md:R-POL"],["K1:not killed (RETAIN)"],"OPEN",None,"2","NONE","Checked and sound: do not re-raise. What is NARROWED is its scale (CHOOSER-004) and polarity (CHOOSER-039), not the path.",None,False,[],[],"RETAIN",False,"Row status OPEN is the register default for HOLDS; nothing to fix.",seeds="0-1",seasons=2,control=True)

R(62,"HOLDS: hearsay -> question -> decision is the most exercised joint; claim_landed answers 1,509 of 1,610 deliberations; need-first attention is not the lever","HOLDS","chooser",["subsystem"],
 ["A5.G5","NERS:N"],["N"],"RAN",
 ["o1.md C1 (claim_landed 333/338/319 vs need 54/60/55 per season, seeds 0-2)","p1_A5.md G5 and L2 need-first arm (255 need deliberations answered vs 54; 0 turnover acts)","p1_A5.md G1 (46,591 claim.deposited raise 60,950 claim questions vs 3,292 need; 2 of 1,610 deliberations answer an org goal: a second break that is NOT the cause)","o4.md PI-0 (removing the whole ledger changes the first pick for 61 of 86; hearsay alone 27 of 86, almost all oblige on realm-wide seat news)"],
 ["o1.md:C1","p1_A5.md:G5,L2","o4.md:ANSWER TO THE FOCUS QUESTION","k1.md:not killed"],[],"OPEN",None,"2","NONE","Checked: questions_for (world_q.py:6072-6232) works; ordering the need question first moved 0 turnover acts, so do not re-raise attention order as the response-side lever.",None,False,[],[],"RETAIN",False,"Knowledge decides what a person can attempt (formation/occasion), barely what he prefers (o4).",seeds="0-2",seasons=1,control=True)

R(63,"HOLDS: the keyed Gumbel draw is sound as a mechanism: per-candidate noise, no alphabetical tie-break for verbs (H-96)","HOLDS","chooser",["subsystem"],
 ["H-96","NERS:S"],["S"],"FULL",
 [f"{CH}:939-960 (reopened: stream per (verb, subject) so a forked decision changes only what differs; trailing sort terms are a stable total order, not the tie-break)","o1.md A9 (mechanism sound; the INPUT is missing)",f"{FX}:359-361 (H-96 sweep 0 / 0.01 ... 1.0; choice_temperature 0.05)"],
 ["o1.md:A9","o4.md:T1 (the draw is right for a true tie)"],[],"OPEN",None,"2; 04 PART D row 41a (DELIBERATE permutation falsifier) CONFORMS","NONE","Do not remove or re-key the draw to fix ties; fix the missing inputs (CHOOSER-001) and the counterparty key (CHOOSER-007).",None,False,[],[],"RETAIN",False,"")

R(64,"HOLDS: decision/ is an AX-2 island: it imports no World, world_q or loop; the by-path scan has a floor","HOLDS","chooser",["subsystem"],
 ["AX-2","04 §A.2","04 §C.3"],["S"],"FULL",
 ["p2_C1.md N-2 (AST graph: decision/ imports only state.carriers, state.ledgers, queries.person_q, data.*, trace_log, gaps)","engine/season/decision/choose.py:30-70 (reopened: imports person_q, data, state.carriers, state.gaps; grep world_q in decision/*.py hits comments and docstrings only)","engine/season/tests/test_season_shape.py:2053,2068,2108 (by-path scan over files.decision_modules() with a floor; reopened as present)"],
 ["p2_C1.md:N-2","p2_C3.md:C3-19 (AX-2 half TRUE)","o1.md:A15"],["K2:not killed"],"OPEN",None,"2; 04 §A.2 decision/ row, §C.3","NONE","Checked: any outcome term must keep this: read the Question and the own ledger, never world_q. 04:656 says decision/ does not import state/; the code imports state.carriers (types) and C1 graded the row HELD.",None,False,[],[],"RETAIN",False,"C1 did not run a plant test.")

R(65,"HOLDS: formation clauses, operand machinery and standing-occasion supply work for 13 of the 18 verbs","HOLDS","chooser",["subsystem"],
 ["A5.G5","04 §C.3","NERS:N"],["N","S"],"RAN",
 ["o1.md B6,B7,B9,C6 (own-title decline: succeed formed 37-41/season only for title-holders; clause-4 belief test, own-state/duty decline, violence contexts, warrant sourcing; operand bags: transfer 30 attempted; occasion producers supply referents for 13 of 18: establish 100, convene 105-120, requisition 105-137, march 102-114)","o1.md C3 (aggregation 'first' declared, H-54; occasions ride out[0])","p1_A1.md P7 RUN 2 (tiny world, no scripting: comply, defy, construe all chosen in different seeds)"],
 ["o1.md:B6,B7,B9,C3,C6","p1_A1.md:P7"],["K1:conclusion 1 (formation HOLDS everywhere; the attempt is the break)"],"OPEN",None,"2; 04 §A.2 opening_set; §C.3","NONE","Checked: the supply of referents is there for the turnover verbs; the VALUE is not. Do not re-raise formation as the cause of 0 attempts.",None,False,[],[],"RETAIN",False,"fight forms 0 (no violence context) and arrest 0-1 (no warrant): formation correctly empty.",seeds="0-2",seasons=1)

R(66,"HOLDS: pack_scenes/release, the body-band budget, the player's sheet and effort/confidence settlement work","HOLDS","chooser",["subsystem"],
 ["04 §C.3","NERS:N"],["N"],"RAN",
 ["o1.md A14 (457/487/487 acts released at seeds 0-2)","o1.md A11 (effort/confidences/conclusions: call sites choose.py:1184-1186; reconstruct attempted 24 at seed 0)","o1.md D2,D4 (budget.py:54-55,70-78 bands_below shared with matter; sheet.development_space shares make_ranker, so a fix to the score fixes both)"],
 ["o1.md:A11,A14,D2,D4"],[],"OPEN",None,"2","NONE","Checked and sound: no edit.",None,False,[],[],"RETAIN",False,"",seeds="0-2",seasons=1)

R(67,"HOLDS: deciding_term / score_parts / heard report truthfully; the observer is not the defect","HOLDS","chooser",["subsystem"],
 ["04 §C.11","NERS:E"],["E"],"FULL",
 [f"{CH}:981-1025, :1204-1209 (deciding_term, Scene.decided)",f"{SP}:28,83-108 (reopened: ATTRIBUTED_TERMS; refuses a term with no owner)","o4.md X2 (heard reports DRAW when the draw took a non-best: the honest voice for half of all choices)","o1.md A15 (consumers: harness/chronicle.py, probes, tests test_voices, test_g1b_attribution; no game reader of Scene.decided)"],
 ["o1.md:A15","o4.md:X2"],["K2:KILLED the cut of score_parts (C2-05)"],"OPEN",None,"2; 04 §C.11","NONE","Checked: it reports 'draw' because 85% of tops are drawn (CHOOSER-006). A new term must name its owner in ATTRIBUTED_TERMS (line 28) or score_parts raises (lines 90-91): +1 line, ~+3 for the owner (the occasion id).",None,False,[],[],"RETAIN",False,"")

R(68,"HOLDS: the stance term is a true N-line: cutting it floods the realm with oblige (51-65%)","HOLDS","chooser",["subsystem"],
 ["A5.G6","NERS:N"],["N","R"],"RAN",
 ["p1_A5.md RUN L2 (stance_scale 0.8: oblige 236 of 459; 0.8 + need-first + aim 1: 275 of 426)","p1_A5.md NERS CUT TABLE ('stance term: every >= 4 top; variety: NO false N-line (tested)')","o1.md A2"],
 ["p1_A5.md:CUT TABLE","o1.md:A2"],["K1:not killed"],"OPEN",None,"2","NONE","Checked: do not cut or damp stance alone; retune only beside the outcome term (CHOOSER-004).",None,False,[],[],"RETAIN",False,"",seeds="0",seasons=1,control=True)

R(69,"HOLDS: grievance -> challenge is the one closed loop 'wronged -> acts against' at FIRES; _opening_set's 473 lines have no removable lines","HOLDS","chooser",["subsystem","cross"],
 ["A3.PC-3","NERS:N"],["N","E"],"RAN",
 [f"{APE}:92 area (challenge formed 28 att 9; accept formed 4 att 4; x_registers APERTURE 4 0 line)","o4.md D6 (person_q.grievance_against; options.py:698-703; a1_out_0: challenge 9, accept 4 resolved over 4 seasons)","p2_C2.md C2-14 (options.py:104 _opening_set 473 code lines, the clarity defect of largest span; relocation is not reduction; no cut proposed)"],
 ["o4.md:D6","p2_C2.md:C2-14","x_registers.md:APERTURE"],["K2:not in the killed or narrowed list"],"OPEN",None,"2","NONE","Checked: the loop works but its magnitude is hundredths of a 25-point scale against draw noise (o5 DEC-02). C2-14's size is a recorded clarity fact with no removable lines.",None,False,[],[],"RETAIN",False,"")


TITLES={
13:"Formation offers acts on the wrong referent class: declare, raze, pardon, give",
15:"march and declare are scored on no input the war supplies: all march targets tie at one score",
16:"aim, duty and goal_lean are shaped like pursuit, not the goal's object: aim_gain 1/10 moved 0 turnover acts",
20:"Remembered refusal (admission_weight) discounts the pursuit term only: stance-led and zero-cell acts escape it",
31:"The occasion stamp loses its name: Question.classes keeps (id, class), so formation and score cannot tell a stake",
34:"Migration formation is inverted: a fed outsider is offered migration INTO the famine, the starving cohort none",
47:"B98.07 ships the smallest passing stance_scale with no bound on a verb's share, so it can select the oblige flood",
50:"B43.04 (d) is a new branch beside goal_lean, not a value edit: goal_lean is need-gated, vacancies are classed referents",
51:"succeed has no response-side carrier: B43.04 omits it and (d)'s 'seat the holder fills' means held seats",
53:"B47.07 routes an edit only for governance and travel: eight other formed-never-attempted verbs get no carrier",
54:"B44.04 names 'world_q.hunger's Event, already deposited' as its reading: no such Event, and hunger() has no game caller",
55:"Four B98 occasion flips (B98.28, .50, .61, .14) gate on formed counts or a score-top share, not attempts",
56:"B98.01's rule needs an executed contested confer, confer is attempted 0, so it ships nothing unless B43.04 lifts it",
57:"ED-FA-0056 (i) had no carrier; B45.01 now re-reads declare/march/retain, which adds a reading and cannot move R-05.b",
61:"HOLDS: temperament x witnessed deed -> regard -> choice is one computed path that responds symmetrically to personality",
62:"HOLDS: hearsay -> question -> decision is the most exercised joint (1,509 of 1,610); need-first is not the lever",
69:"HOLDS: grievance -> challenge is the one closed loop 'wronged -> acts against'; _opening_set has no removable lines",
}
for r in rows:
    n=int(r["id"].split("-")[1])
    if n in TITLES: r["title"]=TITLES[n]

out="/tmp/claude-0/s/820534643000/scratchpad/digest/CHOOSER.jsonl"
with open(out,"w",encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows))
