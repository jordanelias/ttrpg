**No, not as written. Yes, once the nine changes below are made.** No decision sets out to overturn a ruling, and none needs starting again. Three would go against Jordan's words as they stand (A8 as its branch is coded, A11's test for a war, D15's "best way"), and three rest on parts of the game that do not work today (hungry crowds, lords' stores, people's aims).

Judged: A at 58e516f89, B at 1ffadac29, C at 626931b0b, D at 7a2a7a1e (fifteen questions, the last version of 11), against `origin/main` 303638db5. "V1" and "V2" are the coordinating session's test files, `harvest/out/V1.md` and `V2.md`; I used their results and did not repeat them. "R1" is its list of unrecorded rulings.

## What must change

1. **A8.** A unit must still break of its losses between 15 and 30 per cent. The branch it lands has deleted that.
2. **A1.** Living in a town, or visiting it, is not occupying it. Only soldiers who marched in occupy it.
3. **A3 and A11.** A war passes to whoever inherits the seat. The head's consent is asked for when a war begins, never again.
4. **A7.** Something must refill a lord's store, or every army abroad lives on a stock that only runs down.
5. **B2, B3, B4.** A crowd must know that it is itself hungry. Today it mostly does not, so it can neither ask nor rise.
6. **B2 with the strife content.** A town's refusal must cost its lord less than a won riot, and the terms on which a rising ends must be the same in both papers.
7. **C3.** A plot ends when its target dies or leaves the post.
8. **C6 and D14.** People must stop throwing their own aims away. This repair comes first.
9. **D15.** Draw between the ways of doing a thing by how much each appeals; do not always take the best. It lands with C9 or not at all.

## The table

