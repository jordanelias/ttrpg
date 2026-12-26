# Known issues: where to read them

Collected on 26 December 2026 against `main` at `303638db5`. 1103 rows as collected became **952 distinct rows**.
Nothing was dropped: every merged row keeps all its ids and sources, and the unmerged rows are in `rows_as_collected.md`.

| file | what | distinct rows | breaks | weakens | small |
|---|---|---|---|---|---|
| `issues/war.md` | War, armies, mass battle | 136 | 23 | 79 | 34 |
| `issues/duels.md` | Duels, health, bodies | 26 | 1 | 19 | 6 |
| `issues/courts.md` | Offices, petitions, courts, custody | 124 | 19 | 62 | 43 |
| `issues/bonds.md` | Orders, unrest, bonds, peace, factions | 60 | 10 | 40 | 10 |
| `issues/food.md` | Food, goods, places, travel | 65 | 7 | 34 | 24 |
| `issues/world.md` | Events, strife, story, ending, content | 70 | 6 | 42 | 22 |
| `issues/knowledge.md` | Knowledge, news, argument, inquiry | 72 | 8 | 40 | 24 |
| `issues/choice.md` | How people choose, verbs, time, dice | 62 | 2 | 42 | 18 |
| `issues/seat.md` | Player's seat and Godot | 24 | 4 | 13 | 7 |
| `issues/tools.md` | Tests, instruments, build, tooling | 116 | 1 | 34 | 81 |
| `issues/tidy.md` | Code tidiness | 154 | 0 | 7 | 147 |
| `issues/records.md` | Record-keeping | 43 | 0 | 5 | 38 |

Also: `issues/carried.md` (plan cards not built, lane items, rows recorded as fixed or overtaken); `id_index.md` (every
original id and the row that now holds it); `overview.md` (two pages, system by system).

**Checked column:** 425 unchecked, 350 true, read, 115 true, run, 22 changed, 12 fixed, 11 closed as false, 10 partly true, run, 3 already decided, 2 in hand, 2 not settled (read only).
