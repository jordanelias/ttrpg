# The season and time, part 12: the design, critiqued and corrected

## Status: PROPOSED, NOT RATIFIED, except where a ruling is cited. Reference only.

2026-12-24. Asked for by Jordan (part 2 §8, 49). A read-only critique of parts 1 to 11 against Jordan's words, the
code, the three audits and the neighbouring proposals, ending in one corrected design. Nothing here is built and
nothing in the repository was changed. It was critiqued once (by its author) and checked once (an Opus check,
kept outside the repository, applied here; what was done with each of its items is the table at the end). No further review.

Marks on a claim: **R** ruled by Jordan (number from part 2 §2); **C** checked by me in the code or a file at the
place named; **A** taken from an earlier audit or run in this session and not re-run; **I** inferred; **P** proposed
here. Paths are under `engine/season/` unless they start elsewhere.

---

## A. For Jordan: one page

**Your rulings hold together; the faults were in the parts written round them. What changed:**

1. **The season is stated once**, with what was lost put back: a letter that asks binds nobody until answered;
   someone you approach may say yes, no or another day; orders and rules stand until you change them.
2. **Small talk has a home**: a day about a place lets you say or ask up to three small things, with no meeting.
3. **Strife is one thing**: a trouble of some kind, in some place, between named sides, or a hardship such as
   hunger. One small table of them calls the cards, tells the player what stands in the way, and decides the ending.
4. **One rule for eras.** The realm is at peace or not, and changes over when the opposite has held two seasons
   (R19, R29). An era is the stretch between two changes.
5. **The ending** is control, no major trouble standing, and two seasons since the later of the last one ending
   and control last changing. Counted, never rolled.
6. **"Smaller spans hold harder"** is one ordering: a reason weighs more the more it is your own. It comes last.

**How it plays.** *With an office:* accounts and a council open the season; you change what needs changing,
sketch ninety days, and the days run until a caller, a letter, an order or a failed plan stops them. You spend
people more than days. *With none:* five meetings, five letters, the road, a job of weeks, days about town. **This
is the thin chair:** today such a person is approached about once in three seasons.

**Know before relying on it.**

- **Today no trouble ever ends, so no era closes and the ending cannot be reached.** In both worlds I have
  figures for, a civil war began by the second season and was still on at the third. Ways to end trouble come first.
- **The ending cannot yet see caste or creed**, which you named first; only wars, occupation and disputed offices.
- **Nobody has tested whether days run short.**
- **Regimes may turn over less often than eras**, against R16, because R5 keeps a regime through a change of
  ruler. The first report listing a finished game's eras and regimes will show it; nothing to decide until then.

**Three questions that are yours. Answered 2026-12-26 (part 2, R30 to R32): all three as recommended.** The
choices under "Say if wrong" were not objected to.

1. **If someone else brings the peace, or you hold no office when it comes, how does your game end?**
   *It ends for everyone and your ending is told from where you stand:* no chair is a certain loss; a patient
   rival can end your game early. *It ends and you lost unless your side did it:* plain and competitive; playing
   without an office nearly always loses. *It ends only when your side does it:* you always get your attempt, but
   the game has no natural end. **I recommend the first.**
2. **A war is settled, but a court sentenced its prisoners. Is it over?** You agreed "nobody is still held over
   it". *Yes:* jailing never blocks peace, but a winner can sentence everyone and move on. *No:* prisoners must
   first be freed, exchanged or pardoned, and killing them is quicker. *Only if both sides accepted the sentences
   in the terms:* nearest to your "law both sides keep". **I recommend the third.**
3. **Which treaties count as control?** You said "treaties" and "soft power". *Only one in which the other side
   accepts your faction as holder of the realm's highest office and keeps its own lands:* control means rule;
   winning by friendship alone is impossible. *Any standing alliance:* a diplomat can win without ruling anyone,
   and can win by signing papers that bind nobody. *Alliance, if the ally also fights no one and owes you aid:*
   between the two, and needs both things readable. **I recommend the first.**

**Say if wrong.** Each is my choice and changes play. (Two more with no cost I can find: a free reply may only
answer what was asked; hunger ends when the shortage ends.)

| choice | its cost |
|---|---|
| Going to someone costs you that day even if they refuse | a cost you did not name; it slows asking a whole court, and does not stop it |
| A meeting held on your lord's order uses one of your own five | a lord can use up a vassal's season; the vassal's answer is to delay or refuse |
| Another major trouble between people that stands two seasons also ends a peace, as an era of change | R29 names only war; hunger and dearth are left out, so harvests never end an era of peace |
| "War" includes an army holding another's ground without leave | an undeclared invasion counts; a garrison there by treaty does not |
| A trouble ends when every party on one side is dead and no heir, successor or faction carries it | wiping out a line ends a quarrel without terms |
| A stretch of peace with many changes of ruler is named an era of change (your "turbulent era") | naming only; the ending does not read it |
| Winter roads are slower | my proposal; no such value exists in the game yet |

---

## B. The corrected design, whole

Read alone, this replaces part 9 §2, part 10 §4 to §6 and part 11 §2 to §4. Day lengths and counts are starting
values to live in configuration (R23).

### B1. The season

