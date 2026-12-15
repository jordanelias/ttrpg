"""Second Fable: CHANGES_v15_to_v16.md, rewritten on the final plan. Sections 2 to 5 are the first draft's generator on the new map; section 0 is new; section 1 is corrected."""
import os, re, collections
import gen_h as _h1          # the first draft's changes_md (reads the current map through gen_g)
from build2 import *
import f2audit
FIN = os.environ.get('V16FIN', '/tmp/claude-0/s/289966943522/scratchpad/fable2/outfin/')
def sec0():
    c = f2audit.counts()
    L = ['# CHANGES v15 to v16', '',
         'Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Written 2026-12-15; this is the second version of this file, for the plan as the second Fable rewrote it. It says where every harmonised cluster, every verified-wrong, changed or not-reproduced claim, every challenge item and every finding of the code audit landed in `proposals/2026-12-15-workplan-v16-definitive.md` (five parts), and what changed in the plan\'s shape. Why each challenge item was accepted, changed or rejected is in `JUDGMENT.md` beside this file.', '',
         '## 0. What the second pass changed in the first draft', '',
         '### 0.1 The shape', '',
         '| first draft | this version | why |', '|---|---|---|',
         '| three trunk tracks and one trunk close; no PR merges before the close | three trunk tracks and NO close; the base reading is taken by `T0.obs` on its own branch; `T0.in` lands in two PRs, and `T0.in/1` (three rows) is the only PR every hash-moving PR waits on | Jordan, relayed: lanes not the whole suite; maximal parallelism. The close was a rule of the plan, not of CI (`main` has no required check) |',
         '| the trunk\'s falsifier: no red but one clause of `test_cr17` | T0.06, the named-reds list: every red with an owner or the ruling that declares it (§4.2) | CHALLENGE I2 (it could never pass: five partition tests are red); Jordan\'s first note |',
         '| the slate repair `R08.in/1` merges before the 22 PRs that read the realm | a read-gate for every realm line; four PRs of other tracks wait on it to merge, each for a row that needs its roster rows | it edits roster rows and one fixture value, no function another track edits; CHALLENGE P4, P5 |',
         '| a PR merges `main` and re-reads its realm line before every merge; PRs merge one at a time | a reading stands until the same function is edited; no queue | CHALLENGE P1 |',
         '| closes one at a time; each re-runs every conjunct of all nine rows | close readings side by side; each of the 28 distinct commands once, concurrently, one reading per sha; S-R05\'s commit last | CHALLENGE P2; measured: 30 min 29 s a reading. A-114 itself is Jordan\'s and stays in force (§11 C13) |',
         f'| 23 tracks, 31 PRs, 6 PRs deep, 11 serial steps | {NTRK} tracks, {NPR} PRs, {CP} PRs deep, 7 serial steps | §3.3 |',
         '| `R01.motion` 49 rows; `R04.c3` 49 rows; `R04.c5` 26 rows; `R01.readers` 18 rows | `R01.era` + `R01.motion`; `R04.c3` + `R04.c3j`; `R04.c5` + `R04.c5g`; `T0.obs` (now 9 rows) + `R01.readers` (11) | CHALLENGE P3; §3.10 |',
         '| T0.01 (a report-only CI job); B52.05 adds a CI line; the 13 pins watched by CI | deferred to THE COUNT with the other CI-only items (§1.4.7) | Jordan, relayed: CI advisory until the tracks are built |',
         '| only closers re-record any pin | `T0.in/1` and `T0.mb` re-record the stale sets once; closers the stored pins no lane test reads; a PR re-records a pin its own lane reads (the contact table, the pin vector) | a PR\'s lanes must be green to merge; CHALLENGE I3, I4 |',
         '| the coordinator arms the 20-minute timer | the coordinator arms nothing; each track session\'s skill arms its own | CHALLENGE F5; CLAUDE.md §11 |',
         '| S-R04\'s closer: "the last R04 track to merge" | `R04.c2d` | CHALLENGE F6 |',
         '| THE COUNT "reads" the nine | a pass rule; a statement of what it certifies; CI read again there | CHALLENGE E1, E2 |',
         '| four parts | five: `_part5` is §14, the code audit | Jordan, relayed: fold PR #692 |', '',
         '### 0.2 Rows', '',
         f'**Moved** ({len(F2_MOVES)} + 1): to `T0.obs`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'T0.obs') + ' (the readers other tracks wait on; B38.01 came from `R01.readers`, where the first draft had put it); to `R04.c3`: B52.03 (from `T0.in`, beside S-R04.c3.07, which needs it); to the new `R01.era`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R01.era') + '; to the new `R04.c3j`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R04.c3j') + '; to the new `R04.c5g`: ' + ', '.join(h for h, t in F2_MOVES.items() if t == 'R04.c5g') + '. Between PRs of one track: B11F1.01 into `R04.c6/1` (B11F2.02 needs its `site_owner`); S-R08.04 into `R08.in/1` (one slate, one temperature); B51.05, .07, .10, .13, .14 into `R01.motion/2` (B51.05 needs B11F2.07).', '',
         '**Deferred from placed** (2): B98.15 (its unblock, `fight_estimate`\'s `actor_felled` tally, is held by no row: CHALLENGE I12); B98.54 (it reads `entry_stamina`, whose writers are deferred B31\'s: CHALLENGE I7). Placed 341, deferred 241, cut 75.', '',
         '**New rows** (3): T0.06 (the named-reds list); AUD-L09b-01 and AUD-L09b-05 (two audit findings, in `R04.c4`). **Rows that left** (2, neither a census row): T0.01 (deferred, CI-only); B52.99 (cut: there is no trunk close).', '',
         '**Names moved out of the first deletion group to the closing one:** `removal_arm` (B36.01\'s text keeps it); `telling_privacy` with `confidence.broken` (B98.89 quotes its counts; the held thread rows build on it; deleted only on a "delete" to §11 C1). `decision/score_parts.py`, which the audit lists as dead, goes to the closing group and not the first, because B43.04\'s reading prints from it.', '',
         '### 0.3 Edges', '',
         '| edge | first draft | this version | why |', '|---|---|---|---|',
         '| B41.13 → B41.08, .09, .10 | not seen (the range "B41.02 to B41.12" was read as its two ends) | seen; decided NOT AN ORDER under `ED-GO-0010` (§9.1) | CHALLENGE I1 |',
         '| B51.52 → B32.02, .03, .04 | not seen (the same range bug) | READ-GATES, like B32.01 and .05 | found by the fixed reader |',
         '| B19.67 → B19.52 | not seen | counted: 42 edges to unplaced rows, 17 to cut rows | CHALLENGE I11 |',
         '| B11F2.02 → B11F1.01; B51.05 → B11F2.07; B32.04 → B28.09; B39.11 → B36.16; B98.55 → B22.16 | not seen (each is a batch-named clause) | arrows, or in-track orders (§9.2) | CHALLENGE I7 |',
         '| B38.03 → B11F2.03, .06 | not seen | a READ-GATE on `R01.era/2` | CHALLENGE I6 |',
         '| S-R04.c3.06, S-R04.c2.01, .02, S-R04.c5.01, S-R02.03, B98.08, S-R06.ch.04, S-R01.motion.03 → S-R08.02 or .03; B51.18 → B51.17 | merge orders | READ-GATES | `R08.in/1` edits none of their functions |',
         '| B98.94 → B45.03 | a merge order (`T0.in` → `R07.fi`) | NOT AN ORDER: it names a register row\'s text | read at the clause |',
         '| B36.01 → T0.02 | a merge order | dropped: B36.01\'s `WHERE` names no function of `arc.py`; both rows are now in `T0.obs` | read at the clause |',
         '| T0.mb → R04.c5, R04.c5g | none | arrows: one key each (the contact table; the field digests) | CHALLENGE I3 |',
         '| T0.in/1 → every PR that moves a hash | the trunk close before every PR | one rule arrow | §3.7 |', '',
         '### 0.4 Text corrections (CHALLENGE F1 to F4, F6, and what the rewrite found)', '',
         '- H082 and H162: the display words are B41.11\'s, not B41.07\'s. H074: no owner (B98.32 is deferred; §11 C10). H086: H-294 is T0.03\'s alone. H167: cites the key, not a line. H105: 42 edges, 17 to cut rows.',
         '- `oblige`\'s share is of attempted acts (513 of 1,063; 654 of 1,081; 544 of 1,090), wherever it is quoted.',
         '- `knot` is in the aperture\'s PER VERB table: formed 86, offered 0, at seed 0, two seasons.',
         '- S-R05.02: `Act.contests` and `.stratum` are deleted; the condition v15 set is met.',
         '- B47.04 flips a shipped value on a ledger row that is still `proposed`: listed in §11 (item 11).',
         '- R-04.c1\'s conjunct command exits 2 on this tree (`--seasons` is required): §4.4, §5, §11 (item 12).',
         '- Five figures now carry their seed, or an `[UNVERIFIED]` tag where none was recorded.',
         '- §13\'s tag counts are computed over the five parts, and CHECKS 12 compares them.', '',
         '### 0.5 The code audit (PR #692)', '',
         f'215 findings; the critic left 135 CONFIRMED, 78 PARTLY, 2 REFUTED. Where they went (§14 of the plan has one row for each): {c["row"]} rows; {c["condition"]} conditions on placed rows; {c["owned"]} already owned; {c["deletion"]} into the deletion group; {c["deferred (CI)"]} deferred with the CI-only items; {c["held"]} held with threadwork; {c["fixed"]} fixed since (AUD-L12-01, by PR #691); {c["no action"]} with no action on the critic\'s own word or a standing ruling; {c["residue"]} listed as residue and not scheduled.', '',
         '**Dropped as REFUTED** (the reason is the critic\'s): AUD-L15b-10 (the docstring does state the scope; rooting the scan on `MODULE_CODE_DIRS` would drop `engine/season` and `engine/dice_engine`); AUD-L16-02 (`config.rebind` IS called, from `systems/mass_battle/sim/variant.py:82`; the `combat.round` half was inconclusive and is not carried).', '',
         '**Not carried from a PARTLY finding** (the half the critic found wrong): the petition half of AUD-L01a-05 (`PETITION_RECORD_KIND` exists); the holder-query unification of AUD-L01a-06 and AUD-L01b-05 (it cannot work through `edges_of`); the delete option of AUD-L02-05 (the plan switches `notice_arm` on); the delete advice of AUD-L02-09 (the coherence row is held with threadwork); the `eff_ob` and `sigma_space_ob_shift` deletions of AUD-L04-04; the `partition_lookup` deletion of AUD-L05a-09; AUD-L03-10, AUD-L05a-04 and AUD-L05b-06 (`SystemExit` is the loader convention).', '']
    return L
