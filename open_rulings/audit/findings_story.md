# Emergent story quality: findings

**Verdict: no, not yet. The runs hold real threads of story, a handful of them good and one or two very good, but almost every one stops where the story should turn, because the
largest things that happen (a death, a duel, a beaten army, a sworn plot) are almost never anybody's reason to act.** People are distinct, they want
things, they are refused, and small refusals are answered. Large blows are not. Over sixteen seasons the realm grows quieter, not tenser, which is the
reverse of the owner's ruling that stakes should ratchet until government breaks (ED-IN-0339, ED-IN-0341).

Judged on the saved runs of game code 99fcb21e. Nothing in the game was changed. An event number is the first eight characters of the engine's own event id
and can be looked up in `runs.tar.xz`; `s3d12` is season 3, day 12. Hunger figures here date from before the food repair and are not reported as faults.

## How this was checked

- All five chronicles and all three seat files were read through, in a copy that shortens only repeated wording. The chronicle prints a sample of each kind
  of event, so threads were followed in the saved states, which keep every event, the event that set each act off, and the fact the person was answering.
- Each thread was then attacked: did one step cause the next, or did two things merely happen in order? The engine records what decided each choice. Where it
  says "draw", chance settled it: the die outvoted the best option, or two options tied.
- People's memories are not in the saved states, so I replayed the first three seasons of seeds 0 and 1. Every season ended in the same state as the saved run. Memory
  claims therefore rest on those six seasons only.
- Counts cover seeds 0, 1 and 2 (32 seasons, 61,000 acts) unless seed 3 is named. Seed 3 has two seasons, too few for a thread.
- Not done: the long runs had no player and the three seats were played by a written rule, so nothing here says how a person at the controls would feel. No one else has checked my readings.

## What works, and how it was shown

1. **People read as themselves.** For the 46 named people, I compared what each spends their acts on across seeds 0, 1 and 2 (first eight seasons). The same
   person in another world resembles themselves (likeness 0.48, where 1 is identical); a different person does not (0.00). One time in three a person's nearest
   match in another world, out of 46, is themselves; chance would give one in 46.
2. **Small refusals are answered.** The dismissed spymaster turns up to defy orders, petition and plot; the marshal served with a warrant answers it with a
   challenge. These links are the engine's, not mine (threads 1 and 5).
3. **One thing leads to another across people.** In seed 0, 13,222 of 29,314 acts were set off by a traceable earlier event. 3,218 of those stand at the end of a
   chain through three or more people, and 2,195 of the chains mix private acts (a tie, a plot, a lie) with public ones (an office, a law case, a march).
4. **A throne left empty by a death is claimed.** In the test run where the King dies, the Queen claims his seat on s1d56 (b43bff02), set off by the vacancy.
5. **The world acts with nobody playing.** Wars, a conquest of the capital, trials, purges and duels all arise unprompted in every long run.

## The nine best threads

### Seed 0 (sixteen seasons)

**1. The dismissed spymaster.** On s1d16 the King takes the post of Spymaster from Kolbrun Thale (fc02e0cd). Three days later Kolbrun tries to defy the King's
order and fails (ea03f753), then files a petition against Lisbeth Ehrenwall, commander of the standing army (dcf7fb77). The King's answer, whether or not it
is meant as one, is to give Kolbrun's old post to Lisbeth (ce179dc8, s1d33). Kolbrun openly withholds obedience (8b08ff52, s1d39), leaves the
court for Ehrenfeld (4f1436a8, s1d75), and the next day Sigrid Torsvald's soldiers march in and leave Kolbrun at death's door (f651e434). In season 3 Kolbrun
tries to draw Rikard Solberg into a plot against the King and is turned down (3a29dcae). Rikard then challenges Kolbrun (6ebc0ecf); Kolbrun, struck down again by
Sigrid eight days later (1d383357), accepts, and from a sickbed fights two duels in a day that halve Rikard's health (83a5f9f6, 8f5952f6). The King tries to use Kolbrun
to serve a warrant on Lisbeth (205ca4e8, s3d73). On the first day of season 4 Kolbrun dies (fc1c016e).
*Whose links?* The engine's: the petition, the new appointment (set off by the dismissal), the defiance, and the duel, which Kolbrun accepts with "the King ignored my
petition" as the fact in mind. *Mine, or chance:* the dismissal itself and the move to Ehrenfeld were settled by chance; Sigrid's attack had nothing to do with
Kolbrun; Rikard's challenge arose from an unrelated remark about grain. The death answers nothing and is answered by nothing: over the
next four seasons people make 28 council speeches about the dead Kolbrun, 8 offer Kolbrun an oath, and one tries to recruit Kolbrun to a plot.

