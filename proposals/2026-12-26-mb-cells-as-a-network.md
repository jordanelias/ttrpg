# The unit as a network of cells: an interrogation of the mass-battle design

## Status: PROPOSED (2026-12-26, lane MB). Reference only; nothing is built from it and it resolves nothing at runtime. Written by a Fable pass at Jordan's request, then put to one adversarial critic (section 0a). Its engine runs are on the commit before per-cell rolling.

Written 2026-12-26 for Jordan's request of that day. Reference only. Nothing in the repository was edited, staged or
committed. Engine runs were made on a clean copy of commit `bfa9e1145` (the tree as committed, before the per-cell
rolling now being built). Every claim is marked RUN (settled by running the engine), MODEL (a small paper model of the
proposed rules, written for this report, not the engine) or REASONED (read from the code, not run).

All `file:line` references are to `modules/mass_battle/` at `bfa9e1145`.

## 0. Verdict

**Today a unit is not a network of cells. It is a block with a centre, and each cell hangs off that centre and off
figures kept for the whole unit.** A cell owns its men, its morale, its facing, its position and its own break-point.
It does not own its fatigue, it keeps no record of the cells beside it or the enemy cells it touches, it is told
nothing by its neighbours except that one has broken, and (at the commit examined) it rolls once in its life. Of the
eleven behaviours asked about, one emerges from cells today (spacing), two emerge in part (turning, local
breaking), three are absent (word of an attack, hollowing, wrapping) and the rest are done to the cells by the unit:
one pour of reserves, fatigue by file, one multiplier for faces struck, one facing, one roll to stand. Section 3
lists seventeen such stand-ins.

**The smallest design that makes the behaviours emerge together is three links, two new things for a cell to hold,
and five rules** (section 4). The links: the cells beside it, the enemy cells it touches, and the command facing.
The new holdings: its own freshness, and how far off the nearest fight is as far as it has heard. The rules: fight,
hear, turn, hand over, and tire-rest-break. Every piece sits on an owner that exists. In a paper model of those
rules, replacement from the cell behind, rotation, a pool that shrinks as more cells fight, hollowing from the middle
under a pincer, and the window after a blow from behind all appear with no rule that names the unit. The cost is
about one seventieth of a tick as it runs today.

**The model also says no four times, and those are the findings that matter:**

1. **Distance between contacts does not hurt a unit by any cell rule (statement 7).** Contacts far apart draw on
   different men. It is contacts that share supporters that starve each other. Making distance itself hurt needs
   something above the cells, a commander's attention. That is a choice for Jordan (question 1).
2. **A pincer is worst only where the unit is thin enough for the two fights to share supporters (statements 5
   and 8):** true to about five cells deep, false at eight. Every unit the audit saw in the season was two deep, so
   in play today it would hold.
3. **Each cell rolling to stand makes depth a wall against shock,** unless a break spreads from cell to cell, and
   then the speed of spreading decides nearly everything. Today a break hardly spreads, and the unit's average
   morale heals it (run D). Per-cell standing cannot be finished without settling this (question 2).
4. **A cell's single facing and the cell-by-cell passing of word decide almost nothing by themselves.** They give the
   attacker from behind his few ticks, which is what statement 10 claims, and no more.

Nothing here has been run on the per-cell rolling now being built; the engine runs are on the commit before it.

## 0a. Corrections from the one adversarial critic (Opus, read-only), applied here once

The critic held the direction (three links, freshness owned by the cell, supply hand to hand) and found these faults.
Read sections 0 to 5 with them.

- **Handing men on would break the donor.** A cell breaks when its count falls 15 to 30% below its starting count, and
  the hand-over moves men without moving that count. A cell's break-point must count men felled, not men absent.
- **The model splits the unit, which Jordan denied.** Each cell serves only the nearest fight and is deaf to the other.
  The "two thin lines back to back" picture is a fault of that rule, not of cells.
- **"Distance cannot hurt by any cell rule" is overclaimed.** Supply barely binds in the model, every contact starts
  at once on a fresh unit, and a cell that hears two fights and turns between them was not tried. A later blow that
  lands where the unit has already been hollowed is distance hurting, by the report's own rules.
- **"A pincer is not worst at eight deep" is weak** (one doubly-struck corner accounts for about half of the gap), and
  **"facing decides almost nothing"** was tested only at Discipline 5.
- **Figures without a saved script:** the 108-tick depths, three deep, the sensitivity to the rest radius, the order
  shuffle, men conserved, and the timings.
- **The list of stand-ins:** two entries are not unit figures (a count of cells; a random-stream fault); three were
  missed (the whole unit's Discipline falling on total losses, `core/state.py:216`; the 80-man floor,
  `battle_loop.py:445`; and, in the per-cell build, the whole unit giving ground at a half share).
- **Not said, and it matters:** broken cells heal (the six-tick check pulls them toward the unit's average before
  counting them); the pour of reserves ignores breaking, so men carry broken or steady with them; two-deep units, all
  the audit saw in the season, have half their men in the rear rank, so nearly every rear cell must fail together.

