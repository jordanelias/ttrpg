# Workplan v13 — errata to v12's remaining text (what the adopting commit edits in place)

## Status: PROPOSED (not ratified by merging the PR that lands it; see `00_V13_HEAD.md` §9). Reference; resolves nothing at runtime (CLAUDE.md §0.05).
## Lane: IN. Each row was observed on the tree at `9dd9455b7` (2026-12-05) by command or `file:line`, read by two independent readers or re-run by the author; the verification column says which.

The adopting commit applies these as edits to the v12 part named, in place (the parts keep their file names, `00_V13_HEAD.md` §9). Nothing here adds a batch; a row that needs code or a ruling is a v13 item named in its last column.

## 1. Gate lines that can never be met (E-01)

**Defect.** `git grep -c 'GATE: Batch [A-Za-z0-9-]* @[0-9a-f]'` over `workplans/valoria_master_workplan_v12*.md` finds 244 lines. By `git cat-file -t` and `git merge-base --is-ancestor <sha> HEAD` on a clone that is not shallow: 147 are ancestors of `HEAD`, **87 name a SHA that is not in the repository** (a branch commit squashed away at merge) and **10 name a commit that exists and is not an ancestor** (B11 `8e30e9462`). Head §1's gate rule ("met iff the batch's close has landed and its closing SHA is an ancestor of `HEAD`") cannot hold for them; head §11.1 had already said the rewrite was "necessary at every boundary" and it was done for B16, B19a (one line), B29 only. Three batches also carry two different SHAs (B15, B17, B19a).

**Rule for the rewrite (one command, no judgment).** A batch's closing SHA is the commit that deleted its boundary row: `git log --format=%H -S"STOP. Batch <handle> closes here" -- workplans`, taking the newest commit that is not the adopting commit `895dc0731`. Verified on the 18 handles below (each resolves to one commit; each is an ancestor of `HEAD`).

| handle | stale SHA(s) | closing commit | note |
|---|---|---|---|
| B03-hygiene | 61b37b8dc | a2ca6df04 | |
| B03c-boot | 544cf5719 | 51f3afe00 | closed inside B03g's PR (`#609`) |
| B03g-go-early-landings | 048724cd5 | 51f3afe00 | |
| B08-scene-order | 3cf56673c | 842026ea3 | |
| B11-fi-readers | 8e30e9462 (exists, not an ancestor) | 8142371d0 | |
| B12a-world-motion-and-ground | ee641cbdd | 602d737a2 | |
| B12b-weather-arcs-population | c5ccedcef | 19ba197c9 | `35fddb7a9` was its partial close; the boundary row left at the remainder |
| B15-pc-calibration | 3a1f7fdbd (×8) and 9be2363f6 (×1) | 9be2363f6 | two SHAs for one batch → the one that is an ancestor |
| B17-mb-scale | 5377bd99c (×7) and 8a1c6eab3 (×1) | 8a1c6eab3 | as B15 |
| B18-pc-content | 518528882 | 5daf448d7 | |
| B19a-mb-contact-instrument | 32b6dd0ea (×2) and 28044a573 (×1) | 28044a573 | as B15 |
| B21-fa-governance | 8aa171f30 | 52f923a4a | |
| B21b-fa-war | 03b3fd6e1 | fa040e476 | `[ASSUMPTION: the boundary row's deletion is the close; 8f317ec02 (the remainder) and fa040e476 (the re-open) both follow ac899f123; take the commit that deleted the row]` |
| B21c-fa-seats | ce4117176 | 441d779c8 | |
| B21d-fa-arc | 5d1767129 | ad84aab31 | |
| B24-sc-hearing | d04348d6e | fdfd350b6 | |
| B24p-sc-proceeding | ba108d1 | 5497f488b | |
| B34-go-surface | 3d9f96ec3 | dd2333bd8 | |

**Edit.** In every `valoria_master_workplan_v12*.md`, replace `GATE: Batch <handle> @<stale>` by `GATE: Batch <handle> @<closing>`; then re-run the census one-liner above: 244 lines, 244 ancestors. Held-table rows and prose that quote a stale SHA in running text (head §11.2's `048724cd545117255e71d04a583d99c6cb5fe3a9` is B03g's branch SHA) take the same replacement.
**Verification.** Run by the author (classification script, `git cat-file`/`merge-base` over all 244 lines); a second reader (review D) found the same 87+10.

