# The season and time, part 10: era, regime, strife, arc, story

## Status: PROPOSED, NOT RATIFIED. Reference only.

Adjudication of 2026-12-24, asked for by Jordan, with one round of audit on facts and on reasoning applied. The
revision was not audited again. Nothing here was built.

**Answered 2026-12-24** (part 2, R25 to R28): smaller spans hold harder; a regime is the government; the other two as
recommended. So what is said below about arcs, stories and eras influencing nothing is replaced by part 11, and the
questions on the first page are closed.

---

## For Jordan: one page

**What I recommend.**

- The five words are five sizes of the same record of what happened: how long, and how many people. They are
  not boxes inside boxes. A person's arc can run through two regimes; a regime can run from an era of war into
  an era of peace.
- Era, arc and story are only ever read afterwards. They never change what anyone chooses or how likely
  anything is. Strife and regime do, because they are facts standing now: a war that is on, a law in force.
  Strife is the widest point, as in your diamond.
- An era ends when the big troubles of the realm are resolved and the peace has then held for a set time. So
  nobody, in the game or playing it, knows an era has ended until afterwards. While it runs people know its
  troubles ("the war"); its name (peace, war, change) is settled when it closes.
- The game ends when someone controls the peninsula, by force or by treaty, **and** peace has then held for the
  set time counted from the day control was complete. Control and peace are kept as two separate readings,
  never one score.
- The "crazy vectorized system" can be much smaller than it sounds: one table, worked out fresh whenever it is
  needed, with **a row for each place and a column for each kind of trouble** (hunger, a contested seat, war,
  petitions nobody answered, a quarrel over creed or caste). Each cell says yes or no, who, and since when.
  That one table calls the strife cards, tells the player what still stands in the way, and decides the ending.
- A strife card is not drawn by lot. It is called when a trouble in a place has gone past a stated line. It
  gives the person with the right seat a reason to call a gathering, tells the people concerned, and stops
  there. Who comes, what they say and how it comes out are theirs, and the dice are rolled inside the gathering
  as they are now.
- Before any of that is worth building, three plainer things are missing: acts do not record what prompted
  them; a failed harvest or bad weather gives nobody a reason to do anything; and troubles start but almost
  never finish.

**What it would feel like to play.** You are a miller. Three towns nearby went short in spring and again in
autumn. People petitioned the lord and heard nothing. You are told a court day has been called at the market
town, and why: "three of five towns went short, spring and autumn". You can go, send word, or stay away, and
staying away is remembered. At the court the lord's man loses the argument; grain is moved. Years later your
record calls those "the hungry years", and you find the war you thought was still on had ended two seasons
before the news reached you. If you are the one trying to rule the peninsula, a screen shows two lists side by
side: what you hold, and what still stands between the realm and peace, with how many quiet seasons have been
counted. Taking the last town does not end the game. Keeping the peace afterwards does.

**Three questions that are yours.**

1. **Which thing keeps the word "regime"?** You have used it for two things. Earlier (A-82, A-83, A-94): the
   people who think alike on caste, religion, politics, Altonia and soldiering, and feel pressure to act alike.
   This week (R5): the government, which ends when the form of rule changes or another faction takes the realm's
   seat. They cannot be one thing: a ruler who converts changes the first and not the second. *If the word stays
   with the like-minded group,* the second of your five spans needs another word, and it has no clear start or
   end, because such groups have blurred edges. *If the word goes to the government,* your five spans work as
   written, and the like-minded group needs a word of your choosing; everything already built for it keeps
   working. *I recommend the government,* because the five are spans in time and only the government has dates.
2. **What counts as a trouble being resolved?** Three cases the rule must decide. A quarrel over creed that is
   settled by a law both sides keep, though nobody changed their mind. A war that simply goes quiet with no
   peace made. A peace kept only by fear. *If only changed minds count,* two creeds living quietly under a kept
   edict would block the ending for ever. *If going quiet counts,* a player can win by waiting. *I recommend:*
   a trouble is resolved when an act ends it (a treaty, a surrender, a pardon, a ruling, an inheritance) and
   nothing from it is still held open; a kept law counts, whatever people feel; going quiet does not count
   toward the ending, though the trouble may drop off people's minds.
