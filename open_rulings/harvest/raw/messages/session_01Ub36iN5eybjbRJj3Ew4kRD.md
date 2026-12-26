### 2026-12-26T00:22:09.263Z
REPORT LAND/2, work continuing. #915 is merged with main on claude/land-2. The reviewer's reading of `forgive` does not hold in play.
    
    Measured on that merge: seeds 0 to 2, four seasons, python 3.11, 13 attempts, all failed.
    - In none of the 13 did the person hold both a grudge and a judged wrong against the same man, so counting a wrong once is correct but changes none of these rolls.
    - `grievance_step` alone cannot meet the 80%. The heaviest grudge seen (4.0, p_npc_071 against p_npc_021) fails 79 to 85% even at step 0.
    - What does it: the `rank_gap` term (`rank_step` 0.25 x the ranks the forgiven man stands above the forgiver, 4 to 7 in all 13 rolls). A small wrong (0.1) by a man six ranks up fails 85%; the same wrong with no rank gap fails 64%.
    
    What I am building inside the card: a wrong counted once, and `grievance_step` 0.25, the largest value in H-1262's own sweep at which the heaviest grudge, rank set aside, fails no more than 80% (78.7% at the usual pool). I fixed that rule before running it, and will report whether the proof passes, without tuning.
    
    Question: may forgiveness stop reading `rank_gap`? Letting go of your own grudge is private and nobody opposes it, but the change is in `contest_input`, outside my write set, so I am not making it unless you say so.

### 2026-12-26T02:47:21.868Z
COMPLETE: LAND/2 is PR #928 (claude/land-2, head 6f07f30a, base main 4c12e344), ready for review, not merged. It carries #915 whole, supersedes it, and makes #873 redundant. I closed neither.
    
    WHAT CHANGED FOR A PLAYER
    - You can be forgiven. Two seasons, seeds 0/1/2: main 0 of 7 attempts succeed; here 3 of 9, one per seed. Four seasons pooled: 10 attempts, 3 succeed (one in part), 7 fail. Your proof is met.
    - Behaviour change: rank no longer makes forgiving harder (your decision; tagged as an assumption Jordan may revert).
    - No bargains with, or journeys after, people you have heard are dead; a dead asker's question no longer holds you. An accord on terms already sworn counts from acceptance, and only if its paper reached you. Plus everything in #915's own table.
    
    TESTS
    Six suites (without shipped_pin): 3913 passed, 6 failed. The same six fail on main with the same messages. test_task_draw.py at 353c19b7, one commit before the head: 9 pass, 1 fails (the arm-off hash, already red on main). The two-bands test passes, but it does not judge forgive: 9 tries, under its floor of 10. Not run: the other stored-hash tests, tests/valoria in full.
    
    STORED VALUES MOVED, none re-recorded
    - Season hash (arc, seed 0, 2 seasons): be653023a10cf91506e10804f2c77778 -&gt; f027c0eecf4fe4bec7765382f7d5382d. Movers: #915's fixes, the wrong counted once, grievance_step 0.5 -&gt; 0.25, no rank on forgive, the accord and sought-person fixes.
    - The oracle pin on season_registries.json drifts; the season lane caps need raising for the new tests.
    
    FOR JORDAN
    1. The 80% ceiling is not met for the heaviest grudge at pool 7: 85% fail (79% at pool 8). The median grudge fails 66%. I did not tune further.
    2. "Often for a small wrong" is not delivered: 34% forgiven for a small grudge, 25% for a heavy one, 150 draws each.
    3. Whether forgiveness should ignore rank.
    4. #915's five held-back items, unchanged.
    
    Process deviation: the close had no separate cross-examiner; I checked the two reviewers' findings against the code myself.

### 2026-12-26T03:20:41.998Z
COMPLETE: Jordan's forgiveness ruling is PR #930 (claude/forgive-small, head 58f8ad0e), against main, not merged. Merge it AFTER your wave-1 branch: it starts from 844bc2d9. I did not push to your branch.
    
    FOR A PLAYER (seeds 0 to 7, four seasons, before -&gt; after)
    - Small wrongs forgiven: 4 of 16 attempts -&gt; 14 of 17. Odds over the attempts made: 42% -&gt; 67%.
    - Heavy wrongs: 4 of 12 -&gt; 6 of 12. Odds 28% -&gt; 38%, still harder than small ones. I aimed at no figure for these.
    - "Forgiven" includes in part (half the wrong stays): 8 of the 14 small ones. Outright, small: odds 27% -&gt; 52%.
    - The worst attempt seen fails 78% (was 85%), so the 80% ceiling now holds for every attempt seen.
    - Narrow sample: 13 of the 17 small attempts are one person's; all 12 heavy ones are another's.
    
    HOW: a wrong of no size already failed 64% for a typical forgiver, so the weight of the grudge alone could not do it. forgive is now "plain" (was "routine"); the person forgiven brings no opposition (their dislike still weighs); grievance_step 0.25 -&gt; 0.5.
    
    RECORDED: ED-SC-0097 (next_free 97 -&gt; 98) and H-1262. The new test fails on the old odds (48 of 120).
    
    TESTS: social-contest lane 512 passed, 1 xfailed; the other season files on forgiveness or difficulty, 525 passed; no failures. These ran one commit before the review's corrections; after those, the three covering files pass and the season hash is unchanged. One Opus xhigh review: no wrong figure, no fault affecting play; corrections applied. Not run: stored-hash tests, tests/valoria outside the lane.
    
    STORED VALUES MOVED, not re-recorded: season hash 7c8f8fffad9031ac0d7ac35412231dff -&gt; 2dee2bec8ed3af5898fbd578a6c661d5; the oracle pin on season_registries.json; one more test for the lane caps.
    
    SETTLED HERE, tagged as assumptions, nothing waiting on Jordan: a small wrong is one under one stance step. Those met in play ran 0.01 to 0.53, the heavy ones 2.0 and 4.0, nothing between, so any line in that gap gives the same result.
    
    OF #928's OPEN POINTS: the 80% ceiling and "often for a small wrong" are closed by this. Rank in forgiveness: I recommend leaving it ignored. Putting it back would again raise the odds of failure for wrongs by people of high seat, against this ruling.