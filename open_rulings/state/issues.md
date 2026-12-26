# Known issues: where to read them

Collected on 26 December 2026 against `main` at `303638db5`. 1002 rows as collected became **901 distinct rows**.
Nothing was dropped: every merged row keeps all its ids and sources, and the unmerged rows are in `rows_as_collected.md`.

| file | what | distinct rows | breaks | weakens | small |
|---|---|---|---|---|---|
| `issues/war.md` | War, armies, mass battle | 129 | 22 | 78 | 29 |
| `issues/duels.md` | Duels, health, bodies | 26 | 1 | 19 | 6 |
| `issues/courts.md` | Offices, petitions, courts, custody | 98 | 17 | 61 | 20 |
| `issues/bonds.md` | Orders, unrest, bonds, peace, factions | 55 | 9 | 35 | 11 |
| `issues/food.md` | Food, goods, places, travel | 60 | 7 | 35 | 18 |
| `issues/world.md` | Events, strife, story, ending, content | 64 | 4 | 35 | 25 |
| `issues/knowledge.md` | Knowledge, news, argument, inquiry | 72 | 7 | 41 | 24 |
| `issues/choice.md` | How people choose, verbs, time, dice | 59 | 1 | 39 | 19 |
| `issues/seat.md` | Player's seat and Godot | 27 | 4 | 16 | 7 |
| `issues/tools.md` | Tests, instruments, build, tooling | 115 | 1 | 34 | 80 |
| `issues/tidy.md` | Code tidiness | 154 | 0 | 7 | 147 |
| `issues/records.md` | Record-keeping | 42 | 0 | 5 | 37 |

Also: `issues/carried.md` (plan cards not built, lane items, rows recorded as fixed or overtaken); `id_index.md` (every
original id and the row that now holds it); `overview.md` (two pages, system by system).

**Checked column:** 416 unchecked, 364 true, read, 82 true, run, 25 changed, 12 fixed, 2 in hand.
