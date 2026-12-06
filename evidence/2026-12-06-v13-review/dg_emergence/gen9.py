from lib import *
CM="engine/season/decision/choose.py"
V13="workplans/valoria_master_workplan_v13.md"
# ---------------- H. emergence grading per slice (s6 section 4) ----------------
def grade(title,sub,part1,plan,dark,chain,deps,vbx,notes=None,carrier=None):
    row(title,"GAP",sub,["cross"],["NERS:R","K1-6","strife"],["R"],"PARTIAL",
     ["s6.md 4 EMERGENT NARRATIVE per slice ("+part1+")","ks_c.md 5 'Emergence' (every lift waits on B43.04(d)/B44.05; B38.08-.13 petition dynamics + chain gate p40:478-479, B98.06 gate 4, B39.15 depth>=3 instrument UNDER-claimed; MO lit by build-time musters possibly OVER-claimed, unverified)"],
     ["s6.md:4","ks_c.md:5","p1_A5.md:G10"],CM,"2","NONE","Plan adds (gate-observed only): "+plan+" Stays dark: "+dark,
     deps,"n/a",carrier=carrier or [],vb=vbx,notes=notes or ("Reachable chain length: "+chain),seeds="0",seasons=4)
grade("Emergence grade, governance: reachable chain 2-3 links (death -> vacancy -> claim only via confer/B98.77); nothing observes 4+","governance",
 "decree 2-3 links, petition churn 1-2, plots 2-3 no payoff, 0 turnover","DN lit by B37.10's sweep; RF/RU and IN/RG via confer/establish IF B43.04's edit lifts them; L9 vacancy loop IF B98.77's C7 passes.",
 "IN via succeed (heir's claim), CL, plot payoff, BR via revoke (H-207 A), arrest CA/PU.","death -> vacancy (2) -> +claim (3).",
 ["GOVERN-044","PLAN-043","PLAN-051","CHOOSER-051","GOVERN-007"],["KS-C:SHARPENED"],carrier=["B37.10","B43.04","B98.77"])
grade("Emergence grade, war: chain 0 -> 0-1 (build-time musters); every field code stays dark unless march is chosen","massbattle",
 "march formed 11 att 0; fields 0; MO dark (army verbs withheld)","MO via B22.33 reading army.recruited/formed/assigned; march occasions B98.61/B23.12 (rule counts march FORMED, not attempted).",
 "WN/WA/WR/OW/FR/OP/SZ (field codes); 37/38 targets walled + terrain.py:190; 8v8 cap read not edited.","0 -> 0-1; a fought field is guaranteed by no gate.",
 ["WAR-029","WAR-006","PLAN-046","PLAN-052","GOVERN-044"],["KS-C:MO possibly over-claimed (build-time musters counted as moves unverified)"],carrier=["B22.33","B98.61","B23.12"])
grade("Emergence grade, violence/duel: chain stays 4-5 links but shorter and cleaner once the same challenge stops replaying","combat",
 "feud challenge -> accept -> yield -> wound, re-accepted (best story, consequence-free)","B28.07 stops the re-accept; KL/VI via B37.13 + B98.50 (rule counts fight FORMED under enmity, not fought).",
 "regard/dispute consequence of a duel; yield told to bystanders.","4-5 links, one 'same challenge twice' link removed.",
 ["COMBAT-022","COMBAT-023","COMBAT-027","PLAN-052","COMBAT-010"],["KS-C:CONFIRMED"],carrier=["B28.07","B37.13","B98.50"])
grade("Emergence grade, social/epistemics: +1 link on argue (both sides move); inquiry can end in 4 of 20 scenario runs; hearsay stays anonymous","epistemics",
 "persuasion 2 links, inquiry 2-3, anonymous news 1","B27.07: a lost argument moves the arguer; B44.02: the inquiry scenario can end (4/20).",
 "named teller/retell; argue 79% refused (carried only conditionally by B22.09/B98.89); use of a finding (H-317).","+1 on argue; realm inquiry ending not gated in the realm.",
 ["EPISTEMIC-001","EPISTEMIC-003","SOCIAL-017","SOCIAL-026","PLAN-044"],["KS-C:argue-refusal half OVERTURNED (B22.09/B98.89 carry it)"],carrier=["B27.07","B44.02","B22.09","B98.89"])
