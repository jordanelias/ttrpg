# Strife: what sets it off, what shape it takes, how it ends, and what the game can already do

Prepared 26 December 2026 for the planner of workplan v19. Nothing here is built. Read against `origin/main` at `303638db5`
(paths are under `engine/season/`).

**Sources.** Two private research pages, used in my own words: the *typology and case docket* and the *mechanics* page of the civil-strife
research. A case name in brackets, such as (Kakitsu), points to the case in the first page. The ratified strife design is
`proposals/2026-11-04-strife-flows/00_MASTER.md` ("the strife master"). "B1" to "B7" and "C1" to "C5" are the decisions taken on Jordan's
behalf on 26 December on the branches `rulings-b` and `rulings-c`; none is built, and this file assumes them.

Names used here for additions, such as **ASKS**, are the ones set out in `03_machinery.md`.

## 1. The answer in short

- The game already has the raw parts of strife: people remember wrongs and judge who did them, petition, refuse orders, plot, march, arrest, judge,
  pardon, and draw up charters and exemptions whose breach a party can read.
- It lacks the middle. A wrong that is not hunger has almost nowhere to go: the only thing that lets common people rise is a shortage. A petition says what it is about and not what it
  wants. Nothing marks the day an old wrong becomes too much. And a concession, once made, cannot be seen to be taken back by the people it was made to.
- Four small additions close most of the gap, and each reuses something that runs: petitions that ask for a short list of things (**ASKS**); a
  reading of the event that breaks people's patience (**LAST STRAW**); a town that refuses its lord without violence (**REFUSAL**, a second way into B2's risen town); and answers to a broken grant (**BROKEN GRANT**).
- No card starts strife in play. Cards bring weather, sickness, torn ground and foreign powers. Each world begins with one old quarrel, and everything after that is people's doing.

## 2. What the historical outcomes should and should not mean for play

Of the 21 cases the first page follows closely, 15 were crushed, three won concessions, one ended in a compromise and two succeeded. The page itself says this is a choice of well-known
cases and not a sample. It gives no rate, and it says that risings which were fought and punished are the ones that got written down.

**It should mean**
- Rising is dangerous, and the danger falls first on whoever led it. In the second page, defeat is followed by the leader's capture in 22 of 66 cases, and capture by execution in 19 of 35.
- Rulers mostly win the fight. They often lose something else: a named official, a tax, an army's pay, a year.
- Talking is often refused (14 of 41 cases where talks began), so an offer to talk is a risk and not a formality.
- When a ruler loses, someone on the ruler's side usually dies of it (11 of 37), and when a ruler dies somebody is put in the seat (10 of 21).

**It should not mean**
- A figure to tune to. "Fifteen in twenty-one" is not the chance that a rising fails. The page withdrew its own ranking of causes and its ladder of escalation, and neither should be built.
- That people should not bother. In the running game 85 to 89 riots in 100 are already put down, and that emptied towns. The game needs *more* ways for a grievance to be
  answered before a fight than history's list of famous fights shows, because the list left out the ones that were settled.
- A fixed order of steps. On average fewer than a quarter of the moves in a case sat on a recurring link. The rest was that case's own.
- That any opener leads to any ending. The strife master says so (R1), and J-6 says that revolt is possible and never favoured.

**A good test of balance** is therefore not how often risings win. It is whether, over some years, each of these happens at least once: a petition granted, a petition refused and then dropped, a refusal bought off,
a rising put down, a rising that holds, and a grant broken later.

## 3. The grievances

"Has" means it runs today. The last column names the smallest change; a dash means none is needed.

