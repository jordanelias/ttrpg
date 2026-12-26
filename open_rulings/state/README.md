# State of Valoria for workplan v19

Collected on 26 December 2026 against `main`'s code at `303638db5`. This folder records; it plans, ranks and decides
nothing. It is never merged to `main`.

## Status of this collection

DRAFT: the coordinator's verification files (V1, V2, the checked list of lost findings) and the deck folder were not
yet published when this was written.

## The files

| file | what it holds |
|---|---|
| `what_runs.md` | the commands run and their results; the nine requirements; system by system from a two-season run; where the nine have moved |
| `issues.md` | every known issue, one row each, by area |
| `proposals.md` | strife and decks (ruled in: v19 must build it); every plan and proposal since 22 December; the next-steps cards checked against `main`; proposals from the harvest |
| `rulings.md` | Jordan's rulings since 20 December and whether the game does them; what is being decided elsewhere |
| `unmerged.md` | unmerged branches, what is worth keeping, and corrections from the branch harvest |

## Counts

**Issue rows: 993** (section 2 of `issues.md`; plan cards and lane items in sections 3 and 4 are not counted). Of these, **298 were written down nowhere else** before this collection and 66 partly so.

| weight | PRESENT | CHANGED | FIXED | NOT CHECKED | IN HAND | all |
|---|---|---|---|---|---|---|
| breaks | 68 | 5 | 3 | 2 | 0 | 78 |
| weakens | 179 | 16 | 4 | 245 | 2 | 446 |
| small | 244 | 6 | 5 | 214 | 0 | 469 |
| all | 491 | 27 | 12 | 461 | 2 | 993 |

**Audit findings carried, row by row** (every finding id was found in `issues.md` by script):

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

The merged audit report's 13 decisions are being decided elsewhere (`rulings.md` section 7).

## The most serious things

These break play and were confirmed present, by a run or by reading the code, and several independent readers reported
them. **They are listed by subject, not ranked.**

- **Almost nothing leads to the next thing.** A death, a defeat, a lost town or a found plot prompts nobody; news of a death reaches almost nobody.
- **No peace and no treaties.** Computer-played rulers only ever offer homage (ties between forms are broken by list order), and agreements are not handed to the other party.
- **Courts barely decide, and nobody is arrested.** In one season, seed 0, no ruling was declared.
- **War:** a lord is not told that their town has fallen; a refused march uses up the province's one march; a ruler at a duchy cannot march; most held towns have nobody to defend them; recorded soldiers outside a unit are not fielded; one guard turns a few people into thousands of soldiers.
- **Offices and lands:** a refused appointment reads as filled; news of an empty post is missed; a dead person's lands are never offered to the heir.
- **Food and places:** with nobody acting, towns go hungry from season 5 and the realm declines; worn fields and harbours are hardly repaired; only five building plans ever exist.
- **Knowledge:** forged papers swell; lies mostly say a living person is gone and are believed; interviews are refused (418 of 445 in one season).
- **The player's seat:** acts are offered that the rules will refuse, with a chance printed beside them; a lost duel can cripple for life; no scene of the player's own opens.
- **Mass battle:** the same men grouped differently win 0 or 100 times in 100; Cannae is not reproduced; the roll to stand is still one per unit, against the ruling that each cell rolls.

## What is in hand elsewhere

Four decision sessions (war; land and unrest; people and power; the season and the seat); thinning the tests and
explaining the 28 failures on `main`; making the season faster; the coordinator's verification of the lost findings.

## What was not checked, and how far to trust this

- **Each checker's table was read once and not re-checked**, apart from the rows noted as checked a second time. One row of mine was wrong and is corrected (dismissals do succeed).
- **Runs are mostly one season, seed 0.** No long run was made, so decline, stakes and the ending rest on older measurements.
- **Most harvest rows carry the harvest's status and were not re-checked**: see the NOT CHECKED column above. Weights on harvest rows are the merging reader's.
- **Duplicates remain.** Readers matched harvest rows to rows already there when they read; harvest rows from different files can still describe one fault twice. The row count overstates the number of distinct faults.
- **Section 2.17** (118 findings of the 15 December audit) was added row for row without matching.
- **The test suites were not run.** The 28 failures are recorded, not re-run.
- **The player's seat was not played** by this collection.
- **Godot:** nothing outside this repository was looked at.
- **Some content comes from Jordan's private pages**, in readers' own words with a few figures. The repository is public.
