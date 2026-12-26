# Findings: playing the game (gameplay possibilities, and the player's seat)

**Verdict: a player can already change the world, but cannot yet form a plan, carry it through and read why it failed.** What a plan
needs next is often missing from the list. What is on the list often cannot work, sometimes with a chance of success printed beside it. When an act fails,
the player gets the name of an event and not a reason. I played four plans. One reached a real turn: my Duchess beat a rival's leader in
the field and took her prisoner, which nobody did in any unseated run. None of the four reached its goal. I could start a war and drop it
at will; I could not make peace, gain an office, or bring two powers to agree.

Written 26 December 2026 by the gameplay critic, working alone. Everything was seen on the snapshot (commit 99fcb21e) unless a cell says
otherwise. `origin/main` (cfdf0bdd) does not hold the ninety-day season or this version of the player's seat, so for the seat itself there
is no newer code to compare with. Where the cause is in code that `main` also has, the cell says so.

## What I played

I sat in four seats, two seasons each, choosing by judgment at every stop. No written rule chose for me. The three rule-played seats
in the data (King, Duke of Varfell, copyist) were read as well.

| | seat | seed | my plan |
|---|---|---|---|
| 1 | Arne Himlensendt, the Confessor, head of the Church | 0 | make the Church and the Crown agree; stay out of the wars |
| 2 | Njal Torberg, the Military Jarl of Varfell | 1 | become Duke of Varfell in Magnus Vaynard's place |
| 3 | Almud Almqvist, the King | 0 | end the wars by agreements and peace letters |
| 4 | Inge Baralta, Duchess of Hafenmark | 2 | win a war |

How to replay any of them: `harness/hand.py` (the seat; it waits for one answer file a stop), the answers and logs in `plays/`, and
`harness/look.py`, `news.py`, `cov.py`, `tally.py`, `offer_stats.py`, `give_probe.py` to read them. The same answers give the same world.

### What happened in each

**1. The Confessor: make Church and Crown agree. Failed; never began.** At ten stops the list never held a treaty with the King: of
3,034 treaty rows, 2,970 were with his own six cardinals and 64 with the captain of the King's guard. At most stops the only act that named the
King was removing him from office; at the others I could also befriend, question, teach or hire him. I called a council at the King's court and set out for it. The journey was shown as certain and was refused twice.
The King's guard bars the door, but I was told only that travel was blocked, and that the road was open. I reached the town
instead, and the King was not in. The Queen, a duke and a cardinal each turned down my friendship. Of 20 different acts, 9 were turned
away by a rule and 5 by the person asked, and the two that visibly worked were journeys. *Unseated, same seed:* season 1 ends the same but for where I
stood. By the end of season 2, nine people stand elsewhere and three offices differ, none of it anything I was after. The same four wars go on.

**2. The Jarl: become Duke. Failed; nearly died.** The first list held 14 acts, and none that could weaken the Duke. I rode to his hall, found an order
sending me away, and obeyed. Between two stops my health went from 1,000 to 51. The Altonian leader had marched on the village I had been
sent to. I was not asked, and nothing told me I had been hurt or by whom; the news read "Njal Torberg: field won". With no meetings left, I
learned in season 2 that someone else had a plot against the Duke, and joined it by letter. That was the plan's one step
forward. *Unseated:* he is broken in battle in season 1 there too. Nothing about the Duke, the wars or the land differs.

**3. The King: end the wars. Failed; carried off.** Five meetings were gone by day 10 and I waited eighty days. Of six agreements that came to
a roll, two were written: the first was never offered to me to hand over, and the second came too late to try. The peace letter failed its one roll. On day 2 of season 2 my own marshal ordered a march on Oastad, and
it took me, the Queen, the prince, the princess and the steward along for forty days. I was not asked, three agreements were struck out as "ineligible",
and the only sign of where I was stood in my character sheet. *Unseated:* the same four wars. Twelve offices have different holders, a side effect of what I did
not do (the unseated King appoints people; I did not).