| family | what people were angry about | what the game has | what it lacks | smallest change |
|---|---|---|---|---|
| **Food, and who mishandled it** | Hunger seldom acted alone. It came with a failure of someone's: rations not paid (Deir el-Medina), relief work that became a burden | Towns go hungry and learn why (`queries/world_q.py::hunger_cause`); a hungry crowd may petition, leave, or riot (`complaints_held`, `uprooted`, `riot_place`) | The petition does not ask for a remedy, and no remedy it could ask for is offered to the lord | B4's one remedy for each cause, carried by **ASKS** |
| **Who should rule** | Disputed lines, regents, claimants, brothers | Titles, claims, contested seats, motions; one tension card about the throne. C1 makes an heirless house's officers contend for its seat | A lesser quarrel about a duke's seat, there from the start | Opener card *The jarl who was passed over* |
| **Exactions** | A named tax or toll, forced loans, labour, bad coin | Lords levy from stores (`_eff_requisition`), and people hold it against them. Forms of paper that forbid a levy exist (`instruments.yaml`: immunity, charter, tax farm) | Dues and tolls do not exist as things paid; there is no coin in use | Opener card *The toll at the ford*, answered by an immunity. **Do not build taxes for this** |
| **Bad government** | A named harsh official, abuse in court, rights withdrawn | Anyone aggrieved past a bar may petition (`aggrieved_at`), plot (`plot_targets`), or accuse a person they know did something hidden (`complaints_held`). Seats can be stripped (`revoke`) | A petition cannot say "dismiss this person" | **ASKS**: dismiss, judge |
| **Foreign rule** | Garrisons, foreign law, an annexed client | Altonia aims at the capital and has two seated officers; four accounts of the past disagree on record (`claims/histories.yaml`) | Neither envoy has anything to do. ED-WR-0079 gives them envoys and trade and no armies | The three envoy cards, with **PAPER** |
| **Faith** | Forced worship, a burned preacher, heresy hunting | Church courts, heresy goals, Hafenmark against the Confessor | An old wrong done by the Church to somebody with a seat | Opener cards *The family from Skogheim* and *The Church's boundary* |
| **Rank and work** | Serfdom, enclosure, workers shut out of the guilds (Ciompi) | The Guild and the commune hold seats; the caste belief colours how people judge one another | Nobody speaks for those outside the guild | Opener card *Shut out of the Guild* |
| **Soldiers** | Pay owed for years, terms never ended, winter abroad | Units are formed, sent, stationed and discharged (`loop/effects_army.py`), and soldiers standing on another faction's land eat from the treasury (`standing_ration`). One remembered unpaid garrison | Nothing pays a soldier, so arrears can never *begin* in play | See section 8: **SOLDIERS' TERM** now, pay later |
| **Custom** | Bans on speech, dress and rites; stones broken | Two such wrongs are remembered at Grauwald. The Restoration's leader is drawn there by a tension card | The two people who remember them hold no seat, so nobody has an aim about it | None in v19: the tension card *Einhir incident* already carries it |

## 4. What turns a grievance into action

The research keeps these apart from the grievance itself. That distinction is worth a great deal in play: a wrong can sit for years, and then one visible thing breaks it, and a player can see that coming,
cause it, or prevent it.

**None of these should be a card.** A card that said "the people have had enough" would be the author acting for them. All five already happen in the game as ordinary events. What is missing is that somebody with an
unanswered wrong *reads* them as the last straw.

| what sets people off | as it happens in the game | what the game lacks |
|---|---|---|
| **A rumour**, true or not, of a burden to come | A person may tell or lie (`tell`, `lie`), and a claim carries who passed it on (`Claim.chain`). A lie about a levy is believed or not by the hearer's trust in the teller | The hearer is given no reason to act on it |
| **An omen** | The new card *The crop that comes up wrong* is a sight people read by their own faith. A tear reaching a new place is another | The same |
| **A ruler's death**, and hope of a new reign | `person.died`, and the seat's opening is news to the realm | The same. An unanswered petition to the dead lord should be put to the next, who starts clean |
| **An act of enforcement** | `arrest.made`, `requisition.taken`, soldiers stationed; all known in the town where they happen (`event_reach: from_strife`) | The same |
| **One outrage** against a person | A death, wounding or taking by a known hand | The same |

**The smallest change, LAST STRAW.** One more prompt. A person or a crowd is prompted when both are true of their *own* memory: they hold a wrong or a petition nobody has answered, and since the last season they have
heard of an event on a short list that touches the same lord or the same town. The prompt raises the worth of acts they could already choose: petition again, refuse, plot, leave, and riot for the hungry alone. It
creates no act, no outcome and no meter. A false rumour works exactly as a true one, because only the claim is read. Section 3 of `03_machinery.md` gives the build.

**How a player meets it.** In the talk of the town: "They have taken Askeland's brother, and the petition is still lying on the duke's table." The two facts are shown side by side, because the
prompt is made of exactly those two.

## 5. What people ask for

In the cases, demands are short written lists of things that can be checked: pay the grain owed, dismiss these three officers, burn the record of the debt, restore the charter, let the province pay a sum and be
rid of the tax. They are aimed at a named official or at a document. In quarrels about tax and custom people often appeal to the ruler against the ruler's own agents; the page is not confident about how general that is, but it is a good story and it fits this realm, where every lord has one above them.

**What the game has.** `_eff_petition` (`loop/effects_information.py`) writes a paper with three lines: what it is about, to whom, and from where. B4 adds one line, `asks`, for hunger.

**What it lacks.** Any other ask, more than one ask, and so any way to grant part, refuse, or go back on one.

**The smallest change, ASKS.** Widen B4's one line into a list of one to three items, each from a closed list in data. An item names an act the lord can already perform and the event that shows it was done, in the
same shape as `order_kinds.yaml`. Most are already forms of paper with written clauses about what the grantor may not do.

