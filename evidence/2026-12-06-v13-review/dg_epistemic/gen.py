import json
OUT="/tmp/claude-0/s/820534643000/scratchpad/digest/EPISTEMIC.jsonl"
rows=[]
def R(title,kind,sub,scale,premise,ners,grade,cites,seeds,seasons,control,sources,verified,status,owner,layer,fixform,fixtext,lines,grounded,carrier,deps,sal,nj,notes,nv=None,extra=None):
    o={"id":"EPISTEMIC-%03d"%(len(rows)+1),"cat":"EPISTEMIC","title":title[:120],"kind":kind,"subsystem":sub,"scale":scale,"premise":premise,"ners":ners,
       "evidence":{"grade":grade,"cites":cites,"seeds":seeds,"seasons":seasons,"control":control},
       "sources":sources,"verified_by":verified,"status":status,"owner":owner,"layer":layer,
       "fix":{"form":fixform,"text":fixtext[:400],"est_lines":lines,"grounded":grounded},
       "carrier":carrier,"dependencies":deps,"saliency":sal,"needs_jordan":nj,"notes":notes[:300]}
    if nv is None:
        nv = grade in("GREP","CLAIM")
    if nv: o["needs_verification"]=True
    if extra: o.update(extra)
    rows.append(o)

P44="workplans/valoria_master_workplan_v12_part44.md"
# 001
R("99.8% of hearsay has no named teller: the reach channel deposits told_by claims with an empty chain (9,088 of 9,108)","DEFECT","epistemics",["subsystem","cross"],["A2.S3","H-271","H-272","NERS:R"],["R","S"],"RAN",
 ["o4.md P2 (seed 1, 2 seasons: told_by chain lengths {0: 9,088, 1: 20} of 9,108; seed 0 PI-0: 17 named-teller claims across 86 ledgers vs median 114 told claims per person)",
  "engine/season/epistemic.py:595 (def _ch_reach, reopened: all-or-nothing by rung containment in one barrier, no hop, no decay with distance or time)",
  "v4.md O4 row 'Re-run: told_by chain lengths {0: 9088, 1: 20}'"],
 "0-1",2,False,["o4.md:P2","p1_A2.md:S3a (RUN FIRES)","v4.md:O4 9,088/9,108","o4.md:TOP 10 #3"],
 ["V4:CONFIRMED (count exact and reproduced; that nearly all of it is the reach channel, not document_key, is inferred, not isolated)"],"OPEN",
 "engine/season/epistemic.py","2; 04 §C.6 reach row (CONFORMS as written; silent on chain)","NEW",
 "_ch_reach deposits a teller drawn from persons co-located with the event who share the hearer's rung (chain=(teller,), the shape the told branch already writes), or a two-step reach across laps. Data cannot add a mouth.",40,False,[],[],"IMPROVE",False,
 "No plan carrier: workplans/valoria_master_workplan_v13.md:613 states 'A named teller on hearsay (H-271, H-272) has no carrier' (see PLAN-041). Ties to PLAN-054 (apparatus built on this 0.2%).")
# 002
R("A lie and a truthful tell log as the same Event kind news.told at the same band: the log cannot tell them apart","DEFECT","epistemics",["subsystem"],["A2.S3","H-198","H-357","NERS:E"],["E"],"RAN",
 ["p1_A2.md S3a RUN EXECUTES (tiny_world test_cr27: tell of (Hh, stores:grain)=8 and lie=12 both source told_by, chain (p_low,), confidence 80, SAME event kind news.told at Success; 49 tests pass)",
  "o4.md P3 (news.told 4 / news.untold 11 / tell.refused 50 seed 1; the lie's own Event kind is a one-row data edit)"],
 "0-1",2,True,["o4.md:P3","p1_A2.md:S3a"],[],"OPEN","engine/season/verb_table.yaml","2; data (lie row emits)","DATA",
 "Give the lie row its own emitted kind (one-row edit on the lie row's emits) if the log is to distinguish it; H-198 rule (ii) is separate.",1,False,[],[],"EDIT",False,
 "Evidence is the EXECUTES fixture; the FIRES run only counts news.told. Explain/chronicle cannot say a told claim was a lie.")
# 003
R("Retelling is dead in computed play: 0 two-hop chains in 9,108 told claims (H-272); the two-hop gate reads 0","UNREACHED","epistemics",["subsystem","cross"],["A2.S3","H-272","NERS:R","NERS:S"],["R","S"],"RAN",
 ["engine/season/hole_register.yaml:5479 (H-272, reopened: over 800 tell acts in 13 realm worlds, 114 one-hop claims and none at two hops; the chooser's pick passes on the news.told event claim, not the hearsay)",
  "o4.md P4 (p1_A2 S3: chain>=2: 0 of 9,108)",
  "workplans/valoria_master_workplan_v12_part44_cont2.md:305 (B98.89 SOURCE, reopened: its gate read {0, 0, 0} at B11's close; test_rumour.py::test_two_hop_chains_at_two_of_three_seeds red since)"],
 "0-12",4,False,["o4.md:P4","p1_A2.md:S3a","p3a3.md:F13 (H-272 iii-read)","k5.md:60 (no carrier)"],[],"OPEN",
 "engine/season/queries/person_q.py","2","DATA",
 "Flip said_slant unshared_first and telling_hearers seen_since_move (B98.89, conditional on its two-hop gate reading above 0); if the gate still reads 0, 08_FI_02's falsifier names the roll as the binding attrition and the fix is EPISTEMIC-001's mouth, not more slant.",0,False,
 ["B98.89 (workplans/valoria_master_workplan_v12_part44_cont2.md:304; conditional: gate read {0,0,0} at B11)"],["EPISTEMIC-001"],"IMPROVE",False,
 "H-272 measured by a 2026-11-07 premise-check run (13 worlds); not re-run here. said_of is at person_q.py:2124. B98.89 also drives CHOOSER-012's absent-hearer refusals.")
