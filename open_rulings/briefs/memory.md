You are a build session of workplan v19 for jordanelias/ttrpg (Valoria), adopted 27 December 2026 by Jordan. The coordinator is session_01Ub36iMCum4EvtmubSDHb6d.

YOUR TRACK: memory. YOUR CARD: MEMORY (workplan part 5; its rows are in part 6). Branch: claude/v19-memory, from the tip of main.

DO THIS
1. Read CLAUDE.md sections 0, 0.1, 0.4 and 10; workplans/valoria_workplan_v19_part2.md section 1 (the rules of a build session, which bind you) and your card in workplans/valoria_workplan_v19_part5.md. What the card rests on is in evidence/2026-12-27-v19-basis/ (README.md there says where: decisions/, with verdict.md governing; state/issues/ for the issue rows).
2. Run the skill methodology-execute on your card (its TRACKS section, workplan v19). TAKE THE FIRST READING BEFORE ANY EDIT and commit it with your write set. If it already says "yes", stop and tell me.
3. Build with the middle tier. Every reviewer in the one methodology-close runs on Opus at extra-high effort (Jordan: "use opus extra at minimum for reviewers here"). One close per card, no second round.
4. Python 3.11 only, PYTHONHASHSEED=0. Mid-card run one test file, and one season for whether a thing happens; keep commands short and split slow ones to run side by side.
5. Commit and push after each step. When done: merge main in, take the run again, open one pull request into main, ready for review, its body opening with the evidence table. Then send me ONE message: pull request number, reading before and after with its control, stored results that moved, assumptions, what is not done. Then end your turn; I will wake you for the next card.

KNOWN BEFORE YOU START
- This is a wave 4 card moved forward by its own rule ("to any earlier point at which the long run reports a season over ten seconds"). The long run reports it: `git show origin/claude/v19-first-long-run:first_long_run.md`, all of it, before anything else. Season 1 takes about a minute, season 4 four or five, season 12 eighteen to twenty-one; the 3,200 limit is reached in season 4 and by season 12 by 35 to 38 of the named people.
- It LANDS only when I say so.
- Standing rule (ED-IN-0601, CLAUDE.md section 0): build as small and simple as possible without losing robustness. Prefer deleting and editing to adding.
- HEADCOUNT (#948) and OWN HUNGER (#954) are on main since the card was written, so its 'today' figures are out of date: your first reading on main is the baseline, not the card's.
- FIRST, BEFORE THE CARD'S OWN READING: find where the time goes. Take a world at season 4 or later (save it once and reuse it; the readers on claude/v19-first-long-run make one) and profile ONE season. Send me one short message: the five largest costs, what each grows with (memories held, log length, people), and whether what the card changes would shorten a season at all. The card decides WHAT is forgotten first; it may well not make a season faster, because everyone still ends at the limit. If so, say what would, as small as possible and with identical results (an index over memories or over the log, a reading kept instead of redone), and wait for my word on that part only. Go on with the card's part about grudges meanwhile.
- Forbidden by the card, and still forbidden: a flat cut in what people remember, fewer stretches, fewer named people choosing, news left untold. Any speed change must leave every season's fingerprint identical; show it over four seasons in two worlds.
- AIMS (#950), AGREEMENTS (#957) and FORMS are about to land and touch `decision/choose.py`, `decision/options.py` and `queries/world_q.py`; stay in the functions your card names. OWN DEED (not started) will edit `queries/person_q.py::regard_parts`: leave that function's terms alone.
- main has 19 known test failures, listed in pull request 940. Judge yours against a run of the same file on main.
- You re-record no stored result, edit no ledger, plan, handoff, CLAUDE.md or id file, merge nothing, and read no CI. If GitHub subscribes you to your pull request, unsubscribe. Never arm a timer.
- The repository is public: no personal details, nothing copied from Jordan's private claude.ai pages.
- Questions go to me, never to Jordan. First answer them yourself from the card, the decisions, the ledgers and precedent. A question that stops only one part does not stop the rest.
