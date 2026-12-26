# Known issues: where to read them

Collected on 26 December 2026 against `main` at `303638db5`. 1017 rows as collected became **912 distinct rows**.
Nothing was dropped: every merged row keeps all its ids and sources, and the unmerged rows are in `rows_as_collected.md`.

| file | what | distinct rows | breaks | weakens | small |
|---|---|---|---|---|---|
| `issues/war.md` | War, armies, mass battle | 129 | 22 | 78 | 29 |
| `issues/duels.md` | Duels, health, bodies | 26 | 1 | 19 | 6 |
| `issues/courts.md` | Offices, petitions, courts, custody | 99 | 17 | 62 | 20 |
| `issues/bonds.md` | Orders, unrest, bonds, peace, factions | 57 | 9 | 37 | 11 |
| `issues/food.md` | Food, goods, places, travel | 60 | 7 | 35 | 18 |
| `issues/world.md` | Events, strife, story, ending, content | 71 | 5 | 41 | 25 |
| `issues/knowledge.md` | Knowledge, news, argument, inquiry | 72 | 7 | 41 | 24 |
| `issues/choice.md` | How people choose, verbs, time, dice | 59 | 1 | 41 | 17 |
| `issues/seat.md` | Player's seat and Godot | 27 | 4 | 16 | 7 |
| `issues/tools.md` | Tests, instruments, build, tooling | 115 | 1 | 34 | 80 |
| `issues/tidy.md` | Code tidiness | 154 | 0 | 7 | 147 |
| `issues/records.md` | Record-keeping | 43 | 0 | 5 | 38 |

Also: `issues/carried.md` (plan cards not built, lane items, rows recorded as fixed or overtaken); `id_index.md` (every
original id and the row that now holds it); `overview.md` (two pages, system by system).

**Checked column:** 413 unchecked, 367 true, read, 93 true, run, 25 changed, 12 fixed, 2 in hand.
