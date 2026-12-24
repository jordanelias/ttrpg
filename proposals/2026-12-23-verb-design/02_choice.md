# How characters choose what to do

## Status: PROPOSED. Merging this ratifies nothing; every item is held back. No game code changes.

Code read at main `806545a9`, under `engine/season/`. *Natural* = the saved three-seed, four-season runs (4,246 acts, about 2,050 decisions by named people). *Trial* = runs made for this part (patched in memory; scripts not committed). Weights are drafts for the owner to correct. "Offered" means the act reached the person's list of options.

**This part is the one owner of choice.** Section 2.9 says, for each choice change families A, B and C proposed, whether it is taken, changed or overruled.

## 0. The short answer

1. **Most never-chosen verbs lack a reason, not a chance.** A person who holds the situation is offered the act and ranks it 4 to 10 points behind acts that have a reason. Chance moves about a tenth of a point.
2. **The first repairs are data rows, but only where the prompt behind the row means what it says.** Several prompts are too wide today. A row on a wide prompt buys acts without a reason.
3. **About a third of refused acts could be declined beforehand from what the person already holds.** The largest single waste, moves refused at a closed gate, could not.
4. **Personality barely chooses.** That is a decision for the owner (`00_head.md`), and it should wait until the prompts are right.

## 1. How a choice is made today

A season has five laps. In each lap, each person who has something to consider goes through these steps.

1. **What is on my mind?** News that reached them, questions put to them and their standing goals become questions (`queries/world_q.py::questions_for`). They are sorted: a sitting they must judge, then news touching their own goals, then their own land and duties, then deeds they feel strongly about, then the goal itself, then the rest (`world_q.py::attention_key`).
2. **Only the first question is considered** (`decision/questions.py::aggregate_questions`; ruled 2026-10-12 to stay so). But their *standing circumstances* are pinned to that first question whatever it is about: a seat is empty, an order waits, a building here is worn. There are 70 kinds of pinned circumstance, each with a name.
3. **What could I do about it?** Every verb is tried against the people, places and papers on that question (`decision/options.py::opening_set`). A verb is left out if their office does not allow it, if nothing on the question suits it, or if they *know* it would fail. Not knowing is not a reason to leave it out. A named person ranks a median of 206 options, at most 2,980.
4. **How much do I want each?** Six amounts are added (`decision/choose.py::score_terms`):

| part | in plain words | size in play |
|---|---|---|
| regard | how I feel about whom or what it touches | up to 50; typically 1 to 20 |
| occasion | a pinned circumstance this act answers | 9 as a rule; 12 for six verbs; 4 for a grievance petition |
| fit | the right person for the seat (`confer` only) | up to 6 |
| pursuit | does it suit my character | mostly within 0.25 |
| aim | does it serve my goal | mostly within 0.3 |
| duty | is it my office's business | mostly within 0.2 |

   Each is multiplied by the chance they believe they have, and halved at most if they remember being refused.
5. **A little chance** is added (`choice_temperature` 0.1) and the options are ranked. The same chance draw is kept all season.
6. **Do the top few.** The top three acts that fit together become one scene, and it is played. The rest is forgotten. Next lap they think again with what they have since learned (`loop/deliberate.py::deliberate`).
7. **If refused**, that same act on that same target is closed until they hear news of the target, or the season ends.

**What decides, measured.** Of 4,246 acts, 1,953 were settled mainly by regard, 691 by occasion, 14 by pursuit or aim, and 1,588 had no part above half a point. Of those last, 1,186 are groups of common people, mostly migrating. Taking a part away from the recorded scores changes this share of a named person's first choices: regard 63%, occasion 31%, pursuit 10%, aim 5%, duty 1.5%. (Arithmetic on recorded scores, not a replay.)

## 2. The shared defects

Runs quoted here: two seasons played on from the saved season-2 worlds, patched in memory. The unpatched run reproduced the natural world hash at all three seeds. "Chance" is the same run with only the chance draws changed (two redraws a seed).

