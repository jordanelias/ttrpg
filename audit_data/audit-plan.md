# Audit of every slice of the game: the plan

## Order of work

1. **Stress tests and simulations** (running now) on a snapshot holding all finished work, merged or not. Their output is
   arranged by slice and by direction, so every auditor starts from the same data.
2. **One audit per slice**, after the data is in: a premise check (does the running code do what its words say) and a NERS
   audit (Necessary, Elegant, Robust, Smooth, as the project defines them).
3. **Two whole-game reviews**: story quality, and what a player can do (which also audits the player's seat).
4. **One merged report**, readable by slice and by direction.

## The slices and who audits them

Fourteen slices and the player's seat. A script (`map.py`, beside this file) checks that all 75 actions and all 172
game-code files each belong to exactly one slice; test files, hand-run instruments and registers of known gaps are left out.

| Auditor | Slice | Actions | Code files |
|---|---|---|---|
| A | Food and goods | 6 | 6 |
| A | Places, buildings, health, migration | 7 | 9 |
| B | Offices, seats, succession | 6 | 5 |
| B | Petitions, councils, law and courts | 10 | 8 |
| C | Orders, obedience, loyalty, unrest | 6 | 5 |
| C | Bonds, pledges, peace and factions | 7 | 6 |
| D | Knowledge, rumour, records, secrets | 13 | 10 |
| D | Argument and social contest | 3 | 10 |
| E | War and armies across a season | 14 | 4 |
| E | Mass battle | 0 | 34 |
| F | Personal combat and duels | 3 | 18 |
| F | Dice, odds and shared foundations | 0 | 7 |
| G | How characters choose | 0 | 12 |
| G | Time, turn order, world setup, ending | 0 | 37 |
| Gameplay review | The player's seat | 0 | 1 |

Slices are paired where they share code, so each auditor reads it once.

**Models.** Each of the seven auditors is a Sonnet session: it runs the premise checks, which is bounded work done by
running the game. Inside it, one Opus reviewer at extra-high effort does the NERS audit and tries to break the premise
findings. The two whole-game reviews are Opus at extra-high effort.

## How findings are organised

Every finding is one record with these fields, so that the report can be sorted either way:

| field | values |
|---|---|
| slice | one of the fifteen above |
| direction | one primary direction, below |
| test | premise, N, E, R or S |
| severity | breaks play / weakens play / small |
| what happens | plain words, what a player would see |
| evidence | the run and command, and file and line |
| related slices | where the fault crosses a boundary |
| needs your ruling | yes, with the choice and its consequence / no |

**The six directions.** These readings are mine, drawn from the project's review methods, so that all auditors sort alike:

| direction | the question |
|---|---|
| top-down | does a decision or pressure from above reach the people and places below? |
| bottom-up | does what people do or suffer add up and reach those above? |
| vertical | do the handoffs between person, place, faction and realm work both ways? |
| lateral | do slices at the same level affect one another as they should? |
| horizontal | over many seasons, does it carry over, build up, and end? |
| diagonal | do effects cross both level and subject, such as a private grudge changing a war? |

**Coverage rule.** Every slice answers every direction: findings, or "checked and holds" with what was checked, or "does
not apply" with why. An empty cell is an incomplete audit.

**The merged report** has: the verdict; a table of slices against directions showing where the faults are; findings by
slice; the same findings by direction; faults that cross slices; and the few choices that are yours.

## What is not re-audited

- Movement, formation and frontage in battle: audited yesterday. Auditor E covers the rest of battle and cites it.
- Whether a town must be fed by someone's action: you have ruled. Auditor A audits the food slice against your rule.

## Risk

The seven-day usage limit stood at 80% early on the 25th. If it runs out, auditors stop; each saves its findings as it
goes, so a partial report is possible, with the unaudited cells marked.