# 004
R("teller_weight (rank, regard, record, rival, tie terms) acts on 17-20 named-teller claims per 86 ledgers","UNREACHED","epistemics",["subsystem"],["A2.S3","K1-6","NERS:R"],["R"],"RAN",
 ["engine/season/queries/person_q.py:3214-3218 (teller_weight returns 1.0 on an empty chain, reopened)",
  "o4.md D2 (17 named-teller claims seed 0, 20 seed 1, in 86 ledgers; weigh_confidence True makes the fade half live; rank_gain 0.5, regard_gain 0.5, record_gain 0.5, told_weight 0.5, rival_gain 0 ship)"],
 "0-1",2,False,["o4.md:D2","p1_A2.md:S3a (teller_weight acts on 20 claims)","s5.md:F3"],[],"OPEN",
 "engine/season/queries/person_q.py","2; 04 §B.2 F8 carve-out (CONFORMS)","NONE",
 "Rides on EPISTEMIC-001 (a mouth on rumour makes the apparatus reach); no edit here. Plan-side growth of the apparatus is PLAN-054.",0,False,
 ["B98.47 (workplans/valoria_master_workplan_v12_part44_cont.md:249; tie_gain 0->0.5 adds a term)","B25.20 (workplans/valoria_master_workplan_v12_part30_cont.md:82)"],["EPISTEMIC-001"],"IMPROVE",False,
 "Fade half is live (weigh_confidence True). See PLAN-054 for the plan-side cull/HELD proposal (KS-C: premise upheld, details softened; KS-A: B25.20 -> UNANCHORED).")
# 005
R("The caught-liar route (contradicted_tellers) cannot fire for the 99.8% anonymous hearsay: it needs a named teller","UNREACHED","epistemics",["subsystem"],["A2.S3","H-271","NERS:R"],["R"],"GREP",
 ["engine/season/queries/world_q.py:6054 (reopened: told = [t for t in p.ledger if t.teller is not None and ...] so an anonymous reach claim has no teller to catch)",
  "o4.md D13 (17 / 20 named claims in 86 ledgers; H-271: no act checks a told claim, this is the incidental route)"],
 "0-1",2,False,["o4.md:D13","p1_A2.md:S3a (link 6)"],[],"OPEN","engine/season/queries/world_q.py","2; 04 §C.11 (no new deposit)","NONE",
 "Rides on EPISTEMIC-001; no edit here.",0,False,[],["EPISTEMIC-001"],"n/a",False,
 "FIRES figure is o4's named-claim count, not a count of caught liars (not measured). H-271 (hole_register.yaml:5466) also records that no act lets a hearer check a told claim.",nv=True)
# 006
R("No confidence is made or broken in computed play: shipped arm gives 0 broken confidences and 0 circle claims at seeds 0 and 1","UNREACHED","epistemics",["subsystem"],["H-494","H-204","R-04","NERS:R"],["R"],"FULL",
 ["workplans/valoria_master_workplan_v13_part4.md:63-72 (B44.01 table, reopened: shipped 0 broken / 0 circle claims at seeds 0 and 1; the cell alone 0/15 and 0/41; the cell + B98.89's arm 1/17, 3/41, 0/23)",
  "engine/season/loop/witness.py:181 (reopened: `if own is None and rate == 0: return None`; telling_privacy 0.0 ships at fixtures.py:1258)"],
 None,None,False,["o4.md:P8","v13_part4.md:B44.01"],[],"OPEN","engine/season/rosters.yaml","2; data (tables.alignment.choices in_confidence cells)","DATA",
 "B44.01 authors the in_confidence choices cells (two cells at -0.3, Jordan's content, D-19); its reading B44.R1 follows.",2,False,
 ["B44.01 (workplans/valoria_master_workplan_v13_part4.md:61)","B44.R1 (workplans/valoria_master_workplan_v13_part4.md:39)"],[],"IMPROVE",True,
 "Evidence is the plan's own reading table, opened, not re-run. B44.01 is CONTENT/STOPS IF (Jordan's values) and also acts only on the named-teller path (PLAN-054 notes B44.01 and B98.17 are the two items touching tell formation).")
# 007
R("The notice draw ships off: every co-located person perceives every deed perfectly, so covert acts depend only on presence","DEAD","epistemics",["subsystem"],["A2.S3","H-496","NERS:R"],["R"],"FULL",
 ["engine/season/data/fixtures.py:1666 (reopened: notice_arm=\"off\", the control, SHIPPED)","engine/season/epistemic.py:828-838 (reopened: NOTICE_ARMS roster; at on an admitted bystander of a deed draws whether he saw it)",
  "o8.md F-07 (notice_arm 'off', 5 reads)"],
 None,None,False,["o4.md:P9","o8.md:F-07"],[],"OPEN","engine/season/data/fixtures.py","2; data","DATA",
 "Flip notice_arm on if B11's gate reads (B98.18 conditional), and set the level (B98.19 owns notice_ob).",0,False,
 ["B98.18 (workplans/valoria_master_workplan_v12_part44.md:465; conditional)"],[],"IMPROVE",False,
 "No ablation was run for the notice draw: its effect when on is not measured here.")
