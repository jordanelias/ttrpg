# Audit G: "How characters choose" and "Time, turn order, world setup, ending"

Game code audited: commit 99fcb21e (branch `claude/audit-data-1798254000`). Audit only; nothing was changed.

## Premise sentences (written before reading the choosing or time code)

**How characters choose.** "Each season, every person picks what to do from the things open to someone in their position,
and what they pick follows from what they know, what they want (their goals), how they feel about the people involved, and
who they are, so that two different people, or one person after different news, act differently for reasons a player can follow."

**Time, turn order, world setup, ending.** "The world starts as a believable realm, time moves forward in seasons in which
everyone gets their turn on equal terms, what happens earlier is felt later, the game keeps running at a playable pace,
and it can come to an end that someone has won or lost."

## Results

# Slice 1: How characters choose

**Verdict on the premise: half true.** What a person knows and how they feel about the people involved clearly steer what they
do, and swapping people's characters changes the season more than chance does. What they **want** (their goals) barely steers
anything, and most choices after the first one in a stretch are settled by the random draw.

Checked on 99fcb21e; the settings and lines named below read the same on `origin/main` (cfdf0bdd).

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| choosing | top-down | premise, R | weakens play | A lord, spy or priest with a stated aim behaves much like the same person with no aim. | Fresh seed 0 season 1: removing the goal weight moves the odds of a first pick by 0.007 on average (feelings 0.505, occasion 0.474, character 0.082); 0.082 even on the questions the goal itself raised. Re-running that season with goal and office weights off changes 5% of what people do; with every goal commitment removed, 19%; merely re-rolling the choice dice, 22 to 27%. A goal's own question is one question among many and ranks below any news about one's own holdings (`queries/world_q.py::attention_key`), and only one is answered at a time (`question_aggregation_rule: first`): 2,302 of 57,565 scenes came from a goal, and a goal weight appears in 181 scenes' deciding reasons. | bonds and factions, war, offices | Yes. Either goals get a turn of their own and weight comparable to feelings (characters pursue plans; they answer news less), or goals stay a light touch (a player should then not expect characters to pursue aims). |
| choosing | horizontal | premise, R | weakens play | Much of a person's season looks arbitrary: after the first thing, the rest is often whatever came up. | Across seeds 0 to 3, the recorded deciding reason is "the draw" for 50% of the first scene a person forms in a stretch and 72% of later ones (`Scene.decided`, `decision/choose.py::deciding_term`). "The draw" covers both an exact tie and chance overruling a small lead. | all | No |
| choosing | lateral | R | small | Who someone is matters less to their first move than whom it concerns and what just happened. | Same odds measurement: character (their fifteen pursuits) shifts the first pick by 0.08 on average and by nothing in the middle case; feelings and occasion by about 0.5 each. In the other direction, shuffling characters between people changes 39% of acts against 22 to 27% for new dice, so character does count over a whole season. | bonds | No |

**Lead 1 (no way to re-run with different chance):** not observed. `boot/chooser.py::chooser(draw_seed=…)` re-rolls the choices
alone, and was used above (the fight and contest dice still follow the world's seed).
**Lead 3 (a goal tips a choice about as much as chance):** observed, and if anything understated (above).
**Lead 9 (a visit offered to someone already found absent):** looked for; 25 of 428 missed approaches repeat within the season,
which a later return could explain. Not reported.

**Extra question G1, does a goal make a visible difference?** Hardly. See the first row.

# Slice 2: Time, turn order, world setup, ending

**Verdict on the premise: it does not hold.** Time passes, turn order is even-handed and repeatable, and earlier events are
felt later. But the game cannot in practice be won, one player character has "won" before the first turn, and a season takes
minutes and grows slower.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| time and ending | top-down | premise, R | breaks play | Choose to play Duke Magnus Vaynard and the game is over, "won", before the first turn. | `scenarios.run('life', 0, 8, person=Magnus Vaynard)` returns ending `fulfilled`, kind `won`, 0 seasons; same on 99fcb21e and cfdf0bdd. His aim "Varfell holds Oastad, its gate to Askeheim" (`goals.yaml:366`) is already true when the world is built. He is the only one of 46 named people for whom that is so (seeds 0 and 1). | world setup, bonds | No: a game won before it starts cannot be intended. Which aim he should have instead is content. |
| time and ending | bottom-up, vertical | premise, R, S | breaks play | A faction can take every town in a province and the province still belongs to its old lord, so conquest never brings the one victory closer. | Victory needs every settled province under one faction (`rosters.yaml: endings`), read from the hold on the province or above it, never from its towns (`queries/world_q.py::_ending_selected`). Forced on the built world: giving the King both towns of a Hafenmark province leaves the province Hafenmark's. In seeds 0 to 2 and two stress runs (39 season-runs) no province passed from one faction to another; towns were seized (11 in seed 0); of 9 tries to seize a province 3 succeeded, each re-taking one nobody held. | war, offices | Yes. Either a province follows whoever holds its towns (conquest builds toward victory), or the province title must be taken separately (then something must make that possible against a sitting holder). |
| time and ending | horizontal | premise, R | breaks play | Sixteen seasons on, the map's provinces are divided as at the start and no ending is near. | No ending reached in any run. A victory also requires no war, civil war, famine or occupation anywhere for two seasons; seed 0 has a civil war and a foreign war standing in all 16 seasons, and famine from season 4. `tests/test_accord.py` shows the rule does fire in a hand-built world. | peace (C), food, war | Covered by the row above and by the peace audit. |
