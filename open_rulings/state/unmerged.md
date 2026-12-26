# Unmerged branches with commits since 16 December 2026

Checked on 26 December 2026 against `origin/main` at `303638db5`. All names are `origin/claude/...` unless written out.

**How "on main" was judged.** For each branch, the non-trivial lines it added (JSON files left out) were looked for, as
exact lines, in the same file on `main`. A high share means the work landed by another route; a low share means it did
not, or was later rewritten. It is a mechanical measure: it does not prove that behaviour is present. Pull-request
states were read once from GitHub.

**Three sessions started from `main` on 26 December and are in hand** (not reviewed here): the decision sessions' `rulings-*` branches, `tests-thin-1798319027` (thin the tests and explain the 28 failures) and `season-speed-1798319027` (faster season, same results). The last two had pushed no branch when this was written.

**Open pull requests: three.** #863 (`prompts-7a`), #893 (`fable-next-steps`), #909 (`goods-4`).

## 1. Holds something not on main that is worth keeping for v19

| branch | pull request | tip | what it holds | on main |
|---|---|---|---|---|
| `fable-next-steps` | #893, open | 3aee53aa0, 25 Dec | Workplan v18 (two files, PROPOSED) and the assessment `31_next_steps.md` | none |
| `next-steps-1798244597` | none | 9429d5283, 26 Dec | `proposals/2026-12-26-next-steps.md`: the coordinator's build cards after the 24 to 25 December round, with the critic's corrections. Its two instruments `ns_arms.py` and `ns_supply.py` are **not committed anywhere** (they were in a session scratchpad) | none |
| `bold-gauss-sswsdx` | #768, closed unmerged | 721dc9d59, 26 Dec | `2026-12-24-next-plan.md` (draft plan, marked overtaken by v17) and `2026-12-23-season-time-model.md` (part 1, the time brief) | none |
| `mb-standing` | none | 2ae70355e, 26 Dec | Per-cell standing with panic spread, support pulled several ways, ordered giving ground (ED-MB-0168), and new tests. **Held**: it fails or changes the Cannae bar and waits on rout thresholds and pace | 1% |
| `mb-standing-wip` | none | 83b1e7f9f | `_cell_arcs` (each struck cell reads front, flank or rear from its own facing; found in no other branch, read), with the held per-cell standing and the cell-network note. Marked never to merge as it is; sent to the decision session on war for the build order | not on main |
| `goods-4` | #909, open | 14e5c34a0, 25 Dec | `craft` offered at a workshop. Held because no smith has ore | none |
| `offer-3` | none open | 03feee584, 24 Dec | The last commit: `conceal` is offered only to someone with something to hide. The running list records an answer: do not offer to hide nothing | none |
| `trial-worked-upkeep` | none | 983889cc7, 26 Dec | A trial: fully worked land does not wear, and crowds may mend (13 lines). Marked never to be merged as it is; the numbers behind decision B1 come from it | none |
| `whole-game-audit-1798274729` | none | 9ad3d512d, 26 Dec | The merged audit report and nine findings files. Kept, never merged. Copies are in `open_rulings/audit/` | copies only |
| `audit-data-1798254000` | none | f26cd4e5c, 26 Dec | `audit_data/` (51 files: the saved runs, chronicles, per-slice totals and the harness). The findings cite event ids that only these runs hold. Never to be merged | none |
| `audit-play-1798254000` | none | 71eba9ece, 26 Dec | The played seats' answers and the play harness, beside the play findings | none |
| `open-rulings-1798319027` | none | e25e41fe1, 26 Dec | The brief, audit and running list; the deciding sessions write beside it | working branch |

## 2. Closed or superseded: nothing that needs keeping, on this reading