**4. The Duchess: win a war. Half done.** I declared war on the Guilds and found nowhere to march, because they hold no land. I declared war
on Altonia: one place appeared, and the march was refused without a reason. I marched on my own town as a test, and won a battle there: the
Guilds' leader was in it, which the list had not said. I took her prisoner and drew up her surrender, and could hand it over; she declined
on a roll. Then I accepted a duel "until one yields" and came out with 1 health of 1,000, not told who won. That ended my season. I dropped
both wars with two free letters. The same day Altonia took my town of Erzbach, and no message ever told me. *Unseated:* neither war exists,
nobody is ever captured, and she still holds Erzbach.

### What became of the 66 different acts I chose

| turned away by a rule | done, with an effect I was shown | reported as done, and nothing more said | rolled for and lost | never begun | declined by the person asked |
|---|---|---|---|---|---|
| 19 | 15 | 14 | 7 | 6 | 5 |

Nine of the 19 turned away had a chance of success printed beside them, from 14% to 100%. Of the 14 with nothing more said, 5 had in fact
failed the first time, and the news of it stood elsewhere in the same message (`tally.py`).

## The eight questions

1. **Plan, act, see it advance or fail for a reason?** Act, yes. Plan, seldom. A readable reason, almost never (findings 1, 4, 5, 6).
2. **Are choices real?** Yes in that they change the world: different answers gave a different world, and the same answers gave the identical
   world when I re-ran two plays. But many do nothing: every agreement on the longest part of a ruler's list goes nowhere (finding 1). I saw
   no act that is always best.
3. **Number and wording bearable?** No for anyone with an office. The rule-played King's list grew from 1,243 rows to 9,566 in four seasons (finding 8).
4. **Do seats play differently?** Yes, by rank. The Confessor was offered 25 kinds of act, the Jarl 36, the King 48, the Duchess 55. The King had no time,
   the Confessor nothing to spend it on, the Jarl took orders, and the Duchess had a war.
5. **What never reaches a player?** Across the seven seats, 13 of 75 actions were never offered: arrest, build, carry a petition, craft, destroy a
   paper, fight, form a knot, riot, sabotage, seize by warrant, succeed to a seat, read threads, work. Speaking at a council came up for one seat of seven.
   Closed even when offered: agreements between powers; judging, for the Confessor.
6. **Can a player change the war, the crown, a town, a mind?** The war: start one, suffer for it and drop it, yes; settle it, no. The crown: nothing on any list leads
   to it. A town: I lost one by going to war and gained none (the rule-played Duke took one in his first days). A mind: yes, the Jarl won his argument with a fellow jarl.
7. **Won, lost or ended?** No ending in any run. The game works out how near one is, and never tells the player (finding 11). A player can be
   all but put out of play for good without dying (finding 3).
8. **Pace.** The game stopped for me at 37 of 40 openings, because I asked to be stopped whenever it would. Much happens unasked:
   two to four wars in the first season, and 22 callers on the King. A single wound or a spent budget then leaves nothing to do for months.

## What works, and how it was shown

- **What you do opens what you can do next.** Declare, march, win, capture, set terms, question: each step put the next on the Duchess's list, and
  questioning a prisoner appeared there for the first time in any run. This is the best thing in the game to play. (Play 4, stops 4 to 8.)
- **Hearing something changes the list.** News of a plot against the Duke reached the Jarl, and joining it became an act he could take. (Play 2, stop 7.)
- **The world answers.** Altonia attacked the Duchess after she declared war on it, and took a town it had not touched by then in the unseated run. (Play 4, season 2, day 55. Why she was not told is finding 7.)
- **The list learns who is away.** Someone I had found absent was not offered to me again until I had travelled, in all four plays. So lead 9 no longer holds.
- **Superiors reach the player, and obeying is a real choice.** The Duke's order came with obey, defy and reinterpret; I obeyed and arrived 14 days later. (Play 2, stops 3 and 4.)
- **Every act is now accounted for.** Each of the 66 came back with a fate, where the earlier report found silence. What the fate says is finding 6.
- **A yield duel did not kill,** as ruled. (Play 4, stop 8.)
- **The same answers give the same world.** Plays 2 and 3 were run twice and ended identical.

