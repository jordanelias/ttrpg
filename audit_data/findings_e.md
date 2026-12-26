# Audit E: war and armies across a season; mass battle

Auditor E. Code read and run: branch `claude/audit-data-1798254000` (game code 99fcb21e). Each finding says which other
branch it was also checked on. No game code changed.

## In short

- **War: the premise does not hold.** The worst: the lord of an invaded land almost never hears of it; an order to march
  that never sets out uses up the province's one march of the season; most towns have nobody to defend them.
- **Mass battle: partly holds.** Most fights are brawls between a few named people with no soldiers in them, and one guard
  switches everyone to a thousand soldiers each.
- Two of this audit's first premise findings were wrong or misattributed and are corrected below (marked **Corrected**).
- Rows marked **R** come from the single NERS reviewer. Per the brief they were not re-audited, so they are its
  observations, not checked a second time.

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

**Premise:** as above. **Verdict: does not hold.** A war can be declared, armies march and fight, and towns do change
hands, but the chain breaks at several joints: news, orders, defenders, and who can take a place.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| War | vertical, horizontal | premise | weakens play | **Corrected.** A won fight does not hand over the town; another officer of the marcher's faction must take it, and in practice only one faction does. | Saved runs seeds 0–3: 125 wins or unopposed entries onto another's land; the marcher himself never ended holding the place (0 of 80 marcher-and-place pairs), but his faction took it for 12 of those pairs (11 of 73 faction-and-place pairs on the reviewer's count), always by the same Altonian officer (R). An earlier version of this row said war cannot change the map: wrong. That the victor chooses is ruled (A-66). | Offices; How characters choose | No: the choice is ruled. See the Löwenritter row below. |
| War | top-down | premise | small | **Corrected.** An army attacks another faction with no war declared. | Saved runs: 12 fought fields with no declaration (8 lost, 4 won). A march without a war is ruled allowed and the landholder is meant to dislike it (A-103, A-68), and war does change how an entry is read (R). The dislike does not form because the news does not arrive (first NERS row). | Law and courts | No |
| War | bottom-up | premise | breaks play (for the Church) | The head of the Church declares war and no war ever starts. | Church may declare (Arne Himlensendt) but the war counts only once someone who can muster joins it (the two Templar leaders). Saved runs: no Templar ever tried, across the Church's declarations in seed 1 and the forced-war run. My run (seed 1): both are offered the choice; it usually ranks low (31st of 39, 64th of 107; once 10th of 63) because they read their own Church's war paper as something they dislike (regard −0.25 to −0.33; why was not traced). Forced to join, the war goes live at once. | How characters choose; Bonds | Yes: does a head's declaration bind those who muster for him, or may they sit it out? |
| War | top-down | premise | weakens play | Wars start in the first season of every game, before anything has happened, and seldom later. | Declaring needs only a disliked rival: every one of the six heads starts with two or three factions he reads below indifference (built realm, seed 0). It has no roll and no cost, and gains nothing. 2 to 4 declarations in season 1 of all four seeds; the news that prompted most was simply learning that some person exists (`exists:Person` in the saved scenes). | Bonds; How characters choose | Yes: what should a declaration cost or require, and what should a head stand to gain? |
| War | horizontal, lateral | premise | weakens play | When two hostile columns meet on a road, the side that was declared on always goes home, however large it is, even before a single man. No battle is ever fought on the road. | `queries/world_q.py::gives_way` turns back the host of the faction the war was declared **on**; it reads no numbers. Saved runs: the Crown's captain is turned back three times running in seed 1. Undeclared marchers never meet at all. Answer to the brief's question: **not sound**. | Mass battle | Yes: who gives way (smaller host, or neither and they fight). The current rule means an attacked faction cannot strike back along the same road. |
| War | bottom-up, horizontal | premise | weakens play | Which factions have an army at all differs from game to game by luck, and some "armies" are empty. | Built eight realms (seeds 0–7): Altonia and Löwenritter never have one; seed 1 only Varfell does; the Church has none, 0 men or 500. Starting armies are raised by dice at world creation (`boot/army_presets.py` says so). | Time and world setup | Yes: should starting armies be written into the world rather than rolled? |
| War | vertical | premise | breaks play | A faction's recorded army mostly does not show up: Varfell's 3,750 men fight as nobody's army; the Crown's 3,950 field 1,750. | Men not assigned to a unit are not fielded. Seed 0: Hafenmark 2,225 recorded, 1,000 fielded; Crown 3,950 / 1,750; Varfell 3,750 / no army (seed 3 the same). | Mass battle | No: a fault to fix. |
| War | bottom-up | premise | weakens play | Nobody recruits, forms or orders troops, so armies never change; armies stay on a peacetime footing through a war. | 34 season-runs: `recruit` 5 tries, `form_unit` 1, `assign_troops` 2, `order_unit` 1, `disband_unit` 1, `discharge_troops` 5, against 580 marches. In my seed 0 run every army still read "peace" in season 4 with wars live. Forced, the actions work (`stress.md`). | How characters choose | No |
| War | vertical | premise | weakens play | The "surrender" choice is on lists all the time and never once works. | 82,240 offers, 247 tries, 0 done. It needs a standing siege; the siege option ships switched off (`rosters.yaml: march_postures: [storm]`), so no siege can exist. Same setting on `origin/main`, wave 3 and mb-cells by reading. | Places | No, unless the siege is meant to stay off; then surrender should go with it. |
| War | bottom-up | premise | weakens play | The beaten are never taken prisoner. | Battle counts men "captured" and writes them nowhere ("custody is not wired", `_eff_march`); `capture` 5 tries, 0 done in saved runs, 13 tries 0 done under forcing. | Law and courts; Personal combat | No |
| War | horizontal | premise | small | The same person leaves the same war over and over. | Seed 0: one person (Edeyja) records giving up their pledge to the Altonia–Varfell war 7 times. No war ends by peace in any run (auditor C's subject). | Bonds | No |
| War | vertical | premise | small | **Corrected.** Two drill orders in three are refused. | `train` 1,584 tries, 1,058 refused. A reason is recorded for most (in 727 of 1,030 the other person was not there); 185 have none (R). | How characters choose | No |

What held: only a head of a faction can declare (`premises.md` P9, re-read in code); a declaration is made at the fold
with real refusals; marches take days and arrive; a won field moves the victors' presence; losses write back to the army's
rows (Hafenmark 2,225 to 2,201 after a lost field, my seed 0 run).

## Slice: mass battle

**Premise:** as above. **Verdict: partly holds.** More people generally win and position matters; but what counts as a
soldier changes with who is present, and what a defeat does to a named person is far from what the words say. Of 50 fought
fields in the saved runs, 37 were between named people only and 13 had soldiers (R).

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Battle | vertical | premise | breaks play | **Narrowed.** Wherever a guard or army is present, every named person there is a thousand soldiers (13 of 50 fields; the rest are person against person). | `troop_types/recruitment.py::under_arms_cap`; my runs: the King, four others and his guard (weight 7) against Maret Uln alone; Inge Baralta's army attacks Frieda Kessler alone and is the side that routs. My probe watched only the soldiers' path, so its "fields 0" lines missed brawls (R). | War; Personal combat | Yes: what is a named person worth beside soldiers? |
| Battle | bottom-up, horizontal | premise | breaks play | **Corrected cause.** Lose one brawl and a named character is left all but dead: condition 1 out of 1,000. | Saved runs: 74 injuries to named people from fights a march started; 35 left at 10 or less of 1,000. All 35 come from fights between named people with no soldiers; where soldiers fought no leader lost more than half (R). | Health; Personal combat | Yes: how badly should losing such a fight hurt? |
| Battle | horizontal | premise | small | **Weakened.** Very large clashes end in moments with a few hundred lost. | My runs, both branches: 100k v 100k ends in 2–5 ticks, 98.1–99.8% left. The reviewer found no way to reach that size in play (largest about 11,000; at 10,000 a side 76% are left, as at 1,000); lopsided fields above 10,000 lose about 2% (`battles.md`) (R). | War | No |
| Battle | lateral | premise | small | A force taken in the rear collapses at once having lost two men. | My runs, both branches: front and rear, defender broke 20 of 20 with 3,198 of 3,200 left; same numbers all in front, 0 of 20. The units were placed by hand; the season builds no such placing (`battles.md` 1.3) (R). | — | Same as the casualty question above |
| Battle | top-down | premise | weakens play | No commander makes any choice once the fighting starts. | `Fixtures npc_decider_roles = ()` and `rosters.yaml: window_responses: rows: []` ("SHIPPED EMPTY"): an unplayed commander answers every window with nothing; no shipped client has a decider for a field (`seam/wrappers/mass_battle.py::resolve`). | War; The player seat | No, unless silence is intended |
| Battle | horizontal | premise | small | Two equal companies often fight to no result. | 1k v 1k: 10 of 20 undecided at 99fcb21e, 2 of 20 on mb-cells; on 40 fields each the reviewer got 20 and 12 (R). So it is eased there, not mended. | — | No |

Held: flank and rear against same-number controls (both branches); 10-to-1 with orders of battle always wins and 1.5k
against 15k never does (`battles.md` 1.2); a side with nobody loses in 2 ticks; the same seed gives the same field.


## The questions put to auditor E

- **One army giving way when two meet: sound?** No. It turns back the declared-on side whatever the sizes
  (`queries/world_q.py::gives_way`), and the code marks it as the owner's to decide.
- **Why does the Church never answer a call to war?** The war counts only when a Templar leader pledges to it. They are
  offered the pledge and rank it low; forced, the war starts. The rule is ruled (A-20); why they score their own
  Church's war as disliked was not traced.
- **Does anything give a head a reason to declare?** A starting dislike of a rival is enough, and nothing weighs against
  it or rewards it. That is why wars open in season 1.
- Movement and formation were already audited and were not redone.

## Premise coverage

### War and armies

| direction | premise |
|---|---|
| top-down | finding: a march needs no war (ruled); a declaration costs nothing and wars open in season 1 |
| bottom-up | finding: the Church's war never starts; armies are never recruited or ordered; no prisoners |
| vertical | finding: recorded armies are not fielded; surrender can never work |
| lateral | finding: on a road the declared-on side always goes home |
| horizontal | finding: the same march repeats on the same town; the same pledge is dropped again and again |
| diagonal | holds: searched the run records for a war changing a town's hunger or a court's docket and found no logged chain either way; private grievances reach a march (reviewer, `march_occasions`) |

### Mass battle

| direction | premise |
|---|---|
| top-down | finding: no commander chooses once fighting starts |
| bottom-up | finding: losing a brawl leaves a named person at 1 of 1,000 |
| vertical | finding: one guard turns everyone present into a thousand soldiers |
| lateral | finding: a rear attack breaks a force with two lost (hand-placed test only) |
| horizontal | finding: equal small companies often reach no result |
| diagonal | does not apply: the premise is about one fight; effects across both level and subject are scored under N, E, R and S |

# NERS audit (one reviewer, one round)

Its scripts were in its scratch folder and are not kept in this branch.

### SLICE 1: WAR AND ARMIES ACROSS A SEASON

#### (a) Verdicts

- **Necessary: holds for marching and taking a place; fails for most of the army actions.** Cut `march` or `seize_place` and conquest dies: Altonia goes from 1 town to 6 (seed 0) and from 1 to 7 (seed 2), and the Crown from 15 to 6 (seed 2). Cut `declare` and less dies than it seems, because a march needs no war by ruling; what dies is the harsher reading of an entry, two hosts meeting on a road, and an army helping against a shared enemy. Cut `recruit`, `form_unit`, `assign_troops`, `order_unit`, `disband_unit` and `discharge_troops` and nothing seen in 34 season-runs changes (5 completions in all). Cut `surrender` and nothing dies: no siege can exist to surrender to. Overturned if any run shows a player or character changing a war's result through the six army actions.
- **Elegant (scored last): weak.** 14 actions, of which 9 were completed twice or less in 34 season-runs. `declare` and `surrender` put 128,211 rows on people's lists for 17 successes. The part that works (march, arrive, take) is simple and readable.
- **Robust: passes on stories without a player, fails on completeness and choice.** Untouched, the game produces a three-person band that conquers half the Crown and its capital. But the wronged side cannot answer, and raising an army is worse than not raising one.
- **Smooth: fails upward, holds downward.** An order from above does move people (271 marches ordered, 128 arrivals). News of the result does not climb back.

#### (b) New findings

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| War R | bottom-up, vertical | S | breaks play | You are King. Five of your towns fall over three seasons and nobody tells you. You feel nothing toward the people who took them. | `know.py`, `know2.py` on worlds I ran: the head of the invaded side held any memory of 0 of 16 enemy entries, wins and seizures on his land (seed 2, three seasons), 1 of 19 (seed 0, three seasons), 5 of 18 (seed 2, four seasons); at the end of season 4 the King had not heard his capital had fallen. His regard for every Altonian was exactly 0.0 after losing five towns. Cause: a won field or a seizure is news only inside the settlement where it happened, while a court listing is news to the whole realm (`rosters.yaml` 467-481, `event_reach`). Nobody carries it either: in 34 season-runs, no `tell` was about a seized town. Same on `origin/main` cfdf0bdd and wave 3 58f1f53f: 0 of 8 each, two seasons. | Knowledge; Bonds | Yes: should losing a town reach the lord of that land by itself, as a court listing does? Leaving it to word of mouth needs someone with a reason to carry it; today nobody does. |
| War R | top-down, horizontal | S, R | breaks play | You order a march. It is refused on the spot, and now nobody at all may march on that province until next season. | The one-march-a-season limit counts orders that never set out. Saved runs: 90 orders refused the moment they were given; 116 of the 305 refusals for the limit were caused only by such orders (`cap.py`); stress runs 69 of 228 (`r2.py`). Hand-built (`stil.py`): Magnus's order dies on day 1, Zoe's real march on day 5 is refused; without his order hers sets out. Seed 2 after the capital falls: 16 orders to march on that province in seasons 5-8, none set out; in seasons 5, 7 and 8 the slot was spent by a dead order from the King or the Duke of Varfell (`king.py`). `marches_into` (`queries/world_q.py`) has the same rule on `origin/main` and wave 3. | Law and courts | No: a fault. The limit itself is ruled (ED-IN-0317); count only marches that set out. |
| War R | top-down | R | breaks play | Your King or Duke is "at the duchy". Every march he orders is refused, though the list keeps offering it. | A ruler standing at a duchy, not in a town or province, gathers nobody: `march_origin` returns nothing for a duchy (`world_q.py` 4124-4131). 45 of the 90 orders refused on the spot were given from a duchy (`gap.py`). Magnus Vaynard, who holds Varfell's 3,750 men, ends 15 seasons there across the saved runs (`duchy.py`). Same on `origin/main` and wave 3 (`stilv.py`). Another 27 are one man (Vidar Haldorsen) standing in the ruined town of Goldenfurt; not traced. | Places; Time and setup | No: a fault. |
| War R | bottom-up | R, N | breaks play | You walk into a walled town and nothing stops you. | At the start of every game (seeds 0-2) 26 of 37 held towns have nobody to defend them, 11 have only named people, none has a soldier (`garr.py`; 27 of 37 on `origin/main` and wave 3). The owner chose the garrison's condition as a town's strength (`fortification_of` docstring), but it is read only when soldiers fight: 13 of 157 arrivals at a place. 107 were unopposed, past walls at full strength in 37 of 41 towns. | Mass battle; Places | Yes: should a town's garrison fight when nobody of name is there? Yes makes sieges and armies matter; no leaves most of the realm open to anyone who walks in. |
| War R | vertical | S | weakens play | Your guard marches out with you, but if your own capital is attacked they do not count. | Attackers gather faction members and the sworn guard (`seat_people_at`); defenders gather members only (`mass_battle.py` 652, `mustered`). Hand-built at the capital with the King away (`cap2.py`): three Altonians beat the six royals there 20 of 20; with the guard counted they win 0 of 8. Same lines on `origin/main`, wave 3 and mb-cells. | Mass battle; Offices | No: a fault. The rule already says retainers fight (`seat_people_at`). |
| War R | vertical | R | weakens play | The Loewenritter march into Crown towns season after season and can never take one. | 23 entries, 15 of them real occupations, 0 attempts to take the place (`occ.py`): none of their offices grants the power (`offices.yaml`, `off_grand_master`: `[convene, dispatch]`). More widely, all 13 towns taken after a march were taken by Altonia; Varfell occupied 11 and tried none; the Crown occupied 20 and tried 2. | Offices | Yes: may the Loewenritter take land? If not, they need another reason to march. |
| War R | lateral | R | weakens play | An enemy enters your province; you may not march there to drive him out until next season, because he already used the one march. | The limit is shared by every side. 50 times a lord was refused a march into his own province because another faction had marched there first that season (`last.py`). | Mass battle | Yes: count the limit per side, or keep it? Kept, the first mover is safe for a season. |
| War R | horizontal | R | weakens play | Raising an army is the worse choice. | Altonia has no army and took 13 towns after marching; the three factions with armies took none that way. A few nobles cost nothing, meet no defenders in most towns, and never die (row in slice 2). The played Duke marched 17 times, every arrival unopposed, his 3,750 men never used (`seat_duke.md`). An upper bound: no two-sided test of a whole campaign exists. | Mass battle | Follows from the garrison ruling above. |
| War R | top-down | E | weakens play | You are offered "declare war on" a rumour, a plot, or somebody else's war. | 177 of 194 declarations were refused; 123 were aimed at something that is not a faction, e.g. Arne Himlensendt against the word that Frieda Kessler made a pledge, 7 times (`decl.py`, `decl2.py`); `seat_duke.md` 137, 211, 285. The action accepts any statement (`verb_table.yaml`, `declare`: `referent_class: Proposition`; same on `origin/main`). | How characters choose; Bonds | No: offer factions only. |
| War R | bottom-up | E | small | "March refused", with no reason. | The reason (another march went there first) is recorded but kept from everyone by design (`data/requires.py` 874), so the player reads only that the place exists: `seat_duke.md` 252, 336, 491. | The player seat | No |

#### (c) Coverage

| direction | Necessary | Elegant | Robust | Smooth |
|---|---|---|---|---|
| top-down | holds: cut `march` and no order moves anyone; 271 ordered, 128 arrivals | finding: war offered against rumours | finding: a ruler at his duchy cannot march | finding: a dead order blocks real ones |
| bottom-up | holds: cut the write-back of losses and defeat leaves no trace; Hafenmark's army 2,225 to 2,201, Gelbgrund's people 1000 to 976 | finding: refusals give no reason | finding: undefended towns | finding: rulers never hear |
| vertical | finding: six army actions and `surrender` can go, and nothing seen in play dies | finding: 9 of 14 actions done twice or less | finding: the Loewenritter can never take a town | finding: guard counts in attack, not defence |
| lateral | holds, narrowed: an entry is read as an attack 56 of 90 times at war, 3 of 10 without | holds: one rule says who defends, used both to offer the march and to fight it (`field_defender`) | finding: one march shared by all sides | holds: 423 acts in other slices were prompted by war events (`by_slice.md`) |
| horizontal | holds: conquest builds up, Altonia 1 to 7 towns over 8 seasons | holds: a war is read from live pledges each time, nothing extra is kept (`at_war`) | finding: raising an army is the worse choice | finding: the capital cannot be marched on for four seasons |
| diagonal | holds: a private grievance is a ruled reason to march (`march_occasions`), and 12 fights had no declared war | holds: grudge, claim and war reach a march through that one list; read in code | holds: one person's choices redraw the map (Zoe Palaiologina: 10 of 17 wars, 50 arrivals) | finding: the ruled dislike of an invader does not form, because the landholder does not hear (first row) |

---

### SLICE 2: MASS BATTLE

#### (a) Verdicts

- **Necessary: holds, narrowed.** The soldiers' battle decides 13 of 50 fights; cut it and guards, armies, walls and standing orders lose their only use. The fight between named people decides the other 37. What can go is counting a named person as 1,000 soldiers: guards and army papers already supply soldiers, and all that dies is a lone reeve beating an army.
- **Elegant (scored last): fails on being predictable.** Inside each kind of fight, more people means more wins. But whether a fight will be a brawl or a battle turns on one guard being present, and nothing tells the player.
- **Robust: partly.** Fair and complete inside each kind. Fails over time: wounds barely matter and nobody ever dies.
- **Smooth: fails.** Two scales for one person, and walls, morale and orders are lost when the fight is between named people.

#### (b) New findings

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Battle R | vertical | S, E | breaks play | Alone you are one swordsman. Bring one guard, or meet one, and you and every noble there become a thousand soldiers each. | If both sides are named people only, they fight one another person by person; if any guard or army is present, every person counts as 1,000 (`mass_battle.py` 397-403, `squad_field`). Hand-built (`switch.py`): Njal alone against three loses 20 of 20 and is left near death each time; Njal with a guard wins 20 of 20 and is hardly touched. | War; Personal combat | Yes: what is a named person worth beside soldiers? One fighter keeps armies meaningful; 1,000 keeps today's odds. |
| Battle R | lateral, diagonal | S | breaks play | Two people take the walled capital of the realm from four royals. No soldier is there on either side. | Seed 2 season 4 day 25 (saved run and mine). 37 of 50 fought fields in the saved runs were of this kind (`route.py`). Walls, morale, ground and standing orders are not passed to such a fight (`squad_input`, `mass_battle.py` 414-427): walls full or none, 20 of 20 for the attackers and every fight identical (`walls.py`). Between soldiers walls are decisive: 3,000 against 3,000, the defender wins 16 of 16 with walls, 5 of 16 without (`walls2.py`). `squad.py` is the same file on `origin/main`, wave 3 and mb-cells. | War; Places | Yes: how should walls help a few defenders? Doing nothing means walls count in one battle in four. |
| Battle R | horizontal | R | weakens play | Your general, all but dead, leads the next attack and does as well as before. | 200 fights a row (`hurt2.py`): the same attacker wins 15% sound and 12% at 1 of 1,000. Beside soldiers he still counts as a full 1,000 (`hurt.py`). 50 arrivals or fights in the saved runs were led by someone at 250 or less of 1,000 (`weak.py`). | Health; Personal combat | Yes: how much should a near-fatal wound cost? (That a wound is a handicap is ruled, A-8; its size is not.) |
| Battle R | diagonal | R | weakens play | Nobody of name ever dies in a war. | 0 deaths caused by a march in 54 season-runs and 96 fought fields; one death by a `fight`, none by war (`route.py`, `r2.py`). | Offices; Personal combat | Yes: may a battle kill a named person? Never means a war cannot empty a throne. |

Seen, already on record, not new: 6,000 men under six leaders beat 3,000 in 80% of 40 fights, under one or three leaders in 42% (mb-cells: 90% and 55%) (`big2.py`). The movement audit part 4, line 324, has this cause.

#### (c) Coverage

| direction | Necessary | Elegant | Robust | Smooth |
|---|---|---|---|---|
| top-down | holds, narrowed: a standing order matters only among soldiers (19 were given in the saved runs) | finding: the player cannot tell which kind of fight he orders | finding: no commander chooses once fighting starts (the auditor's, stands) | finding: orders are not read in a fight between named people |
| bottom-up | holds: cut each fighter's own part and numbers stop counting; 3 to 1 wins 18 of 20 | holds: more fighters win more, among random people 1v1 34%, 2v1 66%, 3v1 80%, 6v1 93% (`swap.py`) | finding: wounds barely add up | holds as already audited: how men are grouped matters more than how many (movement audit part 4) |
| vertical | finding: "a person is 1,000 soldiers" can go; guards and armies already supply soldiers | finding: the switch between one and 1,000 | finding: a lone reeve beats an army of 1,000 (the auditor's example, real) | finding: the switch between one and 1,000 |
| lateral | holds: walls decide between soldiers, 16 of 16 against 5 of 16 | holds: neither side is favoured; swapping attacker and defender gives the same winner, 20 of 20 both ways | holds: random 1v1 is 34 / 33 / 33 percent win, lose, undecided | finding: walls and morale lost between named people |
| horizontal | holds: an army's losses stay on its paper into the next season (seed 0, seasons 3 to 4) | holds: the same seed gives the same fight, so a result can be traced; my seed 2 run took the same towns on the same days as the saved run | finding: the nearly dead fight on as before | holds: an army is away while on its road and fights the day it arrives; read in `encounter.py` and its tests, and seen in the hand-built march |
| diagonal | holds: personal skill deciding a town exists only in the person-by-person fight | finding: a throne room brawl decides a capital, which nobody would guess from "march" | finding: no named person ever dies | finding: two people take a walled capital |

---

### (d) THE PREMISE FINDINGS, ATTACKED

#### War

| # | finding | verdict | what I observed |
|---|---|---|---|
| 1 | You win and the town is still theirs; war cannot change the map | **wrong** | True only of the marcher himself. His side took 11 of 73 faction-and-place pairs in the saved runs (`taken.py`), usually within days, by another officer (always Stephanos Doukas): Sundfjord day 32 won, day 38 taken; the capital day 25 won, day 37 taken. The owner has already ruled the design: the victor chooses to take, hold without taking, or leave (A-66). What remains is that only one faction does it. |
| 2 | Attacking with no war declared; nothing treats it as different | **weakened** | 12 such fights is right. But a march without a war is ruled allowed, and the landholder is to dislike it (A-103, A-68). War does change things: how an entry is read (62% against 30% an attack, the second from 10 cases), who comes to help, who turns back on the road. True part: the ruled dislike did not show, because the news does not arrive. |
| 3 | The Church declares and no war starts | **stands; the question is already answered** | Ruled: a war lives in the offices that can wage it (A-20), and the code cites it (`at_war`). What is left is why the two Templars never join. I did not re-run their rankings. |
| 4 | Wars start in season 1, for no reason | **stands** | 13 of 17 wars open in season 1; 10 of 17 are one person's. No roll and no cost in `_eff_declare`. |
| 5 | On a road the declared-on side always goes home | **stands** | Re-run (`road.py`): seven royals turn back for three Altonians; swap who declared and the three turn back. The code marks it as the owner's to decide. Slightly overstated: the attacked side can still strike along that road if it leaves after the enemy has passed. Not on `origin/main`. |
| 6 | Who has an army is luck | **stands** | Rebuilt seeds 0-2: three armies, one, two. |
| 7 | The recorded army does not show up | **stands, and is worse** | Men in units: 1,000 of 2,225, 1,750 of 3,950, 0 of 3,750 (seed 0); 0 in every army in seeds 1 and 2. Only 6 of 50 fights involved a faction's army at all. |
| 8 | Nobody recruits or orders troops | **stands** | 15 tries, 5 completed. In my seed 2 run both armies still read "peace" after season 2 with a war live. |
| 9 | Surrender never works | **stands** | The "2 done" and "1 done" in the stress table of `by_slice.md` are refusals counted as successes (`act.ineligible`; `surr.py`). |
| 10 | The beaten are never taken prisoner | **stands** | 5 tries, all refused. The code states the gap. |
| 11 | The same person leaves the same war repeatedly | **stands** | Edeyja 7 times, and Orm 6 times on another war. |
| 12 | Drill refused with no reason | **weakened** | A reason is recorded for 845 of 1,030: in 727 the other person was not there. 185 have none. |

#### Mass battle

| # | finding | verdict | what I observed |
|---|---|---|---|
| 1 | Every named person is a thousand soldiers | **weakened** | True in 13 of 50 fights. The other 37 are person against person. The auditor's probe watched only the soldiers' path, so it printed "fields 0" for seed 0 season 1, which had 3 fights. Both examples given are real. See the switch finding. |
| 2 | One lost field leaves a leader near death | **the count stands, the cause is wrong** | I get the same 74 injuries and 35 near-deaths. All 35 come from fights between named people. In battles with soldiers no leader lost more than half, and 17 of 22 lost under 5%. The question for the owner is about brawls, not battles. |
| 3 | 100,000 against 100,000 ends in moments | **weakened** | Not reachable in play: the largest side I could find is about 11,000 (the whole court and guard). At 10,000 a side 76% are left, the same as at 1,000. Lopsided fields above 10,000 do end with about 2% lost (`battles.md`). |
| 4 | An army taken in the rear collapses after two losses | **stands as a test, weakened as play** | Not redone (already audited). The units were placed by hand, and `battles.md` 1.3 says the season builds no such placing. |
| 5 | No commander chooses once fighting starts | **stands** | The setting that names commanders who decide is empty on all four branches. In 37 of 50 fights there is not even an order to read. |
| 6 | Equal fights end undecided; largely mended on mb-cells | **the mending is overstated** | 40 fights each: 20 undecided here, 12 on mb-cells. |

#### Not done
- `origin/main` and wave 3 were run for two seasons of one seed only.
- The Templars' ranking, and why 27 of Vidar Haldorsen's orders die, were not traced.
- One slip of my own, corrected: walls first seemed to do nothing between soldiers, because my call named no province. Through the season's own input they are decisive.

## Not done

- `origin/main` and wave 3 were run for two seasons of one seed only (R); otherwise read, not run.
- Not traced: why the Templars score their own war low; why 27 of Vidar Haldorsen's march orders die; which clause refuses some drill orders.
