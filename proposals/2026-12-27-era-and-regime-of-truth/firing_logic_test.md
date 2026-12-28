# Do the plan's rules for firing cards hold up against your proposal?

Main is `bec90c624`. "Plan" is `workplans/valoria_workplan_v19_part8.md` unless another file is named; numbers after a colon are line numbers.

## Verdict

**Your idea is right at its core, and the plan already carries most of it. It also exposes five holes in the plan (cases A, C, E, F and G below). All five close with small changes, without a weighted sum.**

- **Keep:** a line is crossed, a place and its officer are called on, people hear why and act.
- **Count, don't weigh.** Count how many *kinds* of trouble in a place have each lasted past their own limit. One calls a card. Three also call on the officer above. That is the simplest sum that worked on my cases.
- **Drop:** a strength for every trouble, a running total over the years, and any vector beyond a plain list.
- **One place where intensity earns its keep:** hunger. A town with no food should not wait as long as one barely short.
- **Lost:** two middling, fresh troubles call a card a season later.

No card fires this way today. Four families (weather, sickness, torn ground, the outside world) are drawn by lot (`engine/season/data/tensions.py:51`, `engine/season/loop/matter.py:807-852`). The game already lists six kinds of trouble (`engine/season/queries/world_q.py:11776`); no card reads the list.

## 1. Your proposal, piece by piece

| you asked for | plan | where |
|---|---|---|
| cards occur when a threshold is hit | **meets** | "a trouble has stood past its line in one place" :137 |
| thresholds are summed game states | **partly** | It counts towns sharing a trouble (:138) and kinds in one place (:145). Its ordinary line is one trouble's age |
| overall intensity | **does not meet** | Lines are lengths of time (:95-111). Hunger is yes or no: any shortfall reads "starving" (`world_q.py:3228`) |
| vectors | **meets, simply** | Each place has a row saying which troubles stand there (:222). That is a short list of named facts |
| harness many things | **partly** | Only at three kinds. With two, one is called and the other waits (:195-196) |
| a locus is triggered | **partly** | The place and its office-holder (:88, :197). It fails where nobody holds the office |
| orients the world accordingly | **partly** | The holder, each side and those who hear are turned to it (:45, :197-206). Nobody else is |
| produces a narrative happening | **partly** | The card and the news are certain. The gathering is not: the holder may refuse (:203) |

**Left open by your words:** whether the locus is a place, a person or a matter; how far "the world" reaches; whether "produce" means must happen or is made likely. The plan reads "made likely", because a card never acts for a character; `ED-IN-0517` records that as an assumption for you to correct.

## 2. Cases where they disagree

**All strengths and seasons in this table are made up.** "Weighted sum" is your idea at its strongest: each kind once, strength 0 to 1, added, line at 0.8. The script is `firing_logic_test.py`.

| case | plan | weighted sum | plan with small changes |
|---|---|---|---|
| A. A town nine-tenths unfed, first season | nothing | fires | fires |
| B. A town barely short, second season | fires | silent | fires |
| C. A plea, a court case and a refused due, all fresh and petty | **fires "The failing town" and calls in the superior** | silent | silent |
| D. Two middling troubles, both fresh | nothing | fires | fires next season |
| E. Hungry because an army sits there | hunger's card; the army waits | one card | one card naming both |
| F. A town whose three-trouble card is open; now it rises | **nothing** | fires | the rising joins the open card |
| G. Hungry two seasons, nobody holds the seat | a card **addressed to nobody** | fires, addressee unsaid | the next officer up |
| H. Three towns of one territory, a different trouble in each | three cards; unclear for the territory | one card | one card for the territory |

**What the world then does:**

- **A.** Plan: a starving town waits a season before anyone is asked to act.
- **C.** Plan: a duke is summoned over paperwork, since three kinds need only be *standing* (:145).
- **E.** Plan: the lord hears about bread; the card leaves out the soldiers.
- **F.** Plan: a town in arms calls nobody, because single cards are held back while the larger one stands (:147).

**In the real game**, run in three worlds for three seasons (one for four):

- Towns read as "starving" at a season's end were short by anything from 3 in 100 to everything.
- Hunger and an occupation stood in the same town in two of the three worlds.

## 3. Your proposal, tested as hard

**Totals that never come down.** The game already has one, "turmoil": battles, deaths and refusals add, only court judgments and claims to a seat subtract, and time does nothing (`engine/season/rosters.yaml:7288-7308`). **It hit its maximum, 10, in the first season of all three worlds and stood there after every season.** A card on it would tell you nothing. *Decision:* count only what stands now. *In play:* when a trouble ends, the place quietens.

**The Church's reach is close to the same fault, and the plan calls cards at five lines on it** (:112, :183). It may rise at most 5 a season, and went 28, 33, 38, then 42 or 43 in all three worlds. Its first line, 40, was passed in the third season every time. *Decision:* recount it before its cards are built. *In play:* the Church's demands answer events, not the calendar.

**Size.** A bigger place holds more trouble. The realm had 3 to 6 troubles after one season and 10 to 15 after three, so a fixed count is soon always exceeded. *Decision:* count kinds in a town or a territory only; for a duchy or the realm keep the plan's "more than half of its parts". *In play:* a realm card means something has spread.