## Faults, worst first

The slice is the player's seat unless the first cell names another where the cause lies.

| # and slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| 1. Bonds and peace | vertical | premise, N | breaks play | You draw up a treaty. The game says "offered". The other side never gets it, and nothing tells you it is still in your pocket. In no run was one concluded, so the ruled ending by treaties has no road to it. | Seeds 0 to 2, 32 seasons: 769 agreements drawn up, all homage; handing one over was tried once, and refused. As the King I drew up an accord with the Duchess on day 1; none of the six lists after it offered to hand it over. `give_probe.py`: three of the 231 questions put to him do offer to hand it on, but only to people in the room, and the player's seat answers only the first question. My own Duchess was offered it: the other party was her prisoner, in the same town. The paper stays with its maker by design (`effects_information.py`, `_eff_covenant`); same text in `main`. | War; ending; how characters choose | no. The remedy sits inside C29 and A-48 (see the three changes) |
| 2. War and armies | bottom-up | S | breaks play | You are the King. Your marshal orders a march and you, your wife and your heirs vanish onto the road for forty days. You are not asked and not told, and your plans are struck out as "ineligible". | Play 3, season 2: Wilhelm Voss marches on Oastad on day 2, and all seven people arrive on day 42. No stop came in days 19 to 54. It happens unseated too (seed 0, season 3). A march takes everyone of the faction who is in the town (`loop/sides.py`, `seat_people_at`; same in `main`). In 32 unseated seasons, 67 named people were taken along by someone else's march. | Orders; the seat | **yes.** Ask the player first, as callers already do (yes, no, later), and a king can stay home; or let the marshal take him, and it is a hazard of the court the player must at least be told of |
| 3. Personal combat; health | horizontal | R | breaks play | One lost fight and the campaign is over for you, though you live. You drop to 1 health of 1,000 and get back 50 a season. Below 100 you have two meetings a season instead of five. After a few fights you can never rise above 99. | Two of my four ended this way. Unseated: after one season 5 to 8 of 46 named people are under 100; after eight, 14 to 18; after sixteen (seed 0), 24 of the 40 living, 17 of them at exactly 99. `budget.py` (floors 800, 500, 100); `recovery_step=50`, marked as an assumption (H-1246); lasting marks lower the ceiling to 799, 499, then 99 (`effects_combat.py`, `marked_ceiling`). Same setting in `main` and wave 3. | Mass battle; time | **yes.** Faster mending keeps the player in the game and makes war cheaper; the present pace makes every fight a likely end to active play |
| 4. The seat | top-down | premise | breaks play | The list offers acts the rules are bound to refuse, often with a chance printed beside them: "befriend, 72%" of somebody two provinces away; "travel to court, 100%" where the guard shuts you out; "take up a duty, 36%" in a seat you already hold. | 19 of my 66 acts. Of rows to befriend, question or teach someone, 83% to 98% name a person who is not there, though the row already carries a mark that says who is. Unseated seed 1: 560 questionings, 219 friendships and 174 trainings refused outright. The Confessor was offered the removal of the King's lords; all three he tried were "unauthorized", and all stayed on the list. | Knowledge; offices; how characters choose | no. OFFER/1 covers only someone already found absent |
| 5. The seat | bottom-up | R | breaks play | The act your plan turns on is not on the list, and nothing says why. | The Jarl could plot against thirteen people but not the Duke. The game offers a plot only against someone your character already thinks ill of (`world_q.plot_targets`; same in `main`), and the "withheld" line, which does give reasons, never mentioned it. The Confessor had nine council sittings on his calendar and no way to speak at any; the one case he was offered to judge was refused because it was not his to judge. The Duchess could offer peace in another power's war on the Guilds, but not in her own. | Offices; courts; bonds | no. That character limits the choice is ruled (the avatar ruling); hiding that it did is not |
| 6. The seat | vertical | S | weakens play | "Ran", and nothing more. Your pledge failed, your levy did not turn out, your decree was ignored; each is reported as done. The list of letters sent still says "no word". | 14 of 66 acts; 5 of them had failed. Cause: the result of a letter or an order is held back until word arrives, and word that is the player's own doing is never counted as word (`play_surface.py`, `_outcome` and line 599). Refusals repeat an event name (`march.refused`, `interrogation.refused`) or state the wrong clause (the road was open; the guard was the reason). | Knowledge; orders | no |
| 7. Mass battle | lateral | S, E | breaks play | You are told your enemy "won the field", and so did you. You are not told that you lost, that you were hurt, who won your duel, or that your own town has fallen. | Play 2, stop 6: "field won" is attached to both jarls and to the three Altonians who beat them. Play 4, stop 6: attached to the beaten Guild leader. The word names the attacker's result and is pinned to everyone present. The Jarl's health figure had simply changed; his wound reached the news one stop later. Play 4, stop 8: a duel reported as "declared, wounded, a skill improved". Erzbach was seized from the Duchess on day 55 of season 2, and its name is in none of her later news, the closing account included. | Personal combat; knowledge | no |
| 8. The seat | horizontal | E | weakens play | The list grows without end, much of it repetition and some of it nonsense: declare war on the remark "Auerheim holds 26 grain"; offer a cardinal homage on the terms "the King has issued a decree". | Rule-played King: 1,243 rows to 9,566 in four seasons. My King's 22,491 rows: 37% are the same act through his second title, 13% are a war, pledge or treaty about a passing remark or a war itself; 73% stood on the previous list word for word. War on a remark is always refused. The length was known (gameplay read, gap 4); that it grows nearly eightfold, and why, is new. | Bonds; argument | no. INST/3 merges forms; it does not touch remarks as terms |
| 9. War and armies | top-down | premise | weakens play | You declare war and there is nowhere to march. Or your army walks into the enemy capital unopposed, and nothing changes. | 9 of the 17 wars in the long runs are on the Guilds, the Löwenritter or the Restoration Movement, which hold no land. Of 128 arrivals, 107 met nobody. The rule-played Duke entered nine places, the King's capital among them, and took none of them. That marching in need not mean taking the land is ruled (A-66); nothing tells the player that seizing is a separate act, to be done before moving on. | Bonds; places | **yes, one point.** Should a war on a power without land be allowed? If so it needs an aim (its leader, its halls); if not, most first-season wars go |
| 10. Bonds and peace | diagonal | R | weakens play | Starting a war and ending one cost nothing. Two free letters start two wars, and two more end them with nothing settled and the prisoner still in the cells. | Play 4: declared on days 1 and 37, dropped on day 55 of season 2; both read as over. The fighting itself does cost: a town and a body. | War; courts | no; pass to auditors C and E |
| 11. Ending | horizontal | R | weakens play | You are never told how the realm stands or what would end the game. | Each season the engine lists what stands between the realm and an ending: which power holds which province, and which troubles are open (`near` in the saved states). No stop carried it. No ending came in any run. | Time and ending | no; gap 10 of the gameplay read covers sending the ending, not the distance to it |
| 12. Time | horizontal | E | small | A ruler can spend a whole season's meetings in ten days. A peace sent "by letter" takes a meeting and three days, though writing is free. | Play 3: five meetings on day 1, none left at day 19, and the list still held 2,679 rows with nothing marked as beyond reach. The five is ruled (R11), and writing is ruled free (R1). | Bonds | no; the letter form should follow R1, or say why not |

