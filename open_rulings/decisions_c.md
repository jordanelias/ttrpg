# Decisions C: people, houses and power

Nine open questions, decided on Jordan's delegation of 26 December 2026 ("have Opus run premise check, refer to precedents and
research, and scan overall videogame trajectory and previous rulings in order to decide best approach"). Each decision stands until Jordan
reverses it. Nothing here is built, and no stored value was changed.

**How "today" was read.** All runs are of `main` at 303638db (26 December, with the ninety-day season, petitions, marching, the food ruling
and per-cell casualties in it), under Python 3.11. "The three worlds" are the ordinary world at starting numbers 0, 1 and 2, run with nobody playing, for two seasons
unless a section says otherwise. Trials changed the game's rules in memory only. The audit's figures are quoted only where marked, since the audit read older code.

**Sources.** A web page marked "opened" was read by a reading agent, which returned the sentences quoted; I read the Shoemaker page myself. Anything known only from a search summary says so.

**How to read an id.** `A-` rows are Jordan's answers of 12 to 15 November, in
`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`. `ED-` rows are in `registers/`. `R` numbers are the time rulings in `ED-IN-0518`.

## The nine decisions

| # | question | decision | sure? |
|---|---|---|---|
| 1 | Who takes the lands of a great house with no heir | The house's own officers may claim the empty seat, and whoever wins the seat takes the lands with it. No outsider may fill it while an officer of the house lives. | high on the rule, medium on how often it is contested |
| 2 | Who may admit someone to a faction | Its head, or an officer trusted to fill posts, when the person asks in person or is asked. They say yes unless they think ill of the person, who must first lay down any post held for another faction. | high |
| 3 | What a ripe plot allows | A motion to take the post away, on a named day, with the plot's members as its votes. No murder is added. | high on the form, medium on timing |
| 4 | Whether new people of name rise from the crowds | Yes. Whoever may fill an empty post can raise someone from the people of the place. Nobody appears unless someone chooses to raise them. Jordan ruled the wider cast in November (A-44). | high |
| 5 | How a king is called to account | A member of Parliament the King has wronged, and who got no redress in a season, may move to unseat them. Parliament votes and the Church must agree; then the throne is empty and the King yields or fights. | high, medium on the last step |
| 6 | Whether private wants drive what people do | Yes. Everyone opens the season with their own want. It counts for more than the call of office and less than a wrong just done to them. First, every want must be about the right person or place; today they are not. | high, medium on the opening turn |
| 7 | Whether a fight to a yield may kill | Never in a duel on agreed terms. In an arrest or in self-defence, seldom, since nobody agreed to terms there. | high, medium on the number |
| 8 | Whether the Crown is meant to buy off its enemies with offices | No. A ruler's own people come first and an enemy in arms last, behind a stranger. To buy an enemy off, the post is the price in a peace. | high |
| 9 | What breaks a tie between equally good choices | Reason first: each form of an act is offered only where it makes sense. What is still equal is settled by chance, the same way every time for the same world. List order never decides. | high, medium on the list of reasons |

---

## 1. Who takes the lands of a great house with no heir

**The question.** When a duke, duchess, king or the head of any other body dies and no family member can inherit, who gets the lands?

**Today.** I had the Duke of Varfell and the Duchess of Hafenmark die on the first day of world 0 and ran two seasons (`_die`, the game's own rule for
a death outside a fight).

- Their eight provinces and the towns in them belong to nobody: 10 of 18 provinces and 23 of 40 towns have no holder at the end. (Two of the ten
  were empty from the start.)
- Nobody claimed anything. All six surviving officers of the two houses held their posts throughout.
- The only attempt on either seat was the King's, who on day 33 offered the Duchy of Varfell to Lisbeth Ehrenwall. Ehrenwall was at war with the King at the time. It came to nothing.
- After one season 6 people had heard that Hafenmark's seat was empty and none had heard about Varfell's; after two, 15 and 5. Nobody ever learned of either death.

The claim itself is written and works when made by hand (`queries/world_q.py::heir_of`, `inherited_from`). It is never offered, because the list of acts
forms a claim only for seats that have a list of titles (`decision/options.py:495`), and land has none. Only the royal family and one Altonian have
any family tie in the data, so a duke has no heir to find.

**What is already ruled.**
- A-58: "Seats pass with holdings." Jordan has already tied land and seat together for conquest.
- A-19: when the royal line fails, the crown goes to a race of claimants, and nobody takes it by right.
- `ED-FA-0080`: heirs may inherit a title. A-75 (births) and A-44 (a wider cast "plus kin") will in time give houses heirs.
- `ED-IN-0339`: the game is a contest among four powers, Valorsmark, Hafenmark, Varfell and the Church.
- Canon (`03_canonical_timeline.md`, The Settlement): the Crown is "first among equals", and "Ducal authority cannot be unilaterally overridden". The Duchess is "unmarried, childless, heirless".
- The data already holds the answer for one house: Hafenmark's seat may be claimed by the Duchess's three councillors, "a contested race and no order"
  (`rosters.yaml: successions`, marked as an assumption for Jordan).