3. **Once peace has held the needed time, does the game end for certain?** Today the ending is rolled once its
   condition is met, so a finished peace could fail to end the game by luck. *I recommend it ends for certain:*
   the waiting already supplies the uncertainty.

**One more, from your own words, added after the audits.** You put the five "from the biggest scale and gentlest
harness down". This report gives arcs and stories no hold on anyone, which would make their hold the gentlest of
all, not the tightest. Did you mean that the smaller the span, the harder it holds the people in it? *If yes,*
arcs and stories must weigh on their people's choices more than an era does, and that part of this report has to
be reworked. *If you meant only that the big ones force nothing,* it stands. No recommendation yet.

**Settled without you, say if wrong.** The time peace must hold starts at 2 seasons, canon's own figure (GD-1),
and is adjustable. If someone other than the player unites the peninsula and keeps the peace, the game ends
(GD-1: all factions share one win path); how the player's own part is judged is not designed here. A-84 and
A-86 are replaced by what you said this week and should be recorded so.

---

## Detail

Paths are under `engine/season/` unless they start elsewhere. `world_q` is `queries/world_q.py`. Marks on a
claim: **R** ruled by Jordan, **C** checked in the code by me, **A** taken from a second reader's run and not
re-run by the author, **I** inferred, **P** proposed. Anything described as happening in play that I did not run is
marked **not run**. Three words from the code: a *strand* is one connected trouble as the game reads it; a
*fold* is a value worked out by replaying the record; an *emitter* is the thing that writes a kind of event.

### 1. The rulings this rests on

R4 one form for all five spans; R5 what ends a regime; R6 rules are how a faction wants to choose; R16 regimes
turn over more often than eras; R17 the order is one of time and number of people; R18 a change of ruler starts
no new era; R19 an era needs major strife resolved and a period of stability; R20 an era is known by its
character; R21 the game ends by ushering in an era of peace and stability; R22 every state is read by that
trajectory, control and peace kept apart ("yes, correct"); R23 the ninety-day season (all in
`proposals/2026-12-23-season-time-model_part2.md` §2, **C**). Jordan on triggers and cards, verbatim: "we can
use thresholds and densities and saturations to trigger events/cards/occurrences/conditions"; "it's not chance
so much as what are the saturations/aggregates ... and consequently what kind of strife card is called upon to
coalesce and orchestrate activity". Also ruled 2026-12-24 ("Yes, yes and yes", recorded on PR #773): rulers may pardon
prisoners, the losing side may surrender, heirs may inherit a title.

**Replaced.** A-84 (an era ends on a death, a change of rule, a war breaking out, or a peace) and A-86 (a
ruler's conversion ends the era), `proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md:115,117`
(**C**). R18 and R19 replace A-84 outright; that A-86 falls with it is an inference. The code still implements
A-84: an era is cut at every change in the standing of the realm's seat (holder, captivity, vacancy;
`world_q.py:10211`) and when a condition opens (`rosters.yaml:5436`) (**C**).

### 2. The five side by side

