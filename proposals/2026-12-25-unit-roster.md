# Units a player can raise: what Valoria had, what it gains, what it cannot build yet

## Status: PROPOSED (2026-12-25). Lane: MB. Reference only: the content is in `references/troops.yaml` (five new rows; one word on `light_infantry`; the pike's weight and sidearm; a mark on each class of weapon for serving to the front only; and `strength` lowered on ten older rows, section 8) and, for the
second weapon, the mass-battle module.

Jordan, 2026-12-25: *"if relevant, design army units that are our parallels to what you can build in romance of the three kingdoms series so that we have content"*.
From that series this takes the battlefield roles and the trade-offs between them. It takes no name, text, number or ability. The same day he added: *"refer to historical research for more information re units"* (section 9) and that a
unit carrying several weapons, "eg pikes and arming swords, bows and spears", must pay in fatigue and speed against one that carries only one (section 8).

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
the arms include plate is this note's reading.) They are drilled to stand, not to fence; the plate does the work, and it
costs them: they tire 56% faster than other foot and their step is 7.7% shorter (section 8's rule, charged on armour). They need a barracks at least half built.
*Good against* spears, line foot and archers. *Bad against* hammers and horse: they have no shield wall to order, and shock horse usually breaks them on the first shock.

**Hammermen** (`hammermen`, new). Townsmen and garrison foot given long hammers, wrought at the Halvarshelm forges; any barracks can train them.
*Good against* plate and mail, so against armoured foot and heavy foot alike. *Bad against* spears and pikes, which cut them down within a minute of meeting. Half their number of shock horse beats them too, though they win 24 fields of 40 when ordered to hold.

**Light infantry** (`light_infantry`, already there) may now be sent round an enemy's side, at double pace. It had no use the heavy foot did not do better; no other foot has this order.
*Good for* taking a line from the side while other foot holds its front. *Bad for* standing in the line.

So the barracks gains a ring: spears beat hammers, hammers beat plate, plate beats spears. Horse beats plate as well. Pikes, which no one kind of foot there beats reliably, can be taken from the side.

**What the battle reads** of all this: the armour (the felling chances of blows and arrows, and how hard a routed side is to rally), the arm in hand, `skill`, `discipline`, the menu of orders, and `strength`, against
which the weight of armour and weapons is charged. The half-built barracks is a rule of raising, not of battle. `morale` and `upkeep` do nothing in a season's battle for any kind: the side's own morale replaces the first, and nothing reads the second.

## 4. Shown by running it

`test_plate_hammers_and_light_foot_sent_round_a_side_each_decide_a_field` (`tests/valoria/test_mass_battle_matchups.py`): the season's own field path, 600 men a side, six bouts, 40 seeds.
Each control changes the one thing named and keeps the seeds.

| field | won of 40 | control | won of 40 |
|---|---|---|---|
| armoured foot v spearmen | 40 | the same men in medium armour | 0 |
| hammermen v armoured foot | 34 | the same men with blades | 0 |
| 600 heavy foot and 300 light infantry sent round the side, v 600 pikes | 33; the pikes' side struck in 38 | the light infantry in the line | 22; in 0 |

Readings against another kind, in the same test: hammermen beat spearmen in 0 of 40. 300 shock horse beat 600 armoured foot in 37 of 40 with no order, 27 when they hold and 28 when they push, and beat 600 pikes in a shield wall in 5.

Run once and not kept:
- **Horse v hammermen.** 300 shock horse beat 600 hammermen in 35 of 40 with no order and 30 when they push, and lose 24 of 40 when they hold.
- **Line foot loses to both new kinds.** 600 heavy foot lose to 600 armoured foot and to 600 hammermen in 40 of 40 each. They already lost so to spears and to pikes.
- **Plate over spears is not certain in every line-up.** Two bodies of 600 armoured foot attacking two of 600 spearmen won 33 and lost 3 of 40. But two bodies of 500 spearmen held even with two of 600 armoured foot (won 20, lost 19 attacking; won 21, lost 14 attacked);
  their side was struck in some of those fields, which explains only part of it.
- **Arrows.** Armoured foot beat as many archers in every field at 600 and 1,000 men, and in 11 of 16 at 300. In medium armour the same men win 11, 10 and 0 of 16.
- **Armoured foot v pikes goes to whoever waits.** At 600 men a side, armoured foot who attack pikes win 5 and lose 31 of 40; attacked by them, they win 33 and lose 3. At 300 the pikes win either way; at 1,000 the plate holds every attack and breaks even when it attacks.
- **Quality outweighs numbers.** 500 armoured foot beat 1,000 spearmen in 16 of 16. This is not new: 500 pikes, and 500 Templars, already beat 1,000 heavy foot in 16 of 16.
- **Going round is a choice, not a bonus.** In seven line-ups of 40 fields it won clearly more than standing in the line in four and about the same in three. Against armoured foot it was better not to bring light infantry at all (20 won without them, 13 sent round, 0 in the line).
- **One bout decides little.** In a single bout armoured foot beat spearmen in 13 of 40 and the rest are undecided.

## 5. Who can raise them

Read off the realm as built (seed 0), then done through the season's own acts:

| who | where | result |
|---|---|---|
| Crown (Valorsmark) | Lowenskyst Fortress, Ehrenfeld | the King raised armoured foot at Lowenskyst, formed a unit and filled it (756 men) |
| Crown | Ehrenfeld | the King raised pikes with swords, formed a unit and filled it (400 men). At Lowenskyst the people shirked that levy three times running, which is a draw any levy may meet |
| Hafenmark | Spartfell Fortress | the Duchess raised hammermen at Spartfell, formed a unit and filled it (426 men) |
| nobody yet | nowhere: `archers_with_spears` and `archers_with_swords` need an archery range, as every archer does, and none stands at the start | the first was refused at Spartfell. A range must be built first |
| Varfell, Church | nowhere yet: no barracks | refused, as every trained kind is refused there. The `build` act takes a barracks (10 timber, 10 ore); that was read, not run |
| Löwenritter, Guilds, Altonia, Restoration Movement | nowhere: their leaders may levy no one | the same for every kind |

Four limits, each true of the older kinds already:
- **Only a person who asks for a kind by name gets it.** The armies the game raises for itself take the first kind on their doctrine's list, which at a barracks is always `heavy_infantry`.
- **So nobody the game plays has an answer to the new kinds today.** Their armies hold heavy foot and levies, and there is no stable or range at the start. A player who raises armoured foot or hammermen (or pikes, as before) beats that foot.
  Changing which kinds those armies raise would change every Crown and Hafenmark army; that is left for a ruling.
- **An unnamed discharge sends them home.** A commander who discharges troops without naming a kind sends away every kind his doctrine would not have raised.
- **An unnamed order sends light infantry back into the line.** The commander's own ordering step gives every unit its kind's usual role, which for barracks foot is none.
  The same step clears its standing orders, so archers with a second weapon lose the order to take it up, and with it most of their fields (section 8). Give the order last.

The shipped world does not move: with and without this change the whole state of the realm, compared by one checksum, is the same as built and after one played season (seeds 0 and 1).

No kind costs more than another to raise or to keep, so plate is paid for on the field and not in the treasury.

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
| each faction's own army | a rule by which a leader picks a doctrine: each army carries one and can be ordered to another, and all start on the same |
| ground-wise foot (forest, mountain) | a terrain effect that reads the kind of troop: terrain helps a whole side |
| great beasts | a unit that turns on its own side when it panics |
| fire | burning as a state of a unit or of ground |
| engineers and field works | an obstacle placed on the field |
| supply trains | stores that travel with an army: an army abroad eats straight from its holder's treasury |

Possible now and not added: foot that throws, then closes (a thrower with a second weapon and the order to take it up, section 8).

Tried and dropped: **fierce foot**, spears with no armour (pikes do all it does, better, and light infantry took its speed); foot that throws darts (the darts barely showed); horse that throws darts (`mounted_archers`
already win those fields); crossbows in medium armour (stronger than `crossbow`, with no different use).

## 8. A second weapon, and what it costs

**The ruling.** Jordan, 2026-11-12 (`proposals/2026-11-12-subsystem-audit-suite/AUDIT_BRIEF.md`, "Mixed weapons per unit, with a cost"): a unit may carry a second weapon; carrying more raises its fatigue and lowers its speed; the gain is
"pike formation against a charge, swords when the line closes or breaks"; one rule for any kind of troop, first weapon and second weapon, the same as for a person's kit. Before this change the troop file had a column for a second weapon and nothing in the battle read it.

**The rule, as built.** A kind that names a second weapon carries both. What it is not holding is charged by a person's own rule (`engine/substrate/combat_kit.py`: the same demand, `carry_demand_of`, at the duels' own prices), from the weapon's weight, the armour and
the men's strength. The answer is two factors, worked out once for each kind and stored with the troop data: how much faster the men tire (and more slowly rest), and how much shorter their step. A kind with one weapon pays nothing, exactly as before; the one exception is the new armoured foot, who pay for their plate.
For a second weapon to cost anything, `strength` had to be lowered on ten older rows (4 to 3.34, 2 to 1.67: just what each row's own armour asks). Nothing had read that column, and at 4 a pikeman's sword would be free.
The unit fights with the weapon in hand. An order changes it (`in_hand: secondary`), on any trigger, one of them new: `flanked`, when the unit has been struck on its side (run: pikes with swords take it). The change costs a moment in which the unit cannot strike, shoot or brace. Made before the enemy arrives, it costs only the arrows not shot after it.

| kind (new rows) | tires | step | gains |
|---|---|---|---|
| `pikes_with_swords`, beside `pike` | 13% faster with the pike in hand, 45% with the sword | 2.6% shorter, 6.3% | the men struck at the side fight with swords, not daggers, while the front keeps its pikes level |
| `archers_with_spears`, beside `archers` | 39% faster with the bow in hand, 21% with the spear | 4.3% shorter | when ordered, they take up spears to meet an enemy who reaches them |
| `archers_with_swords`, beside `archers` | 23% faster with the bow in hand, 30% with the sword | 2.6% shorter, 4.3% | the same with swords: lighter to carry, worse in the fight |

The 39% and 23% rest on an assumption: the duels have no bow, so holding one is charged as holding the dagger the archer would fight with.

**One rule about pikes had to come with it.** The battle let a pike serve against a man at one's side as well as one in front, so a sword gained nothing. Now it does not: the men of a pike block struck on the side or from behind fight with a
second weapon, or a dagger if they have none, until they have turned; so do broken pikemen who are run down. This also weakens `pike` when it is taken from the side. No army the game raises for itself holds pikes, so nothing in the running world moves.

**Shown by running it** (`tests/valoria/test_mass_battle_second_weapon.py`, 40 seeds where fields are fought):
- All three kinds march fewer cells and end the same melee with less stamina than the one-weapon kind. Made strong enough to carry both, they march and tire exactly as it does, so the load is the cause.
- Reached by as many heavy foot, archers with spears win 40 of 40 when ordered to take up spears, and lose 26 (winning 9) with no order.
- Archers with swords, run once and not kept: ordered to take them up they won 24 of 24 against as many heavy foot, losing 10% of their number where archers with spears lost 1% and plain archers lost 21 of 24 fields. Neither helps against armoured foot.
- **The sword at the side does a little, and did not decide a field.** Under the same load, light foot sent round the side lost more to swords than to daggers in every line-up and at every nearby price in which the side was struck (for example 2.7% of their
  number against 1.6%), but the same fields were won and lost, 40 seeds a line-up. The change of pace that comes with the load moves the result more, in either direction.

**What a player should know.** A second weapon for archers is a strong choice for a commander who gives the order. The pike and sword mostly costs: a block struck from the side usually breaks from the shock before blows matter, and in a long push
the extra tiring tells. Attacked by other pikes they won 1 and lost 30 of 40, where pikes alone won 11 and lost 14; that is the tiring, and it held at every nearby price tried.
Attacked by armoured foot they usually lost where pikes alone usually won, but there the cause is the pace, and a hair's difference in the step swung the result from 0 won to 14 of 40: read it as a warning, not a measure.
One oddity: archers walk forward as they shoot, so a shorter step brings them to the enemy later (figures that rest on pace will move when the movement rules do). Against spearmen that alone gave archers with spears, with no order, 31 fields where plain archers won 7 and drew the rest.

**What the battle cannot say yet:**
- *Swords when the line closes.* **This half of the ruling's gain is not built**: at the front a pike serves as well in the press as at its point, so only the side and rear give the sword its use. The lacking mechanism is distance within a contact: a front that has closed past the points.
- *Marching slower on campaign.* A march takes no time that the game counts, so the shorter step is felt on the field alone. The plan's day-by-day journeys (DAYS-ROADS) are not built.
- *Fatigue tops out.* Checked: two-deep foot are spent by the middle of their second bout, and pikes four deep last about twice as long. So the load also slows recovery, which is where it still tells.
- *Handing swords to a unit that already exists.* The ruling calls the second weapon a choice for any kind of troop. The rule covers any kind, but the choice is made in the troop file, one row for each pairing, and not by a player for one unit: **that part is not built**.
- *An order that waits on the last arrow.* The nearest is an enemy's distance or a set moment.

## 9. What the historical sources say

They cover about 1300 to 1525, the period the setting's plate, pikes and crossbows belong to. "Read" says how much was opened. Where they decided something, that is said.

- **Plate for ordinary foot was bought in bulk.** Florentine records show a licence in 1478 to export 1,000 cuirasses from Brescia, and agents seeking 500 to 600 foot soldiers' cuirasses in 1487 [1]. This supports the armoured foot's origin. The pieces were cuirasses, not full harness.
- **Plate against pikes and polearms was "possible, not decisive".** At Sempach (1386) dismounted men-at-arms held several Swiss charges, then lost to halberds once their line broke; at Arbedo (1422) they pushed the Swiss back [2]. This fits an unsettled fight
  with pikes. That plate beats plain spears so heavily is the battle's own result, not history's.
- **Swordsmen could not stop a cavalry charge** [2]. This decided that armoured foot have no order that braces.
- **Whether arrows pierced plate is disputed.** Trials reported in 2005 found that they did; DeVries questions the method [3]; Devereaux, following Williams, calls 2 mm plate nearly immune except very close [4]. The game follows the second view.
- **Blunt weapons against plate: yes, at close quarters.** Archers at Agincourt felled men-at-arms with lead-covered mallets [3], and a mace's blow is concentrated on plate a blade glances off [5]. Against a formed pike block, no source read shows hammer foot winning;
  polearms shorter than the pike were outreached, and Lucerne ordered more pikes after Arbedo [2]. This decided what hammermen beat, and that pikes beat them. That spearmen do too is the battle's own result. The hammer they fight with there is the duels' one-handed mace, the nearest weapon it has.
- **Miners and smiths as hammer foot: no support found.** Schwaz miners served as counter-miners [6]. The origin first drafted here said otherwise and was changed.
- **Light foot breaking a pike block from the side: no recorded case found.** At Ravenna (1512) Spanish swordsmen went in from the front, under the pikes, and cavalry ended it [7]. That light infantry can do this in Valoria is the battle's own result, not history's.
- **Spearmen against heavy horse: only on conditions.** They won in close order on ground that hampered the horses, and lost to French cavalry on open ground at Mons-en-Pévèle and Cassel [8]. So §6 is not plainly wrong, though losing every time is harsh.
- **A sidearm was normal for foot.** "Every fighter additionally had a sidearm" among the late-medieval Swiss [9]. Machiavelli says the pike cannot be used on an enemy who has closed, so the man must use the sword [10], and thinks little of the sword that such men
  carried. Together these suggested the pike rule in section 8, which extends the point to the man at one's side.
- **What carrying costs.** Walking in a full field harness took 2.1 to 2.3 times the energy [11]. This decided that armoured foot pay for their plate. Their figure (56% faster) comes from the rule, not from the study. A kilogram on the trunk costs about 1% [12, reckoned from its printed equation]. So a 1.2 kg sword really cost a man one or two parts in a hundred. The step
  (2.6% shorter) is near that; **the tiring (13% to 45%) is many times it.** It is the price a person pays for the same load in Valoria's duels, and Jordan's rule is that the two agree. No source gives a figure for a unit.
- **Weights.** A long pike weighed 2 to 3 kg [13]; the troop file said 3.5 and now says 3.0.

| | source | reviewed? | read |
|---|---|---|---|
| 1 | F. Ansani, *The Munitions of the Republic*, PhD thesis, Padua, 2016-17 (deposited 2018) | examined thesis | excerpts |
| 2 | C. Oman, *The Art of War in the Middle Ages*, 1885 | book, dated | passages |
| 3 | K. DeVries, "Technological Determinisms of Victory at the Battle of Agincourt", *British Journal for Military History* 2:1, 2015 | journal; review not checked | excerpts |
| 4 | B. Devereaux, "Punching Through Some Armor Myths", *A Collection of Unmitigated Pedantry*, 2019 | historian's blog, not reviewed | most of it |
| 5 | I. Tzouriadis, *The Typology and Use of Staff Weapons in Western Europe c. 1400 to c. 1550*, PhD thesis, Leeds, 2017 | examined thesis | excerpts |
| 6 | G. Probszt, "Österreichische Bergleute im Kampf gegen die Türken", *Der Anschnitt* 14:5-6, 1962 | museum journal | excerpts |
| 7 | F. L. Taylor, *The Art of War in Italy 1494-1529*, 1921 | book, dated | passages |
| 8 | C. J. Rogers, "The Military Revolutions of the Hundred Years' War", *Journal of Military History* 57, 1993 | peer-reviewed | one section |
| 9 | Dubler and Häusler, "Waffen", *Historisches Lexikon der Schweiz*, 1999, rev. 2014 | edited reference work | section |
| 10 | N. Machiavelli, *Art of War*, book 2, about 1520 | primary source, in translation | passages |
| 11 | Askew, Formenti and Minetti, *Proceedings of the Royal Society B* 279, 2012 ([doi](https://doi.org/10.1098/rspb.2011.0816)) | peer-reviewed | abstract, on public pages; the article's text was also opened through a medical-literature database |
| 12 | Knapik and Reynolds, *Load Carriage in Military Operations*, Borden Institute, undated (a library catalogue gives "2010?"; the same authors' report is of 1997) | US Army monograph | sections |
| 13 | Folini, "Langspiess", *Historisches Lexikon der Schweiz*, 2006, rev. 2010 | edited reference work | full entry |

## 10. Earlier work in this repository

- **Rulings (Jordan's).** The second weapon and its cost, 2026-11-12 (above), with its two examples: pikes with arming swords, and "Archers carry arming swords too". Reach by class of weapon, with a missile soldier's sidearm the shortest: `ED-MB-0014`. A unit is a missile unit by the weapon assigned to it: `ED-MB-0001`, which the 2026-11-12 ruling extends to the weapon in hand.
  Troops need their own kind of training ground: `ED-IN-0306`.
- **Decided, not marked as his, and older:** archers fight hand to hand with a drawn sidearm and are meant to be poor at it (`ED-095`, 2026-04-04). That holds for `archers`, who carry only the bow (and a dagger, where that entry says a light blade); `archers_with_swords` follow the later ruling.
- **Design built from.** `proposals/2026-11-12-subsystem-audit-suite/proposals/04_MB_unit_loadout_and_weapon_in_hand_B.md`, stages 3 and 4. Differences: the cost is worked out when the data is built, not handed in by the host; `strength` is not a whole number; the men at a
  block's side use the second weapon without an order; and neither a unit's own choice of second weapon nor the trigger for the last arrow is built.
- **Superseded:** the first draft of that design (the same name without `_B`); the unit table of `mass_battle_v30.md` B.2 and `military_layer_v30.md`, which the troop file replaced.
- **Research.** `research/pre_firearms_formations/05_late_med_renaissance_europe.md` (Agincourt's archers with mallets, the Flemish club against armour, halberds inside the pike block); `research/historical/mass_battle_movement_and_behaviour_grounding.md`,
  whose row T7 found no figure for a second weapon's cost.
- **The quarantined archives and git history.** `.audit/2026-07-22-mass-battle-stress-test/spatial_model_v2_plan.md` is where reach by class of weapon (`ED-MB-0014`) was worked out; nothing else found in `.audit/` bears on a unit's
  weapons. History's one direct ancestor is the carry rule for a person's kit (B18.06, commit `8a2ca2557`), which the unit rule calls.

Game sources: [Koei Tecmo, *Romance of the Three Kingdoms XIII* manual](https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/363150/manuals/SAN13Manual_en.pdf);
X: [newton.com.tw](https://www.newton.com.tw/wiki/%E4%B8%89%E5%9C%8B%E5%BF%9710), [ali213](https://gl.ali213.net/html/2004/5093.html), [ali213](https://gl.ali213.net/html/2004/5078.html);
XI: [gamersky](https://www.gamersky.com/handbook/200604/22290.shtml), [atwiki](https://w.atwiki.jp/sangokushi11/pages/85.html), [bilibili](https://www.bilibili.com/opus/827377857051230209) (all by search summary); XIV: [Prima Games](https://primagames.com/gaming/romance-of-the-three-kingdoms-xiv-rtk-14-guide-combat-and-officer-skills) (by search summary).