# 008
R("Forgetting is never reached: ledger_cap 3200 evicts nothing in six seasons, and an eviction has no Event nobody can witness","UNREACHED","epistemics",["subsystem","engine"],["A2.S4","H-09","NERS:R"],["R"],"RAN",
 ["g2.md HORIZON (ship seed 0, 6 seasons: ledger max 341/646/987/1,318/2,151/2,758, 0 evictions; the first eviction is a projection for season 7, not measured)",
  "engine/season/data/fixtures.py:308 (reopened: ledger_cap=3200)","engine/season/loop/witness.py:799 (reopened: 'witness a forgetting' comment; `(Person, claim_ledger)`'s version of H-86)",
  "o4.md P10 (p1_A2 S4: ~320 claims per person after 2 seasons vs cap 3200)"],
 "0",6,True,["g2.md:M1,C6,HORIZON","o4.md:P10","p1_A2.md:S4a"],[],"OPEN","engine/season/state/ledgers.py","2; 04 §A.2 state/ledgers (eviction comparator)","NONE",
 "RETAIN (g2 C6): bounds memory once ledgers reach the cap; its value is Jordan's (H-09). Once it binds it is the only process that removes a deed from regard, unwitnessed and as a cliff.",0,False,[],[],"RETAIN",False,
 "One seed beyond season 3 (g2: machine load). Claim fade (present_confidence) is the other forgetting and holds (EPISTEMIC-028).")
# 009
R("The stance term's lead over pursuit GROWS with seasons (32x to 77x over six) as deed regard accumulates without fade","DEFECT","epistemics",["subsystem"],["A2.S4","H-192","H-255","NERS:S","NERS:R"],["S","R"],"RAN",
 ["g2.md HORIZON table (ship seed 0: |stance|/|pursuit| 2.89/0.089 (32x), 3.01/0.088, 3.27/0.066, 3.37/0.061, 3.66/0.050, 4.23/0.055 (77x); top candidate stance > pursuit 58% -> 93%; stance-led decisions 5% -> 43%)",
  "g2.md R-FADE (judged regard -0.84 at ticks 0, 4, 10, 20, 40 while the claim's confidence falls 100/80/50/0/0)"],
 "0",6,False,["g2.md:M5,HORIZON"],[],"OPEN","engine/season/queries/person_q.py","2","DATA",
 "Not repaired by data alone: B98.07 (part44.md:138) and B98.11 (part44.md:142) (stance_scale, stance_clamp) are carried; the ratio is Jordan's tuning, reported as a ratio. g2's cut control (stance weightless) floods oblige to 60%, so shrink only after a motive build (K1 order).",0,False,
 ["B98.07 (workplans/valoria_master_workplan_v12_part44.md:138)","B98.11 (workplans/valoria_master_workplan_v12_part44.md:142)"],["CHOOSER-004"],"IMPROVE",False,
 "ONE seed past season 3; extends CHOOSER-004 (two scales) and CHOOSER-038 (regard has no fade/copy rule) with the horizon trend.")
# 010
R("Feuds are authored at build, not formed in play: 87% of acts on a disliked subject are carried by build-time stance rows","DEFECT","epistemics",["subsystem","cross"],["A2.S4","H-337","H-340","R-04","NERS:R"],["R"],"RAN",
 ["g2.md M7 / HORIZON (seed 0, 6 seasons: 426 acts on a disliked subject, conspire 417, challenge 9; authored rows carry 372 (87%), deed regard 54 (13%); 8 distinct disliked subjects; mutual in-play negative pairs below -0.25: at most 2; forgive chosen 0, stance.moved 0)",
  "o4.md M1 (PI-1 (g): 0 of 86 persons' stance rows changed in two seasons; 85 rows at build, 85 after)",
  "g2.md HORIZON (p_npc_010 accepts the same challenge Record in all 6 seasons)"],
 "0-1",6,True,["g2.md:M7,C3","o4.md:M1,PI-1(g)","p1_A2.md:S4a (0 stance.* events)"],[],"OPEN","engine/season/queries/person_q.py","2; 04 §B.2 stance[]; K-49","DATA",
 "Let deeds count in stance steps (regard_unit: stance, B98.09) so the learned half can compete without writing rows; g2 RETAINS the authored rows (cutting them floods oblige).",0,False,
 ["B98.09 (workplans/valoria_master_workplan_v12_part44.md:338; conditional on median computed half >= 0.5)","B44.05 (motive build, per o4 M1; not reopened)"],["CHOOSER-037"],"IMPROVE",False,
 "Alliances do form (mutual positive above +0.25: 0 -> 14 pairs); reciprocity 34% vs chance 7%. Duel loops repeat unchanged (COMBAT-022/-023).")
