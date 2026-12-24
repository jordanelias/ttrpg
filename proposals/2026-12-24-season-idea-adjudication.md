# Jordan's season idea, adjudicated (2026-12-24)

## Status: PROPOSED, except the section "Jordan's answers", which records what Jordan ruled. Merging ratifies nothing else in this file.

Jordan asked for this adjudication of their season idea (2026-12-24); Fable wrote it. It is one reading to decide from, not a ruling and not a plan.

Correction added by the coordinating session: where it says no obedience to a lord was found outside battle (§7.3 item 7, §9), that is wrong. `comply` and `evade / defy` are rows in `engine/season/verb_table.yaml` and one is chosen per writ (`decision/choose.py::settle_answers`); suspicion builds and falls with them (`queries/person_q.py::suspicions`). What is missing is regard toward the issuer (ED-FA-0059).

Read-only review. Nothing was built, run or committed. Figures about today's game are quoted from the draft time
model on branch `claude/quirky-davinci-5ti0g2` (parts 2, 5 and 8) and were not re-run. A season is taken as 90
days throughout; that number is my assumption, not a ruling.

## Jordan's answers (2026-12-24)

Jordan, verbatim, answering five questions in the order asked: "Plan, yes, yes, it goes to someone under you, yes"

| asked | answered |
|---|---|
| Is your opening slate a plan or a commitment? (recommended: a plan) | Plan |
| Keep a cap of five on meetings and fights you start? | yes |
| Can you give an order after the season opens? (recommended: yes, travelling at a rider's pace) | yes |
| What makes something an order rather than paperwork? (recommended: it goes to someone under you, or changes your own seat) | "it goes to someone under you" |
| Counting in days needs an architecture rule rewritten. Approve that? | yes |

The fourth answer named only the first half of the recommendation. A follow-up was asked in unclear words ("changing your own seat"), Jordan said "yes, changing your own seat is free", and then said the wording was confusing, not intuitive, and therefore a premise issue. In plain words the point is: **changing a standing rule of a place or office you run, such as setting a toll or making a law, takes none of your days and does not count against the five.** Shown that plain wording, Jordan confirmed: "yes, that's what I meant by free". None of the 75 actions in the game today does that (`issue` writes an order to people under you), so nothing now rests on it. "Seat" meant an office; the phrase "changing your own seat" is not to be used as a term in the model, the code or anything a player reads, here or in the proposed text below. The second answer adds a cap on meetings and fights beside the one on paperwork; it replaces the earlier "I think" position that the count was for administration only.

### Later the same day

Jordan, verbatim, answering four numbered questions: "1 sure / 2 not yet. leave to coordinating session / 3 Yes, yes and yes / 4 Yes"

| asked | answered |
|---|---|
| 1. May the draft next plan be published for you to read? Publishing approves nothing. | sure |
| 2. After reading it, do we build from it? | not yet; left to the coordinating session |
| 3. Pardon, surrender, inheriting a title? | yes to all three (`ED-FA-0080`) |
| 4. Is the time session's season the one to design around: ninety days, five meetings or fights and five written pieces, travel and long jobs using up days, free orders to people under you? (recommended: yes, day lengths adjustable) | yes |

[ASSUMPTION: "leave to coordinating session" means the plan is not adopted and the coordinating session decides when it is.]

Also the same day, in the same answer: asked whether the part that reads era, regime, strife, arc and story should be built in the next plan's first stage instead of near the end (recommended: yes, once its design is done), Jordan said "yes".

## 0. Verdict

**The idea is sound in its three kinds of act and unsound in one step: the reconciliation phase.**

1. **The three kinds of act hold, once each is tied to what it uses up.** Things you do in person use up *your
   days*. Writing that asks someone for something uses up *a count* (the ruled five). Orders use up *other
   people's days*: the people who carry them out. That third line is the one Jordan's words leave unstated, and
   without it orders are free, unlimited and the best move every season.
2. **A single reconciliation phase before the season runs cannot work.** It needs the game to compare everyone's
   plans at once, which either tells the player things their character could not know (the duke is "unavailable"
   on day 10 because he is marching on you), or goes round in circles (A moves for B, B moves for C, C moves for
   A). And a slate fixed at the start cannot answer news that arrives on day 25, which Jordan ruled may happen
   (R9). The fix keeps what Jordan wants from it: **the slate is a plan, not a commitment; each request is answered
   once by the person asked (yes, no, or another day); and a change only ever affects days that come after the
   news of it arrives.** The player still confirms, denies or changes, but when something actually reaches them,
   not in one sitting at the start.
3. **Jordan's two questions have one answer, not two.** "A blend of Crusader Kings and Romance of the Three
   Kingdoms" and "continuous running cut into seasons for accounting" describe the same design from two ends.
   Time runs continuously in days. The season is where the accounts fall (harvest, upkeep, wear), where orders
   are given in bulk and where the slate is drafted. From *Romance of the Three Kingdoms VIII Remake* comes the
   council at the opening of each season; from *Crusader Kings III* comes the running calendar, hosted events
   with invitations, and assignments that work themselves out over time. What must not be copied: RTK's absence
   of any calendar inside the season, and CK's instant letters and scenes that take no time.
4. **Recommended:** days as the one clock; an opening session each season for orders and the slate; the game
   stops for a person only when something needs them; orders always carried out by a named person; the count of
   five kept for consequential meetings and fights *you start*. Build it in two steps, cheapest first (§7).
5. **The strongest case against** is that half the people in the game today run out of things to want, not out
   of time, so a day calendar for a hundred or more people is machinery mostly felt by one player, with a
   length in days to set for some seventy-five verbs and no instrument left to balance them. It is answered only
   in part (§7.4).

Six decisions are Jordan's (§8). Everything else below can be settled without them.

---

## 1. The idea as exact rules, and where the words leave a real gap

### 1.1 The rules, as written

| # | rule, restated | Jordan's words |
|---|---|---|
| J1 | Some acts are **paperwork**. A person may only produce so much of it in a season. | "a cap on the amount of paperwork that can be produced to prevent spamming" |
| J2 | Some acts **call a subsystem** (a fight, a contest, a court sitting, an investigation, a journey). Each costs days. | "verbs that call forward interactions/events that are processed by subsystems cost days of time" |
| J3 | Some acts are **administration or orders**. They are queued and taken up when the season opens, cost no days and no count, and are carried out during the season. | "queued for processing at season start"; "without eating up any time/slots" |
| J4 | How an order is carried out: by fiat where that is reasonable, otherwise it spreads with some chance of delay or failure. | "executed/performed throughout the season in probabilistic propagation if fiat isn't reasonable" |
| J5 | Each season everyone drafts a **slate**: what they mean to do, placed on a calendar. | "a starting slate ... that occur along a calendar based schedule" |
| J6 | All slates are handed in together. | "you submit alongside all other characters" |
| J7 | A **reconciliation** step makes the calendars fit. The player may confirm, deny or change their own. | "a reconciliation phase to make the calendar work for everyone" |
| J8 | Days include travel. | "days-based with travel accounted for" (earlier the same day) |

Already ruled and binding on all of it: writing takes no scene slot (R1); five written pieces started a season,
first reply free (R2); seat holders get extra slots for answering callers (R3); encounters and time both run out
(R8, "Both."); something set in motion may arrive later in the same season (R9). Ruled today: peace may be
offered by letter or envoy; regard for a lord affects obedience and disobeying has consequences. Ruled long
before: what happens after one scene must be able to affect the next scene in the same season (R-03, in
`engine/season/loop/driver.py`'s `season` docstring).

### 1.2 Real ambiguities

**A. "Administration" sits on both sides of the line.** J1 caps paperwork. Earlier the same day Jordan said the
count is "for administrative verbs that are not orders like petitioning". J3 then says "administration or orders"
are free. So is administering capped or free? Three readings:

| reading | capped | free | what follows |
|---|---|---|---|
| by form | everything written, orders included (R2 as ruled) | nothing | a king gets five written acts a season, like a peasant; rule by decree is impossible |
| by direction | writing that **asks** (a petition, a case, a letter to someone who owes you nothing) | writing that **commands** someone under your seat, and settings of your own seat | matches both of Jordan's sentences; needs one new fact per verb |
| by subject | personal letters | anything about a faction or settlement | "is this letter about my faction?" has no clean answer; a plot is both |

The second is the only one that fits both sentences, so the rest of this paper uses it. **It needs a line in the
verb table: today no column says which verbs are orders, and the list of orders that cost nothing
(`engine/season/rosters.yaml`, `management_orders`) is empty.**

**B. "Queued for processing at season start" has two meanings.** (i) You give orders when the season opens and
they are carried out during *that* season. (ii) You may write an order any day, but nothing happens to it until
the *next* season opens. Jordan's following sentence ("executed/performed throughout the season") points to (i).
Neither says whether an order may be given on day 25. Test S4 shows it must be allowed.

**C. Who performs an order.** "Probabilistic propagation" could mean a named officer receives it, decides whether
to obey and spends their own days on it; or it could mean the engine rolls for the result with nobody named.
These are different games (§3, S1) and the ratified architecture allows only the first without amendment: every
act comes from a person's own choice, with one named exception (`04_CODE_ARCHITECTURE.md` Part D rows 1 and 52).

**D. Whether the slate binds.** "Preliminary" suggests it can change; "submit" and "reconciliation ... in order
for the game to process correctly" suggest that after reconciliation it is fixed. Tests S3, S4 and S8 turn on
this.

**E. Whose days.** J2 says a subsystem verb costs days. It does not say whether the person you visit also loses
those days. An earlier ruling says they do (a visit occupies the person visited; cited as A-63 in the draft,
which I did not open at source).

**F. What became of the five encounters.** R8 ruled that encounters and time both run out. Jordan's later
position moves the count to paperwork and says nothing about meetings and fights. The draft itself lists this as
open (part 2 §4 item 4).

---

## 2. What the game does today (so the tests have something to stand on)

Read from `engine/season/loop/driver.py` and the draft's own measurements.

- A season runs like this: dates fall due once; the world's wear, harvest and upkeep happen once; then **five
  passes**. In each pass every person chooses at the same moment from what they knew when the pass began, the
  choices are resolved in a fixed order, fights are fought, and news of it reaches people before the next pass.
- So the game **already** has "everyone submits together, then the engine settles it", five times a season. What
  it does not have is any step where the other person agrees to be met, any length for anything, or any day.
- A person has five scenes a season, fewer if wounded, and loses one for each leg of road
  (`engine/season/decision/budget.py`). Travel itself is instant. Letters and orders do not travel. A court
  called this season first sits next season.
- Where several people want the same person in the same pass, a keyed draw weighted by rank decides who is seen
  first (`04` Part D row 36). That rule exists and works.
- Measured in the draft (100 people): 86 to 92% of everything people do happens in the first two of five passes;
  the median person does three or four things a season; about half are never held back by any limit of their
  own. People run out of wants, not of budget. **Nothing gives anyone a reason to act later in a season.** That
  is the one fault a day calendar is best placed to fix, because waiting for a letter, a road or a court date
  is exactly a reason to act later.

---

## 3. Stress tests

Each test first runs Jordan's idea **as literally written** (J1 to J8, slate fixed after one reconciliation,
orders taken up at the opening), then says what breaks and what smallest change holds. Day numbers are
illustrations.

### S1. A ruler with many orders

*Setup.* A king with four officers at court and twenty-three territory holders. At the opening he gives thirty
orders: raise a levy in the north, repair two bridges, change a toll, appoint a reeve, and so on.

1. Literal: all thirty cost him nothing, and each is "performed throughout the season" with some chance.
2. Try to break it: he gives three hundred. Nothing in J1 to J8 stops him. If each order gets its own roll, more
   orders means more results, so the best play is always to order everything. **Breaks.** Orders become a
   checklist with no decision in it.
3. Try the fix "cap orders by count": then a king and a village headman rule equally little, and Jordan has said
   the count is not for orders.
4. The fix that holds: **an order is carried out by a named person, and uses that person's days.** The king has
   twenty-seven people. A levy takes its officer twenty days; a bridge takes another all season. The thirty-first
   order waits or is not done. Nothing new is invented: the ratified architecture already says a seat's capacity
   is the people under it, each with their own budget (`04` §A.3 row 15).
5. Two kinds of order then separate cleanly. A **setting** (a toll rate, a law, who holds an office) is a state,
   not a task: setting it twice is the same as once, the last one stands, so it cannot be spammed. A
   **commission** ("raise the levy", "hold this bridge") is a task and takes someone's days.
6. Contradictory orders to one officer: the later one replaces the earlier, and days already spent are wasted.
7. An officer who thinks little of the king receives the order on day 12 and must decide: obey, drag his feet, or
   refuse. That is today's ruling (regard affects obedience; disobeying has consequences). The king learns of it
   only when word comes back, or at the accounts.
8. Try to break the fix: the king floods a disloyal vassal with orders to keep him too busy to plot. This works
   only as far as the vassal obeys. **It needs one thing the ruling implies but does not say: the weight of what
   a lord asks must count in whether he is obeyed.** With that, overloading a vassal is a real and costly move,
   which is good. Without it, it is a free lock on any subordinate.
9. What the king's own time is spent on: callers. Each person he receives takes a day of his.

*Result.* J3 holds only with "orders use other people's days". J4's "probabilistic propagation" is then nothing
more than the officer's own choice and the officer's own rolls, which the game already knows how to do.

### S2. Someone on the road

*Setup.* The player plans: ride to a city fourteen days away (days 1 to 14), meet the duke there on day 15, ride
home.

1. The road is slow and they arrive on day 18. The duke kept day 15 free and they were not there. Under a fixed
   slate nobody can respond. **Breaks**, mildly: the plan must be able to slip.
2. On day 5 a summons to court on day 20 is delivered to the player's house. The player is on the road until day
   30. Literal: the reconciliation happened before the season, so the summons has nowhere to go. Under a running
   calendar: it waits at the house. The court sits without them.
3. That is good drama and also a trap if the player could not see it coming. So two things must be true: **a
   demand binds from the day it reaches you, not the day it was sent**, and the calendar must show the player
   plainly "you cannot be reached from day 1 to day 30".
4. Can the traveller still manage their lands? Under J3 they did so at the opening, before leaving. New orders
   written on the road leave from where they are and take longer to arrive. Nothing breaks.
5. Can they be met? Only by someone who goes to the road. Today nobody is ever on a road, because arrival is
   instant (`engine/season/loop/effects_migration.py`).
6. They reach the city and the duke left on day 16. The days on the road are spent. This is a real cost and the
   right one: it is why you write ahead, and writing ahead is one of your five.

*Result.* J2 and J8 hold. They need three things the game lacks: journeys that take days, a person's place on
each day, and letters that wait where they were sent.

### S3. Three people want the same person, and two orders contradict

*Setup.* An earl, a merchant and the player each want the duke on day 10. The duke meant to hunt that day.

1. Literal J7: the engine makes the calendars fit. By what rule? Jordan's words give none. The game has one
   already: a draw weighted by rank. Say it gives earl, player, merchant.
2. But the duke has a say. He takes the earl on day 10, offers the player day 11, refuses the merchant, and loses
   his hunt. Each of the three gets **one** answer.
3. The player planned to leave on day 11. Now the player is asked: take day 11 and leave a day late, or decline.
   **This is Jordan's "confirm, deny or change", and here it works**, because the question is about something
   the player's character has actually been told.
4. Leaving late moves the player's day-25 meeting in another city to day 26. That person must be told, by a
   letter that takes five days. It arrives on day 16. They answer once. Every change lands *later* than the
   thing that caused it, so the chain always runs out.
5. Now run the same thing as **one phase before the season**, with every plan on the table at once. The player
   moves; the far city's host moves; their change bumps someone who had the duke on day 12; the duke's calendar
   reopens; the earl, player and merchant are settled again; the player moves again. **It can circle forever**,
   and to stop it the engine must pick an arbitrary winner the player never sees chosen.
6. Worse, in that phase the player learns the duke is "not free" from day 12 to day 30. Their character has no
   way to know that. If the reason is that the duke is marching on them, the scheduler has just given away the
   war.

*The contradiction.* The king orders a baron to bring his men to the muster by day 30. The baron's own duke
orders him to stay and hold the castle. Under literal J7 the engine would have to make this "work". It must
not. **A contradiction between two lords is not a scheduling fault; it is the game.** The baron chooses, by
regard and by what each lord can do to him, and the one he fails finds out later.

*Result.* J7 as one phase **falls**. What survives is its purpose: nobody is in two places, nobody is met twice
on one day, and the player decides their own calendar. Three rules deliver that: one answer per request; ties by
the existing weighted draw; changes move forward in time only.

### S4. News arrives mid-season; the orders were given at the start

*Setup.* At the opening the player orders their levy north to help an ally: twenty days to gather, fifteen to
march. On day 25 word arrives, ten days old, that the ally has made peace with the enemy.

1. Literal J3: orders are taken up at the opening. No new order is possible until the next season. The army
   marches north for nothing and the player watches for sixty-five days. **Breaks**: the player has lost control
   for no reason their character would accept. A lord can always send a rider.
2. Allow new orders at any time, taking effect at once: the army stops on day 25 from two hundred miles away.
   That is telepathy, and it also undoes the point of distance.
3. Allow new orders at any time, **carried at the speed of a rider**: the recall leaves on day 25 and reaches the
   camp on day 31. The army left on day 20. The rider chases it. Whether they are caught before the border is
   now a real question with a real answer.
4. The same holds for everyone else. The ally's enemy also acts on stale news.
5. Does this bring back spam? No. A setting only matters at the accounts, so changing it ten times does nothing.
   A commission that is countermanded wastes the days already spent on it. The cost is built in.

*Result.* J3 holds for the bulk of orders (the opening session) and **must not** be the only moment orders can
be given. This also follows from R9: an order is a letter, and letters arrive in-season.

### S5. An accusation and a court

*Setup.* On day 2 a rival lays a case against the player.

1. Laying the case is paperwork that asks: one of the rival's five. It reaches the bench on day 5.
2. The holder of the bench decides whether to hear it. If so they call a sitting for day 30 and summon the
   accused, the accuser and two witnesses. Calling it is an order. It costs the bench holder nothing to send,
   **and three days of their own to preside**, which is what limits it.
3. The summons reaches the player on day 8. The game stops. The player had a journey planned for days 20 to 40.
   Confirm: attend, and give up the journey. Deny: stay away and be judged absent. Change: ask for a later day,
   which is one of the player's five, and the bench's first reply is free. This is J7 working exactly as Jordan
   pictured it, **in the middle of the season**.
4. The sitting takes three days from everyone present. If it is adjourned, a new day is set. Today an adjourned
   matter simply closes and a sitting cannot fall in the season it was called (draft part 4, failures 6 and 7),
   so both would have to be built.
5. Try to break it: the rival lays five cases to eat the player's season. Each costs the rival one of five, the
   bench decides whether to hear each, and the rival must attend every sitting too. Bounded.
6. Try again: a bench holder who hates the player calls a sitting every week. Calling is free, but presiding
   costs the bench holder three days each time, and those summoned who think the summons abusive can refuse and
   take the consequence. Bounded by the caller's own days. **This is the general rule for any order that
   gathers people: the one who calls must attend.**
7. A witness on the road never gets the summons (S2). The court sits without them or adjourns. No rule needed.
8. A case laid on day 80 gets a sitting next season. The calendar carries across the boundary. It must.

*Result.* All three kinds of act appear in one story and each is limited by the right thing. This is the best
evidence the three-way split is right.

### S6. A siege

*Setup.* An army gathers (days 1 to 20), marches (to day 30) and sits down before the player's castle.

1. The player's slate from day 30 on is void. A fixed slate has no answer. **Breaks.** A running calendar stops
   the game on the day scouts report the army, a few days before it arrives.
2. J2 says duration-based verbs cost days. If commanding a siege costs the commander every day it runs, the
   commander has no days left, so nobody can bring them terms, and Jordan has just ruled that peace may be
   offered by envoy. **Breaks.** (The draft found the same fault in its own model, part 8 §2.)
3. So a long undertaking must be told apart from a short one. A journey or a court sitting takes your days: you
   can do nothing else. A siege, a building job or a watch takes your **place**: you must stay there, one such
   undertaking at a time, but you can still receive a visitor or an envoy on a given day.
4. The garrison writes to its lord for relief. The letter must get through the lines. If it does, it takes six
   days; the lord gathers men for twenty; they march for ten. Relief arrives around day 70. Can the castle eat
   until then? That is answered by the stores, which the game already counts once a season.
5. The siege crosses the season's end. The accounts fall with the siege still on: the harvest is in or it is
   not. This is where "the season is for accounting" earns its keep, and it works only if a siege is not ended
   or reset by the boundary.
6. A traveller bound for the castle arrives to find it shut in. Their days on the road are spent.

*Result.* J2 needs one distinction it does not make: acts that take your days, and undertakings that hold your
place.

### S7. A chain of letters

*Setup.* A writes to B, six days away, proposing a pact.

1. Day 0: A writes (one of A's five). Day 6: it arrives. B's reply is free; it arrives on day 12. A's answer to
   that reply counts (two of five); day 18. B's next counts as B's first.
2. A season holds at most seven exchanges at that distance, and the count stops it at about five. Both limits
   bite; neither is idle. Two people in one town could trade five letters in five days, and then the count alone
   stops them.
3. Literal J3 would queue all paperwork at the opening. Then no reply to a reply could ever happen inside a
   season and correspondence dies. So **paperwork must be writable on any day**; only its count is capped.
4. Letters cross. A withdraws the offer on day 10; B accepted on day 8; each learns of the other's letter on day
   14 and 16. Which stands? A rule is needed and a plain one serves: an offer stands until its withdrawal
   arrives; an acceptance sent before then binds.
5. Peace is offered by letter on day 35 and arrives on day 44. The battle is fought on day 40. Nothing is wrong.
   It is the kind of thing the game should produce on its own.
6. The count in practice: measured today, people send 48 to 54 purely written acts a season between a hundred of
   them, and almost nobody exceeds five. **The paperwork cap is a limit on the player far more than on anyone
   else.** That is acceptable; it is the player who would spam.
7. Getting round the cap by having ten officers each write five petitions: each goes out under the officer's
   name and standing, not the lord's, and needs the officer's obedience. It is capacity bought with people, the
   same as S1.

*Result.* J1 holds. It must not be tied to the opening of the season.

### S8. Reconciliation that cycles or cascades

Covered in S3 steps 4 to 6. The general finding:

- **Cycles** arise only when changes can travel backward or sideways in time: when a change on day 30 can reopen
  something already settled on day 10, or when everyone's plans are settled at one instant. If every change is
  news, and news takes at least some time to arrive, a change can only disturb what comes after it. There is
  nothing to circle through.
- **Cascades** still happen and should. The duke falls ill on day 9 and twelve appointments are void. Twelve
  people each learn it when the news reaches them and each decides again, once. Some of their changes disturb
  others. It runs out because each person has only a few things left in the season.
- For people in the same place on the same day, where news is immediate, the existing fixed order and weighted
  draw settle it in one pass with no second round. A refused request may not be put again until something has
  changed; the game already has that rule (`driver.py`, the `_refused` record).
- **The player's patience is the real limit.** Each cascade that touches the player stops the game. Measured
  today, a person at the top of a realm is approached two to four times a season on average and up to eleven;
  everyone else, about never. So a king is stopped often and a wanderer seldom. A king needs a way to say "my
  steward hears petitioners", which is an order like any other.

### S9. Hundreds of computer characters

1. Each drafts a slate. Today each chooses up to five times a season, and most stop after two. A slate of three
   or four dated intentions is no more work to produce.
2. Each decides again only when something of theirs falls through, a demand arrives, or they are free with
   nothing planned. For most people that is a handful of times a season, close to today.
3. Nobody needs a solver that fits three hundred calendars together, because of the forward-only rule.
4. Everyone drafting at once from what they knew is what the engine already does in each pass. Same-day ties use
   the same keyed draw. Replays stay exact so long as the day enters the key of every draw.
5. Will everyone still crowd into the first ten days? Less than now, because roads, letters, court dates and
   queues at busy people all push things later. The draft tried letters that take time and the spread improved.
   **Not measured for days.**
6. The real risk is judgment, not speed. To use a calendar well a character must weigh "twelve days on the road
   for one meeting" against staying put. Today a scene simply costs one or two. If that weighing is poor, the
   world fills with people riding about to no purpose or never leaving home. **Unmeasured, and the largest
   unknown in the proposal.**
7. Speed: the draft reports that days as lengths inside the existing five passes ran about as fast as today, on
   two worlds. Stepping day by day has not been tried.

### S10. What the player sees, and what they can still change

Once the season runs, the player should see one calendar holding:

- their own plans, marked as *firm* (the other person agreed), *asked* (no answer yet) or *mine alone*;
- what binds them: a summons, a lord's order with its date, a sitting they must attend;
- public dates they know of: a court term, a muster, a feast;
- what they have sent: each letter and order, with the last thing they *know* about it ("sent day 3; no word").
  Never the truth, only what has reached them;
- stretches when they cannot be reached.

They can change anything of their own that has not begun. If someone was promised, that person is let down and
remembers it. They cannot call back a letter or an order except by sending another. They cannot undo a meeting
that has started. They cannot get back days already spent on a road.

The game stops for them when: something of theirs is about to begin; something arrives that asks for an answer;
a plan of theirs can no longer happen; force is used on them; they are free with nothing planned; the season
ends. **Not** when anyone else's plans change.

### S11. Spam and best-play traps

| trap | does the idea, as written, stop it? | what does |
|---|---|---|
| order everything, every season | no | orders use the days of named people (S1) |
| re-tune a setting every day | no need | settings only count at the accounts; the last one stands |
| lay case after case against a rival | yes | the five; the bench's own choice; the accuser must attend |
| call sittings to pin people down | no | the caller must attend; the summoned may refuse at a cost |
| bury a subordinate in orders | no | the weight of what is asked counts in obedience (to be written) |
| ask everyone, learn who refuses, lose nothing | no | a refusal is remembered; no asking again until something changes; a small limit on tries in a day (the draft settled on three) |
| never travel, hold a cheap meeting every day at a busy court | **no** | days cannot price a short talk honestly. Either a count on meetings you start, or every meeting made long. Decision 3 |
| ten officers write your petitions | partly | each goes under the officer's name and needs obedience |
| do something on day 90 so nobody can answer before the accounts | yes, if the calendar carries over | a reply simply arrives next season; nothing resets |
| save unused days for later | yes | a day not used is gone |
| be approached, not approach, to dodge your own limit | yes | you cannot make others come; inviting them is one of your five |

### 3.12 What survives, what changes, what falls

| part of the idea | verdict |
|---|---|
| J1 a count on paperwork | **survives**, read as "writing that asks". Writable on any day |
| J2 subsystem verbs cost days | **survives**, with one distinction added: some acts take your days, long undertakings hold your place |
| J3 orders are free of your time and count | **survives**, because they cost other people's days |
| J3 "taken up at season start" | **changes**: the opening is where most are given; any day is allowed; all travel at a rider's pace |
| J4 fiat, or else spreading by chance | **changes**: fiat for settings of your own seat; a named person for everything else. No roll with nobody behind it |
| J5 a slate on a calendar | **survives** as a plan |
| J6 everyone submits together | **survives**; the game does this already |
| J7 one reconciliation phase | **falls**. Replaced by: one answer per request, ties by the existing weighted draw, changes forward only, the player asked when something reaches them |
| J8 days with travel | **survives**; it is what gives anyone a reason to act later in a season |

---

## 4. What play feels like

**Over a season.** You open with a council: read what came in, set what you want changed, hand out the tasks,
and sketch your own ninety days. Then the days run and the game leaves you alone until something needs you.
Three to five things you chose, two to four that came to you, one plan that fell through. The feeling to aim
for is *I planned a season and the world pushed back*. The two ways to miss it: so many stops that the plan
never mattered, or so few that you watch a calendar play itself. Which one happens depends on numbers nobody
has yet: how long things take and how often people call.

A quiet season can pass in a minute. That is a real gain over five fixed turns, where you are asked five times
whether you have anything to do. Over a long game it matters more than anything else in this section.

**Over a year.** Seasons start to differ by themselves if winter roads are slower, because one number (days per
leg) changes what fits. Campaigns go in summer because a muster and a march fit. Courts settle into terms.
Winter becomes the season of letters. None of this needs a rule saying so.

The risk across a year is the opening council turning into a chore. It will, unless **orders and settings stand
until changed**. Then the council is about what is different this season, not a list to tick again.

**Over decades.** How you spend time changes with rank, and no rule has to say so:

- A nobody spends *days*. Everything is in person; distance is the enemy.
- A lord spends *people*. The council matters more than the road. Their own days go to callers.
- A king is rooted. Each day away is an audience not given, so travel is a sacrifice, and the king acts through
  envoys and letters and learns everything late. The larger the realm, the older the news and the freer the
  far vassals. That is a natural limit on how big a realm can be held, and nobody wrote it.
- Age and wounds already cut a person's budget. In days, the old king simply fits less into a season.

Stories the calendar makes with no player in them: the recall that arrives a day late; the peace signed after
the battle; the man judged in his absence; the vassal who says the order never came; the letter that was read
on the way. Every one of them is a delay between what is true and what someone knows. Today the game has almost
no such delay inside a season.

The risks over decades: the council grows with the realm until delegation is the only way through it (give a
person the governing of a place, and let them decide); and at thirty to sixty minutes a season, forty years is
eighty to a hundred and sixty hours. **That estimate is mine and unmeasured.** It is why the count on meetings
(decision 3) matters: it is the one lever on how long a season takes to play.

---

## 5. Precedents, by how they actually work

Marked **[checked]** where I read a source this session, **[memory]** where I did not.

### Romance of the Three Kingdoms VIII Remake (2024) [checked: official web manual, "Annual Overview"]

*How it works.* A season is three months. Each season opens with a parliament (January, April, July, October)
in which the *force* acts: strategy is set and officers are given missions. Then come three monthly turns in
which *your one officer* spends action points on personal actions in a city; resting moves to the next month.
A decision to march, made in parliament, goes straight to a war council and the battle, then back to
parliament. A common officer is handed a mission with a quota and is commended or reprimanded on the result
(from the repository's own research, `research/game_precedent_suite/tutorials/T13_koei.md`, which cites the
same manual).

*What transfers.* The split Jordan has drawn: the realm's business at the season's opening, your own time in
the months after. And the view from below: you are also somebody's officer, and your days are claimed by what
your lord hands you.

*Where it fails.* It has no calendar inside the season. Wars are fought at the parliament, not on day 40. Orders
do not travel. Nobody books your time and you never find someone away. So it never meets a clash of calendars,
news arriving late, or an order overtaken by events, which are the exact problems Jordan's idea has to solve.
Taken whole, it would undo R9.

### Romance of the Three Kingdoms XIII (2016) [partly checked: reviews and a manual excerpt; the rest memory]

*How it works.* A running clock in days. Tasks take differing numbers of days. A ruler or viceroy holds a
council; officers propose assignments; the organiser chooses; named officers then carry them out over time.
You play one officer, travel between cities, and visit people where they are. How many orders you may give
grows with rank.

*What transfers.* "An order is a named officer occupied for some days", and "you go to people". It is the
nearest existing thing to S1's fix.

*Where it fails.* One player, who may re-order at any moment. Nothing is submitted together and the computer's
officers do not ask for your time, so there is nothing to reconcile.

### Romance of the Three Kingdoms XIV (2020) [from the repository's research, which cites its manual]

*How it works.* You give orders, limited in number by how much land you hold, then press advance; ten days run
and the orders cannot be changed.

*What transfers.* Plan, then watch. And a warning by contrast: this is bearable because the locked stretch is
ten days. Jordan's slate is ninety. Nobody has shipped a ninety-day lock in a game where news moves.

### Crusader Kings III (2020; Tours and Tournaments, 2023) [memory; the wiki refused my requests]

*How it works.* A clock that runs day by day and can be paused. No turns. A councillor is set to a task and it
then yields a monthly effect or builds toward a result with a chance of success: you set it and it works itself
out. Schemes build over months toward a roll, and you may run only a few. Letters, proposals and marriages are
instant at any distance and answered at once. Since 2023, hosted events (feasts, hunts, tournaments,
pilgrimages) have a host, a place, invitations that are accepted or declined, and guests who travel across the
map for days.

*What transfers.* Two things. The councillor's task is "management that costs you no time and plays out by
chance" in working form. The hosted event is a calendar entry with a place, a guest list and travel, which is
what Jordan asked for in his first words on the subject ("location, attendees and their locations").

*Where it fails.* The clock can run freely because a scene is a pop-up that takes no time and needs nobody
else's time. No two calendars can ever clash, so nothing is reconciled. Valoria's scenes are whole subsystems
that need two people in one place. Put those on a free-running clock with no rule for booking and you get the
clashes the other game never has. And its instant letters contradict R9 outright.

### Diplomacy (board game, 1959) [memory]

*How it works.* Everyone writes orders in secret. They are revealed together and settled by fixed rules. Two
equal moves into one place both fail.

*What transfers.* Settling simultaneous orders must be a fixed rule that nobody negotiates with. And orders that
depend on each other can form loops that the rules need special cases to break. That is S3 step 5, found
decades ago in a far simpler game.

*Where it fails.* Each order is one step long. Nobody plans a season.

### King of Dragon Pass (1999) and Six Ages [memory]

*How it works.* A year of five seasons with a couple of actions in each. At the turn of the year you divide the
clan's magic for the year ahead. Events break in and demand a decision.

*What transfers.* "A few weighty actions a season, plus interruptions" holds a player through generations of
game time. It is the best evidence that a small count per season is right for a game meant to run for decades.

*Where it fails.* It is played at the level of a clan. Nobody has a calendar.

### Princess Maker 2 and Long Live the Queen [memory]

*How it works.* You fill a schedule in advance; it plays out; events interrupt.

*What transfers and where it fails.* A filled-in schedule is a pleasant thing to plan. It works there because
only one person in the world has one.

### Old World (2021) [checked: the designer's own notes on the orders system]

*How it works.* One pool of orders a turn pays for nearly everything. The designer's stated reason: when every
unit may act for free each turn, the choices are only an "illusion" of decisions.

*What transfers.* The warning behind S1: a class of act that is free and unlimited contains no decisions.

*Where it fails.* Its pool is an abstract measure of a ruler's reach. Valoria's ratified architecture refuses
that and says reach is people. So the same problem is solved here with officers' days, not a pool.

### Nobunaga's Ambition: Taishi (2017) [checked: official web manual, "Game Flow"]

A monthly council, then commands, then advance, during which the commands are carried out. The same shape as
RTK XIV with a month for the locked stretch.

### Not a game: the quarter days

Medieval administration ran continuously and was *accounted* by quarters: rents fell due, accounts were made up
and courts sat on set days through the year, while ordinary life did not stop for them. "Continuous running,
cut into seasons for accounting" is not a compromise between two game designs. It is how the thing being
modelled worked. [General knowledge, not checked this session.]

### What the comparison shows

No game found does what Jordan describes: many characters each with a calendar, submitting together, and being
reconciled. Each precedent avoids the problem in one of three ways: nothing inside the season has a date
(RTK VIII Remake); scenes take no time (Crusader Kings); or only one person has a schedule (Princess Maker).
**The reconciliation step is the unprecedented part of the idea, and it is also the part that fails the logic
tests.** That agreement between two separate lines of evidence is the main reason I am confident in the
verdict on J7.

---

## 6. Jordan's two questions

**"It needs to be a blend of Crusader Kings and Romance of the Three Kingdoms?"** Yes, but a particular blend,
and the parts must be named, because each game also carries something that would break this one.

| take | from | leave behind |
|---|---|---|
| a council at the opening of each season, where orders and tasks are given | RTK VIII Remake | the season with no dates in it |
| an order is a named officer busy for some days | RTK XIII | the player re-ordering at will with no delay |
| tasks that work themselves out over time by chance | Crusader Kings III | |
| gatherings with a host, a place, invitations and travel | Crusader Kings III | instant letters; scenes that take no time |

**"Or the game is just continuous running but gets broken into season chunks for accounting?"** Yes. This is the
same answer. Once the slate is a plan and not a lock (which S3, S4 and S6 force), the days simply run, and the
season is what is left: the accounts, the council, and the drafting of a plan.

So it is not one or the other. **Time runs continuously in days. The season is the accounting boundary and the
planning boundary.** The Crusader Kings half is the clock; the Three Kingdoms half is the council.

The one true choice hidden between Jordan's two questions is *how often a person may decide again*: once a
season (a locked slate), five times (today's game), or whenever something needs them (recommended). Everything
else follows from that.

---

## 7. The recommended design

### 7.1 The rules

> A season is ninety days. When it opens, the accounts fall: harvest, upkeep, wear, sickness.
>
> Then everyone holds their council at once. You give your orders, which cost you nothing, and you sketch what
> you mean to do yourself.
>
> Then the days run. The game stops for you only when something needs you.
>
> What you do in person takes days: its own length and the road there. It takes the same days from whoever you
> meet, and they may say no. Force asks nobody.
>
> Writing takes none of your days but takes days to arrive. Writing that asks something of a person who owes you
> nothing is limited to five a season, and the first reply to you is free.
>
> An order goes to someone under your seat. It uses their days, not yours. They may obey, delay or refuse, and
> you learn which when word comes back. A setting of your own seat simply stands until you change it.
>
> A siege, a building or a watch holds you in one place. You may still be met there.
>
> Your plan is yours to change until a thing begins. If you gave your word, breaking it is remembered.
>
> You may start five meetings or fights of consequence in a season. Those that come to you cost you only days.
>
> A day you do not use is gone. Journeys, sieges, open cases and unanswered letters carry over.

And three rules the player never needs to hear, which keep it from breaking: each request is answered once;
when several people want one person on one day, the existing weighted draw orders them; a change affects only
days after the news of it arrives.

### 7.2 Against the four design criteria (CLAUDE.md §0.06)

- **Necessary.** Try removing days: nothing gives a reason to act later in a season, and the draft measured the
  result (nine acts in ten in the first two passes). Try removing the council: management competes with your
  own time, which Jordan rejects. Try removing "orders use other people's days": S1. Try removing the count on
  writing: S7 and the draft's own finding that free letters go round every other limit. The count on meetings
  is the one part that can be removed without anything breaking; what is lost is control of how long a season
  takes to play (decision 3).
- **Robust.** Rank changes how time is spent without a rule (§4). The world makes stories with nobody watching,
  out of delay. It holds at the extremes tested: a king, a traveller, a siege, day 90.
- **Smooth.** One clock for people, letters, armies and courts, where today there are whole seasons for dates,
  passes for news and nothing for travel. It stops when a person is needed, which is the "pauses correctly"
  test. Long things cross the season boundary untouched.
- **Elegant, judged last and against the above.** The player holds three sentences: *in person costs days;
  writing costs none but takes days to arrive; orders spend other people's days.* The overhead is real: a
  length in days for each kind of act.

### 7.3 What it costs against the code as it stands

None of this exists. In rough order of weight:

1. **A day recorded on every act and event.** The ratified architecture deliberately refuses a clock inside the
   season (`driver.py`: a pass number on an act or event "would ... put a fourth clock in the model"). This
   overwrites ratified text, so it is Jordan's to rule (decision 2).
2. **Dates that fall due inside a season.** The calendar runs once a season by rule. R9 already owes this change.
3. **Journeys.** Travel is instant today. People would need a place on each day and a state of being on the
   road. The present loss of a scene per leg of road goes.
4. **The budget.** It returns scenes; it would return days and, if kept, the count.
5. **An answer step.** The person approached has no say today. The draft's parts 3 to 8 all found this.
6. **The verb table.** Each verb needs its kind (in person, asks, order) and those in person need a length. The
   list of free orders is empty and would be filled.
7. **Orders carried out by people**, with the choice to obey. I found no code for obedience to a lord outside
   battle. Treat it as unbuilt.
8. **A stored plan per person**, and re-deciding on need. The fixture that sets the five passes is the same one
   that sets the five scenes (`scene_budget`); they would have to be separated.
9. **Letters that travel and wait.** News already records which pass it arrived in; that becomes a day.
10. **Sittings**: held in the season they are called, and resumed after an adjournment.
11. **The player's calendar view**, and the list of reasons to stop.
12. Every seeded hash pin under `engine/season/tests/` would be re-recorded, and the two rulings the draft says
    are owed amendments (a refused scene costs a slot; no seat buys a scene) would be amended.

**It can be done in two steps, and should be.**

- **Step one: days inside today's five passes.** Keep five moments of decision. Give every act a day and a
  length; let journeys, letters and dates land on days; add the council and the answer step. This is most of
  the list above and none of the risk in stepping day by day. The draft reports a version of it ran about as
  fast as today. The price: nothing can be answered sooner than the next pass, up to eighteen days.
- **Step two: stop only when something needs a person.** Take it only if step one, played, shows the eighteen
  days are felt. Whether it is fast enough for several hundred people has not been measured.

### 7.4 The strongest case against

1. **Most people would not feel it.** About half of a hundred people today are never held back by any limit of
   their own; they do three or four things and stop. A day calendar for all of them is built for the one person
   who would fill it. The draft's five turns with two halves already gives order, travel and bookings, fits
   every ruling, and has been run.
2. **Days ask for numbers nobody can yet check.** A length for some seventy-five verbs, a map in days, a speed
   for a rider. The campaign-level balance tool is retired with no successor (CLAUDE.md §7). And a short talk has
   no honest length: the draft's own test of days produced the question "why does a talk take four days?"
3. **The characters' judgment may get worse.** Weighing a journey against its purpose is harder than counting to
   five. Poor judgment here would be visible everywhere.
4. **The stops may spoil the plan.** If a season is ten interruptions, the council was theatre.
5. **The architecture said no to this on purpose.**

*What answers it.* Point 1 is true and is also the reason: the people stop early because nothing in a season
takes time, so nothing can be waited for. Days are the proposed cure for exactly that, and a cure that only the
player feels would be a failure; step one is where that would show. Point 2 is why decision 3 recommends a
count for meetings, so that a talk need not be given a false length. Points 3 and 4 are not answered by
argument at all. They are why the recommendation is two steps and not one. Point 5 is Jordan's to weigh.

If Jordan's lean toward days were weaker, the draft's amended model (part 8 §5) with the council and
"orders use other people's days" added to it would be the better buy. Those two additions are worth having under
either clock.

---

## 8. The decisions that are Jordan's

Six. Each leads to a different game depending on the answer.

**1. Is your opening plan a plan or a commitment?**
- *A plan (recommended).* You may change anything not yet begun, at any stop. You react to news. Breaking your
  word to someone costs you with them.
- *A commitment.* Once reconciled it runs. The season is a wager placed at the opening and the skill is
  foresight. But an order overtaken by events cannot be recalled (S4), a siege leaves the defender with nothing
  to decide (S6), and it sits badly with the standing ruling that one scene must be able to affect the next.

**2. May the game record the day on which each thing happens?**
- *Yes (recommended).* Travel, letters, court dates and sieges all get one clock. It overwrites a ratified
  refusal of any clock inside the season.
- *No.* Days become a label on the five turns and nothing more. The draft's turn-based model stands and the
  "days-based" position is withdrawn.

**3. Do meetings and fights still draw on a count of five, now that they cost days?**
- *Yes, for those you start (recommended).* A season is five chosen things plus whatever comes to you, and days
  decide which five you can reach. Answering a caller costs only days, which makes the extra answering slots of
  R3 unnecessary. A season stays short to play.
- *No count; days only.* Simpler to state. But someone at a busy court can hold a meeting of consequence nearly
  every day, staying put is always best, and a season is as long to play as the player's patience.
- *No count; make every meeting long.* One currency, at the price of saying a conversation takes several days.

**4. May you give an order after the season has opened?**
- *Yes, at a rider's pace (recommended).* You can answer news, late. Wasted effort is the cost.
- *No, it waits for the next council.* Presence becomes the only fast way to act, which is a strong and readable
  rule, but it treats an order differently from every other letter, against R9.
- *Yes, but it counts toward your five written pieces.* Keeps emergencies rare. Contradicts "the count is not
  for orders".

**5. Is every order carried out by a named person?**
- *Yes (recommended).* An order to a vacant post lapses. Disobedience, delay and excuses are people's choices.
  No change to the rule that every act is somebody's.
- *No; where nobody is named, the engine rolls for it.* Less to simulate and it covers places with no modelled
  officer. It needs an amendment to that rule, and it brings back S1: results with nobody's days behind them.

**6. What separates an order from paperwork?**
- *Direction (recommended).* An order is written to someone under your seat, or sets something of your own seat.
  Everything else written counts toward five. Calling a court is an order, and the caller must attend.
- *Form.* All writing counts, orders included: R2 exactly as first ruled. Rule by decree becomes impossible.
- *A list.* Jordan names the verbs. Exact, and it must be kept up by hand as verbs are added.

Not for Jordan, and settled above unless overruled: ninety days as the length; which letter stands when two
cross (S7); the limit on tries in a day; that orders and settings stand until changed; that a demand binds from
the day it arrives.

---

## 9. What I could not verify

- **Crusader Kings III.** Its wiki refused every request. Everything said about it is from memory and from search
  results that confirmed only that travel and hosted activities exist.
- **Romance of the Three Kingdoms XIII.** The official manual was too large to fetch. Days, tasks of differing
  length and councils are confirmed by reviews and an excerpt; orders growing with rank is from the
  repository's research, which cites a player guide. An excerpt mentioned assignments running on a 360-day
  limit; I could not confirm it and have not relied on it.
- **Diplomacy, King of Dragon Pass, Six Ages, Princess Maker 2, Long Live the Queen, the quarter days.** Memory.
- **Romance of the Three Kingdoms XIV.** Taken from `research/game_precedent_suite/tutorials/T13_koei.md`, not
  re-fetched.
- **Nothing was run.** Every figure about today's game is quoted from the draft's parts 2, 5 and 8.
- **Parts 4 and 6 of the draft** I read by headings and verdicts only, not in full.
- **Rulings cited as A-62, A-63, A-64 and A-81.** I opened A-62 and A-64 in the architecture document (Part D
  rows 51 and 36). A-63 and A-81 I took from the draft.
- **Obedience to a lord.** A quick search found it only in the battle module. I did not search exhaustively.
- **Whether visits can already be booked** in code. Not found on a quick search; not established either way.
- **The hours-per-season estimate** in §4 is a guess.
- **Speed and the quality of characters' choices under days** are unmeasured by anyone.