| | era | regime | strife | arc | story |
|---|---|---|---|---|---|
| Jordan's words | realm | factions, politics between factions | stressors that are demands or issues for factions and that impact settlements and characters | medium to long-term trajectory of a character or settlement | narrative sequencing of events |
| how long, how many | years; everyone in the realm | shorter than an era (R16); those under one government | seasons; a place or the parties to a matter | part of a life; one person or one settlement | a few acts to a few seasons; a handful of people |
| opens | when the last one closes | the form of rule changes or another faction takes the realm's seat (R5) | an opening kind of event (`world_q.py:9639`, **C**) | person: an aim of theirs first changes both them and the world (`harness/arc.py:9-17`, **C**). Settlement: the first trouble in its row of the table (**P**) | an act that others then act on |
| ends | major troubles resolved, then the quiet time (R19) | the same two events (R5) | an act that ends it with nothing from it still held (section 5) | death, or the aim met or dropped; for a settlement, never, it only turns | the event that closes its chain (`harness/chronicle.py:15-22`, **C**) |
| known when | only afterwards | at once | at once to those told; never to others | afterwards | link by link |
| named by | its character: peace, war, change (R20) | the faction and form | what it is over, and where | the person or place, and the aim or trouble | how it closed |
| read today by | courts, question order, the sheet, the chronicle | courts, as the form of rule in force (`world_q.py:10914`, **C**); no span reader (`harness/storybar.py:1028`, **C**) | question order, the border draw, courts | nothing in the game (`harness/arc.py:3`, **C**) | the sheet and chronicle, but named after its strife (`harness/chronicle.py:534`, **C**) |
| influences choices | no; its standing troubles do | yes: what is lawful, what a court demands | yes, the most | no | no |
| influences odds | no | in a court only | in a court and at a border crossing only | no | no |
| feeds | names for everything inside it | what a strife may lawfully do | regimes (who holds the seat), eras (what stands) | the cast of regimes and strifes | arcs and strifes |

On arcs: ED-IN-0225 (**R**, 2026-09-13, "Maybe we just ignore the arcs now") rules that an arc is given nothing
of its own to be stored in. Reading one afterwards, as here, keeps to that.

On seats and offices: a vacant or contested seat is itself a column of the table in section 4, and a seat is
what gives a person the right to call a gathering. An office is influenced through the cases and petitions that
reach it and through what its court may do; a faction only through the people who hold its seats.

### 3. What the game does today, and where it fails

**The season, in the order the code runs it** (`loop/driver.py`, all **C**).

| step | chance rolled | spans read | spans fed |
|---|---|---|---|
| calendar (`:350`) | none | none | none |
| the world's own step (`:351`; `loop/matter.py:61`): food, produce, exposure, weather spell | harvest, larder, illness | none | most of its events cite no cause or only their own previous one (`loop/matter.py:186,212,375`); hunger deaths do cite theirs (**A**: `matter.py:457,925`) |
| questions (`:276`, each pass) | none | strife: what is at stake for each person, to order their questions (`world_q.py:8738`; `data/fixtures.py:1305,1312`); this includes the troubles of the open era at the realm's size (**A**: `within_stamped`) | none |
| deliberate (`:368`; `loop/deliberate.py:149-154`) | the chooser's draw | strife as the person knows it, for the sheet only; `decision/choose.py` names no span | none |
| resolve (`:371`) | every contest, fight, field and proceeding | in a proceeding, the form of rule (`seam/wrappers/sigma.py:2657,2670`) and the era's conditions (`:2672`); at a border crossing, open troubles between the two factions (`world_q.py:3486`) | events |
| encounter (`:379`) | contests arising | none found (grep only) | events |
| the record (`:414`) | | | everything is re-read from here |
| witness (`:419`) | none | how far a hearer credits a teller of another persuasion (`loop/witness.py:322,685`) | what each person knows of a trouble |
| census, ending (`:423-428`) | the ending roll (`data/fixtures.py:857`) | none | none |

No step names, opens or closes a span. The chronicle is a test tool the loop never imports
(`harness/chronicle.py:11-12`). The player's surfaces are in `decision/sheet.py:411-580`.

**The ninety-day season (R23).** Spans need order and cause, not dates. What days add is that a gathering has
a date and a cost: calling one is a written piece (R1, R2), attending takes days and the road (R8, R23), and
being called is not one of your five (R11). [**I** from those rulings.]

**Where chance is rolled and what gathers it.**

