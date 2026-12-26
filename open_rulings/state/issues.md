# Known issues: where to read them

Collected on 26 December 2026 against `main` at `303638db5`. 1046 rows as collected became **910 distinct rows**.
Nothing was dropped: every merged row keeps all its ids and sources, and the unmerged rows are in `rows_as_collected.md`.

| file | what | distinct rows | breaks | weakens | small |
|---|---|---|---|---|---|
| `issues/war.md` | War, armies, mass battle | 129 | 23 | 79 | 27 |
| `issues/duels.md` | Duels, health, bodies | 26 | 1 | 19 | 6 |
| `issues/courts.md` | Offices, petitions, courts, custody | 100 | 19 | 62 | 19 |
| `issues/bonds.md` | Orders, unrest, bonds, peace, factions | 58 | 9 | 39 | 10 |
| `issues/food.md` | Food, goods, places, travel | 59 | 6 | 35 | 18 |
| `issues/world.md` | Events, strife, story, ending, content | 70 | 5 | 42 | 23 |
| `issues/knowledge.md` | Knowledge, news, argument, inquiry | 71 | 7 | 40 | 24 |
| `issues/choice.md` | How people choose, verbs, time, dice | 60 | 2 | 42 | 16 |
| `issues/seat.md` | Player's seat and Godot | 25 | 4 | 14 | 7 |
| `issues/tools.md` | Tests, instruments, build, tooling | 115 | 1 | 34 | 80 |
| `issues/tidy.md` | Code tidiness | 154 | 0 | 7 | 147 |
| `issues/records.md` | Record-keeping | 43 | 0 | 5 | 38 |

Also: `issues/carried.md` (plan cards not built, lane items, rows recorded as fixed or overtaken); `id_index.md` (every
original id and the row that now holds it); `overview.md` (two pages, system by system).

**Checked column:** 398 unchecked, 356 true, read, 107 true, run, 21 changed, 12 fixed, 8 closed as false, 3 already decided, 3 partly true, run, 2 in hand.
