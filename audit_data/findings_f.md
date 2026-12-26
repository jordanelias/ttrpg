# Auditor F: personal combat and duels; dice, odds and shared foundations

Game code audited: commit 99fcb21e (the snapshot). "main" means origin/main at cfdf0bdd. Data: the saved runs in
`runs.tar.xz`; plus short runs and forced fights of my own (seeds named where they matter). Audit only; no game code changed.

One departure from the method: I had already read parts of the code and data before I wrote the premise sentences down.

## Slice 1: personal combat and duels

**Premise.** A person with a grievance can call another out; the other can accept or refuse; they fight, the better
fighter usually wins, someone yields, is hurt or dies; a fight to first blood or to a yield kills nobody; and the result
matters afterwards.

**Verdict: partly holds.** Calling out, accepting, fighting and skill all work. Three links fail: a first-blood duel often
goes far past first blood, duels leave a large part of the cast permanently maimed, and winning brings little.

| link | holds? | what was run |
|---|---|---|
| only someone with a grievance can call out | holds | the offer requires a dispute (`verb_table.yaml`, `challenge`) |
| the challenged can accept or not, and refusing is noticed | holds by test, not seen in data | `test_vm_s1_d_grievance.py` declined-challenge cases pass; declining is a belief, not a logged event, so the runs cannot show it |
| the better fighter usually wins | holds | 200 forced blood duels each: skill 3 v 3, 59% to 41%; 5 v 3, 77/23; 7 v 1, 94/6. Weapon and armour also matter (600 fights each: sword v bare hands 97/3; heavy v light armour 92/7) |
| first blood ends a first-blood duel | **fails** | F1 |
| first blood and yield never kill | holds in the snapshot, not on main | forced: 0 deaths in 1,200 fights; main still has a roll that can kill (`fixtures.py`, `mortal_wound_ob` yield 2, blood 1) |
| a wound matters and heals | partly | F2, F3; named people mend 50 of 1,000 a season up to their ceiling (`matter.py:1296-1308`) |
| the duel matters afterwards | partly | the grievance is settled both ways (`effects_combat.py:184-194`); F4 |
| a person can attack someone | partly | F5 |

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Combat F1: "first blood" is not first blood | vertical | premise, E | weakens play | A duel agreed to first blood goes on after the first cut and often ends with a man on the ground | In all saved runs, 184 of 339 decided-or-undecided duels ended with the loser felled and then "spared", 149 yielded, 6 undecided. Forced, 60 random pairs, 10 fights each: 35% felled under first blood; 68% felled under "fight until one yields" (capture, self-defence, warrant). After each wounding round each cut man rolls to fight on (`wrapper.py`, `settle_round`). The engine's own setting states the aim "a duel to first blood usually ends at first blood", above nine in ten (`modules/combat/config.py`, comment above `YIELD_OB`); I got 93% only with attributes stripped. Same code on main | Argument, War | no: the stated aim already answers it |
| Combat F2: duels maim the cast | horizontal, bottom-up | premise, R | breaks play | A few seasons in, most of the court can do two things a season instead of five, and stays so | A felled and spared man is left at 1 health of 1,000 and then takes a lasting mark that lowers his ceiling to 499 or 99. Seed 0 after 16 seasons: 35 of 40 living named people have fought, 20 of them have ceiling 99; the 8 who never fought are all at 1,000. All 56 ceiling cuts came from duels. Seed 1 after 8 seasons: 4 of 23 fighters at 99; seed 2: 11 of 29. A ceiling of 99 costs 3 of 5 actions (`decision/budget.py:56`). About a quarter of duel entries were by someone already at a tenth of health or less. Same mark code on main | How characters choose, Offices, every slice that needs people to act | **yes:** should a duel that cannot kill be able to cripple for life? Keep it: the cast wears out from duelling. Drop the mark for yield and first-blood fights: duels become a safe way to settle quarrels |
| Combat F3: the lasting mark does not touch fighting or any roll | lateral | S, R | weakens play | A man maimed for life fights and argues as well as ever, but does fewer things; a man merely cut yesterday fights worse | The wound penalty counts health lost below the person's own ceiling (`sigma.py:490-495`); the action count counts health lost below 1,000. Forced, same pair, 1,000 fights: healthy wins 50.4%; at 99 with ceiling 99, 50.4%; at 99 with ceiling 1,000, 27.6%. Same line on main | Dice, How characters choose | no: one injury should read the same way in both places |
| Combat F4: winning earns little | vertical, diagonal | premise, R | weakens play | After a duel the quarrel is closed whoever won; the winner gains no standing, office or claim | The forgiveness mark goes both ways for every party left standing (`effects_combat.py:184-194`). The only readers of who gave way are two judgement cells for onlookers, on the yielder (`rosters.yaml: deed:duel.yielded`, +0.4 and +0.3), and both read as mild credit. Nothing reads "prevailed". Both fighters gain a rank in arms | Bonds, Offices | **yes:** should the outcome of a duel decide anything besides wounds? If yes, naming the stake in the challenge is a design task |
| Combat F5: attacks are launched at people who are not there | lateral | premise, S | small | Someone tries to strike an enemy who is in another town, and the attempt is turned down | All saved runs: 12 of 16 refused `fight` attempts examined and counted were refused with the target not with the attacker (world's reading at resolution); all 12 were grudge ("enmity") attacks. Only 4 fights in all runs did harm. Cause (stale belief or no check at the offer) not established | Places, How characters choose | no |
| Combat F6: resisting arrest involves no violence | vertical | premise | small | "The arrest was resisted" means a lost roll; nobody draws a blade | `verb_table.yaml`, `arrest`: contests "a standing"; Failure writes nothing and emits `arrest.resisted`. Read only, not forced | Law and courts | yes, with question (a) below |

### The extra questions for F

**(a) Should "yield and first blood never kill" also cover resisted arrest and self-defence?** It already covers what can
be fought. Taking a man by force (`capture`) is fought until someone yields, so it never kills. Resisting `arrest` is not a
fight at all (F6). A `fight` under a warrant ("crime") or in "defence" is also until yield. Two things to know: "defence" in
the code means striking back in a later season at someone seen attacking you, not the moment of being attacked; and someone
attacked out of hatred or in war is fighting to the death whatever he wishes, and may kill the attacker. So the only open
choice is whether a resisted arrest should become a fight. If it does, it would be a yield fight and could maim (F2).

**(b) A man killed on day 6 went on choosing acts to day 18: why?** Everyone chooses once for a whole stretch of days, then
the days are played one by one (`loop/driver.py`, `season`). His later acts were already chosen. All 12 were turned away as
`act.ineligible` when their day came and changed nothing; acts others aimed at him were also refused or lapsed. Checked in
DuchyStarved season 2. **Holds.** The only trace is a log line per turned-away act.

## Slice 2: dice, odds and shared foundations

**Premise.** Every uncertain act is rolled the same way: more skill means better odds, a harder task worse odds, results
come in grades, and the odds shown are the odds rolled.

**Verdict: holds.** One problem of balance (D1) and one side rule that bypasses the method (D2).

Resolution diagnostic, run against the one engine (`dice_engine.py`, `sigma_leverage.py`):

| property | result |
|---|---|
| P-i the player can read the odds | holds for one figure: the play screen prints the chance he believes (`play_surface.py:311`). Whether a player needs the named helps and hindrances was not judged |
| P-ii a given advantage is worth the same at every skill | holds in the shared roll and in personal combat; one exception, D2 |
| P-iii no extreme breaks it | holds: rolled pools ran from 7 to 18 dice in 1,963 rolls, never near the one-die floor; no caller uses the uncapped or display-only forms |
| P-iv graded results | holds: one four-grade ladder, `degree_from_net`; combat only renames the labels |
| P-v one engine | holds for the season's rolls, personal combat and the field's named draws (searched every caller) |

Checks that the shown odds are the rolled odds: the formula against 200,000 sampled rolls at three difficulties agreed
within 0.3 points; over two seasons the rolls actually dealt matched it (seed 1: 1,788 rolls, 56.1% failures expected,
56.3% seen; seed 0: 56.2% expected, 59.1% seen, not repeated on seed 1). The 859 dice tests pass. The dice can be re-seeded
on an already built world (`world.world_seed`), so lead 1 ("no way to re-run with different chance") is not a fault of the
game.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| Dice D1: several common acts almost always fail | top-down | R, E | weakens play | Swearing someone in, offering a tie or tending the hurt fails four or five times in six | Seed 0, two seasons, chance of a clean success as computed for each roll: `oblige` 10% (156 rolls), `tie` 11% (20; three quarters under 10%), `tend` 11% (24), `conspire` 13% (113), `interview` 18% (41). Each difficulty is a base of 2.4, plus 0.8, plus the other person's skill, plus the gap in rank (for `tend`, plus the wound), against about 4 expected from 10 dice | Bonds, Places, Orders, How characters choose | **yes:** are these meant to be long shots? Keep: ties, oaths and healing stay rare. Ease: more of them happen and the world changes faster |
| Dice D2: a hearing takes points straight off the roll | lateral | S | small | A speaker's ploy or wandering costs a weak speaker more than a strong one | `modules/social_contest/proceeding.py:650`: two fixed amounts are subtracted from the result, not scaled to the pool like every other help or hindrance. Read in code only, its size not measured. It belongs to the social-contest slice | Argument and social contest | no |

Skill moves the odds as expected: at difficulty 4, success is 15% with 7 dice, 35% with 10, 58% with 14.

## Directions

(to follow, with the NERS reviewer's scores)