| ask | aimed at | what grants it (exists today) | what later breaks it |
|---|---|---|---|
| open the road | the lord | `march`, or an offer of peace | - |
| mend it | the lord | `dispatch` with the order *mend* | - |
| take nothing for a year | the lord | `issue` an immunity over the town | a levy, a seizure or a case there (`instruments.yaml: immunity`) |
| dismiss this officer | a named officer, asked of the one above | `revoke` | the same person seated there again (`confer`) |
| judge this person | a named doer | `open_case`, then a sitting | the matter dismissed without a hearing |
| release this prisoner | a named prisoner | `pardon`, or `release` | the same person taken again |
| confirm our right in writing | the lord | `issue` a charter | the charter destroyed or revoked |
| give up the paper | a named record | `give` or `destroy_record` | a copy of it used against them (`forge`, `carry`) |
| send our people home | the lord | `discharge_troops` | a new levy of the same people |

Granting one of three is a partial answer, and the paper shows which are left. Refusing is an answer the town hears. The strife master already asks that silence, refusal and granting be distinct.

**Appeal over someone's head** needs no more: a petition to a seat above, asking to dismiss or judge the seat below, is this list used with `governors_named`, provided the search may go past the nearest seat when the matter *is* the nearest seat.

## 6. The forms unrest takes

