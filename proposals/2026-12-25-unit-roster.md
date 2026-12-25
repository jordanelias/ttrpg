# Units a player can raise: what Valoria had, what it gains, what it cannot build yet

## Status: PROPOSED (2026-12-25). Lane: MB. Reference only: the content is in `references/troops.yaml` (two new rows, one word on a third).

Jordan, 2026-12-25: *"if relevant, design army units that are our parallels to what you can build in romance of the three kingdoms series so that we have content"*.
From that series this takes the battlefield roles and the trade-offs between them. It takes no name, text, number or ability.

## 1. What the series offers

| role | its trade-off | source |
|---|---|---|
| spear, horse and bow, each in light, heavy and elite grades; special kinds from villages a city wins over | each of the three beats one and loses to another; spears defend, horse moves, bows reach | XIII manual, pp. 20, 21, 29, 34 |
| spear, horse and pole-arm foot in a ring, and crossbows outside it | spear beats horse, horse beats pole-arm, pole-arm beats spear; crossbows are the weakest hand to hand and are not struck back at | XI player guides |
| foot in the best armour | blades and arrows do little; fire ruins it | X player guides |
| fierce foot | hits hard, breaks easily, moves fast | X player guides |
| horse that shoots and also fights hand to hand | weak to bows | X player guides |
| elephants | strongest against foot and gates, poor defence, run wild near fire | X player guides |
| rams, towers, ladders, stone-throwers; ships; supply carts | useless or helpless outside their one job | XIII manual, pp. 31, 37; X and XI guides |

The XIII manual is Koei's own (the PDF on its Steam page) and was read for these pages. The X and XI rows are player guides, read through excerpts or search
summaries, so their trade-offs are second-hand. XIV was not used: a guide says it has no troop kinds to recruit.

## 2. What Valoria already has

| role | rows already in the troop file |
|---|---|
| called-up civilians | `levy` |
| spear foot that stops horse | `pike` in a shield wall. `spearmen` do not: see §6 |
| line foot | `light_infantry`, `heavy_infantry` |
| bows, crossbows, thrown weapons | `archers`, `crossbow`, `sling`, `skirmishers` |
| shock horse, light horse, horse archers | `cavalry`, `light_cavalry`, `mounted_archers` |
| foot in the best armour | `knights_templar`: foot in plate with maces, and the best foot in the file. They need a stable at least half built, which no place has at the start |
| stone-throwers | `artillery`, against troops only |

**Missing at the barracks**, the one training ground the realm starts with: foot whose armour is the point of it, foot that hurts armour, and foot that
moves fast. The kinds there stood in a line: pikes beat spears, spears beat heavy foot, heavy foot beats light foot, and nothing beat pikes.

## 3. What is added

All of it is [ASSUMPTION; Jordan to correct], names, stats and origins alike.

