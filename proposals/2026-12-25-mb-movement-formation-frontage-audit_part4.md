# Movement, formation and frontage in mass battles: the open rulings, decided

## Status: PROPOSED (2026-12-26, lane MB). Part 4 of 4. RULED BY DELEGATION, NOT BUILT: each decision below was made on Jordan's behalf by an Opus reviewer under his instruction of 2026-12-25 and is his to reverse. Nothing here is built in game code, and merging the pull request that carries this file ratifies none of it as built behaviour. THIS COMMIT is the decisions as made; the adversarial critic's pass and what it changed follow in the next.

## 0. What this part is

Jordan's instruction, verbatim (part 1, section 0): "For open rulings, have Opus carefully review against academic
research, war games, historical military battles, and logical analyses of cells and units", and "Opus to decide on my
behalf based upon what makes sense". Twenty rulings were open: the six that pull request #923 held, four on the
record elsewhere, and ten that this audit's runs raised against his eleven statements. They were decided as one
design. His eleven statements and his clarification ("strained and hollowed out", never split) were not open: the
reviewer was bound to carry them, to say plainly where the evidence disagrees with one, and not to soften either.

Each ruling gives the decision, what it carries, the four reviews he asked for, where the evidence disagrees with a
statement of his, what changes in play, the cost, which side of the Godot line it is on, and what would reverse it.

**How to read the citations.** `[A n]` = source n of `research/historical/mass_battle_support_rotation_and_contact_grounding.md`; `[W n]` = source n of `research/historical/mass_battle_wargame_support_and_facing_grounding.md`; `[DD]` = the drill and doctrine brief, `[CAN]` the Cannae brief, `[CR]` casualties and results, `[MBh]` movement and behaviour, `[SEQ]` manoeuvre sequences, `[WR]` war-game rules, `[WM]` war-game models. Grades are the briefs' own: FULL, EXCERPT, ABSTRACT, SECONDARY, TOOL (read through a summarising tool). `facing`, `support`, `shape` = the three readers' runs, which are part 2 of this report (S1, S3, S9, S10; S2, S4 to S8 and hollowing; shapes, S11 and the armies). `part 3` in a citation = `proposals/2026-12-25-mb-movement-and-routes_part3.md`, the earlier movement note.

