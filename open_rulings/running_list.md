# After the audits (Jordan, 26 December)
"once all these open sessions are completed and integrated by you as coordinator alongside your premise checks/NERS auditing, have Sonnet collect current state of affairs including all still existing issues alongside new issues as well as all proposals developed over past few days to give to Fable to develop plan the next workplan v19"
"close and merge sessions when complete"

Order: land every open branch; audits; one Sonnet session collects; Fable writes v19 (one Opus critic before Jordan sees it); adopting it retires v17 and closes #893.

Must be in the collection, beyond the audits:
- Unlanded: claude/goods-4 (#909, smiths have no ore), par-1 (#799, does #926 hold it?), prompts-4/7a (#863, tried, no effect), offer-3 last commit (hide nothing), premise-offers (#873, replaced by #915), verb-premise-check (#770), bold-gauss (#768), fable-next-steps (#893, v18), next-steps-1798244597 (+ v18 author's four corrections: READ/A items 3 and 5 open; strike FEED/1 step 3; ns_arms.py and ns_supply.py must be committed; LAND/2 blocks TRADE and PEACE), 74 scratch branches of 16-18 December not checked one by one.
- Rulings owed a card: R30 (ending told from where each person stands), R31 (terms can accept sentences).
- My answers owed a card: accused may cite papers (also change world_q.proofs, which reads 0 when the opponent is the actor); a peace binds only its parties; do not offer to hide nothing; do not tell a man what you know he saw; a battle on the road versus one army turning back; do yields cover arrest and self-defence.
- Godot: proposals/2026-12-25-godot-supply.md section 9, seven things the model must send; 2026-12-25-gameplay-read.md; interface-solutions.
- holonic 25.1 "three licensed clocks" disagrees with AX-5 since DRW-1.
- Movement audit proposals (five parts on claude/mb-movement) and what ends a unit when cells break one by one.
- Decided for Jordan 26 December (coordinator, reversible): when battle cells break one by one, panic spreads cell to cell and a unit breaks when broken cells hold half its men (claude/mb-cells).
- LANDED 26 Dec: #931 (wave 1), #770, #932 (wave 2 = #926 with #799, #930). Out: hear-2, hunger-ruling-1, #923, mb-cells, #813 with #775, #927, #768, #893.
- Before EVERY merge run all v-lines of valoria-ci.yml (list: scratchpad/blockers.txt); #931 left one red.
- HEAR leftovers: a successor cannot use the leave his new seat granted him; a lord is prompted to call his own council for a levy it cannot grant him.
- Food (reported by the hunger session, not yet checked by me): with nobody acting the realm grows less grain than it eats at seeds 0-2; real shortage from season 5-11. Slice A must look at whether it settles.
- Test-count caps (references/test_lane_caps.yaml): season_loop 4556 of 4172, mass_battle 418 of 412. Retire or raise in v19.
- Test caps are Jordan's ruling (2026-11-23, "Do NOT allow unwarranted accretion to happen") and main breached them before 26 Dec. Do one pass right after DAYS/1 lands (it rewrites the same files): retire what only shows a build was built, warrant the rest by the behaviour observed.
- Pre-merge list also: tools/compliance_check.py --check-only --repo-state . ; tools/ci_golden_modes_check.py ; ratchet (known red).
- #923 (session's report): both reds explained and fixed, giving ground is slower again; 6 mass-battle reds left, all on main; full CI jobs running, then pushes.
- Decided for Jordan 26 Dec (reversible): a general's fall or a feint is felt first by the nearest cells and spreads; panic (and steadiness) crosses between friendly units, not counted twice with the unit cascade. Fix first: marching cells face the middle of the enemy unit, so wide lines take flank losses head-on. #934 = per-cell casualties, waits on #923.

## From HEAR/2 (#935), 26 Dec
- Three ballots tried in play, seeds 0-2, 5 and 8 seasons: grants 0/2/0 either way; requests lapse MORE with three. Not shipped.
- DESIGN CARD OWED: who hears requests when the King is away or busy. (a) leave it; (b) any member of Parliament whose seat covers the land sits for him (recommended). Changes who holds power, so it needs a card. Evidence: King rarely votes, not at all in seasons 6-8; at seed 2 he is away marching; only he can hear most requests.
- A neutral judge grants about 1 request in 12. Target of 1 in 4 NOT met.
- Church king: no levies by leave (theocracy outlaws the verbs on purpose). Decided (a).
- docket_read rule in options.py to be deleted in #935; ruling binds to matter chosen; test_absent_claim order fix.
- Battle decisions: general's fall/feint felt first by nearest cells and spreads; panic/steadiness cross between adjacent friendly units, no double count.

## Realm decline, measured (hunger-ruling-1 session, 26 Dec), JORDAN'S CHOICE
Nobody acting, seeds 0/1/2. Last crowd gone ~season 44-47 at today's yield. Main cause: fields and harbours wear out and nobody repairs (75-80% condition at s16, 61-64% at s24); second: salt, not only grain, runs out.
Heads at s48: today ~0; x1.25: 6/10/0; x1.5: 34/52/25; x2: 125/142/122 but 27-32 towns hungry; x1.5 + no ordinary wear: 127/144/130, first hungry s48/48/37. No wear, today's yield: hungry from s6/15/6. Fewer hands per harvest: does not help for good.
War still starves cut-off towns at every value; x2 nearly removes failed harvests as a threat.
Recommendation: both foods x1.5 AND places keep themselves in ordinary repair (damage from war/events still needs people). Not measured: people actually repairing.

## Cannae staging (mb-cells 6c94d3a8, 20 seeds), 26 Dec
Jordan named Cannae as the test case. Wing order fires 20/20; wings on flank or rear 10/20; Hannibal's cavalry reaches the Roman foot's rear 0/20 (before and after the facing fix); Rome routed 8/20, Carthage routed 15/20 (was 11 and 12). The historical battle is NOT reproduced. Needs a card: why does the cavalry never come round? Re-measure after per-cell standing lands. Auditor E extra point.
Test-count caps: season 4,558 of 4,172; mass battle 428 of 422 on wave 3.
- Critic (Opus) on the decline: no ruling exists on wear, repair or yield. Better rule than self-repair: a fully worked place does not wear; short-handed wears in proportion; empty at full rate; storm/war damage needs a person. Ask Jordan the RULE, smallest yield that holds is found by measurement (trial branch claude/trial-worked-upkeep, never merged as is).
- With people acting (snapshot 99fcb21e, old food rule), fields/harbours are no better kept than with nobody acting; crowd heads seed 0: 110 at start, 111 at s8, 84 at s10, 62 at s14.
- hunger_cause names "more mouths than food" for worn-out fields (world_q.py:2520-2529): misreport to fix with the choice.
- Trial (claude/trial-worked-upkeep): worked-upkeep rule holds at x1.25 to 100 seasons ONLY with storm damage off; with storms the harbours (only salt) go to 0 and the realm dies by s72-100 at every yield. Repairs miss fields/harbours because crowds lack `restore` (cohort_moves) and named people never stand at town level. Being measured: crowds may mend; or self-recovery. Storm jump 799->99 on second hit queried.

## Per-cell standing HELD (claude/mb-standing), 26 Dec 06:36
Built, fails Cannae: Rome routs 0/20, Carthage 20/20. Cause: only struck cells roll, so enveloped interior never breaks, while Carthage's centre breaks giving ground. Decision: #934 lands without it; on its own branch build (a) support pool pulled apart by contacts on several sides (Jordan's statements 4-8), (b) ordered giving-ground is not defeat; measured one at a time, bar set, no constant fitted to Cannae.
CARD OWED: split against whole: same men as two units vs one win .00-.05 or 1.00 depending on shape (five partition tests, red on main); nobody on it.