grade("Emergence grade, settlements: famine 5-6 links micro world only at 4 seasons; the realm turns physical at s5 with no plan flip","settlements",
 "famine chain 5-6 links micro only; realm grain +42%, 0 short (3 seasons)","B98.29 spell, B98.33 spoil + labour, B98.31 per-head loss (gate reads grain falls, not deaths/flight).",
 "winter (B98.30 BLOCKED, Jordan's values); flight FA/RT if B44.05 STOPS on supply; upkeep choice.","famine death arrives at s6-s8 in the realm (G10), unanswered.",
 ["ECONOMY-001","ECONOMY-002","ECONOMY-006","ECONOMY-007","CHOOSER-034"],["G10:SUPERSEDES the 3-4 season reading (famine fires at s5-s8)"],carrier=["B98.29","B98.31","B98.33","B44.05"],
 notes="Superseded in part: s6 assumed 'possibly famine in realm via spoil/labour'; G10 shows famine deaths at s6-s8 at shipped values (3 seeds). B98.25/.27/.29/.31 two-season rules read nothing (ECONOMY-006..009).")
grade("Emergence grade, whole game: modal chain 1, 0.4% at depth 6+, 1 of 40 strife codes; no plan gate measures chain length","plan",
 "modal chain 1; 0.4% at depth 6+ (refusal runs); 1 of 40 strife codes","DN, MO observed; RF/RU/IN(confer)/RG conditional on B43.04; FA/RT conditional on B44.05 supply; B36 chronicle --chains --min-depth 2, B98.77/B38.71 C7 are readings.",
 "SH (no shock Event), CH (arrest formed 2 att 0), IN(succeed), CL, CA/PU, all field codes unless march is chosen.","modal 1 (reading only).",
 ["GOVERN-044","PLAN-061","PLAN-052","GOVERN-029"],["KS-C:SOFTENED (some gates read chains, conditional on flips)"],carrier=["B36.06","B98.77","B38.71"])
# ---------------- I. NERS verdict per slice ----------------
def ners(title,sub,cites,sources,deps,fixtext,notes,vb=None,seeds="0-1",seasons=4):
    row(title,"HOLDS",sub,["cross"],["NERS:N","NERS:R","NERS:S","NERS:E"],["N","R","S","E"],"RAN" if seasons else "PARTIAL",cites,sources,None,None,"NONE",
        fixtext,deps,"RETAIN",vb=vb or [],seeds=seeds,seasons=seasons,notes=notes)
ners("NERS A1 governance: true N-lines succeed/successions, confer/establish/revoke, comply/defy, strife instrument; false: goal terms, dark knobs","governance",
 ["p1_A1.md NERS CUT TABLE (aim_gain 1.0 changed 0 of 457 acts, duty_weight 1; fit/risk/aim ship 0.0 = false N-lines; tension deck TDIFF 1/972, 0/995; succeed NOT false (no other verb fills the throne, test_in61_succession.py:137); confer/establish/revoke N holds on possibility, E fails on weight (0 executions in 4 seasons x 2 seeds); comply/evade NOT false)"],
 ["p1_A1.md:NERS CUT TABLE","k1.md:KILLED"],["CHOOSER-017","GOVERN-036","GOVERN-035","GOVERN-039","GOVERN-063"],
 "Do not cull on A1's table: K1 KILLED the dark-term and tension-deck culls (B98.28 flips the deck; B98.01/.14 own the dark knobs). [NULL: scope] construe reader, conspire consumers, governance_spine second owner were not examined.",
 "false N-lines resolve only through the response-side term; 'cut' is the wrong rung while the term is undecided.",vb=["K1:KILLED dark-term and tension-deck culls"])
