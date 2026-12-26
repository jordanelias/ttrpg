### 2026-12-24T05:41:12.622Z
TASK (start): Repository /home/user/ttrpg. You are collating the work of parallel design sessions for a later reconciliation by another model. Write ONE file: proposals/2026-12-24-coordination/05_content.md. Do not commit, push or edit any other file.

Source: `git fetch origin claude/hopeful-heisenberg-8v2k8d`, then `git show origin/claude/hopeful-heisenberg-8v2k8d:<path>` (head 79b578b13): proposals/2026-12-23-content-and-events/ parts 00 to 11. Read 00 to 04 in full and the rest as needed.

Contents, organised so a planner can turn it into parallel build tracks: (1) what is ruled by Jordan versus proposed versus assumed; (2) a table of every buildable piece: what it is, the data and code files it would add or change, whether it is mostly DATA/content (world, people, settlements, institutions, events, texts) or code, what it depends on (other pieces, the season/time model, the verb changes), size, whether it can be built without any further design decision; (3) pieces that several sessions could author in parallel without touching one another's files, with a proposed file split; (4) the open questions for Jordan and what each blocks; (5) places it appears to disagree with the verb work (branch claude/friendly-cannon-gku8qu, proposals/2026-12-23-verb-design/) or the time model (branch claude/quirky-davinci-5ti0g2, proposals/2026-12-23-season-time-model_part*.md). Do not add your own design. Write the head early and append. Return a receipt of under 20 lines.

REPORT:
{"message": "Wrote `/home/user/ttrpg/proposals/2026-12-24-coordination/05_content.md` (new, 185 lines): ruled/proposed/assumed; table of buildable pieces with files, data or code, dependencies, size and readiness; parallel file split; open questions Q1-Q13; 13 disagreements D1-D13 with the verb and time branches. Nothing committed; naming check clean; no tests written or run; no agents spawned.

Assumptions (stated in the file):
- Sizes, the \"ready\" column and the track split are my estimates, not the source's.
- Sources read: content 00-11 at 79b578b13; verb design at 562c3a578 (00, 02, 03, 05 read; 06, 07 searched); time model at e54c34d8e (parts 9, 11 read, 2 and 10 in part, others by heading).
- I opened `ED-IN-0517`, `ED-WR-0076..0079` and `0081` on the content branch; other rulings are as the source or `01_rulings.md` cite them. `0517`, `0077`, `0081` are not on `main`.

Needs your decision in reconciliation:
- D2: content makes `arrest` an order kind; the verb design lets only a `warrant` paper license arrest.
- D5: drawn cards (content) against threshold-called strife cards (time part 10), both in `tensions.yaml`.
- D4: three proposals write rows into `occasion_answers`, where only the first matching row counts.
- Unasked by the source: who holds the new offices when the cast is closed at 46 (`ED-WR-0011`).
- `rosters.yaml` takes rows from many pieces, so the split needs one integrator and a serial loader-schema step first.

Sibling files `04_operations.md` and `07_days_season_map.md` are also untracked in that directory; I did not touch them."}