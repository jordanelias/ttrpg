# The season and time, part 4: audit, stress tests and steelman critique

## Status: PROPOSED, NOT RATIFIED. Audit record; reference only.

**The critique of parts 2, 3 and 5 is complete. The replacement model (§4) and the new ideas (§3) are this
reviewer's own and have not themselves been critiqued: they are not yet proposals to Jordan (R7).**

**Verdict: the frame holds (a season as the container, five rounds inside it, no days), but part 3 should not
be adopted as written: its slots and its rounds are one limit counted twice, its free letters carry most of the
serious business around the slot, and nothing in it gives anyone a reason to act after the second round.** The
repaired model in §4 keeps all of Jordan's rulings and is simpler: **a slot is one round of a person's time.**

How this was tested. Most numbers come from running the real season loop on the built realm of 100 people, on up
to three starting worlds ("seeds"); others from small worlds set up by hand, from the map, and, for the crowd
around a king, from a separate simulation of 2,000 seasons. Where part 3 describes something the game lacks, its
rules were laid over the real loop in a test copy; nothing in the repository was changed. That copy is my reading
of the rules, so its figures compare one version with another and do not forecast a finished game. Check on the
measuring: a season with the recorder on and one with it off ended in exactly the same world (one seed). Code
paths are under `engine/season/` unless they say otherwise.

## 1. What holds

| part of the design | how it was tried | result |
|---|---|---|
| Five slots are enough for serious encounters | counted against the draft stakes test, one season, three seeds | median 0 per person, nine in ten people at 4 or fewer, most 7; 2, 2 and 0 people over five |
| An answer step fits the loop | placed after everyone has chosen and before anything is carried out, while the world is still frozen; the order people were walked through was then shuffled | the same season to the last detail, so it meets the architecture's rule that order must not matter (`architecture/meta/04_CODE_ARCHITECTURE.md:1071`). One seed |
| An inner clock never moves an outer one | read, and fights run by hand | holds: a fight of any length ends inside its round |
| Two people attacking the same person | 80 tries by hand | the victim died 15 times, never twice; the later attacker fought 9 times and was turned away 6 |
| A challenge answered later in the same season | by hand | works; if the challenged person has left, it is refused 8 times of 8; if still there, fought 8 of 8 |
| Doing the same deed twice | 27 to 35 deeds a season were done by two or more people | mostly several people moving to the same place, which is not a conflict |
| Spans do not depend on slots | acts inside strife strands sorted by the draft's classes | holds: letters and solitary acts are in them too |

Part 5's figures were re-run. **Confirmed:** the first two rounds carry about 90% of acts (89, 90 and 90% over
four seasons, three seeds); 3 to 4 acts a person, most 7; nobody died; the four seasons of the year are identical.
**Corrected:** (a) plotting with someone elsewhere was *attempted* 32 and 36 times, but took effect only 9 and 4
times; the rest were refused. (b) Refusals are 40 to 46% of acts over four seasons, higher than the 30 to 38% it
found over two. (c) Its reason for the empty rounds is only half right (failure 3).

## 2. What fails, worst first

**1. Writing goes around the slot.** With letters free up to five, 227 to 231 were sent a season, 45 or 46 of
the 100 people used all five, and more than nine in ten went out in the first round. In the two seeds broken
down by kind, seven to eight in ten were serious; in one, oaths of service (62), joining a faction (35),
treaties (30) and plots (26) led. They were written because the other person was elsewhere. The paper cap
became the true limit on politics, and such an act takes effect without the other person's say. *Fix:* **a
letter proposes; only the answer binds.** The first reply is already free (R2), so no ruling is disturbed. A
seat's orders to its own people still bind on arrival. (The test people write whenever they can, so these
volumes are an upper bound.)

**2. Slots and rounds are the same limit, counted twice.** One place a round and five rounds means at most five
encounters begun, which is what five slots says. Keeping both causes the fault part 5 noticed: a journey "uses
rounds, not slots", yet takes away the chance to do anything else. Today's game already allows one scene a round
(`data/fixtures.py:672`) and already reads one setting as both the number of rounds and the personal budget
(`loop/deliberate.py:84`). *Fix:* say it once. A slot is a round of your time.

