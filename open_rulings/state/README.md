# State of Valoria for workplan v19

Collected on 26 December 2026 against `main`'s code at `303638db5`. This folder records; it plans, ranks and decides
nothing. It is never merged to `main`.

## Status of this collection

Not final. The first verification file (V1, war to houses, checked by running the game) is merged and its verdicts
govern. V2 is not yet published. The strife and deck content is merged: it is the first part of
`proposals.md`, ruled in by Jordan. The 65 rulings found in no ledger are in `rulings.md` section 9. All four decision sessions have reported and a critic is going
over them; their decisions are marked "decided, not yet challenged".

## Read in this order

1. `overview.md`: two pages, system by system.
2. `issues/<system>.md`: one file at a time; each game file opens with its ten worst for play.
3. `rulings.md`, `proposals.md` (strife and decks first), `what_runs.md`, `unmerged.md`.

Look things up in `issues.md` (the list of files), `id_index.md` (any original id to its row) and `rows_as_collected.md`
(every row as first collected, unmerged, with full state notes).

## Counts

**1046 rows went in; 910 distinct rows came out.** Nothing was dropped: a merged row keeps every id and source
and shows the other wordings. 598 of the distinct rows are about the game (76 of them break play); the rest are tests
and tooling (115), code tidiness (154) and record-keeping (43). 258 distinct rows were written
down nowhere else before this collection.

Checked: 398 unchecked, 356 true, read, 107 true, run, 21 changed, 12 fixed, 8 closed as false, 3 already decided, 3 partly true, 2 in hand.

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

The merged audit report's 13 decisions have been decided, not yet challenged, elsewhere (`rulings.md` section 7).

## The most serious things

**Verified by running (V1), its ten to fix first.** 1: a town can be taken or burned in peacetime because one resident
belongs to another faction. 2: people give up their aims at random. 3: agreements never bind. 4: battles turn on which
side is listed first and how men are grouped. 5: a war outlives its declarer's seat and blocks both endings. 6:
confession without knowledge. 7: prisoners sent to the enemy. 8: one plot a person for ever. 9: sabotage never offered.
10: dismissal (Church officers cannot be dismissed; the dismissed are barred for life and not told). They head their
files in `issues/`.

The list below was gathered before V1.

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

One critic over all four decision files; thinning the tests and
explaining the 28 failures on `main`; making the season faster; the coordinator's verification of the lost findings.

## What was not checked, and how far to trust this

- **Each checker's table was read once and not re-checked**, apart from the rows noted as checked a second time. One row of mine was wrong and is corrected (dismissals do succeed).
- **Runs are mostly one season, seed 0.** No long run was made, so decline, stakes and the ending rest on older measurements.
- **Most harvest rows carry the harvest's status and were not re-checked**: see the checked counts above. Weights on harvest rows are the merging reader's.
- **Duplicates were merged by readers working from the row text**, in two passes plus a pass over textually close pairs; they checked no code for this. Some near-duplicates surely remain, and two 15 December audit findings were never merged with each other. Where a merged row joins different wordings, both are shown.
- **The system a row is filed under, its ten-worst place and its weight are readers' judgements.**
- **"Unchecked since" dates are approximate**: the latest date of the source that names the row.
- **The test suites were not run.** The 28 failures are recorded, not re-run.
- **The player's seat was not played** by this collection.
- **Godot:** nothing outside this repository was looked at.
- **Some content comes from Jordan's private pages**, in readers' own words with a few figures. The repository is public.
