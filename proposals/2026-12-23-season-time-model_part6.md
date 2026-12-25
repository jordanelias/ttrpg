# The season and time, part 6: steelman critique of the replacement model

## Status: PROPOSED, NOT RATIFIED. Critique record; reference only.

**Verdict: the round, the answer step and announced gatherings hold, but "a slot is one round of a person's time"
does not keep all of Jordan's rulings, as part 4 says it does: it is a time budget under the name "slot", and in
the test it was spent more on roads than on encounters. It should go to Jordan as one side of a choice, with the
other side recommended.**

Scope: part 4, sections 3 to 5. I re-ran its own test copy of the game (100 people, one season, three starting
worlds, called seeds) with counters added, and it matched the earlier runs. The copy is one reading of the rules, and
its people choose as the game's characters do. "Round" is part 4's word, though Jordan keeps it for a fight (A-101).

## 1. The central claim, at its strongest and attacked

**The best case.** There is one thing to count. A player can say the whole rule in a sentence. Going to court, a
siege or a building costs something real. Slots and days cannot conflict, because only one is left. The game
already lets a person begin only one scene a round (`engine/season/data/fixtures.py:672`).

**The attack.** Set beside what Jordan has said:

| Jordan's words or ruling | under "slot = round" | verdict |
|---|---|---|
| slots and days "seem to be mutually exclusive" | only one count is left, so the letter is met. But the one kept is *time*: in effect five long days, renamed slots | met, by choosing the days side without saying so |
| the budget "should be taken up by important consequential encounters" | a leg of road, a building or a siege round each uses a slot with no encounter in it | contradicted |
| "5 scenes for a character to play per season" (ruled 2026-09-02, quoted at `engine/season/data/fixtures.py:658`; part 4 does not mention it) | someone two rounds from court has three left on arrival, and one after the road home | contradicted for anyone who travels or builds |
| "no" to a slot for anything done in person, "alone or with someone, however minor" | small acts ride free, which respects it. Long work done alone costs a whole slot, which does not | half met. The question also ended "with no days at all", so the "no" cannot be read as a yes to either side |
| proposing a refused scene costs no slot (Jordan's standing position) | the round passes whether or not anyone said yes | contradicted once a caller runs out of people to try |
| R3, seats get extra answering slots | a king can hear four extra callers inside one round, so for a seat holder a slot is *not* a round | R3 is kept, but the one-sentence rule is false for the people it matters to most |
| R2, five letters, first replies free | untouched | holds |

**What the runs show.** Rounds spent, out of 500 (100 people, five rounds), with letters taking time to arrive:

| | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| on a journey, or trying to start one | 222 | 233 | 188 |
| in an encounter, as caller or host | 146 | 126 | 149 |
| on long work alone | 24 | 25 | 25 |
| nothing that would use a slot | 108 | 116 | 138 |

- Roads took more of the season than encounters in all three. Most were journeys that never got going: 174, 186 and
  162 were tried, and only 33, 31 and 26 changed where anyone was. A blocked journey should not cost the round.
- 52, 59 and 57 people of 100 had no encounter all season. "Each round you do one thing that matters" describes
  what is allowed, not what happens.
- With half of approaches declined, 22 and 23 rounds (two seeds) ended with every approach failed. Each time the
  person had a journey or some work to try instead, so the loss is softer than the table suggests.

**It does not remove the list of important acts.** Part 4 says the question "does this deserve a slot"
disappears. It comes back as "is this the main thing or the small thing?". The test copy itself uses the draft
list to decide that. Any version of this design needs that short list.

## 2. The strongest rival: encounters are the budget, rounds are only the order

**The model.** A person has five important encounters a season. Rounds say what came before what. Distance makes
you late; it does not make you poorer. A person may have up to two encounters in a round, so somebody back from
two rounds of road can still use all five.

**Why it is strong.** It fits, without exceptions, the ruled five scenes, "important consequential encounters",
the "no", the free refusal, and R3 (extra slots are simply extra encounters). Part 4 rejected its ancestor because
slots and rounds were "the same limit, counted twice". That is true only while a person is held to one encounter a
round, which is a setting nothing rules (`engine/season/data/fixtures.py:659`). "Two" is my number, not a ruling.

**Tried in the same copy:** encounters rose from 101, 88 and 91 to 117, 112 and 114. The limit of five began to
matter: 15, 18 and 21 people reached it, against 6, 6 and 5.

**The attack on it.** (a) There are again two things in play, which is close to what Jordan called exclusive; it
survives only if the player is shown one budget and rounds are never "spent". (b) Building and besieging cost no
slot, so something else must limit them: one long work at a time, and a commander tied to the siege. (c) Going to
court is less of a sacrifice. (d) It empties the last round a little more (95, 87 and 97 acts against 106, 96 and
104). (e) Being visited must still occupy the host (A-63), now for half a round.

**Other rivals.** *A calendar of days* loses for part 4's reasons; "slot = round" is already its best form. *Two
rounds, no travel time* is simplest, but a call, a journey and a meeting no longer fit in one season.

**What is left.** Both can work. "Slot = round" is tidier and makes time precious. The rival fits more of what Jordan
has said and gives more encounters, so I recommend it, with moderate confidence.

## 3. The rest of the surviving model

| part | attack | what is left |
|---|---|---|
| **Letters taking rounds "did help"** late rounds | Mostly the same letters counted later. Acts in rounds three to five rose by 87, 72 and 68, but acts other than letters by only 21, 8 and *minus* 3. In the third seed, which part 4 leaves out, encounters fell (94 to 91) | **The evidence falls.** The idea is untested, because nobody in the copy answers a letter |
| **"A letter proposes; the answer binds"** | Right for oaths, plots and treaties. Wrong for letters that ask nothing: declaring war, ending one's own tie, making a record. By kind, about three in ten letters (65 of 227; 78 and 69 of 230) were of that sort, and part 4 excepts only orders | **Changes:** a letter that *asks* binds when answered; one that *announces* takes effect on arrival |
| **Will the answer come in time?** | Part 4 fears not for most pairs of places. For letters people actually wrote to or about a person, with the unused road pricing, 81 of 95, 88 of 96 and 85 of 97 could be answered within the season (at one step a round, about half) | **Holds, better than claimed**, if that pricing is used |
| **Answer step; force and summons skip it** | I found no conflict with a ruling. Its order-independence was shown in part 4 | **Holds** |
| **Office-weighted draw, and petitions that worsen** | Part 4's worry is real, and its cure works in a separate small simulation. With 12 callers, letting urgency grow took commoners from 24% heard to 52%; with 30, from none to 16% | **Holds.** The strength needs tuning: at that setting commoners already pass the lowest officers |
| **Extra answering slots** | In the crowd simulation the king used all four in the first round he heard anyone | **Holds, with a change:** cap how many may be used in a round, or waiting never builds |
| **The hook contract's added lines** | None contradicts a ruling. Sieges, long trials and bookings do not exist, so nobody has run them | **Holds on paper** |

## 4. The five new ideas

1. **Announced gatherings: hold, and are the best of the five.** Told in round one, everyone in a territory can be
   at its best-placed home by round five (62% live there already), 90 to 95% of a duchy, and 61 to 82% of the realm.
   But at one encounter a round, a one-round gathering gives each guest one conversation, so it must run longer or
   allow several. Whether anyone would *want* to come is untested.
2. **Spans that set the calendar: fall as worded.** Jordan calls spans "the legibility of aggregates", a way of
   reading what happened; part 4 itself says they are safe because they only read, and today's strife reader writes
   nothing (`engine/season/harness/strife.py:3`). Keep the effects, but let real things cause them: an army closes
   the road, a ruler's order moves court day, a grudge empties the table.
3. **Holding a round: survives in part.** Booking is already ruled (A-64), and being stood up is a good story. Under
   "slot = round", waiting costs a fifth of the season. Under the rival it costs nothing until the visit happens.
4. **Winter as distance: works against the model.** One more round per leg cuts the pairs of places within a
   season's reach from all to 37%, and those where a letter and its reply both fit from 37% to 13%. Late rounds
   would lose the arrivals they depend on. Try it on long roads only, or on armies and travellers but not letters.
5. **Rounds with names: harmless,** and it eases the clash over the word "round".

## 5. What should be put to Jordan

**1. What runs out in a season: encounters, or time?**
- *Encounters (recommended).* Five important encounters, as ruled. A journey makes you late but uses none up. A
  refused approach costs nothing. Building and sieges need their own limit.
- *Time.* Five turns, each given to a meeting, a leg of road or a stretch of work. Going to court is a sacrifice. A
  traveller has fewer than five scenes, a refused caller may lose the turn, and the five-scene ruling is replaced.

**2. Does a letter that asks for something wait for an answer?** Yes (recommended): oaths, plots and treaties at a
distance need a reply, and can be intercepted. Announcements and orders still take effect on arrival. No: politics
by post is quick, and letters matter more than meetings.

**3. May things people set in motion come due within the season?** Still worth asking, with two corrections. The
game already records the round in which *news* reaches someone (`engine/season/state/carriers.py:387`), so this
widens an exception. And part 4's warning that a "no" means cutting to two rounds rests on the test that falls in §3.

**No ruling needed:** the short list of small acts, the cap on answering slots in a round, how fast petitions worsen.

## 6. Not checked

- Letters that wait for an answer, gatherings, bookings, longer winter roads and named rounds were not played, only
  reasoned about or measured on the map. Winter's grain and riot figures and the small-act counts were not re-run.
- The rival had one run a seed, over one season. Neither model has been tried by a person playing.
