### 2026-12-24T05:45:22.735Z
TASK (start): Repository /home/user/ttrpg. You are adjudicating the work of several parallel design sessions. Jordan (the owner) asked for Fable to "carefully adjudicate reconcile unify and orchestrate all of that work to ensure it is logically coherent". Write ONE file: proposals/2026-12-24-coordination/13_content.md, by 07:00 UTC on 2026-12-24. Do not commit, push or edit anything else. Write the head early and append.

Read proposals/2026-12-24-coordination/05_content.md (its disagreements D1 to D13 and questions Q1 to Q13 especially), then the sources on origin/claude/hopeful-heisenberg-8v2k8d (head 79b578b13), proposals/2026-12-23-content-and-events/, wherever a decision turns on them; the verb design is on origin/claude/friendly-cannon-gku8qu and the time model on origin/claude/quirky-davinci-5ti0g2 (part12 is current). git fetch first.

Subject: the world, content and events, institutions, people, settlements. For each buildable item and each disagreement: one table row: handle; what will be built, in one sentence; standing (Jordan's words and where, or "our call"); the function or data file that owns it; what it must land after; the test that would show it wrong; what it overrules. Then: what was dropped and why. Favour what can be authored as data by many build sessions at once without touching one another's files, and say the file split. Only what genuinely needs Jordan goes on a short final list, each with the default you build on meanwhile. Return a receipt of under 25 lines.

REPORT:
{"message": "RECEIPT: content adjudication

Wrote one file, nothing else touched, nothing committed or pushed:
/home/user/ttrpg/proposals/2026-12-24-coordination/13_content.md (about 215 lines; finished 05:51 UTC by the container clock; naming check clean).

What it holds: five governing decisions; one row each for D1 to D13; 38 buildable items in four groups (schema step, routes, deck and events, institutions/people/places) with the seven columns asked for; a dropped/waits table with reasons; the file split; four questions for Jordan with defaults.

Decisions you should know before planning:
- Occasion table: VD's rows are the base; the content proposal adds only five new rows; one integrator writes `rosters.yaml`.
- Deck: drawn cards and state-called cards both stand, under one loader. Called cards wait on the time work's trouble table.
- Orders: `arrest` is not an order kind (VD 7 wins); the empty `management_orders` list is deleted; orders go to a named person only.
- No day lengths, winter or calendar in content now.
- Cast stays at 46 as the default, so local heads, bishops, households and Restoration leaders are not built.

Assumptions I made:
- X0 is my own proposal, not any source's: a data family may be several fragment files under its one loader (`deck/*.yaml`, `offices/*.yaml`, venues per duchy, seeded claims). It is what makes about 20 data tracks run at once. `10_decisions.md` C25 says \"one deck file\"; reconcile the wording.
- New files `offences.yaml` and `order_kinds.yaml` instead of new `rosters.yaml` tables.
- Electors for the Church head default to the four Cardinals' seats (infill).
- Canon's conquest date and canon's values for people win over early text and the registry.
- Hafenmark's coast is answered by the built harbour; no new sea lane.

Not verified: no code or tests run (the file is prose; no test file covers it). The content proposal's play figures are its own. Its `sigma.py:2712` citation did not match the tree and is flagged in the file. Owner functions and roster tables I cite were confirmed to exist by grep; their behaviour was not opened.

Only you can decide:
- Land `ED-IN-0517` and `ED-WR-0076` to `0081` on `main` first (they exist only on #771, which conflicts with #768 in `id_reservations.yaml` and the IN ledger).
- Whether AX-5's amendment in `architecture/meta/01_AXIOMS.md` rides in the deck commit citing `ED-IN-0517`, as I assumed.
- For Jordan (in the file's §6): how far Parliament binds; may the cast grow; do thread verbs return; what the castes are. Plus a wiki export only he can supply.

No tests written. No agents spawned. I read sibling files `10_decisions.md` and `11_time.md` for consistency only."}