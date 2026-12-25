# Next steps toward the nine requirements: the game as it runs on 25 December

## Status: PROPOSED (2026-12-25). Lane: IN. Reference only (CLAUDE.md §0.05). It builds nothing, changes no code, and does not replace the active plan; adopting any of it is Jordan's or the coordinating session's act.

Written at Jordan's request, relayed by the coordinating session: assess the state of the game across all sessions
and say what to do next to reach the nine requirements (`engine/season/requirements.yaml`).

**How to read the evidence.** *Ran* means I ran it on `main` at `b13c5e1b` (the tip after pull request 888) on
25 December, Python 3.11, and the figure is from that run. *Ran, spine* means the ninety-day branch
`claude/days-spine` at `9df45413`. *Reported* means another session's figure that I did not re-run. What I did not
run or read is listed in §6.

---

## Summary

**The season loop runs, and it is not yet a game.** I ran every command recorded for the nine requirements. Today
requirements 2 and 7 hold outright (7 is stored as partial). 3 and 9 hold in behaviour, each with one command red
on a stored hash nobody re-recorded. 4 holds in part. 5 does not hold, though one of its three conditions now does.
1, 6 and 8 cannot be read in full: the instrument that five conditions rest on (`corpus_run`) now stops with an
error after an hour, on one authored case in which the game refuses to carry a petition. Three conditions stored as
failing hold today (5.c, 7.c, 7.d). The stored rows are a week and well over a hundred merges old, and are wrong in
both directions.

**What a player would meet.** Four seasons at seed 0 on `main`: five wars are declared in the first season, a
sixth in the second, and none ends; armies mostly march into places nobody defends (29 unopposed fields against 17 fought); nobody dies, in
war or famine; no court case is opened; no council sits; no lord is dismissed; 26 of the 36 peopled settlements are
starving by the fourth season while the realm holds more grain than a season's need; and no ending can be reached,
because the famine and the wars are each a standing trouble and nothing closes either. A second seed gives the same
famine (26 of 35) with one war. Seated as the King, a player is shown 1,275 options at the first decision of a
season and 2,810 at each later one, named by internal identifiers.

**The cause, in one sentence.** A great deal was built on 24 December, each piece checked by its own builder against
its own card; the pieces mostly work alone and mostly do not connect, so the chains a game is made of (hunger to
relief, wrong to judgment, war to peace, order to dismissal, aim to act) each break at one or two links.

**What to do next, in order.** Each is described in §4 with how it is shown done.

1. **Settle `main` and take one true reading** (a day). Repair the one case that stops the requirements' main
   instrument, re-record the stale stored results once, write today's readings into the requirements file, and
   decide the ninety-day season in or out. Until then nobody can tell their
   own breakage from the backlog, and work on `main` and on the ninety-day branch is done twice.
2. **Make food move** (the largest single unblocker). A starving town beside a full granary is relieved by
   someone, and a famine can end. This unblocks the ending, the weather and harvest cards, and migration.
3. **Make one wrong reach one judgment.** A deed is charged, heard and decided in ordinary play.
4. **Make a war end.** By terms, surrender or exhaustion; and make armies that cross fight.
5. **Give every built thing a reader, or delete it.** Aims whose words change nothing, 52 empty buildings, order
   kinds and sentences nothing reads, a failed harvest nothing calls.

Steps 2, 3 and 4 can run side by side once step 1 is done. Step 5 runs alongside all of them.

**What to stop.** Stop adding verbs, buildings, people, cards and offices until steps 2 to 4 are shown in play.
Stop accepting a builder's own report as proof that a thing works: the fresh readers who predicted first and then
ran the game found what forty-five builders did not. Stop building on `main` and the ninety-day branch at once. Stop
sending Jordan questions that the rulings, the design files or the requirements already answer; of roughly forty
waiting, four need him now.

**The four decisions that are Jordan's** (§5):

1. **The ninety-day season: approve the wording, or drop it.** I recommend approving. It carries his own rulings,
   and in play it is the version in which orders are obeyed, councils are called and cases are at least attempted.
   Its costs are real: a season takes minutes, not seconds, and every stored result is re-recorded.
2. **Should the realm feed itself in an ordinary year?** Today it cannot: with no war and no bad weather it makes
   about three-quarters of the salt it eats, and its population grows while it starves. I recommend yes, so that
   hunger always has a cause a player can see and act on.
3. **Who may declare war?** Today a military officer declares on the Church in the first season, and one seed opens
   five wars before anything else has happened. I recommend only the head of a faction.
4. **Requirement 5 says every verb must be built out, and some verbs are held back by Jordan's own ruling.** Either
   the held verbs come back, or the requirement counts only verbs in the game. I recommend the second for now.

---

## 1. Where each requirement stands today

The file's stored reading is from `main` at `191d1e9d` (18 December), well over a hundred merges ago. The register
checks that each row's status agrees with its recorded conditions; it does not run them. Below, each condition was
run. "Stored" is what the file says; "today" is what the run showed.

