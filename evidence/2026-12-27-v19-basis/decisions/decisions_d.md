# Decisions, letter D: the season, word and the player's seat

Decided 26 December 2026 on Jordan's delegation ("For open rulings, have Opus run premise check, refer to precedents and research, and
scan overall videogame trajectory and previous rulings in order to decide best approach"). Each stands until Jordan reverses it. None
overturns anything Jordan has ruled; where an answer changes a rule that was only "approved for now", that is said.

**What was run.** The version of the game decided on is `main` at `303638db`, which holds the ninety-day season, petitions, marching, the
food ruling and the player's seat. "World 0, 1, 2" are the realm built from starting seeds 0, 1 and 2. Trials were made in scratch copies
and thrown away; nothing here ships code. Times are processor time on this container; the same season took between 111 and 117 seconds on different runs.

**How to read an id.** `R` numbers are Jordan's rulings on time (ledger rows `ED-IN-0518` and `ED-IN-0560`). `A-` numbers are Jordan's
answers of November (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`). `X`, `C`, `O` and `M.D` numbers are
calls made by the planning sessions of 24 December, not by Jordan, and may be changed
(`proposals/2026-12-24-coordination/10_decisions.md`, `11_time.md`, `14_days_design.md`). "#813" is the pull request that brought in the
ninety-day season. Questions 13 to 15 were added by the coordinator after the first twelve were answered.

**After the review.** An independent critic read all four letters on 26 December (`open_rulings/decisions/verdict.md`, branch `claude/open-rulings-1798319027`). All fifteen decisions here stand; where the verdict differs from this file, the verdict governs. It corrects five: question 2 (what a court does if the accuser was told and stays away), 11 (an
opinion kept after a deed is forgotten is kept at its faded strength, and can still be forgiven; and newcomers must be counted in the time), 13 (threadwork's four acts are "not ruled", not kept by Jordan), 14 (many people lose their aims within three weeks, so that repair comes first), and 15 (the way of doing a thing is drawn by how much each
appeals, not always the best, since people "may not make the optimal decision"). Question 11 was then extended once more, on what the player waits for. The scripts and raw figures are in `open_rulings/trials/`.

## The decisions in one table

| # | question | decision | sure? |
|---|---|---|---|
| 1 | A word in passing to an office holder | You may speak in passing to anyone who does not stand above you. Someone whose office outranks yours must be asked for a meeting. | high |
| 2 | Courts that decide little | A court is called to hear something, and all it concerns are told in time, the accuser included. It is heard on that day only; whoever brought it speaks before anyone rules; a judge alone in the room decides nothing. | high on the causes; medium that it is enough |
| 3 | Judging a party on the road | Riding away does not save you: the court of the place you left may rule without you if word of it reached you. A prison sentence on someone absent makes them wanted, not held. | high; medium on the summons test |
| 4 | Public news | What is announced to the realm goes out by riders and is told in each town the day they arrive. Everyone in the town hears it; nobody rolls to notice. | high on one speed and no roll; medium on the pace |
| 5 | Agreements drawn up while the other side is away | Writing up terms alone is a written piece, not a meeting, and binds only the offer. An agreement is made when both are there: the paper changes hands in that meeting. | high |
| 6 | Which acts ask that both be there | What is done to someone's person, taken from their hands or said to their face needs both there; what is done by paper or office travels. Arrest and questioning already comply; seizing a paper and speaking at court do not. | high |
| 7 | Late arrivals | On an open road, in good health, you arrive on the day you reckoned. Badly hurt, or crossing an enemy's land, you may be a week late, and are told why. | high that easier odds are no cure; medium-high on the replacement |
| 8 | The three assumptions in #927 | (a) Widened: whatever a person has put to you comes first, then what stands open and is yours to settle. (b) Changed: you learn at once that a letter was sent, and its outcome when word comes back. (c) Confirmed: crowds cannot be played. | high |
| 9 | What is shown before choosing; what a refusal says | You see what your character believes they can do. What they believe they cannot is folded away with the reason; what they do not know is offered and says what it hangs on. A refusal always says what was short. | high |
| 10 | Rooms or panels; the first screen | You will walk through places in the end, but start from a page showing the place you are in: who is there, what waits on you, your plan and Continue. A room is how a day spent about a place is drawn. | high on the order |
| 11 | How long a season may take | After you press Continue the game is back within ten seconds, in season ten as in season one. The others choose while you decide, and repeated sums go. If a long game is still too slow, people forget the details of old deeds that never touched them, and keep what they think of one another. Nobody is made simpler and no news is withheld. | high on where the time goes; medium that it holds past season 5 |
| 12 | The audit's "settled unless you object" | Ten lines checked: four stand, five stand with a correction, one is too narrow (everyone of name is asked before a march takes them, not only the lord). None contradicts a ruling. | high; medium on the two-season wait |
| 13 | Threadwork: the time a working takes, and what the Leap risks | One day for each Leap, in person; a great working is several Leaps. You risk yourself, not your life: nothing in a sound place working with the grain; more where the place is torn, the work goes against the grain, the thing is large or you stay under. It stays held, as Jordan ruled; only "when" is left to them. | high on what is ruled and on a day; the sizes are unmeasured |
| 14 | The player's turn: what to leave undone | The principle stands (Jordan's `A-48`); the scene generator does not. Three lists of real things: what waits on you, what calls for you, what you want. Each says what it costs; at the season's end you hear what came of those you let pass. | high for rulers; medium for people with no office, on whom little calls today |
| 15 | How the other people choose | No two-step draw: nothing important is crowded out any more, and what and with whom is already settled first. What is missing is the second step, so people settle on one way of doing a thing, the best to them, and chance decides only between equals. | high on both measurements; medium that it makes better stories until the ways are worth different things |

---

## 1. A word in passing to an office holder

**The question.** Two people are in the same town. May one simply speak to the other in the street, or must they ask for a meeting, which
costs one of their five for the season and may be refused?

**Today.** Anyone you have heard holds an office, of any rank, can be reached only by asking for a meeting
(`queries/world_q.py`, `reach_query` and `officers_heard_of`). Of the 46 named people, 33 hold an office. Counting every pair of named
people who stand in one town when the game opens, one can speak to the other in passing in 61 cases of 204 (the same in worlds 0, 1 and 2).
The King cannot have a word with their own steward in their own hall without spending one of five meetings.

**What was already ruled.**
- Jordan was asked "Is a slot spent on anything you do in person, alone or with someone, however minor, with no days at all?" and answered
  "no" (`proposals/2026-12-23-season-time-model_part2.md`, section 8, item 14). So a minor word costs no meeting.
- That an office holder is reached "only as a caller" was a planning session's call (`X8`), marked as its own and put to Jordan as a
  question, with the default built meanwhile (`14_days_design.md`, "For Jordan"). #813 calls it "approved for now".
- `A-64`: a visitor's rung of office decides who is seen sooner, and Jordan wants "situations where someone is trying to petition but can't
  get through to person". So the great must be hard to reach for those beneath them. That is a statement about rank between two people.

**The options.**

| option | best case | against it |
|---|---|---|
| Keep it: every office holder needs a meeting | Simple to say. News among the great is slow and precious. | It taxes most conversation between characters. It runs against "no" above. It cut news passed on from 110, 111 and 150 tellings a season to 60, 49 and 44 (#813's own count). |
| Only offices of a whole territory and above need a meeting (the lighter rule #813 offered) | Small officers can be spoken to. | **It changes almost nothing.** 31 of the 33 office holders are of that rank or higher, so the free pairs go from 61 to 65 of 204. |
| Only someone who stands above you needs a meeting | Matches `A-64`, and how a hall works: a lord speaks to whom they like; a petitioner waits. Free pairs go from 61 to 145 of 204. | One more thing to know about someone: do they outrank you. A player can see that at a glance from their titles. |
| Anyone may be spoken to | Most talk. | The King's ear costs nothing, so `A-64` is lost. |

**What the trial showed.** The third option, run for one season against today's rule:

| | news passed on, today | with the rule | meetings held, today | with the rule |
|---|---|---|---|---|
| world 0 | 62 | 103 | 247 | 250 |
| world 1 | 47 | 111 | 246 | 244 |
| world 2 | 34 | 98 | 259 | 258 |

Two to three times as much is passed on, and nobody gives up a meeting for it, so passing words fill idle days and do not replace the meetings that matter.
The season cost 119 seconds against 117 to compute in world 0.

**Precedent in the game.** An order "goes to someone under you" (`R13`), and a letter to a superior is a petition and not an order (`A-22`).
Rank between two people already decides how one may address the other. This is the same rule for speech.

**The decision.** *You can have a word in passing with anyone who does not stand above you. Someone whose office outranks yours has to be
asked for a meeting, and may say no or put you off.*

**What it changes, in the least code.** One function, `officers_heard_of`: it returns only those whose highest office you have heard of ranks
above your own highest, by the ladder of places the game already has. No new setting, nothing to tune. It goes on resting on what the speaker
has heard, so you can still mistake somebody's rank. Equals may speak freely; a person with no office stands below every office.

**Depends on.** Nothing. It makes slightly more to compute (question 11).

**What would prove it wrong.** Over two seasons in worlds 0 to 2: the average number of meetings held by office holders falls by more than a
tenth; or someone with no office gets a word with a duke without asking; or the news passed on is no more than today's.

**How sure.** High that rank between two people is the right test, since the alternative on offer does nothing. It does not cure a separate
fault the audit found: most tellings carry what the hearer already knew.

## 2. Courts that decide little, and the accuser who seldom speaks

**The question.** Courts are called and sit, and almost nothing is decided. When something is, it is usually by a judge acting before the person who brought the case has spoken. #813
left it "as it is".

**Today.** Two seasons each of worlds 0 and 1: 21 courts sat and **no matter was decided**. In world 0's second season ten courts sat; of 65 people called, 32 came; five courts had nothing to
hear, while eleven matters stood undecided when the season ended. Why, read from the code and then seen in the run:

1. **A court is called without a case.** A lord may call one with nothing waiting.
2. **A case is matched to a court too late.** Not when the court is called, nor when the case is opened, but at the opening of the very stretch in which the court sits (`loop/calendar.py`). By then the
   people concerned cannot be told or get there.
3. **The person who brought the case is never called.** The summons goes to the judges and the accused (`called_to`).
4. **A case can be spoken to and judged with no court at all.** Seven people "spoke at a sitting" on Theodor Kreutz's case on seven different days; its court sat on days 47 to 49, and none of the seven spoke then.
   In the small world built for hearings, one judge rules alone on day 1 in 24 worlds of 24 and nobody speaks. With its court set for day 19, they still rule on day 1.
5. **Nothing asks a party to speak.** A judge is prompted to rule; the one who brought the case is prompted to do nothing.
6. **A ruling can win and still count for nothing.** Outside motions put to a council, a ruling today does one thing: it makes the person owe service to the judge's office. If they owe it already, there is nothing to write, so
   the ruling is refused, no reason is given, and the case stays open (`_eff_determine`, `loop/effects_information.py`). Traced in the trial below: the King ruled on Lisbeth Ehrenwall with the best possible result, and it was
   refused because Ehrenwall already served the King's office. At the start of the game only 3 of the 46 named people are in that position, but every ruling adds one, and so does swearing service to an office:
   **while that service lasts, the same judge's office cannot rule on the same person again.**
   A council motion that is nearly carried is held over to another day, which is right, but it too is reported as "refused" with no reason.

**What was already ruled.**
- `A-139`, on whether one person may hold every part: "it's the sitting with one character that is nonsensical"; a noble who hears a petitioner and then decides may be both party and judge. So a judge
  must not sit alone, but the one who brings a case is **not** barred from judging it.
- `A-133`: a proceeding must have "a real change for the world upon resolution". `A-81`: no scene leaves things as they were.
- `R9`: a court may sit in the season it was called. `X6`: calling one is one of the caller's five meetings, so an empty one is a waste of the caller's own time.
- Already planned and not done: "Wrong if a sitting is called at a bench with no case" (workplan v17, card PROMPTS/3).

**The options.** (a) *Leave it.* Rulings would stay near nothing, and arrest, sentence, pardon and the calling of a king to account all hang from courts. (b) *Let judges rule from anywhere, any day.* More rulings, but
no hearing: it is what the small world does now, and it makes the speeches pointless. (c) *Make the court day real for everyone it concerns.* The rules for judges already do this; the other
half was never built.

**What the trial showed.** (c), with reliable rides (question 7):

| | matters decided, today | with the change |
|---|---|---|
| world 0, two seasons | 0 | 4 (one granted, three dismissed; two more rulings were refused, for the two reasons under cause 6) |
| world 1, two seasons | 0 | 0 |
| hearing world, 12 starts: the one who brought the case speaks | 0 | 9 |
| hearing world: the ruling falls on the court's day | 0 of 12 | 12 of 12 |

The 9 of 12 came from forbidding whoever brought the case to judge it. `A-139` does not allow that ban, so the decision below reaches the same end by asking them to speak first.

**The decision.** *A court is called to hear something, and everyone it concerns is told in time: the judges, the accused, and whoever brought the case. It is heard on that day and no other. Whoever brought it
speaks before anyone rules, and if another judge is there, that judge rules. A judge who finds nobody else in the room decides nothing.*

**What it changes, in the least code.**
- A case takes its place on a court's list when the court is called, or, if it is opened later, on the next court over that land that both sides can still reach. The step that does this exists (`_reslot`); it moves
  earlier. A court takes every case waiting for it, not one.
- Being on the list is the summons: the accused and whoever brought the case join those called.
- `speak` and `determine` need the court to be sitting on that matter. One condition, in the one place that says how an act reaches (`reach_query`). This also settles `speak` in question 6.
- Calling a court is offered only where something waits (one word, `narrows`, on an existing line of `occasion_answers`).
- One new line beside the judge's: a matter you brought, or are accused in, at a court you attend, calls on you to speak.
- A ruling closes its case whether or not the person already serves the judge's office, and the ruling is recorded and told either way. A motion held over says so. What it costs the person comes from the charge, once sentences follow the
  charge as already planned.
- Among the judges present, one who did not bring the case rules first. A sitting needs a second person in the room, as `A-139` says.

**Depends on.** Question 7 (reliable rides) and question 3 (a party who stays away). Letter B question 4 (who hears requests when the King is away), letter C question 5 (calling a king to account) and the audit's
fault 10 (arrest warrants) all stand on this.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: any court sits with an empty list; fewer than three matters are decided in all three worlds together; in more than half of the cases decided, the one who
brought it stood in the room and did not speak; any case is judged on a day no court sat; or a ruling that won is refused, or one held over is reported as refused.

**How sure.** High on the causes, each seen in the code and in a run. Medium that this is enough: world 1 stayed at none in the trial, and the sixth cause was found afterwards, so its cure has not been tried.

## 3. Judging a party who is on the road

**The question.** Someone accused is away when their case is heard. A court may judge a person who is in another town of its land. May it
judge one who happens to be riding between two towns?

**Today.** No. Hand-built on the realm of world 0: the Duke of Varfell, as judge, may judge Carin Vedel while they stand in another town of the
duchy; the moment they set out on a road the same court may not, because a rider "stands nowhere" (`state/gate.py`, `may_determine`). The
same check, asked with the place where the matter waits, answers yes. The game already keeps that place: for a rider it is the town they set
out from (`queries/world_q.py`, `waits_at`).

**What was already ruled.** Nothing by Jordan. Three calls by planning sessions bear on it:
- jurisdiction follows presence (`J-17`, in hole-register row `H-174`), marked an assumption for Jordan to correct;
- "A party who does not come: the case is heard without them" (`14_days_design.md`, M.D6);
- "a judge rules only over people present in their ground; that stays" (workplan v17, card COURTS/3).

The second and third contradict one another for a rider. #813 took the third, "approved for now".

**The options.**

| option | best case | against it |
|---|---|---|
| Keep it: nobody is judged on a road | A court binds who is on its land. Simple. | It is a hiding place. A ride takes 21 days on the usual road and up to 49, the whole length of two of the season's five stretches. Whoever has heard a court is called can be on a road that day, every time, for nothing. A player will find this in an hour. |
| Judge anyone, wherever they are | No hiding place. | A foreign court could sentence someone who has never set foot on its land. |
| A rider still belongs to the place they left, until they arrive | Closes the hiding place and keeps "a court binds who is on its land". Uses a fact the game already has. | Someone who left in good faith before any charge was laid may be ruled against in absence. The summons rule below meets that. |

**History.** English courts did not let flight stop a case. A person who would not come was called at five county courts running, and then
outlawed ([The National Archives' guide](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/outlaws-outlawry-medieval-early-modern-england);
known to me only from a search summary, the page refused to open). Being absent made things worse, not safer, but only after being
called.

**The decision.** *Riding away does not save you from a court. If you were called and word reached you, the court of the place you left may rule
without you; if it sentences you to prison, you are a wanted person until an officer takes you.*

**What it changes, in the least code.**
- `may_determine` asks where the matter waits when the party is on a road, by passing the place `waits_at` already gives. One argument.
- A case may be heard without a party only once that party holds word of the court (their own record already shows it). A party who has not
  heard is waited for, and the matter keeps its place.
- A sentence of custody on someone who is not there becomes a warrant for their arrest and not a prisoner. Today the ruling would mark a person two
  towns away as held, which stops them travelling or acting through an office although nobody has touched them (`_disposal` opens the
  custody with no test of presence). No court in play gives custody yet, so this must be settled before sentences follow the charge.

**Depends on.** Question 2 (courts), which decides who is called. Letter C question 7 (arrest without killing), since custody is now carried out by arrest.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: a person is ruled against who held no word of the court; or somebody accused
is on a road on the court's day in more than a third of cases and none is ruled on; or anybody is held in custody who was never in one place with an officer.

**How sure.** High that the road must not be a refuge. Medium on the summons condition: it adds one check, and courts are still so rare that its
effect in play could not be measured.


## 4. Public news: everywhere at once, or at a rider's pace

**The question.** When a seat changes hands, an oath to a seat is sworn or ends, or a war is declared, does everyone in the realm know the same day, or does the news
travel?

**Today.** Two rules at once, and neither does what it says.
- A decree or a public order goes out by riders, three days for each stage of road, and is read out in each town on the day it gets there
  (`loop/post.py`). The nearest towns hear in 3 days, the usual pair of towns in 9, the furthest in 21.
- Everything else that is public (offices filled, emptied and founded, wars declared, courts called, rulings) is known in every town the same
  day. So a stranger at the far end of the realm can hear that a seat was taken away before the person who held it, whose letter is still on the road. In world 0's first
  season, of the public events that concerned a person in another town, somebody who stood no nearer to where it happened knew first in 14 of 37, by three to nine days.
- **Most public news is then thrown away.** A person who is told of it must still pass the roll meant for a bystander who might or might not
  notice a deed. In a run of world 0, 79 in 100 people failed that roll for news of an emptied seat. For acts done in writing, a slip in
  `loop/post.py` (`send`) then hands the news back to everybody who missed it. So who hears depends on whether the thing was written or
  done in person. Measured at the end of season 1 in world 0, of about 97 people:

| the news | people who hold it, today |
|---|---|
| a seat emptied; a war of the realm; a court called | 80; 47; 91 |
| a new office founded | 13 |
| a decree issued | 15 |
| a public order given | 24 |

**What was already ruled.**
- `A-32`: "News of a change of office: realm-wide shipped". That settles **who** hears. It was given before the game counted days and does not say when.
- `A-21`: a decree is proclaimed, and whoever learns of it knows its terms.
- `R9`, `R14`, `R23`: the season is in days, and a thing set in motion may arrive later in the season.
- `A-33`: a death is known only to those present and those told. Unchanged here.

**The options.**

| option | best case | against it |
|---|---|---|
| Known everywhere at once | The player is never behind. No one acts on stale news. | Two speeds for one kind of news. Letters lose their point if the whole realm hears before the reader. A coup can never outrun its own rumour. |
| At a rider's pace | One rule for everything that is announced. A usurper has days before the far duchies know. A player near the court is better informed than one at the edge, for a reason the map shows. | People act on old news for up to three weeks. That is the point, but it must be shown as old. |
| Everywhere at once, but the person concerned hears first | Fixes the worst case. | Keeps two speeds, and adds a third rule. |

**What the trial showed.** Everything announced to the realm goes out by riders, and nobody rolls to notice it. World 0, one season: every kind of public
news now reaches between 65 and 88 people, war aside (47: some wars are not the realm's); a founded office goes from 13 to 82, a decree from 15 to 87, a public order from 24 to 87.
World 1 gives the same figures (a founded office from 13 to 81). A stranger who stood no nearer now knew first in 1 case of 41; in 4 more the person concerned had
still not heard when the season ended. The season took 122 seconds against 111 to compute.

**History and other games.** News of Edward I's death in July 1307 took four days to reach the heir in London, "more than 300 miles at around 75
miles per day", while ordinary travellers "routinely covered just 20 miles" a day
([I. Mortimer's figures, as given here](https://slightlyintrepid.blogspot.com/2023/02/life-in-faster-lane.html), opened). The game's rider
goes a little over twice as fast as its traveller, which is on the cautious side of that. *Grand Tactician: The Civil War* makes orders
wait on distance and the messenger (known to me from a search summary only). The interface design already shows how old each belief is and who
told you (`proposals/2026-12-25-interface-solutions_part2.md`, section 6), so late news has a place on the screen.

**The decision.** *Whatever is announced to the realm goes out by riders and is told in every town on the day they get there. Everyone in the town hears it; nobody
has to be lucky to notice.*

**What it changes, in the least code.** This removes more than it adds.
- In `loop/post.py`, the branch that lets only a proclaimed paper travel by town is widened to everything whose reach is the realm. The slip that hands news back goes with it.
- In `notice.py`, one line: news that reaches you as news is not rolled for. The roll stays for deeds you might have seen.
- Two things leave the list of public news, because the list was made by taking every result of a public act: a private change of heart (`pursuit.moved`), and the writer's own failed
  decree (`dispensation.ignored`), which today announces that a decree was ignored before anyone has read it (audit, finding C5).
- The writer of a letter learns what came of it at the far end only when word returns (question 8).
- Deleted: the unused "local" arm of `seat_news`.

**Depends on.** Helps letter C question 4 and the audit's fault 3 (empty posts stay empty because nine people in ten miss the notice). The news of a town's
fall to its lord (audit fault 5) should use the same riders. A court's day already allows for the summons to ride out (`earliest_sitting`), so
slower news does not make anyone miss a court. A war's news outruns its army, which takes ten days a stage.

**What would prove it wrong.** In worlds 0 to 2 over two seasons: fewer than three in four people in the realm hold the news of an emptied seat thirty days after; or
fewer empty seats are claimed than today; or a person learns of their own dismissal after a stranger who stands further from the court than they do.

**How sure.** High that the bystander's roll must go and that there should be one speed. Medium that a rider's pace is better to play than news at once, since no
one has yet played with stale news on a screen. If it is worse, the pace can be set to nothing and the rest of this decision still stands.


## 5. Agreements drawn up while the other side is away

**The question.** May someone draw up an agreement with a person who is not there, and when does it count?

**Today.** You may draw one up alone, and it costs you a meeting with nobody: one of the maker's five and three days. In world 0's first
season 70 were attempted to the end, 32 of them with the other side in another town or on a road (the same 32 that #813 counted); in world 1, 37 of 74. And the finished paper then goes nowhere, whether or not the other side was
in the room: across the first season of worlds 0 to 2, 98 papers were finished and none was handed to the person it was for. The audit found the same
on the older version: 769 drawn up, one attempt to hand one over.

**What was already ruled.**
- `A-21`: "covenants and challenges stay in person".
- `ED-FA-0058`: peace may be offered by letter or by envoy, "Both as each method has pro and con". Only peace travels by letter.
- `R1`: writing costs no meeting. `R2`: five written pieces a season. `R32`: a treaty counts only if the other side accepts it.
- "No bond in absence" (workplan v17, card BONDS/3): a word given before the paper was made does not count as accepting it.

**The options.**

| option | best case | against it |
|---|---|---|
| Keep it | A lord may prepare terms at home, which is how it was done. | It is charged as a meeting although nobody was met, and nothing carries it further. |
| Forbid drawing up alone | One scene, two people, a result. | Terms worth having are thought out first. Peace by letter could not exist. |
| Drawing up is writing; agreeing is a meeting | Each half costs what it is. Both halves are already ruled. | Two steps to explain. |

**History.** Terms were drafted ahead and closed by an exchange of sealed copies, and it became common to withhold an envoy's full powers until the
lord had approved the draft; whether approval afterwards was always needed is disputed among historians
([D. Queller, *The Office of Ambassador in the Middle Ages*](https://archive.org/download/Book_2476/%28Princeton%20Legacy%20Library_%205081%29%20Donald%20E.%20Queller%20-%20Office%20of%20Ambassador-Princeton%20University%20Press%20%282017%29.pdf);
from a search summary, not opened).

**The decision.** *You can write up terms on your own, as you would a letter; it holds nobody but you to the offer. An agreement is made when you are both
there: the paper goes into their hands in that same meeting, and they accept, refuse or take it away to think about.*

**What it changes, in the least code.**
- Drawing up with the other side away counts as one of the five written pieces and takes no meeting (one word in the table of how acts reach: `person` becomes `either`, as for most acts between two people).
- Drawing up with the other side in the room hands them the paper as part of the act. Handing over exists already (`give`); no new act.
- Until it is accepted, refused, withdrawn, or one of you dies, "take it to them" stays on the maker's list, and "answer it" on the other's. This is one line
  in the table of what calls for an answer (`occasion_answers`), of the kind that already serves a challenge.
- Peace may also go by letter, as ruled. Nothing else may.

**Depends on.** Letter C question 9: today every agreement formed is an act of homage, because ties between forms are broken by the order of the list, so
this decision alone would only deliver homage. Letter A question 3 (ending a war) and the ending by treaty (`R21`) both need it.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: fewer than half of finished papers reach the other side; or none is accepted; or somebody is held to terms
they never held in their hands; or drawing up alone still takes a meeting.

**How sure.** High. Both halves follow rulings, and no paper reaches anyone today.


## 6. Which acts ask that both people be there

**The question.** #813 reports that tying a knot, questioning a prisoner and making an arrest do not check that the two people are in one place, and
that the first two "look wrong and should be the next to change".

**Today.** That list is out of date. Read from the rules the running game loads (`engine/season/verb_table.yaml`,
`loop/predicates.py`), for every act done to or with a person:

| act | does it ask that both be there? |
|---|---|
| fight, capture, challenge, accept a challenge, **arrest**, nurse, tell, lie, question, befriend, hire, plot, argue, train, hand over | yes |
| **question a prisoner** | yes, through its own rule (`_req_interrogate`, clause "presence") |
| **tie a knot** | no; but it cannot be done at all. No rule carries it out, and the game offers it to nobody |
| **speak at a court** | **no.** It asks only that the matter be on some court's list |
| **seize a paper from the person who holds it** | **no.** It asks a warrant and a seat, not that the officer be with the holder |
| draw up an agreement | no; see question 5 |

The two in bold with a "no" are real. In world 0's second season seven people gave speeches on one man's case on seven different days between day 37 and day 84, each marked as done "at a
sitting", when no court was sitting on that matter. Both were on the plan's own list of things to repair and were not done (workplan v17, card COURTS/2:
"`seize`: with the paper's holder where a person holds it. `speak`: at the place of the matter").

**What was already ruled.** `A-21`: agreements and challenges are made in person. Jordan's distinction, in their own words: "Are they an actuality
whereby the presence of others is required like a conversation, or a virtuality whereby a tangible content serves in lieu of a presence like
reading a letter?" (time model, part 2, section 8, item 1). The knot belongs to threadwork, which Jordan has kept for themself (`ED-IN-0515`).

**The options.** (a) Leave it. (b) Fix the acts one at a time as faults are noticed. (c) One rule for all of them. The third is best: the
distinction is Jordan's own, it is easily learnt, and the check already exists for fifteen acts. Its cost is that a few acts done
today will be refused.

**The decision.** *If a thing is done to somebody's person, or taken out of their hands, or said to their face, you both have to be there. If it is done by paper or
through an office, it travels.*

**What it changes, in the least code.** Two rows gain the check the others have: `seize`, when a person holds the paper, and `speak`, which must be
made at the court that is sitting on the matter (question 2 does this). The knot gains it on the day threadwork is built, copied from "befriend"; nothing is built for
it now. The note in #813 is closed as already met for arrest and questioning.

**Depends on.** Question 2 for `speak`.

**What would prove it wrong.** Any paper changes hands by seizure between two towns; or a speech is recorded on a day its court is not sitting; or
no paper is ever seized once officers must ride to it, over two seasons in worlds 0 to 2.

**How sure.** High.


## 7. Late arrivals

**The question.** When someone rides to another town, one throw is made. If it goes badly, the ride takes a stage longer, a whole week. Most rides get one. #813 suggests "the
odds, not the rule, would be what to change".

**Today.** Worked out with the game's own roll for each of the 46 named people, in worlds 0 and 1:

| how hard the ride is counted | average chance of being a week late | people more likely late than not | the worst rider |
|---|---|---|---|
| "routine" (today) | 68 in 100 | 41 of 46 | 92 in 100 |
| "plain", the easiest there is | 56 in 100 | 27 of 46 | 85 in 100 |

**So the odds cannot mend it.** Even at the easiest level a ride on an open road is late more often than not, and some people pass the limit Jordan has let stand, that nothing should
fail more than 80 times in 100 (`ED-SC-0097`). The usual ride is 21 days, so a week is a third more.

It does damage beyond annoyance. A court's day is set at the first day those called could be there. If two riders in three are a week late, they miss it. In world 0's first season
two courts called 13 people and one came. With ordinary rides made reliable (and the changes of question 2), five came; in the second season it went from 32 of 65 to 38 of 60.

**What was already ruled.**
- "I think it should be days-based with travel accounted for" (Jordan, time model, part 2, section 8, item 24).
- That a bad throw adds days and turns nobody back was a planning call (`V3`, `X19`).
- `A-24`: outcomes are drawn, not fixed by rule. This is a real constraint on the answer; see below.
- Slower winter roads were considered and dropped (`ED-IN-0560`).

**The options.**

| option | best case | against it |
|---|---|---|
| Keep it | Travel is uncertain, as it was. | It is not uncertain. It is nearly always late, for no reason a player can see. |
| Make it "plain" | One word. Jordan did exactly this for forgiving a small wrong. | Still late more often than not. |
| A bad throw costs a day a stage and not a week | In proportion to the road. | Still late for no reason, so courts are still missed. |
| No throw at all | Letters and armies already arrive on the day reckoned, with no throw. Only a person riding is thrown for. | Nothing ever goes wrong on a road. |
| Throw only when something stands in the way | A late arrival has a cause that can be named: a wound, an enemy's land. Planning becomes possible, and going through hostile country becomes a choice with a price. | Two causes to state. |

**On `A-24`.** The rule was made for outcomes that are in doubt: a crisis of faith, a scruple, an oath. Riding an open road to the next town in good health is not in doubt, and the
game already makes no throw for a journey inside one town, for a letter's rider or for an army's march. Where there is doubt, the throw stays. If Jordan reads `A-24` as covering
every ride, take the third option in its place.

**The decision.** *On an open road, in good health, you arrive on the day you reckoned. If you are badly hurt, or your road crosses the land of someone at war with you, you may be a week late, and you
are told why.*

**What it changes, in the least code.** In `_journey` (`loop/effects_migration.py`), a lost throw adds its week only where the rider is under the line of health that already limits
their meetings, or the road crosses an enemy's land, by the test that already decides whether a letter is taken on the way (`letter_taker`). The arrival says which. No new setting. When event cards with travel
effects are written, a storm over the road is a third cause.

**Depends on.** Letter A question 2: if a person near death cannot travel at all, the line for "badly hurt" here lies above that one. Question 2 of this letter needs reliable rides.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: more than one ride in three is late; or any late arrival gives no cause; or no ride is ever late, so that crossing an
enemy's land costs nothing.

**How sure.** High that the odds are not the cure, since that is arithmetic. Medium-high on the replacement, because of `A-24`.


## 8. The three assumptions about what a player is told

The player's seat (pull request #927, now on `main`) marked three assumptions for Jordan. I seated a player as the King in world 0 for a season, stopping at every
opening, to see each at work.

### 8a. What "answers something" means

**Assumed:** an order or challenge addressed to the player, or a first reply to someone who wrote. Those rows come first on the page.

**Today.** At each of the first four openings of the season the King's list held between 1,243 and 3,232 rows, and the group "answers something" was **empty every time**. Over the
same openings the game itself had marked about 110 to 190 rows as prompted by something standing open: posts to fill, towns short of grain, an officer to send,
a field to march on. A ruler's first page therefore begins with nothing.

**Decision.** *Two short lists come first. "Waiting on you": whatever a person has put to you and you have not answered. "Calls for you": whatever stands open that is yours to
settle.* The first holds an order, a challenge, a letter, a question, a petition, an agreement put in your hands, a summons to a court and a visitor at
the door. The second holds an empty post you may fill, a town in need, a matter waiting for your court. Only the first stops the days.

**Why.** The assumption followed the shape of the code (two kinds of paper) and not what a person would call unanswered. The plan's own reasons to stop the days are wider: "Something
asks an answer: an approach, an order, a first reply" (`14_days_design.md`, M.D10). *King of Dragon Pass* and *Crusader Kings III* both put what
needs attention ahead of what is possible (sources in `proposals/2026-12-25-interface-solutions_part2.md`, section 15; I did not open them).

**Least code.** The table that says which occasion calls for which act (`rosters.yaml`, `occasion_answers`) gains one mark on the rows where the occasion is a person's asking.
`answers_him` reads that mark in place of its own list of two paper kinds. The second list is the rows whose "occasion" score is above nothing, which are already sent.

### 8b. What a player is told of a letter they sent

**Assumed:** only that it was refused; what came of it arrives later.

**Today.** The assumption hides a fault underneath. In world 0's first season, people wrote to somebody in another town and got a decided outcome 112 times; **in all 112 the writer's own
memory held the outcome on the day of writing**, before any rider could arrive: an oath declined, a dismissal resisted, a post accepted. The seat covers this by
showing "ran" and nothing more, even where the writing itself had failed. The audit met this as "reported as done, and nothing more said", in 14 of 66 acts.

**Decision.** *You are told at once what you did yourself: the letter was written and sent, or it was not. What came of it at the other end you learn when word comes back, there and back at a
rider's pace; until then it says "no word yet".*

**Why.** This is Jordan's rule for what a screen may show: "The engine owes the ARITHMETIC of what the character already holds, and nothing else"
(`04_CODE_ARCHITECTURE.md`, section C.11), with letters taking days (`R9`, `R23`). It must be true of the characters as well as of the screen, or everyone but the player acts on news that has not come.

**Least code.** In `loop/post.py`, the writer of a letter to another town becomes one more reader of its outcome, due after the road there and back; the same list, the same riders. The seat then stops
blanking letters (`_outcome`) and shows whatever claim the character holds.

### 8c. Crowds are left off the list of people to play

**Assumed:** no crowd can be played, the three guard companies included.

**Decision.** *Confirmed. You play one person.* Jordan: "their character is an avatar" (`architecture/meta/01_AXIOMS.md`). In world 0's first season the 54 crowds were
asked 270 times, were offered 31 things between them and did 5. There is nothing there to play. The ability to answer an order does not make a company of guards a person.

**Depends on.** 8a needs question 5 (agreements in hand) and question 2 (summons). 8b shares its code with question 4.

**What would prove it wrong.** 8a: seated as the King in worlds 0 to 2, "waiting on you" is empty in a season when somebody wrote to, visited or petitioned the King; or it holds more than about a dozen
entries at a stop. 8b: any character's record holds the outcome of a letter earlier than a rider could have brought it.

**How sure.** High on all three.


## 9. What a player is shown before choosing, and what a refusal says

**The question.** Should an act that is bound to be refused be offered at all? And when an act is refused, what is the player told?

**Today.** Seated as the King in world 0:
- "Found the hearth at Auerheim" heads the list with a chance of 100 in 100. It is refused on the first day. The report says `found.refused`, and nothing else. At each of the four openings after that
  it is on the list again, again at 100.
- The reason exists and is not recorded. A hearth costs 10 grain. Auerheim held 40 when the world was built, and 7 after the season's meals. (The note that reached me blamed missing
  timber. That is wrong: a hearth needs none.)
- Asking to question someone who is elsewhere is offered at 35 in 100 and refused; the report does say "absent".
- A levy is offered and refused "unlicensed", which does not say that it needs a council's leave.

Computer-played people choose from the same list and waste themselves in the same way. In world 0's first season 2,240 acts were tried; **about 580 were turned away because the other person
was not there** (396 of 445 questionings, 94 of 128 offers of friendship, 83 of 123 lessons). Of 77,326 options weighed that season, 9,452 (12 in 100) named somebody who was somewhere else.

**What was already ruled.**
- The screen shows what the character holds "and nothing else" (section C.11); people may act on wrong beliefs (`AX-2`); the world's truth comes only at the end (`A-49`).
- An act is held back only by a belief that contradicts it, never for want of knowledge (`04`, section C.3); workplan v17's card OFFER/1 applied this to people already found absent.
- The avatar ruling: what the character can do may narrow, but the player keeps their own understanding. So the screen must show the narrowing and not hide it.

**The options.**

| option | best case | against it |
|---|---|---|
| Offer everything, let the world refuse | The character may not know. Finding out is play. | It charges the player for the game's silence, and prints a chance that is not the chance. |
| Leave out what cannot work | A short, honest list. | It leaks: if "found the hearth" is missing, the player learns the granary is empty without anyone telling the character. |
| Leave out only what the character *believes* cannot work | Leaks nothing. | The player looks for the act and cannot find it, and wonders why. This was the audit's fifth finding from the chair. |
| Sort by what the character believes, and say so | Leaks nothing, hides nothing. | One more group on the screen, folded shut. |

The usual advice for any interface agrees with the last: "disable if you want the user to know a feature exists but is unavailable", and "Be sure to explain why a feature is disabled"
([Smashing Magazine, "Hidden vs. Disabled in UX"](https://smashingmagazine.com/2024/05/hidden-vs-disabled-ux/), opened).

**The decision.** *You see what your character believes they can do. What they believe they cannot do is folded away under "you cannot", with the reason. What they do not know is offered, and says
what it hangs on: "needs 10 grain at Auerheim; you do not know what is there". A refusal always says what was short, and your character then knows it.*

Four rules follow:
1. A chance is the chance of doing the thing well once it is allowed. Where something else must also be true, the row says so beside the figure. The hearth would read "certain, if Auerheim has 10 grain".
2. After a refusal the act moves to "you cannot" until the character hears that the thing has changed, or goes to look.
3. Someone your character last knew to be in another town is under "elsewhere", with the two things you can do about it: ride there, or write.
4. Computer-played people choose from the first and third groups only. What they believe impossible they do not weigh.

**What it changes, in the least code.**
- What a building costs becomes a stated requirement in the act's row, as it already is for crafting (`craft`, clause "inputs"). One cell then does three jobs: it holds the act back
  where the character believes the store is short, it names the clause when the act is refused, and it gives the character the figure read. `found` and `build` lose their silent refusals.
- Every refusal must carry what was read. The means exists (`declined(Observation(...))` in `effects_founding.py`); it is used in one branch and missing in the next.
- The reader that drops people "found absent" is widened to anyone the character's newest word puts in another town.
- The "you cannot" list is sent already (`withheld`), with a reason; it gains the acts ruled out by belief.

**Depends on.** Nothing for speed: question 11 found that weighing fewer options saves little on the faster game. Letter C question 9 and the audit's fault 12 are the same repair.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: any refusal reaches a player with no reason; or the same person is refused the same act twice for the same want with no news between; or more
than one act in twenty is turned away because the other person was known to be elsewhere (today about one in four is turned away for absence, known or not).

**How sure.** High. The one doubt is how much a list of unknowns will clutter the page; it is why "you cannot" is folded shut.


## 10. Rooms or panels, and what the first playable screen is

**The question.** In Godot, does the player walk through the rooms of a place, or work from panels? And what is built first?

**Today.** There is no screen. The game runs as a program that sends the player's situation as data and takes choices back. Godot has been shown to read it and answer (`proposals/2026-12-25-interface-solutions.md`,
section 2). At the start of world 0 the 46 named people stand in 17 of the 41 towns; 38 of them share a town with someone, and the fullest holds 11.

**What was already ruled.**
- `ED-IN-0285`: beside the scenes (duels, battles, hearings, inquiries) and the management spaces (governing, the faction, the character sheet) there is "the surface where a player interacts with the world directly where
  they can encounter NPCs and events". Jordan's models are *Tails Noir, Lacuna, Disco Elysium, Esoteric Ebb, Shadows of Doubt* and *Pentiment*. Of the five whose form was found, all are walked.
- `ED-GO-0010`: the seat is a Godot window onto the running Python game.
- The interface design proposed a panel first and walked rooms later, and marked the walked form as the one reading for Jordan to confirm.

**The options.**

| option | best case | against it |
|---|---|---|
| Panels only | Cheapest; suits a ruler's business. *Citizen Sleeper* does it well. | It drops something Jordan ruled in, with six named models. |
| Rooms first | It is what those models feel like, and the best test of whether the world is worth being in. | It needs art for a dozen kinds of building before anything can be played, and hides what is untested: whether the choices mean anything. The design's own warning is *Tails Noir*, a walked game whose choices a reviewer found led nowhere. |
| Panel first, rooms over it later, same choices beneath | Everything the panel needs, the room needs too, so nothing is thrown away. | For a time the game looks plain. |

**What walking would be for.** The game already has a unit that is a walk through a place: *a day about the place*, on which you say or ask up to three small things of whoever is there (`14_days_design.md`, M.D9;
question 1 widens whom you may speak to). That is one visit to a room full of people. So walking needs no new rule: a room is how such a day is shown. And no character has a position inside a room,
only a place they are at, so where a figure stands is drawing and nothing else.

**The decision.** *You will walk through places in the end; you start from a page that shows the place you are in. The two offer the same choices: a room is how a day spent about a place is
drawn.*

**The first playable screen** is one page for one season, and holds:
1. **the place you are in**: a picture of its kind, and the people your character knows to be there. Choose a person to see what you may do with them;
2. **what waits on you**, then what calls for you (question 8);
3. **your plan** for the days ahead, what became of the last one, and one button: *Continue*.

The journal, the map and the character sheet come next, then the first scene played from inside. That scene should be the hearing: it is the only one a person can already play by hand.

**Who the first tests are played as.** Someone with a small office, in a town with several named people. (Not someone with none: question 14 found that almost nothing calls on them yet.) The page must work there before it is asked to carry a ruler: a copyist's list was 29 to 137 rows, the King's
opens at 1,243. No person is named in any rule; it is a choice of test.

**What it changes, in the least code.** In the game itself one new reading: who is here, *as the character knows*. The rest is sent today (`page`, `account`, `sheet`, `fates`, `calendar`). Names must be sent in place of
codes. Everything else is Godot's.

**Depends on.** Questions 1, 8, 9 and 11. The port of the engine stays where Jordan put it, after the count of the active plan; this is the view, which is exempt.

**What would prove it wrong.** Someone who has never seen the game, given this page and one season, cannot say afterwards what they tried, what came of it and why. Or, when the first room is drawn, it
needs a choice the page did not have.

**How sure.** High on the order. High that rooms are wanted, since Jordan named the models. Medium that a day about a place is enough to fill a room; that needs a first room to judge.


## 11. How long a season may take to compute, and what gives way

**The question.** The player waits while everyone else chooses and acts. How long is acceptable, and if it is too long, what goes: fewer choices weighed, fewer crowds choosing, or fewer
news items?

**Today.** Processor time on this container, on `main`:

| season | world 0 | world 1 | world 2 | options weighed, world 0 | of which offers of agreement | of which forgeries |
|---|---|---|---|---|---|---|
| 1 | 117 s | 133 s | 125 s | 77,357 | 43% | 8% |
| 2 | 306 s | 258 s | 307 s | 173,941 | 51% | 18% |
| 3 | 572 s | | | 271,497 | 55% | 26% |

A season has five stretches and the player waits at each, so the wait is about 25 seconds in season 1, a minute in season 2 and nearly two in season 3. The cost of weighing one option hardly moves
(1.5 to 2.1 thousandths of a second). The list grows, so the wait grows.

**Where the time goes** (world 0, season 1): named people choosing 48%, working out what each is asked 21%, carrying out what was chosen 17%, telling the news 11%. Of all this, **the 54 crowds together cost
3%.**

**A second measurement.** Another session is making the season faster with identical results, and sent me its figures (not yet pushed when I wrote this, so I have its word for them). On its machine three seasons take 90, 178 and 285
seconds, divided much as above. It finds two kinds of waste I had not counted: 22,551 questions are drawn up in season 1 and 487 are answered; and two thirds of the scoring is of "the same, but try harder".

**Its final figures,** on world 0, with every result identical to `main`: four seasons of 90, 178, 285 and 488 seconds become **49, 88, 118 and 148.** This work is not merged yet: its tests and its review were still running. It then changed one rule at a time on the faster game (one run each; it warns that differences under
about 15 in 100 are noise):

| the change | seasons 1, 2, 3, whole | for each press of Continue | what a player would lose |
|---|---|---|---|
| none | 49, 88, 118 s | 10, 18, 24 s | |
| no offers of agreement at all | 58, 74, 117 | 12, 15, 23 | agreements. **No clear saving,** though they are half of all options |
| no agreements and no forgeries | 37, 56, 77 | 7, 11, 15 | both; and a quarter fewer things happen, which is part of the saving |
| nobody tries harder at anything | 39, 80, 129 | 8, 16, 26 | effort |
| memory cut to 800 things from 3,200 | 48, 77, 89 | 10, 15, 18 | who holds which seat, old wrongs, who was seen where |
| three stretches a season and not five | 29, 65, 81 | **10, 22, 27** | news is answered more slowly |

Two things follow. The long lists have become cheap, so shortening them no longer needs doing for speed. And three stretches would save time overall but make each wait *longer*, since the same season is cut into fewer pieces; so that is no answer to the player's wait.

**So two of the three things offered up would save almost nothing.** Silencing the crowds saves 3 seconds in 100. Telling less news saves at most 11, and it would change what people know, which is the game.

**What was already ruled.** `R23`: the season is ninety days. Crowds already act only when hungry, homeless or in danger (Jordan, time model, item 46). The architecture has everyone choose at once on a world that stands
still, "a parallel map over persons. This is the one that pays" (`architecture/holonic_ARCHITECTURE.md`, section 51), and nothing may depend on the order in which people are asked.

**What the trials showed.**
1. *The player need not wait for the choosing.* Nobody's choice depends on the player's choice in the same stretch. So everybody else can choose while the player is reading and deciding. Only carrying out the choices and
   telling the news must wait: about 30 seconds in every 100.
2. *The same sums are done again and again.* While the world stands still, I had the game remember some thirty kinds of answer about it ("who holds this place?") in place of working each out afresh. Season 1 fell from about 117 seconds
   to 94 and season 2 from about 300 to 197. **The world's fingerprint was identical both times: it is exactly the same game.** In season 1, 317,000 of 364,000 such questions had been asked before.
3. *Two lists carry most of the growth.* With offers of agreement and forgeries taken away altogether (a test of cost, not a proposal), three seasons took 93, 165 and 260 seconds on `main`, against about 117, 306 and 572.
   The options weighed went from 35,000 to 38,000 to 52,000, where today they go from 77,000 to 174,000 to 271,000. The table above shows how much of that saving is left on the faster game.

**The options for a limit.** The rule of thumb in interface research has stood since 1968: after ten seconds without a sign people turn to something else, and "Anything slower than 10 seconds needs a percent-done
indicator" ([Nielsen Norman Group](https://www.nngroup.com/articles/response-times-3-important-limits/), opened). Players of long strategy games put up with more; the makers of *Galactic Civilizations III* called thirty
seconds between turns too long ([development diary](https://www.stardock.com/games/article/480723/galciv-dev-diary-prelude-to-ai-work); from a search summary, not opened).

**The decision.** *After you press Continue, the game comes back to you within ten seconds, in the tenth season as in the first. It works out what everyone else wants while you are deciding. Nobody is made simpler and no news is withheld to save time; if it is still too slow late in a long game, people forget the
details of old deeds that never touched them, and keep what they think of one another.*

**What gives way, in this order:**
1. **The player's waiting.** The others choose while the player reads. If the player is quicker than the machine, they see a progress bar that names the day. No outcome changes. **This is not how it works today,** and everything else here rests on it: the player's choice is now taken in the middle of everyone else's, so they wait for nearly
   the whole stretch: on the faster game about 9, 18, 25 and 30 seconds in seasons 1 to 4 (the speed session's reading of the code, which I checked in `loop/deliberate.py` and `loop/driver.py`). So this step is worth more than any other.
2. **Repeated and wasted work.** The speed session's work, with identical results. It needs no approval each time, since the world's fingerprint proves it.
3. **Then, only if seasons late in a game are still over ten seconds: the detail of old deeds, never the opinion they left.** What makes a season grow now is that memories fill: after one season a named person remembers about 700 things. 52 to 54 in 100 of them are deeds that touch neither them nor anyone or
   anything they are tied to. Such a deed, once old, is let go; what the person came to think of whoever did it stays with them. A deed that a paper or a case rests on is kept.
4. **Never:** a flat cut in how much people remember, fewer stretches, fewer named people choosing, a cap on the list, crowds that need something but are not asked, or news left untold.

**Why not simply a shorter memory,** which is the larger saving measured? Because Jordan ruled on it: "people don't stop knowing people or claims that quickly. real people can remember interactions with someone for years" (`ED-IN-0319`). And of news that has gone stale: "what remains the case though is your opinion about what that person has done"
(`ED-IN-0320`). The game breaks that second ruling today. A person's opinion of someone is worked out afresh each time from the deeds they still remember (`regard`, `queries/person_q.py`), so to forget the deed is to forget the grudge. It has not shown yet, because nobody forgets until they hold 3,200 things, which the code expects "near
season ten". From then on the oldest go first, and old wrongs with them. So this repair is owed for its own sake before any game runs that long, and the saving in time comes with it.

*A thing I tried that does not work:* letting go of news that newer news has replaced. Only 2 in 100 things remembered are of that kind. Most of what people remember is deeds, and a later deed does not replace an earlier one.

**What has left this list.** An earlier version gave way on hopeless options and on near-identical ones, to save time. On the faster game, taking away every offer of agreement saves nothing that can be told from noise; hopeless options, 12 in 100 of the list, were not measured apart. Both still stand on their own merits (questions 9 and 15), and neither is owed to speed.

**What it changes, in the least code.** (1) needs no second thread of work: send the player their page first, work out everyone else, and only then read the
player's reply, which waits on the pipe meanwhile. Two places change: the player's own question is drawn up before the others' (`_questions_at_barrier`), and their page is sent before the round of choosing begins and not in the midst of it (`deliberate`, and `serve` in `harness/play_surface.py`). It is safe because the world stands still while people choose, and a test already
holds that the season comes out the same whatever order people are asked in, with a player seated (`test_rem31_grid_suspension.py`). One thing cannot be moved: whether the player will receive a visitor is asked after everyone has chosen. (2) is being done. (3) has two parts, in this order. When a deed is let go, what
it was worth is added to the opinion the person keeps (`stance_toward`, the stored half that `regard` already adds in). Then the function that decides what is forgotten (`evict_over_cap`, `state/ledgers.py`) lets go first of old deeds that touch nobody the person is tied to. The code itself says the next step is "a selective eviction rule", "not a larger number"
(`data/fixtures.py`, beside `ledger_cap`).

**How the ten seconds is held.** On the machine it was measured on, for the part after the player's choice, in seasons 1, 4 and 10. What to watch is how many things a person remembers, since that is what grows.

**Depends on.** The speed session's work being merged. Question 1 adds a little.

**What would prove it wrong.** In worlds 0 to 2: the wait after Continue is over ten seconds in season 4 after steps 1 and 2, or in season 10 after step 3; or a run with step 2 has a different fingerprint from one without it; or, after step 3, a person's opinion of anybody changes on the day a deed is forgotten.

**How sure.** High on where the time goes. Medium that ten seconds holds late in a game, and here is the sum, for the game with steps 1 and 2 done.
- *After the player's choice:* carrying out the choices, telling the news and the small steps between took 15, 24, 35 and 46 seconds of seasons 1 to 4 on the faster game (the speed session's count), which is 3, 5, 7 and 9 seconds a press.
- *Then the player's own page.* I had left this out. Measured on `main` in world 0: for the King 1.6 seconds a press in season 1 and 3.2 in season 2, which adds about a quarter to what comes before it; for the middle person of the 46, 0.2 and 0.4. So a ruler waits longest, and shortening a ruler's list still helps the ruler.
- *So:* if seasons go on growing by 30 seconds each, an ordinary person's wait reaches ten seconds in about season 5 and a king's in about season 4, and by season 10 it is near twenty. Steps 1 and 2 are enough for about a year of play; step 3 will be needed after it, and has not been measured. "In the tenth season as in the first" is the aim, not yet a finding.
  Nobody has run past season 4.

## 12. "What I have settled unless you object": each line checked

The audit settled ten things that its reviewers had marked as Jordan's (`audit/whole-game-audit.md`, part 6). Checked against the rulings: **four stand as written, five stand with a correction,
and one is too narrow.** None contradicts a ruling.

| the audit's line | verdict | the ruling, and the correction |
|---|---|---|
| A duel not fought to the death leaves no lasting mark, and a decided duel closes its quarrel. | **Stands** | `A-125`: the victor "is not to kill or severely wound the other", and a duel "resolves a dispute". `ED-IN-0336`: "typically to first wound". A wound still hurts until it mends; what goes is the ceiling for life. A *new* wrong between the same two may open a new quarrel. Letters A (question 2) and C (question 7) own the details. |
| The lord is asked before a marshal's march carries them away; so is any player. | **Too narrow** | The architecture's first law is that a person is the only author of their own acts (`L1`, checked in `loop/deliberate.py`), and every other visitor already asks and may be told no. So **everyone of name is asked**, not only the lord and the player. 67 named people were carried off unasked in the audit's 32 seasons. Whoever is sworn to serve in that army goes as ordered. Letter A question 10 owns the rule. |
| Being in arms against the giver weighs heavily against a candidate for a post, without barring them. | **Stands** | No ruling bears on it. It fits Jordan's preference for a tendency over a bar (`A-24`, `A-103`). Letter C question 8 sets the weight. |
| An accepted peace ends the war for those who accept it. Attacking within the year stays possible, and the realm knows it as a broken word. | **Stands, corrected** | `A-20`: the seats that wage a war end it. As written, a peace the attacker offers and the defender accepts would do nothing, because only the attacker is pledged to the war (audit, finding C2). It must read: *an accepted peace ends the war between the two who made it, for both at once.* A broken peace goes on the list of public news, by riders (question 4). |
| Winning an argument moves the listener on the thing argued. Losing no longer makes you think like your opponent, but it is remembered. | **Stands, corrected** | That the loser moves toward the winner was a drafting session's edit (`argue_backstep`, row `H-695`), not a ruling, so it may go. "Remembered" is needed: "scenes NEVER generate stillness" (`A-81`). The correction is what "the thing argued" covers: the point itself, **and the want the speech appealed to**, since Jordan has a speaker frame a speech on what the listener wants or holds (`A-142`, `A-143`). Nothing else of the listener's shifts. |
| Lords may have new building plans drawn, in existing towns, for buildings that do something. Churches, schools and houses stop asking for repair until they do. | **Stands, corrected** | `A-55` fixes the map, so existing towns only: right. But houses do something: each one adds room for people (`queries/world_q.py`, `capacity`, ruled in `ED-SE-0051`). What does nothing is a house's *state of repair*. So the rule is: *nothing asks for repair unless its condition changes something.* Whoever gives churches or schools an effect brings their upkeep back with it. Letter B question 1 owns wear. |
| Workshops are supplied and their arms can be used. | **Stands** | Already planned (pull request #909). It needs no ruling. |
| Whoever holds every town of a province for two seasons may claim it, once towns can defend themselves. | **Stands, corrected** | `A-57` and `A-58`: land passes to a winning attacker who marched to take it, and seats pass with it; a draw leaves the holder. So the two seasons must give a **claim, not the title**: the claimant still takes the seat by the act that takes seats, and the sitting holder may contest it. Two seasons is borrowed from the length that makes or ends a peace (`R29`), and is an assumption. It waits on letter A question 1, or three nobles could claim provinces. |
| An aim already met when the world is built does not count as winning. | **Stands, corrected** | The Duke of Varfell has "won" before the first turn. Say it as a rule for everyone: *an aim counts only if it became true while the game was being played.* If it was true, was lost and was won back, it counts. By `R30` the ending is told from where the person stands, with no word of won or lost. |
| A battle unit is refilled from the ranks behind. | **Stands** | Jordan's own statement of 25 December (ledger rows `ED-MB-0165` to `ED-MB-0170`). When a unit breaks is letter A question 8. |

**The decision.** *The audit's ten lines hold, as corrected above.*

**What would prove a line wrong.** Each is owned by the letter named beside it, which gives its own test. For the two nobody else owns: a listener's want that the speech never touched moves after an
argument; or, in "live one life", any of the 46 named people is told the game is over before the first season has run.

**How sure.** High on the checks against rulings: every id above was opened. Medium on the two-season wait for a province, which nothing measured supports.


## 13. Threadwork: how long a working takes, and what the Leap risks

*(Added later at the coordinator's request, with questions 14 and 15.)*

**The question.** Threadwork is reaching into the threads that hold a thing or a person together, to mend or change it. To do it a person must first let go of being
themselves for a moment; that is the Leap. How long does such a working take in a season of ninety days, and what does the person stand to lose?

**Today.** It is not in the game. Of the acts the running game can carry out, one is threadwork: reading a thread, which is switched off (`withheld_verbs` names it). Working a thread, and tying the deep bond called a knot, have no rule that
carries them out. A model of workings exists (`systems/threadwork/sim/`) that nothing in the game calls. Four of the 46 named people are sensitive enough to do it, at 30 or more: Edeyja 75, Orm 60, Maret Uln 50, Sigrid Torsvald 35.

**What is ruled.** More than the coordinator's question supposes.

| the point | the ruling |
|---|---|
| Threadwork belongs in the game. | Jordan, 15 September: "yes, threadwork is in scope" (`ED-WR-0010`). |
| It is not to be built now. | Jordan, 15 December: "Let's leave threadwork dead for now" (`ED-IN-0413`). It was to be deleted at the count of the nine requirements if not revived; on 18 December Jordan said "Keep verb rows" (`ED-IN-0515`), so it is held and not deleted. |
| Events of the torn world are wanted. | Jordan, 23 December, names "threadwork events" among the things that must happen without anyone causing them (`ED-IN-0517`). |
| **What the Leap risks.** | "Environment × duration, plus type × scale. Not inherent, not absent" (`canon/philosophy/RULINGS.md`, D-5; the wording is the editor's, not Jordan's). So: how torn the place is, times how long you stay under; plus whether you work with the grain of the thing or against it, times how large the thing is. |
| What is lost. | "the cost is their coherence, and their ability to prevent that cost stems from how resilient their spirit is" (Jordan, R-14). |
| What the loss is for. | "to prevent players/characters from spamming thread operations without penalty, so it's supposed to build up in increments or a big operation to discourage that player/character from doing it again without recuperation" (Jordan, C-2). |
| Mending. | Costs nothing in a sound place, and draws the mender back toward themselves (ruled 8 September, `06_operations.md`, section 6.8). |
| What losing all of it means. | You may keep your seat, but "become radically unknowable" (Jordan, `A-43`). |

So **what the Leap risks is already answered.** What is missing is the time, and a way of saying the risk in play.

**The options for time.**

| option | best case | against it |
|---|---|---|
| A whole season's work, as in *Ars Magica*, where long work is counted by the season ([its rules, chapter ten](https://redcap.org/page/Ars_Magica_5E_Standard_Edition,_Chapter_Ten:_Long-Term_Events), opened) | Grave, and rare. | Canon puts the Leap at "minutes, repeatedly" (`06_operations.md`, 6.8). It also takes the choice away: one working a season cannot be overdone, so the ruled purpose of the cost has nothing to do. |
| A number of days that grows with the size of the thing, as building does | Big things look big. | A person cannot stay under for days. It charges for size twice, in days and in self. |
| One day for each Leap; a great working is several Leaps on several days | Fits canon. It makes the ruled choice real: do it all this week and come back less yourself, or space it out and mend between. | The player must be told where they stand; see below. |

**The decision.** *A working takes a day, in person, beside the thing or the person you are working on. What is too great for one Leap is done in several, on days you choose; and what you risk is yourself: you come back a little less who you were, and rest or
mending brings you back, unless you went too far.*

What the Leap risks, as a player would meet it:
1. **In a sound place, working with the grain: nothing.** Mending a thing in a quiet town is safe, and does the mender good.
2. **Three things make it worse,** and each is a choice made beforehand: a torn place, a working against the grain, and a larger thing. A fourth is made inside the scene: after each thing done you may come back, or stay under and do another. Each one more is
   harder and strains you more.
3. **Failing to let go costs the day and nothing else.** You never left, so nothing could be lost.
4. **You are not shown a number for how much of yourself is left.** Those near you tell you that you have changed. This follows the threadwork design, which rules out "A Coherence meter its owner can read" (`threadwork_applications_part2.md`, section 10; design, not a ruling), and the rule that a person has a reading of the world and never the world itself.
5. Nobody dies of a Leap.

**What stays under Jordan's hold.** Threadwork is not put back by this. The answer above is what it will be on the day Jordan lifts the hold. Until then the torn places and what comes out of them are events, met with ordinary acts: going to look, asking, reporting, leaving
(call `C26` in `10_decisions.md`).

**What is truly left for Jordan: one thing, when.** My advice is to lift the hold once courts decide things and wars end (this letter's question 2, letter A's question 3). Four people in 46 can do it, and a fifth kind of scene will not mend a world whose other scenes do not finish.

**What it changes now, in the least code.** Two of the four rows on hold are not threadwork. `ED-IN-0515` names all four as Jordan's, so nothing is changed without their word; when they are next asked, these two can come off the list. `tie` is making a friend: it is in play, and was tried 128 times in world 0's first season. `telling_privacy` is
a setting for how private a conversation is. Only `knot` and `thread_read` are threadwork. Nothing else changes. When the hold is lifted: one day each in the table of how acts reach, as `thread_read` already has; the working takes the state of the place as an input, which the model lacks for the
Leap itself; and mending days count for the ruled return.

**What would prove it wrong**, once built: a practitioner who works five days running comes back no worse than one who spaces the same five over the season; or mending in a sound place costs anything; or the Leap is equally risky everywhere (canon's own test, `10_constraints.md`, P-15).

**How sure.** High on what is ruled. High on a day, since canon's minutes leave little else. The size of each strain, and how fast rest returns it, are invented figures in the old model (it says so) and must be found by running it.


## 14. The player's turn: choosing what to leave undone

**The question.** An old design gave each season a short list: four to nine openings, and three to five actions to spend on them (`player_agency_v30.md`, sections 4 and 6). The point was that you can never do everything, so choosing what to leave undone *is* the game. There
is no code for it and no plan. Does it stand?

**Today.** The two halves exist, but no screen joins them.
- *The scarcity is real for people with an office, and missing for everyone else.* I counted, for each of the 46 named people over the first season of world 0, the things that stood open and called on them (an empty post, a hungry town, an order, a petition, a challenge and the like):

  | | people | fewest | middle | most | more than five |
  |---|---|---|---|---|---|
  | holds an office | 30 | 2 | 8 | 87 (the King) | 24 |
  | holds none | 16 | 0 | 1 | 6 | 3 |

  Against that, each may start five meetings or fights, write five pieces, and spend ninety days. So a lord must choose, and an ordinary person has almost nothing to choose between: five of the sixteen had nothing calling on them all season.
- *The list is not.* A player is shown thousands of rows and no picture of what is calling (question 8).

**What was already ruled.**
- `A-48`: the list is "a list of questions for the player", and everyone else takes the first. "Triage is player gameplay." So the principle has been settled since November.
- Five meetings and five pieces a season, in ninety days (`R1`, `R2`, `R11`, `R23`), and the opening list is a plan (`R10`). These replace the three to five actions, and the action count that changed with difficulty.
- A threshold "may open a mandatory scene, never decide it" (`A-47`).
- "A character's choice makes change in society" (Jordan, August); events nobody causes act on the world (`ED-IN-0517`).

**The options.**

| option | best case | against it |
|---|---|---|
| Build the old design: a generator makes four to nine scenes each season | Tidy, and always a full plate. | It would give the ordinary person a full plate. But it invents scenes to fill a quota, one for "ambience", and prunes the rest where nobody sees, so what a player leaves undone would be something made up for them to leave. For a ruler the world already produces more than enough. It also carries a second budget beside the ruled one. |
| Drop it: the lists of question 8 are enough | Nothing to build. | A list of what calls on you does not tell you that you cannot do it all, or what happens if you do not. The loss is then an accident and not a choice. |
| Keep the principle and drop the machinery | The openings are the things that really stand open. The limit is the ruled one. What you leave is a thing somebody in the world wanted. | For someone without an office the lists are almost empty today. Something real has to fill them. |

**Precedent.** In *Pathologic 2* the story "unfolds in real time, which implies even greater freedom for the player because they can simply choose to do nothing on time. An event can end and the player will miss it"; and doing nothing "is not a mistake, it's a conscious choice"
([a talk by its narrative designer, A. Golubeva, 2019](https://gameworldobserver.com/2019/08/12/pathologic-2-narrative-design), opened). What makes leaving things undone weigh is that the player knew. The old design cites the same game for the same reason.

**The decision.** *Every season more will call on you than you can answer, and you will see it: what calls, what it would cost you in days, and what is likely to follow if you let it pass. What you leave undone goes on without you, and at the season's end you are told what became of
it, as far as your character has heard.*

**In what form.**
1. **The openings are the two lists of question 8**, "waiting on you" and "calls for you", **and a third, "what you want"**: your own aims, each with what you have heard that bears on it and who could help. Every one of the sixteen holds at least one aim and has heard some ninety things, so the third list is where their game is.
   Nothing is generated to fill the lists, and nothing is hidden to shorten them. The page shows the nearest nine or so by default, those that lapse soonest first, and says how many more there are. Nine is the
   old design's upper figure, kept as a starting value for the screen only.
2. **Each line says three things:** who or what is asking; what it takes (a meeting, a piece of writing, so many days with the road); and when it lapses, or that it will wait.
3. **The plan shows what is left** of the five, the five and the ninety days as you fill it. A line that no longer fits says so.
4. **At the season's end, a short account of what you let pass:** "You did not answer Inge Baralta; they took it to the court at Gransol." Only what your character has heard goes in it.
5. **Difficulty does not change how many actions you have.** The person you choose to play does. A ruler has more calling on them than anyone else, and the same ninety days.
6. **Event cards, once built, add openings for everyone,** which is what Jordan asked them for: something that happens, about which people must choose (`ED-IN-0517`).

**What it changes, in the least code.** The first list comes from the mark question 8 adds. The third is the character's own aims, which the seat already sends on the character sheet, joined to what they have heard about the same people and places. What an opening costs is known already (the table of how acts reach, and the length of each road). When it lapses is known for a court, which has its
day; for the rest the line says "until somebody else settles it" until a rule gives it a day. The
account at the end is one reader over the openings shown and never taken, joined to what the character has since heard. The scene generator, its seven steps, its pruning, the scenes watched without acting, and the action count by difficulty are not built.

**Depends on.** Questions 8, 9, 10 and 11. Letter C question 4 (empty posts), since vacancies are part of what calls.

**What would prove it wrong.** Played by someone new: at the season's end they cannot name one thing they chose to let go. Or, in worlds 0 to 2: the three lists together hold five things or fewer for most people without an office, so nothing has to be left (the first two alone fail this today); or an opening somebody ignored was never taken up, lapsed or
worsened by season's end.

**How sure.** High that the principle stands, since it is ruled. High that a generator is not needed for a ruler. Medium that aims and event cards are enough for the ordinary person: I counted the aims and did not try the list. Medium on nine lines, which only a player in front of a screen can settle.


## 15. How the other people choose: the matter first, and then the way?

**The question.** When a computer-played person chooses, every possible act is one ticket in a draw, weighted by its worth. In December, thirty near-identical acts ("bind this one, bind that one") held thirty tickets and crowded out the single important one. Should the draw first
pick what to deal with, and only then how?

**Today.** The December finding was true of an older version, and has mostly been cured. Three things changed. The act that flooded (`oblige`, binding oneself to an office) is now offered only for offices of one's own faction, so the register's row `H-493` is out of date. All tickets for the same act
upon the same person or thing now share one draw. And a person does some forty things in a ninety-day season, not five. (Row `H-1596`, also named to me, is about something else: whether acts record what caused them.)

Measured on `main`, world 0 to 2, one season each, 684 choices by named people:
- **Nothing important is crowded out any more.** The kind of act a person thinks worth most comes first on their list in 84 choices of 100. It is done in that same stretch of days in 61, and at some time in the season in 94. Where it is not done, two times in three they had already done it earlier.
- What crowds the list now is **ways of doing one thing.** An agreement with one person on one matter appears once for each of its forms, a lesson once for each skill, a questioning once pressed and once calm. They are worth the same, or a hair apart, so they stand in a row.
- **And the way is never chosen.** All 296 agreements in the three worlds were homage, the first on the list of forms. In world 0, 440 of 445 questionings were pressed, and 74 of 123 lessons were in arguing, the first skill in the alphabet. (And 28 of world 0's 100 agreements were the same homage offered to the same person a second time: the first paper never reaches them, question 5.)

So the two steps asked about are half there: the draw already settles *what, and with whom*. The second step, *how*, is missing.

**What was already ruled.** `A-24`: what is in doubt is drawn. `A-48`: a person deals with one question at a time, and "NPCs take the first". So the matter is already settled before the draw begins. The code has the rule needed here, four times over, for other acts: "a base and its variants are one opportunity,
so one of them stays" (`settle_confidences`, and with it `settle_efforts`, `settle_conclusions` and `settle_answers`, in `decision/choose.py`).

**The options, each tried** (one season, worlds 0 to 2, against today):

| | the worthiest kind of act is done in that stretch | of the three worthiest kinds, done in that stretch | how many kinds of act are in real use, by world | how unlike two people's seasons are (0 the same, 1 nothing shared) | forms of agreement used |
|---|---|---|---|---|---|
| today | 61 in 100 | 51 in 100 | 22, 26, 24 | 0.73, 0.77, 0.73 | 1 |
| draw the kind of act first, then which one | 58 | 51 | 22, 30, 24 | 0.72, 0.76, 0.73 | 1 |
| draw the matter first, then the way | 60 | 52 | 24, 28, 22 | 0.73, 0.74, 0.71 | 1 |
| **settle on one way for each person and matter** | 60 | 51 | 23, 28, 24 | 0.74, 0.78, 0.74 | 5 |

**Variety.** No way of drawing changes what gets done, because worth already decides it. (On the list itself the two-step draws look better: they bring more of the worthiest kinds near the top. It does not carry over into what people do, so I set it aside.) Settling on one way does two things the others cannot: the forms of agreement come into use,
and the list a person weighs falls by almost half, from about 79,000 rows a season to 43,000.

**Character.** Also hardly moved. What makes two people differ is what things are worth to them, not how the tickets are drawn. The differences between the four rows are too small to mean anything in one season.

**Research.** The December worry is a known fault of drawing by weight: add a second bus that differs only in colour, and buses take two thirds of the travellers in place of half. The cure in the literature is to treat near-copies as one choice, with the choice among them made inside it
([M. Kovach and G. Tserenjigmid, 2021](https://arxiv.org/abs/2112.07155), abstract opened; the bus example is from a search summary). In games, *Zoo Tycoon 2* sorted options into ranked groups and drew only within the best one
([K. Dill, "Dual-Utility Reasoning"](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter03_Dual-Utility_Reasoning.pdf), pages 24 to 26, opened). That is stricter than wanted here: a person who only ever does the most pressing kind of thing has no life besides it.

**The decision.** *A person decides what to do and with whom, and then the best way to do it: one way, not each in turn. Where two ways seem equally good to them, it is left to chance.*

**What it changes, in the least code.** One more function of the kind that exists four times, or better, those four and this one made into one: of the ways of doing one act, with one person, about one thing, keep the worthiest, and draw between equals. It runs before the main draw, which stays as it is. The player sees one line for the act,
with its ways beneath it, which also shortens the player's list (question 9). It is not needed for speed (question 11). `H-493` is closed as met.

**Depends on.** Letter C question 9, and strongly. In my trial the forms were spread by chance alone, and 28 of 100 agreements in world 0 became offers of capitulation, picked by nothing but chance. Until each form is worth something different to the one who offers it, this rule replaces one foolish habit with a random one. The two must land together.

**What it does not cure.** Two scenes in three are still decided by chance, in every version tried, because so many options are worth the same to a person. No way of drawing mends that. Giving things different worth does, and that is the work of the other questions: what a want is worth once met, what a form is for, who is feared.

**What would prove it wrong.** Over two seasons in worlds 0 to 2: one form makes up more than two thirds of agreements; or the worthiest kind of act is done within the season less often than today's 94 in 100.

**How sure.** High that a two-step draw is not needed and that the way is not chosen today: both were measured, in one season of each of three worlds. Medium that settling on one way makes better stories: that waits on letter C giving the forms different worth.