def body():
    L = _h1.changes_md()
    t = '\n'.join(L)
    a = t.index('## 1. The shape'); b = t.index('## 2. The 247 harmonised clusters')
    s1 = ('## 1. The shape, v15 to v16 (as it now stands)\n\n'
          '| v15 | v16 | why |\n|---|---|---|\n'
          '| cut by slice (nine cards), tracks listed under each | cut **by lane** (§7.1 to §7.9), each lane section readable alone; the nine acceptance cards kept as §5 | Jordan: by lane, interdependencies checked |\n'
          '| one serial trunk `T0`, and no track merges before it | three trunk tracks (`T0.in`, `T0.mb`, `T0.obs`), no trunk close, one small PR (`T0.in/1`) ahead of the PRs that move a hash | §3.6, §3.7 |\n'
          f'| a track is one PR | ten tracks land in two or three numbered PRs; {NPR} PRs in all | a dependant waits on a few rows |\n'
          f'| merge order: T0, slate repair, deletion group, then whole tracks in a partial order (no valid order as written: five two-track cycles and one loop of eight) | arrows between PRs, computed, no cycle; the longest chain is {CP} PRs | §3 |\n'
          '| S-R07 closes after S-R04 closes; the deletion group merges third; closes one at a time | S-R07\'s reading waits on four PRs; the deletion group merges when ready; close readings side by side | §3.6 |\n'
          f'| edges read from `DEPENDS ON` lines cut at the first `EXISTS-IN-TREE` clause (502 edges) | the whole line read, ranges expanded; {HID} more edges to open rows found, and the ones that are not orders named | the cut had hidden real edges |\n'
          '| the whole suite at a close; CI as the gate | the lanes a diff reaches; CI advisory until THE COUNT | CLAUDE.md §0.4; Jordan, relayed 2026-12-15 |\n\n'
          f'**Rows moved by the first draft** ({len(MOVES)}; three of them moved on in the second pass, §0.2): ' + '; '.join(f'{h} to `{TRACK[h]}`' for h in MOVES) + '.\n\n'
          f'**Rows moved by the first fold (r1) and kept** ({len(R1_MOVES)}): ' + '; '.join(f'{h} to `{TRACK[h]}`' for h in R1_MOVES) + '.\n\n'
          '**Rows re-entered from deferred** (20), **deferred** (6), **cut** (2), **done on `main`** (2): listed under the table of §9.\n\n'
          '**New rows of v16:** T0.05 (red triage; PR #688 WP-4); T0.06 (the named reds); S-R01.motion.04 (a `duty.*` kind for a matured term); S-R04.c2.06 (the plot terminal, design only); S-R04.c5.06 (the reach reading); AUD-L09b-01, AUD-L09b-05. New rows of the first fold, kept: T0.04; S-R01.readers.01; S-R01.motion.02, .03; S-R04.c2.04, .05; S-R04.c3.06, .07; S-R04.c4.05; S-R04.c6.03, .05; S-R04.c7.05; S-R06.ch.03, .04; S-R09.mb.02 to .04. Not carried from the PRs because already on `main`: PR #688\'s T0.04 (unarmed fixtures) and S-R04.c5.05 (`fight.refused`).\n\n')
    t = t[:a] + s1 + t[b:]
    t = t[t.index('## 1. The shape'):]
    t = t.replace('| S-R08: "`oblige`: 48% of acts at a worth of 0.03" | 48.3%, 60.5%, 49.9%; median candidate worth 0.0255, median picked worth 0.47 |', '| S-R08: "`oblige`: 48% of acts at a worth of 0.03" | 48.3%, 60.5%, 49.9% of attempted acts; median candidate worth 0.0255, median picked worth 0.47 |')
    return t.split('\n')
if __name__ == '__main__':
    L = sec0() + body()
    open(FIN + 'CHANGES_v15_to_v16.md', 'w').write('\n'.join(L).rstrip('\n') + '\n')
    print(len(L), 'lines')