### 2.1 Reasons reach only the verbs on a list
- **Defect.** A pinned circumstance gives a reason only if `rosters.yaml: occasion_answers` lists the verb that answers it. Of 70 named circumstances, 19 have a row. A row is worth 9 points or more; character, goal and duty together seldom reach 1. An unlisted verb therefore loses to every listed one and to anything touching a liked or hated person.
- **Evidence.** With the occasion weight at 0, eight verbs vanish at both seeds tried (part 11). Restoring five rows did the reverse:

| 2 seasons | seed 0 | seed 1 | seed 2 | in 6 chance redraws |
|---|---|---|---|---|
| `restore` tried (mended) | 6 (3) | 15 (8) | 30 (12) | 0 |
| `convene` | 0 | 0 | 1 | 0 |
| six army orders | 5 | 1 | 3 | 0 |
| `determine`, `revoke` | 0 | 0 | 0 | 0 |
| other verbs down by 6 or more | none | `argue` -8 | none | up to 5 in one redraw |

- **Owner and change.** Data rows (S each), under ED-FA-0057. Row by row in 2.9. No score code.
- **Watch.** Rule D-6 (`rosters.yaml:5673`) says a prompt may have a row only if its names come from the person's own knowledge or ties. It names `matters_awaiting`, `recalls` and `detainees_held` as failing that. Each needs its prompt corrected, or a recorded exception as `challenge` and `works` have. Rule D-8 forbids a row where regard already pays (a dispute, a plot target): obeyed below.
- **Shifts.** Each row takes scenes from something. `aggrieved` at the common worth cut resistance from 36 to 8 at seed 1 (ED-WR-0025).
- **Proved wrong by:** `restore` at 0 in any seed with a worn building known beside someone.

### 2.2 People try what they already know, or can see of themselves, is impossible
- **Defect.** `opening_set` leaves an act out only on a held claim that contradicts it, as Layer 1 requires (`04_CODE_ARCHITECTURE.md` §C.3: "not known-false from the person's own claims"). For someone they know and believe elsewhere or absent it already does (B11.69, B11.84). Three things slip through: someone they have only heard of and have already found absent; a levy for which they hold no council vote; joining a faction that never admitted them.
- **Evidence.** 303 of 1,482 refusals were knowable beforehand. Another 151 interviews were aimed at someone never sighted. *Trial*, declining those three:

| refused acts, 2 seasons | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| unpatched | 261 | 208 | 199 |
| chance redraws | 257, 258 | 210, 208 | 189, 199 |
| with the three declines (and the 2.1 rows) | 175 | 149 | 157 |
| with the three declines alone | 181 | 149 | 163 |

  The number of acts barely changed: the scenes went to other acts. `interview` refusals fell 54 to 10 and 21 to 2 at seeds 0 and 1.
- **Owner and change.** `decision/options.py::opening_set`, the B11.69 block: drop a referent the actor's newest own `absent` claim names, whether or not `known_persons` holds them. S. The levy: `world_q.py::larders_to_requisition`, S. The faction: a decline on the person's own ledger, S.
- **Never sighted.** Nothing they hold says a meeting is impossible, so the act still forms once; the refusal is what they learn from [UNVERIFIED: read from `loop/witness.py` and the B11.69 block, not run]. They travel to someone only when they have heard where that person is (`world_q.whereabouts_named` gives `move` a place; built).
- **The trial overstates this.** It also declined people never sighted, which §C.3 does not allow, and its faction test read the world. The rule as now worded was not run, so it saves fewer refusals than the table shows.
- **Trap.** Today a lord learns that a council must vote *by being refused a levy* (`world_q.rungs_lacking` reads that refusal). Declining the levy first would silence the council prompt. Before or with this change, `rungs_lacking` must read "larders in my charge for which I hold no vote" from the person's own papers. M.
- **Proved wrong by:** refusals for absence above a tenth of face-to-face attempts; or no council prompt left after a year.

