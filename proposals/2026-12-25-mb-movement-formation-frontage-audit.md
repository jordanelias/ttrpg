# Movement, formation and frontage in mass battles: an audit of the mechanics as they stand

## Status: PROPOSED (opened 2026-12-25, lane MB; `ED-MB-0166`). Part 1 of 4. Reference only: it resolves nothing at runtime, it builds nothing in game code, and merging the pull request that carries it ratifies nothing in it.

## 0. The request, in Jordan's words

Received 2026-12-25 (23:26 UTC), verbatim. This is the design intent the audit measures the engine against. Nothing
below this section may soften it to fit what the code does or what a source says; where the engine or the evidence
disagrees with a statement, the report says so beside the statement.

> Movement work: return to Fable for a comprehensive audit of the movement/formation/frontage mechanics as they currently stand.
>
> Ensure you are considering that (1) each unit cell has its own facing even though the unit itself has its own centroid facing, which determines the general orientation of all cells in the unit and represents the command direction; (2) units have their front cells being supported by cells behind them, which means front cells continually get their troop count 'healed' at expense of supporting cells losing troops; (3) this means that if a unit is engaged with another unit, then all of the troops cells are actively turning towards the engaged cells in their unit; (4) consequently units that are engaged on multiple sides are consequently trying to 'heal' their fronting cells from a reduced pool of support cells; (5) a unit that is fronted on opposite sides, then, is being pulled in opposite directions for 'healing' from the support cells; (6) the more points of contact that a unit has with an opponent, the more points that stress the supporting cells; (7) the further apart these points of contacts, then, the more the unit will suffer a penalty in being able to defend itself because the ability to coordinate 'healing' from support cells is further stressed; (8) consequently a pincer attack on a unit has the biggest negative impact; (9) individual cells that are part of a troop that is currently engaged are not able to instantaneously change their facing upon engagement due to command/coordination; (10) there is a ripple effect of troops needing to re-orient when facing multiple points of contact, which means that attacking from side or from behind has a period of time on top of the unit support cell stress whereby they have a specific advantage against the cells in which they have contact.
>
> This means that you need to consider individual troop cell facing and relationships, the troop unit facing and orientation as a whole, the locations of all points of engagement, and how troop cells that are not directly in contact with an opponent are instead serving for troop rotation.
>
> Further, you need to consider that the unit cell is not a 100% static block in shape. An Arrowhead formation, for example, will not only fight from the very front cell--that is just the first point of contact. Units will have their cells, as time progresses in conflict, move to support and engage the surrounding troop while ensuring that they very roughly keep enough depth in their shape to ensure troop rotation and support
>
> Please refer carefully to academic military work as well as military war games/board games/simulations as to the holistic and granular impacts on frontage, points of engagement, surrounding, formation sides, troop support, troop rotation, replenishing troops, etc.

Two further instructions followed the same evening, verbatim:

> For open rulings, have Opus carefully review against academic research, war games, historical military battles, and logical analyses of cells and units. Unshallow repository to find more context about overall direction of mass battle

> Opus to decide on my behalf based upon what makes sense

So the questions this audit and pull request #923 had held for Jordan are decided here, by an Opus reviewer, on that
evidence, and recorded as rulings by delegation. Each remains his to reverse.

And a clarification, while the audit was running, verbatim:

> I never said splits apart--just that it gets increasingly strained and hollowed out

It governs how statements 4 to 8 are read throughout: a unit engaged on more sides, and on sides further apart, has
its support increasingly strained and its body hollowed out. Nothing in the statements says the unit, or its supply
of men, divides into parts. Where a working paraphrase of this audit said "pulled apart" or "split", it was the
auditor's wording and is wrong; the research briefs' section headings that use it are to be read in this sense.

### How the statements are numbered in this report

