# Auditor F: personal combat and duels; dice, odds and shared foundations

Game code audited: commit 99fcb21e (the snapshot). "main" means origin/main at f3c6dc8b (wave 3 merged; the duel, injury and dice code cited here is there too). Data: the saved runs in
`runs.tar.xz`; plus short runs and forced fights of my own (seeds named where they matter). Audit only; no game code changed.

One departure from the method: I had already read parts of the code and data before I wrote the premise sentences down.

**Read this first.** The NERS reviewer re-tested my first draft and I checked its main corrections. What changed: no duel
in any saved run was to first blood (I had said so; all 819 call-outs named "until one yields"); my injury counts were
inflated by counting the dead and counting some cuts twice; D2 was not a fault and is withdrawn. New: F7 to F11 and D3.
I re-checked F1, F2's counts, F7 and D3 myself; F8 to F11 and the reviewer's part of F2 and F4 are its observations.

Counts: breaks play 1, weakens play 6, small 6.

## Slice 1: personal combat and duels

**Premise.** A person with a grievance can call another out; the other can accept or refuse; they fight, the better
fighter usually wins, someone yields, is hurt or dies; a fight to first blood or to a yield kills nobody; and the result
matters afterwards.

**Verdict: partly holds.** Calling out, accepting, fighting and skill work. Three links fail: duels are never agreed to
first blood, they leave much of the cast permanently maimed, and they settle little.

| link | holds? | what was run |
|---|---|---|
| only someone with a grievance can call out | holds | the offer requires a dispute (`verb_table.yaml`, `challenge`) |
| the challenged can accept or not, and refusing is noticed | holds | `test_vm_s1_d_grievance.py` passes; in play (seed 3) one declined challenge was known to 7 people. It is a belief, not a logged event |
| the better fighter usually wins | holds | 200 forced first-blood duels each: skill 3 v 3, 59% to 41%; 5 v 3, 77/23; 7 v 1, 94/6. Sword v bare hands 97/3; heavy v light armour 92/7 |
| a duel can be fought to first blood | **fails** | F1 |
| first blood and yield never kill | holds in the snapshot, **not on main** | forced: 0 deaths in 3,600 fights; main still rolls for death under both (`fixtures.py:984`, yield 2, blood 1) |
| a wound matters and heals | partly | F2, F3 |
| the duel settles the matter | **fails often** | F4, F7 |
| a person can attack someone | partly | F5 |

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Combat F1: no duel is ever to first blood | vertical | premise, R | weakens play; main cause of F2 | Every duel is fought until someone gives in, and more than half end with a man on the ground | All 819 saved call-outs name "until one yields". The three terms score alike and the first listed wins (122 of 122, seed 3). Of 339 duel endings in the runs, 184 had the loser beaten down, 149 yielded, 6 undecided. Forced: 66% beaten down on these terms, 32 to 36% at first blood. First blood itself misses its stated aim (above nine in ten, `config.py`, comment above `YIELD_OB`): after the first cut each cut man rolls to fight on (`wrapper.py`, `settle_round`) | Argument, How characters choose | no: ED-IN-0336 records your direction, "typically to first wound rather than lethal" |
| Combat F2: duels maim the cast | horizontal, bottom-up | premise, R | breaks play | A few seasons in, many of the court can do two things a season where they could do five | A beaten man is left at 1 health of 1,000, mends 50 a season, and may take a lasting mark (ceiling 799 or 499, then 99). Seed 0 after 16 seasons: 32 of 40 living named people have fought; 19 are at ceiling 99; 44 lasting cuts, all from duels, 6 of them to men who had *won*. 12 of 22 office-holders are at two actions (11 of 28, 10 of 30 in seeds 1 and 2). Both allowances shrink: meetings and written pieces. Duels were the main cause of the weakness behind 3 of the 8 named deaths by illness in seeds 0 to 2 and part of 2 more. Same code on main | How characters choose, Offices, any slice that needs people to act | **yes:** what should a man beaten in a duel that cannot kill be left with? As now: the cast wears out. Drop only the lasting mark: little changes for eight seasons (replay: 3.1 to 3.4 actions of five). Leave him hurt but not near death, or mend him faster: the cast keeps acting and duels still cost something (**recommended**; not run) |
| Combat F3: the lasting mark touches no roll | lateral | S | small | A man maimed for life fights as well as ever but does fewer things | Rolls count health lost below his own ceiling (`sigma.py:490-495`), the action count below 1,000. Forced, 1,000 fights: healthy 50.4%; 99 of ceiling 99, 50.4%; 99 of ceiling 1,000, 27.6%. Looks deliberate: illness also treats a marked man at his full as healthy (`matter.py:1378-1381`) | Dice | no |
| Combat F4: winning earns little | vertical, diagonal | premise, R | weakens play | The winner gains no standing, office or claim | Nothing reads "prevailed" except the line naming who struck the blow. Onlookers judge only the one who gave way (`rosters.yaml: deed:duel.yielded`); the reviewer saw 7 winners hold that against him. Both fighters gain a rank in arms | Bonds, Offices | **yes:** should the outcome decide anything besides wounds? If so, naming the stake in the challenge is a design task |
| Combat F7: a duel starts the next quarrel | horizontal | premise, S | weakens play | Two men fight to settle a matter and fight again a season or two later | Long runs: 88 of 185 duels were return matches. Of 120 later challenges between such pairs, 66 came from the man who had won. After two seasons (seeds 0, 2) 29 of 42 duellists held a wrong against the other, most often the wound from that duel. Forgiveness covers only wrongs already held (`effects_combat.py:193`, `person_q.py:118`) | Bonds, How characters choose | no: the code already aims for a decided duel to settle the dispute |
| Combat F5: attacks and duels aimed at people who have gone | lateral | premise, S | small | Someone tries to strike, or take up a challenge from, a man who is not there | 12 refused attacks (11 distinct, of 16 distinct tries), the target absent in 10 and unknown in 2; 34 of 35 refused acceptances likewise. By design: a man acts on what he believes and is checked on the day (`verb_table.yaml`, `fight`) | Places, How characters choose | no |
| Combat F6: resisting arrest involves no violence | vertical | premise | small | "The arrest was resisted" means a lost roll | `arrest` contests "a standing"; Failure writes nothing. Moot today: no arrest has gone through in any run | Law and courts | yes, with question (a) below |
| Combat F8: landing or botching a call-out does not change whether the duel happens | lateral | N | small | The room laughs, and the duel goes ahead as often | Laughed off: 111 of 216 led to a duel (51%); landed: 74 of 157 (47%). By design the roll only decides whether refusing costs reputation | Argument | no |
| Combat F9: the odds for a fight hide the danger | lateral | E, R | small (weakens play once shown) | Asked for a duel's odds, the game says "undecided" for most fights that end in a beating | The four-way estimate gives 0% beaten down and 66% undecided on yield terms; the runs were undecided 6 times in 339 (`combat.py:505-524` against `effects_combat.py:513-541`). No screen shows it yet. The play screen's one figure is the chance of hurting the other man, not your own risk | Player seat, How characters choose | no |
| Combat F10: a player's own duel is fought for them | vertical | R | weakens play | You accept, then read the result | The fight can ask each round whether to fight, break off or change weapon; only tests supply answers, and the played scenario covers hearings only | Player seat | no |
| Combat F11: everyone fights alike | lateral | N, E | small | No fighting styles, no choice of weapon | 39 of 46 named people start with a dagger and light armour. The module holds 55 weapon records, 8 schools and 30 techniques; play reaches 4 weapons and bare hands, no schools, no techniques | Player seat | no: declared as deferred (`inputs.py`, near line 770) |