> **A season is ninety days; four make a year.** It opens with the accounts (harvest, stores, upkeep, wear,
> sickness) and a council: everyone gives their orders and sketches a plan. Then the days run. The game stops for
> you only when something needs you; with nothing planned the days run on, and you may halt them on any day.
>
> **You may start five meetings or fights a season, and five written pieces.** What comes to you counts against
> neither.
>
> **What you do in person takes days**: the road there, and the thing itself. Going to someone costs you that day
> whether or not they agree. They answer once: yes, no, or another day. A refusal costs you no count and is
> remembered by both. If they agree it takes the same day from them. Force asks nobody. Someone who holds an
> office hears several callers in one day.
>
> **A day about a place** (asking, watching, talking) costs no count. In it you may say or ask up to three small
> things of whoever is there. It takes none of their day, and they may decline to answer. Someone who holds an
> office is reached only as a caller.
>
> **Writing takes none of your days but takes days to arrive.** A letter that asks for something binds nobody
> until it is answered; one that announces takes effect when it arrives. The first reply to you is free and may
> only answer what you asked; anything further counts for whoever writes it.
>
> **An order goes to someone under you.** It costs you no days and no count, may be given on any day, and travels
> at a rider's pace. Whoever receives it spends their own days, and their own five where it needs a meeting or a
> letter. They may obey, delay or refuse, and how much you have already asked of them weighs in that. You learn
> which when word comes back.
>
> **Changing a standing rule of a place or office you run**, such as a toll or a law, costs no days and no count.
> It takes effect where word of it has arrived, and the accounts read whichever stands when they fall.
>
> **Orders and rules stand until you change them.**
>
> **Long work takes weeks**: an order to carry out, a building, a siege, a watch, a search. It holds you where it
> is. You may be visited and may meet who is there (that day is not a day of the work); you may start nothing
> elsewhere.
>
> **Whoever calls a gathering attends it.** Calling counts once for the caller however many are called: one
> meeting, and one written piece unless everyone called is under them, when the call is an order. For those
> called it came to them.
>
> **Your plan is yours to change until a thing begins.** Breaking your word to someone is remembered. A change
> touches only days after the news of it arrives. A day not used is gone. Journeys, long work, open cases and
> letters carry over into the next season; the two counts start again.

Basis: ninety days, five and five, travel and long work in days, free orders, R1, R2, R8 to R15, R23 (**R**). The
refusal costing no count is Jordan's standing position (part 2 §2). Yes, no or another day: A-64 (**R**, visits
may be booked), restored from the adjudication §0. Asks and announces: part 6 §3, restored (**P**; part 2 §4 has it
as "assumed yes"). Stand until changed: adjudication §4, restored (**P**). The day about a place: `ED-IN-0516` (1),
"Fieldwork can be its own scene/phase, which is where we can store all conversations"; three is the number of
interactions a scene carries today (`state/carriers.py`, the `Scene` docstring, **C**) (**P**). The day lost on a
refusal, an order's meetings counting for whoever holds them, the limit on a free reply, and how a gathering
counts are new here (**P**; section C, 2).

**Starting values.** A meeting or a fight one day. A sitting, a treaty or a field battle three. A road leg seven
for a traveller, three for a rider or a letter, ten for an army (the last two are **P**; no value exists), all
longer in winter (**P**; no winter road value exists: `rosters.yaml: season_terms` holds yield, want, illness and
hardship only, **C**). Long work ten to thirty. An office holder hears one more caller a day for each step of rank
(settlement 2, territory 3, duchy 4, realm 5); this is how R3 reads in days (**I**). A wound reduces the five as it
reduces scenes today (`decision/budget.py`, **C**). Today's loss of one scene for each leg of road
(`budget_leg_penalty`, **C**) goes, or a traveller pays twice.

**Words, each defined once.**

| word | means |
|---|---|
| meeting | a day you and another person give each other, in which you may do up to three things with them; the count attaches to the day together, not to each thing done |
| fight | force used on a person or a place; the count is the attacker's |
| small thing | an in-person act that only tells or asks; anything that binds, takes, judges or sets out to change a person's mind needs a meeting. This is one fact per verb, owed in the verb table; part 2 §6 is the draft, and its `argue` should be a meeting (**P**) |
| written piece | any act done in writing that is not an order (R1: the form decides); a verb that can go either way counts against whichever five its form uses |
| under you | holds a seat beneath yours in the same chain, is sworn or retained to you, or is a unit you command (**I**, from the eligibility `issue` and `order_unit` already use; not opened verb by verb) |
| office | a seat with a rank; "seat" is not used for a place |
| gathering | a dated, placed event that someone calls and others travel to: a court day, a muster, a parley, an assembly |
| a thing begins | its first day arrives and those needed are there |
| something changes | news about the matter reaches the asker that the asker did not cause by asking (part 4, failure 9, **A**) |

**Kept underneath, unseen by the player.** Each request is answered once. No asking the same person the same thing
again until something changes. Several callers for one person on one day are ordered by the existing draw weighted
by rank (**A**: `04` Part D row 36, as the adjudication quotes it; not reopened), and a petition kept waiting grows
more urgent and rises in that order (A-64's third part, **R**; at the volumes measured it will seldom matter). A prisoner gives no orders and
writes only if the captor allows (`H-293`, part 4, **A**). If a party is dead, held or gone when a booked thing
comes due, it lapses, costs nothing, and the other learns why. A journey that cannot start costs nothing; one
turned back costs the days ridden.

**What stops the days for the player.** Something of theirs is about to begin; something arrives that asks an
answer; a plan can no longer happen; force is used on them; the season ends. Reports of orders obeyed go to a list
and do not stop the days; a refusal does. Never when someone else's plans change, and never because they are idle.

**What the player sees.** One calendar: their plans marked firm, asked or theirs alone; what binds them (a summons,
an order with its date); public dates they have heard of; everything sent, with the last thing they *know* of it;
the stretches when they cannot be reached. Two counts. Never the truth, only what has reached them.

**An honest limit of the first build.** If days are first built inside today's five passes (recommended by the
adjudication, not ruled), a season is five stretches of eighteen days. Everything is dated and ordered by day, but
everyone chooses a stretch at a time from what they knew when it began, so no reply comes sooner than the next
stretch and "stops only when something needs you" is not yet true. The player should be shown stretches, not a
promise of days.

### B2. How an act reaches, and what a subsystem tells the calendar