### 2.3 A refusal teaches nothing that lasts
- **Defect.** Some reasons for a refusal are never stored as beliefs (a closed gate is one: `data/requires.py::WORLD_ONLY_STEMS`; deliberate, since a stale belief would open or shut a court). There the person learns only "I was refused". The bar on retrying is wiped every season (`loop/driver.py:346`), and what remains halves the act's worth. A full town is stored as a belief.
- **Evidence.** 387 of 538 retries followed a refusal that named no reason; 211 were `migrate`, 175 of them at a closed gate and 36 at a full town. Why those 36 retried despite the stored belief was not traced. Halving cannot work there: a group of common people has a median of **one** option, so whatever its worth, it wins. *Trial*, keeping the bar across the year: `migrate` refusals 86 to 55 (seed 1) and 81 to 65 (seed 2), against 74 to 89 in chance redraws; almost nothing else moved.
- **Change.** Do not store the reasons. Extend `loop/deliberate.py::_closed_by_refusal` to read the person's own refusal claim (`person_q.refused_before` already does): closed until news of the place or the claim has faded. Edit, M. Reading the ledger, rather than keeping the loop's scratch table, survives saving. Fading keeps the retry H-456 intends, and nobody is ever stuck.
- **Shifts.** One in five to ten migrations. Smaller in effect than `uprooted` (2.9), which removes the reasonless ones.
- **Proved wrong by:** a group refused at a gate that later opens, hears of it, and still does not try.

### 2.4 Only the first question forms acts
- **Not the main cause.** Ruled to stay (H-207 (A)). Pinned circumstances already ride on the first question, so a verb does not need its own question; it needs to be pinned. Answering every question changed no more than chance (part 11).
- **What it does stop:** verbs that need an ordinary subject of a *later* question: `reconstruct`, `capture`, replies to `interview`. Fix by pinning (`concludable`) or by rank (`asked`). S to M.

### 2.5 One scene a lap; the rest forgotten
- **Leave.** Three scenes a lap was within chance in part 11, and people do about one act per decision because a scene holds acts that fit together. The unplayed ranking is re-made next lap from newer knowledge, which is right. Turns and slots belong to TIME.

### 2.6 Regard counts where it is no reason
- **Defect.** 62 of 75 verbs never declare whether liking their subject should draw or repel. The loader then says "draw" unless the act is a contest against the subject (`data/verbs.py:1101`). So people `survey` those they like and take a false identity "about" a friend: regard decided 56 of 90 `conceal` and 36 of 42 `survey`.
- **Change.** `verb_table.yaml`: `regard_sign: 0` on `conceal` and `survey`, `forgive`'s precedent. Data, S. H-337 read `conceal` and found no *hostile* sense; it did not consider "none".
- **Leave** `utter` and `create_record`: speaking or writing of those one cares about is a reason.
- **Proved wrong by:** `survey` by stewards and rivals not rising as a share of all `survey`.

### 2.7 Some proud people attend only to themselves
- **Defect.** Regard for oneself is the sum of one's own deeds and can pass 25 (`decision/choose.py::_stance_arm`, note CP-T05-02). In 89 of 2,047 decisions, spread over 14 people, the first pick was about oneself for that reason; 56 were tending one's own wounds, the rest training, writing and talking about oneself.
- **Evidence.** At seed 1 the king had a waiting case, with the row in place. `convene` ranked 331st; training himself was worth about 30.
- **Change.** In `_stance_arm`, an act whose subject is the actor scores no regard, except where the question itself is about them: a wound of theirs (`wounded`), or a matter docketed against them, where answering for oneself is kept on purpose (`speak`, `subject_may_be_self`). Edit, S. It reverses a choice written as a note in the code (CP-T05-02), so it is listed in `00_head.md` for the owner to overrule.
- **Proved wrong by:** wounded people ceasing to tend themselves, or an accused no longer speaking to their own case.

### 2.8 A row that can never pay
`lead` lists `reconstruct`, but `lead` names deeds whose doer is *unknown* and `reconstruct` forms only where the doer is named. Remove it from that row when `concludable` lands. Data, S. Read, not run.

