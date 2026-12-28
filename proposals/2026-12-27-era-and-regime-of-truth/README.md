# Era, regime of truth, and legible narrative

## Status: PROPOSED

Work of one session, 26 and 27 December 2026. **Merging this ratifies nothing** (held back from the merge-ratifies default). The only rulings here are the director's own words and three answers, all quoted in `collated_ideas.md`. Ledger rows and plan changes are the coordinating session's work, not this folder's. Part 10 of the plan was later adopted (`ED-WR-0120`); this folder stays reference.

## Read in this order

| file | what it is |
|---|---|
| `fable_unified.md` | the unified account: rulings, one worked story, era, regime of truth; appendices hold the 40 pairings of scale and rung, flows, time and conflicts |
| `fable_vectors.md` | whether to use vectors or a transformer (proposed: named numbers set by hand, no trained model) |
| `collated_ideas.md` | the director's words, in order |
| `regime_of_truth.md`, `discourse_hegemony_antagonism.md`, `fable_critique.md` | the two readings underneath and the critique of them |
| `narrative_report.md`, `narrative_issues.md`, `narrative_adjudication.md` | what runs of the game could and could not tell, and what to do about it |
| `code_rewrite.md` | how the code would be rewritten; build cards from it are `workplans/valoria_workplan_v19_part10.md` |
| `firing_logic_test.md` | the adopted card-firing rule tested against the director's account of a card (case strengths are made up) |
| `runs/` | the test scripts |

## Ruled, 27 December

1. The 4 November wording of "era" is replaced: an era is the space in which regimes of truth contend, always present, known by changes in its tenets.
2. The game cannot end while a principal tenet is held shut by force against most of those ruled.
3. The era works only from what is public and carried to people. [Assumption: town crowds are counted, although a crowd is stored as a person and the architecture bars adding up persons' tallies.]

`code_rewrite.md` also cites a reading of the director's private strife document (`strife_coverage.md`); it is not in this public repository.

## What this changes in `engine/season/`

Nothing yet. Owed if built: the era cut by war and quiet (`queries/world_q.py`, `_peace_cuts`); "regime" read as the faction on the throne (`world_q.py`, `harness/spans.py`); the ending rule (`rosters.yaml` and canon GD-1); and an amendment to `proposals/2026-11-04-strife-flows/00_MASTER.md`.

## Running the scripts

From the repository root with `PYTHONHASHSEED=0` and `PYTHONPATH` holding the repository and `runs/`. They were run at commit 303638db and carry paths to a temporary working folder that need changing. They have not been run since.