## 2. Stale premises and wrong rows in remaining items

| # | site (grep anchor) | defect, observed | replacement | v13 follow-up |
|---|---|---|---|---|
| E-02 | `valoria_master_workplan_v12_part28.md`, B12c.04 step 2 (`def graded_amount`) and step 3 (`_rise`/`_fall` "take `res`; return `graded_amount(...)`"); items B12c.06, .12 and .13 that call it (`_eff_tend`, `_eff_transfer`, `_eff_requisition`; found by `grep -n graded_amount` over part28); the glossary line "its owner column gains `effects_shared.graded_amount`" | B07.02 landed the one reader of the ladder: `effects_shared._share` → `task_share` and `_scaled` (`engine/season/loop/effects_shared.py:44-60`), and `effects_economy.py:_rise` already takes `res` and multiplies by `f.numerator/f.denominator` (`effects_economy.py:108-134`); the docstring paragraph step 3 says to replace is gone. A new `graded_amount` is a second reader of `rosters.yaml: task_fraction` (CLAUDE.md §8). Its test (`ceil(full × 0.5)`) disagrees with `_scaled`'s floor. `git grep -n 'def graded_amount'` finds nothing, so nothing has built it. | Delete steps 2 (the new function) and 3. Steps that call `graded_amount(w, res, n)` call `_scaled(n, res)`. **UNDECIDED (the one real choice):** the source's rounding is `ceil` ("any winning band moves at least one unit of a non-zero `full`") and `_scaled` floors; the item takes the reading that changes less (floor, `_scaled` as it is) unless its own falsifier (`a planted Partial moves ≥ 1`) fails on a unit-sized `full`, in which case ONE `ceil` keyword on `_scaled` (callers of B07 keep floor), never a second function. | none (an edit to the item, not a new one) |
| E-03 | `…_part33.md` B22.06 and B22.08 SOURCE lines ("closes H-329, H-140") | H-140 closed at B12a.15: `loop/effects_migration.py:64-71` ("A MOVE TO WHERE THE MOVER STANDS IS NO JOURNEY … return NO_CHANGE"). | Strike "H-140" from both lines; they close H-329 only. | B47.01 closes the register row's text |
| E-04 | `…_part28_cont.md` B24a.06 SOURCE ("H-127, H-213 (narrowed)") | H-127 is not in the register (deleted at B05; `python`+`yaml` over `hole_register.yaml` finds no `H-127`). | Strike "H-127". | — |
| E-05 | `…_part35_cont.md` B28.33 `IDS:` ("H-80, H-210, H-229 are CR-61's holes; B24a.05 closed them") | B24a.05's SOURCE names H-80 and H-210 only. H-229 is the `give`-of-a-held-rung row: closed by B23.17, narrowed by B24a.01 (review B). | "H-80 and H-210 are CR-61's holes; B24a.05 closed them; this item records the citation's closure against the same rows." | — |
| E-06 | `…_part36_cont.md`, B35.10 step 10 ("H-47 and H-62 closed") and its `WHERE` | `engine/season/write_matrix.yaml:279` (`Person.conviction`) and `:302` (`Person.scar`) carry `unproduced: "H-62 …"`; neither line is in the item's `WHERE`. Closing H-62 leaves two cells naming a closed row. | Add both cells to `WHERE`; the commit removes the two `unproduced:` keys (a cell that now has a producer) or, where the producer is not B35.10's, narrows H-62 instead of closing it. | — |
| E-07 | `…_part29_cont.md:~75` (B41 SOURCE "closes H-02's port half"), head §11.2 row "the blocked entries" ("GO-06 and H-5"), `…_part29.md:~87`, `…_part2_cont2.md:~426` | Unqualified `H-02` / `H-5` are audit/GO-lane ids that clash with register `H-02` (the verb table, DONE-IN-CODE) and `H-05` (the world-gen roster, DONE-IN-CODE). | Qualify: `GO-H-02`, `GO-H-5` (the lane's own spelling in `IS_B3_FA_SE_WR_GO_part2.md`). | — |
| E-08 | `…_part37.md:~169` (B23 `body` arm: "when CR-38 (B21c) supplies one") and held-table row 79 | B21c landed with CR-38's build held; B21d (the first FA batch after it) closed without it; held-table rule (`part2_cont2` §8) makes the row `STOPPED`. B23 holds only A-76's interim bench `parliament_sits`. | B23's line reads "while CR-38's build is STOPPED (held row 79), the arm reads A-76's interim bench"; row 79 reads `STOPPED (B21d closed without it)`; row 80 (CR-39) reads `waits on a STOPPED row`. | B43 (CR-38's disposition, one paragraph) |
| E-09 | `…_part40.md:71` (B38 WHERE file list) | H-224 appears only as a file-list entry, no item edits it. B11.04's "H-224's window arms read at the same seeds" was dropped when B11.04 re-landed (`9193887e2`). | Remove H-224 from B38's list; H-224's owed reading is B44's. | B44 |
| E-10 | `…_part44.md` B98.05 (H-111, `finding_none_deposit`) | The fixture already ships `actor` (`engine/season/data/fixtures.py:1510-1512`: "SHIPS since B11.12"); the item's flip `none → actor` is made and its control arm `HASH(0,2; finding_none_deposit = none)` is not the shipped state. | B98.05 becomes a READING (the shipped `actor` arm read against `none`); no flip. | B45 states the B98 text |
| E-11 | `…_part44.md` B98.21 STOPS IF ("rows H-165 and H-07 still open") and `…_part2.md` row 27 | H-07 is a permanent `assumption` row whose `dwelling: 0` is "THE CONTROL ARM, SHIPPED DELIBERATELY" (`engine/season/rosters.yaml:2232`); read literally the stop always fires. | Key the stop to the decision (`H-165` open), not to H-07's row. | B45 |
| E-12 | `…_part26.md` B19 BATCH GATE (`python tools/export_mb_contact.py --check` → exit 0) | At HEAD: `[mb_contact] REFUSED -- STALE CALIBRATION: the duel engine's fingerprint 675c61858ef0 is not the table's e3394cacb70c` rc=1. No remaining B19 item re-runs `tools/calibrate_mb_contact.py run`; only B31.20 names it. | B46 inserts the re-measure as a precondition of B19.67 (`06_V13_MB_INSERTS_AND_B46.md`). | B46 |
| E-13 | `…_part35.md` B28.02, .03, .04, .05, .06, .08, .09 | `engine/season/verb_table.yaml` marks `commit`, `forgive`, `give` `brute: own`, `challenge` `brute: counterparty`, `covenant` `brute: seat` (and `comply`, `evade / defy` are brute: B28.03); the loader (`engine/season/data/verbs.py::_check_governing_attributes`) refuses a brute row that rolls or carries `contests:`, `contests: "a task"` is not a prize the loader accepts (`verbs.py:1304`), B28.04's `carry` would carry both `contests:` and its task route, and `give`, `forgive`, `commit`, `comply` must also leave `bookkeeping_verbs` or the loader refuses a row in two classes (B45's probe: every B28 row refused as written, accepted with the inserts, and a control with `give` corrected but left in the roster still refused). No B28 item flips `brute` (`grep -c brute` over part35 and part35_cont = 0). **J-10's assumption is false on the tree AND the question survives the ladder:** ED-IN-0379 (ratified 2026-11-18) answered "no roll" for exactly these verbs, B21.14's `confer` flip (merged 2026-11-25) points the other way. | Apply B45's row inserts (`05_V13_B45_IN_SETTINGS_AND_NINE.md` §"Inserts into v12 batches"): they ship the plan's assumption (the rows roll), each names its revert, and they share a stop rule: if Jordan rules "no roll" first, drop the draw steps. | B45.04 raises J-10 as one `needs_jordan` row (`ED-SC-0055`) before B28 opens |

