# Movement and routes in mass battles: the repository's record, and the research

## Status: PROPOSED (2026-12-25, lane MB, `ED-MB-0165`). Part 2 of 3. Reference only.

## A. The repository's own record

Two readers went through the mass-battle ledgers (`registers/editorial_ledger_mb.jsonl` and its archive, the frozen
flat ledger, the lane handoffs, the code's own quotations of rulings) and through `proposals/`, `.designs/` and
`.audit/` (design intent only; the two hidden trees are not canon). A quotation in a docstring or a proposal is a
claim of a ruling, not a ruling; where no ledger row carries the words, that is said.

### A1. What is ruled (Jordan's words, on this subject)

| subject | words | where recorded | built? |
|---|---|---|---|
| route length | "use a formula based upon like 0.5×speed×maximum-ticks-in-battle that determines the maximum length of the pathing route that is allowed to be determined with node placements" (2026-07-02) | `ED-1096`; the movement and pathing audit of 2026-07-02; `Unit._resolve_maneuver_goal` | yes, with "maximum ticks" read as one 18-tick bout (A2) |
| wings | "the wings must go WIDER/further away from centre/their opponent to attack from side, and if they are to go from behind, they must literally go behind their opponent" (2026-07-02) | `ED-1096`; the same audit | yes (`Unit._envelop_goal`) |
| two wings | "the left wing goes wide then cuts back in to attack from side; right wing wheels from behind to attack from point between center and left wing" (2026-07-02): a capability, not a script | the same audit | by routes and orders; no instruction names it |
| the wheel | "maintain distance ... a radius since it's a field coordinate, which helps define wheeling"; "envelopment needs cavalry that moves quickly" (2026-07-24) | `ED-MB-0035` | yes (`Unit._envelop_wheel_goal`) |
| facing and sight | "The unit's face their movement path, but their field of vision is turned towards their target. So this means that while they are very responsive to adjust ... their sides are still exposed." (2026-07-02) | the same audit, gate 3; deferral in `ED-MB-0001` | **no: deferred by his own sequencing**, "AFTER we confirm that envelopment/pincer/wheeling/etc with pathing/routing is confirmed to work" |
| orders in battle | "the speed at which the changes occur is affected by command rating ... the effectiveness of following new role/instructions is affected by subunit's discipline" (2026-07-02) | the same audit, gate 1 | deferred with the above; `ORDER_OBEY` is built and ships `off` |
| turning takes time | "the facing octagon is a damage-received multiplier -- attacks from behind do like TWICE as much damage as from the front; cells are NOT able to turn around instantaneously upon contact -- there must be time spent to react, at least a couple ticks; PLUS if attacked from MULTIPLE SIDES ... it's extra bad, not just a divide-by-two" (2026-07-22) | `ED-MB-0018`, reaffirmed in `ED-MB-0067` | yes |
| the flank's approach | perimeter target points, each approached along the face's normal; "where the angle is like 60 or less" (2026-07-23, a hand drawing; the rest is paraphrase) | `ED-MB-0019`, `ED-MB-0020` | the faces, yes (`perimeter.py`); the approach along the normal, no |
| the pay-off | "multiply damage, which in turn helps collapse morale and checks against discipline" (2026-09-25) | `ED-MB-0067` | yes |
| Cannae | "cannae battle will still require the ability for cannae centre units to be defensive, to move forward then bait enemy and withdraw so they get pulled in and ensure that the cavalry (which must be fast) has the time to make contact from behind for encircle before the centre units get close to routing, so pathing timing is huge." (2026-07-24) | the cell-damage note of that date in `.audit/` | in pieces: giving ground, the feint; no row says the timing is complete |
| emergent, not a shape | "correct, retire them. those are emergent outcomes." (2026-07-02) | `ED-1088`, `ED-908`, `ED-909` | yes |
| conditions | "a unit only starts retreating when the opponent is within X distance / advancing forward only to start withdrawing when X" (2026-07-23) | `ED-MB-0030` | yes (order triggers) |
| collisions | prevent collisions between units; the body is a circle; troops cannot overlap | `ED-MB-0059`, `ED-MB-0079` | yes |
| the field | "fields, not grids. no grids."; "the grid is nominal, an overlay for organization; integers only set up formations" | `ED-MB-0011`, `ED-MB-0102` | yes, except the step of section 2, A5 (a) of part 1 |
| a struck cell | a cell under attack turns to face its aggressor, or the mean position if caught between two (paraphrase; his words are not recorded) | `ED-MB-0081` | yes |
| scale | 50 to 100 men a cell; at least 4 cells a unit, 3 units and 1,000 men an army; typically 5,000 to 10,000; horse at most 75 a cell | `ED-MB-0101` | yes |

### A2. What is an agent's reading, tagged as one in the tree

- **"Maximum ticks" is one bout.** `config.ROUTE_BUDGET_TICKS` carries `[ASSUMPTION: "maximum-ticks-in-battle" read as
  ONE engagement ...]`. The audit that records the ruling says the opposite, in the agent's words and not inside his
  quotation: once fields run over several turns, "T is the full multi-turn battle window, not one turn", and an
  over-long route is "rejected at design time, never silently truncated". The build truncates, visibly (a trace
  event). A field has been up to six bouts since `B19.22`.
- **No number for any turn rate is Jordan's.** The cell's 60 degrees a tick, the block's half of the remaining
  angle, the horse's 0.9 radians a tick round its orbit, the 105-degree field of view: each is an agent's value. No
  note in the tree proposes a turning-angle rule; none sets a minimum distance between separate units beyond
  no-overlap and the deployment gaps.
- **The opening distance**: three cells, "the smallest gap measured to join every melee type in one turn", or the
  longest missile range present. Tagged for Jordan's correction.
- **A route outranks every instruction** (`Unit._resolve_maneuver_goal`); the reach of a waypoint is half a cell.
- **The rout's exits** (`orchestration.rout_exits`): rally, withdraw in order, or run and be chased by mounted
  troops. No words of Jordan's on what the broken do or where they go were found.

### A3. Where the record disagrees with itself

1. **Path budget**: the ruling's record (whole battle; reject) against the build (one bout; truncate). Resolved here
   for the tick count by the ruling's own words (part 3, section 6); truncation with a trace is kept, since a route's
   length is not known where a standing order is validated.
2. **Facing**: the body faces its movement path (2026-07-02, deferred) against an attacked cell turns to face its
   aggressor (2026-11-01, built). No row relates them. They are not in conflict if the first is read of the block and
   the second of the cell, which is how the code already splits facing; part 3, section 2 puts that reading to him.
3. **Rear ranks**: "damage only being emitted by cells in direct contact" against the support of rear ranks. The
   ledger says no row settles it; an agent's reading was built (`ED-MB-0041`). Not this subject's to settle.

### A4. Design intent in the notes (not canon)

The squad-engagement synthesis (2026-09-25, its Part C ruled, `ED-MB-0067`) is the governing statement: the player
arranges formations, then plans routes with waypoints, each step gated by a condition the unit could perceive, with
standing orders and prearranged signals; envelopment, feigned flight and the refused flank are conjunctions of
ordinary orders, each able to fail; movement and facing are per cell. The later proposals of 2026-11-12 (all
`PROPOSED`) add: an order takes effect at once, late or not at all; a wing that chases is absent and one that holds
can turn inward; forming or changing shape only out of contact and at a cost in ticks; an opening distance of a
missile range. The active plan schedules nothing on movement inside a battle; its march items are the days branch's.

Three things the notes want and the tree does not have: an approach along the target face's normal; multi-army
envelopment on one field; and any statement of what encirclement is beyond "pocketing emerges when retreat is
blocked" (the fighting-withdrawal note), which is built for a body that is giving ground and for nothing else.

## B. The research

Three readers, 2026-12-25. Each cited only what it opened and graded the reading: FULL (the whole cited passage),
EXCERPT, or SUMMARY (a relay, a review, an abstract). Their briefs, with every URL and the lists of what could not
be opened, are in `research/historical/`: `mass_battle_cannae_sources_grounding.md`,
`mass_battle_drill_and_doctrine_grounding.md`, `mass_battle_wargame_rules_grounding.md`. What follows is what the
design in part 3 rests on, and how firm each leg is. A figure marked *calc* is a reader's arithmetic from a cited
number, not a figure a source prints.

### B1. Sources read, by weight

| source | kind | read |
|---|---|---|
| Polybius, *Histories* 3.107-118 (tr. Shuckburgh 1889; the Greek for 3.113-117); 18.28-32 | ancient text | FULL |
| Livy 22.36, 44-54 (tr. Spillan and Edmonds; Roberts) | ancient text | FULL |
| Appian, *Hannibalic War* 17-26; Plutarch, *Fabius* 15-16 | ancient text | FULL |
| Asclepiodotus, *Tactics*; Vegetius, *De Re Militari* 1-3; Onasander; Maurice, *Strategikon* (tr. Dennis 1984) | ancient and medieval texts | EXCERPT or through a summarising tool |
| P. Sabin, "The Face of Roman Battle", *Journal of Roman Studies* 90 (2000) 1-17 | peer-reviewed article | FULL (one reader), EXCERPT (two) |
| M. Samuels, "The Reality of Cannae", *Militärgeschichtliche Mitteilungen* 47 (1990) 7-29 | scholarly journal article | FULL main text |
| H. Delbrück, *Geschichte der Kriegskunst* I (3rd ed. 1920), the Cannae chapter | scholarly monograph | FULL, in German; the translations are the reader's |
| A. Goldsworthy, *Cannae* (2001), three chapters | trade book by an academic historian | EXCERPT, from an unofficial host: check against the book before quoting |
| C. Ardant du Picq, *Battle Studies*; A. von Schlieffen, *Cannae*; Clausewitz, *On War* 6.4, 7.7; Jomini, *Art of War* | military treatises | FULL chapter or EXCERPT |
| British War Office, *Rules and Regulations* (1792); Hardee, *Rifle and Light Infantry Tactics* (1855); Cooke, *Cavalry Tactics* (1861) | official drill books | EXCERPT |
| US Army, FM 3-90 *Tactics* (May 2023), ch. 2 and app. C | official doctrine | EXCERPT |
| G. von Reisswitz, *Anleitung ... des Kriegs-Spieles* (1824) | published rules, German | EXCERPT |
| P. Barker and R. Bodley Scott, *De Bellis Multitudinis* 3.2 (2011) | published rules | FULL for command, movement, combat |
| R. Berg and M. Herman, *SPQR* 4th ed. living rules (2022) | published rules | FULL for movement, facing, shock, pursuit, rout |
| *Field of Glory II* and *Pike & Shot* manuals (Slitherine) | official manuals | EXCERPT |
| P. Sabin, *Lost Battles* (2007) | academic monograph with rules | **not opened**: known through a third-party rewording of the rulebook and reviews |
| *Total War* | computer game | community measurements only |

Not opened, and wanted: Daly, *Cannae* (2002); Lazenby; Connolly; Rowland, *The Stress of Battle*; Dupuy's own
books; Taylor (2014) on Roman file intervals; Verbruggen; Rogers; Nosworthy; Nafziger; Engels. No peer-reviewed
medieval spacing figure was opened, and no peer-reviewed simulation of Cannae was found.

### B2. What the sources give, by subject

**Frontage and depth.** About 0.9 m a man in close order (range 0.46 to 1.8: Asclepiodotus' one, two and four
cubits; Polybius' six feet for a Roman against Vegetius' three is unresolved). Depths of 6 to 16 ranks for foot, 4 to
10 for horse. Only the front fights: five of sixteen pike ranks reach the enemy (Polybius 18.29-30). Depth buys
staying power, relief and resistance to being pierced, not blows. *The tree agrees*: a 6 m cell of 50 men is about
seven files by seven ranks, and section 2, A9 of part 1 shows the frontage bound.

**Intervals.** Thirty to 60 m between blocks and a second line 200 to 500 m back (Maurice; the 1792 regulations,
*calc*). Two rule sets punish support that stands too close (DBM, Kriegsspiel). *The tree*: 6 m between neighbours
and 6 m between lines.

**Speed.** Foot in line 57 m a minute, quick time 78, double 138 (1792; Hardee; *calc*). Horse at the walk about 105,
trot 210, gallop 315 (Halleck). A considerable body in line is told not to use the quick step. *The tree*: 60 m a
minute for foot at Discipline 5 and 180 for horse, which fits; 29 and 10 m a minute for the foot that actually ships
(part 1, A5), which does not.

**Turning.** Two movements with two prices. Facing: each man turns where he stands, in seconds, and a column that
faces becomes a line. Wheeling: the line pivots on one end and its outer man walks as many paces as there are files
for a quarter-wheel (1792), so the time is about 1.57 × front ÷ speed: one to two minutes for 1,000 men 8 to 16
deep, sixteen to twenty-seven for a kilometre of line (*calc*). One battalion is the largest body found turning as a
single front. The Africans at Cannae "turned toward the shield" and "toward the spear" (Polybius 3.115.9-10): the
wording is the drill term for each man facing, not for a unit wheeling (the join of the two texts is the reader's
inference; Delbrück, Samuels and Goldsworthy reconstruct a deep column that then faces inward). Rule sets price a
turn three ways: by the distance the outer corner travels (DBM, Warhammer, Kriegsspiel), flat per angle (SPQR, Field
of Glory II, Lost Battles), or by risk of disorder (an SPQR phalanx takes a hit for each hex it pivots).

**Flank and rear.** No measurement of a flank multiplier exists for combat before gunpowder. Dupuy's factor is for
surprise, modern, and by his own institute's account never validated. The sources support modelling the effect as
loss of order and nerve first and casualties second (Polybius 3.116.8; du Picq; Delbrück). Rule sets disagree on
what a flank attack is: an angle (SPQR, DBM), surprise (Kriegsspiel: a flanker counts double only if the target had
no time to turn), or simply more men able to reach (Lost Battles). Sizes run from nothing (Commands & Colors) through
half as much again (Lost Battles) to doubled hits (SPQR). In DBM two small rules do the work: a flank contact is one
pip, and a unit that must recoil with an enemy on its flank or rear is destroyed. DBM and Field of Glory both let
only troops that start behind the line of the target's front make a flank attack.

**Giving ground.** Roman combat as a stand-off with flurries, the loser of each stepping back; many small steps add
up to hundreds of yards, if there is room behind (Sabin 2000, 14-16). Polybius has the Carthaginian centre pushed
back by weight (3.115.5); Livy has it near rout; Plutarch and Samuels have it ordered. Some rule sets bend (DBM's
recoil, Field of Glory II's rationed pushback), some cannot (SPQR stands or routs).

**Encirclement.** Doctrine calls it an outcome, not a manoeuvre: a fixing force in front, an enveloping force with
"a substantial mobility advantage" (FM 3-90). One explicit definition was found: all lines of retreat cut within 800
paces (Kriegsspiel). Otherwise it emerges, by one of two rules: no way out (a recoil or rout that is blocked
destroys the unit: DBM, SPQR, Field of Glory) or many ways in (each side admits more attackers: Lost Battles). What
killed at Cannae, in the ancient texts: attack from several sides, loss of the ordered line, a shrinking perimeter,
dismay, and in Livy alone fatigue. Being too crowded to use weapons is a modern inference (Delbrück, Sabin), not in
Polybius or Livy. Vegetius, Maurice and Frontinus advise leaving the enemy a way out.

**Pursuit and return.** Hasdrubal broke the Roman horse, left the pursuit of the allied horse to the Numidians, and
struck the infantry's rear by repeated charges of squadrons (Polybius 3.116.5-8); the ride took an hour or more
(Sabin). Rule sets price the return at about a turn (Lost Battles), a test (SPQR, Field of Glory), or command points
(DBM).

**Command.** Never alter dispositions in action; use reserves (Vegetius 3.17-19). The pattern across the texts is one
plan set beforehand and one to three reserves. Only Kriegsspiel prices a change of plan (the commander's thinking
time and the messenger's ride). The inference the readers draw, and it is theirs: waypoints belong before contact;
in contact a short list of verbs; new routes only for troops not yet committed.

### B3. Where the sources disagree, on Cannae

| question | positions |
|---|---|
| Roman strength | eight legions (Polybius, Delbrück, Samuels) or four (Cantalupi, as Delbrück reports him); Livy gives both traditions |
| Roman dead | about 70,000 (Polybius), 50,000 (Appian), 48,000 (Livy, Delbrück), 10,500 to 16,000 (Cantalupi) |
| Roman frontage and depth | 800 to 900 m and about 70 deep (Delbrück); about 1,600 m and 30 to 36 deep (Samuels, Schlieffen); Goldsworthy between. Polybius gives no figure, only "closer than before and several times deeper than wide" (3.113.3) |
| the crescent | a literal curve (Samuels), a horseshoe (Delbrück), an echelon of units (Kromayer as Delbrück reports him; Goldsworthy) |
| the centre's retreat | pushed (Polybius), near rout (Livy, du Picq), ordered (Plutarch, Samuels) |
| the Africans' move | facing inward from column (most moderns; Polybius' wording) or wings that extend and swing round (Livy; du Picq) |
| the decisive blow | the horse in the rear (Delbrück; Polybius' own verdict at 3.117) or the Africans on the flanks (the weight of Polybius' narrative; Goldsworthy) |
| Hasdrubal's ride | his own judgment (Polybius) or the plan (Delbrück, Samuels); behind the Roman army or behind Hannibal's (du Picq) |
| how sealed the ring was | sealed: about 3,000 foot escaped (Polybius). Leaky: 14,000 to 19,000 reached the camps or Canusium (Livy 22.49, 22.54; Delbrück). Samuels doubts the last stand and says the horse were too few to close the rear |
| what depth does | mass pressure (Delbrück, Samuels) or sporadic contact and nerve (Sabin, Goldsworthy, du Picq) |

**What this means for a model.** The battle is a race: the centre has to lose slowly for longer than the horse needs
to win, rally, cross and return. Samuels names Ibera (215 BCE) as the same plan failing because the centre broke
first. A sound model produces Cannae sometimes and not always, and one objection to Sabin's refight stands against
any model tuned until Cannae comes out: such a model is not evidence for why it did. The staging in part 1 is
therefore read link by link and against a control, never by whether "Cannae happened".

### B4. Two notes on how the reading was done

One reader also used an academic-index connector for abstracts (three records, marked ABSTRACT in its brief); the
standing instruction for this work was open web sources only, so that is recorded here. No query carried personal
details. Where a reader relied on memory with no page open, its brief tags the sentence, and nothing tagged that way
is used above.