**Unlike things added as if alike.** One total can need different cards: hunger at 0.9, or an empty seat at 0.5 with a refused due at 0.4 (made up). The total cannot say which. The list can. Weights would also mean inventing strengths for eighteen kinds; I found a ready measure only for hunger. *Decision:* count, and let the list pick the card. *In play:* the card always names what is wrong.

**The same trouble counted twice.** Three ways, and the plan has them too:

- *Up the rungs:* hungry towns make a hungry territory, and also the realm's dearth, which is half the towns hungry (`matter.py:467`). The plan has cards for hunger and dearth both (:167-168).
- *By size of place:* it has "The failing town" and "The failing province" (:185) and does not say whether one town's three troubles make both.
- *By paper:* hunger, and an unanswered plea about hunger, are two kinds.

*Decision:* one card per trouble, at the smallest place that reaches the line; dearth is hunger's name at the realm; a plea about a counted trouble adds nothing. *In play:* one famine, one summons.

**A card feeding the total that fired it.** Turmoil also rises when a gathering is refused or decides nothing, so a card it fired, once refused, would push it higher. *Decision:* a card, its gathering and its refusal never count. What people then *do* (rise, refuse dues) does. *In play:* things worsen because of people, not bookkeeping.

**Firing for ever, or once and never again.** Under a plain sum, a war that lasts fires every season. Under the plan, the card is written once (:193), so a war ignored for ten seasons is called once and then forgotten. *Decision for you:* may an ignored trouble call again, and when? The smallest answer is only when something changes: a new kind crosses, or a new person takes the office. *In play:* reminders when things move, not nagging or silence.

**Nobody to act.** *Decision:* the next officer up is called on; if there is none, the card only tells people. *In play:* an empty seat draws in a greater lord.

**News not yet heard.** Your words do not say whether the world turns at once or as word arrives. The plan says as word arrives (:205-206), with the other version behind a test (:270-275). Your ruling of 27 December, "public and carried", was about eras. *Decision for you:* does it cover cards? *In play:* distant places stay calm until the rider comes, or a whole land stirs without knowing why.

**Opposites cancelling.** The Church's reach subtracts: five gains and five losses read as a quiet season. You gave the rule that opposites do not cancel for the era. *No decision needed for cards:* each seizure stands as its own trouble once the plan's table is built.

**Misery that keeps changing shape.** Hunger, then a refused due, then sickness, each over in a season. Neither rule catches it without a memory. *Decision for you:* I would leave it out; the small form is "some trouble here every season for a year". *In play:* a place can wear down slowly.

## 4. Each part of your idea against the simplest rule

| part | simplest rule tried | same result? | verdict |
|---|---|---|---|
| summing states | count kinds past their own limits | same in A, C and E to H; D one season later; B fires only under the count | **count** |
| intensity | hunger alone may call early, when more than half go unfed | yes, for A | **one case only** |
| vectors | the list of what stands in a place | yes; it also says which card | **keep the list, add nothing** |
| orienting the world | the plan's occasions, with the card naming *everything* standing there | yes, for E | **keep, widen the card** |

**Is anything robust lost?** Once past their limits, three grave troubles and three stubborn petty ones look the same; both call the superior. Choice, and drama without the player, are kept. B still fires unless you want a floor for "barely short".

## 5. The exact sum, for the one shared trigger

**For a place:**

- **Counted:** each kind in the plan's table (:95-112) standing in that place now and past its own line there. Hunger also passes when more than half of the need goes unmet (the half is my guess).
- **Combined:** each kind counts one, however many instances. No subtraction, no carrying over.
- **Where:** a town; else its territory, whose towns are counted together (never more than three). Duchy and realm keep "more than half of the parts, and at least two".
- **Lines:** 1 at a town calls the card. 3 there adds the superior. 3 across a territory's towns calls one card there in place of theirs.
- **Coming down:** a kind leaves when its trouble ends. Where a reading hovers, use a lower closing line, as dearth does: opens at half the towns, closes under a quarter (`engine/season/data/fixtures.py:597-599`).
- **Once counted:** a kind already on an open card cannot call another.
- **Never counted:** letters, askings, gossip, the card or its gathering. A plea left unanswered past its limit does count: that is neglect, not the letter.

**Could the same shape open scenes (`ED-IN-0600`)? The shape, yes; the same total, no.** Shared: gather what bears on one matter, count each kind once, open at 1, never reuse what opened it. Three things must differ:

1. **States stand; acts happen once.** Words are used up when the scene opens. Standing troubles are not.
2. **A card belongs to a place and an office. A scene needs particular people who can meet.** So words count only between the same people on one matter. Otherwise ten people passing on one rumour open a scene.
3. **Words must not feed the place's count,** or writing letters would call cards. The plan already bars this (:192).

On five made-up exchanges, weights gave nothing extra: "a notable act, or a request refused and pressed again" opened the same scenes. Not a test in play.

## 6. What survives unchanged

- The one table of troubles, never stored (:84), and most of its lines (:85-86).
- "More than half of its parts, and at least two" (:138-139).
- Seven of the plan's eight rules (:192-206), among them: called by the trouble and not by paper; written once; the trouble is what is heard; refusal is remembered; news travels. Of the third, one gathering at a time stays, but new troubles join it instead of waiting.
- A card carries no acts, date, outcome or name (:160-161).

**Not tested in play:** the cards are not built. The runs only read what the game holds today.
