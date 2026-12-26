# Known issues: where to read them

Collected on 26 December 2026 against `main` at `303638db5`. 993 rows as collected became **892 distinct rows**.
Nothing was dropped: every merged row keeps all its ids and sources, and the unmerged rows are in `rows_as_collected.md`.

| file | what | distinct rows | breaks | weakens | small |
|---|---|---|---|---|---|
| `issues/war.md` | War, armies, mass battle | 129 | 23 | 78 | 28 |
| `issues/duels.md` | Duels, health, bodies | 26 | 1 | 19 | 6 |
| `issues/courts.md` | Offices, petitions, courts, custody | 95 | 16 | 59 | 20 |
| `issues/bonds.md` | Orders, unrest, bonds, peace, factions | 54 | 9 | 34 | 11 |
| `issues/food.md` | Food, goods, places, travel | 57 | 6 | 33 | 18 |
| `issues/world.md` | Events, strife, story, ending, content | 63 | 4 | 34 | 25 |
| `issues/knowledge.md` | Knowledge, news, argument, inquiry | 72 | 7 | 41 | 24 |
| `issues/choice.md` | How people choose, verbs, time, dice | 58 | 1 | 38 | 19 |
| `issues/seat.md` | Player's seat and Godot | 27 | 4 | 16 | 7 |
| `issues/tools.md` | Tests, instruments, build, tooling | 115 | 1 | 34 | 80 |
| `issues/tidy.md` | Code tidiness | 154 | 0 | 7 | 147 |
| `issues/records.md` | Record-keeping | 42 | 0 | 5 | 37 |

Also: `issues/carried.md` (plan cards not built, lane items, rows recorded as fixed or overtaken); `id_index.md` (every
original id and the row that now holds it); `overview.md` (two pages, system by system).

**Checked column:** 418 unchecked, 363 true, read, 75 true, run, 22 changed, 12 fixed, 2 in hand.