| branch | pull request | what it was | on main | note |
|---|---|---|---|---|
| `prompts-4` | none open | a conclusion within reach is a reason to reason it out | 15% | Recorded as tried with no effect |
| `prompts-7`, `prompts-7a` | #863, open | a seat nobody is sworn to is a reason to retain | 17%, 61% | Recorded as tried with no effect; stays out by the 25 December approval ("nothing inert ships"). #863 still needs closing |
| `premise-offers` | #873, closed | an absent person is not named as a `with` | 28% | Replaced by #915 |
| `par-1` | #799, closed | who sits in Parliament, read off the seats | 91% | `members_of` is on main (from #926) |
| `close-war` | #911, closed | war and army close | 89% | One helper it added was not found by name (`_holder_as_of`); not traced |
| `coordination-final-1798181496` | (round close) | combined merge of the coordination round | 97% | |
| `ecstatic-meitner-s2rpsu` | #774, #895, #901 merged | the coordinator's branch | 85% | Later commits are merge commits; one helper (`name_lists`) not found by name; not traced |
| `days-data` | (landed with #813) | days on a road, who is under you | 98% | |
| `fix-tests-decision` | none | season-test repair | 87% | Seven lines differ; not traced |
| `s-r05-verb-proposal` | none | 18 December work in progress deleting justice verbs, "do not merge" | 0% | Superseded by the v17 verb work and ED-FA-0080 |
| `v16-r01-motion-1` | none | turns "the gathering" on | 0% | The setting is no longer in the fixtures on main |
| `sc-r04-c3j-1` | none | two lines of a generated file | n/a | Scratch |
| `se-r04c6-wip-*` (seven branches) | none | 16 December checkpoints of one batch | 57 to 84% | Scratch: the batch landed; the lines missing are an earlier version of migration and its tests. Not read line by line |
| `audit-a` to `audit-g`, `audit-story`, `snapshot-sim` | none | the auditors' working copies of the audited snapshot plus their findings | findings copied | Scratch once the audit and data branches are kept |
| `close-inst`, `integrate-wave4-1798271234`, `r04-c3-close` | | | merged | |

## 3. Not checked

- **80 branches named `worktree-agent-*` or `wip/*` with tips dated 16 to 18 December**, and `p2fixes`, `r04c7-merge-main`.
  They are outside `claude/` and were not opened one by one. The running list calls them scratch ("74 scratch branches
  of 16-18 December not checked one by one"); this collection has not confirmed that.
- Branches whose last commit is before 16 December were not looked at.

## 4. Corrections and additions from the branch harvest

From `open_rulings/harvest/B1.md`, read against this file by one reader. These override sections 1 to 3 where they differ.

- unmerged.md does not list the documents main has never held on older branches: 20_REMEDIATION.md and 20_REMEDIATION_part2.md (claude/fable-conflict-resolution-subsystem-3wx4eo), 2026-09-05-primary-attribute-core.md (claude/character-primary-attributes-1hjf7b) and the resolution-design bottom-up and top-down files (parliament-debate-proposal); it says branches before 16 December were not looked at.
- unmerged.md does not mention that claude/retrieve-366-w-plans-zss2lf holds a different proposals/2026-09-04-degree-sweep/EXECUTION_PLAN.md (the harvest calls it newer and overtaken).
- unmerged.md section 3 says the worktree-agent and wip branches were not checked; the harvest's line check covered those dated 14 December or later (it counts 89) and found one substantial piece main lacks.
- unmerged.md is missing that piece: worktree-agent-a05f679c963ecced2 has a sabotage that burns a granary's stored grain (ED-IN-0503 records the cut).
- unmerged.md says the close-war helper _holder_as_of was not traced; it came in with 02ab84d59, which is in main, and was later replaced, so nothing is missing (read now).
- unmerged.md says the ecstatic-meitner helper name_lists was not traced; main replaced it with names_of in engine/season/data/cast.py (commit 652815e25), so nothing is missing (read now).
- unmerged.md gives prompts-7 and prompts-7a only the retain reason; prompts-7a also has "a guard cohort is no sworn man", which the harvest leaves unchecked against main.
- unmerged.md says the audit-data branch matters for event ids; it does not say the data also holds measurements the findings files never carried (B1-001, B1-002, B1-005, B1-007, B1-008).
- unmerged.md is right to keep offer-3 (the harvest says "Keep: No"): main's OFFER_NEEDS has kin_wrong and stocked but no secret need, so the concealing half is not on main (read now).

**The critic on per-cell standing (26 December):** it lands only with the unit's own breaking point of 15 to 30 per cent
losses put back (ED-MB-0031), which `claude/mb-standing` had deleted (`rulings.md` section 7).
