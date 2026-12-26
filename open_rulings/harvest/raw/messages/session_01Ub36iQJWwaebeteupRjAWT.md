### 2026-12-25T04:34:15.308Z
REPORT READ/A done: five traces; no repo file changed.
    base: main 1a78b8c2 (Q1,2,4,5) · days-spine 9df45413 (Q3) · python3.11, PYTHONHASHSEED=0. Control: seed 0 four-season hash with and without hooks 1ac56247 = 1ac56247.
    commands: my own wrappers on a `git archive` copy, around storybar.build_realm + storybar.drive(seed,N,'off'). T0 = `trace_main.py &lt;main&gt; 0 4 1`, T1 = `trace_main.py &lt;main&gt; 1 4 1`, S = `trace_spine.py &lt;spine&gt; 2`. Scripts are in this session's scratchpad only; each line names what it hooks. Candidate counts repeat per lap. Seasons numbered from 1.
    
    1 transfer [T0; hooks _questions_at_barrier, opening_set, make_chooser watch]
     expected: stops at `from`. saw: mostly that, and ranking stops the rest. 0 transfer acts of 1198.
     seated (33) with places_in_need &gt; 0, seasons 1-4: 11, 19, 25, 28. Of those, no `from`, no transfer: 7, 15, 22, 26. Formed one: 4, 4, 3, 2.
     `from` = None (decision/options.py:1986): no positive `stores:grain` claim of his own on the rung he would give from. 1936 failing (question, place) reads: 1025 no stores claim at all, 835 only zero, 76 other kind only.
     season 1 it is mostly true: at build the source rung holds 0 grain in 281 of 282 such reads (court, realm, guildhall, market).
     formed ones: best position in the sampled order 32 to 1293 (median ~175) of 274-3243; never first. A seated person makes a median 20 acts in 4 seasons.
    
    2 petitions [T0, T1; hooks as above + world_q.petition_venue for each holder each lap]
     expected: venue None, so no carry. saw: WRONG.
     seed 0: 18 filed; venue not None for all 18; carry forms for 8 (6 persons); 0 carry acts. Best sampled index 44.
     seed 1: 19 filed; venue not None for 17; carry forms for 11 (11 persons); 0 carry acts. Best sampled index 10.
     the other 10 (seed 0) and 8 (seed 1) are ALL held by cohorts, which never form carry: `cohort_moves` (rosters.yaml:4036; options.py:249,258) lists petition but not carry, nor give.
     so: named holder = forms, ranks too low; cohort holder = may not form.
    
    3 open_case, days-spine, seed 0, two seasons [S; hooks _admits and EFFECTS['open_case']]
     expected: mostly "not an offence", some "no reach". saw: order reversed. 69 attempts, 0 opened (8 openers, 23 accused).
     48 refused at `authority` (case.unauthorized). 21 pass it and return NO_CHANGE (case.refused).
     charged deed: commitment.ended 62, war.declared 2, conceal.failed 1, dispensation.ignored 1, order.given 1, compliance.given 1, record.forged 1.
     68 of 69 charge a deed no offences.yaml row lists (person_q.charge_offence = False), incl. 47 of the 48. The one listed (forgery) failed `authority`.
     the 21 are the `listed_wrong(...) is None` branch (effects_information.py:635-638): read from code + charge_offence result, not hooked per branch.
    
    4 growth while starving, seed 1, season 4 [T1; wraps SeasonDriver.matter]
     expected: the growth gate reads something other than the town's hunger. saw: yes.
     54 cohorts, weight 110 -&gt; 135: 25 gained +1 each, 0 lost. Seasons 1-3: no change (regrow_seasons=4).
     gainers: none was short that season, all body 1000. Their town's hunger BEFORE matter: fed 15, lean 7, starving 2, hungry 1. AFTER: starving 18, fed 6, lean 1.
     the gate (loop/matter.py:1252-1270) reads this season's own draw; `hunger` reads the NEXT draw. So they grow on the last full meal.
     25 other cohorts were short that season and lost no weight: famine_loss=0 (data/fixtures.py:805). Growth is one-sided.
    
    5 peace, seed 0, four seasons [T0]
     expected: no peace offered, none accepted, no war released. saw: first two right, third WRONG (one).
     covenant candidates formed: homage, farm, tribute, wardship, capitulation 21722 each; accord 4812; peace 4015; peace_letter 4015 (18 persons).
     attempted 28: homage 18, farm 8, accord 2, peace 0, peace_letter 0. made (covenant.offered) 9: homage 5, farm 3, accord 1. Other 19 covenant.failed.
     commit to a peace: none (no peace paper exists). 6 war.declared. commit ON a war: 6 attempts, 4 made (joining, not ending).
     release of a war: 1, p_npc_012 season 3, prop:0ead40f3e198be48, the war he had committed to in season 1.
     not recorded: where the peace candidates rank.