**What the numbers marked CALC are.** I worked the rules below through on paper-model units (a grid of 50-man cells, contacts held fixed, the engine's own dice for the draw) in a hand-run script (not kept in the tree). It is not the engine: no movement, no enemy losses, no lapping, no give-ground effect. It shows what follows from the rules, and it is what the build must reproduce or explain. Its settings: 12 points of freshness lost a tick by a fighting cell (today's `MB_STAMINA_DRAIN`), 30 recovered at a lull (today's `lull_recover`), one man in four changing place a tick (a seed; see C2).

---

## 1. The design in one page

Four rules carry S1 to S10. Three replace something that exists.

1. **One command facing** (C1, A2b). A unit has one heading. Its cells look that way unless they are fighting or have been told of a fight.
2. **Word spreads and men turn** (C3, B1). A struck cell starts turning the tick after it is struck. The word then passes one cell further each tick. A cell that hears turns toward the fighting cell nearest it, at today's Discipline-limited rate.
3. **Men go forward the way they face** (C2, B2). Each supporting cell feeds the next cell on the way to the fight it serves. It replaces the fallen first, then changes places with the tired. Replacing the fallen needs no order. Relieving the tired does, so it runs at full rate along the command facing, half rate to its side, and not at all to its opposite.
4. **Strain decides** (C4, C5, C7). Strain is what the fighting cells lack: how exposed they are, less how full and fresh they are, averaged over each face that is fought on and added up over the faces. It is the obstacle of the existing stand draw.

What falls out, with no term for any of it (CALC, Discipline 5, eight files of attackers in all, on a unit 12 wide and 12 deep):

| arrangement | mean strain, first bout | broken by the end of bout 1 / 2 / 3 |
|---|---|---|
| eight on the front | 0.38 | 23 / 42 / 56% |
| four front, four on a flank | 0.88 | 52 / 78 / 90% |
| four on each flank | 1.26 | 56 / 82 / 92% |
| four front, four rear | 1.35 | 56 / 82 / 92% |
| two on each side | 2.04 | 77 / 96 / 99% |

And the hollowing. Men left per cell by rank, front to rear, a unit 8 wide and 12 deep after 18 ticks of heavy loss (CALC):

| struck | ranks 1 to 12 |
|---|---|
| in front | 50 50 50 50 50 50 50 50 50 50 28 0 |
| front and rear | 50 50 50 50 28 **0 0** 14 50 50 50 50 |

The fighting faces stay full and the middle empties. That is Jordan's "increasingly strained and hollowed out", and nothing splits: it is one body with one pool.

---
## 2. The core: what the eleven statements need (group C)

### C1. What is the unit's command facing, who sets it, and what do the cells do with it?
DECISION (ruled by delegation, 2026-12-26): The command facing is one heading a unit holds in `hierarchy/units.py::Unit._node_facing`. It starts as the deployed front, never as the first bearing to an enemy (the whole-turn first look in `_node_advance` is cut). It is changed by three things only: the march (A2b), an order (`facing` joins `_ORDER_SAFE_FIELDS`, given beforehand, at a window or at a lull), and a fight that is not on its front while nothing is on its front, in which case it comes about to the face with most fighting cells. It does not move while an enemy is on its front, unless ordered. Every cell looks along it unless C3 gives the cell something else to face.
IT CARRIES: S1 whole; `ED-MB-0040` and `ED-MB-0067` C1 (facing is per cell). What the block does with it is A2b.
REVIEWED AGAINST
  (a) academic research: for: parts of a body did face apart from the whole, by command (Caesar's alternate cohorts at Ruspina, two legions at the Sambre) or on their own (Cannae, "singly or in companies") [A 6, 10, 11, EXCERPT]. Against: locked pike could not face round singly [A 7, EXCERPT; DD].
  (b) war games: no system read keeps a command facing apart from its parts' facings [W §2 S1]. Field of Glory tabletop is nearest: struck bases turn and the unit then faces two ways [W 17, SECONDARY]. SPQR, FoG II, Kings of War and Hail Caesar face the whole unit [W 2, 4, 9, 12].
  (c) historical battles: Ruspina and the Sambre for a facing the commander sets against two threats. Cynoscephalae against it: the front was busy, and the unit's facing could not be changed.
  (d) cells and units: 8 wide and 4 deep, struck in front and on the left: the command stays front, the left file looks left, and relief to the left runs at half rate. Struck on the left alone: the command comes left in two ticks and the penalty ends. One cell deep, or four cells: same rule, since it reads no depth. Surrounded: the front is engaged, so the command never leaves it. A unit of 60: same.
WHERE THE EVIDENCE DISAGREES: it does not contradict S1. It is silent on a separate command facing, except in the drilled two-front cases.
WHAT CHANGES IN PLAY: a unit has a front the player can see and set, and it keeps it when an enemy appears elsewhere. Today a unit has no front of its own: it stares at the centre of its target.
COST: replaces the bearing-to-target write and the first look. Per tick: one angle a unit. Moves every seeded field in which a target is off the front.
GODOT LINE: oracle rule. Godot draws the turn.
CONFIDENCE: high. Reversed if a run shows units left facing away from an enemy that no rule turns them to.

### C3. Which cells turn, toward what, how fast, after what delay, and does it spread?
DECISION (ruled by delegation, 2026-12-26): All of them, in a wave. A fighting cell turns to its own aggressors (their average if it is struck from two sides, as `ED-MB-0081` has it). Every other cell serves the fighting cell nearest it, and turns toward that cell. A struck cell begins on the tick after it is struck; a cell hears of a fight one tick after a cell beside it has heard, and begins the tick after that. All turn at today's rate (`_slew_facing`: 60, 42 or 24 degrees a tick by Discipline). Units on `hold` turn too: holding is not marching. Cells turn; they do not leave their places (C6 owns that). Owner: `turn_to_face_aggressors`, widened to the whole unit; the turn toward the target's centre in `_commit_cell_position` is cut for engaged units, and with it the double turn. The two-tick forgiveness in `_octagon_cell_mods` (`FACING_REACTION_TICKS`) is cut: a cell stops being exposed when it has turned, and not before.
IT CARRIES: S3, S9, S10; `ED-MB-0018` ("at least a couple ticks"); `ED-MB-0081`.
REVIEWED AGAINST
  (a) academic research: S9 is strongly supported for formed bodies: drill takes a sequence and time [A 17 EXCERPT, 26 SECONDARY]. A window for the flanker is supported (Pharsalus, Cynoscephalae, Vegetius on disorder exploited at once) [A 18, 19, 26]. No source describes a ripple of turning; du Picq describes fear rippling rearward [A 19].
  (b) war games: nobody propagates a turn. A one-step window is common: Warmaster ("inability to turn enough troops quickly enough"), FoG II, Kings of War [W 4, 8, 9]. DBM turns only what is struck [W 1].
  (c) historical battles: the Sambre and Ruspina show steady troops given time to turn. Cynoscephalae shows troops who were not.
  (d) cells and units: 8 by 4, Discipline 5, struck in the rear. Struck cells stand 180, 180, 120, 60, 0 degrees off over the first five ticks; the fourth cell from the contact hears three ticks after it. At Discipline 2 the struck cells need nine ticks. In a 12-deep block the word needs eleven ticks, a little over a minute, to cross 72 metres. Extremes: one cell deep, struck front and rear: the cell's average is itself, so it holds its facing and one side stays exposed for good. Four cells: the word arrives at once, so the whole cost is the turn. CALC with the ripple taken out: the pincer's strain at tick 4 falls from 1.45 to 0.89.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: on S3, plainly. Men not in contact mostly held their places and their facing, and the authorities warn against moving ordered troops once engaged [A 18, 19]; no game read turns the whole unit cell by cell [W §2 S3]. The ruling keeps his intent and meets the warning halfway: every cell turns, no cell leaves its place for it, and turning takes a wave of time in which the men feed nobody.
WHAT CHANGES IN PLAY: hit a unit from behind and you see the disturbance travel through it, ragged troops far slower than drilled ones. Follow up in that minute or lose the chance.
COST: one integer a cell (the tick it heard). Per tick: each cell against its unit's fighting cells, about 32 x 12 visits for an 8 by 4 struck on two sides. Cuts the forgiveness clock and one of two turning rules. Moves every field with a flank or rear contact.
GODOT LINE: oracle rule. Godot smooths the drawn angle between ticks.
CONFIDENCE: high on the struck cells and the delay; medium on one cell a tick (a seed). Reversed if the wave changes no result when it is switched to instant in the built engine.

### C2. Replenishment: from where, how fast, at what cost, and for whom?
DECISION (ruled by delegation, 2026-12-26): From the cell behind, hand to hand. Each supporting cell passes men to the next cell on the way to the fighting cell it serves (C3), and only when it faces that way (within 45 degrees). In a tick it may pass at most one man in four of a full cell, scaled by the Discipline step (1.0, 0.7, 0.4). It first makes up the fallen, in whatever direction it faces and at that full allowance. What is left of the allowance changes places with tired men, bringing the fresh forward, and is scaled by the command facing: full along it, half to its side, none to its opposite (2 less the octagon multiplier, so no new number). Freshness becomes a property of the cell. Owner: `Unit.close_ranks`, rewritten. It replaces the pour from the last rank, and also the depth division in `percell.update_stamina`, which was the same rotation counted a second way.
IT CARRIES: S2, S4, S5 and S7's mechanism; his "troop rotation"; `ED-MB-0028` part 1, `ED-1017`, `ED-MB-0042` (stamina is the cell's).
REVIEWED AGAINST
  (a) academic research: replacement of a man who falls is attested in places [A 12, 17, EXCERPT] and asserted by du Picq [A 19]. Relief of whole lines is well attested [A 1, 2, 8, 10]. Rotation of fit ranks inside a unit is not: Sabin finds "no clear ancient evidence ... and plenty of arguments against it" [A 1, EXCERPT, peer-reviewed]; Devereaux agrees [A 3].
  (b) war games: Warhammer removes the casualty from the back rank as men "step forward"; Impetus takes losses off the rear unit [W 6, 14]. DBM, SPQR, Warmaster and FoG II transfer nothing [W 1, 2, 4, 8].
  (c) historical battles: the Mutina marsh fight for replacing the fallen; Ilerda and Pharsalus for fresh against tired, but by cohorts.
  (d) cells and units: one front cell of an 8 by 4 loses 12 points of freshness a tick and gets back up to a quarter of the gap. It stands at 0.67 after six ticks and 0.23 after eighteen. One cell deep: nobody behind, spent by tick 9. Heavy loss, struck front and rear: the table at the head of this file; the middle empties. A long line struck on its two-cell end is fed from 29 files, so its end does not run dry. Four cells: one feeder each.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: on "continually healed". The record supports replacing the fallen, and relief in a lull; it does not support a steady exchange of fit men. The ruling keeps his statement and uses the evidence to split it: a man steps into the gap before him unbidden, while relief of the tired is a commanded thing and works well only where the unit is commanded to face.
WHAT CHANGES IN PLAY: men visibly move up from behind the fight. A unit struck on two sides goes thin in the middle, and a player can see it before it breaks.
COST: replaces two rules with one. Per tick: one visit a cell after C3's assignment; no sort of the whole unit. Moves every field with melee. The column ledger's stamina readers (`column_stamina_share`, `rounds_d`) move to the cell.
GODOT LINE: oracle rule. The number of men drawn in a cell is Godot's.
CONFIDENCE: high on source and direction; low on one man in four. CALC: at one in seven, one in four and one in two the order of the arrangements holds. Reversed if the built engine shows the front of a deep unit starving in an ordinary frontal fight.

### C4. How do strain and hollowing under several contacts arise, is separation measured, and what makes a pincer worst?
DECISION (ruled by delegation, 2026-12-26): Out of C2 and C3, with no counted term. A unit's **strain** is read, not stored: for each fighting cell, its exposure (1, 1.5 or 2, from its own facing) less its fullness times its freshness; averaged over the cells fighting on each face; added over the faces. Separation is the angle between the directions the unit is fighting in, and it bites through the one command facing: a unit can look at one fight and not at its opposite. The crowding multiplier (`MULTI_SIDE_SHOCK`) and the envelopment-shock flag (`MB_ENVELOP_SHOCK`, which fired in 0 of 1,031 ticks) are cut. `_compute_atom_sides` stays as the one reader of the faces.
IT CARRIES: S4, S5, S6, S7, S8, his clarification, and `ED-MB-0018`'s "extra bad, not just a divide-by-two": two opposite fights halve the depth behind each, deny one its relief, and add their shortfalls.
REVIEWED AGAINST
  (a) academic research: front, flanks and rear together were the worst case (Cannae, Adrianople, Roosebeke) [A 6, 9, 13 FULL, 24]. Fighting two ways halved the depth [A 26]. No source read compares opposite with adjacent attacks, or measures separation [A §2 S7]. Sabin's cause is crowding: no room to step back [A 1]; that is carried in C5.
  (b) war games: seven systems make being shut in worse than any contact [W §2]. Lost Battles alone penalises opposed pairs [WR]. Warhammer gives nothing for the second of two opposite flanks [W 6]. Most cap by face, not by attacker [W 1, 2, 4, 6], and so does this.
  (c) historical battles: Cannae for. Against a mechanical collapse: Ruspina and the Sambre held two fronts; at Trasimene men fought about three hours; Caesar's ring under Sabinus and Cotta held from dawn to the eighth hour (Gallic War 5.35, read by me through the fetch tool, TOOL grade), though forming it "diminished the hope of our own troops" (5.33).
  (d) cells and units: 8 wide, 4 deep, Discipline 5, whole faces struck, mean strain over the first bout: front 0.45, flank 0.59, rear 0.89, front and flank 1.30, both flanks 1.44, front and rear 1.60, front and both flanks 2.15, all round 3.33. One cell deep, front and rear: 2.71, broken in the first bout 98% of the time. Four cells, all round: 3.58. Sixty cells (12 by 5), all round: 3.22, so size helps a little. **Two bodies side by side on one front, or at its two ends, strain it no more than one body as wide.**
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: S7 and S8 are unsupported either way as such; S4 to S6 are supported as a tendency. The ruling carries all five. I read "further apart" as further round the unit. That is the only reading on which his "consequently" in S8 follows, because in a line the two ends of the front are further apart in metres than front and rear are. **Two limits, stated plainly.** Two opposite faces are the worst two contacts by strain in all nine unit shapes I tried, but by breaking the lead depends on depth. Whole faces struck, one bout: a unit two cells deep (the shipped default) breaks 82% of the time front-and-rear against 65% front-and-flank; one four or more deep breaks about equally often (64 against 62%). With four files on each side of an 8 by 4 both are 59%, though mean strain is 1.45 against 1.13. And on one face, more points or wider-spaced points cost nothing extra.
WHAT CHANGES IN PLAY: a second attacker matters by where it strikes. The player's best move becomes the far side of an enemy already held in front, and the enemy's answer is to turn, give ground or bring help.
COST: cuts one multiplier, one flag, its Discipline check and its morale hit. Per tick: a sum over fighting cells. Losses to a unit struck on several sides fall (crowding was 7 to 9 men a tick in the levy runs).
GODOT LINE: oracle rule; strain is what Godot should show (one of `MultiMesh`'s four custom floats).
CONFIDENCE: medium-high. Reversed if, in the built engine, front-and-rear by equal numbers is not at least as bad as front-and-flank on mean strain across unit shapes. CALC control: with the command rule removed the gap narrows (0.74, 0.86 and 1.00 for front-and-flank, both flanks, front-and-rear, against 0.88, 1.26 and 1.35).

### C5. The one roll at first contact: stay, change or go?
DECISION (ruled by delegation, 2026-12-26): The roll at first flank or rear contact goes. The draw itself stays (`orchestration.stand_draw`), is made at two other moments, and reads strain. A unit draws (i) when its strain first reaches a new whole number in a bout, and (ii) at a bout's end if its strain is half or more. The obstacle is the strain at that moment plus the terms that are not about arc (`shaken`, `reserve_behind`, `reforming`). `struck_flank` and `struck_rear` are cut; `base` stays for the charge, the fall of a commander and the feint, and a charge adds the strain to its own terms. At most one draw a unit a tick. The three results stay: stands, gives ground, breaks. **A unit that must give ground and has no room behind it breaks instead** (`_yield_pocketed`, measured from the outline).
IT CARRIES: S10 (the window now has time to matter), `ED-MB-0067` C2 and C3 (Discipline kept, pressure folded into it), `ED-MB-0005`. The charge's own draw is untouched.
REVIEWED AGAINST
  (a) academic research: for a sudden break: many clashes were decided at or before the first shock, and rear attack brought collapse [CR D5 read directly; A 19]. Against letting it decide everything: battles more usually ran an hour or more [CR A11, C2]. Defeat is a collapse of will from shock and "the sheer accumulation of casualties and fatigue" [CR D1], which is strain. No room to step back is Sabin's reason flank attacks kill [A 1].
  (b) war games: FoG II drops cohesion for a flank charge only if the target is already fighting [WR, W 4]; Kriegsspiel needs surprise [WR]. DBM destroys a recoiler with no room; DBA 3.0 merely stops it [WR]. SPQR all but routs at once [WR]. Lost Battles thinks large flank bonuses exaggerated [WR, SECONDARY].
  (c) historical battles: Pharsalus and Cynoscephalae for quick collapse, both of troops already committed in front. Sambre, Ruspina and Trasimene against.
  (d) cells and units: chance of breaking at contact, Discipline 5, fresh, whole face struck. Rear: 71% by the dice at today's obstacle of 3; 29% at a strain of 1. Flank: 50% today; no draw, if it is idle and fresh. If it has been fighting in front for ten ticks or so, the flank blow takes strain past 1 and it draws at once. An 8 by 4 struck in front and on one flank breaks in 62% of first bouts and 87% by the second. All round: it draws at 2 on contact and 98% are gone in a bout. Discipline 2 struck in the rear: 81% in a bout, against 47% at Discipline 5.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: it does not; the current code does. One caution: sources put much of the harm in fear, which need not wait for a man to turn. The whole-step draw on a rear contact keeps a sudden break possible.
WHAT CHANGES IN PLAY: a flank attack starts something instead of ending it. The player sees a unit in trouble, has a minute or two to help or exploit, and learns that a flank blow wants a unit already pinned.
COST: cuts two obstacle terms and the once-a-bout latch. No new draw key beyond the reason. Moves every field with a flank or rear contact: this is the largest change to outcomes in this file.
GODOT LINE: oracle rule.
CONFIDENCE: high that the roll at contact must stop deciding; medium on the two moments. Reversed if, built, a flank attack on a unit held in front does not beat a second body put in the front line.

### C7. Should a frontal fight be decided by the wearing down of depth?
DECISION (ruled by delegation, 2026-12-26): Yes, by the wearing down of what depth supplies, which is fresh men first and numbers second. No rule is added. C2's exchange spends the unit's freshness, C4 reads the shortfall, and C5's draw at the bout's end asks both sides whether they stand. The rate of killing between equals is not raised.
IT CARRIES: S2; `ED-1017`; `ED-MB-0041`'s "depth's value lives in the relief terms and the refill".
REVIEWED AGAINST
  (a) academic research: victors lost about 5%, hoplite losers about 14% on average, most of it after breaking [CR A1, A5, A8, read directly]. So a front fight that kills half a percent and never ends is wrong in its ending, not its killing. Fatigue and fresh men decided [CR D3].
  (b) war games: every design read ends a unit well short of destruction [WM, reading 1]. FoG II gives extra ranks resilience only [W 4]. Lost Battles spends freshness [WM L6].
  (c) historical battles: against depth as a winner by itself: Cannae, and Pharsalus, where ten deep lost to shallower lines [CR D3]. For it: Leuctra, fifty deep against twelve [A 16].
  (d) cells and units: front fight, Discipline 4, chance a unit has broken by the end of bouts 1, 2 and 3: one cell deep 58, 83, 93%; two deep 35, 58, 73%; four deep 33, 56, 71%; eight deep the same as four. With heavy losses depth keeps paying: at 3.6% of a fighting cell lost a tick (Discipline 5), by bout 6 a two-deep unit has broken 98% of the time, four deep 93%, eight deep 84%. Between two equal four-deep units, one has broken by the end of the first bout 56% of the time and by the second 81%.
WHERE THE EVIDENCE DISAGREES: with today's engine, not with a statement of his.
WHAT CHANGES IN PLAY: two lines that lock will settle it, usually within two or three clashes. Fresh troops behind the line are worth holding. A line one cell deep is a gamble.
COST: none of its own. It should end the undecided fields (0 of 60 frontal fields decide today).
GODOT LINE: oracle rule.
CONFIDENCE: high on the principle; medium on the pace, which on these seeds is on the quick side of "an hour or more" (a bout is told as half an hour). The levers are the drain and the lull's recovery. Reversed if frontal fields still end undecided.

### C6. Shall cells move to engage, by what rule, keeping what depth; and shall the shapes exist?
DECISION (ruled by delegation, 2026-12-26): Yes. Once word of a fight has reached it, a cell that touches no enemy is **spare** if it has no enemy ahead of it, or if two cells of its file (the fighting cell and one behind it) already stand between it and the enemy. Spare cells move in twos, a lead and its follower, to the nearest open place that touches both an enemy cell and their own unit, at the unit's pace. They never pass through a friend. A place taken becomes the cell's slot. So overlapping files come round the end, a wedge's shoulders come up, and a column opens out, by one rule. The depth kept is two cells, about fourteen men. A unit on `hold` does not do it. Owner: `Unit._node_advance` (the pull to slot).
**Shapes.** Line and Column are one rectangle; what tells them apart is width and depth, which the season's `order_unit` act shall carry. Arrowhead and GappedLine stay, as his adjudication `ED-909` has them, and shall be laid on the game's path: `geometry.footprint_for` stops ignoring the shape. `reform` does what it says, out of contact only: it assigns the new slots and the men walk to them, so it takes as long as the farthest man's walk, and the draw's `reforming` term applies meanwhile.
IT CARRIES: S11; `ED-909`; `ED-1088` (nothing here is a named manoeuvre); CLAUDE.md §0.2 (nothing ships inert).
REVIEWED AGAINST
  (a) academic research: lines deformed, and wings wheeled in on an overlapped end [A 14 FULL, 15]. Men pressing up to the fight could wreck it: Agincourt's rear ranks and Dupplin Moor [A 1, 23]. Reform only in a pause (Zama) [MBh X4].
  (b) war games: Warmaster wraps spare stands round and laps; SPQR trades depth for front, but not beside an enemy; Hail Caesar moves supports with the fighters [W 2, 8, 12]. FoG II and Kings of War keep the block rigid [W 4, 9]. None states a minimum depth. Kriegsspiel times a change of shape by the last man's walk [WR].
  (c) historical battles: Mantinea and Leuctra for overlap and depth. Dupplin, Agincourt and Roosebeke for what crowding does. The rule only fills open places, and bodies cannot overlap, so it cannot make a crush.
  (d) cells and units: 16 by 4 on a held 8 by 4. Four files overlap each side. Today 2 of 32 overlapping cells ever touch the enemy. By this rule the overlap on each side is eight spare pairs, and up to four leads find a place on the held unit's four-cell flank; fighting cells go from 8 toward 16 in about six to eight ticks (my estimate from the distances, not a run), and the narrow unit's strain goes from the front row of C4 to the front-and-both-flanks row. A 4 by 12 column keeps 4 by 2 where it fights and has 40 spare cells to open with. One cell deep: only files with no enemy ahead are spare. Four cells: a 2 by 2 spares nothing. Two equal lines: nothing moves.
WHERE THE EVIDENCE DISAGREES WITH JORDAN'S STATEMENT: partly. Units and reserves closing in is well attested; individuals spreading to widen a fight is rare, and no rule read widens a wedge. His caveat, "roughly keep enough depth", is what makes it safe, and it is the condition in the rule.
WHAT CHANGES IN PLAY: a wider line wraps a narrower one unless told to hold, and pays with a thinner body. An arrowhead is a way of starting a fight.
COST: per tick, spare cells against enemy cells within reach. The heaviest and riskiest item here. Makes `reform`, the shape field and the `reforming` term live. Moves every field with an overlap.
GODOT LINE: which place a cell takes is an oracle rule; walking there and drawing it is Godot's. Path search across the field may use `AStarGrid2D` in the port; the oracle needs only a straight step to an open neighbour.
CONFIDENCE: medium. Low that the Arrowhead will earn its place: if a wedge does no better than a line of the same men in any staged match after this, retire it and ask him about `ED-909`.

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
DECISION (ruled by delegation, 2026-12-26): Change it, then merge. It keeps fixes 1, 3 and 4. Fix 6 gives way to A5, which removes the same factor entirely. It gains C8, and A1 with A6. It is not merged as it stands. If, with those in, 2,000 men no longer beat 1,000 about as often as on main (77%), it waits and merges together with C2 to C5.
IT CARRIES: `ED-1096`, `ED-MB-0102`, `ED-MB-0011`.
REVIEWED AGAINST
  (a), (c) research and battles: nothing bears on a merge. The fixes themselves agree with the drill sources (a pace that does not depend on direction).
  (b) war games: the same.
  (d) cells and units, from the runs. For it: false flank draws between level lines go from 51 to 0; the preset envelopment works; the five-unit army decides in 41 ticks, not 94.5. Against it as it stands: one heavy unit of 2,000 against three of 500 goes from 15 wins to 2, because the unit it broke stands beside it and breaks it; undecided preset fields stay at 10 of 20; the jam is worse at the higher pace (20.2 cells made becomes 11.0). C8 and A1 answer both.
WHAT CHANGES IN PLAY: nothing in the shipped season's fields of one unit a side, apart from pace. That is also why waiting is cheap.
COST: a second pass over the tests it re-staged. Its three tests left red should be read again after C5, not weakened.
GODOT LINE: not applicable.
CONFIDENCE: high on not merging as is; medium on the bar of 77%. Reversed if C8 and A1 on that branch fail to restore the one-against-three field.

---
## 3. The questions held in pull request 923 (group A)

### A1. What becomes of a unit that breaks, with and without a way out, and of a beaten side with none?
DECISION (ruled by delegation, 2026-12-26): It is settled on the tick it breaks. Take each of the unit's four faces and count the share of that face's cells with no standing enemy cell within three cells (`YIELD_POCKET_REACH`) straight outward. **The most open face gives the share of the men who get away.** They leave the field at once, chased as now by mounted troops and units told to pursue. The rest stay and are cut down or taken by every enemy unit touching them, foot included, through the existing chase and capture draws. The edge of the field is open; its own side's bodies do not close a face. The broken unit is then out of the fight: no body, no orders, no target, no contact, and no weight in its army's mean morale. It still counts as broken in the army's broken share (`_broken_share`, 0.6). When a whole side routs, each of its units is asked the same question before the rally draw. Owner: the rout check in `battle_loop.run_battle`, with `orchestration.rout_exits`.
IT CARRIES: his Cannae premise (a closed ring destroys). Together with A6.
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
DECISION (ruled by delegation, 2026-12-26): Its commanded front, which on the march is the way it is marching. Out of contact, a unit faces along its path (its route's leg, its manoeuvre goal, or straight ahead in its own column) and covers ground only as far as it faces it: pace times the cosine of the angle between, not below zero. In contact, C1 holds. It never faces a target's centre as such. Units giving ground, kiting or retreating are exempt and keep facing the enemy. Jordan deferred his path ruling until envelopment and routes were confirmed to work. I lift that condition, because the runs show this is part of why they do not.
IT CARRIES: his ruling of 2026-07-02 ("The unit's face their movement path, but their field of vision is turned towards their target"), S1. The men still see and pick targets off the path.
REVIEWED AGAINST
  (a) academic research: bodies marched the way they faced, and changed direction by wheel, facing or column [DD §4.1]; an oblique march gained only about 25 degrees.
  (b) war games: DBM groups go straight or wheel, never sideways; SPQR moves only into its front hexes [WR].
  (c) historical battles: Mantinea, where lines drifted because each man edged to his right [A 14], shows how strong the forward habit was.
  (d) cells and units: an 8 by 4 with a waypoint a quarter-turn off wheels for six ticks, gaining ground only in the later ones, then marches. Two level lines never swing, since each marches down its own column: this is what kept fix 2 from working (it faced the target's centre). A unit of four cells hardly notices; one of 60 must plan ahead.
WHAT CHANGES IN PLAY: no more sidestepping at full pace. A unit marching past an enemy shows it a flank.
COST: cuts the bearing-to-centre aim. One cosine a unit a tick. Moves every route and envelopment.
GODOT LINE: oracle rule. Godot may propose a route's points; what the block does along them is the oracle's.
CONFIDENCE: high. Reversed if units marching to a flank arrive edge-on and cannot fight.

### A3. Flank or rear: by angle or by position, and measured off what?
DECISION (ruled by delegation, 2026-12-26): Two questions, two readers. **How much a man is exposed** stays by angle, off his own cell's facing (`_octagon_cell_mods`). **Which face of the unit is fought on** is by position, off the command facing: ahead of the line of its foremost cells is the front, behind the line of its rearmost cells is the rear, between the two is a flank. "Ahead" and "behind" mean by at least half a cell, with the attacker's contact cells averaged. Owner: `orchestration._contact_face`, the one reader; `_arc_of`, `_compute_atom_sides` and `_compute_front_fixers` all ask it.
IT CARRIES: `ED-MB-0018` and `ED-MB-0040` (the man's arc); C4's faces; C2's half rate and none.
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
DECISION (ruled by delegation, 2026-12-26): No. One pace for foot (1 cell a tick) and one for horse (3), less what they carry (the load factor of pull request 919). Stance keeps its effect. Discipline goes on setting how tightly the shape is held, how fast men turn and how fast they relieve. Owner: `Unit._node_advance`, where `disc_mult` leaves the pace (`vel`).
IT CARRIES: `ED-MB-0017` (horse 2 to 3 a tick or more). It overtakes fix 6.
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
DECISION (ruled by delegation, 2026-12-26): No. With A1 there is no broken body beside the victor to do it. The men left behind with no way out strike nobody, count as no face, and call for no draw (`_pair_reads`, `_compute_atom_sides` and the front fixers skip a routed striker). It is built with A1, not before.
IT CARRIES: the same intent as A1.
REVIEWED AGAINST
  (a) academic research: the beaten "were struck with impunity from behind" [CR A13]; "Ancient battles were picnics, for the victors". None gives fleeing men a flank attack.
  (b) war games: routers fight nobody in any system read; FoG II's exert no zone of control [WR].
  (c) historical battles: Cannae: Hasdrubal's horse went from one beaten enemy to the next. A rearguard could turn (the Malfosse) [MBh R7], but that is a rallied body.
  (d) cells and units: 2,000 in one unit against three of 500: 25 of its 28 stand draws came from the unit it had broken. Remove those and it goes from 2 wins to 8 of 20, with 9 undecided, which are the locked fronts C7 settles. The advantage of numbers (77% at two to one) rests on this fault: with only the shock removed it falls to 41.5%, because a broken unit's falling morale is averaged into its army's. Leaving it out of the mean won back a third of that in one probe. The rest should come from C4: the larger side has bodies left over to strike a second face. **That is an expectation, not a measurement.**
WHAT CHANGES IN PLAY: winning a fight never breaks the winner.
COST: one skip at three readers. Moves every field of several units.
GODOT LINE: oracle rule.
CONFIDENCE: high that it is wrong today; medium that numbers recover before C4 and C5 land. Reversed by nothing in play; its timing changes if two-to-one stays below main's 77%.

---

## 4. Open on the record elsewhere (group B)

### B1. `ED-MB-0081`: does a cell struck from its blind arc turn to face its attacker?
DECISION (ruled by delegation, 2026-12-26): Yes. A man who is hit knows it. The blind arc still limits what a cell notices before contact (targets, order triggers); once a cell is in contact it turns, from any angle, after C3's one-tick delay. The view gate comes out of `turn_to_face_aggressors` for cells in contact, and the reading of `ED-MB-0081` marked "Jordan to correct" is corrected to his stated rule, which names no exception.
IT CARRIES: S3, S9, S10; `ED-MB-0081`; `ED-MB-0018` (rear is still twice as bad, for as long as it lasts).
REVIEWED AGAINST
  (a) academic research: individuals could and did turn (Cannae) [A 6]; the Egyptians taken in rear "wheeled round under a storm of blows" [A 15, a romance]. Against: phalangites could not [DD §4.4].
  (b) war games: DBM and Field of Glory turn a unit struck in rear at once if its front is free, rear attacker first [W 1; WR]. SPQR and Warhammer hold it [W 2, 6].
  (c) historical battles: the Sambre for; Cynoscephalae against, where the front was engaged, and there C2 gives the rear no relief.
  (d) cells and units: struck in rear, Discipline 5: exposure 2, 2, 2, 1.5, 1 instead of 2 for ever. Discipline 2: nine ticks. One cell deep and pinned in front: it never turns, since its attackers balance. Four cells: the same as 60 for the struck men.
WHAT CHANGES IN PLAY: a rear attack is the best opening there is and has to be followed up.
COST: cuts one gate. `tests/valoria/test_face_aggressors.py` pins the exception and changes. Moves every rear contact.
GODOT LINE: oracle rule.
CONFIDENCE: high. Reversed only by his saying the exception was meant.

### B2. The ranks behind: do they add blows, or only replenish and relieve?
DECISION (ruled by delegation, 2026-12-26): They only replenish and relieve. The cells behind no longer add to the blows (`exchange._pair_troops`: `SUPPORT_STACK_ENABLED` and the rank cap go). What a long weapon's rear ranks add happens inside the fighting cell and is read from its arm: `support_a` becomes the arm's own figure times the cell's fullness, seeded at today's fully backed value (2.0 for hand weapons, 2.7 for pole arms, 3.2 for pike) so ordinary losses keep their size.
IT CARRIES: `ED-MB-0040` ("damage only being emitted by cells in direct contact"), S2. It corrects `ED-MB-0041`'s adopted recommendation and keeps its reason ("depth's value lives in the relief terms and the refill").
REVIEWED AGAINST
  (a) academic research: five of sixteen pike ranks reach the enemy [DD §1.4, Polybius]; with hand weapons only the front rank fights [DD §1.4, after Sabin].
  (b) war games: a split. DBM gives pikes and spears a bonus for ranks behind; Warmaster and Triumph! likewise [W 1, 8, 15]. FoG II gives extra ranks resilience only [W 4].
  (c) historical battles: Pharsalus and Cannae: more men behind did not mean more blows.
  (d) cells and units: this settles it. A cell is six metres deep and holds about seven ranks. Five pike ranks at 0.9 m stand in 4.6 m. **The longest weapon in the game is used up inside the front cell**; the next cell begins where it ends. One cell deep strikes as hard as four deep, and tires far sooner. Surrounded: every struck cell strikes. Four cells: the two in contact strike.
WHERE THE EVIDENCE DISAGREES: with the engine's scale, not with him.
WHAT CHANGES IN PLAY: a deep block no longer hits harder, it lasts longer. Pikes stay the hardest hitters to their front.
COST: cuts the walk of every cell a pair. Two-deep pole arms and pikes rise from 2.0 to 2.7 and 3.2, thin units rise most, and partial depth stops mattering. Moves every melee figure, so it is re-measured with C2.
GODOT LINE: oracle rule.
CONFIDENCE: high on where the blows come from; medium on the seeds. Reversed if the cell's size in metres is ever changed to less than a pike's reach.

### B3. `ED-MB-0028`'s unbuilt halves: relief between units over ticks, and recovery of men?
DECISION (ruled by delegation, 2026-12-26): Both stand as written. The `relieve` order at a lull is a first form of the first, not a replacement. **Relief:** the two units trade places by ranks of cells, one rank a tick, front rank of the fresh unit first; both carry the `reforming` term until it is done. It may begin at a lull, or inside a bout when the front unit is out of contact because it has given ground. It does not begin in contact. Owner: `core/contact.py::_exchange_lines`. **Recovery:** the season already returns the injured and the fled (`references/troops.yaml: aftermath`, on). Inside a battle, a unit that has spent a whole bout out of contact gets back a quarter of the men it lost in the bout before, once for each such bout, and those men are taken off what the aftermath counts.
IT CARRIES: `ED-MB-0028` parts 2 and 3; `ED-1017`; "troop rotation".
REVIEWED AGAINST
  (a) academic research: relief of lines is the best attested form of all [A 1, 2, 8]. Delbrück and Quesada Sanz call it impossible in contact as described; Sabin makes it feasible in a lull [A §3]. Stragglers returning is attested loosely (Celts and Helvetii rallying) [MBh P1]; no figure exists.
  (b) war games: mostly barred in contact (DBM, FoG II) or dear (Kings of War) [W §2]. Impetus 1 had it and players found it too easy; Impetus 2 dropped it [W 18, forum]. Lost Battles does it cheaply. SPQR recovers hits only away from the enemy [W 2].
  (c) historical battles: Ilerda and Pharsalus for; Zama, where the second line would not admit the first, for what refusal costs.
  (d) cells and units: a four-deep unit relieved by another four-deep unit takes about eight ticks, near half a bout, during which either is one obstacle step worse. One cell deep: two ticks. Surrounded: impossible, as it is never out of contact. Losses are small (22 men of 2,000 in a whole field), so recovery is worth little beside freshness, and most when losses are heavy.
WHAT CHANGES IN PLAY: a second line becomes a second wind. Pulling a unit out is a manoeuvre that can go wrong.
COST: `_exchange_lines` spread over ticks; one count a unit. Last in the order. Moves only fields with a `relieve` order or a unit that sat out a bout.
GODOT LINE: oracle rule. The passage of men through men is Godot's to draw.
CONFIDENCE: medium on relief; low on the quarter (it is the `Partial` row of the aftermath's own ladder, not a measurement). Reversed if relief makes a two-line army unbeatable in the 2:1 field.

### B4. `proposals/multiunit_envelopment_plan.md`: adopt, retire, or superseded?
DECISION (ruled by delegation, 2026-12-26): Superseded; retire it: delete the file with its `FORK:` row. Its Path B (all units on one field, envelopment emergent, no scripted convergence) was Jordan's choice of 2026-06-22. It is how `massbattle.resolve_field` works today, and it stands. What the plan built on, the envelopment-shock flag, has never fired in these runs and is cut by C4.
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

## 5. The order of building

Each landing is one pull request, measured with one change reversed at a time.

| # | what | why here | the check that must pass |
|---|---|---|---|
| 0 | **B4** | paper only | the `FORK:` row resolves |
| 1 | On 923's branch: **C8**, then **A5** in place of fix 6, then **A1 with A6**; fixes 1, 3 and 4 stay | C8 is the smallest and frees all movement; A6 without A1 is what broke two to one | undecided preset fields near 0 of 20; one heavy unit beats three; 2,000 beats 1,000 about as often as main's 77%. **If the last fails, hold this and merge it with landing 4** |
| 2 | **A4** | needs A5's pace | organised armies decide; two holding armies end undecided and do not loop |
| 3 | **C1, A2b, A2a, A3** together | one heading, read four ways; any one alone leaves two notions of a front | a unit abeam is not read as flanked; the envelopment still arrives |
| 4 | **C2, C3, B1, B2, C4, C5, C7** together | the roll cannot go until strain can decide, strain needs freshness by cell, and that needs the turning | the first table in this file, in the built engine; frontal fields decide; hollowing in the middle, by a run |
| 5 | **C6** | needs slots that move (3) and a reason to lap (4) | a wide line beats a narrow one of equal men; units on `hold` do not lap |
| 6 | **B3** | needs `reforming` from 5 | a relieved unit outlasts an unrelieved one, and can be caught out |

Pull request 923 is therefore landing 1, changed. It is not merged as it stands. Its three red tests are read again after landing 4: at least one (the fall-back point) concerns the losses at which units break, which landing 4 changes.

Landings 1 to 4 will each move the seeded readings and hash pins. Re-record them once a landing, saying so.

---

## 6. What remains Jordan's alone

1. **How long a battle of equals should last.** The seeds here settle two equal lines in one to three clashes, half an hour to an hour and a half as the game tells it. The sources allow anything from one shock to five hours. Shorter battles reward the opening deployment; longer ones reward reserves and relief. The rules are the same either way; two numbers move it (the drain and the lull's recovery).
2. **Do trapped men fight harder?** Vegetius, Maurice, Sun Tzu and Frontinus say so and advise leaving a door open. Polybius' Cannae and most games say the ring simply kills. Caesar's surrounded cohorts did both: lost heart, and fought until the eighth hour. These rulings leave it out. Put in, an unfinished ring becomes the better trap and a sealed one costs the encircler dearly: a different game.

## 7. What the reviewer could not settle, and why

- **Whether two to one still pays after A1 and A6.** The runs give the parts (41.5% with the shock gone, 53% with the broken left out of the mean) but not the sum with C4 and C5. Only a build can tell; hence the gate on landing 1.
- **Every size marked as a seed**: one man in four a tick, one cell a tick for the word, forty cells, a quarter recovered. No source gives any of them. The order of results held for one in seven, one in four and one in two; the odds of breaking did not stay still.
- **That the pincer breaks a deep unit clearly sooner than front-and-flank.** By strain it is the worse in every shape I tried, over the first bout. By breaking it is clearly worse on units one or two cells deep, and level from four cells deep up when whole faces are struck. If Jordan wants the lead larger, that is a stronger command rule, not a new term.
- **Whether the Arrowhead earns its place.** No rule, source or run shows a wedge doing better than a line of the same men.
- **Horse.** All my figures and most of the runs are foot on foot. The charge's draw is left as it is, and how it behaves on top of strain is untested.
- **Fear of what has not yet struck.** The sources have units breaking at the approach of a flanker. Nothing here models it.
- **The calculation is not the engine.** It fixes contacts in place and lets nobody move, lap, give ground or lose heavily. The odds it gives are for comparing arrangements, not for predicting fields.
- **Sources.** I opened one page beyond the briefs (Caesar, Gallic War 5B, LacusCurtius, through the fetch tool). Several standard works named in the briefs remain unread, Sabin's *Lost Battles* and Goldsworthy among them.