**3. Nobody has a reason to act late.** In the third round of one season, 35 of the 81 people choosing found
that every idea they had was already done or barred, and 37 acted; by the fifth, 36 were barred and 4 acted.
Letting people look past their barred ideas did not cure it (rounds four and five still had 10 and 5 acts).
**They run out of things to want, not out of time.** Making letters take rounds to arrive did help: acts by
round went from 284, 174, 97, 93, 82 to 204, 187, 118, 135, 106, and meetings did not fall (97 to 101, and 86
to 88). *Fix:* things must *arrive* during a season: letters, news, travellers, called gatherings.

**4. Part 3 forgets three of Jordan's rulings** (all in
`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`).
- *A visit occupies the person visited* (A-63, `:78`). Part 3 hears every caller one after another in the same
  round. With 12 callers on a king, nine are heard in round one and the king has none of their own five slots left.
- *Rank influences who is seen first, visits can be booked, and a petition that cannot get through grows worse*
  (A-64, `:80`). Under part 3 no one was ever kept waiting, so that story cannot happen.
- *Every scene changes something, refusals included* (A-81, `:109`). Part 3 lets a refused approach vanish.

*Fix:* §4. Honouring A-63 strictly costs a fifth of meetings (83, 69, 75 against 102, 92, 95). Letting a
turned-away caller try someone else the same round, and letting seat holders use answering slots (R3) for extra
callers, wins nearly all of them back (97, 86, 94), with someone kept waiting 10 to 21 times a season.

**5. Half of all wanted meetings cannot happen.** Of 127 to 141 attempts a season to deal face to face, only 59 to
67 were with someone in the same place. For 144 of the 208 misses, the only place the two shared was the realm
itself. One pair of settlements in five is more than five steps apart, so at a step a round it cannot be crossed
in a season. The game's own unused road pricing does better: 72% of pairs within three rounds and every pair
within five. But only 37% are within two, so for most pairs a letter and its reply will not both fit in one
season. *Fix:* use that road pricing, and give people announced gatherings to travel to (§3).

**6. A sitting cannot be called and held in one season.** Called for this season or the next, it was first held
in the second season both ways. Part 3 says a date in rounds would fix this, but the architecture forbids a
docket formed more than once a season, as "a fourth clock" (`loop/driver.py:293`). It also forbids stamping a
round on an act or an event (`:240`), which part 3's "Record" step requires. *Fix:* an amendment (§5, question 3).

**7. An adjournment closes the matter.** The adjourned stage is written, but the matter still leaves the docket,
and no later sitting looks for it (`loop/effects_information.py:885`). A trial over several sittings is
therefore not possible today. *Fix:* the hook contract's "not finished" answer must keep the matter open.

**8. The free-act hole is real, and one of the two proposed bounds does not work.** From the second round on, a
person with company typically had 14 to 67 different small things they could do to those present, and up to 115.
"Only inside an encounter" lets almost nothing through (2 and 7 small acts a season among 100 people), which
would end gossip. Allowing both (inside an encounter, or else one a round) gave 160 and 167, most 7 by one person;
a plain one a round gave 76 to 92, most 5. *Fix:* the plain rule, one small act a round.

**9. "Until something changes" lets a refused proposal straight back in.** Every refusal must change something
(A-81), so the refusal itself lifts the bar. *Fix:* the change must be news about the matter that the asker did
not make by asking. The court already works like this (`tests/test_proceedings_residue.py:144`).

**10. Smaller gaps in the hook contract.**
- *War.* An army crossed up to six steps of the map in the round it was ordered, and one commander marched three
  times in a season. A siege exists in the code but is never offered: only "storm" is (`rosters.yaml:1462`).
- *Prisoners.* A jailed king still recruited, assigned troops and formed units; only a treaty was refused. This is
  the recorded gap `H-293` (`hole_register.yaml:4928`). Part 3's place rule alone does not close it.
- *Death within a round.* Fights are settled last, so a person killed in a round always finishes their own act
  first (5 deaths of 5). That is fair, as a round is simultaneous, but the design should say so.
- *Orders.* One order by a king became about fifty acts. The paper cap must count the order, not its results.
- *Words.* An earlier ruling keeps *round* for a fight (A-101, `DECISIONS_ANSWERED.md:137`), and the code calls
  these five passes laps. I keep "round" only to match part 3; the design needs one word for it.