**2. The duke who cannot keep a jarl.** Duke Vaynard of Varfell strips Njal Torberg of command (03cef09b, s1d20) and Björn Holdar of the western highlands
(06eb24c9, s2d12), gives Oastad to Ingrid Stenskald (91b8002e), then takes that and another seat back (3724aeae, 1b70ded3, s3d18) and keeps them (665a748b,
3b2775c0). Halvardshelm goes to Björn (76908a8a, s3d22) and is taken away fifteen days later (56192e39). Here the King steps in and gives Vaynard's province to
the commander of the standing army (11c8dcdd, s3d76). Vaynard dismisses the commander (dfd0bda0, s4d5); the King hands the province to Vaynard (620f62fc, s4d22).
*Whose links?* Each appointment really is set off by the seat being created or emptied. *Broken:* nine of the twelve steps were settled by chance (the three that
were not are all dismissals). The dismissed jarls' only answers are to ask for their places back, from which dismissal bars them, and to forge papers about
Vaynard, Ingrid 68 times. The King's interference is not policy: the King fills whatever seat falls open with the same two people (fault 3).

**3. The general who declared war and was promoted.** Lisbeth Ehrenwall declares war on the Crown (a02a14d3, s1d5). Theodor Kreutz of the royal guard attacks
and is crushed (8272ecea, s1d37). Lisbeth dies on s9d1 (1ab5987b), the war ends with its maker, and all eight seats Lisbeth held stay empty to the end of the run.
*Broken:* between the first event and the second the King, who had been told of the war, gives Lisbeth command of the Riskbreakers and the
Knighthood of the Peace (5e842c60, 6b893bfe, s1d15), the spymaster's post (ce179dc8), and on the day of the attack four provinces (d719cd7a, 66007eb5, 43c72eae,
f35df982). A replay of season 1, matching the saved run exactly, shows the news of the war in the King's memory ahead of every one of these
grants. The war never produces a campaign. This is the best premise of the seed and it is played as a clerical error.

### Seed 1 (eight seasons)

**4. The trial in which everyone had plotted.** Cardinal Arnlod Olafsson persuades Magnus Klapp to join a plot against the Restoration's leader (0ff4968f,
s3d27). Thirteen days later Klapp brings Arnlod to law for that plot (c3ef6660). Klapp then forms a plot against Arnlod with Osten Jarnstal (da189f10, s3d80),
and it is Osten who sits as judge and finds against Arnlod (3e25de80, s5d14); Arnlod is bound to Osten's service. Klapp uses the verdict to recruit Aldric Hann (db8c6c7d,
s5d33) and tries to have the case reopened (adb6be1c, s6d12, refused).
*Whose links?* The engine's: the charge names the plot Klapp had been sworn into; the verdict sets off both later steps. *Mine:* the corruption. Osten judged
because a case was waiting before him, and the pact with Klapp was settled by chance; nothing shows the plot swayed the ruling. It is a fine thread all the same,
and the chronicle never puts the four facts side by side.

