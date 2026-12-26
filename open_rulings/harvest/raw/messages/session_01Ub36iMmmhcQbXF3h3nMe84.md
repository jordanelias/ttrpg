### 2026-12-25T01:22:38.949Z
COMPLETE claude/premise-days 4808f98439ee2a22fc5f6e07ca1e92cfc6d7f1e3
    PR into claude/days-spine (not merged): https://github.com/jordanelias/ttrpg/pull/887
    
    Premise check of the season in days. Built realm, seeds 0 and 1, two seasons each; numbers below are from spine 673c0298 unless said. M.D5/D7/D10 arrived mid-run and got a shorter pass.
    
    VERDICTS
    - One thing at a time: HOLDS. No two ordinary scenes of one person overlap. Only meeting, writing, or answering beside long work, which lengthens the work. A 3-day meeting or sitting takes effect on its first day.
    - Travel takes days: HOLDS. But a bad roll adds a leg, and that is most journeys (30 of 45 arrivals late at seed 0, 36 of 62 at seed 1). It reads as "usually late".
    - Letters and orders: HOLD. No order answered before it arrived (e.g. written day 36, arrived 45, refused 73, giver learned 85).
    - An accusation is answered within the season: DOES NOT HOLD in play. 0 determinations in 4 seasons; already on the books as H-1601.
    - Work and building: HOLD (lands on its last day, or later when other days are fitted beside it).
    - Courts sit on a day: the set day fires in season; no court was seen to decide anything (same H-1601).
    - News only between people in reach: DOES NOT HOLD. 3,564 of 18,347 first hearings (seed 0, season 0) came sooner than a rider could carry them, nearly all by the public "reach" route (offices lost, commitments ended, war declared). Strangers across the realm hear of a revocation before the person written to. Still so on the M.D7 head.
    - Several callers, a day about a place, the player's calendar, war by day: their tests pass; war by day also showed nobody marching doing anything else and armies arriving days later. The calendar was checked by its tests only.
    
    FIXED (one)
    A covenant rolled Success or better held a face-to-face negotiation even with the other side in another town or on a road (4 of 18 such covenants; 0 after). The paper is still drawn; the sitting is held only where the two are together. Changes: those covenants now produce no exchanges or acceptance claims; seed 0 one-season hash moves 8ae5aabc... -&gt; 480fe966... (acts, events, deaths unchanged). No stored hash re-recorded.
    
    TESTS on the merged head: 35 season test files, 724 passed, 3 failed (w15 report artifact, task_draw pin, cp_t03_04_arms), all 3 also fail on the spine alone. After the last spine merge, 7 of the files re-run: 70 passed. tests/valoria whole suite NOT run; freshness_gate, validate_ed_citations and export_oracle_pins --check fail on the spine too.
    
    NOT FIXED / DO THE 21:00 OBSERVATIONS FOLLOW?
    - Ninefold acts: follows from five choosing times and days.
    - Deaths: every one is an accepted duel. More acts give more duels; no premise makes a duel deadlier. A wounded person can accept a new duel the next day, and can conspire with the opponent in the same meeting (the fight is fought after the day's other acts).
    - Season 2 cost: not a premise matter; the log about doubles each season. Not profiled.
    - Armies passing: already with Jordan.
    - People keep asking after people who are not there (185 of 199 interviews at seed 0), now at a day each. main also refuses most.
    
    QUESTIONS FOR JORDAN
    1. Should public news (offices, oaths, war) travel at a rider's pace? Now it is instant realm-wide; the days design says "other news keeps the reach it has". Making it travel is truer to the roads, and slows what rulers can react to.
    2. Is a covenant a meeting, or a paper that may be drawn up while the other side is away? Seed 0: 32 of 101 were rolled with the other side elsewhere. A-21 says "covenants stay in person", but peace by envoy (PR 852) needs drawing up apart, so I did not refuse it.
    3. The same gap on knot, interrogate and arrest (nothing asks that the other be there). Read from the rows, not run.
    4. A drawn or lost army is back where it started the same day, no road home. Should the return take days?
    5. (Tuning) Should most journeys really run a leg late?
    
    Note for whoever merges PR 852: it does not collide with this fix (drafting is unchanged).