### 2.9 The families' choice proposals: one owner

| proposal | decision |
|---|---|
| **A** `matter` → `convene`, only there | **Take**, after `matters_awaiting` returns persons' cases only. I ran that correction: sittings were called at seed 2 only, one of them by the guild leader, who sits on no bench (A saw the same); so also require the seat to be on the bench or above it. D-6: the ids are already gated on the lord having heard of the docketing; record it. |
| **A** `party` → `determine`, only there, and only where the judge may rule | **Take.** Not reached in my runs. |
| **A** `recall` → `revoke` | **Take the row on the prompt as it stands (defiance); ED-FA-0057 allows a new occasion, not a scoring term written for `revoke`. Do not widen the prompt to a wrong held.** Rule D-8 (`rosters.yaml:5672`) bars a row for a ground that liking already pays, and it pays here: `revoke` is contested against the holder, so a grudge already raises it. `recalls` reads the world, so its row needs a recorded exception under D-6, as `challenge` and `works` have. It asks three known refusals today and the most seen is two; since ED-FA-0059, one should be enough (`03`, a draft value), with ignored orders counted. Not a special case under H-207 (A). A trial of the widened prompt had one duchess try it once; that is not proposed. |
| **A** `writ` adds `construe` | **Take.** Since ruled (ED-FA-0059): regard toward the issuer also decides between obeying and defying, on top of the shared occasion; the design is in `03`, `evade / defy`. |
| **A** `detainee` → `interrogate` | **Hold** until custody exists. |
| **A** people an act is done to always notice it; warrant text reaches its officer | **Not choice; A keeps both.** I depend on them: a lord cannot recall for a defiance never heard of. News also lifts the bar in 2.3. |
| **B** act only on people believed present | **Take, as one rule for every `with` row** (2.2). This revises B11.69, which kept strangers on purpose. |
| **B** `asked` goes first and is a reason to `tell` or `lie` | **Take both.** Pin only until answered. Silence is the third answer and needs no verb. |
| **B** `concludable` → `reconstruct` | **Take the row; overrule the re-ranking.** A pinned item forms on the first question whatever that is, so it need not be the first question. Pin the deed under its own class and list `reconstruct` in `class_sourced`. M, not L. |
| **B** "a wrong to oneself goes ahead of routine news" | **Overrule for now.** Deeds one feels strongly about already have a tier. |
| **B** what counts as news (`said_of`, `lie_said_of`) | **B keeps it.** It is what is said, not which verb. One rule from me: with nothing to say, the telling is not offered. |
| **B** `conceal` only with something to hide | **Take**, with 2.6. |
| **B** `commit` declined unless admitted; wish becomes a petition | **Take.** Land the petition route in the same change, or joining simply disappears. |
| **B** seat with no sworn person → `retain` | **Take, last**, after its presence rule. It ends when someone is sworn, so it is a real situation. |
| **B** amends → `forgive` | **Take the idea; not designed enough to land.** It must name which events are amends. |
| **B** `seize` prompt | **Take, after** warrants are told apart from errands. |
| **C** `fabric` → `restore`, `work` | **Take for `restore`** (2.1). Leave `work` out until run: it already has a row worth 12. |
| **C** `record` → six army orders | **Take, on trial.** Holding an army's paper is a possession, not a situation, and the filter (`army_asks`) declines only what the commander knows is not needed. In my runs: 9 tries, 4 done, 3 lost, 2 refused. If refusals pass a third, pin only what the commander's own paper shows is needed. |
| **C** `front` → `marshal`, `surrender` | **Take after** C's repair of the front itself. |
| **C** `home_away` → `move` | **Change.** An officer posted away has no reason to go home. Exclude anyone under an unanswered order; draft worth 2 steps, not 4.5. Not run. |
| **C** `uprooted` → `migrate`, only then | **Take, alone, last.** It removes most of a quarter of all acts, so every count and pin moves. |
| **C** levy only with a council's vote | **Take, with the trap in 2.2.** |
| **C** `train` stamp of people standing by | **Overrule: redundant.** The presence rule does it. Most of `train`'s refusals (63 of 82) are an earlier step of the same scene failing, which is not a choice fault. |
| **C** no row for `raze` | **Agree.** |