**Armoured foot** (`armoured_foot`, new). Garrison men of the two Altonian passes in plate bought from Schoenland. (The timeline has Schoenland selling arms to all sides from 238 AG; that
the arms include plate is this note's reading.) They are drilled to stand, not to fence; the plate does the work. They need a barracks at least half built.
*Good against* spears, line foot and archers. *Bad against* hammers and horse: they have no shield wall to order, and shock horse usually breaks them on the first shock.

**Hammermen** (`hammermen`, new). A way of fighting learnt from the miners and smiths of Halvarshelm; any barracks can teach it.
*Good against* plate and mail, so against armoured foot and heavy foot alike. *Bad against* spears and pikes, which cut them down within a minute of meeting. Half their number of shock horse beats them too, though they win 24 fields of 40 when ordered to hold.

**Light infantry** (`light_infantry`, already there) may now be sent round an enemy's side, at double pace. It had no use the heavy foot did not do better; no other foot has this order.
*Good for* taking a line from the side while other foot holds its front. *Bad for* standing in the line.

So the barracks gains a ring: spears beat hammers, hammers beat plate, plate beats spears. Horse beats plate as well. Pikes, which no one kind of foot there beats, can be taken from the side.

**What the battle reads** of all this: the armour (the felling chances of blows and arrows, and how hard a routed side is to rally), the arm in hand, `skill`, `discipline`, and the menu of orders. The half-built barracks
is a rule of raising, not of battle. `morale`, `strength` and `upkeep` do nothing in a season's battle for any kind: the side's own morale replaces the first, and nothing reads the other two.

## 4. Shown by running it

`test_plate_hammers_and_light_foot_sent_round_a_side_each_decide_a_field` (`tests/valoria/test_mass_battle_matchups.py`): the season's own field path, 600 men a side, six bouts, 40 seeds.
Each control changes the one thing named and keeps the seeds.

| field | won of 40 | control | won of 40 |
|---|---|---|---|
| armoured foot v spearmen | 40 | the same men in medium armour | 0 |
| hammermen v armoured foot | 32 | the same men with blades | 0 |
| 600 heavy foot and 300 light infantry sent round the side, v 600 pikes | 33; the pikes' side struck in 38 | the light infantry in the line | 22; in 0 |

Readings against another kind, in the same test: hammermen beat spearmen in 0 of 40. 300 shock horse beat 600 armoured foot in 31 of 40 with no order, 27 when they hold and 28 when they push, and beat 600 pikes in a shield wall in 5.

Run once and not kept:
- **Horse v hammermen.** 300 shock horse beat 600 hammermen in 35 of 40 with no order and 30 when they push, and lose 24 of 40 when they hold.
- **Line foot loses to both new kinds.** 600 heavy foot lose to 600 armoured foot and to 600 hammermen in 40 of 40 each. They already lost so to spears and to pikes.
- **Arrows.** Armoured foot beat as many archers in every field at 600 and 1,000 men, and in 9 of 16 at 300. In medium armour the same men win 0 to 11 of 16.
- **Armoured foot v pikes is not settled.** They kill two or three for each man lost, but at 300 men they usually break first, at 600 they usually win, at 1,000 it is even.
- **Quality outweighs numbers.** 500 armoured foot beat 1,000 spearmen in 16 of 16. This is not new: 500 pikes, and 500 Templars, already beat 1,000 heavy foot in 16 of 16.
- **Going round is a choice, not a bonus.** In seven line-ups of 40 fields it won clearly more than standing in the line in four, about the same in two, and fewer beside pikes told to hold (8 against 17).
- **One bout decides little.** In a single bout armoured foot beat spearmen in 11 of 40 and the rest are undecided.

## 5. Who can raise them

Read off the realm as built (seed 0), then done through the season's own acts:

| who | where | result |
|---|---|---|
| Crown (Valorsmark) | Lowenskyst Fortress, Ehrenfeld | the King raised armoured foot at Lowenskyst, formed a unit and filled it (756 men) |
| Hafenmark | Spartfell Fortress | the Duchess raised hammermen at Spartfell, formed a unit and filled it (426 men) |
| Varfell, Church | nowhere yet: no barracks | refused, as every trained kind is refused there. The `build` act takes a barracks (10 timber, 10 ore); that was read, not run |
| Löwenritter, Guilds, Altonia, Restoration Movement | nowhere: their leaders may levy no one | the same for every kind |

Four limits, each true of the older kinds already:
- **Only a person who asks for a kind by name gets it.** The armies the game raises for itself take the first kind on their doctrine's list, which at a barracks is always `heavy_infantry`.
- **So nobody the game plays has an answer to either new kind today.** Their armies hold heavy foot and levies, and there is no stable or range at the start. A player who raises armoured foot or hammermen (or pikes, as before) beats that foot.
  Changing which kinds those armies raise would change every Crown and Hafenmark army; that is left for a ruling.
- **An unnamed discharge sends them home.** A commander who discharges troops without naming a kind sends away every kind his doctrine would not have raised.
- **An unnamed order sends light infantry back into the line.** The commander's own ordering step gives every unit its kind's usual role, which for barracks foot is none.

The shipped world does not move: with and without this change the realm's hash is the same as built and after one played season (seeds 0 and 1).

Nothing charges for the plate: no kind costs more than another to raise or to keep.

## 6. Found and left alone

`spearmen` in a shield wall lose to half their number of shock horse (24 of 24, attacking and defending), so the plain spear is not an answer to horse.

## 7. Not buildable yet

Each line names the one mechanism that is missing.

| role | what it lacks |
|---|---|
| ships and sea fighters | a field on water: a battle is fought on land terrain only |
| rams, ladders, towers | a wall or gate in the field that a unit can act on: walls are one number that shelters the defender |
| stone-throwers against walls | the same |
| troops of one people or place (Varfell fjord men, southern Einhir) | a condition on who may raise a kind: raising reads population and a Site, nothing else |
| each faction's own army | a doctrine per faction: one doctrine raises every faction's army |
| foot that throws, then closes | a change of weapon in the middle of a fight, and an order that waits on it |
| ground-wise foot (forest, mountain) | a terrain effect that reads the kind of troop: terrain helps a whole side |
| great beasts | a unit that turns on its own side when it panics |
| fire | burning as a state of a unit or of ground |
| engineers and field works | an obstacle placed on the field |
| supply trains | stores that travel with an army: an army abroad eats straight from its holder's treasury |

Tried and dropped: **fierce foot**, spears with no armour (pikes do all it does, better, and light infantry took its speed); foot that throws darts (the darts barely showed); horse that throws darts (`mounted_archers`
already win those fields); crossbows in medium armour (stronger than `crossbow`, with no different use).

Sources: [Koei Tecmo, *Romance of the Three Kingdoms XIII* manual](https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/363150/manuals/SAN13Manual_en.pdf);
X: [newton.com.tw](https://www.newton.com.tw/wiki/%E4%B8%89%E5%9C%8B%E5%BF%9710), [ali213](https://gl.ali213.net/html/2004/5093.html), [ali213](https://gl.ali213.net/html/2004/5078.html);
XI: [gamersky](https://www.gamersky.com/handbook/200604/22290.shtml), [atwiki](https://w.atwiki.jp/sangokushi11/pages/85.html), [bilibili](https://www.bilibili.com/opus/827377857051230209) (all by search summary); XIV: [Prima Games](https://primagames.com/gaming/romance-of-the-three-kingdoms-xiv-rtk-14-guide-combat-and-officer-skills) (by search summary).