### The extra questions for F

**(a) Should "yield and first blood never kill" also cover resisted arrest and self-defence?** It already covers what can
be fought, in the snapshot (main does not have the ruling yet). Taking a man by force (`capture`) is fought until someone
yields. Resisting `arrest` is not a fight (F6). A `fight` under a warrant or in "defence" is also until yield. Two things
to know: "defence" means striking back in a later season at someone seen attacking you, not the moment of being attacked;
and someone attacked from hatred or in war fights to the death whatever he wishes, and may kill the attacker. The only open
choice is whether a resisted arrest should become a fight. If it does, it could maim (F2).

**(b) A man killed on day 6 went on choosing acts to day 18: why?** Everyone chooses once for a whole stretch of days, then
the days are played one by one (`loop/driver.py`, `season`). His later acts were already chosen. All 12 were turned away as
`act.ineligible` and changed nothing; acts others aimed at him were refused or lapsed (DuchyStarved, season 2). **Holds.**

## Slice 2: dice, odds and shared foundations

**Premise.** Every uncertain act is rolled the same way: more skill means better odds, a harder task worse odds, results
come in grades, and the odds shown are the odds rolled.

**Verdict: holds.** One problem of balance (D1) and one of which way rank cuts (D3).

Resolution diagnostic, run against the one engine (`dice_engine.py`, `sigma_leverage.py`):

| property | result |
|---|---|
| P-i the player can read the odds | holds for one figure: the play screen prints the chance he believes (`play_surface.py:311`). Whether a player needs the named helps and hindrances was not judged |
| P-ii a given advantage is worth the same at every skill | holds in the shared roll and in personal combat |
| P-iii no extreme breaks it | holds: rolled pools ran from 7 to 18 dice in 1,963 rolls, never near the one-die floor; no caller uses the uncapped or display-only forms |
| P-iv graded results | holds: one four-grade ladder, `degree_from_net`; combat only renames the labels |
| P-v one engine | holds for the season's rolls, personal combat and the field's named draws (searched every caller) |