## 3. Each verb: one cause, one remedy

### The 27 never chosen

**The situation never arises (8).** No choice change helps; a reason must not be invented.

| verb | what is missing | fix upstream |
|---|---|---|
| `determine` | no sitting has been held | `convene`; then the `party` row |
| `speak` | no sitting has been held | `convene`; then those with a claim about the case already have it before them |
| `succeed` | no titled seat fell empty in 12 seasons | none needed; its row exists. Deaths, `revoke`, a plot's end |
| `pardon` | nobody is in custody or exile | `determine` with sentences that restrain (A) |
| `interrogate` | no prisoners | `arrest`, `capture` |
| `arrest` | one warrant in 12 seasons; the two offers were errands misread as warrants, and disliked | `warrant`, heard by its officer (A). Its row exists |
| `capture` | needs war, a warrant or a crime about someone present | war and `warrant`; the act already forms when that is on the first question. One chance redraw (seed 0) had it tried |
| `construe` | one order that reads otherwise, never known to its holder | `issue` (7 in 12 seasons); then the `writ` row |

**It arises and cannot be known (3).**

| verb | what is unknown | fix |
|---|---|---|
| `sabotage` | who holds the place: 126 cases, 1 known | who learns a place's holder (C, upstream need 1). No row: regard already pays (D-8) |
| `marshal` | that a front exists: 20 cases, 1 known | C's front repair; then the `front` row |
| `seize` | that a paper is wanted: 8 cases, 1 known | the officer hears the warrant; then the seize prompt |

**Known, and not offered (1).** `reconstruct`: 97 cases, 0 on the first question. Pin `concludable` (2.4).

**Offered, without enough reason (10).**

| verb | evidence | remedy |
|---|---|---|
| `restore` | 45 cases, 44 known, 416 offers, 8.0 points short | `fabric` row. **Shown to work** (2.1). The "regression" is this: its only paying prompt is damage heard of that very lap |
| `convene` | 34 cases; 11 with a matter waiting | `matter` row. Works at seed 2; blocked by 2.7 at seed 1 |
| `revoke` | 12 seats with every clause met in 9; 8.4 short; the prompt named nobody | `recall` row on the defiance prompt, fed by counting ignored orders (2.9). It may stay rare; if so H-1222 stays open, and widening the ground means amending D-8 |
| `retain` | 192 offers, 8.6 short | presence rule, then the unsworn-seat row |
| `recruit`, `form_unit`, `assign_troops`, `disband_unit`, `discharge_troops`, `order_unit` | 105 offers each, 9.1 short | `record` row, on trial |

**Rightly rare; leave alone (2).** `raze` (2 queued; chance alone brings it in 1 redraw of 3) and `destroy_record` (191 offers, 1.3 short; it appeared in 2 of my 6 redraws). When someone holds a paper that harms them, `destroy_record` is already near the top.

**Held (3).** `craft`: withheld by a switch, and only one site exists; C's change to its sites comes before the switch. `thread_read`, `knot`: threadwork is held.

### Chosen once to a few times

| verb | tried | one cause | remedy |
|---|---|---|---|
| `fight` | 1 | situation is rare by design | leave |
| `surrender` | 1 | no sieges | C's siege repair |
| `carry` | 1 | the docket already took the paper | A's court-finding fix; reason is an ignored petition |
| `warrant` | 1 | few docketed cases before the right seat | `open_case`, `petition`; row exists |
| `exchange` | 2 | never succeeds; the other side is not asked | C's repair before any row |
| `accept` | 2 | few challenges heard | `challenge`; row exists |
| `forgive` | 3 | no occasion of amends; no regard term by design | the amends row, once designed |
| `give` | 3 | papers not addressed to anyone | B's addressed accounts |
| `declare` | 5 | mostly by people who may not | A's head-only gate; expect fewer |
| `issue` | 7 | little to order | Content's order kinds |

