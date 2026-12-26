### 2026-12-24T05:29:59.763Z
TASK (start): Repository /home/user/ttrpg. A new workplan is about to be written that must let as many Claude Code sessions as possible build at once, using workplans/valoria_workplan_v16.md (with _part2 to _part5) as the example. Write ONE file: proposals/2026-12-24-coordination/03_planning_inputs.md. Do not commit, push or edit any other file.

Read: v16 (all parts) for its parallelism method; registers/handoffs/HANDOFF_IN.md's first rows and the relevant ledger rows for what went wrong when v16 ran (THE COUNT met 3 of 9; orchestration faults); skills/methodology-execute/SKILL.md; `git show origin/claude/bold-gauss-sswsdx:proposals/2026-12-24-next-plan.md` (a draft next plan, NOT adopted, an input only); engine/season/requirements.yaml.

Contents: (1) v16's mechanics for parallelism, each as a rule the new plan can copy, with the section cite: tracks, write sets, arrows, read-gates, id blocks, merge order, closes, the coordinator's duties, known-red list; (2) what failed or cost time when it ran, each with the evidence; (3) which mechanics to change given tens of sessions, a hard stop 26 hours out (2026-12-25 07:59 UTC), and sessions that run Sonnet; (4) what the draft next plan proposes: its tracks, order, stop rules, and where later rulings have overtaken it; (5) the nine requirements and where each stands. Cite everything; mark your own inferences as such. Write the head early and append. Return a receipt of under 25 lines.

REPORT:
{"message": "RECEIPT
Wrote /home/user/ttrpg/proposals/2026-12-24-coordination/03_planning_inputs.md (new, 272 lines): v16 rules with cites, run failures with evidence, proposed changes, draft-plan summary and what overtook it, the nine requirements. Not committed. No other file edited by me; untracked 01_ and 02_ there are not mine.
Spawned 0 agents. No tests written. Ran: register --requirements (met 3, partial 5, not met 1); test_boot_module.py (2 of 3 fail); ci_naming_check (clean).
Assumptions: all section 3 advice and time boxes are my inference, marked [I]. Sibling-session claims taken from 00_register.md are not re-run. That `gh pr merge` also fails on GraphQL is inferred from `gh pr view` returning 403. v16 parts 4 and 5 were only sampled.
Yours or Jordan's to decide (file section 3.5):
1. Where build sessions read the plan and the rulings: merge permission covers build PRs only, not the adoption or #768-#774.
2. Whether ED-IN-0502 (full methodology-close on every session PR) binds this run; imposing it mid-run coincided with an 11 h merge pause in v16.
3. methodology-execute's TRACKS section points at v16 by path; adopting a new plan must update it or briefs must carry the method.
4. With no timers, briefs must have sessions send_message you after each item, or nothing wakes the coordinator.
5. Timing: v16 took about 40 h to its last track PR and 53 h to THE COUNT; the plan should be ordered so that stopping partway leaves main usable.
"}