## 3. Head and part-2 text (counts and rows that no longer say what the tree says)

| # | site | defect | replacement |
|---|---|---|---|
| E-20 | head §11.2 row "B98's 47 BLOCKED positions … 47 of B98's 86 setting positions" | `grep -c '^| B98\.' workplans/valoria_master_workplan_v12_part44.md` = 91 position rows, of which 19 BLOCKED (reviewer D's count; re-run it at adoption and write the figures it prints). | State the printed figures. |
| E-21 | head §11.2 row "`CLAUDE.md` §3's sentence on the `pc_engine` path seam" | Spent: B13 landed; `CLAUDE.md` §3 reads "No `sys.path` seam into a code root remains (`PATH_SEAM_ALLOWED` is empty)". | Delete the row. |
| E-22 | head §11.2 row "the open questions J-03 to J-08" and the body of head §9 | J-09, J-10 and J-SC-2 are open in `V12_FOR_JORDAN.md` (:3) and absent here (ED-1094: the exception must be loud). Five of the ten close by the ladder (below). | Replace by `00_V13_HEAD.md` §7's table. |
| E-23 | head §11.2 row "the blocked entries" | "H-191, H-198 with M9": the register says M9 was already taken (a). B44's ladder (B44.08) answers both short of Jordan: H-191 waits on `intent_disclosure`, which ships at 0.0 and is never flipped (H-190 has no B98 position: B44 reports its trigger can never fire; B45 lists it); H-198's rule (i) is built under M9 (a), rule (ii) waits on a deposit that can hold a deed false. "H-325 with H-326 (the A-109 design)": the design landed at `23c1dd21d`; B12c.10 is the build. | Remove H-325 from the row; re-state H-191 and H-198 as waiting on their named carriers (B44.08), not on something "outside the tree's reach"; drop "with M9". |
| E-24 | held table (`…_part2_cont2.md` §8) | Triggers fired with no item and no `STOPPED`: PC-22 (row 46), CR-93 (70), CR-95 (71), CL-PERSON (72), CR-38 (79; B21d closed without it), and the rows whose waiting item left with a closed batch (55, 56, 57, 58, 64, 65, 67); spent rows 4 and 6. Rule at the head of the table: "a trigger that fires makes an item of the batch that fired it, or `STOPPED` if that batch has closed". | B47.02. |
| E-25 | `…_part10.md` | Holds no batch ("No batch block is in this file", :7); nothing remaining reads it; head §2 rule 2 says a part left with no batch is deleted with a `FORK:` row and §14 loses its line. | B47.06. |
| E-26 | head §14 | Lists `B12c` and the 26 remaining batches; gains the five v13 batches and loses nothing. | `00_V13_HEAD.md` §5. |

## 4. Not applied here (named so nothing is lost)

- **The ~55 open flat ED rows neither v12 nor its intake carries** (`ED-539, 615, 616, 648, 658, 788, 893, 879, 911, 1006, 1009–1011, 913, 917–932, 1033, 1036, 513, 400–405, 407, 413–417, 603–605, 608, 609, 646, 647, 567, 538, 1052, 1054, 1080; ED-FA-0039, ED-IN-0295, ED-MB-0101, ED-PC-0059, ED-PC-0007, ED-WR-0005`). Review D's class reading is *irrelevant or superseded, never carried* (spot checks: they name `params/`, `designs/`, the Key-era module-adjudication run, README navigation). It did not open each; closing them is `valoria-editorial-register`'s work and was not asked for, so v13 does not schedule it.
- **`architecture/PLAN.md`** (RATIFIED Layer 1, W0–W32): `grep -l 'architecture/PLAN.md' workplans/*.md` = nothing. B47.05 reads its W-items and disposes of the file by the ladder; this file does not.
- **`CURRENT.md:41` "Decision policy — DRAFT FOR RULING"**: closeable (ED-IN-0113 is closed; the document is `ARCHIVED-NOT-CANON`); B47.05.
- **Two pin re-records** (`78d864356`, `89674f48b`) read as departures from head P15's letter ("no item re-records a count or set pin") and are justified in their bodies by CLAUDE.md §7: noted, no action.