| | stored | today | what the run showed |
|---|---|---|---|
| **1 decisions propagate** | partial | partial (1.a unreadable) | |
| 1.a the authored cases cite causes across persons | no | unreadable | `corpus_run` stops with an error after 62 minutes, on case ARC-47; see below |
| 1.b an act in the realm walks back to another person's act | yes | yes | three seeds pass; with witnessing cut, none |
| 1.c removing one person's choice changes others' acts | yes | yes | 78, 117 and 46 other acts differ at seeds 0, 1, 2; a replay differs by 0 |
| **2 decisions affect later decisions** | met | **met** | |
| 2.a withholding what is observed changes later acts | yes | yes | three seeds differ; one seed twice is identical |
| 2.b a removed choice changes acts in a later season | yes | yes | the same run as 1.c |
| **3 scene by scene** | met | met in behaviour; one command red | |
| 3.a a deposit in one lap changes a later lap | yes | yes | the three tests pass |
| 3.b a real case runs its laps | yes | yes | five laps a season, two seasons |
| 3.c a step inside a scene hangs on the step before | yes | red | six of seven tests pass; the seventh is a stored hash nobody re-recorded |
| **4 differing scales** | partial | partial | |
| 4.a each of nine seat-gated acts happens through a seat | no | no | three of nine in two of three seeds; four never (below) |
| 4.b no second driver | yes | yes | |
| 4.c1 creation, development, chronicle | yes | yes as written | the chronicle of four seasons at seed 0 is one line, about a release; it does not mention the wars or the famine |
| 4.c2 politics (`governance_spine play`) | no | no | seed 0, eight seasons: 3 orders given, 23 answers, no response to any answer, 3 seats vacated (two by death), none refilled; "closed False" |
| 4.c3 social contests (a hearing) | yes | yes as written | the same hash twice; the hearing itself ends dismissed with no exchange |
| 4.c4 battles | no | no | fields are fought; the beaten side never leaves |
| 4.c5 personal combat | no | no | a duel at seeds 0 and 1, none at seed 2 |
| 4.c6 settlements (the valley) | yes | yes as written | it runs and its test passes; under the shipped policy the valley ends "emptied, lost", all 8 of its requisitions refused for want of a licence |
| 4.c7 investigations | yes | yes | both test files pass |
| **5 all verbs built out** | not met | not met | |
| 5.a no verb never attempted or only refused (authored cases) | no | unreadable | the same command |
| 5.b every verb built out in the realm | no | no | 24, 29, 25 of 75 |
| 5.c no built-out verb has a result that writes nothing | no | **yes** | 0 at all three seeds |
| **6 goals, ambitions, convictions** | partial | partial (6.a unreadable) | |
| 6.a every candidate carries a nonzero conviction term | no | unreadable | the same command |
| 6.d leanings decide more than the roll | yes | yes, narrowly | 64, 62, 65 in a hundred, against 62, 60, 58 when everyone is given the average temperament |
| 6.e every person carries a vector of leanings | yes | yes | 100 of 100 |
| **7 memory, feeling, imperfect knowledge** | partial | **met** | |
| 7.a the chooser is handed no world | yes | yes | seven tests pass |
| 7.b two hearers read different regard | yes | yes | |
| 7.c a lost battle writes the losers' stance | no | **yes** | 21, 6 and 13 times at four seasons |
| 7.d a planted regard changes a decision | no | **yes** | the test exists and passes |
| **8 not perfectly rational** | partial | partial (8.a half read) | |
| 8.a every tie is between candidates of equal, nonzero score | unread | half read | the built-realm half ran: no tie at the top in 276 readings at any seed; the authored-case half is the same command |
| 8.b the choice is sampled | yes | yes | |
| 8.c some chosen acts are not the top-ranked | yes | yes | three seeds; none at zero temperature |
| **9 probabilistic chains** | met | met in behaviour; one command red, one unreadable | |
| 9.a a verb that draws is graded | yes | red | nine of ten tests pass; the tenth is a stored hash nobody re-recorded |
| 9.b two people roll different pools | yes | yes | on 20 or more non-combat verbs a seed |
| 9.c a non-combat verb resolves at two bands | yes | unreadable | the same command; the stored "yes" cannot be reproduced today |
| 9.d every converted verb shows two bands | yes | yes | |
| 9.e one owner of the draw | yes | yes | |

### What in the game causes each failure

**Requirement 1, decisions propagate (1.a), and the instrument five conditions share.** `corpus_run --seasons 2`
plays every authored case for two seasons and prints only at the end. Ran: after 62 minutes it stopped with an
error and printed no result. The case ARC-47 begins with an heir carrying a petition, and the game now refuses
that act (`carry.refused`); the instrument treats a refused opening act as fatal. So 1.a, 5.a, 6.a, half of 8.a
and 9.c cannot be read on `main` today, by anyone. The failing test `test_staged_goals` names the same case and
the same cause ("its petition finds no court to be carried to"), and it is the same break as §2.2's: a petition
has nowhere to go. The last reading anyone took (the reader session, on `806545a9`, reported): 90 of 97 authored
arcs pass at seed 0 and 94 of 97 on two of three seeds, the failures being ARC-43, SCN-03 and SCN-13; I did not
trace those. Whatever it reads, 1.a is about the authored cases, not the realm; in the realm, propagation holds
(1.b, 1.c).

**Requirement 4, decisions at differing scales.**

- *4.a, every seat-gated act happens through a seat.* Ran, two seasons, seeds 0 to 2. `issue`, `dispatch` and
  `establish` happen through a seat at every seed. `open_case`, `determine`, `convene` and `revoke` happen at none.
  `confer` and `requisition` happen once, at one seed. At four seasons `confer` happens twice at every seed and
  `convene` once at two seeds; the other three still never. The causes, each seen in a run:
  - *No case is opened* because nothing brings a chargeable wrong to a judge. Since pull request 885 a case is
    offered only on a deed listed as an offence, and the judges' own grievances are over deeds that are not
    (reported, 885). Ran, four seasons: eight people hold an office that can open a case; a case is offered to
    two, one and one of them at seeds 0, 1 and 2, and none takes it. Nineteen petitions were filed at seed 0 in
    seasons 3 and 4 and none was carried to a court; the same refusal stops `corpus_run` (above).
  - *Nothing is determined* because nothing is opened.
  - *No council is convened* because nothing prompts one. A lord whose requisition is refused for want of a
    council's licence (61 of 61 at seed 0 in four seasons) is the natural occasion, and it produces none.
  - *Nobody is dismissed* because the occasion for dismissal (three seasons of defiance) cannot arise in a
    two-season reading and did not arise in four.
