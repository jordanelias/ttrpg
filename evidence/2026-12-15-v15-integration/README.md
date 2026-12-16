# v15 premise check, cross-system check and fold: what this directory is

Reference only (CLAUDE.md section 0.05); feeds no tool; creates no queue. Kept at Jordan's word ("commit all", 2026-12-15), which sits against CLAUDE.md section 0's ban on audit documents: the standing exception text in CLAUDE.md is Jordan's to add. Delete this directory when workplan v16 is adopted and its first slice close has merged.

Made 2026-12-14 to 15 on `a5271c2` (workplan v15 adopted, PRs #682 to #688 not yet merged). Every figure in `reports/` and `baseline_a5271c2/` was read on that tree, not on today's `main`; `main` has since moved (PR #682 changed `effects_combat.py`, `resolve.py`, `rosters.yaml`, `verb_table.yaml` and three golden files).

- `reports/`: eleven premise-check reports (S-R01 to S-R09, one per slice; S-R04 in four), the cross-system check (`XCHECK.md`), Fable's efficacy critique (`FABLE.md`), the reader brief. Written by Sonnet readers who ran the code; Fable's re-checks are marked in its file.
- `harmonise/`: the four extraction tables, the 247-cluster table (`HARMONISED.tsv`), contradictions with resolutions, an Opus check of the first improvement proposal, the corrected approach, and the first v16 draft (superseded; the definitive v16 is `workplans/valoria_workplan_v16.md`, adopted 2026-12-16 (`ED-IN-0412`)).
- `baseline_a5271c2/`: the shared aperture readings the reports quote.
- `scripts/`: the extraction and check scripts (`xcheck/`, `v16build/`) and the readers' own probe scripts (`readers/`). Their outputs (about 7 MB) are not kept; rerun a script to regenerate.
Not kept: the v14 FORK-file copies (`git show 81e389745:workplans/<file>` regenerates them) and the PR proposal copies (merged under `proposals/`).
