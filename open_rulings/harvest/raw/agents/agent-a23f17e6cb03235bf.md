### 2026-12-25T04:20:10.034Z
TASK (start): The repository owner of jordanelias/ttrpg asks: "why are there so many idle sessions that opened up over past 24 hours? why aren't they completing?" Gather the facts. Change nothing: no archiving, no renaming, no messages, no pushes. Tools: claude-code-remote list_sessions and get_session (load with ToolSearch); GitHub only via `gh api` REST.

List every session created on or after 2026-12-24T00:00Z that is not archived (list_sessions limit 100, page with after_id). For each, get its title, whether it is running or idle, and why it is still open, from task_summary / post_turn_summary / needs_action (use get_session or list_events only where the list row does not say). Put each idle one in exactly one group:
 A. finished its task; its work is merged into main (so it only needs closing);
 B. finished, but its work is in an open or held PR or unmerged branch;
 C. stopped waiting on a question to the owner (quote the question in under 15 words);
 D. stopped waiting on another card or PR to merge, and that blocker is NOW merged (name the card still to build);
 E. stopped waiting on a blocker that is still not merged;
 F. a session not started by the coordination round (e.g. the owner's own earlier design sessions);
 G. anything else (say what).
Also say how many are currently running.
The coordinator is session_01Ub36iMCum4EvtmubSDHb6d.

Also check: in `git fetch origin claude/fable-next-steps` then `git show FETCH_HEAD:workplans/valoria_workplan_v18.md` and `..._part2.md`, whethe

REPORT:
{"message": "34 unarchived sessions since 12-24: 9 running, 25 idle (listed about 04:20 UTC 12-25). Why they stay: idle means the turn ended; nothing closes a session until someone archives it, and CLAUDE.md §11 bars self-wake, so a cleared blocker restarts nothing.
IDLE: A=2 · B=8 · C=4 · D=5 · E=3 · F=1 · G=2.
RUNNING (9): coordinator; v18 READ/A, WAR/1, FOOD/1, INST/1; Research run 16; Fable PR audit; Fable audit meta-analysis; DAYS-CORE (#813, HOLD).
Don't archive yet: \"draw and card effects\" holds an unpushed DRW-3 commit that exists only in its container.
#890/891/892 merged at 04:21, after my first pass; the groups below reflect that.
- v17 law, orders, knowledge — A — #890 merged; CLM-1/3 never built, no blocker stated
- v17 ORDERS — A — #875 merged; ORD-1 unbuilt (no order record says its kind)
- Fable next steps — B — v18 plan in #893, open, PROPOSED; six questions left for owner
- Premise check: ninety-day season — B — fix #887 is on days-spine, not main; also asked 5 questions
- Premise check: offers — B — #873 open, held out on a failing test
- v17 draw and card effects — B — #891 merged; DRW-3 unpushed; DEC-4 not built
- v17 PROMPTS — B — #863 open; coordinator chose not to merge
- v17 REFUSE — B — #896 open; its full local suite was still running at 03:54
- v17 ARMY — B — #894 open; ARMY/4 held
- NAM-1 names — B — #801 open, awaiting coordinator merge
- v17 DAYS-WORK — C — \"When two armies' roads cross: meet and fight, leave garrison, or stand?\"
- v17 DAYS-ANSWER — C — \"Should every office holder be out of reach of a passing word?\"
- v17 DAYS-ROADS — C — \"May an office holder be killed in a duel during the first season?\"
- v17 ARCH — C — \"Do you approve the new wording in PR #775…?\"
- v17 NOTICE — D — build NOTICE/4; BONDS/4 merged (#852)
- v17 COURTS — D — build COURTS/2; its card's blockers (REFUSE/1, COURTS/1, OFFER/1) are merged; my inference, its last reply only reports #839
- v17 GOODS — D — build GOODS/4; GOODS/1 merged, but the card also needs a workshop built in play (not checked)
- v17 OFFER — D — build OFFER/4 (NOTICE/1, LAW-2 merged); exchange part still waits on #896; a dropped `conceal` change sits on claude/offer-3
- v17 people, aims, seats — D (uncertain) — build SEA-3; #892 merged; its listed blockers are merged, but it cites \"another session's change\" without naming it
- v17 WAR — E — WAR/3, WAR/4 need ARMY/4, which is held
- v17 DAYS-DATA — E — last item waits for the days core (#813 open)
- PAR-1 Parliament — E — #799 held until VD 8 lands (v18 folds this into COUNCIL/2)
- Research session logs audit — F — owner's own (guidebook repo); its subagents were still working at 04:20
- Test runner 1 — G — helper, waiting for the next RUN message
- Test runner 2 — G — helper, waiting for the next RUN message
v18 COVERAGE (searched by ID and subject, not a full read):
- ORD-1: JUSTICE/3 (which may delete the order-kind list instead).
- COURTS/4: COUNCIL/3, sentence part only.
- Not carried: NOTICE/4, GOODS/4, COURTS/2, SEA-3, KNW-1, DRW-3, CLM-1, CLM-3.
- Not carried: COURTS/3 (COUNCIL/1 touches the same code, not the departed accused); CRT-2 (COUNCIL/3 covers court form only, not notice of the date).
- Not carried: v17 WAR/3 (sieges) and WAR/4 (march needs men). v18 reuses both IDs for different work (soldiers hold ground; beaten commander can be hurt).
- v18 §9 says each still-open v17 card must be on a card, in §8, or dropped with a reason at adoption; §8 names none of these.
I changed nothing on sessions or GitHub."}