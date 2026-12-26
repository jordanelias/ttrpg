# Audit E: war and armies across a season; mass battle

Auditor E. Code read and run: branch `claude/audit-data-1798254000` (game code 99fcb21e). Each finding says which other
branch it was also checked on. No game code changed.

## Premises, written before the code was read

- **War and armies across a season:** "The head of a faction declares war on another; soldiers are raised, drilled and formed
  into units, marched to an enemy place, fight whoever stands there and take the place; the beaten surrender or are taken
  prisoner; the war ends, and the soldiers go home."
- **Mass battle:** "When two armies meet, their units fight; numbers, order and position decide who wins; men die and are
  wounded in numbers that matter; the beaten flee, are pursued, and are weaker the next time."

## How the runs were made

"Saved runs" are `runs.tar.xz` (seeds 0 to 3 as built, plus the stress runs), read from their per-season records. My own
runs built the realm fresh at 99fcb21e with `PYTHONHASHSEED=0`. "Both branches" means also run on `origin/claude/mb-cells`
(6c94d3a8). Army and war lines quoted as present on `origin/main` (cfdf0bdd), wave 3 (58f1f53f) and mb-cells were checked
there only where the row says so; `origin/main` does not yet hold the meeting-on-the-road rule.

---

## Slice: war and armies across a season

