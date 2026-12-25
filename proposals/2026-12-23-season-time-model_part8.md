# The season and time, part 8: critique of "encounters and time both run out"

## Status: PROPOSED, NOT RATIFIED. Critique record; reference only.

**Verdict: part 7's frame survives and reads "Both." correctly, but its central claim is only half true (a
traveller runs short of time only from the third turn on the road), and four of its rules must change before
Jordan sees it: long work and sieges, force, blocked roads, and what "time left" means.**

How it was tested: the earlier test copy of the season loop (100 people, one season, three starting worlds), changed
to give each person two halves a turn. It compares versions and does not forecast play. Three figures in a row are the
three worlds. Sieges, and a king with many callers, were worked out by arithmetic.

## 1. What "Both." can mean

| reading | for | against |
|---|---|---|
| **a. Two limits on each person; a meeting uses some of each (the draft)** | answers the question as put; keeps the ruled five scenes and makes a journey cost something | needs care, or one limit never matters |
| b. Two separate purses: meetings use only encounters, roads and work use only time | simplest to say | a meeting that takes no time lets all five happen in one turn, and leaves nothing for a visit to occupy (A-63) |
| c. Slots *and days* are both wanted | Jordan first framed it as slots against days | the question said "time", not days. Possible, so it needs one line of confirmation |

**Reading a is right.** Part 7 only assumes that time need not mean days, and should ask (question 4).

## 2. The central claim, tested

*Claim: people at home run out of encounters; travellers and builders run out of time.*

**By arithmetic,** for someone who takes every meeting they can (small meetings, two a turn):

| turns on the road, or on whole-turn work | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| no seat (five encounters) | 5 | 5 | 5 | 4 | 2 | 0 |
| king (five and four answering) | 9 | 8 | 6 | 4 | 2 | 0 |

- An ordinary person can spend two turns travelling and lose nothing. Time bites from the third.
- A king at home fits all nine into nine of ten halves. The first turn away costs an audience. That is a good
  result: rulers are rooted, and nobody wrote a rule saying so.
- Big encounters move the line: with two of them, time bites from the second turn away.

**By running it:**

| of 100 people | world 1 | world 2 | world 3 |
|---|---|---|---|
| never held back by either of their own limits | 52 | 56 | 55 |
| used all five encounters | 17 | 19 | 20 |
| still being refused a meeting for lack of time in the last turn | 2 | 1 | 1 |
| people who moved and still used all five | 9 of 38 | 9 of 32 | 5 of 25 |
| people with no road or work who used all five | 4 of 15 | 7 of 21 | 4 of 13 |

- **Neither limit binds about half the people.** They run out of wants first, as part 4 found.
- **The encounter limit is real.** Lifting it raised meetings from 114, 113 and 112 to 127, 128 and 144, mostly in
  the last two turns. With half of all approaches declined, though, only 10 and 6 people (two worlds) reached five.
- **Time mostly delays.** A third meeting wanted in one turn waits for the next. A journey took about two turns
  (1.9, 2.2 and 1.3), just under where time starts to cost meetings.
- **The four realm seats:** 1, 3 and 1 of them used all five of their own, and they used two to three of four
  answering ones on average. Callers were kept waiting for want of the host's time 36, 34 and 29 times, and turned
  away for want of an encounter 2, 6 and 13 times. A-63 works through time, as it should.

**Leftover halves are wasted.** 59, 48 and 67 times, someone used one half of a turn only. In 59, 48 and 65 of those they
wanted to travel or work and could not, because both need a whole turn. When long work took a half instead, that
fell to 10, 7 and 10, stretches of work rose from about 27 to about 70, and meetings hardly moved (112, 111, 111).

**The besieger is the worst case.** Two turns' march and three of siege leave no time at all. Under part 7 a host
with no time "cannot be met", so nobody could bring the commander terms, and someone building for five turns could
not be visited in their own house. At half a turn, that commander has three encounters. (Not run: the game offers only
a storm, `engine/season/rosters.yaml:1469`.)

## 3. The draft and its rivals, each at its best

| model | best case | attack | left |
|---|---|---|---|
| **Draft: two halves a turn, five encounters** | both limits can matter, for different people at different times; two callers and a trip fit in one season; three sizes to remember | a stay-at-home can finish in the middle of turn three and then has only letters, work and small talk; meetings thin out (47, 43, 37, 36, 19 people in one, turn by turn) | **survives** |
| **One thing a turn, plus a count of five** | one sentence; every turn away costs a meeting; meetings stay level (27, 28, 31, 24, 26) | five turns hold at most five meetings, so the count never refused anyone by itself in three worlds. It is "time only" under two names, and gives fewer meetings (90, 79, 85) | falls: not "Both" |
| **Days, plus a count of five** | "twelve days to court" needs no explaining; letters, armies and illness share one measure. Part 7's reason for rejecting it, more deciding to simulate, is **wrong**: days can be lengths inside the same five turns, with no extra decisions. Tried on two worlds: it ran about as fast | days not used in a turn are still lost, so a sum of ninety misleads; "why does a talk take four days?". Short talks also let people spend all five by turn three (70, 75, 46, 23, 6 in one world) | second best. Loses on being understood, not on cost |
| **All encounters the same length** | one less thing to learn | a trial and a brief audience weigh the same, and a march is as light as a talk. Meetings barely moved (122 and 113, against 114 and 113) | a matter of feel, not balance. Keep two lengths, with a short list of big ones |

