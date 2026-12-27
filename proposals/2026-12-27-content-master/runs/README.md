# The runs behind this folder

Run from the repository root with `PYTHONHASHSEED=0 PYTHONPATH=.` on the tree at `babcddcd`. Nothing here changes the engine; the prototype patches functions in memory. The scripts named for the main claims (`heresy`, `judged`, `argue`, `towhom`, `kinds`) carry their control; many of the readers' `slice_*` scripts only list or count what is there.

| script | what it shows |
|---|---|
| `heresy.py`, `heresy2.py` | one heresy, step by step, against the same person preaching obedience |
| `judge.py`, `argue.py` | what fills in a judge's mind, and who wins an argument, when the matter is given a subject |
| `judged.py ARM DRAW` (`WSEED` picks the world, `GAIN` the weight of a speech; a deed is at most 0.5, a killing 1.0) | one season after the speech. Arms: `shipped`; `heresy` (judged by creed and chargeable); `leanonly`, `chargeonly` (one of the two); `obedience` (control: the other sermon); `othermap` (control: another question's beliefs). The committed results are from the AIMS branch at `ab2a97ab` |
| `judged_table.py` | tabulates `judged_results.jsonl`, the 60 seasons of the line above |
| `towhom.py`, `towhom3.py` | does it matter whom a post was given to: the existing switch; the same rule stretched to appointments, as written and with its sign put right |
| `kinds.py` | every kind of thing people remember at the start: does anyone lean, is it proof, can it be charged |
| `census.py SEED` | one full season: who said, argued, accused what |
| `slice_choosing_aims.py` | whom each written aim is hung on |
| `slice_faith_heresy.py`, `slice_faith_caste.py` | what the Church's hunt is pointed at (a table; it runs no season); where descent already colours regard |
| `slice_offices_p1.py`, `_p2`, `_p4` | an appointment, a dismissal, a refusal: who thinks what |
| `slice_courts_c.py`, `_d`, `_e` | a verdict: who holds what, and what the judge's hatred changes |
| `slice_war_2.py`, `slice_war_3.py` | how a seeded grievance fades over twenty seasons (computed); walking out on one's house |
| `slice_places_hunger.py`, `slice_places_past.py` | a starved realm and whom it blames; a town's past |
| `slice_knowledge_secret.py`, `slice_argument_commit.py` | a learned secret; a sworn side in the room |
| `slice_bonds_1.py` to `_4` | who knows a friendship; what a friend's wrong weighs |
| `slice_strife_p1.py`, `_p2` | who hears of a rising put down |