**5. The duchess who turns on her own marshal.** Inge Baralta of Hafenmark swears Uta Falkenrath into a plot against the King (0f5253eb, s4d19) and
the next day tries to have Uta arrested (103b28f1). A second warrant is handed to Uta, to serve on Uta (6c52f77e, s4d73). In season 5 Inge strips
Olaf Geirson of command (25dff4e6) and Uta of the banner (414a04c0), then challenges Uta (20a72281). Uta, with the warrant in mind, defies an order (951bb04b) and
challenges Inge in return (6ec8487e, refused). Warrants go on for two more seasons; Uta signs up to the Duke of Varfell's war (7d8fe5c8, s7d3). Inge cannot
refill either post, because those she dismissed are barred from them, offers them back to Olaf anyway five times (04658fff, bae4cd72, efb289a6, c1e86dcc,
81ad75c6), and finally sits in Uta's seat herself (d5e0198d, s7d12). A judgment binds Uta to serve Inge (18806967, s7d37); Uta takes service under
the lost seat (3b4217f1, s7d55) and by s8d37 is telling the guard that Inge is dead (97218d30).
*Whose links?* Uta's replies and Inge's failed appointments are the engine's. *Broken:* Inge's side has no cause. All Inge's acts here are filed under one standing wish,
to weaken the Church, and the charge on most warrants is that Uta "sits on the Duchess's bench", which is Uta's job.

**6. The friend killed by a friend.** This is the best story in the data, and the game does not notice it. Carin Vedel and Uwe Askeland are the Restoration's inseparable pair: each
seeks out the other above anyone else, to plot, quarrel and make up. They swear two conspiracies together (e337bd4f, 1474ae2e). When their leader turns them both away,
Carin challenges Uwe (fd1d7e5c, s1d48); Uwe accepts and is badly hurt (cd942c55, s1d55). Carin does it again (71b7f3fe, s2d4), and the second duel leaves Uwe at death's door
(23ac7f12, s2d21). Three days later the dying Uwe tries to nurse Carin (1b78cc3d). Uwe dies on the first day of season 3 (6b7dac64). The next day Carin asks Uwe to join another plot
(28194669) and goes on trying to argue politics with Uwe, 23 times, until the run ends in season 8.
*Whose links?* The engine's: each duel follows the challenge, and Uwe's nursing follows the wound. *Mine:* that the wound led to the death, which is recorded only as an illness at the season's turn;
and the friendship, which is a pattern in their acts and not a bond (Uwe asked for one on the day of the first duel and was refused, 1a4286b9). *What is missing:* a replay of these three seasons, matching the
saved run, shows nobody holding any news of the death. Nine people, Carin among them, know at first hand only that there is no Uwe, and Carin never weighs it.

### Seed 2 (eight seasons)

**7. The fall of the capital.** Zoe Palaiologina of Altonia declares war on the first day (c4ca7110) and walks into Aschenbach unopposed (b8fd1323). At Ehrenfeld
the Crown's spymaster is cut down (e87195e1, s2d13). Kronmark falls (1744dd17), then Lowenskyst with Theodor Kreutz (6451b383, s3d57). On s4d25 the capital falls; the Queen, the
heir, Princess Elske and Hedda Kronvald are all at death's door (11f29fe8), and Zoe's officer takes the city (37210c9d).
*Whose links?* Six towns are seized, each following Zoe's arrival; that chain is the engine's and it is the most legible in the data. *Broken:* nobody
answers. The only acts set off by the loss of the capital are two attempts by a soldier to surrender it, after it is lost (eeecdedb, e2d33ccb). In the
rest of that season and the next the Princess forges letters 37 times. The King does try to march on the city three times (6e4de029, 2bccd0ce, 257bd027), is refused every
time, and in no case is the loss what moved the King: the facts in mind are the King's own health, an interview and a petition. All 18 of the King's marches in this run are refused.
A favourable reading that failed: Alexios, the Princess's Altonian husband, leaves Altonia on hearing of Ehrenfeld (f98743c0, s2d54). It looks like conscience.
Seventeen days later he signs up to the war (5ee010a0), and he then takes up and drops the cause of conquest seven times in five seasons.

**8. The king who crowned his enemy.** The King gives Duke Vaynard two provinces (7670b8cc, dc6f0f89, s1d37), the stewardship (8a7c11e5) and two more (faa77005,
6bd96888, s2d37). Vaynard uses the new seats to try to prosecute the King, on the charge of holding the throne (1fd8fbcb, s3d26, and d9efbcc4, s3d62; first tried as duke, 58415cdd, s2d82). On s3d12 Vaynard marches on the King's
own province; the King fights there in person and Elske is hurt (08d8dc4f). Eight days later the King grants Vaynard four seats (5f0aabae, 651e3605, 9bb2e4a0,
de189fc6), and on s3d40 the lordship of the very province just attacked (293b9a54). Six days after that Vaynard attacks it again and
wounds two of the King's children (ebd27edd). On s8d1 the Queen dies (a6ae362f); on s8d37 the King gives Vaynard her title (6a2058c8).
*Broken:* a satire nobody wrote. Every step on both sides is recorded as settled by chance; only the vacancies link them.

