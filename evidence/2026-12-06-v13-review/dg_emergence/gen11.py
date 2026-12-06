from lib import *
CH="engine/season/decision/choose.py"
# appended after the other sections so earlier row numbers stay stable
row("Horizon-stable Part 1 verdicts (6 of 12): petition strands, no war/rising/succession, vacancies unfilled, modal chain 1, hash, strife rungs",
 "HOLDS","plan",["cross"],["HZ-3","K1-6","K1-1"],["R","S"],"RAN",
 ["g10.md HZ-3 STABLE rows #1 (main petition strand 880/942/885 moves, PT->PT 388 vs 387.14 control, concluded 0 of 2-3, study links 0 of 16), #2 (OP/WN/WA/WR/IN/SZ/RG/MO 0 at s10 every seed; march attempted 0), #3 (two natural vacancies 0 refills; spine contests 2 of 19), #6 (mode 1 at 79-84% of acts; consequence chains max 3-4), #11 (hash), #12 (strife OBSERVED 2-3)"],
 ["g10.md:HZ-3"],None,None,"NONE",
 "Do not re-raise these as 4-season artifacts: they hold at 10 seasons on 3 seeds. They are structural (no outcome term; occasion dials 0), not accumulation effects.",
 ["GOVERN-013","GOVERN-044","GOVERN-016","CHOOSER-001","PLAN-061"],"RETAIN",seeds="0-2",seasons=10,control=True,
 notes="Row #12's 'stable in substance' includes KL (the duel) as the only escalation signature; #6 holds for consequence chains (all-acts max depth rises 4 -> 17/20/30 via refusal runs).")
row("Horizon: A5's 'oblige is 24% of executions' is a year-one transient: 34-36% of s1 folds, 4-8% by s6-s10; conspire tops the mix from s4-s5",
 "STALE","chooser",["cross"],["HZ-3","K1-2","G9-P3"],["S","R"],"RAN",
 ["g10.md HZ-3 #9 (oblige top verb s1-s3, 34-36% of season 1's folds; 4-8% by s6-s10, seed 0 s6 15 of 382 folds; conspire tops from s4/s5; first-season duties mature unpaid together at s5, H-159)","g10.md 10-SEASON TABLES (top fold verb s1 -> s10: oblige .36 -> conspire .33 / .34 -> .21 / .34 -> .20; soak grade_mix PASS drift .116-.124, top share .20-.29, 25-30 distinct verbs)"],
 ["g10.md:HZ-3 9","p1_A5.md:G6"],CH,"2; 04 §A.2 decision/","NONE",
 "Quote with horizon. B98.07's 'oblige flood' risk (stance_scale 0.8 hands the realm to oblige 51-65%) is a first-season measure; duties lapse unpaid so the share decays by itself.",
 ["CHOOSER-009","CHOOSER-047","PLAN-033","ECONOMY-045"],"n/a",status="NARROWED",vb=["G10:CHANGES (act mix drifts oblige -> conspire in year two, then holds)"],seeds="0-2",seasons=10,
 notes="The mix settles (soak grade_mix PASS): the drift is not degenerate. oblige is not a stable sink for stance-led choice once duty upkeep is unpaid.")
row("Horizon: settlement stores have no sink: ore +675-750 a season unused (x10.5), grain x2.7-3.0 beside starving neighbours; nothing consumes them",
 "DEFECT","settlements",["cross"],["HZ-1","NERS:R","ECONOMY"],["R","S"],"RAN",
 ["g10.md DEGENERATION READING (ore 750 -> 7,875, +675 to +750 every season, never falling; salt x2.1; settlement grain x2.7-3.0; no consumer was searched for)","g10.md NERS CUT TABLE settlement stores with no sink (grain piles at fed settlements while neighbours starve; remedy is not a cap but the L4 response: transfer, exchange, requisition already exist as verbs)"],
 ["g10.md:DEGENERATION READING","g10.md:NERS CUT TABLE","o7.md:E1"],"engine/season/loop/effects_economy.py","2; 04 §A.2 loop/","REUSE",
 "No new store and no cap: the existing flow verbs (transfer, exchange, requisition) must be chosen; the outcome/need term is the lever. 'No consumer searched for' is G10's limit.",
 ["ECONOMY-001","ECONOMY-038","ECONOMY-041","ECONOMY-065","CHOOSER-033"],"IMPROVE",seeds="0-2",seasons=10,
 notes="R-COMPLETE fails at the extreme (unbounded accumulation). Ore has no producer-consumer pair found by G10.")
row("Horizon: the population collapses to a floor (-29% to -34%, 12-13 of 38 settlements emptied, never repopulated; no birth or arrival)",
 "DEFECT","settlements",["cross"],["HZ-1","G7","R-04.c6"],["R"],"RAN",
 ["g10.md DEGENERATION READING (cohort weight -29% to -34% by s8-9 then flat; 12-13 settlements emptied, never repopulated; `added` empty every season every seed)","g10.md 10-SEASON TABLES (persons 86 -> 73/73/72; cohort weight 82 -> 58/54/56)"],
 ["g10.md:DEGENERATION READING","g10.md:10-SEASON TABLES"],"engine/season/data/fixtures.py","2","DATA",
 "regrow_seasons ships 0 (ECONOMY-012); at 1-2 it is runaway at realm scale (+38% in one season, ECONOMY-013), at 4 or 8 a realm-scale value is Jordan's call. A floor reached by death with no re-entry route is a stasis of a different kind.",
 ["ECONOMY-012","ECONOMY-013","ECONOMY-014","ECONOMY-018","GOVERN-019"],"EDIT",seeds="0-2",seasons=10,nj=True,
 notes="Famine kills only cohorts; no named person dies of hunger (lords never eat, ED-IN-0255). The cast of 86 persons has no entry route either (x2).")