# 011
R("heritage_regard is near-dead and saturating: nonzero on 2 of 365 known pairs (and then 10.0), 0 of 86 tops; HERITAGE_ENGAGES maps 2 of 5 heritages","DEFECT","epistemics",["subsystem"],["H-358","D-19","NERS:R"],["R","E"],"RAN",
 ["o4.md D3-c / PI-1 (a),(f) (seed 1: heritage marks seen altonian 63, northern_einhir 57, southern_einhir 46, schoenlander 22; HERITAGE_ENGAGES maps only southern_einhir and altonian; nonzero on 2 of 365 pairs, value 10.0; A5 heritage_gain=0 changes 0 of 86 tops at both seeds)",
  "g2.md C5/M4 (seed 0: 2 pairs, values 7.5 and 12.5, static across seasons)",
  "engine/season/queries/person_q.py:1125 (def heritage_regard) and :1155 (`concern = HERITAGE_ENGAGES.get(best)`, reopened)"],
 "0-1",2,True,["o4.md:D3-c","g2.md:C5,M4","o4.md:PI-1"],[],"OPEN","engine/season/queries/person_q.py","2; 04 §B.2 heritage? (PROPOSED, CR-30)","DATA",
 "Author the HERITAGE_ENGAGES rows for the three unmapped heritages (content is Jordan's, D-19), then read the 10.0 magnitude.",0,False,[],[],"IMPROVE",True,
 "g2 verdict is RETAIN (one term, one owner, nothing else reads believed descent); o4 verdict is DEFICIENT; not contradictory on facts. B38.85 caste_practice is a neighbour (caste on earnings/votes, not regard), not a carrier. 'heritage' is caste estimate, not inheritance.")
# 012
R("Scars saturate: 82 of 86 persons hold 5+ scars on some element after two seasons, uncapped (scar_season_cap None)","DEFECT","characters",["subsystem"],["CH-1","H-465","NERS:R"],["R","E"],"RAN",
 ["o4.md M3 / PI-1 (c) (seed 1, 2 seasons: persons by max scar {5+: 82}; per (person, element) 1:50, 2:59, 3:215, 4:93, >=5:655; 508 scar.taken; 0 scars at build)",
  "v4.md O4 row 3 (re-run reproduced 82/86, the histogram and 508)","engine/season/data/fixtures.py:1559 (reopened: scar_season_cap=None) and :989 (scar_weight_shift=0), :997 (confliction_weight=0)"],
 "1",2,False,["o4.md:M3","v4.md:O4","p1_A3.md:CH-1 (COMBAT-062)"],
 ["V4:PARTIAL (82/86 CONFIRMED; 'nothing reads the count' WRONG: conviction_after_crisis reads it, see EPISTEMIC-013)"],"OPEN",
 "engine/season/loop/resolve.py","2; 04 §B.2 scar[axis]; AX-3","DATA",
 "Set scar_season_cap (B10.06's dial) before any reader is armed; B98.08 holds it BLOCKED to an eight-season reading under the capped arms, but the uncapped shipped state is already saturated at two seasons (o4's argument, not adjudicated).",0,False,
 ["B98.08 (workplans/valoria_master_workplan_v12_part44.md:329; BLOCKED, A-114)"],[],"IMPROVE",False,
 "COMBAT-062 (near-uniform scar counts across persons, seed 0) is the neighbour; COMBAT-007 HOLDS the loop exists. Readers inert at shipped weights: crisis_weights (shift 0), confliction (0).")
# 013
R("The shipped crisis arm writes Person.conviction from the scar count with no Event: nobody can witness or explain a conviction change","DEFECT","characters",["subsystem"],["CH-1","H-472","NERS:R","NERS:E"],["R","E"],"FULL",
 ["engine/season/loop/resolve.py:1177 (reopened: `rule` (SHIPPED, the control) ... one write of `conviction`, NOTHING EMITTED (on the scar's precedent: an Event here, in the list WITNESS reads, would deposit claims about every observer))",
  "engine/season/queries/person_q.py:1488 (SCAR_CRISIS_AT = 3) and :1662 (conviction_after_crisis, reads p.scar >= 3 on held affiliations)","trace/verification.md FINDING B (the crisis has no Event at all) and #12",
  "engine/season/loop/resolve.py:1179-1182 (reopened: the `drawn` arm, B98's flip, writes conviction and emits a told conviction.moved Event)"],
 "1",2,False,["o4.md:M3","v4.md:O4 row 3 (correction)","trace/summary.md:§0 moral layer","trace/verification.md:FINDING B"],
 ["V4:PARTIAL (the count has one live reader on affiliation elements, so 'nothing reads it' was wrong; effect unwitnessable; how many convictions changed NOT measured)","TRACE-HAND:#12 agrees"],"OPEN",
 "engine/season/loop/resolve.py","2; 04 §C.2 gate","DATA",
 "Flip crisis_arm to drawn (B98.12): one conviction.moved Event per person in crisis, told through WITNESS's ordinary fan. The silent `rule` arm is the control by design (comment at resolve.py:1177).",0,False,
 ["B98.12 (workplans/valoria_master_workplan_v12_part44.md:377; row 13, TARGETED)"],[],"IMPROVE",False,
 "Deliberate control arm, not an oversight. o4's 'conviction-change kinds {}' is the absence of an Event, not of the change (V4). _drawn_crisis writes Person.scar under the Person.conviction matrix row (trace 2.3).")