Jordan's first words this session (part 2 §8, 1) asked how each verb works in time and space. Every act reaches in
one of five ways, and that is one fact per verb, owed in the verb table. The draft, all 75 (**P**; from part 2 §6):

| how | verbs |
|---|---|
| in person only | covenant, challenge (both A-21), tend, interview, interrogate, tie, knot, train |
| in person or in writing | argue, commit, confer, exchange, lie, give, surrender, oblige, release, retain, conspire, tell, utter |
| in writing only (an order when it goes to someone under you) | convene, dispatch, establish, declare, issue, warrant, requisition, marshal, open_case, pardon, petition, revoke, succeed, recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit, transfer |
| by force | arrest, fight, capture, accept, march, raze, riot, seize, seize_place |
| a journey | carry, migrate, move |
| at a sitting | determine, speak |
| at a place or thing | destroy_record, found, build, restore, craft, sabotage, examine, research, surveil, thread_read, work |
| alone | comply, conceal, create_record, evade / defy, forge, forgive, construe, survey, reconstruct |

Of those done in person, the draft's small things are tell, lie, interview, train and challenge; the rest are
meetings, and `argue` should be one too (it can change what a person lives for).

| it reaches | others must be | time it takes | counts as |
|---|---|---|---|
| in person | there, and willing | the road and the thing, from both | a meeting, or a small thing |
| in writing | reached by it later | none of yours; days to arrive | a written piece |
| by order | under you; they act | none of yours; theirs | nothing of yours |
| by force | there, unwilling | the road and the thing | a fight |
| alone, or at a place or thing | nobody | the thing; long work if long | nothing |

An answer to a demand is in the same form as it was made in or in writing; covenants and challenges stay in person
(A-21, **R**).

A subsystem is not a clock. It tells the calendar seven things and the calendar books them (part 4 §4, restored and
put in days; **P**; the "today" column is from `hooks.md`, read in the code by a second reader, **A**):

1. who must be there, who may be, and where;
2. who may refuse (an invitation, a summons and an ambush differ);
3. whose days it takes, and how many;
4. whether it is finished; if not, what brings it back, always some person's act or a date some person set;
5. what happens if a party is dead, held or gone when it comes back;
6. what a lapse leaves behind (never nothing: A-81);
7. what prompted it.

| subsystem | today | in days |
|---|---|---|
| personal combat | any length of fight inside one scene; the target spends nothing and has no say | one day from both; force skips the answer |
| mass battle | the army crosses any distance and fights in the same pass | the muster and the march take days per leg and can be met or recalled; the field three days; a siege is long work for its commander and can be offered terms |
| a single contest roll | one draw, no time | part of the meeting it happens in |
| courts and other proceedings | fit in one scene; "adjourn" is written but the matter still closes | a sitting three days from the bench and those who attend; adjourning keeps the matter open and sets a new date |
| dates and sittings | called for a later season; cannot be called and held in one | a date is a day; R9 allows it inside the season |
| fieldwork | one scene whatever the depth | a day about a place, or long work |
| settlements, harvest, upkeep | once, before any scene | the accounts at the opening; unchanged |
| illness | rolled once at the opening | unchanged; it reduces the five |
| travel | instant; nobody is ever on a road | days per leg; a traveller can be met only on the road |
| oaths, petitions, records | terms of whole seasons | unchanged |
| memory | fades by the season | unchanged |

### B3. The five spans: one form, read afterwards

A span is: its kind; what opened it; what closed it, if anything; where; who is in it; its name (R4). A reader goes
over the record and says, for any act, which era, regime, strife, arc and story it falls in. It stores nothing. No
choice and no roll consults it; a screen may show it (R24). It is told from one person's side by building each span
from what that person has heard. Spans are read by what prompted what first, then by day.

| span | Jordan's words | opens | closes | named by |
|---|---|---|---|---|
| era | realm | when the last closes | the flip in B5 | peace, war or change (R20) |
| regime | factions, politics between factions | the form of rule changes, or a different faction takes the realm's seat (R5, R26) | the next such change; an empty seat does not end it (**I**) | its faction and form |
| strife | stressors that are demands or issues for factions and that bear on settlements and characters | a matter opens: a kind of trouble, its place, its sides (B4) | R27, as read in B4 | what it is over, and where |
| arc | medium to long-term trajectory of a character or settlement | person: their first act on an aim of their own that changes both them and the world (the test in `harness/arc.py`, **A**). Place: its first strife | person: the aim met or dropped, or death, each read from the record. Place: no strife left standing there | the person or place, and the aim or trouble |
| story | narrative sequencing of events | an act that someone then acts on | nothing in it is still waiting for an answer; a later linked act reopens it | how it ended |

Changes from part 11, each for a stated fault (section C): the regime row has R5's form-of-rule half back; strife
is the standing trouble, not only the strand of acts the code links today; the fixed count of two seasons is gone
from the story and from the settlement arc, which close on what the record shows.

**In the first stage** the table of B4 does not exist yet. Until B7 step 3, strife is read from the strands the
code links today (`flows_in`), and the report marks it so; eras are cut as the code cuts them, and marked so.

**Size (R17).** The reader reports each kind's length and number of people. Nothing forces the order, so a run in
which stories outlast eras, or eras turn faster than regimes (the note in section A), is shown and not hidden.

**"Smaller holds harder" (R25) is already true of the reader**, with nothing added: an era takes in an act by its
date alone, a regime by who governed, a strife by place, kind and party, an arc by one person's aim, a story only by
a link of cause (**I**). As a weight on choices it is B6.

### B4. Strife: one table, and what it calls