- *Illness* is rolled once, before the first round, so it can never interrupt a booking. Nothing to fix.

**11. Order inside a round is not time, but two spans read it as time.** Strife strands and eras are built by
reading the log from top to bottom, and within a round that order is arbitrary. Shuffling whole acts within their
round changed what the strands or eras held in 5 of 9 tries (control, no shuffle: never). How much it changed was
not measured, and the shuffle may have put some results before their causes. So "ordered by season and round" is
not enough. *Fix:* read by cause first, then by round, and treat the rest of a round as happening at once.
Part 3's "the past is judged as it stood then" is also not yet so: a march's side is read from who holds what
today (`queries/world_q.py:10109`, its stated limit).

## 3. Steelman critique

For each: the strongest case, the strongest attack, and what is left. Remarks about other games are from memory
and **unchecked**.

### Slots, against days

**The best case for slots.** A strategy player needs to know what runs out. "Five" can be held in the head, every
choice is weighed against four others, and it matches Jordan's words: the season is taken up by "important
consequential encounters". It also costs little to simulate.

**The best case for days.** A slot says a duel and a week's negotiation are the same size. Days let a player feel
a season pass: ride six days to the capital, wait four for an audience, arrive home after the harvest. They make
"I haven't time" true in a way "I have no slots" never is. They give every subsystem one shared measure, so an
army, a letter and a pregnancy can race each other. *Crusader Kings* runs on this and its waits are half its
drama.

**The best case for a calendar of days with one thing in each.** In *Persona 5* the calendar *is* the budget: each
day has a part or two, each part holds one activity, and deadlines stand on named dates. Nobody asks whether days
and slots conflict, because there is only one count.

**The attack on days.** *Crusader Kings* can afford days because its clock runs while the player watches; this
game asks a hundred people to choose at each step. A round took roughly 8 to 25 seconds in these tests,
so ninety would be prohibitive without a different engine. And the measured shortage is of reasons, not of time:
people already leave three of five rounds nearly empty. Ninety days would be eighty-odd empty ones.

**What is left.** Days lose, but the *Persona* case changes the design. Its lesson is that a calendar and a budget
stop fighting when **the unit of the calendar is the unit of the budget**. That is a round. Jordan was right that
the two exclude each other; so do part 3's slots and rounds, for the same reason.

### Time belongs to things, slots to people

**Best case.** Letters, armies and roads take time; people take turns. Players are never charged twice, and the
world still has distance, interception and races in it.
**Attack.** A traveller is a person. So is a siege commander, a builder, a defendant. The moment a thing's time
holds a person, that person has paid, and the division is a fiction. Part 5 admits this and recommends it anyway.
**Left: falls for people, survives for things.** A letter's journey costs its writer nothing. A person's journey
costs the rounds it takes.

### Rounds as the clock

**Best case.** Rounds already exist, news already moves between them, and five is enough for call, travel, meet
and answer.
**Attack.** Today a round is an accident of the software: five passes, nine-tenths of life in the first two. Two
rounds would lose little. The rejected alternative, *no order within a season*, is what *King of Dragon Pass* or
a board game's action phase gets away with, and it is simpler.
**Left: survives on one condition.** Rounds earn their place only if things arrive in them. If letters and
journeys are not given time, cut the rounds to two instead. Keeping five empty ones is the worst choice.

### The stakes test

**Best case.** It says plainly what matters, and people rarely exceed it.
**Attack.** It guesses importance from the name of the act. `argue` can change what a person lives for and is
"free"; telling a king their heir is a traitor is "minor". It counts swearing an oath to an absent lord as an
encounter (37 to 53 serious acts a season name no other person). It needs a hand-kept list of verbs, which is the
"salience" problem coming back.
**Left: falls as the price; survives as a small sorting rule.** If a meeting takes a round, nobody has to rule on
whether it was important. What remains is which small acts may ride along (§4).

### Offer and answer