| # | the statement, shortened only for reference (the words above govern) |
|---|---|
| S1 | each cell has its own facing; the unit has a centroid facing that sets the general orientation of its cells and is the command direction |
| S2 | front cells are supported by the cells behind them: their troop count is continually replenished at the supporting cells' expense |
| S3 | when a unit is engaged, all of its cells are actively turning toward the engaged cells |
| S4 | a unit engaged on several sides replenishes its fronting cells from a reduced pool of support cells |
| S5 | a unit fronted on opposite sides is pulled in opposite directions for that replenishment |
| S6 | the more points of contact, the more points that stress the supporting cells |
| S7 | the further apart the points of contact, the greater the penalty to the unit's defence, because coordinating replenishment is further stressed |
| S8 | a pincer attack therefore has the biggest negative impact |
| S9 | cells of an engaged unit cannot change facing instantaneously on engagement, because of command and coordination |
| S10 | re-orienting toward several points of contact ripples through the unit, so an attack from the side or behind has, for a time and on top of the support stress, a specific advantage against the cells it is in contact with |
| S11 | a unit is not a static block: after first contact (an arrowhead's point is only that) its cells move to support and engage the surrounding enemy while roughly keeping enough depth for rotation and support |

## 1. Verdict

> **Jordan's ruling of 2026-12-26, after this report was written: "One roll DOES NOT DECIDE. each cell in contact
> rolls individually" (`ED-MB-0167`).** It overrules part 4's C5, and C4 as far as strain was the obstacle of one draw
> for a whole body, and it drops question 3 of part 4 section 7. Part 5 traces what was built per cell and lost.

**On `main` today one of the eleven statements holds (S9, for a struck cell that can see its attacker), eight hold in
part, and two are absent (S5 and S7); the hollowing of the clarification is absent too.** The engine owns every part the statements need: each
cell has its own facing, front cells are refilled by a transfer that conserves men, turning is rate-limited by
Discipline, a strike is read by arc. What it lacks is the composition. Replenishment reads no contact and always
flows from one fixed edge of the unit; turning reaches only the cells an enemy touches and is blind to the rear; the
unit's own facing is the bearing to its target and no order sets it; cells not in contact never move to the fight.
And none of it decides a battle, because one roll at the first flank or rear contact routs the struck unit on the
tick of contact, before turning, replenishment or strain has had a tick to act.

| # | the statement, in short (section 0 governs) | on `main` | what the runs show | owner |
|---|---|---|---|---|
| S1 | each cell its own facing; the unit's facing is the command direction and orients its cells | **partly** | Cells have their own facing and the unit a separate one. The unit's is the bearing to its target's centre: not a command, set by no order (`facing` is refused), absent on a unit on hold. Cells aim at the target themselves; when a target changes they lead and the unit lags | `hierarchy/units.py::_node_advance`, `_commit_cell_position` |
| S2 | front cells replenished from the cells behind, at their expense | **partly** (it holds in a frontal fight; it fails for a flank or rear contact) | Front cells are topped back to full every tick by a transfer that conserves men, at the rear rank's expense: in a frontal fight that is his sentence. The men come from the last file of the last rank as the unit was laid out, whichever cell was struck; without limit, delay or cost; the routine reads no contact, so a fight on a flank or in the rear is fed, or robbed, by the same rule. On or off it barely changes the fight (14.4 against 14.3 men lost a tick). Depth protects the front through stamina and supporting ranks instead | `hierarchy/units.py::Unit.close_ranks` |
| S3 | all cells of an engaged unit turn toward the engaged cells | **partly** | Only cells within two cells of an enemy turn to it, and not if it lies more than 105 degrees off their facing. Nine ticks after contact, a unit on `hold` has 1.00 of its cells facing a frontal contact, 0.12 a flank contact, 0.00 a rear one. A free unit with one enemy has 0.96 to 1.00 of its cells facing it, because its depth faces its one target's centre, not its engaged cells; with a second enemy on flank or rear the depth stays on the first | `hierarchy/units.py::turn_to_face_aggressors` |
| S4 | engaged on several sides: replenishment from a reduced pool | **partly** | The pool is the whole unit and empties sooner, only because more men die. In the 12-deep unit of these runs no front or flank cell is ever short: full at the end of every tick in every arrangement (a unit one cell deep has nobody behind it, and its front cells stand at 32 of 50). A flat multiplier on the number of faces struck stands in for the strain | `close_ranks`; `orchestration.py::_compute_atom_sides` |
| S5 | struck on opposite sides: support strained both ways | **absent**; for front and rear the rear face is robbed to feed the front | The ranks between the two faces give neither face a man (0.00 a tick). The front is refilled out of the rear rank, which is itself fighting: the rear face gets back 51% of what it loses and is emptied; the middle stands full behind it. With two flanks struck both are kept full from the last rank | `close_ranks` |
| S6 | more points of contact, more stress on support | **partly** | One, two or four bodies on one face cost the same (12.8, 13.8, 12.8 men a tick). More FACES cost more, by the flat multiplier (1.5 for two). The support carries none of it | `_compute_atom_sides`; `core/contact_draw.py::resolve_melee_pair` |
| S7 | contacts further apart, greater penalty | **absent** as a mechanism | Nothing measures the distance between two contacts. As shipped (stand draw off) the men lost a tick do rise from two bodies side by side in front (13.8) to front and flank (25.1) to front and rear (27.3), but through the arc and face terms, which read which face is struck and not how far apart; two bodies at the two ends of one front cost less than two side by side (10.8). With the arc and face terms off: side by side 13.8, the two ends of a front 10.7, front and flank 14.3, two flanks 13.6, front and rear 13.2 | none |
| S8 | a pincer is worst | **partly** | Front and rear costs the most men a tick of any two-body attack (27.3), by the arc and face terms; front and flank breaks the unit sooner (tick 29.7 against 36.6). As shipped, one body in the rear breaks a unit as often as a pincer (13 fields of 20 each). Limits of this row: one matchup (levy against heavy foot), the struck unit on `hold` and 12 cells deep; no free defender, no two-deep unit (every unit seen in the season was two deep) and no horse | `orchestration.py::stand_sites`, `stand_draw` |
| S9 | no instantaneous change of facing on engagement | **holds**, for a struck cell that can see its attacker | A cell turns at most 60, 42 or 24 degrees a tick at Discipline 5, 4, 2: a quarter-turn takes two to four ticks, and Discipline is the coordination he names. Three things beside it: the turn starts on the tick of contact, with no pause for a command; a unit that has no target yet takes its whole first turn in one tick (about 165 degrees), which normally falls before contact; and a cell struck from behind never turns at all, which is a fault of S3 and S10, not an instantaneous turn | `hierarchy/units.py::_slew_facing` |
| S10 | re-orientation ripples; a side or rear attacker has an advantage for a time | **partly** | No ripple: struck cells turn, the rest do not, or all turn together. A timed window exists only for a flank strike on a unit not engaged in front (exposure 1.88 falling to 1.17 in one to three ticks); a rear strike stays at 2.00 for as long as watched | `orchestration.py::_octagon_cell_mods` |
| S11 | not a static block: cells move to support and engage, keeping depth | **partly** | A wedge flattens against a line (one cell in contact becomes five) and freezes. The overlapping files of a wider line slide a row and a half forward and stop: 0.0 cells sideways in 54 ticks, never round the end. A column never widens. On the game's own path no shape but the rectangle exists | `hierarchy/units.py::_node_advance`, `resolve_toi_and_commit` |
| | hollowing (the clarification) | **absent** | In every arrangement the unit is eaten from its last laid-out rank forward. Ranks 1 to 9 of 12 stay full to the end. Struck front and rear it keeps more of its interior at tick 30 (91%) than struck front and flank (81%) | `close_ranks` |

Neither open pull request changes a verdict. #923 (movement and routes) moves some figures, for better and for worse
(section 3). #919 (new units, a second weapon) changes none: its figures are identical to `main` on every run made.

The runs are in part 2, statement by statement, each with its controls. The repository's own record and the research
are in part 3. What to do about it, and the open rulings as decided on Jordan's behalf, are in part 4.

## 2. What decides a fight on `main` today

Five findings stand over the eleven statements, because while they hold, nothing built for the statements would be
seen in play.

1. **One roll at first contact decides.** A unit first struck on a flank or rear arc draws once to stand. Over 40
   fields each: struck in front, 0 routed; in flank, 33, at a median of 0 ticks after contact; in rear, 39. With
   that roll switched off: 0, 0 and 0, and a melee costs about nine men in 2,400 over three bouts. So the time a
   body needs to turn (S9), the ripple (S10) and the strain on its support (S4 to S8) are never played: between like
   units the struck unit is gone on the tick it is touched, or it is never in danger. That a draw can break a body
   below the casualty band is Jordan's ruling (A-61, 2026-11-12: "yes, a stand draw beside the band"); what the runs
   fault is that this one site decides nearly every field, on an arc it misreads (finding 3).
2. **Fronts do not decide between like units.** Two lines of the same troops locked front to front lost half a percent
   of their men in 53 ticks and none broke (0 fields of 60). Every stand draw in the fields counted was on a flank or
   rear contact, none from the front. An outmatched unit struck in front does break, by casualties: levy against heavy
   foot broke in 20 fields of 20, at about tick 36 to 43.
3. **The roll measures its arc from the block as it was laid out, not from where the men face.** A square-on flank
   attack was drawn as a REAR attack in 100 fields of 100 (the tolerance at abeam is a hundredth of a degree). A unit
   whose men had all turned to face an enemy behind them was still drawn as struck in the rear. A flanker marched
   round by a route was itself drawn as struck in flank in 40 fields of 40, and broke on that draw in 22, against 17
   for the unit it flanked.
4. **A unit that has broken stays where it broke, in contact, and shocks the unit that beat it.** Part 2, section 6.
5. **A block that turns while it marches brakes on its own cells** (the own-side stop applies inside one unit), and
   **any bow on the field opens the armies forty rows apart instead of three.** Together these are why organised
   armies run out of time undecided: 9 fields of 20, against none for the same men as a headcount. Part 2, section 5.
6. **Frontage is measured across the unit's facing, not the fighting cells'.** The blows a unit returns are counted on
   its engaged front as seen across the UNIT's facing (`core/contact.py::find_contacts`, the `engaged_frontage` call).
   A unit on `hold` struck in flank returns almost nothing (0.01 cells of front against 6), and still returns nothing
   after its struck cells have turned to face; struck in the rear it returns full blows with its men's backs turned.
   Part 2, S10. Beside it, on the attacker's side, width beyond the enemy's is wasted: the overlapping files of a
   wider line never come round (S11), and the opening width and depth of a unit can be set by no order.

## 3. The two open pull requests, attacked

**#923 (movement and routes, this branch's earlier commits).** Its four fixes do what they say and change no verdict
above. Read against this audit's runs they are not safe to merge alone:

- **For it.** The side-slip is gone, so a flanker marched round by a route is drawn as struck on its own flank in 16
  fields of 40 and breaks on that draw in 5 (40 and 22 on `main`); an organised army of five units meets its enemy at
  tick 29, not 44 to 51, and its field ends at a median of 41 ticks, not 94.5.
- **Against it.** One heavy unit of 2,000 against three units of 500, a field the larger side should win, goes from
  15 wins in 20 on `main` to 2. Cause, traced: the heavy unit breaks an end unit, which stays standing in contact;
  the heavy unit turns toward the live enemy, the broken one then reads as on its flank, and it must draw to stand.
  Of its 28 stand draws, 25 came from the unit it had already broken (1 of 13 on `main`, where the side-slip happens
  to keep the broken unit in front). Fixes 1 and 3 together are needed for the flip; barring a broken unit from
  causing a draw takes it to 8 wins, 3 losses, 9 undecided. And the faster march makes the own-cell brake bite
  harder: a Discipline 5 unit approaching an enemy 20 columns to one side covers 11.0 cells in 36 ticks, 20.2 on
  `main`; organised army against organised army is undecided in 10 fields of 20, 9 on `main`.
- **So:** #923 is right in what it repairs and wrong to stand alone. What must land with it is the repair of the own-side stop inside one unit, with one pace for foot in place of its fix 6 (part 4, C8, A5 and C9). The one-against-three field is weak evidence by itself (one staging, an army of one unit) and has not been run with that repair added; the broken unit that shocks its victor is a fault `main` has too, cured later (part 4, A1 and A6).

**#919 (new units; a second weapon's cost in pace and stamina).** No run made for this audit reads differently on
it. Its order list gains one word and still has no order that sets a facing, a width or a depth.

## 4. Scope and method

- **What was audited:** `main` at `25ad388a`, by running hand-built fields with controls on `modules/mass_battle/`
  through the engine's own entries. These are fixtures: evidence of what the engine does when the state is staged,
  not of what the season forms in play (in the shipped season every unit seen was a line two cells deep).
- **What was built:** nothing in game code. The measuring scripts were hand-run and are not in the tree.
- **The repository's record** was read from the unshallowed history and the hidden trees (part 3, section A).
- **Research:** the public web only, no connectors; each source cited with how much of it was read (part 3,
  section B, and the two briefs under `research/historical/`).
- **The open rulings** were decided by an Opus reviewer under Jordan's delegation, each against the research, war
  games, historical battles and a worked analysis of cells and units (part 4).
- **One adversarial critic** (Opus, read-only) read the report before it was shown. What it found, and what was
  changed in each part, is part 4, section 10. The decisions it broke were amended once by a second Opus pass under
  the same delegation; the amendments were not reviewed again.

## 5. What is Jordan's to rule

Four questions, each framed by what changes in play in part 4, section 7:

1. May tiredness alone break a unit that has lost almost nobody? Today equal lines that lock never decide; his band
   of 15 to 30% losses is never reached between like troops.
2. If so, how long should a battle of equals last?
3. Is a unit struck in flank or rear asked to stand at the first touch, or once its men have had six ticks to turn?
4. Do trapped men fight harder?

And four changes for his notice, each reversible by a word (the same section): a unit struck on several sides no
longer loses extra men for it; ranks behind no longer add blows; a unit on `hold` lets its idle men close round an
enemy already touching it; "further apart" is read as distance in cells. Everything else in part 4 is decided under
the delegation and is his to reverse.