row("Horizon: the political layer is in stasis: 0 confer/succeed/establish/march/requisition attempts in 30 seed-seasons; the same refused confer for 12 seasons",
 "UNREACHED","governance",["cross"],["HZ-1","HZ-3","K1-1"],["R","S"],"RAN",
 ["g10.md DEGENERATION READING STASIS (0 confer/succeed/establish/march/requisition attempts in 30 seed-seasons; 0 strands concluded at s10; one vacancy open 10 seasons; spine: the same refused confer every season for 12 seasons)","g10.md HZ-1 premise row (holds to link 3, breaks at link 4: INERT at FIRES; 'the same first break as Part 1/K1 #1, now with occasions present')"],
 ["g10.md:DEGENERATION READING","g10.md:HZ-1"],CH,"2; 04 §A.2 decision/","NEW",
 "Same root as K1-1; G10 adds that the occasions Part 1's horizon lacked (famine, duel deaths, vacancies) are now present and still unanswered, so the response-side term is the binding fix, not the occasion dials.",
 ["CHOOSER-001","CHOOSER-051","GOVERN-044","GOVERN-064","PLAN-043"],"IMPROVE",carrier=["B43.04","B44.05","B47.07"],seeds="0-2",seasons=10,control=True,
 notes="HZ-1 verdict (g10.md): links 1-3 FOLLOW (seasons advance; occasions arise; occasions change state); link 4 INERT; 5-6 UNREACHED/DEPART; 7: no collapse of the mix, but stasis in politics, runaway in cost, collapse of cohorts to a floor.")
row("CONFLICT: spine plays' 'filled' lines (vacancy seed 2 'filled 1'; succession seed 2 'filled 1') vs g10.md HZ-3 #3 (succession 0 of 3 filled)",
 "CONFLICT","governance",["engine"],["HZ-3","R-04.c2"],["R"],"RAN",
 ["g10/spine/play_succession_2.txt and play_vacancy_2.txt 'loop:' lines (reopened: 'filled 1' in both; play_succession_2 t0 shows 'duty.taken: oblige on Throne opened' by three persons)","g10.md HZ-3 #3 (spine `play` 12 seasons: vacancy filled in 1 of 3 seeds (at t0), succession 0 of 3)"],
 ["g10.md:HZ-3 3","g10/spine/play_succession_2.txt"],"engine/season/harness/governance_spine.py","2 (instrument)","NONE",
 "Read the loop line's 'filled' as 'an opened seat-hold of any kind' (ks_c): an oblige hold may count. Reconcile by listing what each 'filled' hold is before quoting a fill rate.",
 ["PLAN-043","GOVERN-016"],"n/a",seeds="0-2",seasons=12,
 conflicts=[{"source":"g10/spine/play_succession_2.txt","claim":"loop: ordered 0, answered 1, responded 0, vacated 1 (release x1), filled 1","evidence":"raw play output, 12 seasons, seed 2 (reopened)"},
            {"source":"g10.md:HZ-3 #3","claim":"spine play 12 seasons: vacancy filled in 1 of 3 seeds (at t0), succession 0 of 3","evidence":"g10.md prose reading of the same plays"}],
 notes="Not decisive for any verdict (responded 0 in all 9 plays; authorized contests 2 of 19 succeed); recorded so the 'filled' figure is not quoted without its definition.")
row("NERS g10 horizon: granary clock RETAIN; natural mortality EDIT-gated behind the response side; duty-term lapse S defect; stores unsunk",
 "HOLDS","plan",["cross"],["NERS:N","NERS:R","NERS:S","HZ-1"],["N","R","S","E"],"RAN",
 ["g10.md NERS CUT TABLE (granary clock: N HOLDS NARROWED, the strongest unattended hook, but vertical UP broken, R-COMPLETE fails at the extreme; natural mortality PARTLY false: lighting it adds empty seats, K1 #3's gate is confirmed at horizon; duty term S defect (COMPOSITION); stores with no sink; DN signature = instrument edit)","g10.md SALIENCY TAGS (granary clock RETAIN; response L4 IMPROVE (needs a new score term if the plan's 'no seventh term' stands, Jordan); mortality EDIT GATED; oblige_term RETAIN (evidence); stores IMPROVE via L4; DN EDIT instrument)"],
 ["g10.md:NERS CUT TABLE","g10.md:SALIENCY TAGS"],None,None,"NONE",
 "Do not cull the clock: it is the only unattended lethal occasion at scale (deaths 13-14 per seed by s10); the missing half is the answer.",
 ["ECONOMY-001","ECONOMY-018","CHOOSER-002","CHOOSER-059","GOVERN-029"],"RETAIN",seeds="0-2",seasons=10,control=True,
 notes="G10 self-audit [SELF-AUTHORED]: would add a per-person ledger maximum and a one-season profile, neither run.")
