# Season time model, part 9: the model in days

## Status: RULED as the model to design around (R23); §3 and §4 are not ruled; nothing built. Reference only.

Redraft of part 2 §0 after Jordan's answers of 2026-12-24. Its base is the adjudication of Jordan's season idea
(`proposals/2026-12-24-season-idea-adjudication.md` §7.1, branch `claude/epic-allen-o75h44`, PR #773); what
differs from it is marked.

## 1. New rulings (2026-12-24)

| # | ruled | Jordan's words |
|---|---|---|
| R10 | The opening slate is a plan, not a commitment | "Plan" |
| R11 | Five is the cap on meetings and fights you start | "yes" |
| R12 | An order may be given after the season opens (asked with: travelling at a rider's pace) | "yes" |
| R13 | An order is something that goes to someone under you | "it goes to someone under you" |
| R14 | An architecture rule may be rewritten so the game counts in days | "yes" |
| R15 | Changing a standing rule of a place or office you run, such as setting a toll or making a law, takes none of your days and does not count against the five | "yes, that's what I meant by free" |
| R23 | The season in §2 is the one to design around, with its lengths in days adjustable | "Yes" |

R23's question named ninety days, the two limits of five, travel and long jobs using up days, and free orders; it did
not name the rest of §2 one by one. Full wording: part 2 §8, 45. Building waits on an adopted plan.

R14 rests on the position "I think it should be days-based with travel accounted for". It approves an amendment,
not a build.

## 2. The model

> A season is ninety days. It opens with the accounts and a council: everyone gives orders and sketches a plan.
> Then the days run, and the game stops for you only when something needs you. With nothing planned, the days
> run on.
>
> **You start at most five meetings or fights.** Those that come to you do not count against the five.
>
> **What you do in person takes days**, the road included, and takes the same day from whoever you meet. They may
> say no, which costs you no count and is remembered. Force asks nobody. Someone who holds an office may hear
> several callers in one day.
>
> **Writing takes none of your days** but takes days to arrive. You may start five written pieces a season, orders
> excepted. The first reply to you is free; a reply to that reply counts.
>
> **An order goes to someone under you.** It costs you no days and no count, may be given any day, and travels at a
> rider's pace. The person it reaches spends their own days carrying it out, and may obey, delay or refuse; how
> much you ask of them weighs in that. You learn which when word comes back.
>
> **Changing a standing rule of a place or office you run**, such as setting a toll or making a law, takes none
> of your days and does not count against the five.
>
> **Long work takes weeks**: an order to carry out, a building job, a siege, a watch. While it holds you, you may
> be visited and may meet who is there, but may start nothing elsewhere.
>
> **Whoever calls a gathering attends it.**
>
> Your plan is yours to change until a thing begins; breaking your word to someone is remembered. A change touches
> only days after the news of it arrives. A day not used is gone. Journeys, long work, open cases and letters
> carry over into the next season.

Starting values, to live in configuration and be tuned: a meeting or a fight one day; a sitting, a treaty or a
field battle three; a road leg seven; long work ten to thirty; someone who holds an office hears one more caller
a day for each step of rank above a person with none (a settlement's 2, a realm's 5); a wound reduces the five as it reduces scenes
today. A word in passing is not a meeting.

Underneath: each request is answered once; no asking the same person again until something changes (the rule the
code already has); several askers for one person on one day are ordered by the existing draw weighted by rank.

The callers-a-day rule is how R3's extra answering slots read in days. [ASSUMPTION]

**Differs from the adjudication:** no "of consequence" on the five, since R11 names none; no new limit on tries
in a day; values for days are given; a seat holder hears several callers a day; long work takes its days and
does not only hold a place.

## 3. What a trial showed, and what it did not

One season, a generated realm of 100, seeds 0 to 2, the real chooser and map; a throwaway harness outside the
repository; every request accepted.

**It does not test whether days run out.** It gave everyone eighteen fresh days five times over instead of ninety
in one, so unused days were never carried; a person on the road made no wishes and so was never counted as short
of days; a road of two or more legs cost whole eighteen-day blocks whatever the leg's length. An earlier version
of this part said days do not run out. That is withdrawn.

What it did show:

- At one day a meeting, the five meetings stopped 16 to 21 people of 100.
- The limit of five written pieces stopped 45 or 46. It was the commonest limit. (The harness counted letter
  orders in it, against R13.)
- 46 to 57 journeys were made and 15 to 29 ran into the next season; the 13 to 27 people who got on the road
  spent about three fifths of the season there.

By arithmetic, not trial: five meetings at a day each are 5 days of 90, so days can only run short through roads,
long work, sittings and callers. The lengths of long work are what make R8 ("encounters and time both run out")
true or not: they should bind those who travel, build, besiege or obey, while the five binds those who stay and
meet. That is the intent, untested.

Not tried at all: orders using officers' days; long work of 10 to 30 days; several callers in a day; courts
sitting within the season; more than one season; a chooser that weighs a journey's cost before setting out.

## 4. What is left open

- None of the 75 verbs sets a toll or makes a law today, so R15 has nothing to apply to yet.
- `rosters.yaml: management_orders` is empty, waiting for Jordan's list. R13 may now supply the test instead of a
  list: an order is what goes to someone under you.
- Every order is carried out by a named person. [ASSUMPTION] The architecture requires that every act be
  someone's choice (`04` Part D rows 1 and 52).
- A person with no seat can spend their five meetings in a week and then has nothing that takes days. Whether
  that plays badly is untested.

## 5. Architecture owed before building

`04` §C.1 and the once-a-season calendar; `04` Part D row 17 (a fourth clock); `holonic_ARCHITECTURE.md:1210`;
Part D row 51 (a refused scene, on Jordan's position); §A.3 row 15 (extra answering slots, R3). Rows 45 and 21
stand. Building in two steps, days inside today's five passes first, is recommended by the adjudication and not
ruled.