**9. The informer in the Church.** Aldric Hann draws Cardinal Aldric Tormann into a plot (e6318c8a, s6d7). Tormann draws Hann into another (4ce60014, s7d12), and
three days later prosecutes Hann for joining it (268aa1ab). Magnus Klapp convicts (4cff8d44, s7d35). Tormann tries twice more (8dda811d, 07cc2c10).
*Whose links?* The verdict is set off by the charge, and the charge is the plot Tormann had just proposed. *Mine:* the entrapment. Both of Tormann's
acts were settled by chance. The same shape appears in seed 1 (thread 4), so the rules do breed informers; that is worth keeping and worth telling the player.

## Answers to the eight questions

**1. Do runs hold stories?** Beginnings and middles, seldom ends. Want, obstacle and answer are common at the scale of a slight. The consequence that
comes back is rare, and in none of the nine threads does the person who did the harm have to face it.

**2. Do people read as themselves?** Mostly yes. The King issues orders and hands out seats in every seed (13 to 24 points above the average person for orders). Vaynard defies orders in every seed.
Carin Vedel argues with Uwe Askeland and forgives people. Inge Baralta orders, dismisses and re-appoints a small household. Two cautions: much of this is the office,
since only office-holders can do these things, and about a quarter of the cast do not hold. Elske, Torben, Gerik, Annalie, Björn, Joren, Frieda and Sigrid are as like a stranger as
themselves from one world to the next. The royal children are the ones a player would most want to know.

**3. Do causes chain?** Yes, through talk and paper. The commonest link in seed 0 is a remark that somebody then argues about (859 times). Chains across private and public life exist;
the longest I found run to six or seven people, but they carry remarks such as "Arnlod's approach was deferred", not deeds. Across places, war is the
only strong carrier.

**4. Does tension rise, turn and resolve?** It falls. In seed 0:

| season | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wars declared | 4 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| plots formed | 7 | 7 | 4 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| seats granted | 9 | 4 | 5 | 5 | 2 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| challenges made | 21 | 11 | 6 | 16 | 24 | 16 | 11 | 11 | 12 | 9 | 2 | 2 | 6 | 2 | 2 | 2 |
| letters forged | 76 | 139 | 271 | 176 | 203 | 225 | 288 | 315 | 312 | 372 | 357 | 324 | 296 | 287 | 362 | 391 |

Two things run the other way. People go on joining plots already formed, up to four a season. And riots rise, peak at 20 put down in season 7 and ebb to 4,
which is the only arc in the data that climbs, turns and falls; hunger drives it, and hunger has since been changed.

Seeds 1 and 2 open the same way (11 and 9 seats granted in season 1, one or two a season by the end), though their duels keep a steady pace. The first season is
the most eventful in every run.

**5. What does a reader tire of?** Forged letters (19 to 28 of every 100 acts). The rumour that the King is dead: put about 748 times in 32 seasons, 26 of them by the
King in person, once to a marshal already dead (b6b0d161). In seeds 0 and 2 nobody ever acts on it; in seed 1 two people do, and one of them, Kolbrun, spends six days trying to raise plots. Marches on empty places. The same dismissal, the same refused case, the same refused seat every season. By the chronicle's own
count, a quarter of season 1's acts in seed 0 repeat an identical act; by season 15 it is over half (935 of 1,722).

**6. What does the world make with no player?** Openings in plenty: every run has wars, plots and purges within twenty days. It does not make sequels. An outside
event that no character caused (ruled in, ED-IN-0517) would help most in the quiet later seasons.

**7. Is the record legible?** Not to a player. Events carry programme names ("appointment.resisted", "tenure.closed"); the reason given for an act is
usually that the person "saw" somebody; nothing marks the capital's fall as larger than a failed training session. I could tell these stories only by querying the
saved states. The chronicle prints cause and effect far apart, or not at all.

