# State of Valoria for workplan v19

Collected on 26 December 2026 against `main`'s code at `303638db5`. This folder records; it plans, ranks and decides
nothing. It is never merged to `main`.

## Status of this collection

Complete. The critic's verdict on decisions A to D is in (`rulings.md` section 7): 20 hold as written and 22 hold with
a correction, which governs; none fails. (The verdict folder's own README says 19 and 23; its table counts 20 and 22.)
Decision A may still be amended on two battle faults.

**Row ids are fixed from commit `523c30fe8`:** rows are added at the end of a file, never renumbered. Do not rebuild the
issue files.

Both verification files are merged and their verdicts
govern: V1 (war to houses) and V2 (choice, feelings, news, land, world build, saving, measuring tools), each checked by
running the game. The strife and deck content is the first part of `proposals.md`, ruled in by Jordan. The 65 rulings
found in no ledger are in `rulings.md` section 9.

## Read in this order

1. `overview.md`: two pages, system by system.
2. `issues/<system>.md`: one file at a time; each game file opens with its ten worst for play.
3. `rulings.md`, `proposals.md` (strife and decks first), `what_runs.md`, `unmerged.md`.

Look things up in `issues.md` (the list of files), `id_index.md` (any original id to its row) and `rows_as_collected.md`
(every row as first collected, unmerged, with full state notes).

## Counts

**1107 rows went in; 956 distinct rows came out.** Nothing was dropped: a merged row keeps every id and source
and shows the other wordings. 643 of the distinct rows are about the game (81 of them break play); the rest are tests
and tooling (116), code tidiness (154) and record-keeping (43). 258 distinct rows were written
down nowhere else before this collection.

Checked: 425 unchecked, 352 true, read, 117 true, run, 10 partly true, 22 changed, 12 fixed, 11 closed as false, 3 already decided, 2 not settled, 2 in hand.

**Audit findings carried, row by row** (every finding id was found by script; look one up in `id_index.md`):

| file in `open_rulings/audit/` | findings | carried |
|---|---|---|
| findings_a.md (food, goods, places, health) | 14 | 14 |
| findings_b.md (offices, courts) | 18 | 18 |
| findings_c.md (orders, bonds, peace) | 24 | 24 |
| findings_d.md (knowledge, argument) | 16 | 16 |
| findings_e.md (war, mass battle) | 32 | 32 |
| findings_f.md (duels, dice) | 13 | 13 |
| findings_g.md (choosing, time, ending) | 9 | 9 |
| findings_play.md | 12 | 12 |
| findings_story.md | 14 | 14 |
| total | 152 | 152 |

The merged audit report's 13 decisions have been decided and challenged elsewhere (`rulings.md` section 7).

## The most serious things

**Verified by running (V1), its ten to fix first.** 1: a town can be taken or burned in peacetime because one resident
belongs to another faction. 2: people give up their aims at random. 3: agreements never bind. 4: battles turn on which
side is listed first and how men are grouped. 5: a war outlives its declarer's seat and blocks both endings. 6:
confession without knowledge. 7: prisoners sent to the enemy. 8: one plot a person for ever. 9: sabotage never offered.
10: dismissal (Church officers cannot be dismissed; the dismissed are barred for life and not told). They head their
files in `issues/`.

**Verified by running (V2), its ten to fix first.** 1: people throw away their aims to fill a season's letters (the same
fault as V1's 2; one changed line kept about nine aims in ten). 2: starving crowds cannot complain or rise. 3: Varfell's
founding goal is a place nobody has heard of. 4: losing leaves no mark, and being refused makes you like the refuser.
5: everyone believes the same 21 per cent chance in talk. 6: wars that never close. 7: first lessons teach nothing. 8:
sabotage. 9: the built-out count is stale and low. 10: no tool measures whether one act changes the next.

The list below was gathered before V1 and V2; where it differs, their rows govern (most questions are refused because
the person asked is not there).

These break play and were confirmed present, by a run or by reading the code, and several independent readers reported
them. **They are listed by subject, not ranked.**

- **Almost nothing leads to the next thing.** A death, a defeat, a lost town or a found plot prompts nobody; news of a death reaches almost nobody.
- **No peace and no treaties.** Computer-played rulers only ever offer homage (ties between forms are broken by list order), and agreements are not handed to the other party.
- **Courts barely decide, and nobody is arrested.** In one season, seed 0, no ruling was declared.
- **War:** a lord is not told that their town has fallen; a refused march uses up the province's one march; a ruler at a duchy cannot march; most held towns have nobody to defend them; recorded soldiers outside a unit are not fielded; one guard turns a few people into thousands of soldiers.
- **Offices and lands:** a refused appointment reads as filled; news of an empty post is missed; a dead person's lands are never offered to the heir.
- **Food and places:** soldiers are taken off the fields in whole heads of 10,000 (found by decision session B, its largest single cause of hunger); with nobody acting, towns go hungry from season 5 and the realm declines; worn fields and harbours are hardly repaired; only five building plans ever exist.
- **Knowledge:** forged papers swell; lies mostly say a living person is gone and are believed; interviews are refused (418 of 445 in one season).
- **The player's seat:** acts are offered that the rules will refuse, with a chance printed beside them; a lost duel can cripple for life; no scene of the player's own opens.
- **Mass battle:** the same men grouped differently win 0 or 100 times in 100; Cannae is not reproduced; the roll to stand is still one per unit, against the ruling that each cell rolls.

## What is in hand elsewhere

Thinning the tests and
explaining the 28 failures on `main`; making the season faster.

## What was not checked, and how far to trust this

- **Each checker's table was read once and not re-checked**, apart from the rows noted as checked a second time. One row of mine was wrong and is corrected (dismissals do succeed).
- **Runs are mostly one season, seed 0.** No long run was made, so decline, stakes and the ending rest on older measurements.
- **Matching V1 and V2 findings to older rows was one reader's work, one pass.** A matched row takes the verification's
  verdict, so a wrong match carries a wrong mark; the older wording is kept beside it.
- **E3's register rows** (quoted from its gap triage) are unchecked and weighted small.
- **Most harvest rows carry the harvest's status and were not re-checked**: see the checked counts above. Weights on harvest rows are the merging reader's.
- **Duplicates were merged by readers working from the row text**, in two passes plus a pass over textually close pairs; they checked no code for this. Some near-duplicates surely remain, and two 15 December audit findings were never merged with each other. Where a merged row joins different wordings, both are shown.
- **The system a row is filed under, its ten-worst place and its weight are readers' judgements.**
- **"Unchecked since" dates are approximate**: the latest date of the source that names the row.
- **The test suites were not run.** The 28 failures are recorded, not re-run.
- **The player's seat was not played** by this collection.
- **Godot:** nothing outside this repository was looked at.
- **Some content comes from Jordan's private pages**, in readers' own words with a few figures. The repository is public.