Checks that the shown odds are the rolled odds: the formula against 200,000 sampled rolls at three difficulties agreed
within 0.3 points; over two seasons the rolls actually dealt matched it (seed 1: 1,788 rolls, 56.1% failures expected,
56.3% seen; seed 0: 56.2% expected, 59.1% seen, not repeated on seed 1). The tests in `engine/tests` pass (886, the reviewer's run). The dice can be re-seeded
on an already built world (`world.world_seed`), so lead 1 ("no way to re-run with different chance") is not a fault of the
game.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Dice D1: several common acts almost always fail | top-down | R, E | weakens play | Swearing someone in, plotting, offering a tie or tending the hurt fails four or five times in six | Long-run failures: riot 86%, `oblige` 85%, `conspire` 84%, `tend` 83%, `tie` 82%. Each difficulty is a base of 2.4, plus 0.8, plus the other person's skill **and Will** (the largest addition, about 2.3 together), plus the gap in rank (for `tend`, the wound), against about 4 expected from 10 dice. A limit is already written on main (ED-SC-0097, "the 80 % ceiling stands", the builder's words), and all five break it | Bonds, Places, Orders, How characters choose | no, if the 80% limit is yours; if it is not, yes: keep these long shots, or ease them |
| Dice D3: rank makes a man harder to heal, even by himself | vertical, lateral | S, premise | weakens play; worsens F2 | A wounded king is far less likely to mend himself than a commoner | Forced, half health: the King tending himself succeeds 5%; the same man without his seats 17%. Long runs: self-healing worked for 17 of 256 office-holders, 71 of 367 others. `sigma.py:845, 1188`; the patient's own healing skill also counts against the healer (reviewer's run) | Places and health, Combat F2 | no: forgiving was already exempted on the same reasoning |

Skill moves the odds as expected: at difficulty 4, success is 15% with 7 dice, 35% with 10, 58% with 14.

## NERS scores (the reviewer, Opus)

**Personal combat and duels.** Necessary holds, narrowed. Robust fails. Smooth has findings. Elegant, scored last, has
findings.

| test | what was tried, and what remains |
|---|---|
| Necessary | Removing the duel: free fights cannot replace it (4 in all runs against 339 duels). It is the one way a private grudge can disable an official. The call-out roll (F8) and unused styles (F11) add little today |
| Robust | Without a player it is strong: duels, feuds and maimed officials with nobody prompting. For a player it is weak (F1, F4, F10). Over time it wears the cast out (F2) |
| Smooth | One fight serves duel, capture, defence and war. The settlement does not hold (F7); one injury is read two ways (F3) |
| Elegant | One set of rules for every fight is good. A very detailed fight gives little a player can choose or foresee (F9 to F11) |

**Dice, odds and shared foundations.** Necessary holds (about 40 kinds of act use the one roll). Robust has one finding
(D1). Smooth has one (D3). Elegant holds: a difficulty is a short sum of named parts, though the screen shows only the
total chance.

## Directions

**Personal combat and duels**

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | does not apply: a duel starts from a private dispute | holds: without it a warrant could never be served by force | holds: same rules for war, warrant and duel | does not apply: no office rules duels | holds: all terms sit in one list |
| bottom-up | finding F2 | holds: 339 duels against 4 free fights | holds: one health number reaches every act | finding F2 | holds: duels prompted 1,412 acts elsewhere |
| vertical | finding F1 | holds: a wounded office-holder does less | finding F9 | finding F1, F10 | finding F3 |
| lateral | finding F5 | finding F8 | finding F9, F11 | finding F11 | finding F3, F5 |
| horizontal | finding F7 | holds: feuds run over seasons | holds: duels thin out unaided, about 6 a season early, 1 by season 14 (seed 0) | finding F2 | finding F7 |
| diagonal | finding F4 | holds: only this lets a private grudge disable an official | does not apply: no separate rule crosses level and subject | holds: drama with no player involved | finding F4: no office, war or faction moved by a result |

**Dice, odds and shared foundations**

| direction | premise | N | E | R | S |
|---|---|---|---|---|---|
| top-down | finding D1 | holds: one roll for about 40 kinds of act | holds: difficulty is a named sum | finding D1 | holds: rank adds difficulty the same way everywhere |
| bottom-up | holds: at difficulty 4, 15% with 7 dice, 35% with 10, 58% with 14 | holds: every skill and attribute is read | holds: more skill means more dice | holds: no build breaks the odds | holds: the same four grades from every roll |
| vertical | finding D3 | holds: all 28 links between slices resolve | holds: names have one owner; an unclear name is refused | holds: no failure at small or large pools | finding D3 |
| lateral | holds: 1,963 rolls matched the shown odds | holds: without shared links, slices would have to name each other | holds: subtracting from the roll equals adding difficulty | holds: weapon, skill and wound each matter | finding D3 |
| horizontal | holds: 56% failure expected, 59% seen over two seasons | does not apply: a roll keeps nothing between seasons | holds: same rule every season | finding D1: only 17 to 27% of pairs ever succeed at an oath, tie, plot or tending | holds: past wounds enter as a named hindrance |
| diagonal | does not apply: dice have no effect of their own; acts do | does not apply: same reason | does not apply: same reason | does not apply: same reason | holds: a wound counts against debate and duel by one rule |

## Not checked

- The replay behind F2's recommendation keeps everyone's choices; healthier people might duel more.
- No repair was run through a season, including first-blood terms over several seasons.
- F7's "who still holds a wrong" was read on two seeds, two seasons each.
- Why the tie always falls to the first-listed term is not established, only that it does.
- Mass battle and the play screen during a duel were not examined.