| | verdict | the correction, in one sentence | why, and what I opened or ran |
|---|---|---|---|
| A1 | holds with a correction | A faction occupies a town only when its soldiers have marched in, and an army that wins a town is asked that day whether to keep it, hold it or leave. | V1 row 1: 16 pairs of town and faction read as occupied at the start with no war anywhere, and four towns were burned in one season of two worlds. A1 changes who fights at a march; it never mentions this second licence (`world_q.occupying_faction`), so **it does not close it**. The count it brings in, the town's own people, is the right one to use in both places. In its own trial no winner took the town. The townspeople's dead must also be written down (R1 row 1: "Casualties would be written on both sides"); A1 does not say where. |
| A2 | holds | | Battle never kills the named (ED-898). It holds prisoners at the winner's own seat, which is also the cure for V1 row 8 (captives sent to the enemy's court); that repair must land with it. |
| A3 | holds with a correction | When the one who declared dies, the heir takes the war on, and if it was over a wrong done to the dead person the heir is asked at once whether to make peace. | R1 row 22, opened: "war supersedes the character, typically, but if the casus belli is purely based upon the character running it, then the inheritors of that war will have justification in negotiating its end." A3 lists how a personal aim is met (custody, death, forgiveness of the wrongdoer) and forgets the death of the one wronged. |
| A4 | holds | | Read against A-57, A-58 and A-67 to A-70. |
| A5 | holds with a correction | A beaten army whose own town has just been lost goes to the nearest town its side still holds. | Its silence on that case is the only gap. R1 row 1 agrees with it: the army comes home smaller, and so does the winner's. |
| A6 | holds | | ED-WR-0079. |
| A7 | holds with a correction | Lords must first be able to take grain from their towns, and B5's harvest must be found again with armies eating. | Harvests go only into the town's store (`loop/matter.py`). I ran world 0 for three seasons with nobody acting: the duchies' grain fell from 1,040 to 988, 839 and 619. V1 row 13: every one of 50 attempts to take grain was refused, for want of a council that never sits. So the 240 to 560 grain at the start is all the war there will ever be. The rounding fault is one repair, not two (A7 and B5): `under_arms`. |
| A8 | holds with a correction | Keep the unit's own breaking point of 15 to 30 per cent losses beside the new rule, and let an unused reserve hold an army only until the next lull, when it goes in or the army leaves. | The principle is right: count men and not units, and let fresh men decide. The sentence that Jordan's 15 to 30 "stays, untouched" is **untrue of the branch it lands** (`mb-standing` deletes it). "30% the upper hand" (ED-MB-0031) is then broken: I saw pikes lose 33 per cent and stand. See the run below. Second, as worded, one small company kept back holds a broken army for ever; the lull rule is written for computed commanders and must bind players too. Not fit to ship until its own bar is met; A says so itself. |
| A9 | holds with a correction | Say that tiring under attack from two sides is already built, and land it with step 1 or say why not. | The table lists it as "left", at step 7. It is on `mb-standing` at 2ae70355e (`support_strain`), and is Jordan's own point that a pincer has the largest effect. |
| A10 | holds | | Agrees with D12. |
| A11 | holds with a correction | The head's consent is a condition for opening a war and not for its going on; and a peace must be able to end a private quarrel as well as a war. | A-20 is option B, whose text, opened, says the war "passes to his successor". A11 has `at_war` ask whether the seat's holder has put their name to it, so every succession would switch the war off while its record stays open. V1 row 7 and V2 row 7 saw that same fault already, in both wars tried. Second, C9 and D5 offer peace "on a war only", so land taken in a private ride could never be settled. Third, "press the head" exists only against a king: a duke's title can be taken only by a monarch who holds the duchy (Jordan, 12 October), nobody judges the Confessor (A-36), and the Grand Master's row says nobody. There it is drop it or ride. |
| B1 | holds with a correction | Missing hands and storms feed the draw A-54 ruled, with the steward's skill in it; they do not replace it. | A-54's answer puts wear on the same drawn ladder as weather and harvest, and a steward's skill bears on it. B1 lists the ruling and then writes a fixed rule. |
| B2 | holds with a correction | A rising ends when the thing it rose over is granted or has been gone two seasons, not after "two seasons without hunger"; the order that grants it is never blocked; and a lost province comes back by a grant or a march, never by waiting. | A well-fed town that refuses over a wrong would be released at once. And canon GD-3 counts two seasons with nobody in control as the start of a new power, which is the very moment B2 would hand the land back. The Church's one province has one town, so one riot would end it; see "Contradictions", 1. |
| B3 | holds with a correction | "Hungry now" must mean the crowd's own empty stomach, and the text must say that hunger is the only cause of a *riot*, not of a rising. | V2 row 2: 43 hungry crowds, none could riot, 1 could ask; the test looks for news about the store that ran dry, usually the duke's. The code's own note says the same. "The 80 % ceiling stands" is the row writer's sentence; Jordan's words in ED-SC-0097 are "yes, forgive small wrongs more often than not". |
| B4 | holds with a correction | The same hunger test; and "take nothing for a year" is worth nothing to a town until lords can take. | V1 row 13, V2 row 2. For more than one ask, see "Contradictions", 2. |
| B5 | holds | | The counting fault is real and is the best find in the set. 48 comes from three worlds with crowds only, and B says it must be found again after A1 and A7. |
| B6 | holds with a correction | The line on prisoners in a peace must cover every prisoner of that war, not only those under sentence. | A2 makes prisoners who have no sentence. GD-1 and ED-IN-0355 otherwise kept. |
| B7 | holds | | A-80. It adds readings to a tool that exists. |
| C1 | holds | | A-58, A-19 and canon agree. Watched with A1: an heirless house's towns do not defend themselves, which gives its officers a reason to hurry. |
| C2 | holds | | Fits R1 row 35, "Not everyone has to belong to a faction." |
| C3 | holds with a correction | A plot ends when its target is dead or out of the post, a new one may then be laid against the next holder, and a carried motion needs no further roll. | **It does not work as things stand.** V1 row 9: a dead target blocks any other plot for good. V1 row 11: Church posts still read "nobody"; C3 says it applies A-35 to them and must do so in the same step, or no plot against a Church officer is ever offered. (The Order's officers wait, by A-35.) No murder matches what was approved on 16 December. The other approved ending, claiming the post, has been dropped without a word and should be kept for a member who holds a title. |
| C4 | holds | | A-44 is later than the row it corrects. See D11 on speed. |
| C5 | holds | | **It works with those faults as they stand**: it needs no plot, and the throne has its own rule for removal. Against A-24 it holds: the vote is the draw (A-14), and the Church's answer is a person's choice. R1 row 36, "ratcheting of Church as faction until it attempts to seize lands and become a theocracy", is helped by it, since the Church gains a hold on every king. |
| C6 | holds with a correction | First stop people giving up aims to use up their letters, and call the order of the weights a session's proposal. | V2 row 1: aims fell from about 110 to 50 in one season at three worlds, and the one-line repair kept about 100. V1 saw 18 and 21 of 46 people left with no aim. Weight means nothing if the want is gone. Jordan's words are only "yes, smaller spans hold harder". R1 row 19 (an office must "inform the suite of choices available") is not touched: C6 weighs choices and removes none. |
| C7 | holds with a correction | Someone who fails in an attack on a guarded person is caught and lives; the three in ten is for arrests and for a victim defending themself alone. | A-96: "detain failed attacker", which its row records as always. C3 quotes it; C7 does not. |
| C8 | holds with a correction | Mend it where it arises: a deed belongs to whoever did it, for every deed and not only appointments. | V2 row 9: being refused friendship makes the asker like the refuser more, from the same function (`attributed_deeds`). |
| C9 | holds with a correction | Give reasons for the ways of questioning and teaching too, not only agreements, challenges and decrees. | My run: in world 0's first season every choice of form was an exact tie (6,317 agreements, 625 decrees, 100 challenges). |
| D1 | holds | | A-64; A-22. |
| D2 | holds with a correction | Say what a court does if the accuser was told and stays away: it rules on the papers, or sends the case off. | "A judge who finds nobody else in the room decides nothing", and the matter is heard "on that day and no other", so that day has no result. Its sixth cause was not tried, and trials stayed at none in world 1. |
| D3 | holds | | Its warrant for someone absent is R1 row 4, "warrant should be a thing". |
| D4 | holds | | |
| D5 | holds | | An accepted agreement must also bind: V1 row 3, none of 65 did. |
| D6 | holds | | Jordan's own distinction, and the check exists. |
| D7 | holds | | A-24 covers what is in doubt. A healthy rider on an open road is not, and letters and armies already make no roll. |
| D8 | holds | | |
| D9 | holds | | |
| D10 | holds | | |
| D11 | holds with a correction | Count C4's newcomers in the sum, and when a deed is forgotten keep the opinion at its faded strength and leave it open to forgiveness. | Two sets disagree: C4 lowers its limit of 94 people if the time is not met, while D11 says never fewer people choosing. All its timings are for 46. D's own sum gives ten seconds by season 5 and eighteen by season 10 without step 3, and step 3 is unmeasured, so "in the tenth season as in the first" is an aim, not a finding. Its reading of ED-IN-0319 and 0320 is right; I opened both, and `regard` does lose an opinion with the deed. But grudges fade today (`grievance_fades` is on), and storing one at full strength would make it permanent. |
| D12 | holds | | The claim after two seasons is also a road by which the Church can come to hold land (R1 row 36). |
| D13 | holds with a correction | Say "not ruled", not "Jordan has kept it". | See "What only Jordan can decide". |
| D14 | holds with a correction | The third list is empty for many people until C6's repair lands, and event cards will not fill it. | V1, V2: people lose their aims within three weeks. The cards designed bring about two a season for the whole realm. The ordinary person's turn rests on aims (C6), passing words (D1), joining (C2) and a town's refusal. |
| D15 | holds with a correction | Settle on one way, but draw it by how much each appeals; keep the draw that lets a less likely suspect sometimes be named. | Jordan (R1 row 39, requirement R-08): "characters may not make the optimal decision based upon their epistemic knowledge and personal inclinations". The draw among acts keeps that; "keep the worthiest" way does not. My run, world 0, 924 questionings: pressed is worthier in 97 of 100; a draw at the game's own setting would press 82 and stay calm in 18. The list is just as short. Merging the four existing rules into "the worthiest" would also delete the draw for suspects (`settle_conclusions`). |

## Contradictions between them

1. **Refusal makes riot pointless.** The strife content lets a town whose petition failed simply stop serving its lord. That wins everything a won riot wins, with no roll, no injury and no failure (B3's riot fails about 65 times in 100). No sensible town would riot, and a whole province could be lost with nothing ever at risk. *Smallest cure:* refusal shuts the same three doors, but a province is lost at once only by won riots; by refusal, only when all its towns have refused for two full seasons unanswered. Riot is then quick and risky, refusal slow and safe. This also protects the Church's one-town province. A refusal should be offered beside carrying the plea higher or letting it lie, and pass the same check as before, since J-6 says revolt must be "just ... possible".
2. **Three papers end a rising three ways.** B2: when it is granted "what it asked for". Refusal: "any grant ends it". The list of up to three asks: "granting some leaves the rest open". *Cure:* the rising ends when the ask that answers its cause is granted; the others stay open as complaints. For hunger that first ask is B4's one remedy. A petition carries only asks its reader can grant; another lord's part is another petition.
3. **Triggers other than hunger fit B3**, once it says riot and not rising. One older ratified line (ED-WR-0024, "gathering by petition and riot") allowed riot over other wrongs. It is not built, was made on delegation, and is replaced by refusal; the new row should say so.
4. **A quarrel may lapse.** The strife content keeps the rule that a quarrel ends "by an act ... and never by a clock". Jordan overruled that on 7 December (J-2, in a session's wording: a strand "may end by lapse as well as by terminal move"). Strike the rule.
5. **A8 against ED-MB-0031, A11 against A-20, D15 against R-08, C4 against D11:** in the table.

**Whole chains, followed by hand.** *Hunger, petition, refusal, riot, loss, war, peace* closes once hunger is read rightly and changes 4 to 6 are made. *Wrong, plot, motion, vote, lost office* closes with C3's repair. *Call, refusal, private march, capture, claim, peace* breaks at the end: no peace fits a private quarrel. *A king called to account* closes. *An heirless house* closes. One loop runs down and never recovers: lords' stores (A7). None runs away, though land won by private marches needs the watch A11 puts on it.

## Gaps no decision covers

- **How a lord gets grain.** Taking needs a council's leave and no council sits (V1 row 13). A7, B2 and B4 all lean on it. I did not trace where the need for leave came from; the planner should, before choosing.
- **The Church's reach for land.** A1, A3 and A11 leave it able to call for a war and unable to start one, having no soldiers. Its road to a theocracy is then only C5, C1's race and D12's claim. It should be able to raise men in its own province as any lord can.
- **Who acts for a captive or dead head.** A11 says nobody can declare. It should add that a captive ruler can still agree to a peace: A-23 suspends what they do through their seat, not their word.
- **The new power that rises from lost land** (canon GD-3) has no builder in any set, and B2 makes it reachable for the first time.
- **Plain repairs the decisions wait for:** agreements that bind (V1 row 3), an attacked leader able to accept peace (V1 row 16; D12 has the rule), a side favoured by the order it is handed in (V1 row 4), and courts called with nothing to hear (V1 row 20; D2).

## What only Jordan can decide

**Nothing.** Two things look as if they were, and are not.

**May a town that has refused its lord for a season raise its own ruler? Settled: not on its own word.** The strife content says self-governing towns are something "the setting has never had". That is mistaken.
- Jordan, September: "settlements can hold a publicly elected mayor, a publicly elected council, an assigned governor, or an assigned council" (`governance_spine.yaml`), and lords can "allow for mayoral elections to occur for a settlement **if they so wish**" (`hole_register.yaml`, line 986). So a town may choose its mayor, by its lord's leave. The means is not built, and Jordan said of that, "don't worry about it for now".
- Canon GD-3 says when land makes a ruler with no leave: two neighbouring provinces that nobody controls, for two seasons. One town after one season is far below that, and lowering the bar would change canon.
- So the author's "no" for v19 is right, for a better reason than the one given. What fits is small: let "let us elect our mayor" be one of the asks a lord may grant, with C4 supplying the person. Against B2 it is then an ending and not a second power; against C4 it stays true that somebody with the right to fill the post chose it. Until then a trusted person can speak for the town.

**Threadwork (D13).** Ruled, in order: it is in scope (ED-WR-0010, September); "Let's leave threadwork dead for now" (ED-IN-0413, 15 December); the game needs events nobody causes, threadwork among them (ED-IN-0517, 23 December). Not ruled: the four acts, which ED-IN-0515 lists as "not ruled here and still Jordan's", and how long a working takes. D13's day for each Leap, and that a Leap kills nobody, are proposals; they agree with canon (a quiet mending is "genuinely free"). Nothing in v19 waits on them. One thing for the planner to carry: ED-IN-0413 says the thread acts are deleted when the count of the nine requirements opens, unless revived; Jordan should hear that before it happens, not now.

## What holds and how I know

- **Rulings.** I opened the rulings named above in the ledgers, the November answers and canon, and R1's rows 1, 5, 19, 22, 36 and 39 at their source. The 30 per cent of R1 row 5 is the older statement; the later 15 to 30 (ED-MB-0031) contains it. The rest of R1's 65 rows I read there only; none cuts against a decision.
- **Pikes, my run.** Three units of 1,000 against three, four deep, six clashes, seeds 0 to 11:

| | decided | undecided | average lost |
|---|---|---|---|
| `main` | 12 | 0 | 19% |
| held branch, without the unit's breaking point | 1 | 11 | 20% |
| held branch with it put back | 8 | 4 | 22% |

  Putting it back mends most of what A8 calls its worst failure. I tried it without A8's own rule, which exists only in A's scratch copy.
- **Ways of doing a thing, my run:** world 0, one season. **Lords' stores, my run:** world 0, three seasons, nobody acting.
- **V1 and V2** on occupation, plots, aims, hunger, levies, wars and agreements: taken as reported.

**Not checked.** I ran no test suite, no long run with everyone acting, and no two decisions together. D11's timings, the new crowd rule in play, and everything the sets call untried remain untried. The order of building (A9, C) I judged only by reading.
