# Valoria workplan v19, part 1: the page for Jordan, the waves and the cards

## Status: PROPOSED 2026-12-26. Not adopted. One critic reads it before Jordan does. Resolves nothing at runtime (CLAUDE.md §0.05).
## Lane: IN, covering all nine lanes. On adoption it is the one active plan for every lane and replaces v17; the unmerged v18 (pull request 893) is material only.
## Parts: this file · `_part2` rules, the first readings and the first wave · `_part3` the chains · `_part4` strife, the deck, battle and the seat · `_part5` long play, the nine, tidying and records · `_part6` where every known issue about the game went · `_part7` the same for tools, tidiness, records and what earlier plans left.

Written against `main` at `303638db`. Sources: the collected state (`open_rulings/state/` on branch
`claude/state-for-v19-1798319027`), the forty-two decisions taken on Jordan's behalf and the critic's verdict on them
(`open_rulings/decisions/` on `claude/open-rulings-1798319027`), and the strife and deck content (`open_rulings/content/`,
same branch). Neither branch is merged; this plan quotes what it needs from them.

Words used throughout. A **card** is one piece of work with one owner. A **wave** is a group of cards built side by
side and closed together. A **world** is the game started from one seed; "world 0" is seed 0. A **stored result** is a
number the tests keep to notice change (a world's fingerprint, a table of expected outcomes). **Row ids** such as
`WAR-006` name a row of `open_rulings/state/issues/`; `A1` to `D15` name the decisions; `V1` and `V2` are the two
checks made by running the game.

---

## 1. For Jordan

### What the game will do afterwards that it does not do now

Today the game runs, repeats exactly from a seed and breaks none of its own rules, and very little in it leads to the
next thing. Four waves change that, in this order.

**After the first wave, what is measured can be believed.** Nine faults spoil every reading taken after them, so they
go first. People stop throwing away their own aims to use up their letters (today about half of all aims are gone
after one season). A town is no longer "occupied", and open to seizure or burning in peacetime, because one member of
another house lives there. An agreement that is accepted is in force. A case names the court that will hear it. A
starving crowd knows that it is itself hungry. Two hundred soldiers no longer take ten thousand farmers off the
fields. A war passes to the heir of whoever declared it instead of standing open for ever. Two equal armies fight an
even battle whichever is handed to the battle first, and three thousand men do not win by being cut into six units.
Rulers stop offering only homage: the kind of agreement, challenge or decree is chosen for a reason, and never by its
place in a list.

**After the second wave, things lead to the next thing.** One card owns each whole chain, from its beginning to its
end:
- a hungry town asks for the one thing that would help, and its lord grants, refuses or stays silent, and is heard to;
- a town refused may stop answering its lord, or rise; a rising is won, put down or bought off, and ends;
- a wrong goes to a court on a named day, everyone concerned is told, the accuser speaks, and the sentence fits the charge;
- a plot ends in a motion to take a post away, voted on a named day; a king can be called to account the same way;
- a war names what it wants, is fought by armies against towns that defend themselves, and ends in a peace on paper;
- after a death, a defeat or a lost town, the heirs, the beaten and the lord are told and have something to do about it.

Around those: lords can feed armies abroad, land that is worked keeps itself, wounds mend a step a season, people
join houses by asking, new people of name are raised to empty posts, what people want for themselves counts, and the
player is offered what their character believes they can do and told what was short when refused.

**After the third wave, the world has troubles of its own and they end.** Each world opens with one old quarrel.
Weather, sickness, torn ground and foreign envoys arrive as cards nobody in the realm causes. An unanswered wrong and
a fresh outrage together prompt somebody to act; a grant taken back is answered; the person talked about hears of it;
soldiers kept too long ask to go home. Battles end because nobody fresh is left to put in front, and commanders send
in reserves. The player starts from a page showing the place they are in, what waits on them, what calls for them and
what they want; what people say can be read, and the chronicle names places and people. Every ending is told from
where the person stands.

**After the fourth wave, we know how a long game goes.** Nobody has yet run past the fourth season with everyone
acting. Section 5 says how and when that will be seen. The nine requirements are read again, and the plan's own test
(section 2) is played.

### What is asked of you

1. **Adoption.** A yes or no to this plan once the critic has read it. On yes, v17 is retired in the same commit.
2. **One word at each of four points** (section 4). The first wave changes results you have seen: which towns fall on
   day 1, who wins which battle, how hungry the realm is, which agreements exist. Every re-recording of stored results
   is gathered at the end of a wave and shown to you as a short page of before and after. Nothing is re-recorded
   without your word.
3. **Nothing else is required.** The critic found no question that only you can answer. The forty-two decisions stand
   until you reverse one. Section 6 lists the few whose reversal would change the game most, and the values that were
   guessed and are yours to correct.
4. **One thing to hear before it happens.** An older instruction (ED-IN-0413) says the threadwork acts are deleted
   when the nine requirements are counted, unless revived; a later one (ED-IN-0515) keeps them as yours. This plan
   deletes nothing of threadwork. The last card asks you before the count is taken.

---

## 2. What success is

**First measure, in a player's terms.** A person who has not seen the code is seated as someone with a small office
in a town with several named people, plays one season from the page, and can then say: what they tried, what came of
it, and why it failed where it failed. Over the following seasons, without being told where to look, they can point to
one thing another person did *because of* what was done to them, and to one trouble that began and one that ended.
The same three things are read from the record of three worlds with nobody playing.

Each part has a reading that says "not yet" today:
- *forms a plan and carries it out*: the offer shows only what the character believes possible (card OFFERS);
- *can read why it failed*: no refusal reaches a player without what was short (OFFERS; today a refusal is an event name);
- *other people answer what was done to them*: the share of acts that follow from another person's act, read by the
  measure built on card MEASURE (today between 0 and 36 in 100 for four leading people, `CHO-007`);
- *troubles begin and end*: every kind of major trouble begins at least once and ends at least once in twelve seasons
  (today none ends, `WLD-032`).

**Second measure: the nine requirements** in `engine/season/requirements.yaml`, read by running their own conditions
(today 3 met, 5 partial, 1 not met, on readings typed in on 18 December). They describe an engine and not a game, so
they come second.

**No card closes because code exists.** A card closes on a run in which the thing happened, beside the same run with
the card's change removed, read first on the unchanged tree where it must say "not yet". A card whose reading does not
move stays open or is renamed to say it did not deliver.

---

## 3. The waves and the cards, in order

Sessions are build sessions working at once. Every build session runs `methodology-execute` on its card and ends in
one `methodology-close`; the review inside that close is the card's one review. At the end of each wave one reader
follows each chain by hand on the merged tree before the stored results are shown to Jordan. Part 2 has the rules.

| wave | what it is for | cards | build sessions at once | closes with |
|---|---|---|---|---|
| 0 | be ready to measure | 5 | 3, and the coordinator | first readings on the unchanged tree |
| 1 | the nine faults that spoil measurement | 11 | 8 | point 1: Jordan's word on stored results |
| 2 | the chains | 18 | 12 | point 2 |
| 3 | strife, the deck, battle, the seat | 23 | 12 | point 3 |
| 4 | long play, the nine, tidying | 8 | 6 | point 4, and the plan's own test |

A card further down a track is built by the same session after the one above it. "Waits for" names cards only.

### Wave 0: be ready to measure

| card | what it does | waits for |
|---|---|---|
| LEDGER | allocates every ledger id the waves will cite, before any session starts; confirms the sixty-five unrecorded rulings are in the ledgers; closes pull requests 863 and 893 | adoption |
| SPEED | lands the season-speed work already in hand, with an identical fingerprint | nothing |
| TESTS | lands the test thinning already in hand and names the 28 failures on `main` | nothing |
| MEASURE | one tool that plays an act to a success and to a failure in two copies of a saved world and reports what changed for the next act; and one that runs the same world with a single row removed | nothing |
| FIRST LONG RUN | twelve seasons, three worlds, everyone acting, on the tree as it stands, with the eight readings of a healthy long game | SPEED |

### Wave 1: the nine faults

| track | card | what a player would notice | waits for |
|---|---|---|---|
| choosing | AIMS | people keep what they want past the first season | nothing |
| choosing | FORMS | rulers offer peace, tribute and surrender where each makes sense; duels are usually to first blood; a decree says something | AIMS |
| towns | OCCUPATION | no town is taken or burned in peacetime because of who lives there | nothing |
| papers | AGREEMENTS | an agreement handed over and accepted binds both | nothing |
| papers | COURT NAMED | a case says which court will hear it | AGREEMENTS (same file) |
| food | HEADCOUNT | a town loses to its fields the men it sent and no more | nothing |
| food | OWN HUNGER | a starving town can ask, and can rise; a fed one does not | HEADCOUNT (same file) |
| war record | WAR'S HEIRS | a war passes to the heir of the seat and can close | nothing |
| battle | EVEN SIDES | two equal armies are an even fight whichever is read first | nothing |
| battle | UNIT SIZE | the same men in more units do not win by it; a unit still breaks of its losses between 15 and 30 in 100 | EVEN SIDES |
| readers | SECOND READING | every wave-0 reading taken again on the merged tree, and the page for point 1 | all of the above |

EVEN SIDES and UNIT SIZE wait for the amendment to decision A on the two battle faults; their cards in part 2 are
written to be replaced by it.

### Wave 2: the chains

| track | card | the chain or repair | waits for |
|---|---|---|---|
| petitions | PLEA | **hunger, to a petition, to an answer or a refusal** | OWN HUNGER |
| petitions | RISING | **a grievance, to a refusal or a rising, to its ending** | PLEA, LEVY |
| courts | COURT | **a wrong, to a court, to a sentence** | COURT NAMED |
| power | MOTION | **a plot, to a motion**; a king called to account | COURT, SUCCESSION |
| war | WAR AND PEACE | **a war, to its aim, its peace and its paper** | FORMS, AGREEMENTS, WAR'S HEIRS, TOWN WALLS |
| aftermath | NEWS | what is announced travels by rider and everyone in the town hears it; a word in passing | nothing |
| aftermath | AFTERMATH | **a death, a defeat or a lost town, to what the victims and their lord do next** | NEWS, SUCCESSION, WOUNDS |
| stores | LEVY | a lord can take grain from their own towns | HEADCOUNT |
| stores | SUPPLY | an army abroad eats from its lord's stores, and goes home unfed | LEVY, FIELDS, TOWN WALLS |
| land | FIELDS | worked land keeps itself; storms take a fifth and are mended; towns grow on a year's store | HEADCOUNT |
| field | TOWN WALLS | every held town is defended by its own people; a person of name is one fighter; a march needs men; armies are written into the world | OCCUPATION, UNIT SIZE |
| field | ROAD AND HOME | armies that meet on a road fight there; a beaten army goes home; only those who serve are marched | TOWN WALLS |
| bodies | WOUNDS | a wound mends a step a season; the beaten may be taken prisoner and held by the winner; an agreed duel never kills | nothing |
| houses | SUCCESSION | news of an empty seat reaches everyone; lands follow the seat; a house's officers contend for an heirless seat | nothing |
| houses | JOINING | a person joins a house by asking its head; an empty post can be filled by raising someone new | SUCCESSION |
| deeds | OWN DEED | a deed belongs to whoever did it; losing leaves a mark; a ruler's own people come first for posts | nothing |
| deeds | WANTS | each person's own want is about the right person or place, and takes the first turn of their season | OWN DEED, AIMS |
| seat | OFFERS | the list shows what the character believes they can do; every refusal says what was short | FORMS |

### Wave 3: strife, the deck, battle, the seat

| track | card | what it adds | waits for |
|---|---|---|---|
| prompts | STRAWS | the last straw; an answer to a broken grant; the person spoken of; soldiers kept too long; sabotage | RISING |
| orders | ORDERS | **an order, to its being obeyed, refused or ignored, to what follows** | RISING, FORMS |
| orders | SWITCHES | the four settings shipped off are each turned on or deleted, and the rest of what ships off with them | ORDERS, AIMS, RESERVES, FORMS |
| deck | QUARRELS | each world opens with one of nine old quarrels | PLEA |
| deck | DRAW | the card is chosen before its place, and a fallen card rests | nothing |
| deck | SITES | cards that harm fields, harbours and landings; three new conditions; a sealed paper from outside | DRAW, FIELDS |
| deck | ROADS | a card can lengthen journeys for a season | DRAW |
| deck | TORN GROUND | torn ground spreads, and those who have stood in two torn places, or hold an instruction, are prompted | SITES |
| battle | RESERVES | at each lull every commander may send in a reserve, relieve, press or withdraw | UNIT SIZE |
| battle | GROUND | armies open 240 metres apart; the broken leave or are taken | RESERVES |
| battle | FRONT | a unit has one front; men turn to meet an attack | GROUND |
| battle | RANKS | the fallen are replaced from behind; idle men close round; units relieve one another; losses fitted for good | FRONT |
| battle | ARMS | the armour table is mended; the roster's open questions | WOUNDS |
| battle | DUELS | a decided duel closes its quarrel; the odds shown tell the danger; challenges close rightly | ARMS, FORMS |
| seat | PAGE | the first screen's data: the place, who is there as the character knows, three lists, the plan | OFFERS, NEWS |
| seat | WORDS | what people say can be read; the chronicle names places and people and follows what led to what | nothing |
| seat | ENDING | every ending told from where the person stands; the realm can empty; burning towns no longer shortens the way to peace | WAR AND PEACE |
| talk | ARGUMENT | winning an argument moves the listener on the thing argued; odds believed differ by who speaks | OWN DEED |
| talk | TELLING | a telling carries something new, is passed on, and weakens as it goes | ARGUMENT, NEWS |
| talk | INQUIRY | **an inquiry, to an accusation**: crimes are reported, suspects found, a lie can be caught | COURT |
| talk | FORGERY | forging has a use and a cost | INQUIRY |
| goods | BUILDING | new building plans can be drawn; a razed town can be founded again | FIELDS |
| goods | GOODS | workshops are supplied and arms usable; goods with no use are cut | FIELDS |

### Wave 4: long play, the nine, tidying

| card | what it does | waits for |
|---|---|---|
| MEMORY | when a deed is forgotten the opinion it left stays; old deeds that touched nobody go first | wave 3 |
| LONG PLAY | the long run again, with the eight readings; names each fault it finds as a card for the next plan | wave 3 |
| THE NINE | the nine requirements read by running them; conditions that do not measure their sentence are put to Jordan | wave 3 |
| SEASON TIDY | tidiness rows of the season's code not already taken by the card that owns the file | wave 3 |
| BATTLE TIDY | the same for battle and duel code | RANKS |
| TOOLS | tool and test rows that outlive the thinning; the export for Godot; saving | TESTS |
| RECORDS | record-keeping rows: stale comments, ledger rows that say the wrong thing, retired files | wave 3 |
| LAST WORD | the plan's own test is played; Jordan hears about threadwork before the count; what is unbuilt is carried by name | all |

**Sixty-five cards.** Each is written out in parts 2 to 5 with: what a player would notice; the one run that shows it and
its control; the files it owns; what it waits for; what would show it wrong; the row ids it closes; its size.

---

## 4. Side by side, and the four points

**Who owns what.** No two open cards own one file, with five exceptions that every wave must share because nearly
every rule of the season passes through them: `queries/world_q.py`, `rosters.yaml`, `verb_table.yaml`,
`decision/options.py` and `data/fixtures.py` (all under `engine/season/`). In those five a card owns named functions
or named rows, listed on the card, and nothing else in the file. Two cards that need the same function are on one
track and are built one after the other by one session.

**Order of landing in the five shared files.** Within a wave, cards land in the order of the tables above, top to
bottom. A session whose turn has not come merges `main` and re-runs its one reading before it asks to land. Generated
files (`sim_params.json`, `season_registries.json`) are never merged by hand: take either side and re-derive.

**Why no more than twelve at once.** Workplan v16 ran 26 lines of work side by side; replayed afterwards, 135 of its 245 merges into `main` conflicted. Twelve sessions on separate tracks, landing in a named order, is the most this plan asks for.

**Who reviews.** The build session's one close is the review of its card. The coordinator merges on the card's block
of evidence (part 2) and reads no CI. At the end of a wave, one reader per chain follows that chain by hand on the
merged tree, from its first event to its last, in three worlds; a second reader takes every wave-0 reading again. That
is the whole of review: no audit of the fixes, no second round.

**The four points.** Stored results are re-recorded only here, once per wave, never inside a card.

| point | after | what Jordan is shown | then |
|---|---|---|---|
| 1 | wave 1 | one page: for each of the nine faults, the reading before and after in three worlds; which stored results would move and by which card | on his word, one commit re-records them |
| 2 | wave 2 | each chain as it now runs in one world, told in sentences, with its counts in three | the same |
| 3 | wave 3 | the quarrels and cards that fell in three worlds and what was done about them; battles at the bar decision A set | the same |
| 4 | wave 4 | the long run; the nine; the plan's own test as played | the same, and the next plan |

Between points a card that moves a stored result says so in its evidence and leaves the old value in place; tests that
read it are listed as "moved by this card", not repaired.

---

## 5. Long play: how it will be seen, and when

Nobody has run past season 4 with everyone acting. On `main` a season takes about two minutes of processor time in the
first season, five in the second and nearly ten in the third, and keeps growing; twelve seasons of three worlds would
take most of a day. The speed work in hand (card SPEED) brings four seasons from 90, 178, 285 and 488 seconds to 49,
88, 118 and 148 with identical results. At that rate twelve seasons of one world take about three quarters of an
hour, and three worlds a little over two hours on one machine.

So: **the first long run is made in wave 0**, as soon as SPEED lands, on the game as it stands, by a reader session
that does nothing else. It is expected to read badly, and that reading is the "not yet" for everything after. **It is
made again at each of the four points**, on the merged tree, by the same reader, started when the last card of the
wave lands so that it is finished when the page for Jordan is written. Each run reports the eight readings decision B7
set (people, land, hunger, the way back, the cast, troubles that begin and end, acts that answer great events,
sameness), the time each season took, and how much each person remembers. If a wave makes the run too slow to finish
in an afternoon, that is reported at the point as a fault of the wave, and card MEMORY moves forward.

---

## 6. What Jordan may wish to reverse or correct

Nothing below blocks a card. Each is built as decided and marked where it lands.

**Decisions whose reversal would change the game most.**

| decision | as it stands | what the other choice would mean in play |
|---|---|---|
| A2 | a battle never kills a person of name (your ruling ED-898, kept); the beaten may be taken prisoner | if battles may kill, wars remove rulers and heirs matter far more |
| B2 with the critic's cure | a town that refuses its lord is slow and safe, a riot quick and risky; a province is lost by refusal only when all its towns have refused two full seasons unanswered | if refusal alone loses a province at once, no town would ever riot |
| C4 | new people of name appear only when someone with the right to fill a post raises them, to at most 94 | if nobody new may appear, the cast only shrinks and posts stand empty |
| C5 | Parliament may vote to unseat a king and the Church must agree; no second roll after | if the last step is also drawn, a king is almost never removed |
| A11 | only a power's head takes it to war; a lord refused may ride on his own quarrel | if any lord may declare, wars open as they do today, ten in the first season |
| the coordinator's point 3 | no town makes its own ruler unasked; "let us elect our mayor" is something a lord may grant | if towns may raise rulers, common people gain a road to power the setting has not had |
| D4 | public news travels at a rider's pace | if it is instant, a stranger hears of a dismissal before the person dismissed |

**Values that were guessed and are yours to correct**, each marked `[ASSUMPTION; Jordan to correct]` on its card: what
a storm takes (a fifth); the harvest (48 grain, to be found again once armies eat); one townsman in ten on the walls;
the weight of a person's own want (between office and a fresh wrong); three deaths in ten of those beaten down in an
arrest; five seasons' rest for a fallen card; the persons or places written in for the seventeen wants that name
nobody; the armies each power starts with; the ages and names drafted for the cast.

**The grain levy.** The critic asked where the rule came from that a lord needs a council's leave to take grain, which
no council ever gives. It came from a plan's assumption, marked in the code for you to correct; no ruling of yours
asks for it (part 3, section 3). Card LEVY lets a lord take from their own towns without leave. If you would rather
every levy were voted by a council, that is the other road, and it makes a different game: say so before wave 2.