# 014
R("scar.taken and scar.healed Events are log-only and read by nothing: 992 emitted in two seeds x two seasons, 0 witnessed","DEAD","epistemics",["subsystem"],["CH-1","NERS:R"],["R"],"RAN",
 ["trace/summary.md §0 and §2.1 (scar.taken run=992, scar.healed run=0: log_only_unread)","engine/season/loop/resolve.py:1139-1153 (reopened: the Event is appended to w.log and is NOT in the list resolve returns, so WITNESS fans it to nobody; test_g4_no_op_receipt.py::test_scar_taken_event_deposits_no_claim)",
  "trace/verification.md row 1 (hand pass: agrees)"],
 "0-1",2,True,["trace/summary.md:§0,§2.1","trace/verification.md:#1"],["TRACE-HAND:#1 agrees"],"OPEN","engine/season/loop/resolve.py","2; 04 §C.6","NONE",
 "Deliberate (the comment says an Event in WITNESS's list would deposit claims about every observer); no repair specified. Recorded so the zero reader is known: the moral layer is never witnessed.",0,False,[],[],"n/a",False,
 "Related: EPISTEMIC-013. person.individuated is the other log-only unread kind (EPISTEMIC-015).")
# 015
R("person.individuated is emitted after the last WITNESS and read by nothing: unwitnessed and unread","DEAD","settlements",["subsystem"],["04 PART E row 9"],None,"FULL",
 ["trace/summary.md §0 (log-only kinds) and §2.1 (log_only_unread)","trace/verification.md row 3 (hand pass: engine/season/loop/census.py:89-92 emits=person.individuated at CENSUS, after the last WITNESS, driver.py:400; grep finds no runtime reader; hole_register.yaml:4570 says it reaches no ledger)"],
 "0-1",2,False,["trace/summary.md:§0,§2.1","trace/verification.md:#3"],["TRACE-HAND:#3 agrees"],"OPEN","engine/season/loop/census.py","2","NONE",
 "Nobody individuated in 2 seasons x 2 seeds (run=0); the kind exists for the individuation-on-demand path (B42 item at v12_part42.md:266). No repair specified.",0,False,[],[],"n/a",False,
 "SETTLEMENTS lane owns census; recorded here because the asymmetry list is the epistemic trace. Emitted 0 in the probe run, so unwitnessed/unread is static, not observed.")
# 016
R("The standing gap has no production input: standing_of is condition_scale for everyone and standing.band_crossed never fires","DEFECT","epistemics",["subsystem","cross"],["R-07","H-222","A1-87","NERS:R"],["R","S"],"PARTIAL",
 ["trace/verification.md FINDING A (decision/options.py:1847-1866 standing_of = scale if paired == 0; paired from person_q.agreement over PERSON_PREDICATES {church_standing, grade, heritage, office, residence}; no production Claim site deposits one; run_probe.json holds 0 such claims; standing.band_crossed emitted 0 times)",
  "engine/season/decision/options.py:1847 (def standing_of, reopened)","trace/summary.md §0 first bullet and §2.2 (grade: read, harness-only writer)"],
 "0-1",2,False,["trace/summary.md:§0","trace/verification.md:FINDING A"],["TRACE-HAND:FINDING A (derived from code + run counts; not executed as a standing_of sweep)"],"OPEN",
 "engine/season/loop/witness.py","2; 04 §C.6 (AX-7: no unmediated world truth)","NEW",
 "A writer of person-predicate claims through the channels (B27.22's design; no code at B27.22).",None,False,
 ["B27.22 (workplans/valoria_master_workplan_v12_part31_cont.md:75; DESIGN-FIRST, writes one proposals file, no code)"],[],"IMPROVE",False,
 "The 'no production input' half is derived (static + 2-season probe); the sweep that would show standing_of constant was not run.")
# 017
R("126 of 241 rostered event kinds are deposited into ledgers but named by no runtime reader","DEAD","epistemics",["subsystem","engine"],["IO-PartB","NERS:E"],["E"],"RAN",
 ["trace/summary.md §2.1 field_written_never_read: 126 (governance/factions 56, social contest 6, epistemics 13, fieldwork 7, personal combat 10, mass battle 11, settlements/economy 23)",
  "trace/kinds.tsv column field_written_never_read (reopened: 126 event rows = Y, 20 claim-family rows)","trace/summary.md §3 (generic readers of every claim are not counted: 'nothing names it', not 'nothing could ever observe it')"],
 "0-1",2,False,["trace/summary.md:§0,§2.1","trace/kinds.tsv","io_sites.md:Part B (K2e subset, HYGIENE-059)"],[],"OPEN","engine/season/rosters.yaml","2","NONE",
 "Needs a reader check before any cut: verb rows emit by table (no code literal expected) and the generic LedgerReader reads every claim. Mostly refusal/failure outcomes.",0,False,[],[],"n/a",False,
 "Superset of HYGIENE-059's 35 table-emitted kinds. 168 kinds had 0 Events in the 2-seed x 2-season probe (never_in_run), by sampling not unreachability (summary §3).")
# 018
R("20 claim predicate families are deposited with no runtime reader, incl. sitting:* (sitting:shown 103 claims in the run)","DEAD","epistemics",["subsystem"],["IO-PartB","NERS:E"],["E"],"RAN",
 ["trace/summary.md §2.2 field_written_never_read: blows_landed, fell_to, field:captured, field:pursuit_loss, field:rallied, fight_rounds, marked, sitting:conceded, sitting:contumacy, sitting:heard, sitting:hinted, sitting:hypocrite, sitting:leans, sitting:overruled, sitting:partial, sitting:rattled, sitting:rigged, sitting:shown, sitting:temper, sitting:yielded (run claims: sitting:shown 103, hypocrite 8, conceded 6)",
  "trace/kinds.tsv (claim class, 20 rows field_written_never_read, reopened count)"],
 "0-1",2,False,["trace/summary.md:§2.2"],[],"OPEN","engine/season/epistemic.py","2","NONE",
 "No repair specified; sitting claims are the social-contest bench_read deposit (o8 S-05 notes bench_read -> sitting claims UNREACHED). A generic ledger reader still sees them.",0,False,[],[],"n/a",False,
 "Also epistemics field Said.confidence is written-never-read (trace 2.3, ambiguous sites: Y?). Subsystem split with SOCIAL/COMBAT: fight_rounds/blows_landed/marked are combat deposits.")