ners("NERS A2 social/fieldwork/memory: argue->pursuit.moved and the trail->ledger path are N; fieldwork indirection and teller weighting are the cull candidates","epistemics",
 ["p1_A2.md NERS cut table (fieldwork module+wrapper+find_trail: NO false for behaviour but a Layer-1 row, needs an amendment; Overwhelming band NOT false, edit; tell/lie + teller weighting PARTLY false (0.2% of hearsay, only route to 'who said so'); pursuit.moved on argue NOT false; sigma term collapse: cannot be called, no per-term ablation)"],
 ["p1_A2.md:NERS cut table","k1.md:KILLED/NARROWED","ks_c.md:S2"],["SOCIAL-028","SOCIAL-032","EPISTEMIC-004","PLAN-054","PLAN-064"],
 "Fieldwork cull premise ('one caller') dies at B35.17 (second tenant on the seam); Overwhelming==Success is deliberate (rosters.yaml:4425, H-326): not a one-row edit.",
 "A2's strongest claim: temperament x witnessed deed -> regard -> choice responds symmetrically (30/30).",vb=["K1:KILLED Overwhelming one-row edit; NARROWED fieldwork cull (Layer-1)"],seasons=2)
ners("NERS A3 combat/MB/characters/threadwork/dice: duel yield chain, dice substrate, threadwork oracle are N; Ob-shift display fns and conviction oracle cull","combat",
 ["p1_A3.md NERS CUT TABLE (conviction.py YES-PROVIDED by live _scar_witnesses; Ob-shift eff_ob/effective_ob/sigma_space_ob_shift/eff_sigma/p_success PROVIDED by band_odds/net_boost; forest/NARROW_PASS PARTLY; 201 unreached defs NO as design, FREE as game today; duel yield/mortal/capability-growth NO (turned 200/200 lethal into 10%); 3,960 sampled fights NO as premise; threadwork sim NO)"],
 ["p1_A3.md:NERS CUT TABLE","k1.md:NARROWED","k2.md"],["COMBAT-002","COMBAT-060","COMBAT-059","COMBAT-007","COMBAT-063"],
 "K1 NARROWED: Ob-shift cull ~40 lines + 2 CI tests + goldens (no game value); conviction.py cull is FALSE (knots.py:352 late import is a silent no-op) and B25.01 makes the import load-bearing (COMBAT-059).",
 "Personal combat is the slice's best-earned code; the premise (levy -> battle -> strategic loss) is valuable and its links exist.",vb=["K1:NARROWED"])
ners("NERS A4 settlements: larder/subsist/produce is the one chain that FIRES (N); season_terms and migrate are false N-lines as shipped; fortification graded value dies at terrain","settlements",
 ["p1_A4.md NERS CUT TABLE (larder.py/subsist.py N HOLDS from every direction; produce weather band factors N HOLDS (H-549); season_terms FALSE as shipped (all 1.0); migrate FALSE for current play; exposure/road_hazard FALSE today; provision.py 'FALSE N-line at shipped' (A5 X1 and V2: WRONG for the realm, field_provisioning ON via REALM_SWEEP fixtures.py:2094); fortification partial false on the graded value; settlement_layer row stale)"],
 ["p1_A4.md:NERS CUT TABLE","p1_A5.md:X1","k1.md:KILLED","ks_c.md:A4"],["ECONOMY-059","ECONOMY-060","ECONOMY-015","ECONOMY-055","WAR-015","ECONOMY-056"],
 "A4's cut-table row for provision.py is WRONG at the realm; K1 KILLED the migrate+housing cull ('move is the only person-scale relocation'); keep the clock, decide the season values (Jordan's).",
 "Winter == summer over 200 seeds x 4 seasons; the only settlement narrative that fires is the weather-draw famine (1/12 vs 0/12).",vb=["K1:KILLED migrate+housing cull; A5:X1 corrects provision.py row"],seasons=3)
