# Decisions C: people, houses and power

Nine open questions, decided on Jordan's delegation of 26 December 2026 ("have Opus run premise check, refer to precedents and
research, and scan overall videogame trajectory and previous rulings in order to decide best approach"). Each decision stands until Jordan
reverses it. Nothing here is built, and no stored value was changed.

**How "today" was read.** All runs are of `main` at 303638db (26 December, with the ninety-day season, petitions, marching, the food ruling
and per-cell casualties in it), under Python 3.11. "The three worlds" are the ordinary world at starting numbers 0, 1 and 2, run for two seasons with nobody
playing. Trials changed the game's rules in memory only. The audit's figures are quoted only where marked, since the audit read older code.

**How to read an id.** `A-` rows are Jordan's answers of 12 to 15 November, in
`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`. `ED-` rows are in `registers/`. `R` numbers are the time rulings in `ED-IN-0518`.

## The nine decisions

| # | question | decision | sure? |
|---|---|---|---|
| 1 | Who takes the lands of a great house with no heir | The house's own officers may claim the empty seat, and whoever wins the seat takes the lands with it. No outsider may fill it while an officer of the house lives. | high on the rule, medium on how often it is contested |
| 3 | What a ripe plot allows | A motion to take the post away, on a named day, with the plot's members as its votes. No murder is added. | high on the form, medium on timing |
| 5 | How a king is called to account | A member of Parliament the King has wronged, and who got no redress in a season, may move to unseat them. Parliament votes and the Church must agree; then the throne is empty and the King yields or fights. | high, medium on the last step |
| 7 | Whether a fight to a yield may kill | Never in a duel on agreed terms. In an arrest or in self-defence, seldom, since nobody agreed to terms there. | high, medium on the number |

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

**Depends on.** Fault 3's repair. Question 4 below, for houses that run out of officers. A's answer on marching into land that nobody holds: I assume it stays allowed.

**What would prove it wrong.** Kill both dukes at the start of worlds 0, 1 and 2 and run four seasons. It is wrong if a seat with living officers stands empty for more than two seasons in most of them; if the
same office wins every time (the race is then no race); or if fewer than two people ever claim the same seat, since then there is no contest to watch.

**How sure.** High that the lands must follow the seat and that the King may not simply take them: ruling, canon and an existing row agree. Medium on whether enough officers will claim: in the audit's older version three did for
Hafenmark once they were told, and I did not repeat that on `main`.

---

## 3. What a ripe plot allows

**The question.** People form plots against office holders and draw others in. What can they then do?

**Today.** Nothing. After two seasons in the three worlds there are 39 living plots, nearly all of two people (17, 8 and 14).

- A plot is meant to end by the plotters taking the post away or claiming it. That was put to Jordan as "the bloodless form" and approved on 16 December ("Approve rulings", workplan v16, item C7; the plan itself marks as an assumption that
  those words covered it). **In none of the 39 could any member do either.** None holds the authority to strip the post, and none holds a title to claim it.
- 31 of the 39 aim at a post that nobody in the game has the power to take away: most Church posts, both dukes, the army's Grand Master, the Restoration's leader.
- Most invitations fail: at world 0, of 244 tries, 17 laid a plot; the rest were declined, refused or missed the person.
- Three charges for plotting were brought in the three worlds together.

**What is already ruled.** The bloodless ending above. A-16 lets a person kill "of his own motive", rarely, out of grievance and hatred, whether or not there is a plot, and A-96 has a failed attacker "caught and detained, always".
A-35: a head may strip an officer, "by a resistible draw", Church officers included. A-36: nobody judges the Confessor. A-14: a vote is a draw on each voter. `ED-IN-0338` asks for betrayal to need "a significant series of events".