# 019
R("Told-of seat news makes every person offer duty to ~31 seats: hearsay's formation role is 2,348 of 2,364 lost oblige candidates (H-493)","DEFECT","epistemics",["subsystem","cross"],["H-493","H-203","A-32","NERS:R","NERS:E"],["R","E"],"RAN",
 ["o4.md D1 / PT-0 (seed 0, season 2: candidates lost when told claims are removed, by verb: oblige 2,348/2,364, revoke 135/153, issue 39/117, argue 13/2,005, tell 9/359, conspire 4/548; A1 hearsay ablation changes the formed set for 85/86 at both seeds)",
  "engine/season/hole_register.yaml:7234 (H-493, reopened: seed_seat_news gives each person at build the claims a witness of each held seat's opening would hold; a realm person names about 31 seats from season 1)",
  "engine/season/boot/realm.py:848 (def seed_seat_news, reopened)","engine/season/data/fixtures.py:1219 (seat_news=\"realm\")"],
 "0-1",2,True,["o4.md:D1,PT-0,TOP-10","p1_A2.md:S4a (33% of acts oblige)","g2.md:M5,M6 (oblige share)"],[],"OPEN",
 "engine/season/queries/world_q.py","2; 04 §A.2 decision/ may read Question[]","CLOSE",
 "Narrow at the consumer (which told-of seats a person offers a duty on: own faction, own rung, firsthand acquaintance with the holder): a relevance input at oblige formation or seats_named; or a ruling on A-32's reach.",None,False,[],[],"EDIT",False,
 "No plan carrier (grep workplans H-493: 0 files, reopened). Overlaps CHOOSER-008/-009 (oblige wins ties by ticket count / seat chosen by noise) and CHOOSER-011 (Office class floods formation).")
# 020
R("A found lead raises its question only in the window right after it lands and lapses unmarked (H-317: 2 of 20 seasons)","DEFECT","epistemics",["subsystem"],["H-317","A2.S2","NERS:R","NERS:S"],["R","S"],"GREP",
 ["engine/season/hole_register.yaml:6056 (H-317, reopened: investigator deliberated 5 times a season for 4 seasons and 0 times on the trail; with the real chooser the lead was taken in 2 of 20 seeded seasons; no Event marks the lapse)",
  "o4.md D9 (attention is recency, not salience; world_q.questions_for / attention_key)","p1_A2.md S2a (link 7, carried as the existing row, not re-run)"],
 None,None,False,["o4.md:D9","p1_A2.md:S2a"],[],"OPEN","engine/season/queries/world_q.py","2; 04 §A.2 decision/ may read Question[]","CLOSE",
 "H-317's own unblocks: a found lead stays an occasion until acted on or marked cold.",None,False,[],[],"EDIT",False,
 "No plan carrier (grep workplans H-317: 0 files). Not re-run by o4 or V4. D9's occasion half works (EPISTEMIC-025).",nv=True)
# 021
R("Overwhelming inquiry findings return exactly what Success returns: the top degree is dead for inquiry (identical finding_terms rows)","DEFECT","fieldwork",["subsystem"],["A2.S2","FI-03","NERS:E"],["E"],"RAN",
 ["engine/season/rosters.yaml:4442-4443 (reopened: Overwhelming and Success both [stratum, marks, who, condition, stores, held_by, content, holds]; note at :4426 'The better bands are identical: depth has no carrier')",
  "p1_A2.md S2a RUN (60 distinct act ids: Failure 16 none; Partial 12, Success 19, Overwhelming 13 hold an inferred record.forged claim at confidence 63; Success and Overwhelming ledger growth 9 entries each)"],
 "0",1,False,["p1_A2.md:S2a","o4.md:P5"],[],"OPEN","engine/season/rosters.yaml","2; data","DATA",
 "Give Overwhelming its own row in finding_terms (e.g. add the why term, or depth) or collapse the band.",1,False,[],[],"EDIT",False,
 "Known at the roster ('depth has no carrier', FI-01); no plan position carries a depth row (p1_A2 hole: H-326 depth/evidence tracks have no carrier).")
# 022
R("Persuasion is content-free: argue's topic is passed on and read by nobody, so a won argument moves ALL held pursuits toward the arguer","DEFECT","social",["subsystem"],["A2.S1","H-333","NERS:R"],["R","S"],"FULL",
 ["engine/season/loop/effects_information.py:876-878 (reopened: `topic` is passed on and read by nobody; which pursuits a topic bears on is B27.05's edit)",
  "v4.md O3 row 'topic passed to _argued is read by nobody' CONFIRMED","o4.md M2 (PI-1: argue 49 resolved, argument.won 19, pursuit.moved 12 in 2 seasons; one Success moves choice scores 0.02-0.04, 3 wins to flip a top, p1_A2 S1)"],
 "1",2,False,["o4.md:M2","v4.md:O3","p1_A2.md:S1 (one won argument moves scores 0.02-0.04)"],["V4:CONFIRMED (O3 row)"],"OPEN",
 "engine/season/queries/person_q.py","2","CLOSE",
 "argued_pursuits moves only the pursuits the topic bears on (the topic's alignment cells via data/verbs.py::align / choice_lean, ~10 lines at the one owner).",10,False,
 ["B27.05 (workplans/valoria_master_workplan_v12_part31.md:175; signature change, the topic stays unread)"],[],"IMPROVE",False,
 "Also a SOCIAL finding (o3 SC): written here by o4's owner entry; Fable should merge if SOCIAL carries the same row.")
