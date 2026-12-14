# Evidence: state of the union, 2026-12-14

**What this is.** A one-time audit of the month 2026-11-14 to 2026-12-14: what landed and how the batches interact, where the 571 registered gaps stand against workplan v14, what is inert, off, dead or waiting, a premise-check of each subsystem, and a survey of architecture, practices and gameplay. Read `00_ADDRESS.md` first; every other file is the evidence behind it.

**Standing.** Reference only (CLAUDE.md §0.05): it feeds no tool, test or gate, and creates no queue. It is kept by Jordan's ruling of 2026-12-14 ("Overrule Claude.md"; the exception is written on the §0 exception line of CLAUDE.md and in `ED-IN-0409`). It dies when the next such audit replaces it, or when the plan it reviews (v14) is expunged. It is a snapshot at `main` `81e389745`; re-run the instruments before citing any figure.

## Files

| file | holds |
|---|---|
| `01_RECONCILED_PLAN.md`, `decisions.md`, `analysis_fable.md` | the adjudication (Opus, ten decisions), the realm-start analysis and plan (Fable), and their reconciliation into one sequence |
| `fable_rewrite.md` | Fable's test of the 'spinning wheels' diagnosis against THE NINE, narrative, arcs and gameplay, and its nine-slice rewrite of the workplan (nothing applied) |
| `godot_decision.md` | Opus's adjudication of whether to port everything to Godot/GDScript now (it reads `jordanelias/valoria-game`, attached read-only for the purpose); nothing applied |
| `00_ADDRESS.md` | the synthesis: verdict, batches in union, gap triage, inert/dead/waiting, premise-checks, architecture and practices, gameplay, decisions needed |
| `batch_cards_1..4_*.md` | one card per batch or work item for four date windows (67 cards) |
| `gap_triage_1..4.md` | a verdict for each of the 571 rows of `engine/season/hole_register.yaml`, in four slices |
| `trace_verbs.md`, `trace_state.md`, `trace_settings.md`, `trace_modules.md` | input/output traces: what is live, inert, dead or waiting, with the named holder |
| `deletion_candidates.md` | the delete-candidate rows of the four traces, extracted mechanically; none deleted |
| `premise_*.md` (nine) | one premise-check per subsystem (`.claude/skills/premise-check`, SLICE scope) |
| `survey_architecture.md`, `survey_practices.md`, `survey_gameplay.md` | the three surveys |

## How it was made

Commits and ledger rows were extracted by script (`git log --since=2026-11-14 --numstat`; rows of `registers/editorial_ledger*.jsonl` dated in the window; hub files = files touched by six or more batch handles). The gap register was joined to the plan by a script that matched row ids to batch headings in `workplans/*.md`; 380 of the 571 ids appear in no workplan, so the verdicts are judgments, made by four agents reading the full rows. 24 read-only agents then produced the cards, triage, traces, premise-checks and surveys; none edited the repository. The synthesis in `00_ADDRESS.md` is the orchestrating session's. Afterwards, at Jordan's direction, an Opus agent adjudicated the open decisions on his behalf (`decisions.md`; it re-ran the failing tests and the golden-modes check), a Fable agent analysed why mechanisms never start in a realm (`analysis_fable.md`), and the orchestrating session reconciled the two (`01_RECONCILED_PLAN.md`). Those three are model output and were not independently re-run, except where `decisions.md` says it re-ran.

## What was re-run by the orchestrator, and what was not

Re-run and confirmed: ten failing tests at HEAD (`test_cr27_lie.py` x7, `test_cr17_odds_weighting.py` x3); the realm pin (`build_realm(0)` hashes to `5f86aba7`, the stored `BUILD` is `5f180996`) and the CI deselection of `shipped_pin` tests; the 317 shipped settings and the first count of those never read; the verb table's 72 rows; two top-level tools unreachable from CI, hooks, skills and engine code; four duplicate hole-register ids; 490 tests passing and three `export_mb_contact` failures in the 37 files that read the edited governance files.

**Everything else is an agent's reading**, marked **(agent)** in the address: one to three seeds over two to six seasons, which gives a direction, not a rate. Not read: CI results on `main` (CLAUDE.md §11), and the `jordanelias/valoria-game` repository. `corpus_run` timed out at 600 to 900 seconds in two runs, so no corpus figure is cited.

## Re-deriving

```sh
git log --since=2026-11-14 --no-merges --numstat
python -m engine.season.harness.register --requirements       # THE NINE
python -m engine.season.harness.aperture 2 0                  # the verb funnel
python tools/m1_acceptance.py --summary
```

Settings read in a run: instantiate `build_realm(seed)`, run `harness.populated.run(seasons, seed, w=w)`, then compare `w.fixtures._v` against `w.fixtures.reads`.