| subsystem | returns | gathered today | not gathered |
|---|---|---|---|
| contests and courts (`modules.social_contest`) | a band, then writes (`arrangements.yaml:268-310`): regard, grievance, precedent, detention, ban, decree | strife, when the write is an arrest, a ban or a decree | a debate that moves only regard |
| personal combat (`modules.combat`) | a band, wounds, death | deaths, counted apart by the arc reader | a duel outside any trouble |
| mass battle (`modules.mass_battle`) | a band, losses, who holds | a march opens a strife | a field result does not conclude one in the game's own reading (**A**; only the test tool's finer reading can, `world_q.py:10065-10067`, **C**) |
| settlement and economy (`modules.settlements`; `loop/matter.py`) | stores, hunger | shortage: three reasons to act exist (`rosters.yaml:5691,5707,5715`: send help, petition, send a man, **C**); 22 petitions cited a change in stores by season three at seed 0 (**A**) | a failed harvest or bad weather as such |
| illness, wounds | sick, dead | a death that empties a seat | sickness in a place |
| border crossing (`world_q.py:3470-3486`) | tolerated or aggression | reads open troubles between the two factions; the realm-wide reading A-85 named is not built | |
| investigation, the thread verbs, travel, letters | not checked | not checked | not checked |

**What cannot be gathered at all today.**

1. An act does not record what its doer read. Applying the cause link removes every thread at seed 0 and all
   but one at seed 1 (`hole_register.yaml:9755`, **C** as quoted, not re-run).
2. Harvest and weather give nobody a reason to act (content proposal `00_head.md` §1, read from
   `origin/claude/hopeful-heisenberg-8v2k8d`).
3. Strands hold 83 of 1,578 acts over four seasons, 67 of them in one strand; arcs hold 24 (part 2 §7, quoted).
4. Troubles open and do not close: seven opened, none concluded in four seasons (content proposal
   `01_events_and_decks.md` §5, quoted).
5. A court's reading of the times is nearly constant. My run: no condition at build, civil war and occupation
   by the end of season one, `war` in court from then on (**C**, seed 0, one season). It reads every condition
   that stood at any point in the open era, ended ones included (`world_q.py:10938-10944`, **C**).
6. Reading whether two people are on compatible sides does not discriminate as shipped: it counts any belief
   above zero (`data/fixtures.py:1221`, **C**), and after one season 4,652 of 4,950 pairs read "against" (**A**).
7. The counts that exist are read by nothing in play: turmoil and Church influence, each a fold with named
   bands (`rosters.yaml:7108`; `world_q.py:5384`, **C**).

**The four concerns.**

- *Structuring.* Today one record is re-read; troubles link by shared subject, neighbouring place or doer
  (`world_q.py:9994`); an era is a scope over them (`world_q.py:9814`). It fails where the era is cut by who
  rules, regime has no span, and a story borrows its strife's name. Fix: section 5; let a story be the cause
  chain the chronicle already picks.
- *Emergence.* Today nothing fires a trouble; it is read off events. It fails on items 1, 2 and 4. Fix: causes,
  reasons to act on harvest and weather, and endings, before any card.
- *Legibility.* Today the sheet shows the times as the person believes them (`queries/person_q.py:3039`: they
  may still serve a dead king), their stories and a recap. It fails where era names are reigns
  (`telling.yaml`, "the reign of {holder}") and most acts belong to nothing. Fix: name eras by character;
  every card carries its reason.
- *Influence on choices and odds.* Choices: strife orders a person's questions within a tier, never across
  (`data/fixtures.py:1307-1312`). Odds: a proceeding's length, unrest and weight come from the times
  (`sigma.py:2453-2457`; `arrangements.yaml:246-258`); its standard of proof, what it admits and whether it is
  lawful come from the form of rule (`sigma.py:2443-2456`; `arrangements.yaml:242-245`); the border draw's pool
  rises with open troubles between the two factions. Ruled limit (**R**, ED-IN-0352 (3), with ED-IN-0408 (1)
  for the court and A-85 for the border): no other obstacle, pool or draw is touched. I recommend no third
  place. It fails on items 5 and 6, and A-83's pressure to act as the like-minded act reaches no choice (no
  reader found by grep).

### 4. The one table

**What it is (P, taken from the reasoning audit).** Worked out when read, never stored: a row per place
(settlement, territory, duchy, realm), a column per kind of trouble. Each cell: standing or not; who is in it;
since when. Jordan's three words, defined by it: a **threshold** is a line a count in one cell crosses; a
**density** is how many of a place's parts (its settlements, its seats) have the cell standing; a
**saturation** is how many columns stand at once in one place.