ners("NERS A5 whole game: true N-lines stance term, witness fan-out, duel chain, larder, clock, typed seams; E fails as a ratio (70 verb rows, 25 built out)","plan",
 ["p1_A5.md NERS CUT TABLE (stance term NO false: cut it and realm -> 51-65% oblige; witness fan-out NO (94% of occasions); duel chain NO; larder NO; 18 formed-never-attempted verbs NO false (unvalued, not provided); provision.py in realm NOT false (EDIT); aim/fit/risk and deck YES false unless the outcome term lands; season_terms YES as shipped)","p1_A5.md CROSS-SCALE NERS E (ratio: oblige + covenant + create_record + petition + utter = 828 of 1,573 executions (53%) leave nothing a later act reads; decision/ 4,277 lines yield a draw in 85%)"],
 ["p1_A5.md:NERS CUT TABLE","p1_A5.md:CROSS-SCALE NERS","k1.md"],["CHOOSER-068","CHOOSER-017","GOVERN-036","CHOOSER-004","PLAN-063"],
 "Nothing suggests cutting the substrate (seams, ledgers, dice) that the low E is not caused by; N in all six directions narrowed, not passing (response-side break; downward writes missing).",
 "E scored last as a ratio vs N and R: high overhead against what N and R found.",vb=["K1:SURVIVES (dark-term cull KILLED)"])
ners("NERS g1 justice/custody: no cull earns its lines; EXECUTES holds, FIRES zero detain/ban/arrest/pardon/forgive; ransom, exchange, amnesty asserted","social",
 ["g1.md RECEIPT (HOLDS at EXECUTES: arrest->detain, capture, pardon, forgive, open_case->determine, verdict disposals; FIRES zero in both seeds; the only case is the King's self-case H-277; confession changes no verdict 18/12 x 3; cheapest forms: pardon referent_class Detainee (falsifier run), forgive needs a valuing term)"],
 ["g1.md:NERS CUT TABLE","g1.md:RECEIPT"],["SOCIAL-035","SOCIAL-037","SOCIAL-041","SOCIAL-042","SOCIAL-044","SOCIAL-064"],
 "Supply through the K1 #1 funnel (B47.07/B43.04/B44.05); DELIBERATE: arrest at a distance (D-25 A), no-term custody.",
 "The layer throws no hook unplayed (R no-player half).",seeds="1",seasons=2)
ners("NERS g2 memory and relationships: stance rows, heritage, cap and refusal memory are N; regard never fades (M1 FAILS) and feuds are authored","epistemics",
 ["g2.md RECEIPT 9 (tags: EDIT reuse _split_deeds -> LedgerReader._support (ED-IN-0322); EDIT data regard_sign cells; IMPROVE exit for deed grudges H-340/B28.05; RETAIN stance rows, heritage, cap, refusal memory, pursuits; no Layer-1 amendment, no new term)","g2.md RECEIPT 2/8 (a deed never weakens and same-origin copies add 1.49x by s3; ledger cap 3200 binds s7 and purges 7,564 claims; feuds 87% of hostile acts authored; three duel loops repeat unchanged 6-8 seasons; forgive 0)"],
 ["g2.md:NERS CUT TABLE","g2.md:RECEIPT"],["EPISTEMIC-008","EPISTEMIC-009","EPISTEMIC-010","EPISTEMIC-029","CHOOSER-038"],
 "NERS g2 is the memory evidence behind the 'no escalation' result: nothing softens, so duel loops cannot settle.",
 "Not examined: rm0 arm, seed 1/control past 3 seasons, faction-scale regard.",seeds="0-1",seasons=8)
ners("NERS g3 world generation and standing structures: creed loyalty row, readers, institutions-as-seats, case runner N; cards/prologue plan-only","governance",
 ["g3.md RECEIPT (HOLDS: creed binds (FIRES, controlled); readers observe and never drive; FAILS/INERT: tension and famine cards (nobody acts), start-state variety, institutions' processes, era/regime/strife constants, past-by-proxy; tags RETAIN creed row, readers, institutions-as-seats, case runner; EDIT plan (one draw owner), confliction scope, feldmark value/word; IMPROVE sitting context ~15-30 lines in sigma.py, world cards (gate on the response side), prologue)"],
 ["g3.md:NERS CUT TABLE","g3.md:RECEIPT"],["GOVERN-038","GOVERN-058","SOCIAL-009","PLAN-101","GOVERN-065","ECONOMY-051"],
 "World cards add a second start-state draw owner beside the tension deck (PROC_D (e) already answers it); B39.12's null control (c) is not a null (161 vs 1).",
 "No Layer-1 amendment needed for any.",seeds="0-1",seasons=2)
