### 2026-12-26T02:51:28.552Z
TASK (start): Repository /home/user/ttrpg (Valoria, a videogame design repo; the engine resolves everything, there is no GM; read CLAUDE.md §0, §0.06 and CURRENT.md). The owner asked, verbatim: "a robust series of stress tests/simulations of the engine in most current form such that it can be comprehensively critiqued across emergent narrative quality, gameplay possibilities, NERS and premises." You RUN the simulations and write up what happened. You do not judge: four Opus critics will read your files next and cannot see your reasoning, so the files must stand alone.

Which code: the branch claude/snapshot-sim-1798254000 on origin is being built now by another session (all finished work, merged or not). Write your harness first against origin/claude/days-spine (the most structurally different part), then `git fetch origin claude/snapshot-sim-1798254000` and, if it exists, run everything on it; if it still does not exist when your harness is ready, wait up to 30 minutes for it (check every few minutes), then fall back to days-spine and say so at the head of every file. Use your own `git worktree add --detach` under /tmp/claude-0/s/129124329607/scratchpad/sim/tree. Never check out or commit in /home/user/ttrpg, push nothing, no GitHub writes, no CI reads, no timers. A test run is using this machine: run only one simulation process until /tmp/claude-0/s/129124329607/scratchpad/int2.log ends with a pass/fail total line.

Write everything under /tmp/claude-0/s/129124329607/scratchpad/sim/. Wri

REPORT:
{"message": "Commit run: 99fcb21e (origin/claude/snapshot-sim-1798254000), detached worktree .../sim/tree, nothing committed or pushed. No town-feeding branch reached me.
All files are in /tmp/claude-0/s/129124329607/scratchpad/sim/ and each opens with its regeneration command; minutes per season ran from 1.5 to 19 under shared load.
- chronicle_seed0.md: seed 0, seasons 1-8 (of the 16-season run).
- chronicle_seed0_part2.md: seed 0, seasons 9-16; persons fall 100 to 61 (mostly town populations from season 8), seats with no holder rise to 19.
- chronicle_seed1.md: seed 1, 8 seasons.
- chronicle_seed2.md: seed 2, 8 seasons.
- chronicle_seed3.md: seed 3, only 2 seasons (stopped to free a processor).
- seat_king.md: the King, \"rule well\", 4 seasons; every offered row is in seat_data/king_offers.jsonl (picks made by a written rule, in all three).
- seat_duke.md: Magnus Vaynard, \"grab power\", 4 seasons.
- seat_copyist.md: Carin Vedel, \"settle a grudge\", 4 seasons; the game ran on without asking in 10 of 20 stretches.
- stress.md: determinism (hashes identical on repeats and across PYTHONHASHSEED), nobody acts, King killed, stores emptied, duchy starved, forced war, great offices vacated, grievance flood, forced and hand-built verbs, impossible states, 16 seasons.
- battles.md: mass battles (equal to ten to one, flanked, surrounded, one blow by blow), personal fights, social contests.
- metrics.md: verb totals and a per-run, per-season table.
- premises.md: 23 premise sentences with the smallest run and what happened (P5 uses an earlier 14 season-run sample, and says so).
- by_slice.md: one section per slice of audit_plan/map.py (per-verb counts, events, writes, cross-slice chains, stress, six directions); slices without verbs get what the runs can show. map.py leaves data/days.py and loop/post.py unassigned.
Crashes: no engine traceback or hung season in any run. `knot`, put through the rules by hand, raises `Unspecified` (20 of 20).
Also: a duellist killed on day 6 (starved-duchy run) still had 12 acts formed afterwards; those sampled were refused `act.ineligible`.
Mine, not the engine's: the first King-killed run failed on my harness bug (fixed, rerun); two hand-built battle scenarios passed 300 s on the loaded machine and I stopped them. All my processes have ended.
Stale numbers to know about: notes under by_slice.md's \"by direction\" headings are hand-written from the runs at the 5-8 season stage, with 16-season lines added; the computed tables there are current."}