**What a player would feel.** "Five encounters" is a purse: you choose when to spend it. Time is not. An unused half is
gone when the turn ends, so "time left" is the same for everybody and is just the date. Showing two purses would
confuse. Show *turn three of five*, *encounters left*, and this turn's two halves. That makes "Both" easy to say:
**the season runs out for everyone; your encounters run out for you.**

## 4. Part 7's rules against the rulings

| rule | verdict |
|---|---|
| a refused approach costs nothing | keeps Jordan's standing position. But part 4's limit of three tries a turn was dropped; without it a person can ask everyone and learn who says no. Restore it |
| "a journey already made is spent" | holds. **Missing:** a road that turns out blocked. Of 201, 184 and 186 journeys tried, 44, 36 and 26 happened. When people tried the road before meeting anyone, meetings fell from 114 and 113 to 87 and 79, and most of those journeys were blocked. A blocked journey must give the time back |
| a visit takes the host's time, and an encounter | keeps A-63 and R3. If it took only time, R3's extra slots would mean nothing |
| a host with nothing left cannot be met | **breaks for force.** Someone who spends five early could not be attacked or arrested. Force and lawful summons must ignore it, take time if any is left, and never use up the victim's encounters |
| visits booked; blocked petitions worsen | two of A-64's three parts. **Missing:** rank influences who is seen first |
| at most two answering encounters a turn | does nothing: two halves already allow only two. Whenever it applied in the test, the host was out of time too. Cut it |
| declined or stood up leaves a recorded change | keeps A-81 |
| letters free, five started, replies free; they take turns to travel; asking binds when answered | keeps R1 and R2, but states as settled two things Jordan has not answered (questions 2 and 3) |
| an unfinished matter takes time again | silent on encounters. Take both again: each sitting is a scene, and that limits stalling |
| a battle takes a whole turn, and so does a leg of road | holds, if said aloud: an army arrives one turn and fights the next, so the defender gets a turn's warning |
| five encounters | keeps the ruled five scenes (`engine/season/data/fixtures.py:658`). But today's game also removes one for each leg of road (`engine/season/decision/budget.py:54`). That must go, or travellers pay twice |

One thing it must also say: **the two halves are not morning and afternoon.** Everything in a turn happens at once, so
nobody learns how the first meeting went before the second. Making one follow the other means ten turns.

## 5. What survives, changes and falls

**Survives:** both limits; two halves; five encounters; hosts paying both; free refusals; booking; big and small.
**Changes:** long work and sieges take half; force; blocked roads; rank; three tries; how time is shown.
**Falls:** the central claim as stated; the two-answers rule; the reason given against days. **Amended model:**

> A season is five turns. You have five encounters to use in it. A seat gives a few more, only for answering callers.
> Each turn has two halves. A meeting or a fight takes half. A trial, a treaty sitting, a field battle or a turn on
> the road takes the whole turn. A stretch of building or a turn of siege takes half. Small talk and letters take none.
> Whoever you visit gives the same time and an encounter too. They may say no, which costs you nothing and is
> remembered. Nobody can say no to force, and it does not use up their encounters.
> A half you do not use is gone.

## 6. Questions that need Jordan

1. **Does a siege or a long building job fill your turn, or half of it?** *Half (recommended):* you can still receive an
   envoy or a visitor each turn, and lose the second meeting. *All of it:* a siege is a whole season given up, but
   nobody can bring you terms unless we add an exception.
2. **Does a letter that asks for something wait for an answer?** *Yes (recommended):* oaths and plots by post take turns
   and can be intercepted. *No:* politics by post is quick, and letters beat meetings.
3. **May things people set in motion come due within the season?** *Yes (recommended):* bookings, letters and sittings can
   land in a later turn. The architecture limits this now (`engine/season/loop/driver.py:293`), so it needs
   Jordan's word. *No:* most of part 7's bookings and travelling letters cannot happen.
4. **Is it right that time is counted in turns, not days?** *Turns (recommended):* few and easy to hold. *Days:* the same
   five turns, with lengths shown in days; richer in flavour, more numbers to read and to set.

## 7. Not checked
- Nobody has played it. One season a world, no balance over several; no siege, booking or sitting over several turns.
- "Moved" and "at home" are sorted by what people did, so those rows compare groups that differ in other ways too.
- Road-first choices, declining, days and equal lengths were run on two worlds only.