**The table (P; part 10 §4, restored).** Worked out when read, never stored. A row for each place (settlement,
territory, duchy, realm), a column for each kind of trouble. **A strife is one matter: a kind of trouble, its
place, its sides.** A cell stands while any matter in it stands, and lists them. How long a trouble has stood and
when it closed are read per matter, never per cell, so two short wars one after the other are not one long war. A
war sits in the realm's row, since it is between factions; every other matter sits in the row of the smallest place
that holds it. The acts that belong to a matter are those about it by its sides. A trouble between people has
opening and closing events already and needs nothing written. A hardship has none: each crossing of its line is
written to the record once, as an event, with a lower line for un-crossing so a reading that hovers does not write
every season. That writing begins at B7 step 3 and changes the record, so saved runs differ from then; before it,
hunger has no "since when".

| column | read from | ended by | can it be read today |
|---|---|---|---|
| hunger; dearth | what people need against stores | the shortage un-crossing its line | yes (**A**); dearth has no reader (**C**: `ERA_CONDITION_READERS` holds four of the roster's seven) |
| war | live commitments to a declared war | terms or surrender, and its captives disposed of | yes (**C**, `world_q.py:6923`) |
| occupation | an army on another faction's ground without the holder's leave | the army leaving, or the holder's leave (a treaty between them is leave) | in part (**C**, `:10357`: today's test is only that the two factions differ, so it would count a garrison there by treaty) |
| office empty or disputed | vacancies; the `contested` condition | the office filled and every rival claim given up, judged or dead | yes (**A**) |
| petitions unanswered; cases unheard | each holder's own; the docket | an answer, yes or no; a verdict or a lapse | yes (**A**) |
| orders or dues refused | refusal events on the record | the order obeyed or withdrawn, the due paid or remitted, or the refuser dismissed | not checked |
| a quarrel over creed (schism) | an open trouble whose subject is a creed | a law both sides keep (R27), or one side's conversion | no: 4,652 of 4,950 pairs read "against" as shipped (**A**) |
| a quarrel over caste | nothing | not designed | no data at all (**A**) |

Two more of the five matters Jordan once listed for the like-minded (A-82) have no column and are not in the
ending: Altonia is a side people can hold with no opposition recorded, and soldiering has no data (**A**).

The rows for a disputed seat, for petitions and cases, and for orders or dues refused are also the nearest
readings the game has for "political legitimacy" and "governmental success" in Jordan's words (part 2 §8, 40). They are things done, so no private feeling is summed (the
architecture allows that once: `holonic_ARCHITECTURE.md` §22.4, **A**).

Jordan's three words (part 2 §8, 37): a **threshold** is the line a count in one cell crosses; a **density** is how
many of a place's parts have the cell standing; a **saturation** is how many columns stand in one place at once.
A place's state is its row; a faction's is the rows of what it holds and the cells its office holders are in; a
person's is the cells they are in. That is the whole of the "vectorized system", and it is tens of rows by under
ten columns (cost measured at seed 0: milliseconds, **A**).

**Two readings, never added (R22).** *Control*: who holds each place and under which faction. *Peace*: which cells
stand. Shown side by side.

**When a strife is over (R27, read for three cases it did not name; I).**

- *Between people* (a war, a claim, a refusal): the act named in the table ends it and nothing from it is still
  held (R27). A captive released, exchanged or pardoned is not held. One sentenced by a court is still held
  unless both sides accepted the sentence in the terms (R31).
  Counted only among restraints the strife's own acts made, as of the closing act.
- *Of circumstance* (hunger, dearth): it is over when the shortage un-crosses its line.
- *With nobody left on one side*: every party on that side is dead and no heir, successor or faction carries the
  claim. Then it is over. This is not "going quiet"; there is no one for it to be with (**P**; say if wrong).
- Going quiet otherwise does not close it.

**Major.** A named condition of the realm (civil war, foreign war, occupation, a disputed realm office, schism,
dearth), or a war, occupation, disputed office or creed quarrel between holders of realm or duchy offices, ranked
as they stood when it opened. A refused order or an unanswered petition is never major, whoever is in it.

**Cards (Jordan's words, part 2 §8, 37 to 39; P).** State calls the *kind* of card: a cell past its line gives the
person with the right office an occasion to call a gathering about it, and tells those the news rules reach, with
the reason as far as each can know it. Within a kind, which card is used may be drawn. A card never chooses or
acts for anyone (`ED-IN-0517`, recorded there as an assumption). It is called by the trouble itself, not by
paperwork about it: a hearing on hunger is called by hunger standing, so a holder cannot avoid it by answering
every petition "no". One gathering at a time in a place; where several lines are crossed, the one most in the way
of peace: the largest place, then the longest standing. The wait attaches to the matter and lapses if the cause is
still there after the sitting. Refusing to call it, or calling one that decides nothing, is remembered, and people
escalate by their own acts; there is no automatic graver card. This is a second family in the one deck file beside
the drawn cards of weather, sickness and the outside world (content proposal `01_events_and_decks.md` §4, §7),
which change only physical facts. The two do not conflict.

### B5. Eras and the ending

**One rule (R19, R29; the joining of them is P).** The realm is at peace or it is not.

- At the start the realm is at peace if no major trouble stands, and not at peace otherwise. A war that never
  ends is then one era of war, with no ending.
- Not at peace becomes peace when every major trouble is resolved and two seasons have then passed with none
  standing. The change is dated to the resolution.
- Peace becomes not at peace when one war (one matter, B4) has lasted two seasons (R29), dated to its outbreak.
  "War" is a declared war, or an army holding another faction's ground without the holder's leave (**I**). Another
  major trouble between people that stands two seasons does the same (**P**). Hunger and dearth do not: a bad
  harvest never ends an era of peace. A shorter war or trouble does not end the peace (R29).
- An era is the stretch between two changes. A stretch that was not peace is named war if a war stood in it,
  otherwise change. A stretch of peace is named peace, unless the realm's highest office changed hands many
  times in it (starting value three), when it is named change: Jordan's "turbulent era" (R18, R20; the number is
  **P**). Changes of ruler never cut an era (R18), and the name plays no part in the ending.
