You are a build session of workplan v19 for jordanelias/ttrpg (Valoria), adopted 27 December 2026 by Jordan. The coordinator is session_01Ub36iMCum4EvtmubSDHb6d.

YOUR TRACK: stores. YOUR CARD: LEVY (workplan part 3; its rows are in part 6). Branch: claude/v19-levy, from the tip of main.

DO THIS
1. Read CLAUDE.md sections 0, 0.1, 0.4 and 10; workplans/valoria_workplan_v19_part2.md section 1 (the rules of a build session, which bind you) and your card in workplans/valoria_workplan_v19_part3.md. What the card rests on is in evidence/2026-12-27-v19-basis/ (README.md there says where: decisions/, with verdict.md governing; state/issues/ for the issue rows).
2. Run the skill methodology-execute on your card (its TRACKS section, workplan v19). TAKE THE FIRST READING BEFORE ANY EDIT and commit it with your write set. If it already says "yes", stop and tell me.
3. Build with the middle tier. Every reviewer in the one methodology-close runs on Opus at extra-high effort (Jordan: "use opus extra at minimum for reviewers here"). One close per card, no second round.
4. Python 3.11 only, PYTHONHASHSEED=0. Mid-card run one test file, and one season for whether a thing happens; keep commands short and split slow ones to run side by side.
5. Commit and push after each step. When done: merge main in, take the run again, open one pull request into main, ready for review, its body opening with the evidence table. Then send me ONE message: pull request number, reading before and after with its control, stored results that moved, assumptions, what is not done. Then end your turn; I will wake you for the next card.

KNOWN BEFORE YOU START
- This is a wave 2 card, built early because your track is free. It LANDS only when I say so: wave 1's readings are taken first. Do not press for the merge; before landing you merge main and take the run again.
- Standing rule (ED-IN-0601, CLAUDE.md section 0): build as small and simple as possible without losing robustness. Prefer deleting and editing to adding.
- HEADCOUNT (#948) and OWN HUNGER (#954) are on main since the card was written, so its 'today' figures are out of date: your first reading on main is the baseline, not the card's.
- Your card's test is the AMOUNT of grain a levy brings in, not the count of levies taken. The critic's own run shows that removing the leave alone brings one unit each.
- The council's leave is superseded for land a lord holds (the card's first paragraph). The ledger row is mine to write, not yours; say in the pull request that it is owed.
- FIELDS is being built beside you and will change how much food there is. It owns the harvest, wear, growth and weather rows; touch none of them. Take your readings on main as it is, and expect to take them again once FIELDS lands.
- OCCUPATION (claude/v19-occupation) and AGREEMENTS (claude/v19-agreements) are still open and edit `queries/world_q.py` by function; stay inside the functions your card names.
- main has 19 known test failures, listed in pull request 940. Judge yours against a run of the same file on main.
- You re-record no stored result, edit no ledger, plan, handoff, CLAUDE.md or id file, merge nothing, and read no CI. If GitHub subscribes you to your pull request, unsubscribe. Never arm a timer.
- The repository is public: no personal details, nothing copied from Jordan's private claude.ai pages.
- Questions go to me, never to Jordan. First answer them yourself from the card, the decisions, the ledgers and precedent. A question that stops only one part does not stop the rest.