**The options.**
- *One deed on a named day: an attack, a seizure or a motion* (the audit's advice). Vivid, and what players of such games expect. But an attack is already open to anyone who hates enough, so the plot would add only better odds of murder, and it
  goes against the bloodless ending already approved.
- *Leave plots to the courts.* No work. A plot then exists only to be punished, and 39 plots a year end in three charges and no story.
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

**Depends on.** Question 5 (one motion serves both). B's and the petition work's answer on who sits when the usual judge is away: I assume another member of the same bench does. The repair that lets a warrant reach an officer (audit, fault 10), so that a
discovered plot has a cost.

**What would prove it wrong.** Over worlds 0 to 2 and four seasons: no motion is ever brought by a plot; or more than half of plots bring one in the season they are formed (then secrecy means nothing); or motions carry more than half the time, which
would empty offices faster than they fill.

**How sure.** High that plots need an ending they can reach, and that the bloodless one is the ruled one. Medium that computer-played plotters will wait for backers rather than move at two; the trial above is what will show it.

---

## 5. How a king is called to account

**The question.** Can anything the King's subjects do cost the King the crown?

**Today.** On paper, yes; in play, no.

- The rules hold one route: a motion naming the throne, carried by a bench, then the Confessor's act to remove.
- Read in the three worlds after two seasons: every bench that may judge the King belongs to the Church (the Confessor, the Cardinals, the Inquisitor). Neither duke and no lord may. So the written route has the Church on both sides of it and Parliament nowhere.
- Nine petitions named the King. None was decided, and none could ask about the crown, since a petition can name only a person or a place.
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

**Depends on.** Fault 3 (news of an empty seat) and question 1, for what follows. The petition work's answer on who hears requests while the King is away should use the same presiding rule. Question 7 of B (what a healthy long game looks like) should count kings unseated.

**What would prove it wrong.** Give every lord a standing wrong against the King (the audit's "grievance flood") and run four seasons at three starting numbers: it is wrong if no motion is ever voted on, or if the King falls in all three within a year. In ordinary play a king should fall
seldom: more than one in three worlds over eight seasons would be too many.

**How sure.** High on Parliament and Church together: canon, H-90 and the lore all point there, and only the wiring is missing. Medium on letting the act succeed outright. A-24 asks that outcomes be drawn, and I read the vote as the draw; if Jordan wants the last step drawn too, its odds must be far better than 1 in 40.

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
- *Let every such fight kill as before.* That gave nine deaths in the first season of eight worlds, four of them office holders, "every one in a fight to a yield" (#813). Those were almost all duels, which Jordan's words forbid.
- *Split by what was agreed.* Terms bind the two who accepted them. Nobody accepts terms with a guard who has come to seize them, or with someone who has just struck them.

**Precedent.** Real sword duels were deadlier than this game's will be: "More than a fifth of the 105 participants in sampled sword duels were killed", a figure its author says "almost certainly exaggerate[s]" (Robert Shoemaker, "The taming of the duel", *Historical Journal* 45, 2002, p. 528;
page opened, peer-reviewed). Jordan has chosen a gentler duel on purpose.

**The decision.** *Two people who agree to fight to first blood or to a yield will both live. Nobody has agreed to anything when a guard comes with a warrant or a person strikes back at an attacker: those fights still stop when someone gives up, but a person beaten to the ground in one may die, seldom.*

**How it is built.** The two lines `crime` and `defence` in `rosters.yaml: context_terms`, and the line for seizing a person, still stop at a yield but take a cause of death of their own, "force". Its difficulty starts at 2.0, the value measured for a yield before the change, at which
about three in ten of those beaten to the ground die `[ASSUMPTION; found by measurement]`. The duel's lines stay as they are. No other rule changes.

**Depends on.** Question 9, which makes first blood the ordinary duel and so halves how often anyone is beaten to the ground. Question 4, which lets the dead be replaced. A's question 2, on death in battle. Today it moves almost nothing, because arrests never happen; it matters once the warrant
fault is repaired.

**What would prove it wrong.** Eight worlds, four seasons, after arrests work: it is wrong if a duel on agreed terms kills anyone; if arrest and self-defence together kill more than one named person in twenty a year; or if nobody at all dies by violence in the eight.

**How sure.** High on duels (Jordan's own words). High that arrest and self-defence are a different thing. Medium on three in ten, which is a starting value.
