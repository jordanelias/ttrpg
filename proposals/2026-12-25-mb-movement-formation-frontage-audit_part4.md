# Movement, formation and frontage in mass battles: the open rulings, decided

## Status: PROPOSED (2026-12-26, lane MB; `ED-MB-0166`). Part 4 of 4. RULED BY DELEGATION, NOT BUILT: each decision below was made on Jordan's behalf by an Opus reviewer under his instruction of 2026-12-25, amended once after one adversarial critic's pass, and is his to reverse. Four questions are left to him (section 7); two of them because the answer first given here would have overturned a ruling he had already made. Of it, only section 6 row 2 (C8 and A5) is built; merging the pull request that carries this file ratifies none of it as built behaviour.

## 0. What this part is

> **Jordan's ruling of 2026-12-26, after this report was written: "One roll DOES NOT DECIDE. each cell in contact
> rolls individually" (`ED-MB-0167`).** It overrules part 4's C5, and C4 as far as strain was the obstacle of one draw
> for a whole body, and it drops question 3 of part 4 section 7. Part 5 traces what was built per cell and lost.

Jordan's instruction, verbatim (part 1, section 0): "For open rulings, have Opus carefully review against academic
research, war games, historical military battles, and logical analyses of cells and units", and "Opus to decide on my
behalf based upon what makes sense". Twenty rulings were open: the six that pull request #923 held, four on the
record elsewhere, and ten that this audit's runs raised against his eleven statements. They were decided as one
design. His eleven statements and his clarification ("strained and hollowed out", never split) were not open: the
reviewer was bound to carry them, to say plainly where the evidence disagrees with one, and not to soften either.

**How this text came to be.** A first Opus reviewer decided the twenty. One adversarial critic (Opus, read-only) then
attacked the whole report before it was shown, as the project's rule requires. It found that the measure of strain
did not carry statements 6 and 7, that several decisions narrowed his words, and that some overturned rulings of his
that were never open. A second Opus pass, under the same delegation, amended what the critic broke and sent the
overturned rulings back to him as questions. Eleven of the twenty rulings were amended (C2, C3, C4, C5, C6, C7, C9,
A2b, A5, B2, B3; each says so in its first line and lists what it withdraws); six were corrected in a line (C1, A1,
A3, A6, B1, B4); three stand as first written (C8, A2a, A4); and one is new (C10, the frontage of the blows a unit
returns, which the request names and the first writing had not ruled). The amendments were not reviewed again: the
review runs one round. Section 10 records what the critic found and what was done with each finding.

Each ruling gives the decision, what it carries, the four reviews he asked for, where the evidence disagrees with a
statement of his, what changes in play, the cost, which side of the Godot line it is on, and what would reverse it.

**How to read the citations.** `[A n]` = source n of `research/historical/mass_battle_support_rotation_and_contact_grounding.md`; `[W n]` = source n of `research/historical/mass_battle_wargame_support_and_facing_grounding.md`; `[DD]` = the drill and doctrine brief, `[CAN]` the Cannae brief, `[CR]` casualties and results, `[MBh]` movement and behaviour, `[SEQ]` manoeuvre sequences, `[WR]` war-game rules, `[WM]` war-game models. Grades are the briefs' own: FULL, EXCERPT, ABSTRACT, SECONDARY, TOOL (read through a summarising tool). `facing`, `support`, `shape` = the three readers' runs, which are part 2 of this report (S1, S3, S9, S10; S2, S4 to S8 and hollowing; shapes, S11 and the armies). `part 3` in a citation = `proposals/2026-12-25-mb-movement-and-routes_part3.md`, the earlier movement note. `A-61`, `A-69`, `A-78` = rows of `proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`, Jordan's answers of 2026-11-12.

