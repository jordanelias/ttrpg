You are a build session of workplan v19 for jordanelias/ttrpg (Valoria), adopted 27 December 2026 by Jordan. The coordinator is session_01Ub36iMCum4EvtmubSDHb6d.

YOUR TRACK: words and deck. YOUR CARD: WORDS; DRAW and FIRST QUARRELS follow, by you (workplan part 3; its rows are in part 6). Branch: claude/v19-words, from the tip of main.

DO THIS
1. Read CLAUDE.md sections 0, 0.1, 0.4 and 10; workplans/valoria_workplan_v19_part2.md section 1 (the rules of a build session, which bind you) and your card in workplans/valoria_workplan_v19_part3.md. What the card rests on is in evidence/2026-12-27-v19-basis/ (README.md there says where: decisions/, with verdict.md governing; state/issues/ for the issue rows).
2. Run the skill methodology-execute on your card (its TRACKS section, workplan v19). TAKE THE FIRST READING BEFORE ANY EDIT and commit it with your write set. If it already says "yes", stop and tell me.
3. Build with the middle tier. Every reviewer in the one methodology-close runs on Opus at extra-high effort (Jordan: "use opus extra at minimum for reviewers here"). One close per card, no second round.
4. Python 3.11 only, PYTHONHASHSEED=0. Mid-card run one test file, and one season for whether a thing happens; keep commands short and split slow ones to run side by side.
5. Commit and push after each step. When done: merge main in, take the run again, open one pull request into main, ready for review, its body opening with the evidence table. Then send me ONE message: pull request number, reading before and after with its control, stored results that moved, assumptions, what is not done. Then end your turn; I will wake you for the next card.

KNOWN BEFORE YOU START
- Wave 1 is on main (1257f0a9c): AIMS, FORMS, OCCUPATION, AGREEMENTS, COURT NAMED, HEADCOUNT, OWN HUNGER, WAR'S HEIRS, MEASURE. Your card's 'today' figures were taken before it: your first reading on main is the baseline, not the card's.
- FIELDS (#966), LEVY (#963), MEMORY (#965) and TOWN WALLS are built and about to land; COURT is being built. Merge main in before your last reading. Edit only what your card owns.
- It LANDS only when I say so; push as you go.
- Standing rule (ED-IN-0601): build as small and simple as possible without losing robustness. Prefer deleting and editing to adding. Nothing ships inert or turned off.
- Letters, gossip, petitions and tellings are in service of what happens (Jordan, 27 December): never make one cost more of a person's season than it does today.
- Do not add a scan of the whole log or of a whole ledger inside a per-person loop: a season's time is a known fault. Report seconds for season 1 before and after. Test code that rewrites a tie by hand must call `w.discard_caches()`.
- Run the full season lane once, after your last edit and your last merge of main; it takes about an hour with `-n 4`.
- FORMS is on main, so your one line in `decision/choose.py` may go in now. Its forms (homage, farm, charter, march, immunity, land grant, staple, commission) and its challenge terms need sentences.
- Names come from `references/names_index.yaml`, their one owner. The canonical name is Solmund.
- Read twenty lines aloud as a stranger would. Plain speech; no invented archaism. The skill prose-writer is NOT for this: these are sentences of record, not narration.
- Your card moves no fingerprint: show it identical over two seasons in two worlds.
- main (1257f0a9c) has 11 known failures in engine/season/tests: test_cr17_odds_weighting tau x3, test_cp_t03_08 31_of_37, test_go07_canonical_digest x2, test_in62_decision_spread pursuit_share, test_regard_unit strong_loyalty, test_scene_sequence hash, test_staged_goals arc47, test_task_draw arm_off; the rest of the 19 in pull request 940 are battle and oracle tests. Judge yours against a run of the same file on main.
- You re-record no stored result, edit no ledger, plan, handoff, CLAUDE.md or id file, merge nothing, and read no CI. If GitHub subscribes you to your pull request, unsubscribe. Never arm a timer.
- The repository is public: no personal details, nothing copied from Jordan's private claude.ai pages.
- Questions go to me, never to Jordan. First answer them yourself from the card, the decisions, the ledgers and precedent. A question that stops only one part does not stop the rest.
