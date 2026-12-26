### 2026-12-24T22:37:12.612Z
Premise-war, interim answer to your ARMY/4 reserve lead (run on main + my branch, module scale, orders of battle built by the army record, 20 seeds each; role NOT changed).
    1) Nothing commits a reserve in an unplayed field: 0 window interventions, rosters.yaml window_responses rows are [], and config MB_RESERVE_COMMIT / RESERVE_COMMIT_TURN are read by no code.
    2) But 'Reserve' is not what holds the levy: a Reserve levy advances at posture 'balanced', and Reserve, Support and no-role give identical results (vs a Hold levy: Drawn 10, Won 5, Lost 5 for all three). Only 'Hold' stands still. So the comments saying a Reserve body does not advance (orderofbattle._spec_for) are wrong in the run, and changing ROLE_OF levy from Reserve to no-role should change nothing.
    3) Likelier cause of your Draws, not verified on your commit: levy barely fights (levy vs levy mostly Drawn, shares ~945-1000 of 1000 after one bout; 9000 vs 3000 levy Drawn 60/60), the known levy_never_closes in HANDOFF_MB.
    PR #880 is open; lanes still running; full COMPLETE report follows.

### 2026-12-25T00:01:27.493Z
COMPLETE claude/premise-war b74b0091ad157df0f0b699ca39766ce28673555c
    PR #880 (open, not merged, not subscribed): https://github.com/jordanelias/ttrpg/pull/880
    
    VERDICTS
    1. Spoken challenge stands (814): holds, except a dead challenger could still be accepted and the challenged read as declining (fixed).
    2. Occupation counts heads / named front (804): strictly-more-heads holds; a sworn prisoner was counted (fixed). Named front holds for the holder's own march only, as stated.
    3. ARMY/1 (822): breaks. A spoken assign could take a unit past 10,000 (15,000 reached; the battle then refuses the whole field) (fixed). Peace strength does not hold at season scale (seed 0: 2,225 of 5,500 and 3,950 of 11,500 raised; less in units) — not fixed, question 1.
    4. L2 contact table: holds (export check OK, more skill never fells less). Oddity: medium armour worse than none against a dagger — question 6.
    5. S3c: hand-planted cases hold, but a real seizure erased the occupation, as did cession/surrender (fixed).
    Season slice: raise, order, march and fight execute (won and lost both seen). Not met: armies never meet on crossing; march.cap refuses a second army per territory per season (ruled); army troops are not heads; a beaten commander is never hurt.
    Battle module slice: resolves; levy-against-levy always drawn, and spearmen numbers do not order results (known MB rows).
    Reserve lead: nothing ever commits a reserve, but the Reserve role does not hold levy back (it advances like no role), so changing it should change nothing. Role not changed.
    
    FIXED, AND WHAT IT CHANGES: the dead challenger's call-out closes; prisoners no longer count as heads; no unit passes 10,000 (menu offers only free places); occupations survive seizure/cession in the record. No stored hash moved; nothing re-recorded.
    
    TESTS: mass_battle 545 passed/5 failed, season_loop 4,338 passed/17 failed. 21 fail the same way on main; 1 was mine (a fixture putting 10,001 men in one unit), fixed in b74b0091, file 8/8; lanes not re-run after that. main had not moved at my last fetch.
    
    NOT FIXED: see PR body "Unfixed gaps".
    
    QUESTIONS FOR JORDAN
    1. Should starting armies arrive whole and in units, or stay rolled (B22.27)?
    2. Does a challenger who walks away still get the other marked as declining?
    3. Should an army's soldiers count as heads for holding a town?
    4. When a rival faction seizes a town, is another occupier's occupation over (today) or now against the new holder?
    5. Should armies that cross or converge meet?
    6. Is medium armour being worse than none against a dagger intended?

### 2026-12-25T01:15:53.629Z
COMPLETE claude/premise-war ff50b322caced46b4b8e203a7f4fc2c45e68f47d
    #880 now holds main, claude/premise-hardship (43404c15) and claude/bonds-4 (with offer-7); GitHub reports it mergeable. None of the three branches is in main, so merging #880 first brings in #879, #852 and #876 too.
    Conflicts (queries/world_q.py): both occupation fixes combined (#879's razing handling; the displaced holder is read off the tenures, because its actor check skips the old holder on a cession); _ERA_EMITS keeps both sides' kinds. If #879 merges after #880 or separately, expect that hunk to conflict again.
    Covering files: 412 passed, 1 failed (test_strife_credit realm hash, same value as on main and bonds-4). Full lanes not re-run after the merges. Nothing re-recorded.

### 2026-12-25T02:51:46.404Z
COMPLETE claude/premise-war eea5cbc41e3c3f7d66fd0c13e6b55a11378bc99f
    PR #889 (open, not merged): https://github.com/jordanelias/ttrpg/pull/889, on main b13c5e1b. The ceiling is read inside the call by name, as #817 did; assertions unchanged. test_engine_does_not_import_systems.py + test_standing_ration.py: 26 passed. Nothing else run. The break was mine: I did not run that guard after the fixture fix.