## Coverage: the player's seat

| | top-down | bottom-up | vertical | lateral | horizontal | diagonal |
|---|---|---|---|---|---|---|
| **premise** (you choose, it happens, you are told) | finding 4; orders from above hold: received, obeyed, arrived | finding 5 | findings 1, 6 | holds: declare, march, capture and set terms each opened the next | holds: calendar, letters out and unfinished acts carried from season to season in all four plays | holds: news of a plot by a guildswoman in the capital reached a wounded jarl and changed what he could do |
| **N** (would the game be worse without it) | holds: remove the player's choice and you have the unseated run, which differed in all four plays | holds: the Jarl's argument moved a fellow jarl's aims | finding 1: in 32 seasons no agreement was handed to its second party | holds: capturing opened the questioning of a prisoner, which nothing else did in any run | holds: an act begun in season 1 (joining, drafting, appointing) still stood in season 2 | holds: the King's silence changed twelve offices across the realm |
| **E** (simple choices, outcomes you can foresee) | finding 8: one decree in seven forms, through two titles | finding 5: no word for what is missing | finding 6 | finding 7 | findings 8, 12 | finding 10: a war is one free letter with no foreseeable cost |
| **R** (strategy, variety, impact) | finding 9 | finding 5 | finding 1: no strategy by treaty | holds in part: seats play differently, 25 to 55 kinds of act | findings 3, 11 | finding 10; and a private duel ended the Duchess's war for the season, which is the good kind of crossing |
| **S** (pauses, hands over, one method) | holds: the days stop for an order that needs an answer | finding 2 | findings 1, 6 | finding 7 | finding 3: after a wound the stops go on with nothing to do | holds: a duel, a battle and an argument all came back in one form of report |