- *4.c2, politics.* Ran, seed 0, eight seasons (11 minutes): three orders are given, 23 answers are made to
  orders, the giver responds to none of them, three seats fall vacant (two by death, one by term) and none is
  refilled. The loop the condition asks to see closed (order, answer, response, vacancy, filling) breaks at the
  response and at the filling: nobody dismisses, and no vacated seat is filled.
- *4.c4, battles.* Ran, four seasons: fields are fought at every seed (17, 7 and 7, beside 29, 9 and 16
  unopposed), so that half holds. The other half, that the beaten side leaves, read 0 at every seed: a beaten army
  stays where it stood, in the same town as the army that beat it.
- *4.c5, personal combat.* Ran: a duel resolved at seeds 0 and 1 and none was fought at seed 2 in two seasons. The
  condition asks for all three seeds. Challenges are mostly refused before they are fought (seed 0, four seasons:
  four issued, twelve refused).

**Requirement 5, all verbs built out.** Ran, two seasons: 24, 29 and 25 of 75 verbs are built out at seeds 0, 1
and 2; at four seasons, 28, 31 and 28. No built-out verb has a result that writes nothing (5.c holds today at all
three seeds; it is stored as failing). The verbs that never complete fall into four groups, and each group has a
different remedy:

| group (seed 0, two seasons) | verbs | what stops them |
|---|---|---|
| never attempted: 32 | `arrest`, `capture`, `carry`, `confer`, `construe`, `convene`, `craft`, `destroy_record`, `determine`, `disband_unit`, `discharge_troops`, `interrogate`, `knot` (which the loop cannot resolve at all), `marshal`, `open_case`, `order_unit`, `pardon`, `petition`, `raze`, `reconstruct`, `retain`, `revoke`, `riot`, `sabotage`, `seize`, `speak`, `succeed`, `surrender`, `survey`, `thread_read`, `transfer`, `warrant` |  no occasion in ordinary play reaches the person who could do it; some appear in later seasons (`petition`, `riot`, `confer` from season 3) |
| done only as the world is made: 3 | `recruit`, `assign_troops`, `form_unit` | the starting armies are raised once and nobody raises men again |
| attempted, never completed: 5 | `requisition` (35 refused of 35, all on the licence), `restore` (5 lost of 5), `work`, `forgive`, `exchange` | a precondition play never satisfies, or a roll that is nearly always lost |
| completed, not counted: 11 | `challenge`, `commit`, `comply`, `evade / defy`, `conspire`, `create_record`, `forge`, `lie`, `fight`, `give`, `establish` | the instrument wants every kind of every outcome seen; `establish` completes eight times and does not count |
| built out: 24 | | |

On the ninety-day branch more verbs complete (35, 34 and 35 of 75, reported in pull request 813), because people
do about nine times as much. Ran, spine, seed 0: `open_case` was attempted 69 times in two seasons and refused
every time, 48 because the person's office does not reach the accused and 21 on other grounds; the charges were
over deeds such as "a commitment ended" and "a concealment failed".

**Requirement 6, characters with goals and convictions.** 6.a cannot be read (above). Its stored failure is one
verb, `examine`, which carries no lean on any of the seven temperament axes, so every choice of it is decided by
the roll; `20_reconciled.md` records that giving it one is content. 6.d holds by two to seven points in a hundred
over a realm in which everybody has the average temperament: by that measure a person's own temperament adds little
to what they choose first. The instrument reads a built realm in which no season has been played.

**Requirement 7, memory, feeling, imperfect knowledge.**

- *7.d* is stored as failing with "no test by any name". The test exists and passes today (ran: a planted regard
  changes what a person ranks first).
- *7.c, a lost battle changes the losers' stance.* Stored as failing (0 at every seed). Ran, four seasons: the
  losing side's stance is written 21, 6 and 13 times at seeds 0, 1 and 2. It holds today.

**Requirement 8, not perfectly rational (8.a).** Never read since it was written. The half I could run holds: in
276 first choices at each seed none is a tie at the top; where the roll overturns the top choice (77, 82 and 74
times) the margin it overturns is small (median 0.065 against a temperature of 0.1).

---

## 2. Does it work as a game and as a simulation?

### 2.1 Food

Ran, `main`, four seasons, seeds 0 and 1, with a read-only probe of the world after each season.

| | at the start | after season 2 | after season 4 |
|---|---|---|---|
| seed 0: settlements starving, of those peopled | 0 of 37 | 6 of 37 | 26 of 36 |
| seed 0: grain needed for the season / delivered | 1,100 / 1,100 | 1,010 / 913 | 1,150 / 688 |
| seed 0: grain held in the whole realm | 2,400 | 1,866 | 1,760 |
| seed 0: salt needed / delivered / held | 550 / 550 / 1,660 | 505 / 505 / 1,268 | 575 / 315 / 961 |
| seed 1: settlements starving | 0 of 37 | 0 of 36 | 26 of 35 |
| seed 1: grain needed / delivered / held | 1,100 / 1,100 / 2,400 | 1,100 / 1,100 / 2,498 | 1,350 / 920 / 2,185 |
| seed 1: salt needed / delivered / held | 550 / 550 / 1,660 | 550 / 550 / 1,337 | 675 / 294 / 1,000 |