**8. What is absent that the premise promises?** An offer of peace: none in 32 seasons, though peace by letter is built. Wars do end, but only when the
one who declared it drops it or dies, and Zoe declares the same war on Varfell three times (seasons 1, 5 and 9), dropping it in between. An arrest: none. A birth, an heir coming of
age or a newcomer: none. A succession in a long run: none, though the King-dies test shows it can happen. A sentence that matters: 37 rulings, and the penalty I saw was
service to the judge. A quarrel that closes. An ending.

## The three seats, as stories

- **The copyist with a grudge** (ten stops). The grudge against Sæmund Haelgrund never meets an opportunity: no petition, charge or challenge against him is offered at any
  stop. Uwe Askeland calls again and again, to conspire and to argue. That could have been the story and the player has no way to see it as one.
- **The duke who wants power** (four seasons). Nine marches, none opposed, the capital included. A conquest without a person in it: no one comes to the duke to
  beg, threaten or bargain, and the duke ends holding one town more than at the start.
- **The king who means well** (nineteen stops). Of 57 questions put to the King none was a decision to be made. There was nothing to judge at 11 stops, nothing to forgive at
  18, nothing to pardon at 19. Yet a fine story lay there. On s2d1 the King's daughter Elske asks the King to join a plot against Cardinal Magnus Klapp and the seat says yes; within weeks the King
  is prosecuting her for plotting, then the Queen and the heir as well. The game reports this as `case.refused`, `scope:off_king true`, and the player will not learn that their family was conspiring around them.

## Faults, worst first

All evidence was seen on game code 99fcb21e. For faults 1 and 2 I compared the list of events that call for an answer (`engine/season/rosters.yaml`, `occasion_answers`) in
that code, in `origin/main` and in the third-wave branch: none has a rule for a death, a defeat, a lost town or a discovered plot. The other faults were not re-run on newer code.