**Premise:** as above. **Verdict: does not hold.** A war can be declared and armies do march and fight, but the chain
breaks at the end that matters (nobody takes the place) and at several joints before it.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| War | vertical, horizontal | premise | breaks play | You march into an enemy town, win or walk in, and the town is still theirs. Next season you march on it again. | Saved runs seeds 0–3: 125 wins or unopposed entries onto another faction's land, 80 marcher-and-place pairs, **0** where the marcher later held the place. At 17 of them the marcher tried something: 16 times `surrender` (the holder's act, refused as `surrender.unauthorized`), once `seize_place` (resisted). The same march repeats up to 5 times. A won field moves people, never title, by design (`loop/effects_combat.py::_eff_march`, "R-6"). | Offices; How characters choose | Yes: should a won field hand over the town, or make taking it the natural next act? Leaving it: war cannot change the map through fighting. |
| War | top-down | premise | weakens play | An army attacks another faction with no war declared, and nothing treats it as different. | Saved runs: 12 fought fields between factions with no declaration (8 lost, 4 won), e.g. seed 0 season 5 day 6, Magnus Vaynard on Stillhelm; seed 0 declares no Varfell–Crown war. The march action asks only for a seat that may give orders (`verb_table.yaml: march`). | Law and courts | Yes: must a war be declared before a march on another's land? Yes makes declaring matter; no should then carry some cost. |
| War | bottom-up | premise | breaks play (for the Church) | The head of the Church declares war and no war ever starts. | Church may declare (Arne Himlensendt) but the war counts only once someone who can muster joins it (the two Templar leaders). Saved runs: no Templar ever tried, across the Church's declarations in seed 1 and the forced-war run. My run (seed 1): both are offered the choice; it usually ranks low (31st of 39, 64th of 107; once 10th of 63) because they read their own Church's war paper as something they dislike (regard −0.25 to −0.33; why was not traced). Forced to join, the war goes live at once. | How characters choose; Bonds | Yes: does a head's declaration bind those who muster for him, or may they sit it out? |
| War | top-down | premise | weakens play | Wars start in the first season of every game, before anything has happened, and seldom later. | Declaring needs only a disliked rival: every one of the six heads starts with two or three factions he reads below indifference (built realm, seed 0). It has no roll and no cost, and gains nothing. 2 to 4 declarations in season 1 of all four seeds; the news that prompted most was simply learning that some person exists (`exists:Person` in the saved scenes). | Bonds; How characters choose | Yes: what should a declaration cost or require, and what should a head stand to gain? |
| War | horizontal, lateral | premise | weakens play | When two hostile columns meet on a road, the side that was declared on always goes home, however large it is, even before a single man. No battle is ever fought on the road. | `queries/world_q.py::gives_way` turns back the host of the faction the war was declared **on**; it reads no numbers. Saved runs: the Crown's captain is turned back three times running in seed 1. Undeclared marchers never meet at all. Answer to the brief's question: **not sound**. | Mass battle | Yes: who gives way (smaller host, or neither and they fight). The current rule means an attacked faction cannot strike back along the same road. |
| War | bottom-up, horizontal | premise | weakens play | Which factions have an army at all differs from game to game by luck, and some "armies" are empty. | Built eight realms (seeds 0–7): Altonia and Löwenritter never have one; seed 1 only Varfell does; the Church has none, 0 men or 500. Starting armies are raised by dice at world creation (`boot/army_presets.py` says so). | Time and world setup | Yes: should starting armies be written into the world rather than rolled? |
| War | vertical | premise | breaks play | A faction's recorded army mostly does not show up: Varfell's 3,750 men fight as nobody's army; the Crown's 3,950 field 1,750. | Men not assigned to a unit are not fielded. Seed 0: Hafenmark 2,225 recorded, 1,000 fielded; Crown 3,950 / 1,750; Varfell 3,750 / no army (seed 3 the same). | Mass battle | No: a fault to fix. |
| War | bottom-up | premise | weakens play | Nobody recruits, forms or orders troops, so armies never change; armies stay on a peacetime footing through a war. | 34 season-runs: `recruit` 5 tries, `form_unit` 1, `assign_troops` 2, `order_unit` 1, `disband_unit` 1, `discharge_troops` 5, against 580 marches. In my seed 0 run every army still read "peace" in season 4 with wars live. Forced, the actions work (`stress.md`). | How characters choose | No |
| War | vertical | premise | weakens play | The "surrender" choice is on lists all the time and never once works. | 82,240 offers, 247 tries, 0 done. It needs a standing siege; the siege option ships switched off (`rosters.yaml: march_postures: [storm]`), so no siege can exist. Same setting on `origin/main`, wave 3 and mb-cells by reading. | Places | No, unless the siege is meant to stay off; then surrender should go with it. |
| War | bottom-up | premise | weakens play | The beaten are never taken prisoner. | Battle counts men "captured" and writes them nowhere ("custody is not wired", `_eff_march`); `capture` 5 tries, 0 done in saved runs, 13 tries 0 done under forcing. | Law and courts; Personal combat | No |
| War | horizontal | premise | small | The same person leaves the same war over and over. | Seed 0: one person (Edeyja) records giving up their pledge to the Altonia–Varfell war 7 times. No war ends by peace in any run (auditor C's subject). | Bonds | No |
| War | vertical | premise | small | Two drill orders in three are refused with no reason in words. | `train` 1,584 tries, 1,058 refused (`metrics.md`, `by_slice.md`). Which clause refuses was not traced. | How characters choose | No |

What held: only a head of a faction can declare (`premises.md` P9, re-read in code); a declaration is made at the fold
with real refusals; marches take days and arrive; a won field moves the victors' presence; losses write back to the army's
rows (Hafenmark 2,225 to 2,201 after a lost field, my seed 0 run).

## Slice: mass battle

**Premise:** as above. **Verdict: partly holds.** Larger armies with units usually win and flank and rear decide fields;
but who counts as a soldier, how many die, and what it does to a named person are far from what the words say.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Battle | vertical | premise | breaks play | Every named person is a thousand soldiers. A king with his children marches as 7,000; a lone reeve defends a town with 1,000 and can rout an army. | A side without an army is sized from headcount, 1,000 troops a person (`troop_types/recruitment.py::under_arms_cap`). My runs: seed 1 season 2, the King, four others and his guard (weight 7) against Maret Uln alone; seed 0 season 3, Inge Baralta's army attacks Frieda Kessler alone and is the side that routs. | War; Personal combat | Yes: should a person with no army fight as one person (or a handful)? Keeping it: raising an army is pointless. |
| Battle | bottom-up, horizontal | premise | breaks play | Lose one field and a named character is left all but dead: condition 1 out of 1,000. | Saved runs seeds 0–3: 74 injuries to named people from fields; **35** left at 10 or less of 1,000, 16 at 11–500, 23 above 500 (e.g. seed 0 season 1, Theodor Kreutz 1000 → 1). | Health; Personal combat | Yes: how badly should a defeat hurt the people who led it? |
| Battle | horizontal | premise | weakens play | A clash of 100,000 against 100,000 is over in moments with a few hundred lost; a skirmish of 1,000 against 1,000 loses a quarter. | My runs, both branches: 100k v 100k ends in 2–5 ticks with 98.1–99.8% of each side left; 1k v 1k leaves 76% (mean of 20). Casualty share falls as size rises. | War | Yes: what share of a beaten army should be lost? |
| Battle | lateral | premise | weakens play | An army taken in the rear collapses at once having lost two men. | My runs, both branches: 800 attackers, front and rear, against 3,200: defender broke 20 of 20 with 3,198 left; the same 800 all in front, 0 of 20. | — | Same ruling as the row above |
| Battle | top-down | premise | weakens play | No commander makes any choice once the fighting starts. | `Fixtures npc_decider_roles = ()` and `rosters.yaml: window_responses: rows: []` ("SHIPPED EMPTY"): an unplayed commander answers every window with nothing; no shipped client has a decider for a field (`seam/wrappers/mass_battle.py::resolve`). | War; The player seat | No, unless silence is intended |
| Battle | horizontal | premise | small | Two equal companies often fight to no result. | 1k v 1k, 20 fields: 10 undecided at 99fcb21e, **2** on mb-cells, so largely mended there. Listed so it is not reported twice. | — | No |

Held: flank and rear against same-number controls (both branches); 10-to-1 with orders of battle always wins and 1.5k
against 15k never does (`battles.md` 1.2); a side with nobody loses in 2 ticks; the same seed gives the same field.

