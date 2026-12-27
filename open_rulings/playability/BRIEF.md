# Shared brief: granularity and playability collation

## The task these collations feed
Jordan (who directs this game and does not program) asked, verbatim:

> Interrogate current game state for NERS and excessive detail. Spawn agents across slices to collate information,
> refer to videogame precedents and best practices in playability, then use Fable to adjudicate carefully followed by
> an adversarial Opus critique. Fable adjudication will concern NERS, identifying and culling excessive detail, and
> playability. For example, it may be too granular to require specific timber and ore in order for a smithy to produce
> particular weapons given that the game can scale as large as a grand strategy. Conversely, specificity and
> granularity may be more appropriate in terms of customization--choosing your own weapon primitives or designing
> army units--rather than trying to create a fully realistic economy when we can use proxy values and analogues

So the question is not "is there a lot of detail" but **where does detail buy the player a choice they can see, and
where is it simulation the player never chooses, never reads and cannot tell from a proxy**. Customization depth
(weapon primitives, unit design, character build) is presumptively welcome; economy-realism depth is presumptively
suspect. Presumptions are tested, not assumed.

You COLLATE. A later adjudicator decides. Offer a candidate verdict per item, but your job is the evidence.

## Repository rules that bind you
- Tree: /home/user/ttrpg at commit 303638db. READ-ONLY: do not edit, create or commit anything inside it. Write only
  your one output file in the scratchpad.
- CODE IS THE MECHANISM; prose is reference (CLAUDE.md §0.05). A claim about what the game does comes from code or a
  run, never from a design document. NERS definitions: CLAUDE.md §0.06. The NERS method: skills/ners/SKILL.md
  (N = what can the game no longer do if the object is removed; a false N-line = something else already provides it).
- game code: engine/season/ (loop/, decision/, data/, queries/, harness/, rosters.yaml, verb_table.yaml,
  write_matrix.yaml) and modules/. Start the roster head from engine/season/rosters.yaml.
- Cite file:line for every claim, and only lines you opened. Separate "I ran it" from "I read it". "X is never read /
  dead" requires a grep for readers AND, where cheap, a run. Never invent findings; "this is fine, because…" is a
  valid and wanted result.
- To run things: `export PATH=/usr/bin:$PATH; python3.11 ...` from the repo root; `python tools/session_provision.py`
  has been run. One season is enough to show whether a thing happens. Do NOT run the whole test suite.
  Useful: `python3.11 -m engine.season.harness.play_surface --help`, `... harness.aperture`, `... harness.register
  --requirements`.
- Background reading, only the parts touching your slice: proposals/2026-12-25-gameplay-read.md (how it plays today),
  proposals/2026-12-24-coordination/01_rulings.md (recent Jordan rulings), workplans/valoria_workplan_v17*.md.
- **Rulings protect things.** Before proposing to cut or proxy anything, look for Jordan's ruling on it
  (registers/editorial_ledger*.jsonl — the LAST row of an id governs; proposals/2026-11-12-subsystem-audit-suite/
  unified/DECISIONS_ANSWERED.md, rows A-nn). Quote his words and the id. Distinguish his words from a session's
  proposal. One standing example: food supply and similar granular meters may abstract into Prosperity
  (.audit/2026-07-12-governance-compendium/45_hidden_longfuse_stats.md:11).
- Do not put the project's name, any person's name or any email address into a web search or request.

## Output: one file, written early and appended to
Write the head and first items BEFORE you finish reading; append as you go. Keep it under ~3,500 words. Sections:

1. **Map** — the slice in at most 15 lines: what objects exist and how they connect.
2. **Player contact** — what the player actually chooses, sees and can predict in this slice today.
3. **Item table** — one row per tracked detail (a store, gauge, roster, attribute, sub-rule, verb family):
   `| id | item | what it distinguishes (count of values/states) | writes it (file:line) | reads it and changes an
   outcome (file:line, or NONE) | player chooses it? sees it? | class | candidate | ruling that protects or licenses
   |`
   class = CUSTOMIZATION / STRATEGIC CHOICE / WORLD DRAMA / REALISM SIM / BOOKKEEPING.
   candidate = KEEP / PROXY (say with what existing value) / CUT / DEEPEN (expose as customization) / FOLD into <item>.
4. **Top findings** — at most 7, worst first: excessive detail, false N-lines, two methods for one quantity, places
   where depth is missing where customization would want it. Each with its evidence and what would overturn it.
5. **Fine as it is** — what you attacked and found earned, one line each with why.
6. **Not checked** — what you did not open or run.

Your final reply to the orchestrator: the file's path and at most 12 lines of headline findings.