## Audits launched 06:53 UTC 26 Dec
A session_01Ub36iQfEsm4NAbi37BLNW2; B session_01Ub36iM9KxD7BTHXbZ6m4iS; C session_01Ub36iP2BeGtLDw2whM4HCL; D session_01Ub36iLVzPvpQoASWnfDS79; E session_01Ub36iPaZ53mjHMVj2kzsbs; F session_01Ub36iLCmo2pKTkfg5xdsfF; G session_01Ub36iN9LUY7xJuFXyp3Yqs; story session_01Ub36iMXxypnScP7Dk1xYa8; play session_01Ub36iNN6CQqJDEhgiuEH4w. Data branch claude/audit-data-1798254000 (f26cd4e5c), never merged.
- CARD OWED (mass battle): rout thresholds (unit at half its men, army at 2 units of 3) make 2:1 certain; rules on pressure cannot fix it.
- #935 ready (39929995a); King still decides nothing s6-8. H-944's main claim (determine never forms) now stale.
- DAYS/1: H-06 scale invariance checked at 1000/10000/100000, not 100 (cause to be shown).
- mb-standing 2ae70355e HELD (no PR): with both rules Cannae Rome 13/20, Carthage 11/20 (was 0/20); equal lines even; horse+foot beats foot only 13/60 (27/30 before standing); battles decided in 4-9 ticks at 1-2% losses. CARD: rout thresholds and pace; standing lands with it. Session is writing the card.