ners("NERS g4 economy above the larder: exchange laterally N and load-bearing on survival, requisition the only treasury refill; no CULL recommended","settlements",
 ["g4.md RECEIPT 11 (N-1 exchange holds laterally and is load-bearing on survival (R7); N-3 requisition is the only treasury refill; N-4 the larder walk is a one-shot buffer and SILENCE BEATS DECISION; no CULL recommended)","g4.md RECEIPT 2 (treasuries drained to 0 by s3; 12/40 cohorts dead by s6 beside 4.4x grain/4.8x salt; lateral proxy -> 0 deaths)"],
 ["g4.md:NERS CUT TABLE","g4.md:RECEIPT"],["ECONOMY-001","ECONOMY-061","ECONOMY-065","ECONOMY-035","ECONOMY-038"],
 "13 dials ship at control (famine_loss, regrow, age, illness, wear_draw, lattice...); all declared, values Jordan's. A labelled lateral-flow proxy (G4 R7) is the ceiling for what a relief verb can do.",
 "G4's headline (new, FIRES, no player) was the first horizon finding; G10 extends it to 3 seeds and s8.",seeds="0",seasons=8)
ners("NERS g5 strife ladder: no mechanism cut is free (instrument, war_fields, conspire, evade/defy N); two false N-lines (raze-a-person, duplicated seize conjunct)","governance",
 ["g5.md NERS CUT TABLE (M1 strife instrument NO; M2 war_fields NARROWED; M3 seize purview conjunct a SECOND OWNER of the occupation test; M4 raze-a-person FALSE for the person half (91-98 cands/season, 0 successes); M5 siege/surrender NO; M6 stance for thing-subjects: the missing operand IS the break; M7 conspire NO but a plot has no terminal; M10 evade/defy NO)","g5.md RECEIPT 1-3 (every rung verb EXECUTES; nothing above petition is CHOSEN in 7 one-season planted arms; with a hated holder 10 marches, 8 rising wins in 2 seasons: PROXY)"],
 ["g5.md:NERS CUT TABLE","g5.md:RECEIPT"],["GOVERN-044","GOVERN-045","GOVERN-046","GOVERN-047","GOVERN-048","GOVERN-050","GOVERN-051","WAR-067"],
 "B38.06's holder term is necessary, not sufficient (B38.07's grievance must ship too); plot-as-violence-context is the one Jordan item (ED-IN-0337).",
 "Escalation rungs are built and execute; the motive (Rung-subject stance 0, H-195) is the break.",seeds="0-1",seasons=4)
ners("NERS g6 threadwork/characters/dice: premise N (ruled ED-WR-0010), the Thread holds only to 'some can read it'; CULL conviction.py after knots edit, Ob-shift fns","characters",
 ["g6.md RECEIPT 6 (threadwork premise N HOLDS (ruled ED-WR-0010; miraculous_event has no code; conviction is the rail, not the layer); CULL conviction.py after deleting knots.py's lateral writes, knots COHERENCE_BAND_STRAIN_PACING, rendering.py, Ob-shift fns)","g6.md RECEIPT 5 (B35 FAILS P-01/P-11/P-14 and P-15 clause 3; P-10/P-15(1) fail at ship; one needs_jordan: the form of Temporal Disjunction)"],
 ["g6.md:NERS CUT TABLE","g6.md:RECEIPT"],["COMBAT-042","COMBAT-043","COMBAT-044","COMBAT-048","COMBAT-049","COMBAT-050","COMBAT-057","COMBAT-060"],
 "Disagrees with K1 on conviction.py: K1 ruled the cull FALSE as filed (late import); g6 conditions it on the knots edit and B25.01 re-aim: COMBAT-059 holds the CONFLICT.",
 "Sensitive persons are offered thread_read 4/4, chosen 0 (no score term reads their creed).",seeds="0-1",seasons=1)