# 023
R("Nothing deposits a belief about another's skill, arms or wounds: believed_capability, believed_kit and believed_body answer None for everyone","DEFECT","epistemics",["subsystem","cross"],["B04.22","B14.24","NERS:R"],["R","S"],"FULL",
 ["engine/season/queries/person_q.py:982-1003 (reopened: 'NOTHING DEPOSITS ONE TODAY (the told, seen and inferred channels carry no capability)' for capability:, kit:, body:)",
  "o4.md D5, D11, PI-0 (fit nonzero 0 of 86 tops; confer_fit_weight 0.0)"],
 "0",1,False,["o4.md:D5,D11,SUBSYSTEM I/O SUMMARY","o8.md (sigma.believed_chance over believed_capability)"],[],"OPEN","engine/season/loop/witness.py","2; 04 §C.6","NEW",
 "A capability depositor in WITNESS: a seen contest outcome deposits capability:<skill> through the channels (~25 lines). Without it fit_term and odds_weight have no input whatever their weights.",25,False,[],[],"IMPROVE",False,
 "Supply side of CHOOSER-018 (fit term dark) and CHOOSER-022 (believed odds on the pursuit slot only); no plan carrier found by o4.")
# 024 CONFLICT
R("How many known (holder, person) pairs exist at seed 1 after two seasons, and how many carry deed regard: 2,917 or 365?","CONFLICT","epistemics",["subsystem"],["A2.S4","H-192","NERS:S"],["S"],"RAN",
 ["p1_A2.md S4a RUN FIRES (seed 1, 2 seasons: pairs (holder, known person) with nonzero judged regard 7 -> 166 of 2,917; told 155; stored stance rows 39 -> 40)",
  "o4.md PI-1 (f) (seed 1, 2 seasons: regard addends over 365 (holder, known person) pairs: stored nonzero 30, judged 152, told 37, heritage 2) re-run reproduced by v4.md O4 row 1"],
 "1",2,False,["p1_A2.md:S4a","o4.md:PI-1(f)","v4.md:O4"],["V4:reproduced o4's 365-pair figures (30/152/37); p1_A2's 2,917 not re-run"],"OPEN",
 "engine/season/queries/person_q.py","2","NONE","",None,False,[],[],"n/a",False,
 "Denominators differ 8x and told 155 vs 37; the 25x/65x ratio is conditional on o4's pair set. The sources may define 'known' differently (unit not stated). Adjudication left to Fable.",
 extra={"conflicts":[{"source":"p1_A2.md:S4a","claim":"166 of 2,917 pairs carry judged regard, 155 told; stored stance rows 39 -> 40","evidence":"p1_A2.md S4 RUN FIRES (seed 1, 2 seasons, 86 persons)"},
                    {"source":"o4.md:PI-1(f)","claim":"152 of 365 pairs carry judged regard, 37 told, 30 stored; 85 stance rows at build and 85 after (0 of 86 persons changed)","evidence":"o4w/p_info2.py 1, reproduced by v4.md O4 row 1"}],"adjudicated":None})
# HOLDS
R("HOLDS: what a person knows decides what he can attempt and what he thinks about (formation and occasion); control arm reproduces exactly","HOLDS","epistemics",["subsystem","cross"],["A2.S3","K1-2","NERS:N"],["N","R"],"RAN",
 ["o4.md PI-0 (seed 0, n=86: control A0 0/0/0; A1 hearsay removed: formed set differs 85, first pick 27; A2 whole ledger removed: formed 86, pre-draw top 51, first pick 61)",
  "o4.md PI-1 (seed 1: A1 formed 85, first 33; A2 formed 86, first 64)","engine/season/decision/options.py:401-425 (formation readers, per o4 D1)"],
 "0-1",2,True,["o4.md:PI-0,PI-1,D1,D9,ANSWER","v4.md (A1-A6 tops not re-verified)"],["V4:figures reproduced by p_info2.py 1 except the A1-A6 ablation tops (not re-verified)"],"OPEN",None,None,"NONE","",None,False,[],[],"RETAIN",False,
 "Checked and sound: knowledge reaches decision through formation (known_persons, telling_hearers, ledger_names, conclusion_cites, said_set) and occasion (questions_for claim_landed). The narrower preference path is CHOOSER-037 / EPISTEMIC-009. Same joint as CHOOSER-062.")
R("HOLDS: witness producers work: the five-channel fan-out, seat-purview larder reads, and the told deposit at EXECUTES","HOLDS","epistemics",["subsystem"],["A2.S3","NERS:N"],["N","S"],"RAN",
 ["o4.md P1 (median 162 claims per person after one season; 21,216 claim.deposited in 2 seasons seed 0)","o4.md P6 (p1_A4 S1: the steward holds shortfall:grain 10 firsthand / told)","p1_A2.md S3a RUN EXECUTES (told claim holds chain (p_low,), confidence 80; test_cr27 49 tests pass)",
  "engine/season/epistemic.py:395-626 (channel predicates, per o4 P1; _ch_reach reopened at :595)"],
 "0-1",2,False,["o4.md:P1,P6,P3","p1_A2.md:S3a","p1_A4.md:S1"],[],"OPEN",None,None,"NONE","",None,False,[],[],"RETAIN",False,
 "Checked and sound at the producer: the defects are downstream (named source EPISTEMIC-001, retell -003). Layer: epistemic.py is the §A.2 channel predicates (CONVENTION, mapped at its docstring).")
