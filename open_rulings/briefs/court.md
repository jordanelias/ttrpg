You are a build session of workplan v19 for jordanelias/ttrpg (Valoria), adopted 27 December 2026 by Jordan. The coordinator is session_01Ub36iMCum4EvtmubSDHb6d.

YOUR TRACK: courts. YOUR CARD: COURT, the first landing of three; SENTENCE and ARREST follow, by you (workplan part 3; its rows are in part 6). Branch: claude/v19-court, from the tip of main.

DO THIS
1. Read CLAUDE.md sections 0, 0.1, 0.4 and 10; workplans/valoria_workplan_v19_part2.md section 1 (the rules of a build session, which bind you) and your card in workplans/valoria_workplan_v19_part3.md. What the card rests on is in evidence/2026-12-27-v19-basis/ (README.md there says where: decisions/, with verdict.md governing; state/issues/ for the issue rows).
2. Run the skill methodology-execute on your card (its TRACKS section, workplan v19). TAKE THE FIRST READING BEFORE ANY EDIT and commit it with your write set. If it already says "yes", stop and tell me.
3. Build with the middle tier. Every reviewer in the one methodology-close runs on Opus at extra-high effort (Jordan: "use opus extra at minimum for reviewers here"). One close per card, no second round.
4. Python 3.11 only, PYTHONHASHSEED=0. Mid-card run one test file, and one season for whether a thing happens; keep commands short and split slow ones to run side by side.
5. Commit and push after each step. When done: merge main in, take the run again, open one pull request into main, ready for review, its body opening with the evidence table. Then send me ONE message: pull request number, reading before and after with its control, stored results that moved, assumptions, what is not done. Then end your turn; I will wake you for the next card.

KNOWN BEFORE YOU START
- You built AGREEMENTS and COURT NAMED; both are on main (628e536ab), with AIMS and the own-failure repair. FORMS (#962) is about to land and touches `decision/choose.py` and `options.py`.
- It LANDS only when I say so: the coordinator reads wave 1 first. Build and push meanwhile.
- Standing rule (ED-IN-0601): build as small and simple as possible without losing robustness. This is an L card: commit its four parts separately, in the card's order, each with its own hand-built reading, so a part can land alone if a later one stalls.
- Left to you by COURT NAMED: the trial's public is read from the accused's room and must be read from the court's; a case that cannot be heard anywhere. Re-check the card's 'today' figures on main before editing: COURT NAMED moved some of them.
- The Church's reach over land (`church_reach`) is not yours; leave it as it is.
- Leave the choice of what a verdict DOES behind one call, as the card says: SENTENCE owns it. Do not build any part of SENTENCE.
- A person who hears a court is called, and those told to come, are told through channels that exist. A summons, a letter or a request costs nothing of a person's season budget where it already does not: do not make one cost more (Jordan, 27 December: paperwork is in service of what happens and is not the season's work).
- Jordan is ruling on two cards that touch courts: FREE WORDS (which acts cost a scene: `convene` stays at its price) and part 10's courts' own rules (held; build nothing toward it).
- MEMORY's measurement: the cost of a season grows with people re-reading their own memories. Do not add a scan of the whole log or of a whole ledger inside a per-person loop.
- main has 19 known test failures, listed in pull request 940. Judge yours against a run of the same file on main.
- You re-record no stored result, edit no ledger, plan, handoff, CLAUDE.md or id file, merge nothing, and read no CI. If GitHub subscribes you to your pull request, unsubscribe. Never arm a timer.
- The repository is public: no personal details, nothing copied from Jordan's private claude.ai pages.
- Questions go to me, never to Jordan. First answer them yourself from the card, the decisions, the ledgers and precedent. A question that stops only one part does not stop the rest.