**The options, each at its strongest.**
- *The superior takes them.* It is simple, it was law, and it keeps every acre held. English law sent land to "the immediately superior feudal lord", and for good to the
  King where it was held of the King directly ([Escheat](https://en.wikipedia.org/wiki/Escheat), opened). But here the superior of both dukes is the King, so two deaths would hand the King eight
  provinces. The four-power game would be decided by two funerals, and against canon's plain words.
- *Anyone may race for them.* The most drama. It is what happened at Jülich in 1609: the duke died without an heir, the Emperor sent an archduke to hold the land, two claimants marched in
  "in defiance", the local estates helped govern and swore to them, and the land was at last divided
  ([War of the Jülich Succession](https://en.wikipedia.org/wiki/War_of_the_J%C3%BClich_Succession), opened). But the game already gives outsiders that road: they may march (A-57, A-74). They need no second one on paper.
- *Nobody takes them* (today). The house dissolves and the map fills with holes that nothing refills.
- *The house's own officers claim them.* It keeps the house in the game, makes its officers matter, gives a player in a minor post a sudden road upward, and leaves outsiders the choice of
  force, bribery or backing a claimant.

**The decision.** *When someone who holds a great seat dies with no family to follow them, the seat falls to a contest among the people who hold that house's own offices, and
whoever wins the seat takes the lands that went with it. No outside lord, the King included, can hand the seat to someone else while any officer of the house is alive; they can only persuade, buy or
march.*

Three plain consequences. Family comes first, in the order already built (husband or wife, child, brother or sister, parent). A lesser lordship inside a house goes back to that house's head, who grants it
again: there the superior and the house are the same side. If a house has nobody left at all, its lands stand empty until taken by march.

**How it is built.** One rule replaces a list.
1. For a head seat with no living heir, the claimants are the holders of that faction's other seats. This is read from the offices data, so the hand-written row for Hafenmark is deleted and Varfell, the Guilds and
   every party founded in play are covered. The King's own list stays (A-19).
2. The dead holder's land passes with the claim: `inherited_from` answers for whoever now holds the seat the dead person held, and the act that opens the seat opens the lands in the same write. A half-won claim holds both for the
   same term.
3. `confer` stops filling a head seat that is "elected" while that faction has an officer. The rules file already names this narrowing as owed.
4. News that a seat is empty reaches everyone, as Jordan ruled (A-32). The fault that hides it is number 3 in the audit's list and must be repaired first, or nobody claims.

**Depends on.** Fault 3's repair. Question 4 below, for houses that run out of officers. A1, whose draft says every *held* town is defended by its own people: a town of a house with no head is not held, so an unsettled succession is also an open door, which is a good reason to settle it fast. A3, whose draft lets a war name a place:
land nobody holds has no enemy to name, so I assume it may be entered without one, as today. D12's table lets whoever holds every town of a province for two seasons claim its seat; that is the road by which an outsider who marched can win an heirless duchy, and it stands beside the officers' claim.

**What would prove it wrong.** Kill both dukes at the start of worlds 0, 1 and 2 and run four seasons. It is wrong if a seat with living officers stands empty for more than two seasons in most of them; if the
same office wins every time (the race is then no race); or if fewer than two people ever claim the same seat, since then there is no contest to watch.

**How sure.** High that the lands must follow the seat and that the King may not simply take them: ruling, canon and an existing row agree. Medium on whether enough officers will claim: in the audit's older version three did for
Hafenmark once they were told, and I did not repeat that on `main`.

---

## 2. Who may admit someone to a faction

**The question.** A person wants to join a faction, or a faction wants a person. Whose word makes them a member?

**Today.** The rule exists and nobody can use it, so nobody joins.

- The code already says who may admit: the holder of the faction's head seat, or a member whose post carries the power to name people to posts; and any member where a faction has no such post, as with the Guilds (`state/gate.py::may_admit`).
- The words that would admit someone are never formed. In three worlds over two seasons, 140 separate attempts were made by a person to join a particular faction. **Not one succeeded.** Two or so members a world left.
- In 80 of the 140 the person knew somebody with the right to admit them. The other way about, 41 written offers went from someone with that right to an outsider, and none reached a yes.
- Allowing those written offers to count as an admission changed nothing at all: the world came out identical after a season at world 0, because the people who were offered are not the people who ask.

**What is already ruled.** `Office.binds` has one value, "members by admission". A-105: a post holder from a foreign faction "should be uncommon". `ED-IN-0338` and `ED-IN-0335`: a post binds its holder to the faction's duties, and a major betrayal "should take a significant series of
events". A-46 counts leaving a faction as a move in the strife. The workplan (v17, head section 6) held this item for want of a design on the admitting side.

**The options.**
- *Its head, by offering* (the audit's advice). Simple to picture. But it answers the wrong side: people ask three times as often as heads offer.
- *A council or a sponsor.* Slower and more political. Most factions have no council that sits, so joining would stay impossible.
- *The person asks, and someone with the right to admit says yes or no.* It fits what people already try to do, it is a scene between two people, and the yes or no already has a rule.

**Precedents.** The old ceremony was exactly this: "The vassal would announce he wished to become 'the man', and the lord would announce his acceptance"
([Commendation ceremony](https://en.wikipedia.org/wiki/Commendation_ceremony), opened). In Bannerlord "only the leader of a faction can appoint you as a vassal", and will accept if you are not in bad standing with them
([Gamepressure](https://www.gamepressure.com/mount-blade-ii-bannerlord/faction/zdd351), opened).

**The decision.** *To join a faction you go to its head, or to an officer the head trusts to fill posts, and ask; they say yes unless they think ill of you. If you hold a post for another faction, you must lay it down first, and taking the new pledge ends the old one, in the open.*

A head who wants somebody uses the same meeting from the other side: they go and ask, and the person says yes or no. A crowd cannot join.

**A trial.** I played those rules in memory at worlds 0 and 1 for two seasons. People asked 119 times: 86 times by someone holding a post elsewhere, 19 by someone who knew nobody to ask, 6 turned down for dislike, 8 told yes. **One person joined in each world**, where nobody does today: the Princess's Altonian husband
went over to the Crown (and, since the trial did not stop it, to the army's party as well, which the rule about one pledge forbids), and Orm, a warden from the far south, joined the Crown. Judged by what people knew at the end of the second season, the pace would rise a little, to 2, 2 and 4 people in the three worlds, among them the spymaster the King
dismissed, going to the Guilds. That is about right: enough to notice, few enough to matter.

**How it is built.** The pledge to a faction gains the other person it needs: whoever may admit. It then uses the meeting, and the yes or no, that the ninety-day season built for every such approach (`choose.answer_request`: no if they dislike who asks, otherwise yes). The accepted pledge closes the old
one in the same act. The unused sentence of admission (`admission_stands`) is deleted. The act is offered only to someone who holds no post elsewhere and knows a person who may admit them, so the list stops offering what must fail.

**Depends on.** Nothing in the other sets. It feeds question 1 (houses keep members) and 5 (who counts as whose vote).

**What would prove it wrong.** Over eight seasons at three worlds: nobody joins; or more than one named person in ten changes side in a year; or one faction gains members in every world while the others only lose.

**How sure.** High. The right to admit and the yes or no are both already in the code, and the played trial gave a pace a player could follow. Two worlds and two seasons are a small sample.

---

## 3. What a ripe plot allows

**The question.** People form plots against office holders and draw others in. What can they then do?

**Today.** Nothing. After two seasons in the three worlds there are 39 living plots, nearly all of two people (17, 8 and 14).

- A plot is meant to end by the plotters taking the post away or claiming it. That was put to Jordan as "the bloodless form" and approved on 16 December ("Approve rulings", workplan v16, item C7; the plan itself marks as an assumption that
  those words covered it). **In none of the 39 could any member do either.** None holds the authority to strip the post, and none holds a title to claim it.
- 31 of the 39 aim at a post that nobody in the game has the power to take away: most Church posts, both dukes, the army's Grand Master, the Restoration's leader.
- Most invitations fail: at world 0, of 253 tries, 17 laid a plot; the rest were declined, refused or missed the person.
- Three charges for plotting were brought in the three worlds together.

**What is already ruled.** The bloodless ending above. A-16 lets a person kill "of his own motive", rarely, out of grievance and hatred, whether or not there is a plot, and A-96 has a failed attacker "caught and detained, always".
A-35: a head may strip an officer, "by a resistible draw", Church officers included. A-36: nobody judges the Confessor. A-14: a vote is a draw on each voter. `ED-IN-0338` asks for betrayal to need "a significant series of events".

**The options.**
- *One deed on a named day: an attack, a seizure or a motion* (the audit's advice). Vivid, and what players of such games expect. But an attack is already open to anyone who hates enough, so the plot would add only better odds of murder, and it
  goes against the bloodless ending already approved.
- *Leave plots to the courts.* No work. A plot then exists only to be punished, and today 39 living plots have brought three charges and no story.
- *A motion to remove the person, with the backers as its votes.* It uses the paper, the hearing and the vote that exist. It turns a secret into a public day.

**Precedents.** In 1387 and 1388 five English lords went after the king's favourites, and did it by "calling the 'Merciless Parliament' of 1388 to pass judgement"
([Lords Appellant](https://en.wikipedia.org/wiki/Lords_Appellant), opened). In 1376 the Commons brought two of the king's men "before Parliament"; one of the two cases is the earliest impeachment recorded
([Good Parliament](https://en.wikipedia.org/wiki/Good_Parliament), opened). Crusader Kings III builds a scheme in secret, adds helpers who raise its chance, and then strikes, with discovery as the
risk (from search summaries only; the game's own pages would not open).

**The decision.** *A plot is a secret count of votes. When its members judge they have enough, one of them brings a motion to take the post away from its holder, on a named day, before whoever has the power to take
it; every member who turns up counts for the motion, and the holder's sworn people count against it.*

There is no ripeness number. A plot of two may move at once, with poor odds; each recruit improves the odds and is one more person who may talk. That choice, strike now or recruit one more, is the game in it. Killing stays outside: a plotter
who hates enough may still attack on their own account, under A-16.

A plot is offered only against a post that somebody could be asked to take away, and the player is told who that is before joining. So nobody plots to vote out the Confessor, whom nobody judges.

**How it is built.** `petition` may name a post as its matter, but only the post of the asker's own live plot, or (question 5) the throne; `world_q.petition_seat` already reads such a paper. The hearing is the one that exists. In the vote, a
member's pledge to the plot counts as a declared vote; `conspire` keeps its two pledges and gains nothing. If the motion carries, the paper it makes lets the superior strip the post, as built for the King's seat. If it fails, the names are public and the
holder holds it against each of them. A-35 is applied to the Church posts whose rows still say "nobody".

**Depends on.** Question 5 (one motion serves both). D2, whose draft has a matter heard on its named day and no other, with everyone it concerns told in time: the holder therefore always gets warning of the motion. B's and the petition work's answer on who sits when the usual judge is away: I assume another member of the same bench does. The repair that lets a warrant reach an officer (audit, fault 10), so that a
discovered plot has a cost.

**What would prove it wrong.** Over worlds 0 to 2 and four seasons: no motion is ever brought by a plot; or more than half of plots bring one in the season they are formed (then secrecy means nothing); or motions carry more than half the time, which
would empty offices faster than they fill.

**How sure.** High that plots need an ending they can reach, and that the bloodless one is the ruled one. Medium that computer-played plotters will wait for backers rather than move at two; the runs just named are what will show it.

---

## 4. Whether new people of name rise from the crowds when offices stand empty

**The question.** The world opens with 46 named people. May others appear, and when?

**Today.** No. In three worlds after three seasons: 46 named people, none new, none dead. Posts grow, because dukes found lordships: from 37 to 48. Empty posts go from 3 to 6, 4 and 6, and one person holds as many as six. The audit's one long run (older code) ended with 40 people and 19 empty posts.
No birth rate exists in the settings, although births are ruled in.

The means exists. If an order is sent to a clerk nobody has ever met, that clerk comes into being where the order was given, with a name and descent drawn from the crowd living there (`loop/census.py`; its 13 tests pass on `main`). It never happens in play, because nobody sends such an order.

**What is already ruled. This question was answered in November and later forgotten.**
- `ED-WR-0011` (13 September): "for now, is just the 46 NPCs we built. We will return much later."
- **A-44 (12 November), later and so in force:** the cast is "about 94 generated persons plus kin, capped". The choice put to Jordan was "46 only" or a generated supporting cast.
- A-75: children are born in play as named persons. They take years to matter.
- The coordinating files of 24 December asked the question again and built on "no" as a default, citing only the September row. That default was the coordinator's. A-44 stands over it.
- The architecture's own law: no clock creates people; a person appears because somebody's act calls for them.

**The options.**
- *Never; let the cast dwindle.* Every face stays authored. A long game empties, and A's answers on death become impossible to afford.
- *Refill on a timer.* Easy, and against the law above.
- *A new person appears when someone with a post to fill reaches past the people they know.* It comes from a choice, it belongs to a place, and the newcomer owes somebody.

**Precedents.** English kings of the fifteenth century raised "new men", "granted ministerial positions because of their own skills rather than because of a noble background", so that the great families "were not allowed to become over-mighty"
([New Men](https://en.wikipedia.org/wiki/New_men), opened). In *Shadow of Mordor* an unnamed fighter who survives or wins is promoted and becomes someone ([page](https://en.wikipedia.org/wiki/Middle-earth:_Shadow_of_Mordor), opened).

**The decision.** *Yes. Whoever may fill an empty post can always choose to raise someone from the people of that place, and that person then has a name, a home and a patron. Nobody appears without someone choosing to raise them.*

The newcomer is a stranger to everyone but the one who raised them. A ruler prefers people they like, and prefers a stranger to people they dislike; that is already how a candidate is weighed, and it is what decides when a newcomer is chosen. Newcomers hold at least one post by nature, know few people, and
begin with ordinary skill. They are of name for good: they can be befriended, dismissed, sent to court, fought and buried.

**How it is built.** The list of candidates for an empty post gains one line, "someone of the place", which names a person who does not yet exist. The refusal that already calls a clerk into being (`person.demanded`) then does the same for a post, and the appointment follows once they exist. They start sworn to the
post and thinking well of the one who raised them. The limit is A-44's: no more than 94 such people at once.

**Depends on.** D11, whose draft wants the game back within ten seconds of Continue, in season ten as in season one. Each person adds computing time, and A-44's option warned that the full number "doubles a season's cost"; if the ten seconds cannot be kept, the cap comes down, not the rule. The names file is written. Question 7 here (deaths) depends on this one. B7's draft calls a long game healthy when there are as many named people at the end as at the start, give or take a tenth. I read that as a floor: A-44 allows the cast to grow with the number of posts. B2's draft notes that a province which has
thrown off its lord then has no leader of its own; that stays true until the insurgency canon speaks of is designed.

**What would prove it wrong.** Three worlds, eight seasons: more posts stand empty at the end than at the start; or newcomers hold more than a third of all posts, which would drown the authored cast; or rulers raise strangers while people they like stand idle.

**How sure.** High on yes, since Jordan already said so. Medium on the single way in: a leader thrown up by a riot is a good second way, but it belongs with B's answer on riots and I have not added it.

---

## 5. How a king is called to account

**The question.** Can anything the King's subjects do cost the King the crown?

**Today.** On paper, yes; in play, no.

- The rules hold one route: a motion naming the throne, carried by a bench, then the Confessor's act to remove.
- Read in the three worlds after two seasons: while the King is on their own land or the Church's, every bench that may judge them belongs to the Church (the Confessor, the Cardinals, the Inquisitor). A duke may do so only while the King happens to be standing in that duchy, as in world 1. So the written route has the Church on both sides of it and
  Parliament nowhere.
- Nine petitions named the King and none was ruled on. Seven attempts to open a case against the King, by both dukes and a Cardinal, were all refused as beyond the asker's right. None could ask about the crown, since a petition can name only a person or a place.
- I ran the route by hand 200 times with untrained people. The motion carried in 73. With a carried motion already in hand, the Confessor's act then removed the king in 5 of 200. A second roll that nearly always fails sits on top of the vote.

**What is already ruled.**
- Canon: the right to rule rests on deeds and "is rebuttable: the Coup Counter and Motion of No Confidence are the enforcement mechanisms" (`03_canonical_timeline.md`, line 92).
- H-90, Jordan: "Sovereign power is uncontested and absolute ... there is a Parliament, so there is no monopoly of power in the ruler" (quoted from the parliament survey, `08_orders_and_parliament.md`).
- `ED-IN-0353`: the realm has one Parliament. Its members, marked as an assumption, are holders of seats at province rank or above and people with a recorded deed of service.
- `ED-IN-0339`: after the breakdown, royal factions "warring with each other while still meeting in parliament".
- A-19: when the throne empties, the heir, the consort, the princess and both houses' heads may race for it.
- The Church's part is in the root lore and the early design: Parliament votes, then the Holy See "concur or refuse", and a refusal strengthens the Church (`worldbuilding_v30.md` 6.2, archived).

**The options.**
- *Keep the Church alone* (today, in effect). Simple, but it makes the Confessor the only check on the King, against canon and H-90.
- *Parliament alone.* Cleaner and faster. It removes the Church's best lever over the crown, which the lore calls "structural veto over regime change", and one of the four powers loses its reason to be courted.
- *Parliament and the Church together.* Two different kinds of person must be won, in public. Slower, and it gives the King two places to fight back.

**Precedents.** Magna Carta's security clause (1215): the wrong is notified to four of twenty-five barons, who put it to the king; he has forty days to mend it; only then may the barons act, "saving harmless our own person, and the persons of our queen and
children" ([clause 61](https://avalon.law.yale.edu/medieval/magna.asp), opened). Both English kings unmade in the period went by lords and clergy together: in 1327 "the leading barons and clergy" agreed to remove Edward II; in 1399 a bishop read the articles and
lords and commons accepted them ([Edward II](https://en.wikipedia.org/wiki/Edward_II_of_England), [Richard II](https://en.wikipedia.org/wiki/Richard_II_of_England); these two pages were read partly in summary).

**The decision.** *Any member of Parliament the King has wronged, or whose petition the King has ignored, may first put the wrong to the King; if it goes unmended for a season, they may bring a motion to unseat the King, on which Parliament votes and the Church must then agree. If both do,
the throne is empty that day, and the King, who keeps their life, family and duchy, must accept it or fight.*

The King does not sit on their own case. If the Church refuses, the motion dies and everyone knows who voted. There is no second roll after the Church agrees: the vote was the contest. A king who will not go declares it by staying, and that is a cause for war.

**How it is built.**
1. The wrong and the ignored petition are both already read (`grievance_against`, `petition_ignored_by`); either one opens the motion. Nothing new is stored.
2. `petition` may name the throne (the same line question 3 needs).
3. When the form of hearing is Parliament's, a member's seat counts as reaching the whole realm. That is one line in the test of who may judge, and it is what puts dukes and lords on the bench. The member of highest rank who is not a party presides.
4. The Confessor's act on a carried motion succeeds without the contest roll. The rest of the route stands as built, and the crown then goes to A-19's race.

**Depends on.** Fault 3 (news of an empty seat) and question 1, for what follows. It does not clash with B4, whose draft gives a request about land to whoever the King has set to govern that land: that is for a King who is away, and this is for a King who is the accused. B4's draft (a request left waiting is held against the King) supplies the
ignored petition that opens a motion here. D2 gives the motion its day, and D3's draft, by which riding away does not save the accused once word has reached them, stops the King from escaping the vote by staying on the road.

**What would prove it wrong.** Give every lord a standing wrong against the King (the audit's "grievance flood") and run four seasons at three starting numbers: it is wrong if no motion is ever voted on, or if the King falls in all three within a year. In ordinary play a king should fall
seldom: more than one in three worlds over eight seasons would be too many.

**How sure.** High on Parliament and Church together: canon, H-90 and the lore all point there, and only the wiring is missing. Medium on letting the act succeed outright. A-24 asks that outcomes be drawn, and I read the vote as the draw; if Jordan wants the last step drawn too, its odds must be far better than 1 in 40.

---

## 6. Whether private wants drive what people do, and how strongly

**The question.** Each named person has a want of their own: "Keep Elske safe", "Take the Crown by right of deed". Should it steer what they do, and how does it rank beside liking and duty?

**Today.** It steers almost nothing, for three reasons. The first two were not known before this work.

1. **The want is filed against the wrong person.** Each want is a line of text with a target, and the targets do not match the text. The Duchess's "Take the Crown by right of deed" is about Hedda Kronvald, a Crown officer. The Treasurer's "Keep the Crown's accounts sound" is about Sigrid Torsvald, a soldier. "Keep Elske safe" is about Njal Torberg.
   The cast file says how each target was picked (`npcs.yaml`, column `tie`): 12 were named in an old test text, and 34 were dealt out in list order to someone of the same institution, the same roof or the next house. The wants were later rewritten and the targets kept.
2. **The want seldom gets a turn.** In three worlds over three seasons the named people chose what to take up 1,900 times. It was their own want 23 times, about 1 in 80. Nine turns in ten, crowds included, answered news.
3. **The want has no weight.** By the code's own note it scores nothing (`decision/choose.py::aim_term`).

**What is already ruled.**
- **R25, Jordan: "yes, smaller spans hold harder".** The order written for that ruling runs from weakest to strongest: the times, the government and one's office, a trouble one is party to, **one's own want**, something just done to one. It adds that "a weight for a person's own want ... does not exist yet" (time model, part 11, section 4).
  The workplan's card for it (GRADES) left the want's weight "not decided". This decides it.
- `ED-IN-0335` and `ED-IN-0338`: office and faction shape conduct, and grave betrayal needs a long lead-up.
- `ED-IN-0352`: a weight on a choice is allowed; the dice of outcomes are not to be touched.
- `AR-04`: among the things a choice reads are "pursuits convictions ambitions goals obligations demands".

**The options.**
- *No: wants only direct attention*, as now in principle. People stay creatures of news, and one turn in eighty is their own.
- *Yes, half as strong as liking* (the audit's advice). Sensible, but it puts the want below the call of office, against R25.
- *Yes, ranked by R25*: stronger than duty's call, weaker than a fresh wrong.

**A trial.** I read the 46 wants and gave a fitting target to the 29 whose own words name or plainly imply one. I then gave each person's own want the first of the season's five stretches, unless something else already did, and weighed acts that help or harm the wanted thing. One season, three worlds.

| | today | right target, a turn, small weight (2 steps) | the same, weight as R25 asks (6.5 steps) | (control: same rules, dice rolled again) |
|---|---|---|---|---|
| stretches spent on one's own want, of about 225, crowds included | 8 | 46 | 46 | 8 |
| acts aimed at the wanted thing, by those 29 people | 6.2%, 7.6%, 6.8% | 10.4%, 8.6%, 9.5% | 9.6%, 10.1% (two worlds) | 6.8%, 6.8%, 7.0% |
| acts that differ from today's | none | 29%, 36%, 33% | 29%, 37% | 45%, 47%, 43% |

Weight alone, without the turn, did little (6.8%, 8.4%, 7.5%). **The turn does most of the work, and the exact weight hardly matters**: the stronger one makes nobody obsessed.

**Precedent.** Characters in *The Sims 3* choose among scored actions by weighted chance ([Utility system](https://en.wikipedia.org/wiki/Utility_system), opened); the game here already works so, and a want is one more reason in the score. The season's plan is Jordan's own device (R10: the opening slate is "Plan").

**The decision.** *Yes. Everyone opens the season with what they want for themselves, unless they are called to something. When it comes to choosing, their own want counts for more than the call of their office and for less than a wrong just done to them; whom they like and dislike goes on counting beside it.*

So a loyal officer is loyal most of the time, and once a season is a person with a purpose. A player can learn what someone wants and predict them by it, or use it.

**How it is built.**
1. Each want becomes a row like the faction goals in `goals.yaml`: whom or what it is about, and whether for or against. The dealt-out targets and the code that deals them are deleted. Seventeen wants name nobody ("Keep procedure correct") and need a person or place written for them, marked as an assumption; a few may have none, and then the
   want guides which matters they notice and adds no weight.
2. The first stretch of a season takes up the person's own want. The standing business of their post stays with it, as it does today with whatever they take up first.
3. Acts that help or harm the wanted thing gain a weight on the scale that prompts already use, placed between the office's strongest (6) and a fresh wrong (7 once the card GRADES is built) `[ASSUMPTION: 6.5]`. The order is what matters, and that card makes the loader refuse a file that breaks it.

**Depends on.** Nothing in the other sets. It makes the ending told "from where each person stands" (R30, set B) worth telling, because each person will have had an aim. The workplan's card K10 fixed the wording of the wants and left their targets; this finishes it.

**What would prove it wrong.** Three worlds, four seasons: acts aimed at the wanted thing stay under 8 in 100, or pass 25 in 100; or people with a post answer their superior's orders noticeably less often than today; or two people with opposite wants act alike.

**How sure.** High that wants should count, and where they rank (Jordan's order). High that their targets are wrong, since the list can be read. Medium on giving them the first stretch, which is my device; the trial supports it, for one season a world.

---

## 7. Whether a fight to a yield should ever kill

**The question.** Since the ninety-day season, a fight fought to a yield or to first blood kills nobody, and that covers arrest and self-defence as well as duels. Is that right, and should it cover those two?

**Today.** Three worlds, three seasons each: 44 duels, 1 blow struck in self-defence, no attack out of hatred carried through, no one seized, no one arrested, and **no deaths of any kind**. All 46 named people are alive in all three. The cost shows elsewhere: 26 of
the 138 are below a tenth of full health and 21 have had their full health lowered for life. (A's question 2 decides what a wound does.)

War, an attack out of hatred and a challenge to the death can still kill; a person beaten to the ground there dies about half the time (`hole_register.yaml` H-574).

**What is already ruled.** A-125, Jordan: a duel is a contest "where the victor, who is not to kill or severely wound the other, resolves a dispute with it"; "oh, I guess you can issue a duel to death"; and "fight is no rules. it is pure combat".
`ED-IN-0337`: fighting belongs to "civil war or criminal contexts" and is "really rare in civil society". RS-25: "a duel doesn't have to be lethal". A-16: a person may try to kill, "yes, rarely".

These settle the first half. A duel to a yield or first blood may not kill. They settle most of the second half too: a duel is one thing and a fight another, and the promise not to kill belongs to the duel.

**The options.**
- *Leave it covering everything.* Safe for the cast. But an armed man who resists the guard is in no danger, and neither are the guards, so a warrant frightens no one.
- *Let every such fight kill as before.* That gave nine deaths in the first season of eight worlds, four of them office holders, "every one in a fight to a yield" (#813). I take those to have been duels, which were 44 of the 45 fights I counted, and a duel is what Jordan's words protect.
- *Split by what was agreed.* Terms bind the two who accepted them. Nobody accepts terms with a guard who has come to seize them, or with someone who has just struck them.

**Precedent.** Real sword duels were deadlier than this game's will be: "More than a fifth of the 105 participants in sampled sword duels were killed", a figure its author says "almost certainly exaggerate[s]" (Robert Shoemaker, "The taming of the duel", *Historical Journal* 45, 2002, p. 528;
page opened, peer-reviewed). Jordan has chosen a gentler duel on purpose.

**The decision.** *Two people who agree to fight to first blood or to a yield will both live. Nobody has agreed to anything when a guard comes with a warrant or a person strikes back at an attacker: those fights still stop when someone gives up, but a person beaten to the ground in one may die, seldom.*

**How it is built.** The two lines `crime` and `defence` in `rosters.yaml: context_terms`, and the line for seizing a person, still stop at a yield but take a cause of death of their own, "force". Its difficulty starts at 2.0, the value measured for a yield before the change, at which
about three in ten of those beaten to the ground die `[ASSUMPTION; found by measurement]`. The duel's lines stay as they are. No other rule changes.

**Depends on.** Question 9, which makes first blood the ordinary duel; the audit's forced fights left the loser on the ground in 66% of duels to a yield and about a third of duels to first blood. Question 4, which lets the dead be replaced. It agrees with A2, whose draft lets a duel on terms short of death leave nobody worse than "badly hurt", and finds that Jordan already ruled out death in battle (ED-898), so that arrest, self-defence, murder and the duel to
the death are the only ways a named person dies by the sword. Today it moves almost nothing, because arrests never happen; it matters once the warrant
fault is repaired.

**What would prove it wrong.** Eight worlds, four seasons, after arrests work: it is wrong if a duel on agreed terms kills anyone; if arrest and self-defence together kill more than one named person in twenty a year; or if nobody at all dies by violence in the eight.

**How sure.** High on duels (Jordan's own words). High that arrest and self-defence are a different thing. Medium on three in ten, which is a starting value.

---

## 8. Whether the Crown is meant to buy off its enemies with offices

**The question.** The King hands posts and lordships to rivals, even while they are at war with the Crown. Is that policy or a fault?

**Today.** A fault, with a cause that can be named. In the first season of the three worlds the King made 30 appointments. **24 went to Lisbeth Ehrenwall or Duke Vaynard, and 8 to someone at war with the King that day.** In world 0 Ehrenwall declared war on day 5, and from day 15 to day 73 was given seven posts,
the spymaster's among them. The King knew of the war: it is in the King's own memory.

- The King likes hardly anybody. At the start the King's regard is 0 for the Crown's own marshal, treasurer, steward, guard captain and son, and 0.36 for the two rivals, because both have sworn service. That small liking decides every appointment.
- Declaring war on the King costs 0.15 to 0.3 of that regard. **Accepting a post raises it by about 0.25 each time**, because being appointed is counted as a good deed of the one appointed. Ehrenwall went from 0.36 to 2.11 in the season they went to war, 1.48 of it from the King's own gifts. The King grows
  fonder of an enemy by paying them.
- The dukes do not do this. Nearly all their posts go to their own people.

**What is already ruled.** A-105, Jordan: a post holder from a foreign faction "should be uncommon ... but in the event that it DOES happen", as when "the king has someone from his court appointed as an officer in varfell", power between the two decides. `ED-IN-0338`: posts bind their holders to the faction's duties. A-24 and A-103 prefer a tendency to a
bar, and set D's check of the audit's provisional rule ("weighs heavily ... without barring") finds it stands.

**The options.**
- *Yes, it is policy.* Kings did buy great men, and it makes for irony. But nothing is bought: no promise is asked, and the war goes on.
- *Bar enemies from posts.* Clear. It also takes a real choice from a player who wants to try it.
- *Weigh it.* An enemy stands behind everyone else, one's own people come first, and a ruler who wants to buy an enemy does it in a peace.

**Precedent.** Henry IV of France is the great case of buying enemies, and he did it by treaty. Villars, who "had successfully resisted the King in arms, now consented to treat" and gave up Rouen in 1594; Mercœur received an amnesty and "more than four million livres in return for the surrender of the province" in 1598
([Cambridge Modern History, ch. 20](https://mateo.uni-mannheim.de/camenaref/cmh/cmh320.html), opened). They were still armed when they bargained; the price was paid for peace.

**A trial.** Three changes together, in memory, one season: enemies off the list; a member of the giver's faction, or of the post's, counted as one step better liked; being appointed no longer a good deed of the one appointed.

| King's appointments, three worlds | today | trial |
|---|---|---|
| to Ehrenwall or Vaynard | 24 of 30 | 9 of 28 |
| to the Crown's own people | 6 of 30 | 19 of 28 |

Taking enemies off the list was not enough alone: in world 0 the posts simply went to the other rival, six of ten to Vaynard. In that world three still reached Ehrenwall, because the King had settled on them at the start of the stretch, before the war was declared.

**The decision.** *No. A ruler fills posts from their own people first, and someone in arms against them comes last of all, behind even a stranger. If a ruler wants to buy an enemy off, the post is the price in a peace: the enemy lays down the war, and the post follows.*

It is a weight and not a wall. A player on the throne may still name an enemy, and is told what it is: a gift to someone at war with them.

**How it is built.**
1. Being appointed stops counting as a deed of the one appointed. It is the giver's deed. This is the fault underneath, and it touches every liking in the game, not only the King's.
2. In filling a post, a member of the giver's faction or of the post's faction counts as one step better liked. Someone whose side is at war with the giver counts as less than a stranger, however well liked, for as long as the war lasts.
3. An appointment planned before a war is thought over again on the day it is made.
4. A peace may carry a post among its terms: one more clause in the peace form of `instruments.yaml`, honoured when the war is laid down.

**Depends on.** Question 9 and A3, for peace to be offered at all; step 4 waits for them and steps 1 to 3 do not. D12's draft corrects the peace so that it ends the war for both sides at once, which step 4 needs, and leaves the weight against an enemy to this question. Question 4 supplies the stranger.

**What would prove it wrong.** Three worlds, four seasons: more than one appointment in ten goes to someone at war with the giver; or more than one in four to another faction, which would not be "uncommon"; or no foreigner is ever appointed, which would make A-105's story impossible.

**How sure.** High that today's behaviour is a fault, since its cause was found and removing it changed the result. Medium on one step as the worth of being one's own side: it is a starting value.

---

## 9. What breaks a tie between equally good choices

**The question.** When several forms of one act score the same, the first on the list wins every time. What should settle it, so that the choice is honest and the same world can be replayed?

**Today.** The fault is still there on `main`. In two seasons at worlds 0 and 1, every group of forms of one act toward one person scored exactly the same: 39,374 of 39,374 groups of agreements, 312 of 312 challenges, 2,760 of 2,760 decrees.
So all 493 agreements tried in the three worlds are homage, every challenge is "until one yields", and every decree is blank.

One thing is already right. When different acts, or the same act toward different people, score alike, chance settles it, by a draw tied to the world's number, the season, the person and what is being chosen. The draw simply does not look at the form
(`decision/choose.py::_sample_order`: the sort ends on the counterparty, and whatever is still equal keeps its place in the list). The notes on challenges say the draw picks among the three terms; it never has.

**What is already ruled.** A-125: a duel to the death is "extremely unlikely", accepted only out of real hatred or where nothing else can settle the matter. `ED-IN-0336`: duels are "typically to first wound". A-87, A-89 and the rest give people reasons to differ. `ED-IN-0352` forbids touching the
dice of outcomes; this is not one, it is a choice.

**The list decides the character of the realm.** I handed each person's list of choices over backwards at world 0 for one season and changed nothing else. All 70 agreements became surrenders, all 16 challenges became duels to the death, and nearly every decree became a commission.

**A trial.** I let the same kind of draw look at the form, and changed nothing else (worlds 0 and 1, two seasons).

| | today | with a fair draw |
|---|---|---|
| agreements | 235 homage | 52 homage, 49 surrender, 49 farm, 43 wardship, 33 tribute, **no peace** |
| challenges | 57 to a yield | 11 to a yield, 15 to first blood, **21 to the death** |
| decrees | 99 blank | 85 over six kinds, 17 blank |

A fair draw is honest and it is also foolish. It has lords offering surrender as often as homage, and nearly half of all duels fought to the death, which Jordan called extremely unlikely. And no peace came of it, because a peace is offered only on a war, and in these two worlds nobody took up a war as the matter
to write about.

**The options.**
- *Chance alone.* One line of code. Wrong for the reason above.
- *Weigh every form by a score of its own.* Rich, but it means a new table of numbers for seventeen forms.
- *Reason first, then chance.* Each form says when it makes sense. What does not make sense is not on the list. Chance settles only what is left.

**Precedents.** Game characters that pick by score usually choose at random among the best few, weighted by score ([Utility system](https://en.wikipedia.org/wiki/Utility_system), opened; *The Sims 3* is its example), or first rank the options and let only the top rank compete
([zomgmoz notes](https://zomgmoz.tv/unreal/Utility-AI), opened), which is reason first, then chance. Adding a separate random amount to each option and taking the highest is a standard way to make such a draw ([Gumbel distribution](https://en.wikipedia.org/wiki/Gumbel_distribution), opened); the game already works that way.

**The decision.** *People choose for a reason first: peace is offered to an enemy, surrender only by the side that is losing, a duel is to first blood unless hatred runs deep. When two choices are still equally good, chance decides, and the same world always decides the same way. The order of a list never decides anything.*

**The rule for each form**, read from what the person knows:
- *Challenge:* first blood is the ordinary term. "Until one yields" comes onto the list when the wrong is a grave one. "To the death" comes on only where the challenger hates the other enough to attack them unprovoked, the line already drawn for that (`enmity_floor`).
- *Peace, by envoy or by letter:* on a war only, to its other side. A person whose side is at war, or who started one, takes the war up as a matter of their own at least once a season, so that a peace can be thought of. *Surrender:* only when their side has lost a field or a town in that war.
- *Homage:* to someone lower who holds nothing from them yet. *Tribute:* from someone whose side they have beaten. *Farm:* over land they hold. *Wardship:* over a child or an heir under age, so for now it is not offered.
- *Decrees:* a charter or an immunity for a place they rule; a land grant for land they hold; a march order for someone who commands men; a commission to an officer. A blank decree says nothing and is not offered.

**How it is built.** The draw gains one more key, made from the whole content of the choice: one line in `_sample_order`. The conditions go where one already stands, the rule that offers a peace only on a war (`decision/options.py::_form_fan`), as one more column in `instruments.yaml`, each condition a reading that
exists. Nothing else picks "the first of equals": where code takes the first of a sorted list for a person's choice, it uses this draw.

**Depends on.** A's question 3 (what a war is for) for who counts as losing. Question 8 above, which wants an office to be promised in a peace. Audit fault 2 (papers never reach the other side) must be repaired, or a peace is offered and never read.

**What would prove it wrong.** Hand the list of choices over backwards and run a season: the world must come out identical. In the trial it did, to the last detail (the same fingerprint, fe7af040); today it does not. Over eight seasons at three worlds: no form takes more than two in three of its act; duels to the death stay under one in twenty; at least one peace is offered in every
world with a war.

**How sure.** High on reason before chance, which Jordan's words on duels require. Medium on the listed conditions, which are a first set to be corrected by play.

---

## How the nine fit together

**One machine serves three of them.** A motion to take a post away is what a ripe plot does (3) and what unseats a king (5); the race that follows is the one that settles an heirless house (1).

**In what order.** Each step works alone, and later steps need the earlier ones.
1. The draw between equal forms, and a reason for each form (9). Without it no peace is offered and no trial of anything else is honest.
2. Being appointed is not a deed; own people first, enemies last (8, steps 1 to 3).
3. The audit's repairs to news of an empty seat and to a refused post, then the lands that follow the seat (1).
4. Joining by asking (2), and raising someone new (4).
5. The right target for each want, then its turn and its weight (6).
6. The motion, for plots and for the throne (3, 5).
7. Force in an arrest or in self-defence (7), once arrests happen.

**No ruling is overturned.** Two came close. The coordinating files of 24 December had built on "no new people"; that was their default and not Jordan's word, and A-44 already said otherwise (4). Jordan's A-24 asks that outcomes be drawn; in question 5 I let the Church's last act succeed outright because the vote before it is drawn.

## What was not done

- No repair was tried in play beyond the trials described: questions 1, 3, 4, 5 and 7 are decided on rulings, precedent and today's behaviour, not on a trial of the new rule.
- Trials ran one or two seasons in two or three worlds. Nothing here was watched over a long game.
- The 29 wants were matched to their targets by me, for the trial only; they are not proposed as data.
- Crusader Kings' own pages would not open, so nothing rests on them.
- The links to sets A, B and D were read from their branches at commits 46e71b93b, 98ac93683 and 85aa60d03. Those drafts may move.
- These decisions were not put to a critic. The independent session that follows does that.