**Best case.** This is the strongest idea in part 3. It is the difference between acting *on* people and dealing
*with* them. It also feeds the story: over four seasons only 96 to 109 of some 1,400 to 1,500 acts were caused by
another person's act, and every answered offer is one more.
**Attack.** Free refusals invite probing: ask everyone, learn who says no, lose nothing. An attack, an arrest or a
summons is not an offer. And if half of offers are declined, meetings drop (97 to 82, and 86 to 71).
**Left: survives, changed.** Force and lawful summons skip the answer. A refusal is remembered on both sides. A
caller may try at most three people in a round. A decline that sends someone elsewhere is play, not waste.

### The hook contract

**Best case.** Subsystems declare, one loop books. No subsystem needs to know another exists.
**Attack.** Part 3 declares only the happy path. It does not say who may refuse, what happens if a party is dead,
held or gone when the matter comes back, or what a lapse leaves behind. The alternative, letting each subsystem
keep its own calendar, is richer for war and trials and is how large strategy games drift into six clocks nobody
can reconcile.
**Left: survives, with four lines added** (§4).

### Era, regime, strife, arc and story over that clock

**Best case.** Spans that only *read* the record can never break the game, need no upkeep, and can be made by the
same hand for all five (R4).
**Attack.** They are thin, and the clock is not why: nine acts in ten had no earlier act behind them. In one
four-season run, 103 of the 119 recorded moves of strife sat in a single strand. Placing acts more finely in time
adds dates, not meaning. **What a story is made of is "because", not "then".**
**Left: survives, with its order of needs reversed.** Causes first, rounds second. Of everything here, the answer
step does most for story.

### Winter must bite

**Best case.** A year whose seasons are alike is a turn counter. A standing ruling says nothing ships inert,
and the winter values are already written down. **Attack.** Switched on in a test (one seed), winter cut the
grain left at its end from 1,269 to 674; the only death in any run of the game's own rules came the next
spring, and winter's riots rose from 19 to 25. But the number of acts hardly moved (364 to 373) and people did
the same kinds of things. Hunger alone makes winter a tax, not a season. **Left: survives, and should go
further.** Turn the values on, and let winter touch *time*: longer roads (below).

### Ideas nobody has yet considered

1. **Announced gatherings.** A seat names a round and a place: a court day, a muster, a fair, a feast. This
   answers empty rounds and impossible meetings together. Of wanted meetings that failed for distance, one held by
   the territory could have joined 14%, by the duchy 31%, and only a realm-wide assembly the rest.
2. **Spans that set the calendar.** This is how era to story could matter to time without becoming a budget. A
   *regime* decides when and how often the court sits, so a change of regime is felt in everyone's year. An *era*
   of war closes roads or an era of plenty fills fairs. An open *strife* keeps both sides from sharing a table. An
   *arc* gives its person something to wait for. A *story* ends a season on its open question.
3. **Holding a round.** A person may keep a round clear for someone expected. If they never come, that is a slight
   both remember, which satisfies "scenes never produce stillness".
4. **Winter as distance.** In winter each leg of road takes one round more. Messages lag, armies stall, and people
   deal with whoever is near. The season would change *who you can reach*, which hunger alone does not.
5. **Rounds with names** drawn from the season's work (thaw, sowing, first fair). Unlike day numbers added as
   flavour, the game really does count these.

Ideas 1 to 5 are untested. The first is the one I would try first.

## 4. The model that survives (my proposal)

**One sentence for the player: a season is five rounds, and each round you are in one place, doing one thing that
matters.**

| in a round, a person | detail |
|---|---|
| does one main thing | a meeting, a leg of a journey, a day at court, or a stretch of long work: that is the slot |
| and one small thing | gossip, a lesson, a question, to someone in the same place |
| may write | five letters started in a season, first replies free (R1, R2). A letter proposes; the answer binds |
| may answer more callers, if seated | extra answering slots (R3), one extra caller each |

Extra answering slots: **keep the offered 1, 2, 3 and 4** as starting values. In every seed some realm seat used
all four, some territory seat both, and some settlement seat its one; duchies used two or three of three. Without
them meetings fall (97 to 88, 86 to 76) and more people are turned away (10 to 29, 21 to 33). There are only four
duchies and two settlement seats in the test realm, so those two numbers are weakly supported.