**What the numbers marked CALC are.** The reviewers worked the rules through on paper-model units (a grid of 50-man cells, contacts held fixed, the engine's own dice for the draw) in hand-run scripts. The scripts are not in the tree and the container's scratch space is reclaimed, so the figures can be re-made only by writing the model again from the rules as stated here. It is not the engine: nobody moves, laps, gives ground or is reinforced, the attackers are not modelled, and morale is not modelled. It shows what follows from the rules, and it is what a build must reproduce or explain. The amended model was checked against the first with the amended rules switched off: five arrangements on a unit 8 wide and 4 deep agree to three decimals. Its settings are given once, in section 1.

---

## 1. The design in one page

Four rules carry S1 to S10.

1. **One command facing** (C1, A2b). A unit has one heading. Its cells look that way unless they are fighting or have been told of a fight.
2. **Word spreads and men turn** (C3, B1). A struck cell starts turning the tick after it is struck. The word passes to the cells beside it, one cell a tick in a drilled unit and slower in a ragged one. A cell that hears turns toward the fighting cell nearest it, and strikes only what stands before it (C10).
3. **Men go forward the way they face, and fewer of them the further off the fight is** (C2, B2). Each supporting cell sends men toward the fight it serves, to replace the fallen first and to relieve the tired with what is left. The command attends one fight. That fight is served in full, and any other is served less the further it stands from the first. No cell is barred from serving.
4. **Strain is what the fighting cells lack, counted over the whole face** (C4). For each face, add up the shortfall of every struck cell and divide by all the cells of that face; then add the faces. A blow in the flank or rear makes the unit draw to stand once its men have had six ticks to turn, against the strain at its height (C5).

A frontal fight between like units adds no draw for now. Whether tiredness alone may break a unit below Jordan's band is his to say (section 5).

**The limits of every figure marked CALC, said once.** They come from a paper model: a grid of 50-man cells, contacts held in place, the engine's own dice for the draw. Nobody moves, laps, gives ground or is reinforced, the attackers are not modelled, and morale is not modelled. The settings are 12 points of freshness lost a tick by a fighting cell times its exposure, 30 recovered at a lull, one man in four changing place a tick, and the distance seed of C2 at four cells. Discipline is 5 and nobody falls unless the line says otherwise. The odds compare arrangements. They do not predict fields.

**Eight files of attackers in all, on a unit 12 wide and 12 deep (CALC):**

| arrangement | mean strain, first bout | highest strain in the first six ticks | broken by the end of bout 1 / 2 / 3 |
|---|---|---|---|
| eight on the front | 0.25 | 0.19 | no draw (held for Jordan) |
| four front, four on a flank | 0.31 | 0.26 | 34 / 58 / 73% |
| two on each side | 0.34 | 0.44 | 38 / 59 / 73% |
| four on each flank | 0.37 | 0.44 | 38 / 60 / 75% |
| four front, four rear | 0.41 | 0.54 | 39 / 62 / 76% |

The strains are lower than in this part as first written (0.38 to 2.04) because eight files cover only part of a 12-cell face, and the count now says so. By strain, many small bodies on every face are no longer the best attack; by the odds of breaking they come level with a pincer, no better.

**Whole faces struck (CALC): mean strain over the first bout, and the chance of breaking on the first draw:**

| unit, wide by deep | front and flank | both flanks | front and rear |
|---|---|---|---|
| 8 by 1 | 1.59, 58% | 1.36, 58% | **2.71, 87%** |
| 8 by 2 | 1.42, 53% | 1.36, 58% | **1.79, 65%** |
| 30 by 2 | 1.40, 52% | 1.41, 58% | **1.79, 65%** |
| 8 by 4 | 1.29, 50% | 1.36, 58% | **1.55, 64%** |
| 12 by 5 | 1.26, 50% | 1.38, 58% | **1.47, 64%** |
| 12 by 12 | 1.25, 50% | 1.38, 58% | **1.46, 64%** |
| 4 by 12 | 1.33, 51% | 1.42, 58% | **1.46, 64%** |

**Men left per cell by rank, front to rear, a unit 8 wide and 12 deep after 18 ticks of heavy loss (CALC, 8% of a fighting cell a tick times its exposure):**

| struck | ranks 1 to 12 |
|---|---|
| in front | 50 50 50 50 50 50 50 50 50 50 28 0 |
| front and rear | 50 50 50 50 28 **0** 20 47 47 47 47 7 |

The body hollows in the middle, and the far face, which the command does not attend, is left short as well. That is "increasingly strained and hollowed out": one body with one pool. It is what a levy looks like under heavy foot. Between equal heavy foot no such hollow can be seen, and C2 says what is seen instead.

---
## 2. The core: what the eleven statements need (group C)

### C1. What is the unit's command facing, who sets it, and what do the cells do with it?
DECISION (ruled by delegation, 2026-12-26): The command facing is one heading a unit holds in `hierarchy/units.py::Unit._node_facing`. It starts as the deployed front, never as the first bearing to an enemy (the whole-turn first look in `_node_advance` is cut). It is changed by three things only: the march (A2b), an order (`facing` joins `_ORDER_SAFE_FIELDS`, given beforehand, at a window or at a lull), and a fight that is not on its front while nothing is on its front, in which case it comes about to the face with most fighting cells. It does not move while an enemy is on its front, unless ordered. Every cell looks along it unless C3 gives the cell something else to face.
IT CARRIES: S1 whole; `ED-MB-0040` and `ED-MB-0067` C1 (facing is per cell). What the block does with it is A2b.
REVIEWED AGAINST
  (a) academic research: for: parts of a body did face apart from the whole, by command (Caesar's alternate cohorts at Ruspina, two legions at the Sambre) or on their own (Cannae, "singly or in companies") [A 6, 10, 11, EXCERPT]. Against: locked pike could not face round singly [A 7, EXCERPT; DD].
  (b) war games: no system read keeps a command facing apart from its parts' facings [W §2 S1]. Field of Glory tabletop is nearest: struck bases turn and the unit then faces two ways [W 17, SECONDARY]. SPQR, FoG II, Kings of War and Hail Caesar face the whole unit [W 2, 4, 9, 12].
  (c) historical battles: Ruspina and the Sambre for a facing the commander sets against two threats. Cynoscephalae against it: the front was busy, and the unit's facing could not be changed.
  (d) cells and units: 8 wide and 4 deep, struck in front and on the left: the command stays front, the left file looks left, and the left is served less the further its cells stand from the front fight (C2). Struck on the left alone: the command comes left in two ticks and the penalty ends. One cell deep, or four cells: same rule, since it reads no depth. Surrounded: the front is engaged, so the command never leaves it. A unit of 60: same.
WHERE THE EVIDENCE DISAGREES: it does not contradict S1. It is silent on a separate command facing, except in the drilled two-front cases.
WHAT CHANGES IN PLAY: a unit has a front the player can see and set, and it keeps it when an enemy appears elsewhere. Today a unit has no front of its own: it stares at the centre of its target.
COST: replaces the bearing-to-target write and the first look. Per tick: one angle a unit. Moves every seeded field in which a target is off the front.
GODOT LINE: oracle rule. Godot draws the turn.
CONFIDENCE: high. Reversed if a run shows units left facing away from an enemy that no rule turns them to.

### C3. Which cells turn, toward what, how fast, after what delay, and does it spread?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): All of them, in a wave. A fighting cell turns to its own aggressors (their average if it is struck from two sides, as `ED-MB-0081` has it). Every other cell serves the fighting cell nearest it among the fights it has heard of, and turns toward that cell. A struck cell begins on the tick after it is struck. **Word passes from cell to cell at one cell a tick times the Discipline step already in use (1.0, 0.7, 0.4)**, and a cell begins to turn the tick after it hears. All turn at today's rate (`_slew_facing`: 60, 42 or 24 degrees a tick by Discipline). Units on `hold` turn too: holding is not marching. Cells turn; they do not leave their places (C6 owns that). Owner: `turn_to_face_aggressors`, widened to the whole unit; the turn toward the target's centre in `_commit_cell_position` is cut for engaged units, and with it the double turn. The two-tick forgiveness in `_octagon_cell_mods` (`FACING_REACTION_TICKS`) is cut: a cell stops being exposed when it has turned, and not before.
IT CARRIES: S3, S9 (now with "command/coordination" as the cause of the spread as well as of the turn), S10; `ED-MB-0018` ("at least a couple ticks"); `ED-MB-0081`.
REVIEWED AGAINST
  (a) academic research: S9 is strongly supported for formed bodies: drill takes a sequence and time [A 17 EXCERPT, 26 SECONDARY]. A window for the flanker is supported (Pharsalus, Cynoscephalae, Vegetius on disorder exploited at once) [A 18, 19, 26]. No source describes a ripple of turning; du Picq describes fear rippling rearward [A 19].
  (b) war games: nobody propagates a turn. A one-step window is common: Warmaster ("inability to turn enough troops quickly enough"), FoG II, Kings of War [W 4, 8, 9]. DBM turns only what is struck [W 1].
  (c) historical battles: the Sambre and Ruspina show steady troops given time to turn. Cynoscephalae shows troops who were not.
  (d) cells and units: 8 by 4, Discipline 5, struck in the rear. Struck cells stand 180, 180, 120, 60, 0 degrees off over the first five ticks. At Discipline 2 the struck cells need nine ticks. In a 12-deep block the word needs 11 ticks at Discipline 5, about 16 at 3 or 4, about 28 at 2. One cell deep, struck front and rear: the cell's average is itself, so one side stays exposed for good. CALC with the turn and the wave taken out, 8 by 4: the highest strain in six ticks falls from 1.36 to 1.00 for both flanks and from 1.65 to 1.33 for front and rear. **The change made here is small in strain: 0.03 at most, at Discipline 2, against word at one cell a tick.** It is kept because it carries his cause, costs no new number, and is what a player sees.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: on S3, plainly. Men not in contact mostly held their places and their facing, and the authorities warn against moving ordered troops once engaged [A 18, 19]; no game read turns the whole unit cell by cell [W §2 S3]. The ruling keeps his intent and meets the warning halfway: every cell turns, no cell leaves its place for it, and turning takes a wave of time in which the men feed nobody.
WHAT CHANGES IN PLAY: hit a unit from behind and you see the disturbance travel through it, in a ragged unit far slower than in a drilled one. Follow up in that time or lose the chance.
COST: one number a cell (the tick it heard). Per tick: each cell against its unit's fighting cells, about 32 x 12 visits for an 8 by 4 struck on two sides. Cuts the forgiveness clock and one of two turning rules. Moves every field with a flank or rear contact.
GODOT LINE: oracle rule. Godot smooths the drawn angle between ticks.
CONFIDENCE: high on the struck cells and the delay; medium on one cell a tick (a seed). Reversed if the wave changes no result when it is switched to instant in the built engine.

### C2. Replenishment: from where, how fast, at what cost, and for whom?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): From the cell behind, hand to hand. Each supporting cell passes men to the next cell on the way to the fighting cell it serves (C3), and only when it faces that way (within 45 degrees). In a tick it may pass at most one man in four of a full cell, scaled by the Discipline step (1.0, 0.7, 0.4) **and by how far off the fight is**. It makes up the fallen first; what is left of the allowance changes places with tired men, bringing the fresh forward. **The command attends one fight**: the longest unbroken run of fighting cells on the face it looks along, or, with nothing on that face, the fight it is coming about to (C1; of two equal ones, the one struck first). A fighting cell in that run is served in full. Any other is served at 1 / (1 + d / 4), where d is the straight-line distance in cells from it to the nearest cell of the attended fight. **Four cells (24 m) is one number and a seed.** At four cells the supply is halved, at eleven it is 27%, and it is never nothing. This replaces the three angle steps (full, half, none). Freshness becomes a property of the cell. Out of contact, gaps made by shot are filled toward the command's front by the same rule. Owner: `Unit.close_ranks`, rewritten. It replaces the pour from the last rank, and the depth division in `percell.update_stamina`, which was the same rotation counted a second way.
IT CARRIES: S2, S4, S5, S7 whole (his "healing" is the troop count, so distance cuts the replacing of men as well as their relief), his "troop cells that are not directly in contact with an opponent are instead serving for troop rotation"; `ED-MB-0028` part 1, `ED-1017`, `ED-MB-0042` (stamina is the cell's).
WITHDRAWN: the rule that a fight opposite the command gets no relief, which barred half of a pincered unit from rotating; the claim "with no term for any of it", since distance is a term; and the claim "so no new number", since using the octagon's damage figure as a rate of relief was a new number under an old name.
REVIEWED AGAINST
  (a) academic research: replacement of a man who falls is attested in places [A 12, 17, EXCERPT] and asserted by du Picq [A 19]. Relief of whole lines is well attested [A 1, 2, 8, 10]. Rotation of fit ranks inside a unit is not: Sabin finds "no clear ancient evidence ... and plenty of arguments against it" [A 1, EXCERPT, peer-reviewed]; Devereaux agrees [A 3]. No source read measures distance between contacts [A §2 S7].
  (b) war games: Warhammer removes the casualty from the back rank as men "step forward"; Impetus takes losses off the rear unit [W 6, 14]. DBM, SPQR, Warmaster and FoG II transfer nothing [W 1, 2, 4, 8].
  (c) historical battles: the Mutina marsh fight for replacing the fallen; Ilerda and Pharsalus for fresh against tired, but by cohorts.
  (d) cells and units (CALC). Distance, two bodies of two files on a 12 by 12, mean strain of the first bout: side by side 0.10; front and flank, about seven cells apart, 0.11; the two ends of the front, nine apart, 0.14; both flanks, eleven apart, 0.14; front and rear, eleven apart, 0.17. With the distance rule taken out, side by side and the two ends are equal at 0.10. The two ends of one front against side by side: 0.22 against 0.20 on an 8 by 2, 0.07 against 0.05 on a 30 by 2, 0.20 against 0.16 on an 8 by 4. One cell deep there is nobody behind and the cell is spent by tick 9. On an 8 by 2 struck front and rear the two fights are one cell apart, so distance costs nothing there; the harm is exposure and the want of anyone in between.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: on "continually healed". The record supports replacing the fallen, and relief in a lull. It does not support a steady exchange of fit men. The ruling keeps his statement whole and says so.
WHAT CHANGES IN PLAY: men visibly move up from behind the fight, and a second fight far from the first is starved of them. Where losses are heavy (levy under heavy foot, a long fight, shot) the middle empties: at 2% of a fighting cell a tick, the 12-deep unit struck front and rear has 32 and 28 men left of 50 in its two middle ranks after one bout and none after three (CALC). **Between equal heavy foot the loss is about 0.04% of a fighting cell a tick, and after three bouts every cell still holds 49 of 50. There only strain shows, and no hollowing of men.** What can be seen between equals is the hollowing of freshness, from the faces inward. An 8 by 6 fighting in front only stands at 0.22, 0.47, 0.65, 0.78, 0.85, 0.87 by rank after one bout; struck front and rear it stands at 0.12, 0.32, 0.40, 0.63, 0.43, 0.05, and after three bouts at 0.35 or less everywhere. The middle is drained faster than in a frontal fight, though it stays the freshest part.
COST: replaces two rules with one. Per tick: one visit a cell after C3's assignment, and one distance per fighting cell; no sort of the whole unit. Moves every field with melee. The readers of stamina, each named: `column_stamina_share` (`rounds_d`) reads the contact cell's own freshness. `_drain_scale` stays, as the one way exposure tires men, and the crowding factor in it goes with C4. `column_exhausted` reads the file's mean freshness, which is the same arithmetic as today's file ledger (12 divided by the depth, a file, a tick), so its erosion of morale does not move by this ruling.
GODOT LINE: oracle rule. The number of men drawn in a cell is Godot's.
CONFIDENCE: high on source and direction; medium on distance as the form; low on one man in four and on four cells. CALC: with the seed at two, four or eight cells front and rear stays the worst of the two-contact arrangements on whole faces. Reversed if the built engine shows the front of a deep unit starving in an ordinary frontal fight.

### C4. How do strain and hollowing under several contacts arise, is separation measured, and what makes a pincer worst?
**OVERRULED IN PART by `ED-MB-0167`: each cell in contact rolls individually; see the note in section 0 and part 5, section 4.**
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): Out of C2 and C3, read in one quantity. A unit's **strain** is read, not stored. For each contact, the struck cell's lack is its exposure on that side (1, 1.5 or 2, from its own facing) less its fullness times its freshness. **For each face, the lacks of its struck cells are added and divided by the number of all the cells of that face, struck or not. The faces are then added.** The divisor no longer moves when an enemy joins, so adding contact can only add. Separation is the distance in cells between a fight and the one the command attends (C2), and it bites by starving the far fight. An emptied cell strikes nobody, and it counts as fighting and lacking everything until it is refilled or the enemy has stepped into its place and struck the cell behind. Shot is not a contact and adds no exposure: it reaches strain only through the men it takes out of cells that are fighting. The crowding multiplier (`MULTI_SIDE_SHOCK`) is cut. The envelopment shock (`MB_ENVELOP_SHOCK`) is **not** cut: it is Jordan's (`ED-MB-0115`, `ED-MB-0067` C2) and is held for him in section 5; it stays meanwhile, in the form he ruled. `_compute_atom_sides` stays as the one reader of the faces.
IT CARRIES: S4, S5, S6, S7, S8 with the limits below, his clarification, and `ED-MB-0018`'s "extra bad, not just a divide-by-two", shown in (d).
REVIEWED AGAINST
  (a) academic research: front, flanks and rear together were the worst case (Cannae, Adrianople, Roosebeke) [A 6, 9, 13 FULL, 24]. Fighting two ways halved the depth [A 26]. No source read compares opposite with adjacent attacks, or measures separation [A §2 S7]. **Beside S8, the academic brief's own inference runs the other way for a deep body**: opposite faces can each be served by the nearer half, while front and flank make a corner that neither face's files cover. Sabin gives two causes for the harm of flank and rear attacks, "not just the psychological shock they caused but the fact that they crowded the victims in on one another" [CR D2, read directly]. C5 carries both: the draw for the shock, the want of room for the crowding.
  (b) war games: seven systems make being shut in worse than any contact [W §2]. Lost Battles alone penalises opposed pairs [WR]. Warhammer gives nothing for the second of two opposite flanks [W 6]. Most cap by face [W 1, 2, 4, 6].
  (c) historical battles: Cannae for. Against a mechanical collapse: Ruspina and the Sambre held two fronts; at Trasimene men fought about three hours; Caesar's ring under Sabinus and Cotta held from dawn to the eighth hour (Gallic War 5.35, TOOL grade), though forming it "diminished the hope of our own troops" (5.33).
  (d) cells and units (CALC).
  **S6, more contact.** An 8 by 4 struck on 1, 2, 4, 6 and 8 cells of its front: mean strain 0.01, 0.04, 0.16, 0.28, 0.45, while the freshness left in its supporting cells goes 1.00, 1.00, 0.97, 0.91, 0.85. In the rear: 0.05, 0.13, 0.36, 0.60, 0.89, and 1.00, 1.00, 0.95, 0.87, 0.78. Four fresh cells joining a front that has fought twelve ticks: the old mean fell from 0.51 to 0.47; the new count rises from 0.25 to 0.47. In 600 random fields with another contact added, no earlier than those already there, strain fell in none, at that tick or later in the bout. When the added contact comes EARLIER than another it can lower the later strain, because men already turned to meet the first are ready for the second: a feint made too soon warns the unit.
  **Extremes**, first tick and highest of three bouts: front only, any shape, 0 and never above 1. Fresh and full, struck across the whole rear, 1.00 and 1.48. One cell deep all round, 2.00 and 5.00. Four cells (2 by 2) all round, 2.00 and 4.00. Sixty cells (12 by 5) all round, 2.00 and 3.98. One cell of an 8-cell rear, 0.12 at contact, where the old mean gave 1.
  **"Extra bad".** Front and rear against twice a frontal fight on half the depth, which is the plain divide-by-two: 1.55 against 1.11 on an 8 by 4, 1.45 against 0.90 on an 8 by 8, 1.46 against 0.89 on an 8 by 12. Across Disciplines 5, 4 and 2 the ratio is 1.40 to 1.63.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: S7 and S8 are unsupported either way as such; S4 to S6 are supported as a tendency. **S8, arrangement by arrangement (CALC).** *Whole faces struck:* front and rear is the worst pair on all eight shapes tried, by strain and by the first draw. Both flanks come second by the first draw on every shape but one cell deep, where they tie with front and flank (58%). By mean strain both flanks come behind front and flank on units one and two cells deep and eight wide, where two flanks are two or four cells and a front is eight. *Bodies of equal size:* on lines and blocks up to five deep the worst is the pincer on the two flanks, which on a line are its farthest points (8 by 2, bodies of two: 1.36, against 0.80 for front and flank and 0.35 for front and rear; 30 by 2: 1.41, 0.81, 0.09). On a 12 by 12 and on columns it is front and rear. So on the first draw a pincer, one kind or the other, is worst on every shape tried. **Where it only ties:** a front attack and a flank attack that meet at the corner strike one cell from two sides. With bodies of two that equals both flanks by mean strain on an 8 by 4 (0.43 each) and passes both pincers on a 12 by 12 (0.18, against 0.17 and 0.14), and by the third bout the odds of breaking on the 12 by 12 are level (68 to 69%). The brief's corner is therefore real in this model, and the pincer's lead there is only in the first draw. The distance rule is what puts both flanks above front and flank on an 8 by 4 (1.36 against 1.29; without it, 1.19 against 1.25).
WHAT CHANGES IN PLAY: a second attacker matters by how much it strikes and by how far it is from the first. The player's best move becomes the far side of an enemy already held, and the enemy's answer is to turn, give ground or bring help. The end of a line counts as a whole face however few cells it has, so four files on the two ends of a 30-wide line strain it far more than four files on its front.
COST: cuts one multiplier. Per tick: a sum over fighting cells. **It removes the extra casualties of being struck on several sides**: in part 2's levy fields with the stand draw off, crowding was 7.2 of 27.3 men a tick front and rear, 8.7 of 25.1 front and flank, 8.9 of 32.2 all round. That is on the notice list for Jordan, because the 0.5 is listed among his design values.
TWO LADDERS, SETTLED: exposure enters twice, for two things. It tires the man (`_drain_scale`, which strain sees later as lost freshness), and it is his openness now, which ends when he turns. Strain READS the first and does not add a second drain. The paper model has always drained by exposure (12 points times the arc), though this part as first written did not say so, so its rear and pincer figures need no correction for it; it leaves out posture. Exhaustion's erosion of morale (`column_exhausted` in `core/state.py`) stays and is not part of strain: strain never moves morale, and only the stand draw reads strain. If Jordan lets tiredness break a unit (section 5), that draw REPLACES the erosion, so that one quantity has one ladder.
GODOT LINE: oracle rule; strain is what Godot should show (one of `MultiMesh`'s four custom floats).
CONFIDENCE: medium-high on the form; medium on counting the end of a line as a whole face. Reversed if, in the built engine, strain falls when an enemy joins later, or if front and rear by whole faces is not at least as bad as front and flank.

### C5. The one roll at first contact: stay, change or go?
**OVERRULED IN PART by `ED-MB-0167`: each cell in contact rolls individually; see the note in section 0 and part 5, section 4.**
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): The site stays; it is Jordan's (`A-61`). What changes is when the unit draws and what the obstacle is made of. **A blow on a flank or rear face opens a window of six ticks (one phase, `TICKS_PER_PHASE`), and at its sixth tick, or at the bout's last if that comes sooner, the unit draws once to stand.** The obstacle is `base`, plus the terms that hold (`shaken`, `reserve_behind`, `reforming`), **plus the unit's strain at its height within the window**. The fixed `struck_flank` 1 and `struck_rear` 2 are no longer added at this site, because the strain measures the same thing. A face struck while a window is open joins it. A face first struck after it has closed opens another, so a token touch does not use up the unit's one draw. In each later bout one window opens at the first tick if the unit is still being struck on a face its command does not look along, as today's once-a-bout reading has it. A unit whose command already faces the striker opens no window; one that comes about within the window still draws, once, and is not asked again. A broken enemy opens none (A6). `_contact_face` as repaired by A3 says which face it is. The three results stay: stands, gives ground, breaks. **A unit that must give ground and has no room behind it breaks instead** (`_yield_pocketed`, measured from the outline).
**The charge.** It still draws at the moment of contact, since a charge is decided before anyone can turn. All its present terms stay, `struck_flank` and `struck_rear` among them, so a charge into a fresh flank or rear is exactly as hard to withstand as today. One thing is added: the strain the unit was already under from other fights on the tick before. A charge that lands on a flank or rear counts as that face's draw for the bout. The fall of a commander reads the unit's strain in the same way. The feint does not.
WITHDRAWN: the draw each time strain reaches a new whole number, and the draw at a bout's end. The second is a break without a shock, below Jordan's band (section 5).
IT CARRIES: `A-61` ("a shock can break a body sooner"; "cavalry, flanks and officers decide battles"), S10, S4 to S8, `ED-MB-0067` C3 (Discipline kept, pressure folded into it), `ED-MB-0005`.
REVIEWED AGAINST
  (a) academic research: for a sudden break: many clashes were decided at or before the first shock [CR D5, read directly], rear attack brought collapse [A 19], and shock is the first of Sabin's two reasons [CR D2]. Against letting it decide everything: battles more usually ran an hour or more [CR A11, C2]. No room to step back is his second reason [CR D2; A 1].
  (b) war games: FoG II drops cohesion for a flank charge only if the target is already fighting [WR, W 4]; Kriegsspiel needs surprise [WR]. DBM destroys a recoiler with no room; DBA 3.0 merely stops it [WR]. SPQR all but routs at once [WR]. Lost Battles thinks large flank bonuses exaggerated [WR, SECONDARY].
  (c) historical battles: Pharsalus and Cynoscephalae for quick collapse, both of troops already committed in front. Sambre, Ruspina and Trasimene against.
  (d) cells and units (CALC), an 8 by 4. **Idle and fresh, whole flank struck, then nothing more: it breaks 43% of the time at Discipline 5, 57% at 4, 83% at 2** (by today's obstacle 50, 60 and 86; in part 2's runs most flank blows were drawn as rear, 71% at Discipline 5). Whole rear: 60, 76 and 97% (today 71, 81 and 97). One cell of the flank or rear: 32% (today 50 or 71), nearly all of it the `base`. Held in front by four files for twelve ticks and then struck by four more, Discipline 5: on the flank it breaks 63% of the time within the bout and 81% by the next; in the rear, where four files are half a face, 51 and 70%; a second body in the front line opens no draw at all. Today's charge obstacles, unchanged: an unbraced unit charged by horse in a fresh rear stands at 4 plus the charge's own size, which breaks at least 87% at Discipline 5. After twelve ticks of fighting along its whole front it carries 0.57 more.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: it does not; the current code does, by letting one roll at the first touch decide before a man can turn.
WHAT CHANGES IN PLAY: a flank attack on an idle unit now gains three things: two ticks or more of blows that are not returned (C10), exposure until the men turn, and a real chance of a sudden break. The player sees a unit in trouble for six ticks and can still help it or press it. A blow on a unit already fighting is much worse than one on a fresh unit.
COST: removes two terms from one site and the once-a-bout latch, and adds the window's start tick and its height, two numbers a unit. No new draw. Moves every field with a flank or rear contact: this is the largest change to outcomes in this file.
GODOT LINE: oracle rule.
CONFIDENCE: high that the roll must wait for the men to turn; medium on six ticks, chosen because it is the phase the engine already has and because the struck men of a drilled unit have turned within it; medium on keeping `base`, which gives even a one-cell touch about three chances in ten. Reversed if, built, a flank attack on a unit held in front does not beat a second body put in the front line.

### C7. Should a frontal fight be decided by the wearing down of depth?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): **The deciding part is held for Jordan (section 5): whether an ordinary frontal fight between equals may end in a rout far below his 15 to 30% band, and by what.** Until he answers, no draw is added for tiredness. The band (`ED-MB-0031`), the shocks of `A-61`, and the erosion of morale that exhaustion already causes remain the only ways a unit breaks. What is decided: depth supplies fresh men first and numbers second (C2), a locked front spends that supply where the player can see it, and strain is read all the while. So a unit worn down in front is the one that a flank blow, a charge or its commander's fall will break (C5).
IT CARRIES: S2; `ED-1017`; `ED-MB-0041`'s "depth's value lives in the relief terms and the refill"; `ED-MB-0031` and `A-61` as they stand.
REVIEWED AGAINST
  (a) academic research: **the sources divide on what a front fight costs the winner.** Hoplite victors lost about 5% on average and losers about 14% [CR A1, read directly]; Punic War victors about 5%; later Roman victors far less, under 1% in the examples given [CR A5]. This engine's half a percent is close to the late Roman figures and far below the hoplite ones, so its killing between equals may be low for hoplites, not simply right. Whether most of the loser's dead fell after breaking is NOT established: Sabin calls it a spectrum [CR A8], and the casualties brief lists the share as not established. Fatigue and fresh men decided [CR D3], and collapse came from panic, shock or "the sheer accumulation of casualties and fatigue" [CR D1].
  (b) war games: every design read ends a unit well short of destruction [WM, reading 1]. FoG II gives extra ranks resilience only [W 4]. Lost Battles spends freshness [WM L6].
  (c) historical battles: against depth as a winner by itself: Cannae, and Pharsalus, where ten deep lost to shallower lines [CR D3]. For it: Leuctra, fifty deep against twelve [A 16].
  (d) cells and units: like against like, heavy foot loses about 9 men of 2,400 in three bouts, and 0 of 60 frontal fields decided (part 2). An outmatched unit does break in front, by casualties: levy under heavy foot in 20 fields of 20, at a mean tick of 36 to 43. If a draw at the bout's end were allowed (CALC, Discipline 4, obstacle the strain alone): one or two cells deep breaks by the end of bouts 1, 2 and 3 in 35, 58 and 73% of cases, four or eight deep in 33, 56 and 71%; between two equal four-deep units one has broken in 55, 81 and 92%. The 58, 83 and 93% first given here for one cell deep counted a second draw that C5 no longer has. At Discipline 4 and no loss, then, depth past two cells buys little. It pays when losses are heavy.
WHERE THE EVIDENCE DISAGREES: with today's engine, not with a statement of his.
WHAT CHANGES IN PLAY: until he answers, two equal lines that lock stay locked, and something else must settle it. That is how the game plays today, and it keeps most fields of one like unit a side undecided.
COST: none.
GODOT LINE: oracle rule.
CONFIDENCE: high on what depth supplies; the rest waits on him.

### C6. Shall cells move to engage, by what rule, keeping what depth; and shall the shapes exist?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): Yes. Once word of a fight has reached it, a cell that touches no enemy is **spare** if it has no enemy ahead of it, or if two cells of its file (the fighting cell and one behind it) already stand between it and the enemy. Spare cells move in twos, a lead and its follower, to the nearest open place that touches both an enemy cell and their own unit, at the unit's pace. They never pass through a friend. A place taken becomes the cell's slot. So overlapping files come round the end, a wedge's shoulders come up, and a column opens out, by one rule. The depth kept is two cells, about fourteen men. **A unit on `hold` does it too, against an enemy unit that is already touching it, and against no other.** `hold` keeps the block and its command facing where they are; it does not keep idle men from the fight that has come to them. A free unit's spare cells may also take a place against an enemy unit that has not yet touched it, if that place touches their own unit. Owner: `Unit._node_advance` (the pull to slot).
**Shapes.** Line and Column are one rectangle; what tells them apart is width and depth, which the season's `order_unit` act shall carry. Arrowhead and GappedLine stay, as his adjudication `ED-909` has them, and shall be laid on the game's path: `geometry.footprint_for` stops ignoring the shape. `reform` does what it says, out of contact only: it assigns the new slots and the men walk to them, so it takes as long as the farthest man's walk, and the draw's `reforming` term applies meanwhile.
IT CARRIES: S11, now for held units too ("move to support and engage the surrounding troop while ensuring that they very roughly keep enough depth"); `ED-909`; `ED-1088` (nothing here is a named manoeuvre); CLAUDE.md §0.2 (nothing ships inert).
WITHDRAWN: "A unit on `hold` does not do it", which was the first reviewer's own exemption and not in his words.
REVIEWED AGAINST
  (a) academic research: lines deformed, and wings wheeled in on an overlapped end [A 14 FULL, 15]. Men pressing up to the fight could wreck it: Agincourt's rear ranks and Dupplin Moor [A 1, 23]. Reform only in a pause (Zama) [MBh X4].
  (b) war games: Warmaster wraps spare stands round and laps; SPQR trades depth for front, but not beside an enemy; Hail Caesar moves supports with the fighters [W 2, 8, 12]. FoG II and Kings of War keep the block rigid [W 4, 9]. None states a minimum depth. Kriegsspiel times a change of shape by the last man's walk [WR].
  (c) historical battles: Mantinea and Leuctra for overlap and depth. Dupplin, Agincourt and Roosebeke for what crowding does. The rule only fills open places, and bodies cannot overlap, so it cannot make a crush.
  (d) cells and units: 16 by 4 on a held 8 by 4. Four files overlap each side. Today 2 of 32 overlapping cells ever touch the enemy. By this rule the overlap on each side is eight spare pairs, and up to four leads find a place on the held unit's four-cell flank; fighting cells go from 8 toward 16 in about six to eight ticks (an estimate from the distances, not a run). A held 30 by 4 struck in the middle by a column four wide: its files beside the column have no enemy ahead, so leads and followers come in along the column's flanks as far as they stay joined to their own unit, and the rest keep the line. **In the shipped line of two cells only files with no enemy ahead of them are ever spare**, because the two cells of a fighting file are the depth kept. A 4 by 12 column keeps 4 by 2 where it fights and has 40 spare cells to open with. Four cells: a 2 by 2 spares nothing. Two equal lines: nothing moves.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: partly. Units and reserves closing in is well attested; individuals spreading to widen a fight is rare, and no rule read widens a wedge. His caveat, "roughly keep enough depth", is what makes it safe, and it is the condition in the rule.
WHAT CHANGES IN PLAY: a wider line wraps a narrower one, whether it came on or was told to stand, and pays with a thinner body. A narrow column that drives into a held line is closed on from both sides. An arrowhead is a way of starting a fight.
COST: per tick, spare cells against enemy cells within reach. The heaviest and riskiest item here. Makes `reform`, the shape field and the `reforming` term live. Moves every field with an overlap.
GODOT LINE: which place a cell takes is an oracle rule; walking there and drawing it is Godot's. Path search across the field may use `AStarGrid2D` in the port; the oracle needs only a straight step to an open neighbour.
CONFIDENCE: medium. Low that the Arrowhead will earn its place: if a wedge does no better than a line of the same men in any staged match after this, retire it and ask him about `ED-909`. The held unit's part is reversed if holding lines unravel, that is, if a held unit's fighting files are left with less than two cells.

### C8. The own-side stop inside one unit: build the repair, and when?
DECISION (ruled by delegation, 2026-12-26): Build it: in `resolve_toi_and_commit` step (2), a pair of cells of the same unit no longer stops each other. Pairs of different units still do. Overlap inside a unit stays prevented by `_separate_bodies`, which runs after it. It lands with pull request 923, on that branch, first.
IT CARRIES: `ED-MB-0059` and `ED-MB-0079` still hold (no overlap). It serves A2a and C6, which both turn and move blocks.
REVIEWED AGAINST
  (a) academic research: a line does lose its dressing on the march [DD §3.2]; it does not stand still for six minutes with nothing in front of it. No support for the jam.
  (b) war games: none read makes a unit block itself; a group moves as one [WR, DBM].
  (c) historical battles: none bears on it. It is a defect.
  (d) cells and units: neighbours in a rigid block sit exactly one pitch apart, so any turn while marching brings some pair a hair closer on the straight-line path. One wide file has no such pair across; an 8 by 4 has 52 neighbouring pairs, a unit of 60 over 100, so the jam grows with size.
WHAT CHANGES IN PLAY: units arrive. Undecided preset-army fields went from 9 of 20 to 0 on main, and from 10 to 1 on 923.
COST: one condition. Fewer pair tests a tick. Moves every field with an oblique march.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed if a run finds two cells of one unit closer than a pitch at a tick's end.

### C9. Pull request 923: merge, hold, or change?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): Change it, then merge. **It keeps fixes 1, 3 and 4, gains C8, and takes A5 in place of fix 6** (A5 removes the same factor entirely). A1 and A6 are not added to it; they land with the draw (section 6, landing 8). Of these C8 is the one that matters. The bar for merging is C8's own: units arrive.
IT CARRIES: `ED-1096`, `ED-MB-0102`, `ED-MB-0011`.
REVIEWED AGAINST
  (a), (c) research and battles: nothing bears on a merge. The fixes themselves agree with the drill sources (a pace that does not depend on direction).
  (b) war games: the same.
  (d) cells and units, from the runs. For it: false flank draws between level lines go from 51 to 0; the preset envelopment works; the five-unit army decides in 41 ticks, not 94.5. **"Do not merge as it stands" rests on three things, and no more:** (i) the oblique march is worse, 11.0 cells made in 36 ticks against 20.2, because faster cells of one unit stop one another more; C8 cures the cause (28.6 on main with the stop removed). (ii) The horse draws to stand against the unit it has broken in 20 of 20 fields of one probe (7 before with no order, 15 told to hold; movement note, part 3 section 6). (iii) One staged field, 2,000 men in one unit against three of 500, goes from 15 wins in 20 to 2, because the broken unit stands beside its victor and breaks it. The third is weak evidence: one staging, an army of one unit, main's own 15 wins "not clean evidence" by part 2, and 10 undecided preset fields of 20 against main's 9 is no difference. **One against three has not been run with C8 added.** Points (ii) and (iii) are A6's fault to cure, and main has the same fault.
WHAT CHANGES IN PLAY: nothing in the shipped season's fields of one unit a side, apart from pace. In fields of several units a victor beside a unit it has broken stays at risk until landing 8.
COST: a second pass over the tests it re-staged. Its three tests left red are read again after landing 8, not weakened.
GODOT LINE: not applicable.
CONFIDENCE: high on C8; medium on merging before A1 and A6. Reversed if, with C8 in, preset armies are left undecided in more than 3 fields of 20.

### C10. Whose blows count when a unit is struck off its front?
DECISION (ruled by delegation, 2026-12-26; made after the critic's pass): **Each contact cell strikes across its own facing, and only at an enemy ahead of it.** The width of front a side brings to a contact is the sum, over its contact cells, of how much of each cell's own width, measured across that cell's own facing, is covered by the enemy cells it touches and that stand ahead of it (within a quarter-turn either way). A cell standing behind another of its unit on the same line of sight counts once, as the union of widths does now. Owner: `core/contact.py::_find_contacts_standoff`, which today passes the two UNITS' facings (`head_a`, `head_b`) to `geometry.engaged_frontage`; it passes each cell's facing instead. The reading is the same for both sides and for every contact, so it adds no case for flanks.
IT CARRIES: `ED-MB-0040` ("each cell has its own octagon facing", "each cell has its own capacity to receive and issue damage", "damage only being emitted by cells in direct contact"); S1; S10's "specific advantage against the cells in which they have contact"; the word "frontage", which the request names twice and the report had given no ruling.
REVIEWED AGAINST
  (a) academic research: a flank is where the men and weapons do not point [DD §5.1], so a man struck there cannot answer until he turns. The beaten "were struck with impunity from behind" [CR A13]. Against a lasting immunity: the Egyptians taken in rear "wheeled round under a storm of blows" and fought [A 15, a romance].
  (b) war games: not reviewed as such. The briefs record who turns, not how many blows a turned part returns, apart from Field of Glory, where struck bases turn and then fight [W 17, SECONDARY].
  (c) historical battles: at Ruspina and the Sambre the men who had faced about fought to their new front.
  (d) cells and units. Today: a held unit struck in flank brings 0.01 cells of front against 6 and still returns nothing after its cells have turned, so the flanker lost 0.06 of a man in 15 ticks against 2.40 for a frontal attacker; a held unit struck in the rear returns full blows with its men's backs turned (2.44) (part 2, S10). Under C1 a unit engaged in front keeps its facing there, so without this ruling its flanker would never be struck back at all. By this rule a struck cell brings, tick by tick from contact (CALC, geometry only): in flank, Discipline 5: 0, 0, 0.50, then 1; Discipline 4: 0, 0, 0.26, 0.90, then 1; Discipline 2: 0, 0, 0.09, 0.33, 0.69, then 1. In the rear, Discipline 5: 0, 0, 0, 0.13, then 1; Discipline 4: full by the seventh tick; Discipline 2: nothing for five ticks, full by the tenth. Head-on lines: as now. One cell deep between two enemies: it strikes the one it faces and not the other. Surrounded: every struck cell strikes once it has turned.
WHERE THE EVIDENCE DISAGREES: with the engine, not with him.
WHAT CHANGES IN PLAY: a flank or rear attacker has a short time of free blows, longer against ragged troops, and then a fight. Nobody stands on a flank unharmed for good.
COST: one heading a contact cell in place of one a unit. The attacker's losses rise on flanks and the struck side's returned blows fall for some ticks in the rear. Between equals this is a few men; against poor troops it is more. Not measured in the engine.
GODOT LINE: oracle rule.
CONFIDENCE: high that the unit's facing is the wrong owner; medium on a quarter-turn as the edge of "ahead" (at a quarter-turn the width is already nothing, so the edge itself decides little). It must land with C3 and B1: before them a cell struck in the rear never turns and would never strike back. Reversed if head-on fields move.

---
## 3. The questions held in pull request 923 (group A)

### A1. What becomes of a unit that breaks, with and without a way out, and of a beaten side with none?
DECISION (ruled by delegation, 2026-12-26): It is settled on the tick it breaks. Take each of the unit's four faces and count the share of that face's cells with no standing enemy cell within three cells (`YIELD_POCKET_REACH`) straight outward. **The most open face gives the share of the men who get away.** They leave the field at once, chased as now by mounted troops and units told to pursue. The rest stay and are cut down or taken by every enemy unit touching them, foot included, through the existing chase and capture draws. The edge of the field is open; its own side's bodies do not close a face. The broken unit is then out of the fight: no body, no orders, no target, no contact, and no weight in its army's mean morale. It still counts as broken in the army's broken share (`_broken_share`, 0.6). When a whole side routs, each of its units is asked the same question before the rally draw. Owner: the rout check in `battle_loop.run_battle`, with `orchestration.rout_exits`.
IT CARRIES: `A-78`'s loss by kind ("troops who died or got captured or deserted"): those who cannot get away are the captured and the dead. His recorded words on Cannae are about timing (the horse must have time to make contact from behind: the note under `ED-MB-0040`, part 3 A1) and say nothing on what a closed ring does; that it destroys is the sources' reading, in (a) to (c). Together with A6. Its "free to turn on the next the same tick" is made good by A2b. (Corrected after the critic's pass: first written as "his Cannae premise", which is not in his words.)
REVIEWED AGAINST
  (a) academic research: what separates a loser's 14% from half or more is pursuit and being unable to run [CR A7, read directly]. Livy's and Delbrück's figures fit a ring that leaked about a fifth; Polybius' fit a sealed one [CAN Q6].
  (b) war games: a blocked rout destroys in DBM, SPQR, Field of Glory and FoG II; Kriegsspiel defines it by lines of retreat cut [WR §7]. None lets a share leak.
  (c) historical battles: Cannae and Trasimene closed; Zama and Pharsalus open but ridden down; Trebia, 10,000 broke out forward.
  (d) cells and units: an 8 by 4 struck in front only: three faces open, all leave. Front and both flanks: the rear is open, all leave. A 12 by 12 with two files on each side: ten twelfths of a face open, 83% leave. Closed by a whole body on each face: none leave. A gap of two files in eight: a quarter leave. One cell deep or four cells: the same count on smaller faces.
WHERE THE EVIDENCE DISAGREES: no statement of Jordan's on the broken exists. Vegetius, Maurice and Sun Tzu advise leaving a door open because trapped men fight harder [DD §6.3]; this ruling does not model that (see the end).
WHAT CHANGES IN PLAY: beat a unit and you are free to turn on the next the same tick. Closing a ring is worth the men it takes; a gap in it is visible and costs you prisoners.
COST: replaces the broken body that stands. The test runs once a break, about a face's cells against nearby enemies. Moves every field where a unit breaks while its army stands. Also cures standing orders firing on the routed, and the routed marching at the enemy (`_is_moving_atom`).
GODOT LINE: who escapes is an oracle rule. The running figures are Godot's to draw.
CONFIDENCE: high on leaving the fight; medium on the leaking share. Reversed if sealed rings turn out never to form in built fields, which would make the test idle.

### A2a. Does a wheel cost what its frontage implies?
DECISION (ruled by delegation, 2026-12-26): Yes, and there are two ways to turn, with two prices. **Wheeling** (the block swings, on the march): the turn in a tick is at most the unit's pace divided by the distance from its centre to its farthest cell, and never faster than a man turns. **Facing** (each man turns where he stands, in a fight or on a `facing` order at a halt): C3's rate, and the men keep their ground, so a unit 8 wide and 4 deep that faces its flank is now 4 wide and 8 deep. Owner: the wheel in `Unit._node_advance`; facing resets the wheel's zero (`_node_facing0`) so no slot moves.
IT CARRIES: S9; the wheel half of S1.
REVIEWED AGAINST
  (a) academic research: the drill books give both. A quarter-wheel's outer man walks 1.57 times the front [DD §4.2, EXCERPT]; a facing takes seconds and shows a front only as wide as the old depth [DD §4.1]. At Cannae the Africans' words are those of facing [CAN Q4].
  (b) war games: DBM, Warhammer and Kriegsspiel price by the farthest man; SPQR, FoG II and Lost Battles charge a flat turn [WR §3].
  (c) historical battles: Cannae (columns faced inward); Cynoscephalae (a phalanx could do neither).
  (d) cells and units: a quarter-turn at one cell a tick: four cells (2 by 2), 2 ticks; 8 by 4, 6; 20 by 2, about 15; 30 by 2, about 23; 48 wide, about 38. Surrounded: it does not wheel, since it is held in front.
WHAT CHANGES IN PLAY: width is paid for in time. A wing meant to turn in is set up narrow and deep, then faces.
COST: replaces the flat share of the remaining angle. One division a unit a tick. Slows every wheel, horse included. Needs C8 first.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed if wheels this slow leave the preset envelopment unable to arrive within the field's bouts.

### A2b. What does the block face: its path, its enemy, or a commanded front?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): Its commanded front, which on the march is the way it is marching. Out of contact, a unit faces along its path (its route's leg, its manoeuvre goal, or straight ahead in its own column) and covers ground only as far as it faces it: pace times the cosine of the angle between, not below zero. In contact, C1 holds. It never faces a target's centre as such. Units giving ground, kiting or retreating are exempt and keep facing the enemy. **A unit with nothing left before it gets a path.** If it is not in contact, has no order or route still to carry out, is not on `hold`, and no standing enemy cell lies anywhere ahead of its front within its own width, its goal is the nearest cell of the standing enemy unit it has picked (`assign_targets`, which already drops the broken). It wheels onto that path at A2a's price and marches. The rule is today's overhang goal (`MB_WHEEL`) with its condition widened from "the whole body stands beyond the enemy's ends" to "nothing stands ahead". Jordan deferred his path ruling until envelopment and routes were confirmed to work. That condition is lifted, because the runs show this is part of why they do not.
**A freed victor, then.** *In mid-line,* with its own enemy gone under A1 and its neighbours still fighting: the nearest standing enemy is the one before a neighbour, so it wheels and comes in on that enemy's flank, going round friends and never through them. *An army of one unit against three:* the moment the first breaks, if another already touches it the command comes about to that fight (C1); if none does, it wheels on the nearest. *On `hold`:* it stays, and turns only if struck. *Two level lines:* each has an enemy ahead, so neither swings.
IT CARRIES: his ruling of 2026-07-02 ("The unit's face their movement path, but their field of vision is turned towards their target"), S1. The men still see and pick targets off the path.
REVIEWED AGAINST
  (a) academic research: bodies marched the way they faced, and changed direction by wheel, facing or column [DD §4.1]; an oblique march gained only about 25 degrees.
  (b) war games: DBM groups go straight or wheel, never sideways; SPQR moves only into its front hexes [WR].
  (c) historical battles: Mantinea, where lines drifted because each man edged to his right [A 14], shows how strong the forward habit was. Cannae: Hasdrubal's horse went from one beaten enemy to the next.
  (d) cells and units: an 8 by 4 with a waypoint a quarter-turn off wheels for six ticks, gaining ground only in the later ones, then marches. A freed 8 by 4 beside a neighbour's fight pays the same six ticks. Two level lines never swing, since each marches down its own column: this is what kept fix 2 from working (it faced the target's centre). A unit of four cells hardly notices; one of 60 must plan ahead.
WHAT CHANGES IN PLAY: no more sidestepping at full pace. A unit marching past an enemy shows it a flank. A victor does not stand idle or march off the field; it turns on the next enemy, at the speed its width allows.
COST: cuts the bearing-to-centre aim. One cosine a unit a tick, and one look ahead for units out of contact. Moves every route and envelopment.
GODOT LINE: oracle rule. Godot may propose a route's points; what the block does along them is the oracle's.
CONFIDENCE: high on the path; medium on the freed unit's goal, which no run has tried. Reversed if units marching to a flank arrive edge-on and cannot fight, or if freed units leave a line open that their side needed held.

### A3. Flank or rear: by angle or by position, and measured off what?
DECISION (ruled by delegation, 2026-12-26): Two questions, two readers. **How much a man is exposed** stays by angle, off his own cell's facing (`_octagon_cell_mods`). **Which face of the unit is fought on** is by position, off the command facing: ahead of the line of its foremost cells is the front, behind the line of its rearmost cells is the rear, between the two is a flank. "Ahead" and "behind" mean by at least half a cell, with the attacker's contact cells averaged. Owner: `orchestration._contact_face`, the one reader; `_arc_of`, `_compute_atom_sides` and `_compute_front_fixers` all ask it.
IT CARRIES: `ED-MB-0018` and `ED-MB-0040` (the man's arc); C4's faces; which fight the command attends (C2), and which blows open a draw (C5).
REVIEWED AGAINST
  (a) academic research: a flank is where the men and weapons do not point [DD §5.1]; that is the man's facing. No source gives a boundary.
  (b) war games: DBM, both Fields of Glory and Pike & Shot require the attacker to start behind the line of the front: position [WR]. SPQR goes by hex angle.
  (c) historical battles: at Cannae the Libyans "got on their flanks" because the Romans had walked past them: position.
  (d) cells and units: bodies touch one cell apart, so an attacker in front stands a full cell ahead of the line and reads as front however far to the side; one square on the flank of a four-deep block stands within its depth and reads as flank. The 100-in-100 misreading as rear cannot recur, since it came from 7 degrees of lean. Corner bearings of 45 to 49 degrees stop deciding fields. One cell deep: the flank band is only as deep as one cell, so an end is a flank only when met end-on. Surrounded: four faces, not two.
WHAT CHANGES IN PLAY: "struck in flank" in the report means what a player sees. A flanker marched round by a route is no longer called flanked itself, because the enemy is on its front once it has faced.
COST: replaces the bearing test; a projection per contact. One test asserts the angle reading (part 3 section 3) and changes with it.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed if the face still flips when an attacker slides a quarter of a cell along a flank.

### A4. How far apart do two armies open?
DECISION (ruled by delegation, 2026-12-26): Forty cells (240 m) in every field, archers or not: the floor `orderofbattle.APPROACH_ROWS` goes from 3 to 40. **And the approach stops spending the battle's clock.** A bout in which nobody fought and nobody shot does not count toward `max_bouts`. A bout with no contact, no volley and no unit nearer its enemy at its end than at its start closes the field undecided: neither side came on.
IT CARRIES: `ED-1096` (routes need ground); his Cannae timing.
REVIEWED AGAINST
  (a) academic research: a bowshot is given as 133 to 329 m [DD §2]; forty cells sits inside that. A charge's last rush is 150 to 200 m [DD §3.3].
  (b) war games: most open well out of reach. Kriegsspiel measures the flanker's run-in against the time to react [WR].
  (c) historical battles: armies stood off before fighting (Agincourt, three hours) [SEQ §1]. Cannae's horse needed an hour or more [CR C2].
  (d) cells and units: foot closing on foot at one cell a tick each meets in 20 ticks; foot on a waiting line in 40; horse on foot in 10. An 8 by 4 can wheel a quarter-turn and still march 14 cells before contact. At three cells a unit of 60 cannot turn at all. Today forty rows eat 40 to 50 of 108 ticks, which is why organised armies run out of time.
WHAT CHANGES IN PLAY: every battle has an approach in which there is something to decide. No battle is lost to the clock before it begins.
COST: one constant and one condition in the bout loop (`massbattle._run_and_grade`). Longer fields: one or two approach bouts, cheap ticks since nobody is in contact. Moves every foot-only field.
GODOT LINE: oracle rule. Godot may play the approach faster.
CONFIDENCE: high on one distance and on the clock; medium on forty. Reversed if foot-only fields become long without becoming different.

### A5. Does Discipline slow a march?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): No. One pace for foot (1 cell a tick) and one for horse (3), less what they carry (the load factor of pull request 919). **`MB_ENVELOP_SPEED_MULT` (2.0) stays: a unit ordered to envelop or sweep still goes twice as fast.** Stance keeps its effect. Discipline goes on setting how tightly the shape is held, how fast men turn, how fast word spreads and how fast they relieve. Owner: `Unit._node_advance`, where `disc_mult` leaves the pace (`vel`).
IT CARRIES: `ED-MB-0017`, both halves: "cavalry has to be 2-3/tick or higher", and "units that envelop are typically fast, especially cavalry; if you aren't applying speed the envelopment will always be worse". It overtakes fix 6.
REVIEWED AGAINST
  (a) academic research: a line's ordinary step was 57 m a minute, against 60 here; horse at the trot 200 to 220, against 180 [DD §3.1, EXCERPT]. An ill-drilled line is "floating, unsteady, and disunited", not slow [DD §3.2]. No source read separates heavy foot from light by pace.
  (b) war games: DBM charges undrilled troops command points, not distance; FoG II takes away their free turn [WR §3].
  (c) historical battles: at Arsuf and Crécy the ill-disciplined went too soon and too fast, not too slowly [MBh E4].
  (d) cells and units: a levy (Discipline 1) today makes 0.16 cells a tick and needs over 100 ticks for forty cells against a waiting enemy; at one pace, 40. Its looser shape and 24-degree turn still make it the worst body to manoeuvre with. The same at four cells or 60.
WHAT CHANGES IN PLAY: levies and skirmishers stop being the slowest things on the field. Poor troops arrive on time and in worse order.
COST: cuts one factor. Only with C8: without it, faster marches jam worse (16 undecided of 20 when every unit marched at Discipline 5's pace). Moves every approach.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed by a drill source that times raw troops slower over the same ground.

### A6. Does a unit that has broken still shock the unit that beat it?
DECISION (ruled by delegation, 2026-12-26): No. With A1 there is no broken body beside the victor to do it. The men left behind with no way out strike nobody, count as no face, and call for no draw (`_pair_reads`, `_compute_atom_sides` and the front fixers skip a routed striker; a broken striker raises no envelopment shock either). It is built with A1, not before.
IT CARRIES: the same intent as A1.
REVIEWED AGAINST
  (a) academic research: the beaten "were struck with impunity from behind" [CR A13]; "Ancient battles were picnics, for the victors". None gives fleeing men a flank attack.
  (b) war games: routers fight nobody in any system read; FoG II's exert no zone of control [WR].
  (c) historical battles: Cannae: Hasdrubal's horse went from one beaten enemy to the next. A rearguard could turn (the Malfosse) [MBh R7], but that is a rallied body.
  (d) cells and units: 2,000 in one unit against three of 500: 25 of its 28 stand draws came from the unit it had broken. Remove those and it goes from 2 wins to 8 of 20, with 9 undecided, which are locked fronts that nothing settles until Jordan answers (section 5). The advantage of numbers (77% at two to one) rests on this fault: with only the shock removed it falls to 41.5%, because a broken unit's falling morale is averaged into its army's. Leaving it out of the mean won back a third of that in one probe. The rest should come from C4: the larger side has bodies left over to strike a second face. **That is an expectation, not a measurement.**
WHAT CHANGES IN PLAY: winning a fight never breaks the winner.
COST: one skip at three readers. Moves every field of several units.
GODOT LINE: oracle rule.
CONFIDENCE: high that it is wrong today; medium that numbers recover at all: A6 lands with A1, C4 and C5, and two to one is measured there. Reversed by nothing in play; its timing changes if two-to-one stays below main's 77%.

---

## 4. Open on the record elsewhere (group B)

### B1. `ED-MB-0081`: does a cell struck from its blind arc turn to face its attacker?
DECISION (ruled by delegation, 2026-12-26): Yes. A man who is hit knows it. The blind arc still limits what a cell notices before contact (targets, order triggers); once a cell is in contact it turns, from any angle, after C3's one-tick delay. The view gate comes out of `turn_to_face_aggressors` for cells in contact, and the reading of `ED-MB-0081` marked "Jordan to correct" is corrected to his stated rule, which names no exception.
IT CARRIES: S3, S9, S10; `ED-MB-0081`; `ED-MB-0018` (rear is still twice as bad, for as long as it lasts).
REVIEWED AGAINST
  (a) academic research: individuals could and did turn (Cannae) [A 6]; the Egyptians taken in rear "wheeled round under a storm of blows" [A 15, a romance]. Against: phalangites could not [DD §4.4].
  (b) war games: DBM and Field of Glory turn a unit struck in rear at once if its front is free, rear attacker first [W 1; WR]. SPQR and Warhammer hold it [W 2, 6].
  (c) historical battles: the Sambre for; Cynoscephalae against, where the front was engaged, and there C2 serves the rear by its distance from the front fight, so a deep phalanx's rear is nearly alone.
  (d) cells and units: struck in rear, Discipline 5: exposure 2, 2, 2, 1.5, 1 instead of 2 for ever. Discipline 2: nine ticks. One cell deep and pinned in front: it never turns, since its attackers balance. Four cells: the same as 60 for the struck men.
WHAT CHANGES IN PLAY: a rear attack is the best opening there is and has to be followed up.
COST: cuts one gate. `tests/valoria/test_face_aggressors.py` pins the exception and changes. Moves every rear contact.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed only by his saying the exception was meant.

### B2. The ranks behind: do they add blows, or only replenish and relieve?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): They only replenish and relieve. The cells behind no longer add to the blows (`exchange._pair_troops`: `SUPPORT_STACK_ENABLED` and the rank cap go). `support_a` becomes a figure of the arm times the cell's fullness, seeded at today's fully backed value (2.0 for hand weapons, 2.7 for pole arms, 3.2 for pike). **This narrows a closed row.** `ED-MB-0041` J-18 (closed 2026-10-06 on Jordan's "adopt plan recommendations then") caps support "at the ranks a troop type's weapon reaches", by a table marked "[ASSUMPTION; medium; Jordan to correct]" that counts cells behind as ranks. The principle is kept and the table goes to zero, because at the cell's scale no weapon reaches past the cell it is held in. It is on the notice list for him; his "(B)" would restore the stack as built.
IT CARRIES: `ED-MB-0040` ("damage only being emitted by cells in direct contact"), S2, and the reason in J-18 ("depth's value lives in the relief terms and the refill").
REVIEWED AGAINST
  (a) academic research: five of sixteen pike ranks reach the enemy [DD §1.4, Polybius]; with hand weapons only the front rank fights [DD §1.4, after Sabin].
  (b) war games: they divide. DBM gives pikes and spears a bonus for ranks behind; Warmaster and Triumph! likewise [W 1, 8, 15]. FoG II gives extra ranks resilience only [W 4].
  (c) historical battles: Pharsalus and Cannae: more men behind did not mean more blows.
  (d) cells and units: this settles where blows come from. A cell is six metres deep and holds about seven ranks. Five pike ranks at 0.9 m stand in 4.6 m, so the longest weapon in the game is used up inside the front cell. **It does not settle how hard an arm strikes.** The engine already counts all 50 men of a contact cell as front men (`core/attrition.py`), so 2.0, 2.7 and 3.2 on top of that are not ranks and not geometry. They are calibration figures, kept so that ordinary losses do not move at the same time as everything else, and they are owed a re-measurement against the contact table. One cell deep strikes as hard as four deep, and tires far sooner. Surrounded: every struck cell strikes **once it has turned to its enemy** (C10); a cell caught between two enemies on opposite sides strikes only the one it faces. Four cells: the two in contact strike.
WHERE THE EVIDENCE DISAGREES: with the engine's scale, not with him.
WHAT CHANGES IN PLAY: a deep block no longer hits harder, it lasts longer. Pikes stay the hardest hitters to their front.
COST: cuts the walk of every cell a pair. Two-deep pole arms and pikes rise from 2.0 to 2.7 and 3.2, thin units rise most, and partial depth stops mattering. Moves every melee figure, so it is re-measured with C2.
GODOT LINE: oracle rule.
CONFIDENCE: high on where the blows come from; low on the three figures. Reversed by Jordan stating (B), or if the cell's size in metres is ever changed to less than a pike's reach.

### B3. `ED-MB-0028`'s unbuilt halves: relief between units over ticks, and recovery of men?
DECISION (ruled by delegation, 2026-12-26; amended after the critic's pass): **Relief** stands as written; **recovery inside a battle is withdrawn.** The `relieve` order at a lull is a first form of relief, not a replacement. The two units trade places by ranks of cells, one rank a tick, front rank of the fresh unit first; both carry the `reforming` term until it is done. It may begin at a lull, or inside a bout when the front unit is out of contact because it has given ground. It does not begin in contact. Owner: `core/contact.py::_exchange_lines`. **Men come back after the battle, as Jordan has it** (`A-69`: "there is SOME recuperation of numbers afterwards"; `A-78`), by the graded draw that is already built and on (`references/troops.yaml`, `aftermath`). Nothing is added to it. `ED-MB-0028`'s words ask for "some ability for a subunit to recover troop count" and do not say inside a battle, so the aftermath answers them.
IT CARRIES: `ED-MB-0028` parts 2 and 3; `ED-1017`; `A-69`; `A-78`; "troop rotation".
REVIEWED AGAINST
  (a) academic research: relief of lines is the best attested form of all [A 1, 2, 8]. Delbrück and Quesada Sanz call it impossible in contact as described; Sabin makes it feasible in a lull [A §3]. Stragglers returning is attested loosely [MBh P1]; no figure exists, which is a further reason not to fix one.
  (b) war games: mostly barred in contact (DBM, FoG II) or dear (Kings of War) [W §2]. Impetus 1 had it and players found it too easy; Impetus 2 dropped it [W 18, forum]. Lost Battles does it cheaply.
  (c) historical battles: Ilerda and Pharsalus for; Zama, where the second line would not admit the first, for what refusal costs.
  (d) cells and units: a four-deep unit relieved by another four-deep unit takes about eight ticks, near half a bout, during which either is one obstacle step worse. One cell deep: two ticks. Surrounded: impossible, as it is never out of contact.
WHAT CHANGES IN PLAY: a second line becomes a second wind. Pulling a unit out is a manoeuvre that can go wrong. Rest in a battle gives back breath, not men.
COST: `_exchange_lines` spread over ticks. Last in the order. Moves only fields with a `relieve` order.
GODOT LINE: oracle rule. The passage of men through men is Godot's to draw.
CONFIDENCE: medium on relief. Reversed if relief makes a two-line army unbeatable in the two-to-one field.

### B4. `proposals/multiunit_envelopment_plan.md`: adopt, retire, or superseded?
DECISION (ruled by delegation, 2026-12-26): Superseded; retire it: delete the file with its `FORK:` row. Its Path B (all units on one field, envelopment emergent, no scripted convergence) was Jordan's choice of 2026-06-22. It is how `massbattle.resolve_field` works today, and it stands. What the plan built on, the envelopment-shock flag, has never fired in these runs; it is Jordan's and stays (section 5).
IT CARRIES: Path B; `ED-1088`; `ED-909`.
REVIEWED AGAINST
  (a), (c) research and battles: envelopment is an outcome of fixing, going round and cutting off [DD §6.1, FM 3-90]; Cannae was simultaneous. The rulings here carry that.
  (b) war games: the systems the plan names (Total War, Field of Glory) do what `resolve_field` does: every body on one field.
  (d) cells and units: the runs put up to four bodies of one army on one unit at once, on every face, and the pairs, faces and fixers were read across all of them. The plan's Phases 0 and 1 are therefore done. Phase 2 is A2, A4 and C6. Phase 3 is C1's order and windows. Phase 4 is the order of building below.
WHAT CHANGES IN PLAY: nothing.
COST: a deletion. The isolated-duels loop the plan complained of (`systems/mass_battle/sim/multi.py`) is a workbench tool; whether to keep it is that file's own question. One thing to carry forward: test nearby cells through a spatial index if armies grow past a few hundred cells.
GODOT LINE: not applicable.
CONFIDENCE: high. Reversed if some content of the plan is found that no ruling here covers.

---

## 5. Held for Jordan: rulings of his that the first decisions would have overturned

The delegation covered OPEN rulings. The critic found that some of the first decisions overturned rulings Jordan had already made; each was checked at its source (part 3, A1). Those parts are not decided. For each: his words, what the first decision would have changed, what stands until he answers, and the recommendation.

**1. May an ordinary front fight end in a rout below his band? (`ED-MB-0031`, 2026-07-23; `A-61`, 2026-11-12)**
His words: "routs would occur as early as 15% losses with 30% the upper hand", and he chose "A: yes, a stand draw beside the band", recorded as "a shock can break a body sooner".
What the first decision would have changed: most units in a front fight between equals would have broken from tiredness, at under 1% losses. That is neither the band nor a shock.
What stands until he answers: the band, the shocks, and no draw for tiredness.
The finding, squarely: **between like units the band is never reached.** Equal heavy foot lose about 9 men of 2,400 in three bouts, and 0 fields of 60 decided. One of three things has to give:
  - *Option 1: kill faster between equals until the band is reached.* To lose 15% in three bouts the killing would have to be about forty times what it is (simple division, not a run). In play, battles are slaughters and the winner of an even fight has lost nearly as much as the loser. Hoplite figures allow more killing than today, but their victors lost about 5%.
  - *Option 2: let tiredness decide below the band* (C7 as first written). In play, two locked lines settle in one to three clashes, few men die before one runs, fresh reserves are worth a great deal, and the band is left for lopsided fights and shot. On paper, between two equal four-deep units one has broken 55% of the time after one bout and 92% after three (CALC, Discipline 4).
  - *Option 3: let locked fronts stay locked* until a flank, a reserve, a relief, a charge or a fallen commander decides. In play, manoeuvre is everything, and two equal armies that only push at each other draw. A field of one unit a side mostly ends undecided, and those are the season's fields today.
Recommendation: option 2, on a slower pace than the seeds give. The sources read say front fights ended in a collapse of will from shock, losses and fatigue together, and the season needs a plain fight between two units to have a result. It would keep his 15 to 30% as the point where losses alone break a unit, and would add tiredness as a second road to the same end. If he prefers his band to be the only road without a shock, option 3 is the honest one, and option 1 is the one to avoid.

**2. When is a unit struck in flank or rear asked to stand? (`A-61`, 2026-11-12)**
His words are above; the option he took says "cavalry, flanks and officers decide battles".
What the first decision would have changed: it removed the draw at a flank or rear contact, so a fresh unit taken in flank could never have broken suddenly.
What stands: the draw stays, and C5 only moves it to the sixth tick and builds its obstacle from what the men are suffering. A charge still draws at contact.
Recommendation: accept that reading. At contact, as built, a flank blow is a coin toss that ends before anyone turns. At six ticks it is still a sudden break (43% for a fresh drilled unit taken along its whole flank, CALC), but the attacker has to have struck enough of the unit, and the defender has had a moment to help. If he wants the toss at contact back, his S10 window has nothing to do for foot.

**3. The envelopment shock (`ED-MB-0115`, 2026-12-16, "Approve rulings"; `ED-MB-0067` C2, 2026-09-25: "multiply damage, which in turn helps collapse morale and checks against discipline and stuff"; built as `ED-MB-0077`): nothing asked, his ruling stands**
What the first decision would have changed: it cut the flag, and with it the only link from flank damage to morale.
What stands: the flag stays, to read the hit as the share of the army's men lost that tick, as he ruled. That form is still unbuilt: `battle_loop.run_battle` divides by Discipline times span. It fired in 0 of 1,031 contact ticks of part 2's runs, and why was not traced. It is not dead everywhere: in ten staged fields of the earlier movement note it was raised 105 times, 55 of them by a striker that had already broken, which A6 must stop as well.
How it stands beside strain without counting twice: the shock reads men lost, and moves the army's morale. Strain reads where men stand, how full the fighting cells are and how tired they are; it moves nothing, and only the stand draw reads it. They meet at one place, the draw's `shaken` term when morale is below half. A man lost and not yet replaced shows in both for the ticks his place stays empty; that overlap is small and is accepted.
Nothing is asked: his ruling stands. It is built in his form after A3, C3 and C10 have settled what counts as struck in flank, and the cause of its silence in part 2's fields is found then. In play, keeping it means that men cut down on a flank shake the whole army and not only their own unit; dropping it means a flank blow is that unit's trouble alone. Between equals so few fall that it will hardly be felt; in lopsided fights it will.

**4. The faces multiplier (`ED-MB-0018`, 2026-07-22/23: "it's extra bad, not just a divide-by-two"): for his notice, not a question**
`MULTI_SIDE_SHOCK` 0.5 is cut by C4. The row lists the 0.5 among his design values; his quoted words give no number. In the paper model, front and rear strains a unit 1.40 to 1.63 times as much as the plain divide-by-two would, at every Discipline and depth tried, so his words are carried in how soon the unit breaks. **They are no longer carried in how many die**: the extra casualties, 7 to 9 men a tick in the levy fields, go. If he meant more dead as well, the multiplier comes back in one line, on the repaired face count.

**5. The support ranks (`ED-MB-0041` J-18, closed 2026-10-06 on "adopt plan recommendations then"): for his notice**
B2 keeps the row's principle and takes its table to zero ranks. In play a deep unit lasts longer and does not hit harder. Until landing 7 the table stays as built. If he states "(B)", the stack stays.

**6. Men coming back (`A-69`, `A-78`, 2026-11-12): nothing asked**
The first decision gave a resting unit a fixed quarter of its losses during the battle. It is withdrawn; his "afterwards" stands, by the graded draw already built.

**7. The speed of an envelopment (`ED-MB-0017`, 2026-07-22): nothing asked**
A5 was silent on it. `MB_ENVELOP_SPEED_MULT` stays.

---

## 6. The order of building

Each landing is one pull request, measured with one change reversed at a time. Each check can pass with that landing alone. Nothing below waits on Jordan.

| # | what | why here | the check that must pass | the instrument |
|---|---|---|---|---|
| 0 | **B4** | paper only | the `FORK:` row resolves | in the tree |
| 1 | **Strain by hand, no game code**: C4's count read off the live fields of part 2's arrangements | the smallest step that can prove the measure wrong; can run beside 2 | strain never falls when a body is added; four bodies all round read four faces; front only never passes 1. Today's tree keeps freshness by file and not by cell, so the reading is a rough one. The order of S7 is NOT expected yet, since nothing serves by distance | the stagings of part 2 were hand-run and not kept; `movement_probe.py`, section `ring`, stages one to four sides |
| 2 | **Pull request 923**: fixes 1, 3 and 4, plus **C8**, plus **A5** in place of fix 6 | frees all movement; touches no draw | the Discipline 5 oblique march makes 25 cells or more in 36 ticks (28.6 on main with the stop removed); preset armies undecided in 3 fields of 20 or fewer (9 on main); no two cells of a unit closer than a pitch at a tick's end. One against three is run and reported, and is not a bar | overlap: `test_body_no_interpenetration.py`, in the tree. The march and the preset armies: hand-runs not in the tree, to be re-made as sections of `movement_probe.py` |
| 3 | **C2's direction only**: `close_ranks` fills by nearness to the fighting cell, not by depth along the front | a few lines; shows S5 and hollowing by itself | in the levy field struck front and rear, the men lost come out of the middle ranks, and the rear face is not emptied before the middle | part 2's hollowing run, to be re-made |
| 4 | **A4** | needs A5's pace | organised armies decide no less often than at landing 2; two holding armies end undecided and do not loop | the same preset-army run |
| 5 | **C1, A2b, A2a, A3** together | one heading, read four ways; any one alone leaves two notions of a front | a unit laid abeam is not read as flanked; sliding an attacker along a flank by quarters of a cell never changes the face; the preset envelopment still arrives; a unit staged with nothing ahead of it turns on the nearest enemy and reaches it (the true freed victor waits for A1 at landing 8) | `movement_probe.py`, sections `line` and `envelop`; the slide is a new test |
| 6 | **C3, B1, C10** together | men who turn must be able to strike, and men who strike must have turned | a held unit struck in flank or rear returns nothing at contact and full blows once its cells have turned; cells further off turn later; head-on fields do not move from C10 | `movement_probe.py`, section `arc`, and a hand-built two-unit test |
| 7 | **C2 whole, with B2** | freshness by cell needs the turning | two bodies at the ends of a front tire their cells faster than two side by side; a deep frontal unit's front does not starve; ordinary frontal losses are reported against today's (pole arms and pikes two deep are expected to deal more) | `ring`, extended |
| 8 | **C4, C5, A1, A6** together | A6 without A1, and either without strain, is what cost numbers their advantage | a flank blow on a unit held in front beats a second body in the front line; front and rear is at least as bad as front and flank on the first draw; two to one wins **70% or more of 200 fields** | `ring` and `arc`. The 200-field two-to-one run was not kept and must be re-made |
| 9 | **C6** | needs slots that move (5) and a reason to lap (8) | a wide line beats a narrow one of equal men, on `hold` or not; no fighting file is left with less than two cells where it had them | a new hand-run |
| 10 | **B3's relief** | needs `reforming` from 9 | a relieved unit ends fresher than an unrelieved one, and can be caught out while changing | a new hand-run |

**The bar of 70%** is main's 77% less a little over two standard errors of 200 fields (one is about 3 points), so sampling alone rarely trips it; 73.5% passes. If landing 8 fails it, C4, C5 and A1 may still land, and A6 is held and reported, because a victor broken by its own beaten enemy and an army that loses its advantage of numbers are both wrong and only a run can say which costs more.

**What waits on Jordan, and what it blocks.** Item 1 of section 5 (tiredness) blocks one thing only: whether equal fronts decide. Until then fields of one like unit a side will go on ending undecided, and no landing is failed for it. Item 3 (the envelopment shock) blocks nothing. The three red tests of pull request 923 are read again after landing 8. At least one of them (the fall-back point) concerns the losses at which units break.

Landings 2 to 9 will each move seeded readings and hash pins. Re-record them once a landing, saying so.

---

## 7. What remains Jordan's alone

Questions:

1. **May tiredness break a unit that has lost almost nobody?** Yes: even fights end in a rout in a clash or three, and few die before it. No: even fights stay locked until someone manoeuvres, or until the killing is made far heavier. (Section 5, item 1; recommended: yes, slowly.)
2. **How long should a battle of equals last?** It follows from the first and only matters if that is a yes. The sources allow anything from one shock to five hours. Shorter battles reward the opening deployment; longer ones reward reserves and relief. Two numbers move it (the drain and the lull's recovery).
3. **Is a unit struck in flank asked to stand at the first touch, or after six ticks?** At the touch: a flank attack is a toss of the coin. After six ticks: it is a fight the attacker usually gets the better of, and help can still arrive. (Section 5, item 2; C5 takes six ticks meanwhile.)
4. **Do trapped men fight harder?** Vegetius, Maurice, Sun Tzu and Frontinus say so and advise leaving a door open. Polybius' Cannae and most games say the ring simply kills. Caesar's surrounded cohorts did both. These rulings leave it out. Put in, an unfinished ring becomes the better trap and a sealed one costs the encircler dearly: a different game.

For his notice, each reversible by a word:

5. A unit struck on several sides no longer loses extra men for it; it tires, strains and breaks sooner instead (`ED-MB-0018`'s 0.5).
6. Ranks behind no longer add blows (`ED-MB-0041` J-18 taken to zero ranks).
7. A unit told to hold now lets its idle men close round an enemy that is already touching it.
8. "Further apart" is now read as distance in cells, along one front as well as round the unit.

Not asked, because he has ruled it: the envelopment shock stays, in the form of `ED-MB-0115` (men cut down on a flank shake the whole army, not only their own unit); section 5, item 3.

---

## 8. What could not be settled, and why

- **Nothing in this part was run in the engine.** Every figure marked CALC is the paper model's or simple arithmetic. In particular, one heavy unit against three with C8 added, and two to one with C4, C5, A1 and A6 together, remain unrun; hence the bars at landings 2 and 8.
- **Every size marked as a seed**: one man in four a tick, one cell a tick for the word, four cells for the distance, six ticks for the window, forty cells for the opening. No source gives any of them. At two, four and eight cells of distance the order of the whole-face pairs holds, but how much a far fight suffers does not stay still.
- **The corner.** The paper model agrees with the academic brief that a front attack and a flank attack meeting at a corner are as bad as a pincer on a square block once the first draw is past. If Jordan wants the pincer clearly worst there too, the lever is a smaller distance seed. The corner was not computed at any seed but four.
- **`base` in the draw.** It gives a one-cell touch on the flank or rear 32% at Discipline 5. That is less than today and still a great deal for one cell. It is the troop file's figure and was left alone.
- **The end of a very wide line** counts as a whole face. Whether four files on the two ends of a line 30 wide and 2 deep should strain 3,000 men that much is a matter for the built engine.
- **Heavy loss.** The tables of strain and odds assume nobody falls. At 6.5% of a fighting cell a tick (about the levy's rate in part 2) front and rear still leads: 1.51 against 1.31 and 1.30 on a unit 8 by 4, 1.42 against 1.35 and 1.24 on 12 by 12, 1.42 against 1.31 and 1.27 on 8 by 12. Other shapes were not tried at that rate.
- **Figures not recomputed after the critic's pass**, because the amendments do not touch their rule: the wheel and march figures (A2a, A4, A5) and the shares that get away (A1).
- **Horse and charges.** All the paper figures and most of the runs are foot on foot. Only a charge's obstacle was computed. How a charge behaves on top of strain is untested.
- **Three rules with no run or calculation behind them**: C10's effect on casualties, C6's lapping by units on `hold`, and A2b's freed victor.
- **Whether the Arrowhead earns its place.** No rule, source or run shows a wedge doing better than a line of the same men.
- **Fear of what has not yet struck.** The sources have units breaking at the approach of a flanker. Nothing here models it.
- **Two causes not traced.** Why the envelopment shock is silent in part 2's fields; and why a levy's Discipline climbs from 1 to 4 on the march (part 2, section 7), which no ruling here covers and which blunts every rule above that reads the Discipline step.
- **The runs behind the verdicts have limits of their own** (part 2 says so block by block): the fields in which a unit is struck on several sides used one matchup (levy against heavy foot), a struck unit on `hold` and 12 cells deep; none used a free defender, a unit two cells deep, or horse.
- **War games on the blows a struck unit returns.** The briefs were not written to that question, so C10's review against games is thin.
- **Sources.** One page was opened beyond the briefs (Caesar, Gallic War 5, LacusCurtius, through the fetch tool). Several standard works named in the briefs remain unread, Sabin's *Lost Battles* and Goldsworthy among them.

---

## 9. The Godot line and the cost, in one place

Jordan's instruction (relayed 2026-12-25): "we do not necessarily need to design/build in Python what is already
provided for in Godot, eg how to do a 2D map ... we need to ensure that what we build is commensurate with what
Godot can actually supply". Every ruling above carries its own GODOT LINE; this is the sum. The Godot facts are from
the engine's stable documentation as read on 2026-12-25 (the page showed version 4.8; the project's own engine
version is Jordan's to rule, `ED-GO-0002`, and nothing here asserts one).

**The rule kept in the Python oracle is always: who, when, how much.** Which way a unit and a cell face and when
they may turn; who has heard of a fight; which cell feeds which, how many men, how fresh; the strain and the draw
that reads it; who escapes a broken unit; which open place a spare cell takes; the pace, the wheel's rate, the
opening distance, the clock. The port carries these as rules and is checked against the oracle (CLAUDE.md section
6: a port never corrects its oracle).

**What Godot supplies, and is not to be rebuilt in Python:**

| need | Godot | what the oracle still owns |
|---|---|---|
| drawing some hundreds or thousands of cells, each with a position, a turn, a colour and readings | `MultiMesh`: one draw for all instances, each with its own 2D transform, colour and four custom floats | the readings themselves: facing, fullness, freshness, strain fit the four floats |
| motion between six-second ticks | physics interpolation (display smoothing between ticks) | where each cell is at each tick |
| a route's points round an obstacle or a body | `AStarGrid2D` (shortest path on a 2D grid with solid and weighted cells) | what a block does along the points: face its path, wheel at its price, stop at its spacing |
| men walking up from behind, a unit turning, the routed running | animation | how many moved, which cell turned, who got away |
| playing the approach faster | the client's clock | which bouts count toward the battle's length (A4) |

**What Godot offers that the rules must NOT lean on:**

- **Avoidance** (the navigation agent's "safe velocity") is a suggestion: the documentation promises no freedom from overlap and does not state that it is deterministic. The no-overlap rule (`ED-MB-0059`, `ED-MB-0079`) and C8's repair stay oracle rules.
- **Dice.** `RandomNumberGenerator` is reproducible for a seed, and the documentation calls its algorithm an implementation detail. A port's draws are checked against the oracle's by result, never assumed to be the same stream.

**Cost.** Today's oracle, timed on this container on `main` (three seeds a field, wall clock, one process):

| field | cells (men / 50) | ticks | seconds a field | milliseconds a tick |
|---|---|---|---|---|
| 2,000 against 1,500, one body a side | about 70 | 20 to 43 | 0.2 to 0.6 | 9 to 15 |
| the preset army of four units, 2,000 against 1,500 | about 70 | 77 to 108 | 0.7 to 1.0 | 9 |
| 6,000 against 6,000 | about 240 | 17 to 36 | 0.9 to 2.4 | 53 to 67 |

So a tick costs more than in proportion to the cells (3.4 times the cells, about six times the time): the pair
tests dominate. Against that, by ruling: C8, B2, C4 and A1 each remove work (pair tests inside a unit; the walk of
every cell behind a fighting pair; one multiplier; a broken body that goes on being tested). C1, A2a, A2b, A3 and A5
are one number a unit a tick, and a unit out of contact takes one look ahead. C2 and C3 are one visit a cell a tick,
after each cell has been matched to its nearest fighting cell (cells times fighting cells of one unit; about 400
visits for an 8 by 4 struck on two sides), and one distance a fighting cell. C10 is one heading a contact cell in
place of one a unit. C5 adds no draw: the one draw moves from the tick of contact to the sixth tick after it, and
keeps two numbers a unit meanwhile. C6 is the one real addition: spare cells against enemy cells within reach, each
tick a unit is in contact. A4 lengthens foot-only fields by one or two approach bouts in which nothing is in
contact (the cheap ticks). None of this was timed, since none is built; the figures above are the baseline a build
is measured against. B4's note stands: past a few hundred cells, test nearby cells through a spatial index.

---

## 10. The adversarial critic's pass

One critic, Opus at the highest effort set for reviewers in this session, read-only, ran nothing; it read the four parts, the briefs, the ledger rows and the code named in part 1, and was asked to build the strongest case for the report and for what the report rejects, then attack both. Its verdict: "The audit (P1 to P3) is sound on mechanism, but its headline is too harsh on S9, S2 and S5, one of its five 'what decides a fight' findings is contradicted by its own table, and it misses Jordan's ruling on the stand draw (A-61). The decisions (P4) form a coherent design whose turning and supply rules hold. Its strain formula does not carry S6 or S7, only ties S8, and three to five decisions overturn rulings that were not open". Each place it cited was opened before anything was changed. The review ran one round: the changes below were not reviewed again.

**Upheld against the audit (parts 1 to 3), and corrected there:**

| finding | what was done |
|---|---|
| S9 was judged "partly"; by the test part 2 itself set (a limited angle a tick, slower at lower Discipline) it holds for a struck cell that can see its attacker | verdict changed to "holds", with the three things beside it kept in view; the headline now reads one holds, eight in part, two absent |
| S5 "does the opposite" claimed more than any run shows | changed to "absent; for front and rear the rear face is robbed to feed the front" |
| S2 "partly" was too harsh for a frontal fight | kept as "partly", now saying that it holds in a frontal fight and fails for a flank or rear contact |
| "Every break in every field counted came from a flank or rear roll" is contradicted by part 2's own table (levy struck in front by heavy foot broke in 20 fields of 20, by casualties) | corrected: every stand DRAW was on a flank or rear contact, and like against like never decides in front |
| S4's "no front or flank cell is ever short" holds for the 12-deep unit only | said so; the one-deep figure added |
| S7's row printed only the figures with the multipliers off; S8's limits were not in the table | the shipped figures and the limits of the staging added |
| frontage, which the request names twice, had no finding of its own | part 1, section 2, finding 6; ruling C10 here |
| part 3's record omitted A-61, `ED-MB-0031`, `ED-MB-0115`, A-69 and A-78 | added to part 3, A1 |

**Upheld against the decisions, and amended here:**

| finding | what was done |
|---|---|
| strain, as a mean over the fighting cells, ignored how much of a face is struck, and fell when fresh attackers joined | C4: the lack of every struck cell is added and divided by all the cells of the face |
| S6 not carried (more contact cost nothing on one face) | C4, shown in its (d) |
| S7 read as "further round the unit", not distance | C2: supply falls with distance in cells from the fight the command attends; the three angle steps go |
| C2's "none to its opposite" barred half of a pincered unit from rotating, and was a term for opposition where none was claimed | withdrawn with the angle steps |
| S8 only tied | recomputed and stated arrangement by arrangement in C4, with where it only ties (the corner) |
| S10 gained a flanker almost nothing against an idle unit; C5 removed a site that is Jordan's (A-61) | C5: the site stays, the draw waits six ticks and reads strain at its height |
| C7's draw on tiredness breaks units far below his band with no shock | withdrawn; the question is his (section 5, item 1) |
| C4 cut the envelopment shock he ruled nine days earlier (`ED-MB-0115`) | not cut; held (section 5, item 3) |
| B2 overruled a closed row without saying so | says so; on the notice list |
| B3's fixed quarter recovered in battle runs against A-69 and A-78 | withdrawn |
| A5 was silent on the envelopment's speed (`ED-MB-0017`) | it stays, and A5 says so |
| C6's exemption for units on `hold` was the reviewer's own | withdrawn; a held unit closes round an enemy already touching it |
| a struck unit's blows are counted across the unit's facing, so under C1 a flanker would never be struck back | C10 |
| a freed victor had no rule for where it goes | A2b |
| "the charge's own draw is untouched" was false | C5 says what a charge reads; it is no easier to withstand than today |
| emptied cells and shot had no place in strain; two ladders for tiredness | C4, one sentence each, and its paragraph on the two ladders |
| hollowing shown only at losses some 200 times those of equal heavy foot | C2 says where hollowing of men would be seen (lopsided fights, long fights, shot) and that between equals only a hollowing of freshness shows |
| word spreading at one rate whatever the Discipline | C3: at the Discipline step already in use |
| landing 1's gate needed results that landing 4 delivered; the 77% bar had no tolerance and no instrument in the tree | section 6 re-cut; the bar is 70% of 200 fields and each row names its instrument |
| "do not merge #923 as it stands" was stated harder than one staged field supports | C9 lists the three grounds and says which is weak |
| citations used beyond their grade (C7 on victors' losses and on deaths after breaking; Sabin's cause given as crowding alone; A1's "his Cannae premise") | corrected in C7, C4, C5 and A1; the academic brief's inference against S8 for a deep body is now set beside it in C4 |

**Not taken as the critic put it.** It proposed asking Jordan whether distance along one front counts for S7. That is not asked: S7 is his own statement and says distance, so C2 carries it and the change is on his notice list (section 7, item 8). It proposed runs with a free defender, a two-deep unit and horse; none was made, because the review runs one round and new runs would be a second; the gap is stated in part 1 and in section 8.

**Attacks that failed, by the critic's own account:** strain does not run away at the extremes; the rear draw does not miss on a knife edge; a reserve held behind does not make a line unbreakable; C8 does not let cells overlap; C1, A3 and A2a conflict with no ruling on record. It found A5's pace, A4, A1, A2b and C6 to be open and within the delegation, and C1, C3 and B1 to carry statements 1, 3 and 9 as he would recognise them.