## 1. Granular: what a cell is today

A unit (`Unit`, `hierarchy/units.py:353`) is a rectangle or other starting shape cut into cells. A cell is about fifty
men standing on a circle one pace-unit ("pitch") across. A cell is not an object in the code. It is a label, the pair
`(rank, file)` it had when the unit was laid out, and the unit holds one table per quantity keyed by that label.

### 1.1 What a cell holds

| the cell's | held where | who writes it | belongs to the cell? |
|---|---|---|---|
| men | `cell_troops`, `hierarchy/units.py:561` and `:564` | casualties (`percell.py:108`), the pour of reserves (`hierarchy/units.py:910`) | yes |
| the number of men it should hold when full | `_cell_target`, `hierarchy/units.py:580` | set once at the start | yes |
| morale | `cell_morale`, `hierarchy/units.py:382` | its own losses (`percell.py:171`); a pull to the unit's average (`hierarchy/units.py:706`); every unit-wide write, which sets or shifts all cells alike (`hierarchy/units.py:761`, `:777`, `:793`) | yes, but most writes to it are the unit's |
| its own break-point (the share of its men it can lose before it gives way) | `cell_breakpoint`, `hierarchy/units.py:385`, drawn at `:2129` | drawn once, the first time it is checked | yes |
| facing | `cell_facing_vec`, `hierarchy/units.py:378` | the march (`:1802`), turning to an attacker (`:2403`) | yes |
| position | `_node_pos`, `hierarchy/units.py:979` | the march (`:1566`), the push that keeps bodies apart (`:2260`) | yes |
| its place in the block | `_node_rel`, `hierarchy/units.py:978` | set once: an offset from the unit's centre | no: it is the unit's drawing of where the cell goes |
| last speed | `cell_last_speed`, `hierarchy/units.py:373` | the march | the value is the unit's one pace, copied to each cell |
| halted or not | `halted_cells`, `hierarchy/units.py:367` | set each tick from who is in contact (`battle_loop.py`, before the move) | yes |
| a count of ticks since it was struck off its front | `_react_since`, `orchestration.py:573` | the arc reader | yes |
| fatigue | NOT the cell's. `_ColBlock.stamina`, `percell.py:13`, one figure for each FILE as first laid out | `percell.py:301` | **no** |
| skill, Discipline, armour, weapon, reach | NOT the cell's. One value a unit (`hierarchy/units.py:613`, `:616`, `:733`; `core/contact_draw.py:97`) | never changes within a unit | **no** |
| whom it is touching | NOT kept. The contact search finds every touching pair of cells and keeps only the two lists of cells, not who touches whom (`core/contact.py:726` to `:728`) | | **no** |
| who stands beside or behind it | NOT kept. Worked out again from positions whenever a rule needs it | | **no** |
| whether it has heard of a fight | does not exist | | **no** |

Jordan's list in `ED-MB-0042` names morale, discipline, quality, stamina, route, health, armour, facing, damage and
troop count. Of those, the cell today owns men, morale, facing and where damage lands. It does not own stamina,
discipline, quality, armour or a route.

### 1.2 What a cell perceives

- **Enemy cells within two pitches**, to turn toward their middle (`hierarchy/units.py:2403`, reach `config.py:33`).
  It does not perceive them if they lie more than 105 degrees off its facing (`config.py:428`).
- **Enemy cells its weapon can reach**, which is contact (`core/contact.py:695`).
- **An enemy within a pitch and a half in its front 45 degrees**, which pins it so that it may not turn
  (`orchestration.py:596`, inside the arc reader at `:558`).
- **Cells of its own unit within a pitch and a half that have broken** (`hierarchy/units.py:2162`). This is the only
  thing a cell perceives about its own side, and it is read once every six ticks.
- **Its unit's average morale** (`hierarchy/units.py:706`), a unit figure, also every six ticks.

It does not perceive whether the cell beside it is fighting, how full or tired that cell is, which way it faces, or
that the unit is being attacked anywhere it cannot itself see.

### 1.3 What a cell does

- **Turns**, by at most 60, 42 or 24 degrees a tick by its unit's Discipline (`hierarchy/units.py:173`), under two
  different rules: toward the centre of its unit's target while marching (`:1802`), and toward nearby enemies when
  they are within two pitches (`:2403`).
- **Moves** to the place the unit's drawing gives it (`hierarchy/units.py:1566`), and is pushed off any body it would
  overlap (`:2260`). It never chooses where to go.
- **Takes losses** on itself when it is in contact, more if struck from its side or back (`core/contact_draw.py:61`).
- **Gives way** when its losses pass its own break-point; then it stops counting as fighting men
  (`core/exchange.py:89`) and shakes the cells beside it (`hierarchy/units.py:2162`).
- **Stops** when it touches an enemy (`halted_cells`).

It does not pass a man to another cell, ask for one, tell a neighbour anything except that it has broken, or step
toward a fight.