| slice | direction | test | severity | what a player would see | evidence | related slices | needs owner's ruling |
|---|---|---|---|---|---|---|---|
| How characters choose | diagonal | premise, R | breaks play | **1. The great events move nobody.** A minister dies, a champion is cut down, the capital falls, a plot is sworn, and the next day everyone does what they would have done anyway. Carin kills Uwe and goes on arguing with the dead (thread 6). | Of 65,236 acts in four seeds, set off by a death: 0; by a plot laid or joined: 0; by a duel: 3; by a town seized: 18, none of them an attempt to take it back. By a remark: 4,069; by a petition: 1,596. No death, duel, seizure or plot ever became the question a person was weighing. A wound is the exception: it does bring people to tend it. Of eight named deaths, three acts followed, all to refill an empty seat (b61ee41b, 6a2058c8, 26934e13). | Bonds, pledges, peace and factions; Knowledge, rumour, records, secrets; War and armies across a season | no: the shape of the fix exists (change 1) |
| Time, turn order, setup, ending | horizontal | premise, R | breaks play | **2. The stakes run down.** The most dangerous season is the first. By season 11 there are no new plots, almost no challenges and no new wars, only more forged letters. | Table under question 4. War declared: 4 in season 1, 2 in the fifteen after it. Seats granted: 9, falling to 0. Forgeries: 76, rising to 391. Seeds 1 and 2 begin alike. | Bonds, pledges, peace and factions; Offices, seats, succession; War and armies across a season | no: ED-IN-0339 and ED-IN-0341 already ask for the reverse |
| Offices, seats, succession | vertical | premise, S | breaks play | **3. The ruler promotes the people making war on the Crown.** The King fights a duke in the field and hands the duke that same province four weeks later. | Seats the King granted in four seeds: 59; to Lisbeth Ehrenwall or Magnus Vaynard: 52. In seed 0 the King had been told of Lisbeth's war before every grant of season 1 (replayed, same end state c7f9ffab). Seed 2: 08d8dc4f, then 293b9a54, then ebd27edd. Seed 3: 12 seats to Vaynard in two seasons. | Orders, obedience, loyalty, unrest; War and armies across a season | no, if a rebel in arms is simply weighed as one; yes, if the Crown is meant to buy its enemies off |
| Knowledge, rumour, records, secrets | bottom-up | E, S | breaks play | **4. The record cannot be read as a story.** Programme names for events, "saw somebody" for a reason, the fall of the capital the same size as a failed lesson. | Every chronicle. King's seat: 57 questions, all "a claim has landed"; refusals such as `give.unlicensed` with no words. I needed the saved states and my own queries for every thread above. | The player's seat; How characters choose | no: ED-IN-0352 asks for legible plot points |
| Knowledge, rumour, records, secrets | lateral | premise, S | weakens play | **5. The dead stay in the conversation.** Courtiers argue with a dead marshal for years, swear oaths to a dead spymaster, and speak at council about both. The King tells his dead marshal that he, the King, is dead. | 577 acts aimed at eight dead people (argue 234, forge 80, tell 80); b6b0d161. In the same runs 27,647 choices turned on a living named person and 0 on a dead one, so people do stop thinking of them. | Petitions, councils, law and courts; Bonds, pledges, peace and factions | no |
| Personal combat and duels | horizontal | premise, R | weakens play | **6. Being cut down costs little.** The same people are struck to death's door again and again and are plotting, forging and duelling within days. | 116 times a named person was struck to 1 of 1,000; eight named people died, all on the first day of a season. In seed 0 people who began the season below 100 of 1,000 did 8,704 of 25,092 acts from season 2 on. Kolbrun, at 1, fights two duels in a day and takes Rikard from 1,000 to 517 (83a5f9f6, 8f5952f6). Björn is cut down four seasons running in the same town (cf573263, 7f99f1f3, dc52b847, 19850bc3). | War and armies across a season; Places, buildings, health, migration | yes: how long someone near death is out of play. Longer gives wounds weight; it also lays up the player's own character. The rule that yielding never kills is untouched |
| War and armies across a season | horizontal | premise, S | weakens play | **7. War has no shape.** The attacker walks in; the loser neither rallies nor sues for peace; the same town is fought over for years. | Seeds 0 to 2: 107 marches met nobody, 24 were won, 19 lost, 7 drawn. No offer of peace, though peace by letter is built (BONDS/4). Wars ended only when the declarer dropped them or died. Seed 2: all 18 of the King's marches refused; those on the capital in seasons 5 and 7 name only an internal reason, `party_gap` (6e4de029, 2bccd0ce). Seed 1: the King beats Varfell at Auerheim twice (54d1b59b, 3d137420), the Queen is broken there between (6aa4f956), and the town never changes hands. | Bonds, pledges, peace and factions; Orders, obedience, loyalty, unrest | no |
| How characters choose | vertical | E | weakens play | **8. The motive shown is often not the motive.** A person appears to act because of a slight when in fact the die settled it. | Chance decided 66 to 70 of every 100 choices in each seed. All nine threads lean on at least one such step. | Dice and odds; Knowledge, rumour, records, secrets | no: say so in the record. ED-IN-0352 forbids touching the draw |
| Petitions, councils, law and courts | lateral | premise | weakens play | **9. People are charged with things that are not wrongs,** and the guilty are not punished. | Of 138 charges in seeds 0 to 2, 89 were "holds an office" or "was seen"; most were refused. The commonest ground for a warrant was sitting on a bench. No arrest in any run. Sentence seen: service to the judge (3e25de80, 18806967). | Offices, seats, succession; How characters choose | no |
| How characters choose | horizontal | N, E | weakens play | **10. The same few gestures, endlessly.** | Forging is 19 to 28 of every 100 acts. "The King is dead" put about 748 times. In seed 0, acts identical to another in the same season rise from a quarter to over half. The Duchess offers the same barred post to the same man five times (seed 1, thread 5). | Knowledge, rumour, records, secrets | no |
| Bonds, pledges, peace and factions | lateral | premise, E | weakens play | **11. People swear by the paperwork.** Someone pledges themselves to "Frieda Kessler travelled" or argues for "Arnlod's approach was deferred". | Seeds 0 to 2: 696 of 815 statements, 2,535 of 2,954 pieces of news and 1,179 of 2,046 pledges are about an entry in the game's own log. Some of these are real news (an appointment, a march); most are refusals, failures and lessons. This is after NEWS/2 removed the worst. | Knowledge, rumour, records, secrets; Argument and social contest | no |
| Offices, seats, succession | horizontal | R, S | weakens play | **12. The stage empties.** Nobody is born, comes of age or arrives, and seats left by the dead stay empty. | Seed 0: 18 seats empty by season 9, 19 from season 11. Lisbeth's eight are never filled. No succession in any long run, though the King-dies test shows the rule works (b43bff02). | Time, turn order, setup, ending | no for seats; newcomers are content the owner has asked for (ED-IN-0517) |
| Petitions, councils, law and courts | lateral | premise | small | **13. No one can look into what happened to a person.** The Queen, the King, the heir, the Princess and Hedda each try to examine the dead marshal and are turned away. | `examine` aimed at a person or a town's people: refused 354 of 354 times. The five on Wilhelm Voss are in season 7 of seed 0 (bb96d9c0, 90f61d72, 222aa5c1, 31be0ada, 3ff3d697). | Knowledge, rumour, records, secrets | no |
| Offices, seats, succession | top-down | premise | small | **14. The Queen's title goes to a duke, or a clerk.** | Seed 2: 6a2058c8 (Vaynard). King-dies test: 164e00a9 (Peder Almstedt, given it by the Queen herself). | The player's seat | no: already ruled, not built (ED-IN-0357) |