**A round, in order**
1. *Arrivals.* Letters, news and travellers due this round come in.
2. *Offer.* Everyone chooses, from what they knew when the round began.
3. *Answer.* Those approached accept or decline. Force and lawful summons skip this. If several want one person, a
   draw weighted by office decides who is seen; rank helps and never guarantees. Those turned away may try up to
   two others, or book a later round. Booked visits come first.
4. *Play.* Everything in a round happens at once; fights settle last.
5. *Record.* Who, where, which round, what caused it. Declining, being kept waiting and being stood up are
   recorded and remembered.

One caution on the weighting. With 12 callers and a modest weight, someone with no office reached the king 24% of
the time and the highest rank 95%. With 30 callers, no one without office ever did. A petition that worsens must
therefore also improve its chance of being heard, or commoners are locked out.

**The hook contract.** A subsystem declares; the loop books.

| it declares | why |
|---|---|
| who must be there, who may be, and where | the loop checks that they are alive, free and present |
| **who may refuse** | an invitation, a summons and an ambush differ |
| **whom it occupies, and for how many rounds** | a meeting, both; a siege, the commander; a letter, no one |
| whether it is finished; if not, what brings it back | a round, an arrival or a date, always set by some person's act |
| **what happens if a party is dead, held or gone when it resumes** | goes on without them, passes to a successor, or lapses |
| **what a lapse leaves behind** | never nothing (A-81) |
| what caused it | what the spans live on |

Tried against the hard cases, by reasoning except where §2 gives a run:

| case | under this contract |
|---|---|
| battle | the march takes a round a leg; it can be met, warned of or recalled; the field is fought on arrival |
| siege | occupies its commander every round until it ends; needs "besiege" to be offered at all |
| trial over several sittings | adjourning keeps the matter open; each return costs the bench a round, which limits stalling |
| long work interrupted | stops where it is, and is resumed by choice |
| duel challenge | a letter or a small act; the acceptance takes the round |
| petition by road | travels, may be intercepted, waits, worsens |
| illness | set before round one; it reduces rounds, as the budget's body penalty already does |
| death during a booking | the round is freed, and the other party learns why |
| a prisoner | met only by those who can reach them; writes only if the captor allows; gives no orders |
| a player gaming refusals | three tries a round, each remembered; the same matter needs new news |

**Against the rulings and the requirement.** R1 to R6 are kept. One container, order without conflict, no
duplication and no spam are each answered by a named rule above. Days are counted nowhere, and I agree with that.

**Architecture amendments owed when built:** the season's written sequence (the answer step); row 15 (answering
slots, already overruled by R3); row 51 (a refused scene no longer counts); and the two in question 3 below.

## 5. Questions that need Jordan

**1. Is a slot simply one round of a person's time?** If yes (recommended), travelling, besieging or building uses
up the season, so going to court is a real sacrifice, and the "does this deserve a slot" question disappears. If
no, only important encounters cost anything; travellers and builders lose nothing on paper, and the game keeps two
limits and a list of which acts count.

**2. Can a letter bind someone, or only propose?** If it only proposes (recommended), an oath, plot or treaty made
at a distance waits for a reply, which gives later rounds something to happen in and letters something to be
intercepted for. If it binds, politics by post is quick, and five letters matter more than five slots.

**3. May things people set in motion come due within a season?** The architecture lets the world move once a
season and forbids recording which round something happened in. A yes (recommended) allows a letter to arrive
in the third round, a sitting to be held in the season it was called, and the record to say when. Harvest,
hunger, healing and fading memory would still move once. A no means rounds should be cut to about two.

**Settled without a ruling:** what may repeat after a refusal (court precedent, failure 9); whether an order to
many counts once (yes, failure 10); extra slot numbers (starting values, to be tuned); minor acts (one a round);
whether winter differs (nothing ships inert, so it is switched on; its values stay provisional).

## 6. Not tested

- No whole-game balance. Most runs were one season, a few were three to five; winter was tried on one seed.
- Sieges, multi-sitting trials, interruption of long work and bookings do not exist in the game, so they were
  reasoned about, not run.
- Unlimited small acts: the run did not finish; the count of acts *available* stands in for it.
- Announced gatherings, held rounds, longer winter roads, named rounds, and pacing letters at one a round.
- How a player finds any of this. The test people choose as the game's characters do, not as a person would.
- Several figures rest on very small groups (four realm seats, four duchies, two settlement seats).