## The three changes that would most improve play

**1. Let an agreement reach the other party.** When both are in the room, hand the paper over as part of drawing it up; when they are not, keep "take
it to them" on the list until it is done or dropped. This wakes nearly half of a ruler's list and opens peace, vassals and the ending by treaties.
*Against the rulings:* C29 and A-21 say every agreement but peace is made in person, and this keeps that. A-48 already rules that the player picks which
question to answer; the seat does not offer it, and that is where handing the paper over is hiding. R21 wants treaties to count towards the ending. No conflict.

**2. Make the list honest, and the answer plain.** Mark or fold away what cannot work here and now (the row already knows who is absent), stop offering
passing remarks as causes of war or terms of a treaty, name the act the player would look for and the reason it is missing, and report the result the player's own character already knows.
*Against the rulings:* §C.11 has the engine owe the player what the character holds, which this is. OFFER/1 and INST/3 go part of the way. AX-2 forbids using what the character
does not know, so the mark must rest on what they have seen, and "not known to be here" is an honest mark. The avatar ruling keeps character limits; this only shows them. No conflict.

**3. Keep the player in the game.** Ask before the player's person is marched away, with the yes, no or later that callers already get, and let a survivor mend in a few
seasons, not twenty. *Against the rulings:* the five meetings (R11) and lasting marks are untouched. The mending pace is an assumption awaiting Jordan (H-1246, ED-IN-0442), and I found no
ruling on who marches. Both parts need his word: findings 2 and 3 state the choice and what follows from each side.

## Limits

- Two seasons and one play for each seat, by one player. Callers were always answered yes, by a standing instruction, not case by case.
- I read the stops through my own scripts, which put names on ids. Findings about wording are about what the game sends, not about a screen.
- Finding 4's shares count rows by the mark each row carries. I checked that mark against refusals in my own plays only.
- Wave 3 (food by town size, casualties and facing in battle) was not played. Hunger did not come up in my four plans, and I judge nothing about it here.
- I did not find out why the Duchess's march on Altonia or her questioning of the prisoner was refused. That a player cannot tell is the finding.
- Of the leads, I confirmed 8 (no agreement was ever joined; finding 1 gives the step that fails) and found 9 repaired in the snapshot. The others I leave to their auditors.