### Chosen often, for poor reasons

`migrate` (1,102): only option for most groups; `uprooted`, then 2.3. `requisition` (186, 160 without a vote): 2.2. `interview`, `tie`, `argue`, `train`: presence (2.2). `commit` (45 of 50 refused): 2.2 plus a petition. `conceal`, `survey`: 2.6. `tend`: 84 refused for want of food, of which 39 knew the store was short; decline on the person's own claim about the larder where they stand, S, not run.

## 4. How to check a proposal about choice

Three tests in order; stop at the first failure.

1. **A matched pair, one season.** In one saved world, take two people of the same office and place. Give one the situation, the knowledge of it and the motive; leave the other without exactly one. Compare the act's rank and its gap to third place, not only whether it was chosen. Pass: the first ranks it in the top three, the second does not. Repeat dropping the situation, the knowledge, the motive. `Then give two people with opposite characters the same situation: do they differ?
2. **A realm replay against chance.** The same saved world, two seasons, three seeds, with and without the change, and at least three redraws of chance without it. **One verb appearing is not evidence:** with nothing changed, three to five appear and up to four vanish (part 11). Pass: the act appears in at least two seeds and in no redraw, or its count lies outside the redraws' range; and each actor held the reason.
3. **What it crowds out.** List every verb whose count leaves the redraws' range. A loss is acceptable only if the lost acts had no reason. Also count refusals: an added act that is mostly refused has failed RESTRAINT.

Land one row at a time. The 9-point rows compete with each other, and a joint run hides which displaced which. Section 2.1 ran five together, so it shows that `restore` works and does **not** clear the others.

## 5. What depends on the two parallel proposals (both PROPOSED)

- **TIME** (`origin/claude/quirky-davinci-5ti0g2`, `proposals/2026-12-23-season-time-model_part2.md`). Owns how many scenes and pieces of writing a person gets; I set none.
  - Jordan's position since (2026-12-24, "I think"): time is counted in days with travel, and a count applies only to administrative acts that are not orders. A revised model is not drafted, and it will say which verbs are orders.
  - RULED R1 (writing takes no scene slot): `convene`, `issue`, `warrant`, `petition` and army orders stop competing with face-to-face acts. That may cure the king's case without 2.7. **Re-measure every weight after it lands.**
  - R3 (seat holders get more room to answer callers): the `asked` row must feed it.
  - "Proposing a refused scene costs nothing" (Jordan's position, not a ruling) makes 2.2 and 2.3 more needed.
  - The bar in 2.3 lasts by news and fading, not by turn or lap, so it carries over to days.
- **CONTENT** (`origin/claude/hopeful-heisenberg-8v2k8d`, `proposals/2026-12-23-content-and-events/`). Its occasions enter as rows, as here. Its step 0 (errand told apart from warrant) is designed here (`03`, shared cause 7) and comes before my `seize` and `arrest` lines. Its tables are drafts. Its `dearth` row must not also pay where `larder`, `needy` or `complaint` does; only the first match counts today (`choose.py::occasion_of`), so order would silently decide. Its aims (step 4) are the proper route to DIFFERENCE by goal.

## 6. Not verified

- All runs are two seasons at three seeds, or one season for a widened `recall` prompt that is not proposed. They show direction, not rates. No test suite was run.
- Not run: `asked`, `concludable`, `front`, `home_away`, `uprooted`, `conceal` narrowed, `retain`, `forgive`, `regard_sign: 0`, self-regard, the trap in 2.2, and `party` in effect (no sitting fired).
- The `recall` row on the defiance prompt alone was not run. Seed 0's `matter` row called no sitting; I did not trace why.
- The refusal bar was run at seeds 1 and 2, by keeping the loop's table, not by reading the ledger as proposed.
- The first-choice shares in section 1 re-weigh recorded scores; they do not replay the world.
- [UNVERIFIED] whether the self-regard note (CP-T05-02) was ever ruled; no ledger row ruling it was found.