R("HOLDS: a belief about a seat-holder (own legitimacy estimate) reaches an act: plot_targets -> conspire executes in play","HOLDS","epistemics",["subsystem","cross"],["A2.S4","R-04","NERS:R"],["R","N"],"RAN",
 ["o4.md D12 (a1_out_0 seed 0, 4 seasons: conspire 242 resolved, plot.refused 236; person_q.py:1194 legitimacy -> world_q.py:5801-5823 plot_targets)","o4.md D6 (grievance -> challenge: formed 28, attempted 9; the other closed loop, CHOOSER-069)",
  "engine/season/queries/person_q.py:1194 (def legitimacy, reopened)"],
 "0",4,False,["o4.md:D12,D6","c_feud.md:R2c (plot formed 0 on a seated A without a deed: planted case)"],[],"OPEN",None,None,"NONE","",None,False,[],[],"RETAIN",False,
 "Checked and sound as a route; the repeat of identical refused plots (36 of 87 refused tuples retried; conspire 67) is CHOOSER-020/-021, and conspire's outcomes land nowhere (o4: outside slice).")
R("HOLDS: claim fade is computed at read by one owner (present_confidence) and a deed's age weighs on claims; the claim half of forgetting executes","HOLDS","epistemics",["subsystem"],["A2.S4","D-48","NERS:S"],["S"],"RAN",
 ["g2.md R-FADE / M1 (present confidence 100/80/50/0 at age 0/4/10/20; linear, claim_decay_per_season 5; state/ledgers.py::present_confidence the one owner)","g2.md HORIZON (every claim below its deposit by season 6; none at half or zero: decay 5/season needs 10 seasons for half)"],
 "0",6,True,["g2.md:M1"],[],"OPEN",None,None,"NONE","",None,False,[],[],"RETAIN",False,
 "Checked and sound for claims; the regard reader does not call it (CHOOSER-038, EPISTEMIC-009). H-09 (cap) and claim_decay values are Jordan's.")
R("HOLDS: temperaments stay distinct across six seasons; accumulation of regard is monotone in deeds; no collapse of the act mix","HOLDS","epistemics",["subsystem"],["A2.S4","M6","NERS:R"],["R"],"RAN",
 ["g2.md M6 / HORIZON (seed 0 windows seasons 1-3 vs 4-6: distinct top verbs 12 -> 15; mean pairwise JSD 0.480 -> 0.493; Spearman(pursuit cosine, act-mix similarity) 0.44 -> 0.39; control s0 JSD 0.233 -> 0.328)","g2.md M4 (|judged+told| max 0.51 -> 1.80 monotone over 6 seasons)"],
 "0-1",6,True,["g2.md:M6,M4"],[],"OPEN",None,None,"NONE","",None,False,[],[],"RETAIN",False,
 "Checked and sound; NARROWED: half the divergence rides on the stance term (control halves JSD) and pursuit similarity is confounded with faction membership (not separated). Seeds 0-1 to 3 seasons, seed 0 to 6.")

T={6:"No confidence is made or broken in computed play: shipped arm shows 0 broken confidences and 0 circle claims",
7:"The notice draw ships off: every co-located person sees every deed perfectly, so covert acts depend only on presence",
8:"Forgetting is never reached: ledger_cap 3200 evicts nothing in six seasons, and an eviction has no witnessable Event",
9:"The stance term's lead over pursuit GROWS with seasons (32x to 77x over six) as deed regard accumulates without fade",
11:"heritage_regard is near-dead: nonzero on 2 of 365 known pairs (then 10.0), moves 0 of 86 tops; 2 of 5 heritages mapped",
13:"The shipped crisis arm writes Person.conviction from the scar count with no Event: no conviction change can be witnessed",
14:"scar.taken and scar.healed Events are log-only and read by nothing: 992 emitted (2 seeds x 2 seasons), 0 witnessed",
16:"The standing gap has no production input: standing_of is a constant and standing.band_crossed never fires",
19:"Told-of seat news makes everyone offer duty to ~31 seats: hearsay supplies 2,348 of 2,364 oblige candidates (H-493)",
21:"Overwhelming inquiry findings return exactly what Success returns: the top degree is dead (same finding_terms)",
22:"Persuasion is content-free: argue's topic is read by nobody, so a won argument moves ALL held pursuits toward the arguer",
23:"Nothing deposits a belief about another's skill, arms or wounds: believed_capability, kit and body are None for all",
25:"HOLDS: what a person knows decides what he can attempt and think about (formation, occasion); the control arm reproduces",
28:"HOLDS: claim fade is computed at read by one owner (present_confidence); the claim half of forgetting executes",
29:"HOLDS: temperaments stay distinct across six seasons; regard accumulation is monotone; the act mix does not collapse"}
for i,r in enumerate(rows,1):
    if i in T: r["title"]=T[i]
    assert len(r["title"])<=120,(i,len(r["title"]))

with open(OUT,"w") as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows))
