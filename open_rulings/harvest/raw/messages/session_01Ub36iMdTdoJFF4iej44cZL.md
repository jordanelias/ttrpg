### 2026-12-24T05:48:06.971Z
STOPPED L1 May L1 move to engine/season/state/containment.py (and/or queries/person_q.py::belief_contradicts)? The hot spot is outside epistemic.py and witness.py, so nothing was changed, pushed or PR'd.
    
    Profile: `python -m cProfile -o base.prof -m engine.season.harness.aperture 1 --seeds 0` at main 806545a9; 326.6 s total (cProfile inflates it).
    In the two files: observers_for 4.7 s cum = 1.4% (recorded as about a fifth; now stale). loop/witness.py::witness 12.3 s cum = 3.8%, of which governors_of (world_q) 3.7 s. All own time in the two files 2.4 s = 0.7%. No edit there clears the 5% floor.
    Elsewhere, cum % (overlapping): deliberate 60.7; _believed_chance 27.0; questions_for 25.6; opening_set 24.3; person_q.belief_contradicts 17.5 (present_confidence 7.1, 49.5M calls, nearly all from it); containment.descendants 14.3 (own 25.9 s, top own time; callers gate._ground_reaches 30.2 s, world_q._subtree 15.6 s); containment.home_map 7.7 (nearly all via home_of).
    [ASSUMPTION] descendants and home_map look cacheable per barrier; I have not checked that their inputs hold still within one. Seeds 1 and 2 not profiled; no hash or wall comparison run, since nothing changed.

### 2026-12-24T06:25:20.174Z
L1 in progress, one question. Speed change done, hashes equal; wall 193.5-&gt;143.4 s (seed 0), 91.7-&gt;63.9 s (seed 1), seed 2 timing now. But engine/engine_params/oracle_pins.json lists the functions a no-act run executes, and I added/renamed some (containment._view, home_of_one, LedgerReader._rank), so `export_oracle_pins.py --check` will report drift (report-only in valoria_local, no CI line). The tool's own rule is that a mover re-runs --build in its commit. It is outside my named list: may I re-build and commit it? Without an answer by the time my tests finish I leave it and name it in the PR.

### 2026-12-24T07:15:46.822Z
COMPLETE L1 #783 7d336c105de142ae73558ed389708ce8429a667d
    Hashes equal at seeds 0,1,2; wall 193.5-&gt;143.4, 91.7-&gt;63.9, 129.1-&gt;89.0 s (a loaded second pair on the merged base: 16/30/32%). Covering tests: 20 failed, 1454 passed; the same 20 fail on main 029d83ed. oracle_pins.json not rebuilt (outside my list): --check already drifts on a registry on clean main, and this PR adds functions to its lists, so whoever re-pins should rebuild after it merges.

### 2026-12-24T07:28:41.088Z
COMPLETE L1 #785 a55e8fa233bf57506c3ae8dc4e7b18dd6ec563b1
    #783 was merged by Jordan at 07:16 UTC, before the pins rebuild you approved; #785 carries only oracle_pins.json. Against the same build on clean 6b6de71b only oracle.sha and slice1 function lists differ, so #783 moved no result on that base. Your 05:52 widening (practice, odds_of, queries/cache.py): I read it late and have NOT started it; practice was the largest own-time function left in my after-profile (17.9 of 249 s). Note #783 also edited place_of and LedgerReader methods, as callers/callees.