ners("NERS g7 mass battle: CARRY the army-command stack (ruled ED-IN-0306) behind two gates; EDIT walls, provisioning units, casualty write-back","massbattle",
 ["g7.md NERS verdict (CARRY, with two named gates and one condition: gate 1 the response side (un-withheld the verbs FORM for 6-13 persons, chosen once), gate 2 calibration (cavalry routs heavy infantry 14/1/3 at ~0% loss, combined arms buys nothing); cull licensed only for feint (if premise dropped) and role shapes)","g7.md RECEIPT 10 (CARRY the army-command stack; EDIT walls floor, provisioning units, casualty write-back, role shapes; IMPROVE forest and feint by reuse; RETAIN validators and commander record)"],
 ["g7.md:NERS verdict","g7.md:RECEIPT"],["WAR-028","WAR-029","WAR-034","WAR-035","WAR-037","WAR-039","WAR-041","WAR-045"],
 "Limits to state: a bigger levy fields a bigger army only below 8 weights; a fortified defender is not harder to beat under 1/3; a battle moves stance rows and arrivals, not weight or title; siege withheld.",
 "Plan chose RETAIN+build (B20/B22/B30/B31); the CARRY gates are not in the plan.",seeds="0-1",seasons=1)
ners("NERS g8 religion and endings: Church faction, CI/Turmoil clocks, excommunication, scars+crisis, endings Query are N on paper; none moves an act at shipped values","governance",
 ["g8.md RECEIPT 2/6/7 (the B21d gain and all four CI switches held from season 1 change 0 acts (ci4_diff); endings Query runs every season, 0 reached, no halt (deliberate); CI flat 28-31, Turmoil 0 over 2-4 seasons)","g8.md NERS CUT TABLE (#2 B21d ci_pursuit_gain N HOLDS on paper only: gain ~0.9 vs the stance term 8.0 that decides; #3 theocratic occasion: head has no remit:dispatch so declare forms 0; #9 conviction.py: k1 ruled the cull FALSE)"],
 ["g8.md:NERS CUT TABLE","g8.md:RECEIPT"],["GOVERN-024","GOVERN-025","GOVERN-026","GOVERN-027","GOVERN-059","SEAMS-030","ECONOMY-057"],
 "Faith 'gives an arc' only on paper: the escalators are off and starved; seven band switches ship harmless (x2) and wait on the outcome term.",
 "SEASONS_PER_YEAR cull is free only with the exporter edit; keep systems/overview/ (ED-IN-0284).",seeds="0-1",seasons=4)
ners("NERS g9 no-GM director layer: a director/pacing layer is a false N-line; the stakes term and the L5 escalators are the surviving N-lines","plan",
 ["g9.md NERS CUT TABLE C1-C11 (C1-C4 delete scene_slate/game_director/scene_timer/audit/scenario_authoring contract rows: FALSE N-LINES (no code); C5 do not build a director: false N-line (AX-1, T-c); C6 cut the office bonus: FALSE N-line (04 §A.3 row 15), live and spendable; C7 cut the scene budget: N HOLDS; C8 cut the standing-occasion stamp: N HOLDS NARROWED; C9 add a stakes term: NOT a false N-line; C10 keep L5 escalators off: N HOLDS; C11 cut story instruments: N HOLDS for verification)"],
 ["g9.md:NERS CUT TABLE","g9.md:SALIENCY TAGS"],["HYGIENE-019","CHOOSER-042","GOVERN-057","GOVERN-025","CHOOSER-001"],
 "G9's C9 (a stakes term is not a false N-line) is the same term as A5 LP-A, o1 X1, c_succ BS-1, c_war BS-4, c_famine BS-3, c_justice BS-2: one owner, six chains.",
 "The G9 self-audit names its hostile-tier ladder and 'chosen share = candidate share' null as the likeliest attack.",vb=["G9:self-audit [SELF-AUTHORED]"],seeds="0",seasons=4)