Four things are wrong, and they are separate.

1. **Food does not move.** After four seasons the realm holds one and a half seasons of grain and 40% of the need
   goes unmet. Three acts can move stores between places. `requisition` was attempted 61 times at seed 0 and
   refused 61 times, each for want of a council's licence; at seed 1, 75 refused and 3 taken. `transfer` was never
   attempted. `exchange` was attempted once and failed.
2. **The licence is not the only block.** I ran the same four seasons with the licence rule switched off, in a
   scratch copy (the rule's own documented control, an empty list). Of 65 requisitions, 50 then failed their roll
   as "resisted", 9 were taken and 6 found an empty larder; 28 settlements starved instead of 26. So a requisition
   is also nearly unwinnable, and what it takes goes to the lord's own treasury, not to the hungry.
3. **The realm does not make enough salt, and war cuts grain.** From the change in stocks: at seed 1, a quiet
   world, the realm makes about 400 salt a season against 550 eaten, and about 1,100 to 1,200 grain against 1,100
   eaten. At seed 0, with five wars, it makes about 800 grain in the first season. So grain is level in a quiet
   year and short in war; salt is short always, and the stock of it is gone in about ten seasons whatever anyone
   does. (Pull request 879 reports salt capacity of 392 to 420 against a need of 550 to 575; my figures agree.)
4. **The population grows while it starves.** Read from the need, at ten grain a head: at seed 1 the population
   rose from 110 to 135 in the season in which 26 settlements were starving; at seed 0 from 101 to 115. I did not
   trace why.
   `[GAP: population growth under famine — observed in the probe's totals, cause not read]`

Consequences elsewhere: a realm-wide dearth opens in season 3 at both seeds and does not close. It is a major
trouble, so no era of peace can begin and no ending can be counted. Every weather and harvest card is swamped,
because the famine comes with or without it (reported, 881). The hungry petition (19 times at each of seeds 0 and 1), and
no petition is carried to anyone. There are fifty attempts to migrate in season 4 at seed 0, and 16 are refused.

### 2.2 Justice

It does not run at any point in the chain. On `main`: a case is offered to one or two judges in four seasons and none
is attempted, at three seeds (ran). On the
ninety-day branch: 69 attempted in two seasons, none opened (ran); courts come due and decide nothing (reported,
813). Nobody is dismissed for defying or ignoring orders (ran: no `revoke` on `main` in four seasons; reported,
885, the same in two four-season seeds). The kinds of order and the sentences are loaded and read by nothing
(reported, 885). A player who is wronged has no remedy that works, and a player who does wrong meets no
consequence from the law.

### 2.3 War

Ran, `main`, seed 0, four seasons: five wars declared in season 1 (three civil and two foreign), a sixth in
season 2, none ended; no peace, accord, surrender or pardon event of any kind. Forty-six fields:
29 unopposed, 15 won, 2 lost. Occupations change hands constantly (36 opened, 29 closed). The beaten side never
leaves (the instrument's "left" count is 0). Nobody dies in battle (one death in twelve seasons across three seeds, and that one
not from any act). At seed 1 there is one war in four seasons, so the
amount of war is decided by the seed and not by anything a player could read beforehand.

Reported by the war premise check (880) and not re-run: armies on crossing roads pass each other and each takes
the other's empty town; a second army may not march into a territory in the same season, so armies cannot converge;
soldiers do not count as heads for holding a town; a beaten commander is never hurt; no reserve is ever committed;
in the battle module numbers do not order results (6,000 spearmen attacking 3,000 won none of 120).

War is therefore frequent, bloodless, inconclusive and unending, and it costs the places that wage it nothing: an
army takes no labour from its villages (`20_reconciled.md` A3).

### 2.4 Knowledge

Not re-run by me. Reported by the news premise check (884) and the ninety-day pull request (813): there is no
disbelief (a report from a hated teller is believed if the hearer knows nothing to the contrary); a sighting from
an earlier season never exposes a lie; an honest teller with old news is flagged as lying because a claim carries
no time of observation; on the ninety-day branch, 3,564 of 18,347 first hearings arrived faster than a rider could
carry them, because public news is instant across the realm.

Ran: on `main` news hardly moves at all (seed 0, four seasons, a hundred people: 26 tellings and 28 withheld).
On the ninety-day branch it moves (seed 0, two seasons: 86 told, 127 withheld).

### 2.5 Choice

Not re-run by me. Reported (885, 874): obedience to an order is in practice a switch. Any liking for the giver,
however slight, has the order obeyed 40 times in 40; any dislike has it refused 40 in 40; the graded range is about
a tenth of a point either side of zero on a scale that runs to 25. Three tests left red on purpose (`test_cr17`,
`test_regard_unit`, `test_in62`) are the same matter seen from three sides: how much the roll and how much the
person's leanings decide. Requirement 6.d reads the same balance and is the condition most likely to flip when it
is tuned.

Ran: 61 of the oaths asked at seed 0 in four seasons were declined (`duty.declined`), against 2 taken. Most
interviews are refused (81), chiefly because the other person is not present.

### 2.6 What is built and does nothing

Reported by the premise checks and not re-run: the words of an authored aim change nothing (all 45 rewritten to
nonsense gave identical play); an old grievance changes no act in four seasons; 52 of 53 new buildings are empty;
a storm-damaged harbour is never repaired; the failed-harvest reader has no caller; `interview` stores what was
said and nothing reads it; order kinds and sentences are read by nothing; no reserve rule is read by any code.

Ran: of 303 kinds of event the game declares, 180 never occurred in four seasons at seed 0 (175 at seed 1), and
197 to 203 in two seasons.

CLAUDE.md §0.2 already rules on this: nothing ships inert; a thing with a justification is switched on, one
without is deleted.

### 2.7 What a player sees

Ran: the text play surface, seated as the King, seed 0, one season. Five decisions in the season. The first offers
1,275 options and each later one 2,810. Most are the same act repeated across every form, person and seat (six
forms of covenant, with each of a dozen people, through each of two seats), with identical scores. The questions
put to him are of the kind "you know that your guard exists". The account of what he learned is a list of internal
records. I did not look at the Godot client, which is in the other repository.
`[GAP: the Godot view client — not in this repository's session scope]`

Whatever else is true, a person cannot yet choose among 2,810 things. Requirement 4 says strategic and management
actions "must be possible"; for a player they are possible only in the sense that the row exists.

### 2.8 What does work

Shown by execution today: the same seed gives the same world; the realm plays four seasons without error; 24 seeded worlds
break no invariant; what one person does reaches another person's decisions through what is witnessed and told
(requirements 1.b, 2.a); a scene's steps depend on each other (3.c); choices are sampled, not maximised (8.b, 8.c);
outcomes are drawn in bands and people of different skill roll different pools (9). Reported and not re-run: the
four effects of a bond; warrants reaching their addressee; notice and watch; the card draw and weather; and, on
the ninety-day branch, one thing at a time and travel that takes days.

The core is sound. What is missing is that the systems laid on it close their loops.

---

## 3. Do the requirements measure what they say?

Mostly they measure that a mechanism exists and fires once. Several can hold while the requirement, read in its
ordinary sense, is false.

| requirement | what the conditions observe | where a condition holds and the requirement does not |
|---|---|---|
| 1 propagate | one act somewhere is traceable to another person's act; removing one person changes others' acts | It does not ask that consequences *of the kind a player would expect* follow: a war is declared and nothing a war should cause happens to anyone. 1.a asks the opposite kind of thing (all 97 authored cases pass an authored check) and can fail while the realm propagates well. |
| 2 affect later decisions | acts differ when what people observe is withheld | Any difference at all passes. |
| 3 scene by scene | laps exist; a step can depend on the one before | Sound. On the ninety-day branch "laps" must be reworded as stretches. |
| 4 differing scales | seven sub-conditions, each "a harness runs" or "a test file passes"; 4.a counts one execution through a seat | 4.c3 (social contests) holds because a hand-built hearing gives the same hash twice, while in the realm no court decides anything. 4.c6 (settlements) holds on a hand-built valley while the realm's settlements starve with nobody able to manage them. 4.c7 (investigations) is two test files. None asks whether a *player in the realm* can do the thing. |
| 5 all verbs built out | each verb completes once, with every kind of each of its outcomes seen | It is at once too strict and too loose. Too strict: `establish` completes eight times a seed and does not count. Too loose: a verb that completes and whose result nothing ever reads counts as built out. And its count of 75 includes verbs Jordan has held back. |
| 6 goals, ambitions, convictions | every person carries a vector of leanings; leanings outweigh the roll | Holds while the words of every aim are inert and an old grievance changes no act. It observes temperament, not goals or ambitions. |
| 7 memory, feeling, imperfect knowledge | the chooser is handed no world; two hearers differ; a planted regard changes a ranking | "Imperfect knowledge" is observed as *access* (the chooser cannot see the world), not as *quality*: public news is instant, there is no disbelief, and stale news is indistinguishable from fresh. Memory is not observed at all. |
| 8 not perfectly rational | the choice is sampled; some chosen acts are not the top-ranked | Randomness stands in for bounded reasoning. A person whose obedience is a switch on the sign of one number passes. |
| 9 probabilistic chains | outcomes are drawn in bands | Sound. |

Three things follow.

- **The register is stale in both directions** and should be re-read after any day of merges. Today 5.c, 7.c and
  7.d hold though stored as failing; 3.c and 9.a are red on stored hashes; and 9.c is stored as holding on a
  command that no longer runs.
- **A requirement can be met by its conditions before the game is one.** The nine were written as acceptance of a
  season loop, and the conditions were then written as the cheapest observation of each. I would not change the
  nine. I would add to requirements 4, 5 and 6 one condition each that reads the played realm (§4, step 6), since
  those are the three where a hand-built world or a single execution now stands in for play. Changing conditions
  is recorded in `10_decisions.md` O13 as held by Jordan (`ED-IN-0515`), so this is a proposal for him, not a call.
- **The chains in §2 are the better measure for now.** Each is a sentence a player would say ("a starving town
  gets fed", "a wrong gets judged", "a war ends"), and each is checked by running the realm and tracing the cause.
  That is the premise-check method, and on 24 December it found more than the nine's conditions did.

---

## 4. Next steps, in order of what they unblock

Sizes: *small* is one session of a few hours; *medium* is two to four sessions; *large* is more.
"Shown done" is always something executed in the built realm at seeds 0 to 2, never a document.

### Step 1. Settle `main` and take one true reading (small to medium; do first; nothing depends on Jordan except 1c)

- **1a. Make `corpus_run` run again.** One authored case (ARC-47) stops it, so five conditions of the nine are
  unreadable. Repair the cause (a petition can be carried to a court that can hear it; this is also the first link
  of step 3), not the case. *Shown done:* the command prints its result. While it is open, make the instrument
  print as it goes: an hour of silence before an error is too dear.
- **1a, second half. One pass over the stored results.** About 27 tests fail on `main`; most are stored hashes and counts that
  a hundred merges moved and nobody re-recorded. One session re-records them once, with the diff that moved each
  (CLAUDE.md §7), and leaves a short list of the true reds. *Shown done:* the failing list on `main` is under ten
  and each entry names its cause. *Unblocks:* every later item can see its own breakage.
- **1b. Write today's readings into `requirements.yaml`**, by running each row's own command on the settled tree;
  §1 says what to expect.
  *Shown done:* `register --requirements` prints rows dated today.
- **1c. The ninety-day season, in or out (Jordan, §5 decision 1).** If in: merge it, then do 1a on the merged
  tree, since every stored result moves again. If out: close the branch and stop building on it.
- **1d. Stop the line while 1a to 1c happen.** No new build item merges until the list in 1a exists.

Parallel: 1a and 1b can run together. Steps 2 to 5 start when 1c is answered, or on `main` at once if Jordan
prefers not to decide yet (accepting that the work is partly redone if the ninety-day season later merges).

### Step 2. Food moves, and a famine can end (medium; the most unblocking)

*Outcome Jordan would see:* in a four-season run, a town that starves beside a stocked neighbour is relieved by
somebody with the standing to do it; some hunger ends; in a year with no war and no bad weather nobody starves.

- **2a. Set salt production, and growth under hunger, so an undisturbed realm feeds itself** (values only, in
  configuration; §5 decision 2).
  *Shown done:* in four seasons in which no war is declared and no card falls, no settlement starves, at seeds 0
  to 2.
- **2b. One working route for relief, by repairing what exists.** The three verbs are built. Refine, do not add:
  a lord who knows a place under him is starving is prompted to move grain to it (the prompt for `transfer` or
  `requisition`, whichever the verb design assigns); the requisition's roll is set so it is not nine in ten lost;
  and what is taken for relief is delivered to the hungry place. Whether a council's licence is needed for relief
  follows from the Parliament question, which has a built default (Parliament can block); under that default, 2b
  includes a council that actually sits when a licence is refused.
  *Shown done:* `hunger.ended` events whose cause walks back to an act, in 2 of 3 seeds; starving settlements at
  season 4 under ten.
- **2c. The hungry petition reaches someone** (shared with step 3's petition repair).

*Depends on:* step 1. *Parallel with:* steps 3, 4, 5. *Unblocks:* the ending (no permanent dearth), the weather and
harvest cards, migration, and requirement 4.a's `requisition` and `convene`.

### Step 3. One wrong reaches one judgment (medium)

*Outcome:* in ordinary play a deed that is an offence is brought to a judge, a case opens, a court sits and decides,
and the sentence is served or pardoned.

Repair the chain link by link, in order, each link shown by a run before the next is touched:
(1) a petition is carried to a court that can hear it (step 1a); (2) a case is offered only to an office that reaches the
accused, on a deed that is an offence (the ninety-day branch still offers it on deeds that are not); (3) a court
that comes due determines the matters before it; (4) the sentence kinds are read by the determination, or deleted.
*Shown done:* at least one `determine` through a seat in 2 of 3 seeds over four seasons, its cause walking back to
the deed. *Depends on:* step 1; on the ninety-day branch, whether a judge must stand at the court (a built
default, changeable in configuration). *Unblocks:* requirement 4.a's `open_case` and `determine`; `pardon`,
`arrest`, `warrant`; dismissal for defiance (`revoke`), which is the same shape of chain and belongs to the same
session.

### Step 4. A war ends, and armies that cross fight (medium to large)

*Outcome:* a war that starts is over within a few seasons by terms, surrender or one side's collapse; the losers
leave; a commander and a place bear a cost.

- **4a. Who may declare** (§5 decision 3), so wars are acts of state and few.
- **4b. An ending for a war in play.** Peace by letter, envoy and accord were merged on 24 December. In four
  seasons at seed 0 no war ended and no event of peace or surrender was logged (nine covenants were offered; I did
  not read their forms). Find which link fails (nobody is prompted to offer terms; or terms are offered and
  never accepted) and repair that link only.
- **4c. Armies whose roads cross meet; a second army may march into the same territory; the beaten side goes
  home.** The first is asked of Jordan in pull request 813; I treat it as answered by the requirements (a battle
  cannot be the thing requirement 4 asks for if armies pass through each other) and by the fought-field conditions
  4.c4 and 7.c.
- **4d. War costs something:** soldiers are heads, a beaten commander can be hurt, an army draws on its villages.
  Smallest first; the last is new design and waits.

*Shown done:* over six seasons at seeds 0 to 2, at least one war closes with a cause that walks back to an act;
unopposed fields are the minority. *Depends on:* step 1. *Unblocks:* eras of peace, the ending, requirements 4.c4
and 7.c, and `surrender`.

### Step 5. Every built thing gets a reader, or is deleted (small items, many; runs alongside)

One item each, each a decision between "wire it to the caller already planned" and "delete it" under CLAUDE.md
§0.2: the words of an aim; the old grievance; the 52 empty buildings; order kinds and sentences; the
failed-harvest reader; what an interview says; the reserve rule; the drought that cuts the sea catch. Prefer
deletion wherever no caller is planned this month. *Shown done:* for each, a run in which removing it changes play,
or its absence from the tree.

### Step 6. Three added conditions, and the options a player is shown (after steps 2 to 4)

- For requirements 4, 5 and 6, one condition each that reads the played realm (§3). Jordan's to approve.
- The player's offer: group the same act across forms, people and seats, and show the few that differ. This is
  where the game becomes playable by a person, and it is better designed once steps 2 to 4 have settled what the
  acts do.

### What can run in parallel

After step 1: three build sessions (food, justice, war), one session on step 5, and two readers who own no code and
check each step's "shown done" by predicting first and then running. That is six sessions, not forty-five. The
readers are what found the breaks on 24 December; the ratio should favour them.

### What to stop doing

1. **Adding content and verbs.** In four seasons at seed 0, 180 of 303 kinds of event never occur and 47 of 75
   verbs are not built out. More rows widen that gap.
2. **Trusting a builder's own "played" line.** Keep it, and add: no item is done until a reader who did not build
   it has run the sentence it claims in the built realm.
3. **Two bases.** Decide the ninety-day season, then build on one tree.
4. **Measuring a round by how much was merged.** 24 December produced about 130 merges and left the main chains
   open. Measure the next round by chains closed.
5. **Parking questions with Jordan** (§5).
6. **Treating the stored requirement rows as a reading.**

---

## 5. Decisions

### 5.1 The four that are Jordan's now

Each survived CLAUDE.md's five steps: no later ruling decides it, its subject is live, no design file answers it,
the tree holds no precedent, and the two options give materially different games or overwrite ratified text.

**1. The ninety-day season: approve the architecture wording (pull request 775) so the branch can merge, or drop
it.** It rewrites five ratified architecture rows and reverses his earlier ruling A-62 (a refused approach used to
cost one of the five). Only he can approve that.

- *If approved:* people do about nine times as much in a season; orders are given and obeyed in numbers (about 30
  given against 4 to 6, reported); councils are called and cases attempted (ran); more verbs complete (35
  reported, against 24 to 29 ran). A season
  takes two to six minutes to compute against under one, and the second season costs twice the first, so every
  reading and every test run slows several-fold; every stored result is re-recorded; two tests are left red on
  the branch to show two questions, both answered in §5.3.
- *If dropped:* the game keeps five passes a season, and his rulings R8, R14 and R23 (days, not turns) are unbuilt.
- *Recommendation:* approve, and merge before any of steps 2 to 4 is built, so they are built once. Ask the
  ninety-day session for one thing first: the reason refusals rose to 40 to 47 in a hundred, which nobody has
  looked into.

**2. Should the realm be able to feed itself in an ordinary year?**

- *If yes:* hunger appears only when something happens (a war, a drought, a razed town, a lord who hoards), so a
  player can see the cause and act on it, and the cards mean something.
- *If no (as built):* salt runs short everywhere from the first season, every game is a famine by the third or
  fourth season whatever anyone does, the realm-wide dearth never lifts, and no ending is reachable.
- *Recommendation:* yes. Scarcity can then be tuned up from sufficiency by the cards and by war.
  `[ASSUMPTION: the shortfall is unintended — basis: the values were drafted by sessions and marked for his correction; no ruling of his sets them]`

**3. Who may declare war?** (`10_decisions.md` J1.) No words of his were found.

- *If only the head of a faction:* wars are few and are acts of state.
- *If any lord who can wage one:* wars are frequent and local. Today's play is this, and gives five wars in the
  first season at one seed.
- *Recommendation:* heads only.
  `[GAP: whether the declaring officer in my run heads his faction — not checked; he acted through a military jarl's seat]`

**4. Requirement 5 against the held verbs.** His requirement says all verbs must be built out; his ruling of
18 December holds the threadwork verbs back (`10_decisions.md` J2), and `knot` and `thread_read` are among the 75
counted (the loop cannot resolve `knot` at all: 74 of 75 rows are resolvable). The requirement cannot be met
while both stand.

- *If the held verbs return:* the tear can be worked on by threadwork, and they need occasions like every other verb.
- *If the requirement counts only verbs in the game:* nothing changes in play and requirement 5 becomes reachable.
- *Recommendation:* the second now; the first when he wants threadwork in play.

### 5.2 His, but they can wait

None blocks steps 1 to 5. Each is built on a default already recorded.

- **How far Parliament binds the sovereign** (J4). Default: it can block. It matters as soon as step 2b reaches
  the licence: under "block", a council has to sit for a lord to move grain.
- **Which treaties count as control of the peninsula** (J3), and **amending canon GD-1**, which ends the game on
  two numbers the game no longer has. Neither matters until a war can end.
- **Whether the cast may grow past the 46 named people.** It matters to step 3: 36 settlements have a bench and a
  judge stands in 7 (reported, `20_reconciled.md`).
- **What the castes are.** The ending does not test them.
- **The three conditions proposed in §3.**

### 5.3 Answered without him

The packet lists about thirty more. Run through the same five steps, each has an answer; the coordinating session
can take them as calls he may overrule. In brief:

| question | answer | by |
|---|---|---|
| Should crossing armies meet? | Yes. | requirements 4.c4 and 7.c need fought fields |
| How far should regard move obedience? | Across the range of opinions seen in play, not a tenth of a point. | requirement 8; it is tuning of three existing values |
| Public news at a rider's pace? | Yes. | requirement 7 (imperfect knowledge) and the ninety-day rule that travel takes days |
| Is a covenant a meeting or a paper? | A meeting, except the peace form. | `10_decisions.md` C29 |
| Must the other person be present to knot, interrogate, arrest? | Yes. | precedent: pull request 887 |
| Is construing an order an answer to it? | Yes. | already built and merged (875) |
| Should a claim on an empty seat be resisted? | No. | precedent: `confer` on an empty seat (885) |
| How local is a dismissal's ban? | The dismisser's ground, as built. | built and shown (885) |
| When a unit breaks against when a fall-back fires? | The fall-back first. | a fall-back after the break is a fault, not a design |
| Does a drought cut the sea catch? | No. | it happens only because harbours yield the one weather-scaled kind |
| Should an aim say whom it is about? | Its words are read, or they are deleted. | CLAUDE.md §0.2 |
| Should a claim record when it was observed? | Yes. | without it honest old news reads as a lie, which is a fault |
| Where can the razed go? | To a settlement they are told of, as built; give them one to know. | precedent (879) |
| Should a town with grain and no salt starve? | No; set with decision 2's values. | follows from decision 2 |
| An officer's ordered meeting: one of his own five? A judge at the court? A passing word to an office-holder? | The built defaults stand. | all three are configuration on the ninety-day branch |
| May an office-holder die in a duel in the first season? | Yes, unless he says otherwise. | requirement 9; the test that forbids it described a sparser season `[CONFIDENCE: low — I did not read the test's origin]` |

The remainder (whom an account concerns; whether a committed person may renew; whether the accused may plead with
nothing to cite; whether a challenger who walks away marks the other as declining) are built one way and cost
little either way; leave them as built.

---

## 6. What was run, and what was not

**Ran on `main` `b13c5e1b`:** every command recorded in `requirements.yaml` (list and results in §1);
`tools/m1_acceptance.py --summary`; (`corpus_run` among the recorded commands ended in an error after 62
minutes, as §1 says); the text play surface for one season; a read-only probe of four seasons at
seeds 0 and 1 (stores, need, hunger, troubles, endings, acts and events by kind); a probe of refusal reasons over
two seasons; and one control arm, in a scratch copy never committed, with the council-licence list emptied.
**Ran on `claude/days-spine` `9df45413`:** the same probe, two seasons, seed 0, and the refusal probe for one
season.

**Not run:** the test suites (`engine/season/tests`, `tests/valoria`), so the count of about 27 failing tests is
the coordinator's; the knowledge and choice measurements in §2.4 and §2.5; the battle module's figures; anything at
more than four seasons; the ninety-day branch at seeds 1 and 2 or for the nine's own commands.
`[GAP: the nine read on the ninety-day branch — a three-seed reading takes about 25 minutes a command there and was not attempted]`

**Not read:** parts 2 to 5 of workplan v17; `01_rulings.md`, `11_time.md`, `12_verbs.md`, `13_content.md` and
most of `14_days_design.md` (I relied on `10_decisions.md` and `20_reconciled.md`, read in full, for what they
settle); the merged rows of `claims.md`; pull requests outside 774, 775, 813, 863 and 873 to 888; the hole
register; the Godot repository.

**Local checks on this file:** `tools/validate_ed_citations.py --path` on it reports 0 violations.
`tools/valoria_local.py --staged` fails on this branch's base at `export_mb_contact.py --check` and reports stale
canonical pins; neither reads this file.

**Fragile:** the answers in §5.3 are my reading of rulings and precedent as those two files report them, not of
the rulings file itself. The population figures in §2.1 are the probe's sum of cohort weights. Figures from one
seed (the play surface, the control arm, the ninety-day probe) may not hold at another.

**Where the output is.** The runs' output is in this session's scratch directory and is not kept. Every figure
marked *ran* comes from a command in `requirements.yaml` or from the probe below, on the commits named, and can be
regenerated.

<details><summary>The probe (read-only; run from the repository root with <code>PYTHONPATH=. python probe.py SEED SEASONS</code>)</summary>

```python
import sys
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import world_q as Q

seed, n = int(sys.argv[1]), int(sys.argv[2])
w = build_realm(seed); d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())

def food(tag):
    draw = Q.subsistence_draw(w)
    setts = [r.id for r in w.rungs.values() if r.kind == Q.HUNGER_KIND]
    bands = Counter(Q.hunger(w, s, draw)[0] for s in setts)
    need, got, held = Counter(), Counter(), Counter()
    for s in setts:
        for k, v in Q.demanded(w, s, draw).items(): need[k] += v
        for k, v in Q.delivered(w, s, draw).items(): got[k] += v
    for r in w.rungs.values():
        for k, v in (r.stores or {}).items(): held[k] += v
    tr = Q.troubles(w)
    print(tag, dict(bands), dict(need), dict(got), {k: held[k] for k in ("grain", "salt")},
          "open", dict(Counter(t.kind for t in tr if t.closed is None)),
          "closed", dict(Counter(t.kind for t in tr if t.closed is not None)),
          "endings", [getattr(e, "id", e) for e in Q.endings_reached(w)])

food("build")
seen_events = seen_acts = 0
for s in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    events = Counter(e.kind for e in w.log[seen_events:]); seen_events = len(w.log)
    acts = list(w.acts)[seen_acts:]; seen_acts += len(acts)
    print("season", s + 1, dict(Counter(a.verb for a in acts).most_common()), dict(events))
    food("after season %d" % (s + 1))
```

The control arm is the same probe on a copy in which `rosters.yaml: consent_acts.rung_kinds` is `[]`.
</details>