- So an era's end is known only two seasons afterwards. People know troubles, not eras; courts and questions read
  only conditions still standing.

**The ending (R21, R28).** The game ends when one faction has control, no major trouble stands, and two seasons
have passed since the later of the last major trouble's resolution and the day control last changed, whether or
not the realm was already at peace. It ends for certain; nothing is rolled. A dash for the last towns cannot end
it on the day of conquest, and a town that joins by treaty in the middle of a long peace ends it two seasons later.

- Control is every settled territory held by one faction, or by others bound to it by a treaty that counts.
  A treaty counts only if the other party accepts the realm's highest office as held by the winning faction,
  and keeps its own lands (R32).
- When it ends, it ends for every player, and each ending is told from where that person stands: office or none,
  side, what became of their aims; no verdict of won or lost (R30).
- Canon GD-1's other two clauses (Accord at least 2, Political Stability at most 6) name stored numbers the
  architecture removed (**C**, `rosters.yaml: endings`, the row's own note). "No major trouble standing" is what
  stands in their place. GD-1 is canon Jordan alone may change, so its wording is owed an amendment resting on
  R21, R27 and R28.
- The numbers: seasons a war must last (R29: two, ruled), and quiet seasons (R28: two, an assumption from GD-1).
  Kept as two configured values, since one is ruled and one is not. The ending and the era use the same quiet
  count, because R21 says the game ends by ushering in an era. They differ only in where the count starts.

**What the player sees.** Two lists: places held or bound by treaty; troubles still standing, by name and place, as
far as their character has heard, with quiet seasons counted of the number needed. Not a percentage. A line
saying which kinds of trouble the game cannot yet read.

### B6. How hard each span holds (R25)

"Holds" is a weight on what a person in the span chooses. It never removes an option, forces an act or touches
dice (`ED-IN-0352`).

**One mechanism (P).** A reason to act weighs more the more particularly it is the person's own:

the times < what my office or the law asks < a trouble I am party to < an aim of my own < something just done to
me or in front of me.

Those five are era, regime, strife, arc and story from the inside. Each is carried by a mechanism the game already
has, and nothing new is added to the scoring: the first, third and fifth are rows of the existing table of
occasions (`rosters.yaml: occasion_answers`), graded; the second is the existing office weight; the fourth is the
existing weight for an aim, which scores nothing for a person's own want today (**A**, `aim_term`). The loader
refuses grades out of that order. The rows already carry sizes (`steps:`, 6 on several, **C**), and one is today
below where this order would put it (`aggrieved` at 2, under `field`, **A**), so the control is each grade set to
its present value, which gives back today's run; setting one to zero would remove weight the game has now.

**Why it waits.** The fifth needs acts to record what prompted them. And the fourth is where the game is weakest:
of 4,246 acts in the verb session's runs, feeling toward a person decided 1,953 and character and goals decided 14
(PR #772 `00_head.md`, quoted, **A**).

### B7. What must exist first, and the order

Owed to the architecture before building (**A**, part 9 §5): `04` §C.1 and the once-a-season calendar; Part D row
17 (no clock inside the season; R14 approves the rewrite); row 51 (a refused scene); §A.3 row 15 (R3); the
adjournment that closes a matter.

Order, each step usable alone (**P**):

1. The reader, over the game as it is, eras cut as today and marked so. This is R24's first stage and changes
   nothing in play. Its first report will be mostly empty, and that is its use.
2. Record on each act what prompted it. Stories and B6 read this; until it exists the story column is empty.
3. Ways for troubles to end (peace by letter or envoy, surrender and pardon are ruled in: `ED-FA-0058`,
   `ED-FA-0080`, **A**; relief of hunger exists already as moving grain), the readers for dearth and schism, and
   the table as one reading.
4. The era rule, courts reading only what still stands, era names. Changes play.
5. The season in days.
6. Count how often each line would be crossed over several seeds; then the first card.
7. A record of a treaty and what it binds (none exists today, **C**: the `endings` row's own note, "`treaties
   counting` has no carrier"), built to the answer to question 3.
8. The ending.
9. The grades of B6.

---

## C. What was found, worst first

Each item: the fault, the evidence, the fix made in section B. Items 1 to 5 would have changed the game; 6 to 12
are contradictions and losses between the parts; 13 to 16 are risks that stand. Where the check of this part
changed a fix, the text below is the fix as it now stands.

**1. As the game runs today, no trouble ends, so no era closes and the ending can never be reached.**
*Evidence.* Seeds 0 and 1, three seasons each (this session's probe output, **A**): a civil war and an occupation
open in season one (seed 0) or two (seed 1) and stand to the end; strands opened 7 and 5, concluded 0; courts read
"war" from then on. The verb session found a war "has no practical way to end" and the content session that no
court sat (PR #772 `00_head.md`; content proposal `00_head.md` §1, both quoted). Settlements starving: 23 of 38 by
season three at seed 0, 14 of 38 at seed 1 (**A**). Part 10 said this in its last bullet; part 11, the "current"
part, orders the work reader, then eras, then weights, and never mentions endings.
*Fix.* B7 puts the ways for troubles to end before the era rule and the ending. Section A says it first.

**2. Four ways round the two limits of five, and the thing the five counts was never defined.**
- *Ask everyone.* A refusal "costs you no count"; part 9 also removed the earlier limit of three tries. In a
  full court a player asks every person there in turn, learns who will deal, and loses nothing (part 4 named
  this; the adjudication's S11 lists it as not stopped). *Fix:* going to someone costs the day, agreed or not. This
  slows it and does not stop it: someone at court with eighty spare days can still ask eighty people, one a day.
  It is a cost Jordan did not name, so it is under "say if wrong".
- *Meetings by order.* An order is free and goes to someone under you. If a meeting held on an order counted
  against nobody, a lord and a willing subordinate could hold any number. *Fix:* it counts against the five of the
  one who holds it. The cost: a lord can use up a vassal's five, and R11 caps only what *you start*, so this too
  is under "say if wrong".
- *The free reply as a carrier.* "The first reply to you is free": a holder sent thirty petitions has thirty free
  letters to say anything in. *Fix:* a free reply only answers what was asked.
- *Small talk without end.* Part 9: "A word in passing is not a meeting", with no bound. Part 4 measured 14 to 67
  small things available to a person with company, up to 115, and settled on one a round; part 9 dropped that.
  *Fix:* the day about a place, three small things, from Jordan's own words on fieldwork.
- *"Meeting" itself.* R11 caps "meetings and fights you start", and Jordan ruled that not everything done in person
  costs one (part 2 §8, 14). No part says which acts are which. Whether a verb calls a subsystem does not separate
  them: 38 of 75 verb rows declare a contest, `tell` and `interview` among them (**C**, `verb_table.yaml`, counted
  by script). *Fix:* the count attaches to the day two people give each other; what may be done outside one is a
  per-verb fact with a stated test (B1).
*Tried and held:* inviting people so they come to you (each invitation is one of your five letters and one of
their five meetings); ten officers writing your petitions (their names, their five, their obedience); saving days
(gone); acting on day 90 (it carries over); re-setting a toll daily (only what stands at the accounts is read).

**3. "Strife" had two definitions, and the current one could not see hunger.** Part 10 §4 defines a table of
troubles by place. Part 11 §2 builds strife "from the strands" the code links today and says "hunger and weather
belong to no strife". Jordan's definition (part 2 §8, 28) is "stressors that are demands/issues for factions,
stressors that impact settlements and characters". Measured, the strands hold 83 of 1,578 acts, 67 of them in one
strand (part 2 §7). *Fix:* B4. A strife is a standing cell of the one table; the cards, the two lists and the
ending read the same table.

**4. Two tests of "peace", and an era of peace that almost nothing could end.** Part 11 closes an era of peace only
on a war of two seasons; part 10's ending resets on any major trouble. A realm with a disputed throne for six
seasons and no fighting would be "an era of peace" to the reader and "not quiet" to the ending. In the code a war
exists only where someone declared one (`world_q.at_war`: "ONLY A DECLARATION OPENS A WAR", **C**), so an undeclared
invasion that holds ground for years would not be a war either. *Fix:* the one rule of B5, with "war" in its
ordinary sense. R19 and R29 are its two halves and neither is changed.

**5. R27 as worded bends the ending three ways.** "Nothing from it is still held":
- a prisoner serving a lawful sentence is still held, so jailing blocks peace and killing clears it (audit of
  logic, item 2, **A**; today's test is looser still, counting any restraint on any party for any cause,
  `world_q.open_referents`, **A**);
- a trouble whose other party has died can never be ended by an act, and "going quiet does not count", so it
  stands for ever;
- hunger cannot be ended by an act of settlement at all.
*Fix:* B4. The first is not mine to settle: Jordan agreed to "nobody is still held over it" (part 2 §8, 47), a
sentenced prisoner is held, and a verdict can be the winner's alone, so it is question 2. The second is narrowed
to a side with no living party and no heir, successor or faction to carry the claim, and the third to hardships;
both are under "say if wrong".

**6. Things the earlier parts had right and part 9 or part 11 lost.**

| lost | where it was | why it matters |
|---|---|---|
| what a subsystem tells the calendar | part 4 §4 | Jordan asked "how subsystems can hook into it properly" (part 2 §8, 15); part 9 has no word on it |
| a letter that asks binds only when answered | parts 4 and 6 | without it 227 to 231 letters a season carried oaths, treaties and plots past the other person's say (part 4, failure 1) |
| "another day" | A-64; adjudication §0 | part 9 offers only yes or no |
| orders and rules stand until changed | adjudication §4 | otherwise the council is the same list every season |
| the table and the cards | part 10 §4, §6 | part 11 mentions neither; Jordan's words 37 to 40 ask for them |
| the form-of-rule half of R5 | part 2 | part 11's regime row opens only on a change of faction |
| the time of year | part 5 §5, part 4 | the four seasons' terms for yield, want, illness and hardship ship at the neutral value (**C**, `rosters.yaml: season_terms`: "SHIPPED AT THE CONTROL"), against the standing rule that nothing ships switched off. None of them is a road length; slower winter roads are a proposal with no value behind it |
| a prisoner gives no orders; a blocked road gives its days back; a lapse when a party is gone | parts 4 and 8 | each is a way a booked thing fails |

*Fix:* all are in B1 to B4.

**7. R5 and R16 pull against each other.** Under R5 a regime changes only when the form of rule or the ruling
faction changes. Under R19 and R29 an era can be as short as two seasons. Nothing observed contradicts
this yet, because nothing has turned at all (no regime change and no closed era in any run). It is a tension
between rulings. It is a note in section A and not a question, since the first stage's report will show it and
nothing is built on the answer before then.

**8. Calling a gathering was an order in one part and a written piece in another.** The adjudication (S5): "Calling
it is an order." Part 10 §3: "calling one is a written piece". *Fix:* B1, by R13's own test: it is an order when
everyone called is under the caller, otherwise one written piece. Either way one meeting for the caller, who must
attend.

**9. Idle days.** The adjudication stops the game when the player is "free with nothing planned"; part 9 says the
days run on. For a player with no seat the first is eighty-odd stops a season. *Fix:* the days run on, and the
player may halt them.

**10. Two story endings and a borrowed number.** Part 10 closes a story on "the event that closes its chain"; part
11 on two seasons with no linked act, using the ending's own count, which also closes a settlement's arc. Tuning
the ending would then lengthen every story. *Fix:* B3 closes both on what the record shows and uses no count.

**11. Five weights where one grade serves.** Part 11 §4 gives each span its own weight. The audit of part 11 showed
the measured terms do not stand for the spans they were given to, that two of them count the same thing, and that
the office weight changed the leading choice 0 times in 19 and 0 in 33 (**A**). *Fix:* B6, one ordering over
mechanisms that exist. A risk it does not remove: if answering what was done to you weighs most, two people can
answer each other without end. The answers offered must include ones that close (forgive, comply, settle). Not
run.

**12. The ending's words run ahead of the game.** R21 names caste politics and religious conflicts. Caste has no
data; creed cannot be read; schism and dearth have no reader; a treaty has no carrier and the ending is rolled
(`data/fixtures.py`: `ending_draw=True`, **C**; `rosters.yaml: endings`, **C**). *Fix:* B5 says what the ending can
read; which treaties count is question 3, since Jordan said "treaties" and "soft power" and the choice decides
whether a diplomat can win.

**13. The chair with no seat is thin, and the rulings do not make it thick.** Five one-day meetings are 5 days of
90. Measured, a person with no seat is approached 0.3 to 0.4 times a season (part 2 §7), and 35% of acts are
refused outright (PR #772, quoted). What section B adds for this chair, without touching R11: a refusal still costs
no count; the day about a place; gatherings that come to them; long work. Orders from whoever they serve give
them things to do but use their own five, so they fill the days and empty the count. Whether any of it is enough
is not known. This is the largest risk to play in the design.

**14. The lines for cards cannot be chosen yet.** Part 10's first card needed petitions unanswered for a season: a
holder defeats it by answering "no". Calling it from hunger itself (B4) meets the opposite fault: at seed 0, 9 of
17 territories had most settlements short by season three (**A**), so it would be called nearly everywhere at
once, which is noise. *Fix:* B7 step 6 counts crossings before any line is set. The spreading starvation is a
finding about the economy and is not this design's to fix.

**15. Whether days run short is still unknown.** The only trial gave eighteen fresh days five times over (part 9
§3). By arithmetic days bind only those who travel, build, besiege or obey. And the characters' chooser does not
weigh a journey's cost against its purpose (adjudication S9, item 6).

**16. Until the second build step the model's own first sentence is not true** (B1, the honest limit).

### C2. The walk, in short

| | holds an office | holds none |
|---|---|---|
| opening | accounts; reports; change what needs changing; sketch ninety days | accounts of the household; news that reached them; sketch |
| each day | mostly runs; stopped by callers, letters that ask, orders from above, summonses, failures | mostly runs; stopped rarely |
| told | the calendar; what they have sent and the last word on it; two lists (B5) | the same, with far less on it |
| can change | orders, rules, gatherings, five meetings, five letters | five meetings, five letters, where they are, whom they serve, what they tell |
| bored | unlikely | after the five are spent, unless work, the road or a gathering holds them |
| confused | by what is free: orders, rules, replies, what comes to them. One screen line must say it | by being refused often, with the reason not always knowable |
| overloaded | a king with twenty-seven people under them, if reports stopped the days. They do not (B1) | no |

**A whole campaign.** Seasons of rising; a war is roughly one campaign a season (muster, march, field, siege); each
conquest moves the day control last changed; every trouble opened must be ended by an act with nothing left
hanging; then two quiet seasons. Tried against the ending: the dash (fails, by the count from control); peace on
paper for two seasons (succeeds, and R27 allows it: a kept law counts, whatever people feel); killing prisoners
(helps under one answer to question 2, and killing the last of a line ends a quarrel only if no heir or faction
carries it); pacts of friendship (question 3); refusing one order to block it (fails: never major); waiting a
rival out (going quiet does not count); a rival
declaring war to reset the count (possible only for someone who still holds an office that can wage war, which is
the tension R22 wants).

### C3. Does drama arise with no player?

| promise | what the measurements say |
|---|---|
| stories read by cause | acts do not record what prompted them; applying the cause link leaves no thread at seed 0 and one at seed 1 (`hole_register.yaml:9755`, quoted in part 10). The story column of the reader will be nearly empty |
| arcs | 24 of 1,578 acts; character and goals decide 14 of 4,246 choices. People do not act on their own wants |
| strife | one strand holds most of it; none closes |
| eras with a character | one era, of war, from the first or second season, in both worlds probed |
| regimes | no change of regime observed in any run |
| a season with a shape | nine acts in ten fall in the first two of five passes (parts 4, 5); people run out of wants, not time |
| drama from delay (the late recall, the peace signed after the battle) | plausible, and the cheapest drama on offer, since it needs only travel and letters that take days. Not run |

So the reader built first (R24) will print very little, and each later step can be judged by what it adds to that
print. That is the right use of it. No promise about eras, stories or the ending holds before B7 steps 2 and 3.

### C4. Against the four criteria (CLAUDE.md §0.06), efficiency judged last

- **Necessary.** Remove the days: nothing gives a reason to act late in a season. Remove the count of meetings:
  staying at a busy court is always best and a season is as long as the player's patience. Remove the table:
  strife, cards, the two lists and the ending each need their own reading again. Remove the reader: nothing shows
  whether any of it produces a story. Not necessary and cut: section D.
- **Robust.** Rank changes how time is spent with no rule saying so. The half with no player in it is the weak
  half (C3). At the extremes: a king (holds), a siege (holds, as long work that can be visited), day 90 (holds), a
  trouble with a dead party (fixed), a realm that never calms (not fixed; it is item 1).
- **Smooth.** One clock for people, letters, armies and courts. One ladder for "how long must it hold": the same
  two-season test turns an era either way and ends the game. Each subsystem pauses and returns by the seven lines
  of B2. Rough edge: the first build's eighteen-day stretches.
- **Elegant.** Against what the first three found: the player holds four sentences (in person costs days; writing
  costs none and takes days to arrive; orders spend other people's days; five of each that you start), and one
  for the long game (the realm is at peace or it is not, and two seasons decide). A stranger can hold that. They
  cannot hold the per-verb facts, which is why those belong in the verb table and not in anyone's head.

### C5. What holds, briefly

The three kinds of act and what each uses up. The plan that is not a commitment, and changes that only touch days
after their news arrives. Free orders bounded by the days, counts and obedience of the people under you. The
reader that stores nothing. Control and peace never added. No cut at a new ruler. No dice touched outside a court
and a border. The ending counted and not rolled. One owner for the era cut. All checked against the rulings and
found consistent with them.

---

## D. What to cut, and what remains unverified

**Cut.**

- The fixed two-season close on stories and on settlement arcs (C, 10).
- Five separate weights for the five spans (C, 11); one ordering instead.
- Strife read only as the code's strands (C, 3); the strand is the acts of a strife, not the strife.
- The limit on tries in a day, in every form: the day itself is the limit (C, 2).
- Petitions unanswered as what calls a hearing (C, 14).
- "Free with nothing planned" as a reason to stop the days (C, 9).
- Eras inside the ending as a separate test (C, 4): the ending has its own count and does not ask what era it is.
- Left out on purpose: the matrix of every person against every pursuit (part 10 cut it for stated reasons, which
  hold); the two unused counts, turmoil and Church influence, which are the content session's (its step 6);
  faction rules that evolve by precedent, which Jordan parked (part 2 §8, 12).

**A ruling that costs something, stated plainly.** R11 with one-day meetings leaves a person at home with five
chosen things in ninety days. It is ruled twice (R8, R11) and is the one control on how long a season takes to
play, so it is not put as a question; the cost is C, 13. If play shows it too tight, the adjustable part is what
comes to a person, not the five.

**Not run by me.** Nothing in section B has been played or simulated. I ran one script (a count over
`verb_table.yaml`) and opened the code at the places marked **C**. Everything marked **A** comes from this session's
earlier audits and probe outputs, read and not re-run.

**Not verified.**

- Whether days run short for anyone; journeys, orders, long work and sittings in days; more than one season.
- Whether computer characters choose sensibly when a journey has a cost.
- How often any card line would be crossed, and how often a major trouble starts in a season. The second sets how
  long a game lasts: at a chance of 0.3 a season, two quiet seasons take about 3.5 seasons to arrive; at 0.5, six
  (arithmetic from part 10, not run).
- How often regimes and eras turn relative to each other (the note in section A).
- That "under you" matches the eligibility of `issue` and `order_unit` verb by verb; the per-verb split of small
  things and meetings; which of part 2 §6's rows survive.
- Whether verbs exist for a petitioners' assembly; how a treaty that counts would be carried; whether a
  holder's faction at a past moment can always be recovered from the record, the dead included.
- That the office weight can stand for "what the government asks": it covers any faction's office (audit of part
  11, item 6).
- Feuds without end under B6; nothing has been run with any grade in place.
- `04` Part D rows, A-21, A-63, A-64, A-81, `ED-FA-0058`, `ED-FA-0080`, `ED-IN-0517` and `ED-IN-0352` were taken
  from the parts and the neighbouring proposals that cite them, not opened in the ledgers.
- PR #772's design files beyond its head, and the next-plan draft beyond its stage list, were not read in full.
- GD-2 and GD-3 (canon) were read. GD-3 (neglected territories breed a new faction) bears on waiting out an
  ending, and has no code; it was not worked into the design.

---

## E. The check of this part, item by item

| # | the check said | done |
|---|---|---|
| 1 | "sentenced is not still held" reverses what Jordan agreed | fixed: question 2, in the check's three-way wording; until answered B4 reads it the recommended way (held unless both sides accepted the sentence) |
| 2 | the ending can fail to fire for ever | fixed: B5 uses the check's wording, with no "then becomes" |
| 3 | one cell merges separate troubles | fixed: a strife is one matter; durations and closings per matter; a war sits in the realm's row |
| 4 | one refusal could block the ending | fixed: "major" lists the kinds; each column names what ends it |
| 5 | a friendly garrison reads as war | fixed: "without the holder's leave; a treaty is leave"; today's code test noted as wider (opened at `_occupation_opens`) |
| 6 | the extinction rule rewards extermination | narrowed to no heir, successor or faction; under "say if wrong" with its cost. Not removed: without it a quarrel with the dead blocks the ending for ever |
| 7 | the winter-roads fact was wrong | fixed in A, B1 and C6: a proposal, no value exists (`season_terms` reopened) |
| 8 | three limits presented as repairs | fixed: two under "say if wrong" with costs, "slowed" not "closed"; treaties are question 3; C13 corrected on orders |
| 9 | another major trouble ending a peace | kept, hardships excluded, under "say if wrong" |
| 10 | the turbulent era was lost | fixed: a peace with many changes of ruler is named change; naming only |
| 11 | start state | fixed: B5, first bullet |
| 12 | stage one has no strife | fixed: B3, read from today's strands and marked |
| 13 | "never stored" against "written once" | fixed: B4 says only hardships are written, from step 3, and that saved runs differ |
| 14 | no speed for letters or riders | fixed: starting values in B1, marked proposed |
| 15 | no step builds the treaty | fixed: B7 step 7 |
| 16 | small things: decline, the other's day, callers | fixed: B1 |
| 17 | "set to zero" misreads the table | fixed: present values (`steps:` reopened; `aggrieved` at 2 taken from the check) |
| 18 | B not self-contained | fixed: all 75 verbs by how they reach in B2; "major" defined in B4 |
| dropped | a petition kept waiting intensifies | restored in B1, "kept underneath" |
| dropped | Altonia and soldiering | named in B4 as having no column and no part in the ending |
| A | "reader", "form", "treaty of submission"; hunger; "seven troubles"; one page | A rewritten: the terms replaced by plain words, the figure restated from the two probed worlds, hunger removed from what the ending sees |