| column | read from, today | state |
|---|---|---|
| hunger | what people need against stores (`world_q.py:2454,2960`) | readable now; a past season's reading is not kept, so "two seasons running" needs each crossing written to the record (**A**) |
| petitions unanswered | each holder's own unanswered petitions (`world_q.py:8028`) | readable now, holder by holder |
| seat vacant or contested | vacancies (`world_q.py:5581`); the era's `contested` condition | readable now |
| war | war between two factions (`world_q.py:6923`); the era's conditions | readable now |
| occupation | the era's condition (`world_q.py:10357`) | readable now |
| a quarrel over creed | an open trouble whose subject is a creed | not readable: the kinds of strife are prose only; the compatibility reading fails as shipped (item 6) |
| a quarrel over caste | nothing | no data at all (`roster('castes')` is refused, **C**) |
| dues or orders refused | not checked | not checked |
| turmoil, Church influence | the two folds (`world_q.py:5384`) | computed, unused |

Of A-82's five matters: religion has data but no working reading; Altonia is a side people can hold but no
opposition to it is recorded (**A**); politics is readable for named people only, since cohorts have no faction
and no ambitions (**A**); caste and militarism have no data.

**The two readings (R22).** *Control* is the row's holder: who holds the place and under which faction
(`world_q.py:4312,4253`), with the largest holder's share across a region (`world_q.py:4146`). *Peace* is the
row's standing columns. They are shown side by side and never added. A conquest changes the holder and usually
opens columns; that is the tension Jordan confirmed.

**What I cut on the audit.** A matrix of every person against fifteen pursuits, weighted by rank or headcount.
Pursuits are lasting leanings, so that reading would be on in year one and year ten alike; rank-weighting
counts a king three times; and summing what people privately hold is allowed exactly once by the architecture
(`architecture/holonic_ARCHITECTURE.md:780-782`, **C**), for the persons counted "and for no one else". Wants
and ambitions enter the table through what people do: petition, refuse, leave, claim, march.

**Over time.** An aggregate is never a stored field (`architecture/meta/01_AXIOMS.md:327-331`, **C**). Jordan
has ruled that stored counts belong to the game (ED-IN-0343, **C**). The code already reconciles them: a count
is a fold of the record (`queries/clock.py`; `rosters.yaml:5501`, **C**). So the table is recomputed, and what
is written is each crossing, once, as an event, with a lower line for un-crossing so a reading that hovers does
not write every season (**P**).

**Cost, measured** (seed 0, 100 people of whom 54 are cohorts, 38 settlements, `PYTHONHASHSEED=0`, **C**): one
season 30.5 s; afterwards, troubles and eras 5.6 ms, need for every settlement 35 ms, hunger 44 ms, each
person's known troubles 13 ms in all. The table is tens of rows by under ten columns. Several hundred people
not measured.

### 5. Eras and the ending

**Major (P).** A named condition of the realm (civil war, foreign war, occupation, a contested realm seat,
schism, dearth; `rosters.yaml:5428`), or a trouble between holders of seats at the realm or a duchy. Not "any
trouble whose events happen to span two duchies", which is how the code places a strand today.

**Resolved (P, subject to question 2).** An act ends it, and nothing made *in that trouble* is still held: its
prisoners, its bans, its war. Today's test counts any restraint on any party as of today
(`world_q.py:10072-10096`, **C**), so a captain jailed for theft years later reopens a finished war. The
resolution is written to the record once. Pardon, surrender and inheritance (ruled, above) are three of the
acts that end a trouble without a killing; whether verbs for them exist was not checked.

