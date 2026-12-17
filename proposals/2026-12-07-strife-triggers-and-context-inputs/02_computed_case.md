# A computed case that names a person, so the court can detain (B51.20)

## Status: PROPOSED. Design only; resolves nothing at runtime (CLAUDE.md §0.05). Every drafted value is `[ASSUMPTION; Jordan to correct]`. Reverting it means dropping the build; nothing has been written.
## Lane: WR (Batch B51, item B51.20; Opus Stage 0b.4; M2 link 8, ED-WR-0024). Read against the tree at `39e0488fb`. All paths are under `engine/season/`.

## 0. Is the gap still open? The plan's cut condition, read first

The plan says to re-read this item after S-R04.c3.06 (`R04.c3j/1`, "`open_case` declined at formation by the opener's belief") and to cut it if that closes the gap.

- **S-R04.c3.06 is not on this tree.** PR #700's merge subject is "S-R04.c3.01 MATTER dockets a held petition; c3.06 read and reverted". `ED-IN-0503` records "S-R04.c3.06 reverted, docket as a Record". `decision/options.py::opening_set` has no scope decline for `open_case`, and `HANDOFF_SC.md`'s `R04.c3j` row does not list it as built.
- **Even built, it could not close this gap.** It only removes Candidates: `open_case` against an accused outside the bench's scope. It names no arrangement. The gap is about what a case that does open disposes.

(draft continues below)
