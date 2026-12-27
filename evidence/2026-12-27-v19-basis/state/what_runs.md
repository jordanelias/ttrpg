# What the game does now

Read and run on 26 December 2026 on `main`'s code at `303638db5` (Python 3.13.18; four processors shared with other
work, so times are upper readings). Where a line says "audit", it is the audit of an older snapshot (`99fcb21e`);
current state of each fault is in `issues.md`.

## 1. The commands

| command | result |
|---|---|
| `python -m engine.season.harness.register --requirements` | met 3, not met 1, partial 5. Every status is supported by its stored conditions. It runs nothing: the readings are typed in, and were taken on 18 December (`e519894b`) |
| `python tools/m1_acceptance.py --summary` (5 min 39 s) | **NOT MET**. Same seed gives the same world hash: pass. 24 seeds of 4 seasons plus 2 populated seasons, 8 invariants: 0 violations: pass. The nine requirements met: 3 of 9, fail (read from the file, not run) |
| a two-season run of the built realm at seed 0 (the game's own chooser, nobody playing) | finished; season 1: 108 processor seconds, 1,163 acts resolved; season 2: 227 seconds, 1,149 acts; world hash `01df447747ce32424ff2d2b3ebfdf014` |

The earlier figures for speed (running list: season 1 about 2.5 processor minutes, season 2 five to six) are higher
than these; the machines differ. Making the season faster is in hand (`claude/season-speed-1798319027`).

## 2. The nine requirements

| | requirement recorded | conditions | what moved since the reading |
|---|---|---|---|
| R-01 | partial | 2 of 3 | see section 4 |
| R-02 | met | 2 of 2 | |
| R-03 | met | 3 of 3 | |
| R-04 | partial | 5 of 9 | |
| R-05 | not met | 0 of 3 | |
| R-06 | partial | 2 of 3 | |
| R-07 | partial | 2 of 4 | |
| R-08 | partial | 2 of 3 | |
| R-09 | met | 5 of 5 | |

## 3. System by system, from the seed 0 run

The built world: 100 people, of whom 54 are crowds. **Nobody died in two seasons.** Counts are events in season 1 and
season 2. One seed, one run: a zero here does not show that a thing cannot happen.

| system | what happened (season 1 / season 2) | reading |
|---|---|---|
| Time and travel | dates fired 2 / 10; journeys ordered 0 / 6, set out 0 / 23, blocked 0 / 12 | The ninety-day season runs. Approaches are deferred, refused or lapse: 105 / 117 |
| Word and news | claims deposited 45,729 / 27,678; tellings 62 / 39, untold 88 / 43 | News spreads; more tellings fail than succeed in season 1 |
| Food and goods | yields taken 37 / 36; stores changed 94 / 95; hunger began 0 / 5; transfers 0 / 3, none succeeded | Towns eat by rule; hunger starts in season 2 |
| Places and building | wear 99 / 98; sites restored 2 / 4; restore failed 5 / 4; build failed 3 / 2; found refused 1 / 0 | |
| Health | body changes 11 / 42; wounds taken 42 / 56, healed 24 / 33; nursing: failed 5 / 12, done 0 / 3 | |
| Offices | offices established 5 / 4; appointments held or resisted 12 / 6; dismissals refused or resisted 9 / 3 | Dismissals that succeed do not show as their own event; a second seed 0 run traced 3 removals from 12 tries |
| Petitions, councils, courts | petitions 16 / 31; dockets formed 2 / 14; cases opened 1 / 2; rulings declared 0 / 1; warrants refused 0 / 9; no arrest | Courts barely decide |
| Orders and obedience | orders given 18 / 16; obeyed 7 / 11; failed 14 / 15; ignored dispensations 11 / 9 | |
| Plots and unrest | plots laid 6 / 11, joined 1 / 1; riots 0 / 6 put down | |
| Bonds and peace | agreements offered 25 / 24, failed 45 / 31; no agreement concluded; friendship or tie refused 108 / 52; commitments made 11 / 34 | No peace |
| Argument | arguments won 6 / 13, lost 15 / 34, refused 7 / 45 | |
| Investigation | findings 31 / 45, nothing found 39 / 58; interviews refused 418 / 161, disclosed 2 / 1 | Interviews are almost always refused |
| Forging | papers forged 77 / 188; forgery failed 70 / 135 | The largest visible act in season 2 |
| War | wars: marches declared 9 / 11, refused 7 / 17; armies arrived 4 / 6; fields fought 3 / 1; unopposed 2 / 6; surrender 0 done | |
| Duels | challenges issued 7 / 2; duels ended in a yield 4 / 1 | |
| Cards (events no one causes) | 2 / 2 drawn | |
| Endings | none | |

**The player's seat.** Not played in this collection. What #927 added is on `main` (read): each pick comes back as ran,
waited, refused or gone with a reason, the offer is paged, and the account is sent as data. No decision inside a fight,
battle or hearing reaches the pipe (`play_surface.py` calls `d.season(choose, None, ...)`, read). There is no Godot
client in this repository.

**Mass battle and personal combat** run inside the season (fields and duels above). Cannae is not reproduced (see
`issues.md`). Threadwork: `thread_read` and `craft` are withheld from play (`withheld_verbs`, read).

## 4. Where the nine have moved since the earlier evaluation

From the evaluation of 23 December (on the private page the coordinator named, measured at `806545a9`), the register, and merged pull requests. **No requirement is claimed newly met: none of its own conditions was run in full.**

**R-01.** On 23 December: Partial. People's choices change what others do, but only about one act in eight answers another person; news and papers lose the fact that would make the next person act, many acts are turned away, and play barely moves feelings. Recorded now: partial, 2 of 3 (R-01.a, the corpus reading, is the no). Since then: Letters and orders now travel by days (M.D2), a warrant or charge reaches the person named (#777), news preferences changed (NEWS and OFFER/6), and petitions reach councils (#935). In one played season I saw 919 of 2,235 named acts refused. I did not run R-01's checks, so the reading stands unverified.

**R-02.** On 23 December: Recorded met; on the evidence met for other people's decisions and weak for a person's own, because nothing records that an act was done last year. Recorded now: met, 2 of 2. Since then: The packer now skips an act already done this season, and grudges, sentences and bonds are kept (BONDS, REFUSE, #932). Across seasons only refusals are still remembered. Not re-run.

**R-03.** On 23 December: Recorded met; met between rounds, not within one, and no condition watches one scene change the next. Recorded now: met, 3 of 3; the conditions are unchanged. Since then: The season is now ninety days in five stretches, resolved day by day, with journeys, meetings put off and courts on days (#813 through #937). Everyone still chooses at the start of a stretch. Not re-run.

**R-04.** On 23 December: Partial, and flattered: 14 of 33 office-holders used an office power, only 4 a power of government; no court sat, no organised army fought, hungry towns got little relief. Recorded now: partial, 5 of 9 (no: R-04.a, c2, c4, c5). Since then: Courts, councils, war-by-head, armies and treaties were all worked on (#935, #822, #852, #869). In my one season (seed 0) seven of the nine seat verbs ran through a seat (requisition and determine did not), and three fields were contested. The valley (R-04.c6, recorded yes) still ends lost. Not met as far as I saw; only part of one conjunct's inputs was read.

**R-05.** On 23 December: Not met: 28, 28 and 30 of 75 acts carried out at least once after four seasons. Recorded now: not_met, 0 of 3. Since then: Many acts gained listed reasons (now 33 of 75 have one) and the instruments were repaired (INST). My own aperture run, one season at seed 0 only, reads built out 30 of 75. That is not the condition's own command (two seasons, three seeds) and it is not comparable with the four-season figures. Petitions, lies, forgeries and defiance still cannot count.

**R-06.** On 23 December: Barely partial: temperament decides little, no personal want can be won or lost, nobody refuses on principle. Recorded now: partial, 2 of 3 (R-06.a, a conviction term on every candidate, is the no). Since then: People's aims, beliefs and ties were written from the registry (PEO-1, ROY-1). A personal aim still cannot be met, and refusal on principle is still off. Not re-run.

**R-07.** On 23 December: Partial: memory and mistaken belief work; strong feelings are set before play; relationships barely exist; its two noes are faults in the tests. Recorded now: partial, 2 of 4 (R-07.c the losers' stance, R-07.d a planted regard). Since then: The instrument behind R-07.c was repaired (7b259fbd9): my run at seed 0 shows 3 stance receipts on the losing side with 3 fields contested. The condition asks seeds 0 to 2 and I ran only seed 0, so I do not claim it. R-07.d was not run.

**R-08.** On 23 December: Partial: not all-knowing holds; imperfect choice is too small to see, and the open condition cannot be read and asks the opposite of the sentence. Recorded now: partial, 2 of 3 (R-08.a unread). Since then: Each tie can now be printed (7310ebcf0), so R-08.a could be read; I did not read it, and its wording is unchanged.

**R-09.** On 23 December: Met, thinly: acts are rolled and a later step in a scene can hang on the one before, but such steps are few. Recorded now: met, 5 of 5. Since then: New contested rows, ballots and day-long scenes were added. I did not run its tests (test_task_draw.py, test_draw.py) on this tree, so the recorded met is not re-confirmed.

## 5. Tests

Not run by this collection. The last full run, on `9c1cf3dd` (the combined tree merged as #937), is recorded as 5,823
passed and 28 failed, all 28 also failing on `main` before it (running list). Thinning the tests and explaining the 28
is in hand (`claude/tests-thin-1798319027`).

## Stories a player can follow (Jordan's narrative session, 26 December; not re-run here)

Its answer: partly. There are threads a person can follow, but neither readable stories nor the written sample arcs
without help (3 worlds, 6 to 7 seasons).

- **Best thread with nothing fed (world 2):** the Confessor and Yrsa Vossen: claims, a duel in which Vossen is wounded,
  Arnlod Olafsson opens a case, the Confessor judges their own adversary and finds against them, Vossen lies to Arnlod
  because of it, a second duel.
- **Arise by themselves:** the King convenes (2 of 3 worlds), Ehrenwall marches on Crown land (3 of 3), one failed
  challenge by Vaynard to Baralta (1 of 3).
- **Only when fed:** the Confessor's case against Baralta and excommunication; Maret's case, arrest and judgment.
- **Forced, as the session corrected itself the same day:** Baralta's army does fight the Crown when the arrival day is
  run, and loses 10 of 10; the King's court does find against Baralta when the case names a court, 6 of 10.
- **What makes a second act follow** (2,000 to 2,500 such acts a run, worlds 0 to 2): 62 to 69 per cent were set off by
  news of the first; 28 to 33 per cent acted on a thing the first act made (a challenge accepted, an order defied, a
  case heard); 1 to 4 per cent by a change in the world. The turns a person can read are mostly the second kind.

## Is attacking still nearly hopeless? (V1, run; not re-run here)

No. But numbers help only when they come as more units.

Fought through the game's own battle, six bouts at most, graded as the season grades it: 1,652 fights in the two tables. Open ground unless it says walls.

**Band accepted beforehand.** Equal numbers: the attacker should win 35 to 65% of decided fights. Two to one: at least 65%.

| Attacker against defender | Fights | Won | Lost | Drawn | In the band? |
|---|---|---|---|---|---|
| Spearmen 3,000 v 3,000 | 120 | 37 | 45 | 38 | yes, 45% |
| Levy 1,500 v 1,500 | 120 | 47 | 32 | 41 | yes, 59% |
| Heavy foot 600 v 600 | 120 | 10 | 6 | 104 | yes, 63%, but nearly all drawn |
| Mixed 5,200 v 5,200, told to advance against told to defend (the walkthrough's case, once 2 of 12) | 60 | 41 | 14 | 5 | above it, 75% |
| Mixed 5,200 v 5,200, both told to advance | 60 | 27 | 21 | 12 | yes, 56% |
| Mixed 5,200 v 5,200, both on the plain line plan | 60 | 10 | 47 | 3 | **no, 18%** (row 4) |
| Spearmen 3,000 v 3,000 behind walls | 60 | 0 | 60 | 0 | no, and walls should do that |
| Spearmen 6,000 v 3,000, six units against three (once 0 of 120) | 120 | 114 | 4 | 2 | yes |
| The same, told to advance against told to defend | 120 | 120 | 0 | 0 | yes |
| The same, defender behind walls | 60 | 58 | 2 | 0 | yes |
| Levy 3,000 v 1,500, six units against three | 120 | 120 | 0 | 0 | yes |
| The same, defender behind walls | 60 | 60 | 0 | 0 | yes |
| Heavy foot 1,200 v 600, two units against one | 120 | 118 | 0 | 2 | yes |
| Spearmen 3,000 v 6,000, three units against six | 120 | 14 | 106 | 0 | (the weaker side attacks) |

The same two to one, but with the extra men put into bigger units instead of more of them:

| Attacker against defender | Fights | Won | Lost | Drawn |
|---|---|---|---|---|
| Spearmen 6,000 v 3,000, three units each | 60 | 35 | 16 | 9 |
| Spearmen 3,000 v 6,000, three units each | 60 | 14 | 44 | 2 |
| Levy 3,000 v 1,500, three units each | 60 | 2 | 0 | 58 |
| Heavy foot 1,200 v 600, one unit each | 60 | 1 | 0 | 59 |
| Mixed 10,400 v 5,200, four units each, line plan | 16 | 7 | 9 | 0 |
| Mixed 5,200 v 10,400, four units each, line plan | 16 | 6 | 9 | 1 |
| **Spearmen 3,000 v 3,000, six units against three** | 60 | **53** | 6 | 1 |

**What decides a fight is how many units a side has, not how many men.** A unit breaks when struck, on a roll of its Discipline, or as its morale runs down, whatever its size; an army runs once six tenths of its strength is in broken units (`ROUT_CASCADE_FRAC`). Three units run when two break; six units need four. Hardly anyone is killed: about 1% of the winner at two to one, about 23% of each side between equal spearmen. So the same 3,000 men cut into six units beat 3,000 in three units 53 to 6, and an army twice the size but no more units may do no better than even. This is on record (`issues.md` RL-split and E-seen) and nobody is on it; it needs a ruling on whether a bigger unit should hold longer.

This is a sense check, not a balance verdict: no named leaders, one set of army sizes, and only 16 fights for the two largest cases.



## Does one act change the odds of the next? (V2, run; not re-run here)


I built the realm three times for each of eight kinds of act, forced the same act to succeed, to fail, and to succeed again, let the news settle, and read the chance of six next acts for all 46 people toward the two parties (up to 990 chances an act).

- The repeat (success twice) differed by 0 every time, so the reading is clean.
- Training moved one person's chances by 5 points, so the reading can see a change.
- An agreement, a duty, an order, an appointment, a statement, a friendship and a new office moved none. Two earlier trials (argument, interview) moved 0 of 20 each.

**So today one act almost never changes the odds of the next.** It changes who is offered what and who knows what. Removing one Duke's choices for a season changed 683 of 2,058 acts by others; removing a person with no seat changed 423 of 2,048.

**Smallest honest measure.** Load one saved world. Take twenty acts people really did. Play each to a success and to a failure in two copies, with a second success as the control that must read 0. Report the share of acts that move any next chance by a point or more, and by how much, for the actor, the target and one bystander. Include one training act as the planted yes. It needs no season runs and took me well under ten minutes for eight acts. Read what is offered next beside it, since that is where the effect is.