**Stability.** Starts at 2 seasons (GD-1, `canon/04_game_design_constraints.md:27`, **C**: "sustained 2
consecutive seasons"), in configuration. A rough sum shows why it must be short and why endings must exist: if
a major trouble starts in a given season with chance p, the average wait for N quiet seasons in a row is
(1 − (1−p)^N) / (p(1−p)^N): about 3.5 seasons at p = 0.3 and N = 2, 10.5 at N = 4; at p = 0.5, 6 and 30 (**I**,
arithmetic, not run; p is not measured).

**Character (R20).** War or peace by what stood. "Change" only where neither names it: many changes of ruler
or regime with no war standing and no quiet stretch completed. Changes of ruler are counted inside the era,
not used to cut it.

**Known afterwards (I from R19).** The end is dated to the resolution and confirmed when the quiet time has
passed. People know troubles, not eras, which is how the code already has them believe
(`queries/person_q.py:3039`). So an era cannot influence anything; its standing troubles do, and the court
should read only those still standing (fixing item 5).

**The ending (R21, P).** Control complete, by holding or by treaty, **and** an era of peace confirmed after
it: the quiet count runs from the later of the day control last changed and the day the last major trouble was
resolved. Any major trouble resets it. A two-season dash for the last towns therefore cannot end the game on
the day of conquest, and the game still ends, as ruled, by ushering in an era of peace. Today the ending row
carries territory only, treaties have no carrier (`rosters.yaml:5503-5512`, **C**), and the ending is rolled
(`data/fixtures.py:857`). Caste cannot be part of the test until it has data; until then the ending ignores it
and the document must say so to the player.

**What the player sees.** Two lists: places held or bound by treaty; troubles still standing, by name and
place, as far as their character has heard, with quiet seasons counted of the number needed. Not a percentage.
The existing "near" report is a partial result of the ending roll, not progress (**A**), so it is not the
surface to build on.

### 6. Strife cards

**Chain.** R: the kind of card is read from state, not drawn. R (ED-IN-0517): event decks are wanted; that a
card never chooses or acts for a character is recorded there as an assumption, which I keep. R (strife master
R1): "Nothing is triggered." These fit in one sentence: a line crossed gives someone an occasion, never an
outcome.

| card (all P) | line, in plain units | who may call the gathering | what is on the table |
|---|---|---|---|
| relief hearing | a holder has N petitions over shortage unanswered for a season | that holder; failing that, the petitioners may hold their own assembly | the shortage |
| succession sitting | a seat vacant with two claimants | whoever the form of rule says confers it | the seat |
| parley | war between two factions, and each has lost a field | either head | terms |
| muster | a march declared against a place | its holder | defence |
| assize | cases waiting at a venue past N (`world_q.py:832`) | the venue's holder | the cases |

- *Only things done call a card:* petitions made, claims made, marches declared, cases filed. Never a count of
  what people privately feel.
- *Several lines crossed in one place:* one gathering at a time per place; call the one most in the way of the
  ending: the largest place first, then the longest standing. No draw.
- *Whom it tells:* those the usual news rules reach, with the reason as far as each can know it.
- *What stays each person's own:* whether to call it, attend, which side, what to say. Refusing to call it, or
  calling one that decides nothing, is a remembered wrong; people escalate from that by their own acts. There
  is no automatic step to a graver card.
- *How it stops repeating:* the wait attaches to the matter, not the place, and lapses if the cause is still
  there when the sitting is over.
- *One deck:* `tensions.yaml` widened, as the content proposal asks. Its loader refuses any firing condition on
  a card (file header, **C**), so the schema changes once.
- *How it feeds the five:* a story, because many people share one scene and one cause; a strife, because it
  gives the trouble an occasion to end; a regime, because seats lawfully change at sittings; an era, through
  resolutions; an arc, not at all, since a card never looks at one person.

### 7. Order and diamond

*The order at its strongest:* five sizes of one thing; zooming out, each is the plain summary of the one below.
*Attack:* as nesting it fails (an arc crosses regimes; a strife over the seat spans the regime change it
causes; a regime can outlast an era). R17 already says size, not containment. A larger span gives a smaller
one its name and its standing troubles, nothing else.

*The diamond at its strongest:* strife is the only span both made by individual acts and felt by people who did
none of them; regimes fall to it and eras are defined by it. *Attack:* if strife were the only source of
change, a quiet inheritance or election could change nothing, and it must be able to.

*Together:* size on one axis, breadth of influence on the other.

*The strongest case that spans should influence nothing:* a span is a reading made afterwards; if it feeds what
it reads, it makes its own evidence (war-time courts are harsher, harsh courts make grievance, grievance makes
war), the player cannot tell a person's doing from the times', and no instrument here can tell that loop from a
balance fault. *What survives it:* a name never influences anything; a fact standing now may, on choices; on
odds only in a court and at a border.

### 8. Carried forward (illustrations, not run)

**An era.** Quiet time 2.

| season | event | what can be said then |
|---|---|---|
| 1 | a rival claims the realm's seat | standing: contested seat |
| 3 | war between the two factions | standing: contested seat, civil war |
| 5 | the ruler is captured; a regent holds | a change of ruler, counted; same era |
| 6 | a truce; prisoners still held | paused, not resolved |
| 8 | the ruler pardons the last prisoners; the rival surrenders the claim | resolved; written once; quiet 0 of 2 |
| 9 | a tax rising in one territory, ended that season | not major; quiet 1 of 2 |
| 10 | | era of war confirmed closed, dated to season 8; the era since is so far one of peace |

**A line and its card.** One holder, five towns.

| season | state | card |
|---|---|---|
| 2 | bad harvest; three towns short; four petitions sent | none yet |
| 3 | petitions unanswered a full season: line crossed, written once | relief hearing: the holder may call it; residents told why |
| 4 | the holder does not call it; two families leave; a second petition goes to the duke | no new card; the refusal is remembered; the duke now has his own unanswered petition |
| 5 | the petitioners hold their own assembly; the holder attends; the argument goes against him; grain is moved | the matter's wait begins |
| 6 | four of five towns fed; un-crossing written | none |

**The table, one territory.**

| season | control | standing |
|---|---|---|
| 1 | the crown's man | nothing |
| 3 | the crown's man | hunger; petitions unanswered |
| 5 | a Church appointee, after the assembly | hunger ended; seat contested (the crown's man disputes it) |

Season 5 moved control and removed one trouble while opening another. A single score would say "better".

### 9. Build order, smallest first

1. Record what an act's doer read (`state/attribution.py`, the owner `hole_register.yaml:9755` names). Not
   investigated by me.
2. A reason to act on a failed harvest (one row in `rosters.yaml: occasion_answers`).
3. Endings: surrender, pardon, terms, relief. Emitters for `dearth` and `schism`.
4. Count how often each proposed line would be crossed, over several seeds, before choosing any line.
5. Re-cut the era; the court reads only what still stands; trouble-specific restraints.
6. The table as one reading; the first card (relief hearing); test it the content proposal's way: same seed
   with the row removed, 2 of 3 seeds, the hearing about that place, called by someone who held the fact, sat,
   absent in the control, and something it changed read later.
7. The ending: treaties' carrier, the quiet count, the two lists.

### 10. For the maintainers

The data for creed quarrels, caste and militarism. Whether verbs exist for pardon, surrender and a
petitioners' assembly. The un-crossing lines. Removing the reign rows from `telling.yaml`. Amending the strife
master's sentences on the era. Whether the like-minded group's compatibility reading moves to its existing
alternative setting (**A**: under it the pairs read 1,148 against, 2,598 unrecorded, 1,204 with). Whether a
war that breaks out turns an era of peace at once or after it has lasted the same count; I propose the latter
by symmetry with R19; it no longer bears on the ending.

### 11. Checked, inferred, not verified

**Checked by me:** every line marked **C**, opened at the line or at the definition of the named reader; the
rulings in part 2 §2; ED-IN-0225, 0316, 0343, 0352, 0408; A-82 to A-86, A-94; GD-1; the content proposal on the other
branch. One run: seed 0, one season.
**Taken from a second reader, not re-run:** everything marked **A**.
**Inferred:** everything marked **I**; that a Church holder of the realm's seat puts `theocracy` in force
(`world_q.py:10925`); that the encounter step reads no span.
**Not verified:** PR #773's record of the three rulings; investigation, the thread verbs, travel, letters, dues
and orders; the four-season figures at source; commit `245bd401d`; cost above 100 people; whether
`data/goals.py::expected` reaches any choice. Section 8 and the page for Jordan describe play that cannot
happen in today's code.