## 07:20 UTC: main = f3c6dc8b (#936 = #923 + #933). #923 session closed.
#813 held on canonical_sources.yaml line 244 re-pin: blocked by auto mode "Undermining Oversight"; ASKED JORDAN, do not do without his word.

## Whole-game reviews in (scratchpad/findings/findings_story.md, findings_play.md; branches audit-story 0025ee91, audit-play 71eba9ec)
Owner cards from them:
- Who may a march take along? King + whole court marched off 40 days unasked (sides.py seat_people_at). Ask the player (recommended) / hazard but told.
- Mending pace and time near death out of play (recovery_step=50, H-1246): story critic wants wounds to weigh more (near-dead out of play), play critic wants faster mending. RECONCILE: out of play while near death, but mend in a few seasons; ceiling of 99 for repeat marks.
- War on a power with no land (9 of 17 wars): allow with an aim, or not.
- Is the Crown meant to buy off its enemies? 52 of 59 seats to Lisbeth/Vaynard while in arms.
No ruling needed: treaties never handed over (769 drawn, 0 handed); great events (death, defeat, lost town, plot found) prompt nobody (0 of 65,236) - occasion_answers lines missing; news of death reaches nobody; list offers what rules refuse; missing act not explained; "field won" pinned to both sides; own town lost never told; "ran" with no result; list 1,243->9,566 rows; remarks as terms of war/treaty; ending distance never shown; stakes run down; dead still spoken to; forging 19-28%; charges on non-wrongs; examine person refused 354/354; Queen's title to a duke (ruled, not built ED-IN-0357).
- B findings in (10:25): findings_b.md; refused appointment recorded as filled (19/19); seat news dropped by bystander rule; lands never offered to heirs; warrants go to wrong people
- G findings in: findings_g.md; forged papers = 78% of options by s16 (slow seasons, cause inferred); Vaynard's life goal true at start; realm victory out of reach; no losing; dead man's later acts all refused
- A findings in: findings_a.md; non-lethal duels lower health ceiling for good; only 5 opening plans so building runs out s4; moving grain does nothing in peace, cannot stock before siege (offers of 1 unit)
- C findings in: findings_c.md; computer people always pick homage (tie broken by list order) so no peace; decrees blank; built factions cannot be joined; orders/plots/riots have no outcome
- F findings in: findings_f.md; dice hold. ONE SHARED FAULT: ties between forms are broken by list order -> homage only (C), blank decrees (C), every duel 'until one yields' 819/819 (F; contradicts ED-IN-0336 first wound). Never-kill terms are only on days-spine (land with #813). 19/40 at ceiling 99. 88/185 duels are rematches. 5 acts fail 82-86% against the 80% ceiling (ED-SC-0097).

## v19 CARD (mass battle), from mb session 07:47, needs one Opus critic before Jordan sees it
What decides a battle and how long. Today: tick 6s, bout 18 ticks, up to 6 bouts, a rout ends it. Cell breaks at 15-30% own loss (Jordan's research) or morale 0; unit when broken cells hold half its men (0.5, unfitted, no ruling) or <80 men; on main also whole on one failed stand roll; army when broken units hold 0.6 of starting men (agent's sweep ED-MB-0071). Contact exposure 0.1 uncalibrated.
Measured (#934 "lands" / mb-standing 2ae70355e "held"): equal foot 18 ticks 24% lost each / 14; levy v heavy 13 ticks 39% v 1%; 2:1 larger wins 18/30, smaller 4, both break 8 / held 60 of 60; foot+horse v foot 27/30 in 4 ticks almost no loss / held 13 of 60; Cannae <10 ticks, 1-2% loss: Rome/Carthage break 11/13 lands, 13/11 held.
History (research/historical/mass_battle_casualties_and_results_grounding.md): fights often an hour+; victors <5%; hoplite losers 10-20% (Krentz); Roman-era losers often >half after breaking (Sabin); no source gives a % at which men break.
Choices: (1) raise thresholds; (2) army holds while a formed unit has not fought; (3) a unit breaks in depth, relief until supports run out (Jordan's statement 2), most work; (4) slow tempo, fewer stand rolls; (5) keep as short shock.
Bar: equal lines past one bout, near even; winner <5%, loser 10-20% before the chase; 2:1 usually not always; horse+foot beats foot more often than not; Cannae Rome breaks most, Carthage few; charge/flank ends a unit at once sometimes.
Also: a unit giving ground stretches (front halts, rear walks: depth 3->10 cells in 9 ticks); cure = how collisions resolve. NOT fixed.
- MY ERROR 08:0x: #936 turned the golden-modes check red on GitHub (green on cfdf0bdd). This container's digests differ from GitHub's even on old main: NEVER judge ci_golden_modes_check here; HEAR-2's container (session_01Ub36iLXJX3xwnAsfB3Uqbp) agrees with GitHub. No new failing test ids on f3c6dc8b in the season/validator jobs that finished (rest3 was cancelled, unread). ASKED JORDAN about re-recording two battle digests after #934.
- E findings in: findings_e.md (31 rows). Plain faults: refused march order burns the province's one march (116/305); ruler at a duchy cannot march (45 of 90 refused on the spot); recorded men not in a unit are not fielded (Varfell 3,750 = 0); own guard counts attacking, not defending; war offered on rumours (123 of 177 refused). Owner: news of a lost town to its lord; garrison fights without a named defender; a named person = 1 or 1,000; who gives way on a road; Church war binding Templars; cost of declaring; may a battle kill a named person; Loewenritter take land; march limit per side; siege off = surrender never works. (R rows not rechecked.)
- wave4 part 1: 6 failed all oracle_pins (known).
- #935 final head 82d1847f4 (only register text after 8f16320c). King DOES decide requests s6-8 on merged tree (1/1/2). Requests lapse 3/2/4. v19 card on King away is weaker.
- #934 also moves golden cell_legacy_mor1 (dfdc2194 v 7d47f3eb) - mb session asked why. #934 HELD on that + Jordan's word on goldens. Plan: land #935 alone after wave4 parts 4-6.
- wave4 parts 1,2,3 clean (known reds only).
- #935 MERGED 08:3x, main f03bfc681 (wave4 six parts: known reds only; #935 not suite-run alone, only with #934). Season lane 4565 > cap 4172.
- #934 READY, held only on Jordan (goldens: 3 rows in bat.py, legacy moves by ED-MB-0167 per-cell draw, intended).
- #813 head b27482116 ready; asked to merge f03bfc681 (5 conflicts). Then six-part run on runners. Season 1 now 2.5 CPU min (main .55), s2 5-6. ~2,200 acts s1 v 280. PR reverses A-62; ten questions in PR built at approved-for-now options. Left open: departed army still read as occupying; council count heard only while asker stands on its land. SPEED = v19 item.
- #813 at landing I owe: FORK row for deleted modules/settlements/exposure.py; close #775. Ten questions in its body go to the merged report/v19. Season lane will not fit CI job limits after it.
- 08:5x ALL AUDITS IN (D: findings_d.md, 16). Merged report drafted: scratchpad/report/whole-game-audit.md; Opus xhigh critic running; after fixes: send to Jordan, commit report+findings to a kept branch, archive the nine audit sessions.
- #935 final figures (seeds 0/1/2, 8 seasons, before -> after): decided 4/4/2 -> 4/6/3; granted 0/2/0 -> 0/2/2; lapsed 3/5/4 -> 3/2/4; s6-8 1/0/1 -> 1/1/2. Effect small; seed 0 unchanged. Session done; archive once #813 has merged f03bfc681 (may be asked).
- MERGED REPORT DONE (critic applied): branch claude/whole-game-audit-1798274729 audit_report/. 13 decisions with Jordan; part 6 defaults; critic text: v19 must respect A-125, A-20, A-55, A-75, A-81, A-103, A-116, ED-WR-0079 (Altonia no armies). Goods-4 = supply workshop. Battle break points stay open card.
- Nine audit sessions retitled (CLOSED) and archived. #768 = season-time handoff + unadopted next-plan draft: superseded by v17 and #813; read both files into the v19 collection, then close it when #813 lands. Open PRs: 934 927 909 893 863 813 775 768.
- LAND TRIAL DONE (session_01Ub36iPNYkRp1L7YGTpk4Dw; branch claude/trial-worked-upkeep, never merge). x1.25 yield, seeds 0|1|2. E crowds may mend: heads s48 96/142/96, s72 41/80/32, s100 45/30/22, harbours at end 556/477/372. F = E without riots: s72 111/133/121, harbours 941/916/930. D no mending: 0 by s72. Riots put down 85-89%, injure rioters -> realm dies. Recommend: worked land does not wear + crowds mend; no self-recovery needed; riot cost SEPARATE. Storm second hit costs 700 (invented floors H-08): v19 should make each hit cost alike (~200). hunger_cause misreport still to fix. Crowds never `work`. 100 seasons with all acting infeasible (speed).
- R2 in the hole register: six new rows from the days (H-2323 2340 2348 2349 2350 2355) swept at 2 points, need 3 (52 on the wave-5 branch, 46 on main; not blocking).
- WAVE 5 = claude/integrate-wave5-1798275302 @ 8a51de87c (main f03bfc68 + #813 + #934 + wave4 fixes + #927 + FORK row + ED-GO-0061 + two label fixes; #775 already inside). Golden digests CONFIRMED on the GitHub-matching machine: 69ade629…, 191530403c…, dfdc2194… (same as wave 4). Runners 1-3 running six parts. On Jordan's yes: write the 3 digests in bat.py, pin module_contracts, PR, merge; then close 813 934 927 775 768.
- Courts after merge: accuser speaks 3/24 seeds (6 before, 11 on main): another judge rules first. For v19.
- PLAY SURFACE: the King is offered "found the hearth at Auerheim" at odds 1.0 though the town has no timber; it is refused on day 2 and the player's report says only `found.refused`, no reason. Offer should show/omit the unaffordable and the refusal should say what is short.
- PR #937 = wave 5. Part 5: three NEW failures (movement onto territories, arms control, interactions log) given to the DAYS/1 session, which works on claude/integrate-wave5-1798275302 directly. Test speed for the prune pass: test_oblige_forms_and_admission_is_drawn 99 min, cr87 violence band 45 min, seen_why 40 min, rumour 32 min, field_scene 28 min, choose_watch 22 min, told_by_channel 22 min.
- WAVE 5 FULLY TESTED at 9c1cf3dd: 5,823 pass, 28 fail, all known on main. Waits only on Jordan's two approvals.

## 26 Dec 21:05 UTC: ALL OF THE ROUND IS IN MAIN (303638db5, #937). Next steps, reconciled with proposals/2026-12-26-next-steps.md on claude/next-steps-1798244597
- Its first wave (LAND/1, LAND/2, HEAR, FEED/1, DAYS/1, SEAT/1, WAR/1) is all merged. PINS/1 is due now ("nothing else merging").
- Running now: Rulings A session_01Ub36iNzmphsmPRg14GfBsa, B session_01Ub36iPiFRNXEmRxW4dChqj, C session_01Ub36iM6J93xQzAkFSzsoPo, D session_01Ub36iQP4Xnj6gZrUdE8s2o (branches claude/rulings-{a,b,c,d}-1798319027; brief on claude/open-rulings-1798319027); collection for v19 session_01Ub36iN94rXwZT993f3YPb6 (claude/state-for-v19-1798319027); tests thinned (claude/tests-thin-1798319027); season speed (claude/season-speed-1798319027).
- Then: one Opus critic over the four decision files together; report to Jordan; ask once for the stored values; Fable writes v19; Opus critic; adopt (retire v17, close #893).
- Second-wave cards still wanted and not built, for v19: TRADE, CASE, PEACE, SEAT/2, SMITHS (#909), LIES, FIELD/1; third wave DEFY, SENTENCE, MARCH (partly built in #813), DOUBT, TRUTH, CHOICE/REQ/READ.
- WAR/1 follow-ups: a lord who has heard his head's call to war has no reason to answer it; at_war asks the committer to be a member of the party, narrower than A-20.
- Its owner questions 2 (Confessor) and 5 (who hears a complaint against the King) = rulings A3 and C5; 3 = C7; 4 = D10.
- PRs open: 909, 893, 863. #768 closed. par-1 7 commits unmerged (does #926 hold them? collection checks).
- claude/mb-standing-wip 83b1e7f9f (never merge as is): `_cell_arcs`, each struck cell reads front/flank/rear from its own facing. In no other branch; sent to Rulings A for the build order.
- #768 settled: nothing lands; main's citations name the PR and branch. Session closed.
- Test runners 1-3 kept idle for the next landing (tests + speed).
- Earlier nine-requirements evaluation + two audits (at 806545a9), only on the private page https://claude.ai/artifact/Nhoqc1CZmKtrmg1nhHA5Fs; collection session told to read it. #768 session archived.

## Archived-session harvest (Jordan, 26 Dec: "Their information is CRITICAL ... must be taken in and used for next workplan")
- Raw: open_rulings/harvest/raw (session reports, agent reports, 260 PR texts). Tables: open_rulings/harvest/{M,P}*.md, B1.md. State session merges them into issues.md/proposals.md.
- RULING NOT IN THE LEDGER: Jordan to the movement session, "Yes, build per-cell rolling for both casualties and standing" (relayed 26 Dec 03:20). Owed: a ledger row; ED-MB-0167's assumption becomes ruled. Standing was held by the coordinator, not by Jordan. Sent to Rulings A.
- After all tables: one Opus reviewer tests the worst LOST findings on current main; then the state session merges; the collection lands in main by PR with v19 under evidence/, replacing evidence/2026-12-14-state-of-the-union as that ruling provides.
- For v19's first wave: people are still offered `conceal` with nothing to hide (workplan v17 OFFER/3, second half). Built at claude/offer-3 03feee584 and dropped by the coordinator on 25 Dec because five tests failed: two in test_scene_store (a floor of 25 acts a season, met partly by people hiding nothing), two in test_storybar (cause not traced), one in test_offer. Merges with conflicts now. Whether Jordan ruled it personally is not established; it is in the v17 card he adopted.
- The 15 December code audit's final report (AUDIT_v2.md), meta-analysis and challenge were never committed; recovery from that session's record under way. Private pages of 23-24 Dec being read; the repository is public, so their text is not copied in.

## RULING, Jordan, 26 Dec 2026: "use the strife research and event decks in workplan v19"
- Reaches: both strife pages ("Civil and Political Strife to c. 1600: Typology and Case Docket" and "Mechanics of Strife to c. 1600") and the event decks: the two planned in v17 and never built (events from outside the realm; tears in the Thread), the unbuilt hard-winter and delayed-traveller cards, and the older decks (94-card historical catalogue, 58-card grounded deck, 28-card Goldenfurt deck).
- [ASSUMPTION: the older decks are raw material, rewritten to the present world, rules and card form, not copied in: they were written for a game with other rules; Jordan's words name the decks, not the manner.]
- So v19 must hold cards that BUILD these, not a card that considers them. Supersedes CR-80's hold on a strife deck. Ledger row (WR) owed: lands with the v19 pull request.

## Requirements on workplan v19 (coordinator, 26 Dec; from the harvest)
1. Carry every open finding by name: each row of issues.md is given to a card, or gets one sentence saying why it is dropped. v16 dropped 118 audit findings and v17 dropped every finding id without a word; that is how Jordan's audits were lost.
2. No card closes because code exists: each names what a player would see happen, the run that shows it, and is run on the unchanged tree first to show it reads "not yet".
3. For each chain the game promises (hunger to petition; grievance to court; inquiry to accusation; grievance to rising to ending), one card owns the whole chain.
4. Write out strife and event decks as build cards (Jordan's ruling).
5. Read open_rulings/harvest/E4.md section 12 (19 points) before writing.
6. Success is also stated in a player's terms: a player forms a plan, carries it out, and can read why it failed.

## For the critic over decisions A to D (one Opus, extra effort, once all four are in)
- A is complete (46e71b93b) with a question added after: who may declare war. Press on A8: tiredness against ED-MB-0031 and A-61; "no bonus for trapped men" and "two attacks at opposite ends" against Jordan's own ten points of 25 Dec on facing, support and pincers (a pincer has the biggest effect); Cannae does not come out though Jordan named it; an army with a reserve loses 10 of 10 because no computed commander is asked to send it in.
- A1: a town defended by its own people: 8 sieges, 2 won, neither winner claimed the town. Without that repair wars take nothing.
- Joins between sessions: A1 with B2 (a riot opens the gates); A2 with C7 (a duel by terms cannot leave one near death); A3 with D (a war's aim becomes known); A7 with B (stores not empty everywhere).
- D is complete (85aa60d0), three questions added after: threadwork's time and the Leap's risk; whether a turn shows more openings than there is time for; whether a person's draw picks the matter first, then the way. Press on D7 against A-24 (outcomes are drawn); D2's trial decided 4 matters in one world and 0 in another, and barred the accuser from judging, which A-139 does not allow; D11 rests on two sessions' timings that differ on why seasons grow.
- Faults D found on main, for v19: a ruling that makes someone owe service to the judge's office is refused without a reason if they already do, and that office can never rule on them again (_eff_determine); a person who writes to another town knows the outcome the same day (112 of 112); most people fail the bystander's roll for realm news (79 in 100) and post.py then hands written acts back to them.
- C is complete (626931b0b). Press on: C1, C3, C4, C5 and C7 had no trial of the new rule; C5 lets the Church's last act succeed without a roll (against A-24?); C6 needs every want re-aimed first (34 of 46 were dealt out in list order) and its 6.5 is an assumption; C3 adds no murder to a plot, though plots that kill are canon-plausible: check the reading.
- A REVISED (58e516f89, replaces 46e71b93b), now eleven questions. Attackers at two to one now win on main: spears 19 of 20, heavy foot 19 of 20, levies 10 of 10; the old "attackers nearly always lose" is out of date, except behind walls at even numbers. A corrected itself: "equal lines now decide 30 of 30" holds for heavy foot only; equal pikes decide on main but 10 of 12 stay undecided on the held branch (per-cell standing and casualties, which Jordan ruled should be built), so that branch cannot land until pikes finish. Confidence in A8 as a whole: medium to low. No single killing figure fits: light foot need about a fifth of 0.1, heavy foot about six times.
- A11 (who may declare war): only a power's head commits it; any post holder may call for it naming the aim; the head answers yes, no or not yet, silence for a season is no; a refused lord may drop it, press, or ride out with their own men and answer for it. Untried. Press on: land won on a private march goes to the lord's power, which could reward heads who refuse in public.
- Medium armour is worse than none against a dagger (4.4 felled per hundred against 3.0): belongs to the duel rules, for v19.
- B is complete (1ffadac29). FIRST for v19: `world_q.under_arms` rounds soldiers up to whole heads of 10,000, so 225 soldiers take 10,000 people from the fields; at the start 9 to 35 of 110 heads are missing and 5 to 21 of 37 working towns are short of hands. The land trial's gain was mostly paying for this. Then B's rules 1, 3 and 5 together: three worlds, 60 seasons of crowds only, no hungry town, 112, 117 and 116 heads from 110. Crowds only on present main, riots took seed 0 from 115 heads to 2 by season 20 (86 with nobody acting).
- B2, B3 and B4 are one loop, one build card. Rules 2, 4, 6 and 7 not run. 48 grain must be measured again once armies eat from their lord's stores (A7). A risen province has no leader of its own (C4).
- Critic: does B3 (a town may rise only if hungry now and refused or ignored, once per hunger) leave room for the strife grievances Jordan has ruled in (tax, faith, foreign rule, unpaid soldiers)? It must not make hunger the only cause of a rising.
- D final (30f4702d), fifteen questions. D14: an office holder has about 8 matters calling in a season, someone without office 1, and 5 of 16 none at all; so strife and event decks must give people without office something to choose between. D15: which act is done is now well chosen, but the way of doing it never is (296 of 296 agreements homage; 440 of 445 questionings by pressure); must land with C9. Close H-493; H-1596 is misfiled. D13: only "when" threadwork is taken up is left to Jordan; D advises after courts decide and wars end. ED-IN-0515 lists `tie` and `telling_privacy` as threadwork though they are not: confirm with Jordan before changing the row.
- Strife and decks for v19 are in open_rulings/content/ (17 new cards, 14 additions in order, five parallel tracks, one attack on itself). Measured: only the Skogheim quarrel makes a story today (10 acts against 0); petitions that ask for concrete things (ASKS) matter more than any card. Possible choice for Jordan: may a town that has refused its lord for a full season raise its own ruler? (author recommends no for v19; to the critic first).
- Jordan's narrative session reported (open_rulings/narrative_session.md): speech has no content, 0 to 36 per cent of the leads' acts follow from another's; five steps of the sample arcs can never happen. v19 needs a card for what is SAID (claims a player can read as a sentence) and one for the chronicle.
- R1: 65 of Jordan's rulings stand in code comments, pull requests or relays and in no ledger; being recorded now by their own pull request, before the tests and speed sessions land.
- The four features shipped switched off (`crisis_arm`, `npc_decider_roles`, `rival_gain`, `telling_privacy`): searched the rulings and R1; no ruling allows any of them, each is only a session's assumption, and Jordan's 7 December words ("don't ship at 0 weighting for stuff") forbid it. v19: turn each on or delete it, one card.
- V1 and V2 done (tested by running). For v19's first wave: `decision/choose.py::pack_scenes` fills the season's letters without asking whether the person wants the act, so people drop their own aims (110 to 54 in a season; one line changed: 110 to 101, refused acts 919 to 706). Then: towns seized in peacetime, agreements never in force, wars that outlive everyone waging them, starving crowds that cannot complain because `short_here` reads the wrong store, Varfell's founding goal unknown to all.
- Open to the war session (A): grouping of units and the side fault.
- Limit on both: one or two seasons, two or three worlds. Not tested by anyone: play past two seasons with everyone acting.
