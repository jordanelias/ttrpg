# Workplan v12 — part 28, continued: B12c-material-verbs-and-valley from B12c.19

## Status: RATIFIED, ED-IN-0362 (continuation of part 28 of workplan v12, author lane A28; the batch block's head, its position table and B12c.01 to B12c.18 are in the part this file continues; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

Words, paths and the batch block's head lines are the part's own; nothing here restates them.

---

### B12c.99 — re-pin and close readings · `_part4` E-1 · BUILD · HASH MOVER (the re-pin) · PART-FINISHED
- NOT DONE: the golden re-record. The batch's `reading:` for R-04.c6 was written in `engine/season/requirements.yaml` (`status` unedited, A-114). The realm pins in `engine/season/tests/_realm_goldens.py` were NOT re-recorded: P15 (workplan v14) bars a batch from re-recording goldens, and the `shipped_pin` tests are deselected in CI until B99 (`pytest -m shipped_pin`). B99 re-records them once, against the tree that holds every mover B12c landed.
- WHERE: `engine/season/tests/_realm_goldens.py`.
- GATE: B99.

| STOP. Batch B12c-material-verbs-and-valley closes here |

---