### 1.4 What a cell rolls

At `bfa9e1145`: **one roll in its life**, its break-point (`hierarchy/units.py:2129`). That roll is taken from the
field's shared stream of random numbers, not from a key of its own, so the order in which cells are checked changes
what each one gets.

The losses a cell takes are a share of one draw made for the whole pair of units it is in (`core/contact_draw.py:322`
to `:325`). Whether it stands under a flank or rear blow is one draw for its whole unit (`orchestration.py:979`),
and a failure sets every cell's morale to nothing (`orchestration.py:1019`, through `hierarchy/units.py:761`).

RUN (section 5, run A): two units eight cells wide in contact made 2 casualty draws a tick, one a side, with 8 cells
a side in contact; no cell rolled. The contact search found 8 cell-to-cell pairs (each front cell touches exactly the
one cell opposite, at this weapon's reach) and kept none of them.

The work now in progress in the orchestrating session replaces the one draw with a draw by each striking cell against
the cells it touches. This report takes that as given and asks what else must be true of a cell.

### 1.5 Which cells a cell is linked to

| link | what it is today | stored? |
|---|---|---|
| to its unit's centre | the offset `_node_rel`: "your place is three left and two back of the middle" | yes, and it is the only stored link |
| to its file | the label column, for fatigue (`percell.py:32`) | by label |
| to cells of its own side nearby | found by distance each time: under one pitch for bodies pushing apart (`hierarchy/units.py:2307`), under a pitch and a half for a break spreading (`:2162`) | no |
| to enemy cells | found by distance each time: reach for contact, two pitches for turning | no; the pairs are found and then thrown away |

So the unit today is a star, not a net: every cell hangs off the unit's centre and off unit-wide figures, and no cell
is tied to the cell beside it. The two places where neighbours do act on each other (bodies pushing apart, a break
shaking the next cell) work out who is beside whom from scratch and share nothing.

## 2. Holistic: the unit as nothing but a network of cells

For each behaviour: the rule a single cell would follow, the links it would follow it along, and what the engine does
today. "Emerges" means no rule names the unit. "Imposed" means a unit-wide figure or a unit-wide sort does the work.

| behaviour | the cell's rule, and the links it runs on | today |
|---|---|---|
| **replacement of the fallen** | A cell that has heard of a fight hands men to the neighbour nearer that fight, if that neighbour is short and the cell is facing it. Runs on the own-side links. | **Imposed.** One sort of the whole unit every tick pours men into the front of the block as it was laid out (`hierarchy/units.py:910`). RUN B: a unit struck on its left flank kept the struck cells full with men taken first from the last rank and then from the far corner, seven files away, in the same tick. |
| **troop rotation** | The same hand-over, second half: with what is left of its allowance the cell changes tired men in the nearer neighbour for its own fresh ones. Needs freshness to be the cell's. | **Imposed, and by the wrong shape.** Fatigue is one figure a file, slowed by dividing by the number of cells in that file (`percell.py:328`). RUN B: the struck flank file, all six of whose cells were fighting, had its tiring divided by six, as if five ranks stood behind each (about 1.2 points a tick; the lone fighting cell of RUN B2 tired at 6). RUN B2: a line one cell deep struck on its end tired at the full rate while seven fresh cells stood beside the fighting one and gave it nothing. |
| **hollowing and strain** | Nothing of its own. It is what the two rules above do when a cell is being asked for men and relief from two directions. | **Strain: imposed** as a flat multiplier on losses by the number of faces struck (`core/contact_draw.py:292`). **Hollowing: absent.** The unit is always eaten from its last laid-out rank (audit part 1). |
| **word of an attack, and turning** | A fighting cell is "0 from the fight". Every other cell is one more than its lowest neighbour, updated one step a tick. A cell turns toward its own attackers if it has any, else toward the neighbours with a lower count, else to the command facing. | **Word: absent.** No cell tells another anything. **Turning: emerges in part.** RUN B: after fifteen ticks of a flank fight, the six struck cells and one neighbour had turned; the other 41 cells had never had a facing written. |
| **frontage and overlap** | A fighting cell strikes only the enemy cells it touches and is facing. A side's frontage is then just the count of such links. | **Imposed.** Frontage is measured across the UNIT's facing (`core/contact.py:732` to `:738`). The overlapping part of a wider line does nothing (audit part 2, S11; not re-run here). |
| **wrapping and changing shape** | A cell with no enemy, whose neighbours nearer the fight need nothing from it, steps to an open place that touches both an enemy and its own unit. | **Absent.** Every cell is pulled to its drawn place in the block (`hierarchy/units.py:1566`). Envelopment exists only as a goal given to a whole unit (`hierarchy/units.py:1359`). |
| **cohesion and local breaking** | A cell breaks on its own losses or its own stand roll, shakes the cells linked to it, and is steadied by the cells linked to it. | **Emerges in part.** A cell does break alone and does shake its neighbours. But what steadies it is the unit's average, not its neighbours (`hierarchy/units.py:706`). RUN D: a whole rear rank broken by hand, 12 cells of 60, was unbroken again at the next check in a Discipline 5 unit, and nothing spread. At Discipline 2 it spread one rank in eighteen ticks. |
| **the whole unit breaking** | No rule. The unit has broken when its cells have. | **Imposed three ways, emergent one way.** One stand roll for the unit; one break-point roll for the unit (`core/state.py:32`); morale steps by the unit's size that move every cell alike (`core/state.py:49`). The emergent route is live beside them: the unit breaks when half its men stand in broken cells (`core/state.py:134`). |
| **a command facing** | The one thing that rightly comes from above: a heading the unit holds, which a cell looks along when it has nothing nearer to look at. | **Imposed, but it is not a command.** The unit's facing is the bearing to the centre of its target, turned a little each tick (`hierarchy/units.py:1743`). No order sets it (audit part 1, S1). |
| **movement and spacing** | Spacing: a cell keeps a body's width from every other body. Movement: a cell goes where the command sends it and keeps touch with its neighbours. | **Spacing emerges** (bodies push each other apart, `hierarchy/units.py:2260`). **Movement is imposed:** one pace for the unit, the slowest cell's (`hierarchy/units.py:1602`), and a drawn place for every cell. |
| **withdrawal** | A tired fighting cell changing places with the fresh cell behind it is rotation, above. A unit giving ground is an order, and an order is the command link. | **Imposed, and rightly:** a switch on the unit (`hierarchy/units.py:454`). The relief of one unit by another is a commander's act in a lull (`core/contact.py:435`). |

Count: of eleven, spacing emerges; turning and local breaking emerge in part; word, hollowing and wrapping are absent;
the rest are imposed from the unit.

## 3. Where a unit figure stands in for what cells should produce

| # | the stand-in | where | what it replaces | what would replace it |
|---|---|---|---|---|
| 1 | one casualty draw for a pair of units | `core/contact_draw.py:322` | each striking cell's own blows | a draw by each striking cell along its contact links. **Being built now.** |
| 2 | one stand roll for a unit, and on failure every cell's morale set to nothing | `orchestration.py:979`, `:1019` | each struck cell's nerve | a stand roll by each struck cell; the unit breaks through its cells |
| 3 | one break-point roll for a unit, in the 15 to 30% band | `core/state.py:32` | the cells' own break-points, which exist (`hierarchy/units.py:2108`) | nothing: the cells' rolls already cover it. It is a single roll that decides for a body. The band is Jordan's (`ED-MB-0031`); whether the unit keeps its own roll in it is question 2 |
| 4 | one pour of reserves, by a sort of the whole unit | `hierarchy/units.py:910` | men stepping up from the cell behind | hand to hand along the own-side links |
| 5 | fatigue by file, with depth as a divisor | `percell.py:13`, `:328` | each cell's freshness, and rotation | freshness held by the cell; relief by swapping with a neighbour |
| 6 | rest by file ("a file not beside an engaged file recovers") | `percell.py:335` | a cell out of the fight resting | a cell rests when no neighbour of its own is fighting |
| 7 | one multiplier for the number of faces struck | `orchestration.py:283`, `core/contact_draw.py:292` | the strain on support | nothing: strain is what the hand-over cannot keep up with |
| 8 | one support figure for a whole contact (men behind, as a ratio) | `core/exchange.py:60` | the cells behind THIS cell | the men in the cells linked behind the striking cell. The work in progress, as read while this was written, keeps the pair's one figure |
| 9 | the unit's facing used as every cell's | `hierarchy/units.py:1842`, read by the face a blow lands on (`orchestration.py:931`), the frontage (`core/contact.py:732`), the pour's order, and who is "fixed in front" (`orchestration.py:333`) | each cell's own facing | the cell's facing for anything a cell does; the unit's facing only as the command |
| 10 | every cell aims at the centre of the unit's one target | `hierarchy/units.py:1820` to `:1826` | a cell looking at what concerns it | the three-way turning rule of section 2 |
| 11 | the unit's average morale: pulls every cell toward it, and lowers what every cell inflicts | `hierarchy/units.py:706`, `core/contact_draw.py:179` | neighbours steadying neighbours; a shaken cell fighting worse | the average of the linked neighbours; the cell's own morale in its own roll |
| 12 | morale steps by the unit's size, and all unit-wide morale writes, which move every cell alike | `core/state.py:49`, `hierarchy/units.py:761`, `:777`, `:793` | a cell's own losses | already present as the cell's own erosion (`percell.py:171`); the unit-wide steps would then count the same losses a second time |
| 13 | "half the men in broken cells" ends the unit | `core/state.py:134` | the break reaching everyone | see section 4.5: this threshold turns out to matter a great deal |
| 14 | two ledgers of men: the army's total, and the cells | `battle_loop.py:331`, then `percell.py:139` and `:188` | the cells' men | the cells' men, summed |
| 15 | one pace and one drawn place for every cell | `hierarchy/units.py:1602`, `:978` | cells keeping touch | section 4, rule 6 |
| 16 | one delay of two ticks before a struck cell counts as turned | `orchestration.py:573` to `:631`, `config.py:31` | the cell's actual turn | the cell's facing itself: it is exposed until it has turned |
| 17 | the break-point roll of a cell is drawn from the shared stream | `hierarchy/units.py:2129` | a roll that is the cell's | a key of its own (field, unit, cell), as the per-cell casualty draw has |

Not stand-ins, and to be left alone: skill, armour, weapon and Discipline as one value a unit (the men of a unit are
alike); the order to give ground; the commander's relief of one unit by another.

## 4. The design: the smallest set

### 4.1 Three links

1. **Beside.** Two cells of one unit within a pitch and a half of each other. This is the distance the break-spreading
   rule already uses (`percell.py:299`) and the search that finds such pairs already exists
   (`hierarchy/units.py:2227`). Found once a tick for each unit, used by every rule below. On an undeformed block a
   cell inside has eight such neighbours, an edge cell five, a corner cell three.
2. **Touching.** A cell and each enemy cell its weapon reaches, or whose weapon reaches it. The contact search already
   finds these (`core/contact.py:726`); they are kept instead of thrown away.
3. **Command.** Each cell and its unit's command facing. This is the one link that comes from above, and it is in
   Jordan's first statement: the unit's facing "determines the general orientation of all cells in the unit and
   represents the command direction".

### 4.2 Two things a cell must newly hold

- **Freshness**, moved from the file to the cell. `ED-MB-0042` already says stamina is the cell's.
- **Heard**: how many cells away the nearest fight is, as far as this cell has been told. One small number.

### 4.3 Five rules, and a sixth that is not settled

Each is a rule for one cell, reading only itself and the cells it is linked to.

1. **Fight.** A cell with a Touching link is fighting. It rolls for the men it fells among the cells it touches and is
   facing, and it rolls to stand when it is struck off its front. What it suffers is set by its own facing, its own
   men and its own freshness. (The first half is the work in progress.)
2. **Hear.** A fighting cell's Heard is 0. Any other cell's is one more than the lowest among its Beside neighbours,
   brought up to date one step a tick (on 7 ticks in 10 at Discipline 3 or 4, 4 in 10 at Discipline 2). When a fight
   ends the numbers climb back by themselves, one a tick.
3. **Turn.** Toward the enemy cells it touches, if any. Otherwise toward its Beside neighbours whose Heard is lower.
   Otherwise along the command facing. Always at the existing rate (`hierarchy/units.py:173`). This is one rule in
   place of today's two.
4. **Hand over.** A cell that has heard and is not fighting gives men to a Beside neighbour whose Heard is lower,
   which is short of its full count, and which the cell is facing (within 45 degrees). At most a quarter of a full
   cell a tick, times the Discipline step. With what is left of that allowance it changes its fresh men for that
   neighbour's tired ones. Men carry their freshness with them.
5. **Tire, rest, break.** A fighting cell tires by its exposure. A cell with no fighting neighbour rests. A cell
   breaks at its own break-point or on its own failed stand roll, shakes its Beside neighbours, and is steadied by
   the average of its Beside neighbours.
6. **Step (not settled).** A cell with no enemy, whose lower-Heard neighbours want nothing from it, steps to an open
   place that touches an enemy and its own unit. This is part 4's C6 in cell terms. It was not modelled here.

### 4.4 What is cut

- the whole-unit pour (`Unit.close_ranks` is rewritten as rule 4);
- the file fatigue ledger, its depth divisor and its rest rule (`percell.py:13`, `:301`): the file view that other
  code reads becomes a sum over cells, as the file's men already are (`percell.py:68`);
- the faces-struck multiplier (stand-in 7). Part 4 already flags that its 0.5 is among Jordan's design values, so
  this cut is his to confirm;
- one of the two turning rules, and the two-tick clock (stand-in 16);
- the unit stand roll and the unit-wide morale write behind it (stand-in 2);
- the pull to the unit's average morale (stand-in 11), replaced by the neighbours' average;
- the support figure for a whole contact (stand-in 8).

Nothing is added to the unit. Two tables are added to it for the cell (Freshness, Heard), and one list of links a
tick.

### 4.5 What the paper model shows, and where it says no

MODEL throughout: a grid of cells following rules 2 to 5, contacts held in place, losses as an expected count, no
movement, no morale. Seeds: a fighting cell tires 6 points in 100 a tick times its exposure; a resting cell recovers
5; a quarter of a cell may change place a tick; "heavy loss" is 2% of a fighting cell a tick, "equals" is 0.05%. It
compares arrangements. It does not predict fields. The measure is the fullness times freshness of the fighting
cells: 1 is whole, 0 is spent.

**What emerges without any unit term:**

- *Replacement and rotation, from the right place.* Struck in front, an 8 by 6 unit under heavy loss kept its front
  rank at 49 of 50 men for 48 ticks while its sixth rank emptied and its fifth thinned.
- *Enough depth.* Between equals, whole front struck, after 54 ticks: one deep 0.00, two deep 0.00, three deep 0.42,
  four deep 0.48, eight deep 0.48. Depth beyond four adds nothing to a frontal fight between equals; under heavy
  loss it is a store of men (after 108 ticks: four deep 0.00, five deep 0.27, eight deep 0.51). "Roughly enough depth
  to ensure troop rotation" comes out as two ranks more than the distance from the fight at which a man may rest.
  **That distance is the one seed that decides it** (rest from one cell off the fight: three deep is enough; from two
  off, as in these tables: four; from three off: four or five).
- *A reduced pool, and more contact meaning more strain (S4, S6).* 8 by 4, heavy loss, 18 ticks: front 0.58; front
  and flank 0.45; front and rear 0.33; three faces 0.37; all round 0.13.
- *Hollowing under a pincer (the clarification).* See 4.6.
- *The window after a blow from behind (S9, S10).* 8 by 4, whole rear struck: losses in the first six ticks against
  the same blow in front were 1.27 times at Discipline 5, 1.46 at 4, 1.69 at 2; in the next six ticks 1.03, 1.05 and
  1.11.

**Where it says no. These are the findings.**

1. **Distance between contacts does not hurt (S7).** Two attacking bodies of two files each, on a 12 by 12, an 8 by 4,
   a 12 by 5 and a 30 by 2: side by side on one face, at the two ends of one face, on front and far flank, on both
   flanks, and on front and rear. On each shape the five came out within 0.06 of each other (0.57 to 0.65 over all
   four shapes), and side by side against the two ends of one face came out identical on every shape. The one
   arrangement that was worse was a front body and a flank body meeting at a corner (0.21 to 0.42), because one cell
   is struck two ways.
   The reason is plain once stated: contacts far apart draw on different men. Contacts close together share them.
   From cells alone, separation helps the defender; it can hurt only through something above the cells. Part 4's rule
   for S7 ("the command attends one fight; any other is served less the further off it is") is such a thing: a unit
   figure, not a cell rule. That is question 1.
2. **A pincer is worst only on a unit thin enough for the two fights to share supporters (S5, S8).** Whole faces,
   18 ticks, heavy loss, front and rear against front and flank: two deep 0.00 against 0.24; four deep 0.33 against
   0.45; five deep 0.45 against 0.50; eight deep **0.57 against 0.49**. On the eight-deep block the two faces are two
   separate frontal fights and the corner is worse. Both flanks of an 8-wide unit were never worse than one flank
   twice. The audit found every unit in the season two deep, and there a pincer is worst by a wide margin. On a deep
   block it is not, by supply alone.
3. **One facing for a cell, and the word passing a cell a tick, decide almost nothing by themselves.** Each was
   switched off in turn (a cell may hand over in any direction; every cell hears at once). No figure in the two
   tables above moved by more than 0.03 at 18 ticks, and the rear-blow window moved from 1.69 to 1.75 at Discipline 2
   and not at all at Discipline 5. At 54 ticks the largest move was on a 12 by 5 between equals struck front and
   rear, 0.16 with the facing condition against 0.00 without it: the unit did better for it, not worse. The window is the struck cells' own turning time. The ripple is real and visible, costs one
   pass a tick, and is in his words (S10), so it stays; it should not be expected to decide a fight. (I expected the
   facing rule to be what makes opposite fights costly. The run says it is not.)
4. **Each cell rolling to stand, with a unit ending at half broken, makes depth a wall against shock.** MODEL, whole
   rear face struck, each struck cell breaking with chance 0.5, no spreading: 8 by 1 breaks 62% of the time, 2 by 2
   25%, 8 by 2 1%, 8 by 4 and larger never, because a rear rank is less than half the unit. With a broken cell
   breaking each neighbour at 0.10 a tick for six ticks: 8 by 4 breaks 62%, 12 by 5 36%, 12 by 12 never. At 0.20:
   96%, 96%, never. So the whole result hangs on the spreading rate, and the engine's present rate is far below
   either figure (RUN D: no spread at all at Discipline 5). Per-cell standing therefore needs the spreading rule and
   the unit's end condition settled with it, or deep units stop breaking under shock. That is question 2.

### 4.6 Three behaviours together: rotation under two attacks

MODEL. A unit 8 wide and 6 deep, Discipline 5, heavy loss. Struck across its front from tick 1, and across its rear
as well from tick 13. Averages by rank; "heard" is the count of rule 2 in the middle file.

| tick | | rank 1 | rank 2 | rank 3 | rank 4 | rank 5 | rank 6 |
|---|---|---|---|---|---|---|---|
| 12 | men | 49 | 49 | 49 | 49 | 49 | 42 |
| | heard, facing | 0 front | 1 front | 2 front | 3 front | 4 front | 5 front |
| 14 | men | 49 | 49 | 49 | 47 | 48 | 39 |
| | heard, facing | 0 front | 1 front | 2 front | 3 front | 1 turning | 0 turning |
| 18 | men | 49 | 49 | 43 | 32 | 49 | 49 |
| | heard, facing | 0 front | 1 front | 2 front | 2 rear | 1 rear | 0 rear |
| 36 | men | 49 | 49 | 19 | 8 | 49 | 49 |
| | freshness | 0.48 | 0.71 | 0.81 | 0.78 | 0.64 | 0.46 |
| 48 | men | 48 | 47 | 1 | 0 | 37 | 48 |
| | freshness | 0.28 | 0.44 | | | 0.30 | 0.16 |

For comparison, the same unit struck in front only, at tick 48: ranks 49, 49, 49, 49, 42, 0 men, the front rank's
freshness 0.53.

What happened, rule by rule. Before the second attack the rear rank was the farthest from the fight, so it was the
one giving men forward. The rear blow made it a fighting rank: it turned about in three ticks, and for those ticks it
was struck in the back. Word passed forward a rank a tick. Rank 5 turned to feed the rear, rank 4 followed, and the
line where the two pulls meet settled between ranks 3 and 4. From then on the two middle ranks were the farthest
cells from both fights and gave to both, so the unit emptied from the middle while both faces stayed full. Once the
middle was gone each face had one rank behind it, and freshness on the two faces fell to 0.28 and 0.16, against the
0.53 the front-only unit kept. Total loss by tick 48: 939 men against 510.

That is "increasingly strained and hollowed out", with no rule for strain and no rule for hollowing. It is also the
picture to show Jordan before question 3: by tick 48 the unit is two thin lines back to back with nothing between
them, and no word passes across the gap.

Two more interactions, REASONED and not run:

- *Breaking and supply.* A broken cell neither fights nor hands on. The cells beyond it lose their supply through
  it, so their own rolls worsen. A local break would therefore spread through supply as well as through fear,
  along the same links.
- *Wrapping and depth.* By 4.5, ranks beyond the fourth add nothing to a frontal fight between equals. Those are the
  cells rule 6 could send round an end without weakening the front. A two-deep line has none to spare.

### 4.7 The extremes

| case | what the rules do | fault to expect |
|---|---|---|
| **one cell deep** | No cell is behind another. Struck in front, the front is spent by tick 18 between equals (MODEL, 0.00). Struck on its end, the cells beside the struck one do relieve it (MODEL, 0.62 at 18 ticks and 0.57 at 54), which they do not today (RUN B2). | Struck front and rear, the two pulls on a cell's facing cancel and it keeps the facing it has, so its back stays open for good (MODEL, checked). That is right for one rank of men, and it means a one-deep line caught so is lost. |
| **four cells (2 by 2)** | Struck on one face, two fight and two support: 0.36 at 18 ticks, spent by 54. On any two faces every cell is fighting and nothing rotates. | "Half the unit broken" is two cells. The unit's fate is two rolls. |
| **surrounded** | Every edge cell fights, the inside feeds outward, the unit empties from its centre. 12 by 5 all round: 0.27 at 18 ticks, spent by 54. | The middle rank is as far from the front as from the rear, so its facing stays on the command facing and it feeds the front. The front is therefore better served than the rear. This is the command facing doing what S1 says, but it should be seen and agreed. |
| **60 cells (12 by 5)** | As the tables. | The spreading-rate cliff of 4.5 finding 4. |
| **any size** | | **Order.** The model's swap step was written cell by cell and its result changed by up to 0.16 of a man in a cell when the cells were listed in another order. The hand-over step, worked from a snapshot, did not change. Every rule must read the tick's start and write the tick's end. Today's pour has this fault already: RUN B, front attack, the cell left short moved from one rear cell to another between ticks, because a rounding tie decides the order. |
| **any size** | | **A gap stops the word.** An emptied cell passes nothing on. A hollowed unit is two bodies that cannot help each other (4.6, tick 48). Whether the cells should then close up is question 3. |

### 4.8 What it costs a tick

- RUN C, today, units in contact: 4 cells a side 1.1 ms a tick; 8 cells 1.5 ms; 60 cells 21 ms; 120 cells 54 ms;
  240 cells 247 ms. The cost that grows fastest is the test of every cell against every other for collision
  (6,864 pair tests a tick at 60 a side, `hierarchy/units.py:2448`), not anything to do with fighting.
- MODEL, rules 2 to 5 in plain Python: 60 cells with every edge cell fighting, 191 Beside links, 0.28 ms a tick;
  240 cells, 860 links, 1.6 ms. Each rule visits each cell once and each link once. That is about one part in
  seventy of today's tick at 60 cells.
- Each keyed roll costs about 2 millionths of a second (RUN). Sixty fighting cells rolling for blows and for standing
  is about a quarter of a millisecond a tick.
- The whole-unit sort in the pour goes.

So the cell rules are cheap. The engine's cost is elsewhere.

## 5. The runs, and the falsifier for each design claim

Scripts are in `/tmp/claude-0/s/327405615065/scratchpad/cells/` (`runA.py` to `runD.py` on the engine at `bfa9e1145`;
`model.py` and `m1.py` to `m4.py` for the paper model). The stand roll was switched off in runs B, C and D so that
the cell mechanics could be watched.

| | claim | how checked | result |
|---|---|---|---|
| RUN A | no cell rolls for blows; contact finds cell pairs and drops them | counted draws and pairs, two units 8 by 4 | 2 draws a tick, 8 cells a side, 8 pairs found, none kept. Over 11 ticks 3.2 men were lost and all of them came out of one corner cell of the last rank |
| RUN B | the pour does not come from the cell behind | levy 8 by 6 on hold, struck on its left flank by heavy foot | struck cells of ranks 1 to 5 stayed at 50; the short cells were the struck file's last cell, then the far corner. The attacker lost 0.3 of a man in 15 ticks |
| RUN B | fatigue is the file's, not the cell's | same field | struck file fell 100 to 81.5 in 15 ticks with its depth read as 6; all other files stayed 100 |
| RUN B | cell morale is local | same field | struck cells 4.47 to 5.55; all 42 others 6.00 |
| RUN B2 | the cells beside a fighting cell do not relieve it | heavy line 8 by 1 on hold, struck on its end | the one fighting cell's file fell to 46 in about nine ticks; the seven beside it stayed 100. The one tenth of a man it lost was made up from the cell at the far end of the line |
| RUN C | cost | timed ticks | section 4.8 |
| RUN D | a local break is healed by the unit's average and barely spreads | 12 by 5, rear rank broken by hand, no enemy | section 2 |
| MODEL | hand-over conserves men | summed men and losses over 60 ticks, 8 by 6, front and rear | 2,400.0 before and after |
| MODEL | **falsifier that fired:** "the result does not depend on the order cells are listed in" | shuffled the list | hand-over: no change. Swap: up to 0.16 of a man. Reported as a fault to design out (4.7) |
| MODEL | **falsifier that fired:** "one facing a cell is what makes far-apart fights costly" | switched the facing condition off | no figure moved by more than 0.03. The claim is withdrawn (4.5, finding 3) |
| MODEL | **falsifier that fired:** "a pincer is worst" | front and rear against front and flank by depth | true to five deep, false at eight (4.5, finding 2) |
| MODEL | **falsifier that fired:** "further apart is worse" | five arrangements of two bodies on four shapes | false everywhere (4.5, finding 1) |
| MODEL | hollowing emerges | 4.6 | held |

Falsifiers for the claims that were not broken, to be run when the rules are in the engine:

- *Replacement comes from the neighbour.* In RUN B's field, the far corner cell must still hold 50 men when the
  struck file's neighbours do not.
- *Rotation is the cell's.* In RUN B2's field, the end cell's freshness must stay above the lone figure, and its
  neighbours' must fall.
- *Hollowing.* In a levy unit struck front and rear, the emptiest rank at any tick must be a middle rank, never the
  last.
- *Order.* Listing a unit's cells in reverse must leave every cell's men, freshness and facing identical.
- *No unit term left.* Deleting the unit's average morale, the file ledger and the faces count must break no reader.

## 6. Questions that are Jordan's alone

Rewritten after the critic's pass (section 0a). One question survives:

1. **Should a blow from behind still be able to break a unit quickly, by panic running cell to cell, or must a deep
   unit be ground down?** *In play:* with fast spreading, a rear charge can still break a deep unit within a few
   ticks, by a wave the player can watch and try to cut off. With slow spreading, only thin lines break from shock
   and deep units must be worn down. Recommendation (the critic's and the orchestrator's): keep "half the men in
   broken cells" as the definition of a broken unit, drop the unit's one roll in the casualty band, let a cell be
   steadied by its neighbours and not by the unit's average, and settle the speed of spreading by trial.

## 7. What was not verified

- **Nothing here was run on the per-cell rolling now being built.** All engine runs are on `bfa9e1145`. The work in
  progress was read once, in passing, to avoid repeating it.
- **Rule 6 (cells stepping round an end) was neither modelled nor run.** It is the least certain part.
- **The paper model has no movement, no morale, no attacker and fixed contacts.** Its figures order arrangements.
  They are not predictions, and its seeds (tiring 6, resting 5, a quarter of a cell a tick, rest from two cells off)
  are mine.
- **The standing model** (4.5, finding 4) is a count of cells on a grid with made-up chances. It shows the shape of
  the problem, not its size.
- **Horse, shot, charges, several units a side, and the season's own fields** were not run.
- **The overlap and wrapping row of section 2** rests on the audit's runs, not re-run.
- Jordan's words in the ledgers (`ED-MB-0040`, `ED-MB-0042`, `ED-MB-0167`) were taken as given in the request and
  in the audit; the ledger rows were not opened.