| form in the research | in this game | what is lacking, and the smallest change |
|---|---|---|
| **Stopping work, or walking out** (the Roman secession; Deir el-Medina) | People may leave one by one when hungry, homeless or in danger (`uprooted`, ED-SE-0076). A crowd may defy a writ (`evade / defy`), but only an order addressed to it | **REFUSAL**: a town whose petition was refused or ignored may, as one body, stop answering its lord. It gives no soldiers, stores or service until it is answered. This is B2's risen town reached by a decision and not a riot, with the same three doors shut and the same ways to end it. **Harvest work goes on**: stopping it would starve the strikers in a game where food walks by itself. A whole town marching out is not proposed, because ED-SE-0076 says when common people travel |
| **Riot** | Runs (`_eff_riot`), only over hunger | B2 and B3 settle what a riot wins and costs. Leave it to hunger |
| **Tax or debt revolt; peasant war** (Kakitsu, Remença) | None as such | A town's REFUSAL that spreads. When every town of a province refuses, nobody holds the province (B2). Neighbours hear of it and of the answer it got. No separate form |
| **A town takes over its own government** (Ghent, Ciompi, Geneva) | Nobody but a seat's grantor can fill a seat | **SPEAKER**: a town that has refused for a full season may raise one of its own as its speaker. The lord may then confirm the speaker, talk, or arrest them. It depends on C4 (new people of name). It is the one form here that makes a new kind of ruler, so it is put to Jordan in `03_machinery.md` |
| **Mutiny**, with its own leaders (Army of Flanders, Opis) | Three towns hold bodies of guards. A guard crowd may defy an order addressed to it | The same REFUSAL, by a body of soldiers to its captain or lord. The strife master's R6 rules apply |
| **Officers' or great lords' revolt** (Pilgrimage of Grace) | Runs: plots, pledges, declarations of war, marches. C3 lets a ripe plot bring a motion | - |
| **Civil war of claimants** | Runs in parts; C1 and C5 supply claimants | - |
| **Secession from a ruler** (Aragon, the Low Countries) | A lord may end a pledge (`release`) and declare war | - (the paper that says why is an ordinary declaration) |
| **Rising of the faithful around a prophet** (Kett's preachers, Shōchō) | People may preach (`utter`, `speak`) and be believed | - in v19. LAST STRAW with an omen gives a preacher their crowd |
| **War against a foreign ruler; slave revolt** | No foreign ruler holds Valorian ground; there is no slavery in the setting | Left out |

## 7. Who joins, and why

| what the research shows | what the game does | gap |
|---|---|---|
| Neighbours join those they already know, through a guild, parish or company | A plotter recruits people they know (`_eff_conspire`); news of a refusal reaches the settlement (`from_strife`) | A crowd cannot follow a neighbouring crowd. LAST STRAW covers it: a neighbour's refusal *that was granted* is on the list of straws |
| Great people attach themselves to a popular cause for their own ends (the Pilgrimage of Grace) | A lord with an aim against another lord weighs acts that serve it | None once ASKS exists: a lord may carry a town's petition (`carry`) as a weapon |
| Prominent supporters of the ruler are few, and get rewarded | Pledges, conferrals | - |
| People leave and come back, 74 times over in the cases | Pledges can be ended and retaken; C2 makes that possible in practice | - |
| Outsiders help, seldom from love | Two Altonian seats and a Schoenland factor who have no prompts | The outside cards |

## 8. Soldiers' arrears: does this need its own machinery card?

**Yes, and not in v19's first group.** To owe someone, the game must have something to pay with. Coin is on the list of goods, yet there is none in play, and soldiers eat by the ordinary rule for towns. Paying a wage
would mean putting coin in the world, in lords' chests and in soldiers' hands, and giving everyone a use for it. That is a change to the economy with strife as one of its fruits. It belongs to whoever takes up the question of goods that do nothing
(fault A-F2 in the audit).

**What can be had now, cheaply.** Two soldiers' grievances from the cases need no pay, because they are about time and place, and the game keeps both:
- *Kept too long* (Opis): a body under arms for more than a year since it was formed or last sent home.
- *Kept far from home and badly fed*: the same body on another's ground while its ration ran short.

**SOLDIERS' TERM** is a prompt that reads those two facts and offers the body a petition to its commander with one ask, *send us home*, and REFUSAL if that is refused. A lord answers with `discharge_troops`, or by keeping them and taking the risk.
When pay exists, "nothing was paid" becomes a third fact in the same reading, and nothing else changes. The old card about the unpaid garrison stays as it is: a memory, at the start.

## 9. What each side does next

| the authority may | in the game | the aggrieved may | in the game |
|---|---|---|---|
| hear them and grant all or part | ASKS | wait, and ask someone higher | ASKS with the seat above |
| refuse, or say nothing | refusal is an answer; silence is already recorded (`petition_ignored_by`) | refuse service | REFUSAL |
| dismiss the official they named, and keep the rest | `revoke` | riot, if hungry | B3 |
| delay until soldiers arrive | travel by days makes this real: the player can count the days (`army_days`) | plot, or bring a motion | C3, C5 |
| divide the leaders with offices and grants | `confer`, `issue` | leave | `migrate` when in danger |
| send a trusted person to talk | meetings and agreements run; REFUSAL gives the talk a subject | take up arms, if they are lords | runs |
| arrest the leaders | `arrest`, which also gives others a last straw | go back on their word | `release` |
| pardon | `pardon` | | |

## 10. How it ends, and what is left behind

The strife master's rule holds: a quarrel ends by an act that concludes it and never by a clock.

| ending | in the game | what is left that starts the next one |
|---|---|---|
| **Granted**, wholly or in part (Deir el-Medina) | ASKS | A paper with clauses. The items not granted stay open |
| **Granted, then taken back** when the ruler is safe again | The paper's clauses are already read by its parties: `world_q.breaches` finds an instrument its holder sees as broken, and stamps a prompt that **no act answers** | **BROKEN GRANT**: one row saying which acts answer it (petition, refuse, accuse, plot). The town was promised; now it has a wrong with a document to prove it, and it need not ask first again |
| **Bought out**: the place pays once and is free of the burden (Kakitsu's debt edict, the Remença settlement) | The *farm* and *charter* forms already state a payment and what the lord may then not do | Nothing: an ask of "a charter, for a payment" when goods are worth having. Leave until goods matter |
| **Crushed, with the leaders punished** | march, arrest, judgment | Named dead and prisoners, and their kin's grievance, which runs. Exact |
| **Crushed, and the town's rights stripped** (Ghent) | `revoke` or `destroy_record` on a charter | The charter that was destroyed is itself the next grievance, through BROKEN GRANT |
| **Talks, then the leaders killed** | Possible: a fight or an arrest at a meeting | A last straw for everyone who hears of it. Exact |
| **A whole people driven out** | `raze` | Homeless people arriving elsewhere. The game must not do more than this on its own |
| **The rising holds**: nobody rules the province | B2 | An open province, and neighbours |
| **It fades**: people stop asking | Memory of a wrong fades (`grievance_fades`) | - |

**One rule to keep.** What is left behind must be a thing in the world: a paper, a prisoner, an empty seat, a memory with a name in it. The twelve chains in the historical catalogue tried to write the next event
down in advance, and they are the part of the old decks that could not be used at all.

## 11. The person the talk is about

Gossip about somebody gives that somebody no move of their own. That matters here because rumour is one of the straws. When a person learns that someone has been speaking of them, they should be prompted to do something the game already offers:
go to the teller (ask for a meeting, or `challenge`), give their own account (`tell`), forgive, or bring a case. The learning runs already, since the person told may tell them. **SPOKEN OF** is one more prompt, read from the person's
own memory of a telling whose subject is themselves. It serves feuds as much as strife, and it is small.

## 12. Two tellings of one quarrel

For a dozen cases, historians still disagree over what the quarrel was *about*, partly because of who wrote it down. The game can hold that already: two people may hold different values of the same claim, as
`claims/histories.yaml` does for the three great events. Every new opener card therefore plants **two** readings, the wronged person's and the other side's. Whoever goes to find out will hear
both, and the chronicle may tell either.