## The three changes that would most improve the stories

**1. Give every great event somebody who has to answer it.** The game already has the device: a list that says which kind of news calls for which kind of act (an empty
seat calls for an appointment, an order for obedience, a challenge for acceptance). It has no line for a death, a defeat, a town lost or a plot discovered. Add
those four, put to kin, sworn followers, the loser and the target, and let them answer with acts that exist: mourn by a visit or a petition, demand redress, offer
peace, change sides, forgive, conspire, claim the seat. This also serves the ratchet, because each blow would then prompt another.
The news has to arrive first: at present a death is meant to reach only those present, those on its trail and those told (`engine/season/epistemic.py`, line 721), and in the one death I replayed it
reached nobody (thread 6).
*Checked against rulings.* It makes the ratchet likely without scripting it, as ED-IN-0341 requires, since the lines name kinds of event and never persons. It touches no odds (ED-IN-0352).
It leaves the scoring of declaring war, marching and retaining alone (ED-FA-0056). Most answers should be civil, because fighting is meant to be rare (ED-IN-0337). The current plan adds nine such lines
(v17, PROMPTS/1 to 9) and none is one of these four. *It has worked if* in the same three seeds acts set off by deaths, defeats, losses and plots are no longer near zero, and new plots and
wars no longer dwindle to nothing by season 11.

**2. Let blows and betrayals stick.** Three small rules. Whoever is known to be in arms against the giver counts as such when seats are handed out. Someone at death's door is out of play until mended,
apart from what can be done from a bed. Once a death is known, the dead are no longer spoken to, sworn to or argued with.
*Checked against rulings.* Small wrongs are still forgiven more often than not; I read marching on someone's home as not small, which is my reading and not a ruling. No yielding or
first-blood fight becomes deadly. ED-FA-0056 leaves the scoring alone for `declare`, `march` and `retain`; granting a seat is not among them, but the first rule comes close to it and should be shown to the
owner in that light. The second needs the owner's word on length (fault 6). I found no plan item for any of the three.

**3. Write the season down as a story.** Close each season with a page of plain sentences: the few largest events in order of weight, each with what led to it and what came of it, using the causes the
engine already keeps; where chance settled a choice, say "on a whim". Give refusals a reason in words. And thin the noise at its source: extend the existing list of things that are
never news (refusals, lessons, failed approaches), include in it the rumour that a living king is dead, and do not offer again an attempt that failed the same way until something about it has changed.
*Checked against rulings.* Legible plot points are the owner's own aim (ED-IN-0352, first point). The list exists (NEWS/2, built). `harness/storybar.py` already describes many
of the shapes to look for, though it is a measuring tool and players never see it. Dropping the repeated attempt changes what is offered, not the odds; the same must be checked for forging, which another
auditor holds.

If only one can be done, do the first. The other two make stories fair and readable; the first is what makes them continue.
