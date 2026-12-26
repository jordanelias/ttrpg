### 2026-12-24T06:21:46.135Z
TASK (start): Repository /home/user/ttrpg. Apply these review fixes to workplans/valoria_workplan_v17_part5.md (and the two head edits named) exactly, then stop. No second review, no commit, no other change. "P5" is part 5, "HEAD" is workplans/valoria_workplan_v17.md; line numbers are approximate, match on the quoted text. Also edit part 2 where named (workplans/valoria_workplan_v17_part2.md).

1 Delete the RUN-2 card (P5:298-305). Add to P5 §9's table: `| Tracing why no act cites its prompt (H-1596 (1)) | PROMPTED is running and its card does this trace |`. In part 2 near :106 delete `; part 5's RUN-2, if it has reported`; near :108 replace `If RUN-2 has not reported, trace` with `Trace`.
2 INST-1: replace `The coordinator records the new reading against R-05.c.` with `The coordinator records both figures (play, build) against R-05.c and leaves it "no": the lost band of these verbs still writes nothing (verb_table.yaml, assign_troops writes_note).` Near P5:52 replace `INST-1: at this horizon all of them are from building the world, not from play` with `INST-1 separates build from play; it does not meet the condition`.
3 INST-3: replace the first sentence of its "Wrong if" with: `**Wrong if.** Pass the collected offers in as an argument, {(tick, person id): place}. Replay the planted world of the test above with ONE SeasonDriver d for both folds: extend w.log with each fold's Events, set d.act_of[e.id] = move for the hand-folded move, and collect the offers from withdrawals between the fol

REPORT:
{"message": "All 13 applied; nothing skipped. No tests written or run, no commit, no agents spawned.
Edited: workplans/valoria_workplan_v17_part5.md (untracked), _part2.md (RUN-2 mentions removed), v17.md (queue items 3 and 7), all under /home/user/ttrpg.
Item 5: all three test paths exist and are used as given. Item 11: the k=0..3 form also replaces the `NR%4==k` mention in the FINAL-1 to 4 row.
Assumed: backticks added around commands and identifiers in inserted text; \"the R-08.a row\" means READ-2's command row 2.
Left alone: the INST intro still says \"INST-2, INST-4 and INST-5 do not\" wait for L3, which sits oddly with the new order (2b follows INST-1; 5 follows L1).
Not mine: workplans/valoria_workplan_v17_part3.md also shows uncommitted changes in the shared tree; I did not touch it."}