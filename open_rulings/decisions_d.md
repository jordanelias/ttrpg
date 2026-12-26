# Decisions, letter D: the season, word and the player's seat

Decided 26 December 2026 on Jordan's delegation ("For open rulings, have Opus run premise check, refer to precedents and research, and
scan overall videogame trajectory and previous rulings in order to decide best approach"). Each stands until Jordan reverses it. None
overturns anything Jordan has ruled; where an answer changes a rule that was only "approved for now", that is said.

**What was run.** The version of the game decided on is `main` at `303638db`, which holds the ninety-day season, petitions, marching, the
food ruling and the player's seat. "World 0, 1, 2" are the realm built from starting seeds 0, 1 and 2. Trials were made in scratch copies
and thrown away; nothing here ships code. Times are processor time on this container.

**How to read an id.** `R` numbers are Jordan's rulings on time (ledger rows `ED-IN-0518` and `ED-IN-0560`). `A-` numbers are Jordan's
answers of November (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`). `X`, `C`, `O` and `M.D` numbers are
calls made by the planning sessions of 24 December, not by Jordan, and may be changed
(`proposals/2026-12-24-coordination/10_decisions.md`, `11_time.md`, `14_days_design.md`). "#813" is the pull request that brought in the
ninety-day season.

## The decisions in one table

| # | question | decision | sure? |
|---|---|---|---|
| 1 | A word in passing to an office holder | You may speak in passing to anyone who does not stand above you. Someone whose office outranks yours must be asked for a meeting. | high |
| 3 | Judging a party on the road | Riding away does not save you: the court of the place you left may rule without you if word of it reached you. A prison sentence on someone absent makes them wanted, not held. | high; medium on the summons test |
| 4 | Public news | What is announced to the realm goes out by riders and is told in each town the day they arrive. Everyone in the town hears it; nobody rolls to notice. | high on one speed and no roll; medium on the pace |
| 5 | Agreements drawn up while the other side is away | Writing up terms alone is a written piece, not a meeting, and binds only the offer. An agreement is made when both are there: the paper changes hands in that meeting. | high |
| 6 | Which acts ask that both be there | What is done to someone's person, taken from their hands or said to their face needs both there; what is done by paper or office travels. Arrest and questioning already comply; seizing a paper and speaking at court do not. | high |

---

## 1. A word in passing to an office holder

**The question.** Two people are in the same town. May one simply speak to the other in the street, or must they ask for a meeting, which
costs one of their five for the season and may be refused?

**Today.** Anyone you have heard holds an office, of any rank, can be reached only by asking for a meeting
(`queries/world_q.py`, `reach_query` and `officers_heard_of`). Of the 46 named people, 33 hold an office. Counting every pair of named
people who stand in one town when the game opens, one can speak to the other in passing in 61 cases of 204 (the same in worlds 0, 1 and 2).
The King cannot have a word with his own steward in his own hall without spending one of five meetings.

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

Talk roughly doubles and nobody gives up a meeting for it, so passing words fill idle days and do not replace the meetings that matter.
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
  day. So a stranger at the far end of the realm can hear that a seat was taken away before the person who held it, whose letter is still on the road
  (#813, question 6).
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
The season took 122 seconds against 111 to compute.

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
fall to its lord (audit fault 5) should use the same riders. A war's news outruns its army, which takes ten days a stage.

**What would prove it wrong.** In worlds 0 to 2 over two seasons: fewer than three in four people in the realm hold the news of an emptied seat thirty days after; or
fewer empty seats are claimed than today; or a person learns of their own dismissal after a stranger who stands further from the court than they do.

**How sure.** High that the bystander's roll must go and that there should be one speed. Medium that a rider's pace is better to play than news at once, since no
one has yet played with stale news on a screen. If it is worse, the pace can be set to nothing and the rest of this decision still stands.


## 5. Agreements drawn up while the other side is away

**The question.** May someone draw up an agreement with a person who is not there, and when does it count?

**Today.** You may draw one up alone, and it costs you a meeting with nobody. In world 0, in both of the first two seasons, **every** agreement that was
drawn up (127 of 127) was drawn up with the other side in another town or on a road. Each took one of the maker's five meetings and three days. Of the 30 tried in season 1
with the other side in the room, none was held that season: the other side put every one off to another day. (#813 counted 32 of 101 as
made alone, on an earlier version.) And the paper then goes nowhere: across the first season of worlds 0 to 2, 98 papers were finished and
none was handed to the person it was for. The audit found the same on the older version: 769 drawn up, one attempt to hand one over.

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

**How sure.** High. Both halves follow rulings, and today's figures could hardly be worse.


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

