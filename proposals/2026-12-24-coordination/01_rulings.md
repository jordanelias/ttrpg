# Jordan's rulings of 23 and 24 December 2026, collated from the open branches

## Status: WORKING RECORD. Reference only; ratifies nothing, decides nothing.

For the reconciliation stage named in `00_register.md`. It reports what the files say. Where a quote exists it is copied as
the file has it, typing errors included. Words marked "relayed" were recorded by a session other than the one Jordan typed in.
"Binds" is the collator's reading of which part of the game a ruling touches; it is not part of any ruling.

## Sources and keys

| key | branch (`origin/claude/…`) | head read | what was read |
|---|---|---|---|
| TM | `quirky-davinci-5ti0g2` | `e54c34d8` | `proposals/2026-12-23-season-time-model_part2.md` to `_part11.md` (parts 2, 9, 10, 11 closely; others scanned), `CLAUDE.md` diff |
| SI | `epic-allen-o75h44` | `552aa34e` | `proposals/2026-12-24-season-idea-adjudication.md`; `registers/editorial_ledger_fa.jsonl`, `_se.jsonl` |
| CN | `hopeful-heisenberg-8v2k8d` | `b20b500f` | `proposals/2026-12-23-content-and-events/` `00` to `04` read; `05` to `09` and `11` (added during collation) searched for rulings only: no new ruling of 23 or 24 December found there; `registers/editorial_ledger_in.jsonl`, `_wr.jsonl` |
| VD | `friendly-cannon-gku8qu` | `562c3a57` | `proposals/2026-12-23-verb-design/` (`00_head.md` in full, the others searched) |
| NP | `bold-gauss-sswsdx` | `292f6e57` | `proposals/2026-12-23-season-time-model.md`, `proposals/2026-12-24-next-plan.md`, ledger IN, `HANDOFF_IN.md` |
| REG | `ecstatic-meitner-s2rpsu` | `43f35e25` | `proposals/2026-12-24-coordination/00_register.md`, `CLAUDE.md` diff |

`TM part2 §8 (n)` is the numbered list of Jordan's words in that file. `TM part2 §2 Rn` is its ruling table.
Not read: `claude/verb-premise-check` (PR #770), any session transcript, any artifact. No ledger row dated 23 or 24 December
is on `main`.

---

## 1. The season: time and limits

### 1.1 Requirement and definitions (23 December)

All five items are in `registers/editorial_ledger_in.jsonl`, row `ED-IN-0516` (NP). Row status: `proposed`, `needs_jordan: true`. Binds: season loop, scene budget.

- **T1, requirement.** "Basically there needs to be a temporal container (a season) within which all actions resolve and events occur. There needs to be a way to allow for discrete sequences without time conflicts or duplication as well as a way to prevent spamming or repeating."
  Decides what the time model must meet. Also TM part2 §1.
- **T2, "doing a thing".** "I think 'doing a thing' means that the character has been involved in a *scene* where there's an interaction with another character (or more) that has consequences. Fieldwork can be its own scene/phase, which is where we can store all conversations."
  The row calls it a working definition.
- **T3, paperwork.** "paperwork such as filing petitions and other paperwork should not be counted in those three things that can be done. I think responding to individual petitions can be done in a sequential batch that also does not count. Paperwork doesn't have a cost, but we should still limit the number of paperwork you can produce/submit in a season so you can't spam it."
  The row reads it as restating `ED-IN-0360` (A-104) and adding petitions, batch answering and a cap.
- **T4, budget (open in the row).** "Basically your season budget should be taken up by important consequential encounters, which typically means that a subsystem has been called upon by a verb? Or it can be something that is a rolling series of events that you can respond to, but you have to spend blocks of time to do something? I'm not sure. But there are frameworks for how to handle time available across many precedents."
- **T5, days (open in the row).** "We can also consider that a season has x number of days, and we can budget events accordingly. Some are a single day, but a mustering of troops may be a week, a personal training could be a month, idk."

### 1.2 Ruled (TM part2 §2 and §8; TM part9 §1)

| # | plain statement | Jordan's words (TM part2 §8 item) | where | binds |
|---|---|---|---|---|
| R1 | An act done in writing takes no scene slot | "Yes, writing stays free, up to the paperwork cap" (4) | part2 §2 | verbs, scene budget |
| R2 | A person may start five written pieces a season; the first reply to a thing sent to them is free | "Yes, five you start, first replies free" (5) | part2 §2 | paperwork cap |
| R3 | A seat holder has extra slots, only for answering people who approach in person. Recorded as overruling `04` §A.3 row 15; amendment owed when built | "Yes, seat holders get extra answering slots" (7); earlier "Perhaps we can consider scene budget increases based upon rung, ie ruler of realm would have largest scene budget to accommodate" (2) | part2 §2 | scene budget, offices |
| R8 | Encounters and time both run out in a season | "Both." (22), to "What should run out in a season: your encounters, or your time?" | part2 §2; part7 | season loop |
| R9 | Something set in motion, such as a letter or a called court, may arrive later in the same season. `04`'s once-a-season calendar limit is owed an amendment | "1 Yes" (23), to "May something you set in motion, such as a letter or a called court, arrive later in the same season? ..." | part2 §2 | letters, sittings, calendar |
| R10 | The opening slate is a plan, not a commitment | "Plan" (26) | part2 §2; part9 §1; SI "Jordan's answers" | scheduling |
| R11 | Five is the cap on meetings and fights a person starts; those that come to you do not count | "yes" (26) | same | scene budget |
| R12 | An order may be given after the season opens (asked with: at a rider's pace) | "yes" (26) | same | orders |
| R13 | An order is something that goes to someone under you | "it goes to someone under you" (26) | same | orders, verb table |
| R14 | An architecture rule may be rewritten so the game counts in days (approval to amend, not to build) | "yes" (26) | same | Layer 1 |
| R15 | Changing a standing rule of a place or office you run (a toll, a law) takes no days and does not count against the five. No verb does this yet | "yes, that's what I meant by free" (27) | same | offices, settlements |
| R23 | The season of part9 §2 is the one to design around (ninety days, five and five, travel and long jobs use days, free orders to people under you); day lengths stay adjustable; building waits on an adopted plan | "4 Yes" (45), to "Is the time session's season the one you want to design around? ... I recommend yes, keeping the day lengths adjustable, since nobody has tested whether players run short." | part2 §2; part9 §1; SI "Later the same day" | season loop |

The full run of R10 to R14, verbatim (26): "Plan, yes, yes, it goes to someone under you, yes", answering in order: plan or commitment; cap of five on meetings and fights you start; order after the season opens; what makes an order; approve the architecture rewrite.

On R15, TM part2 §8 (27) and SI record that the earlier wording "changing your own seat" drew "yes, changing your own seat is free", then that it was "confusing and not intuitive and therefore a premise issue". The phrase is not to be used.

### 1.3 Positions, ideas and directions not numbered as rulings

| words | standing as recorded | where |
|---|---|---|
| "I think proposing a refused scene shouldn't cost a slot" (3) | position "taken as standing"; recorded as overturning A-62 | TM part2 §2, §8 |
| "Slot versus days seem to be mutually exclusive to me. Have Opus interrogate ..." (13) | stated direction; recorded as replaced by R8 | TM part2 §3 |
| "no" (14), to "Is a slot spent on anything you do in person, alone or with someone, however minor, with no days at all?" | [ASSUMPTION in file: minor things are free] | TM part2 §3, §5 |
| "2 I think it should be days-based with travel accounted for. I think the count-based cap should be for administrative verbs that are not orders like petitioning, etc" (24), asked "Does answering an event that arrives mid-season use up an encounter?" | "position ('I think')"; R14 and R23 rest on the days half | TM part2 §2; part9 §1 |
| The season idea (25), "hm. this is hard." : "(1) there is a cap on the amount of paperwork ... (2) verbs that call forward interactions/events that are processed by subsystems cost days of time (3) verbs that are administration or orders are queued for processing at season start ... a starting slate ... then there's a reconciliation phase ... so you can do all of your faction and settlement management without eating up any time/slots, but it gets executed/performed throughout the season in probabilistic propagation if fiat isn't reasonable ..." and "it needs to be a blend of crusader kings and romance of the three kingdoms? or the game is just continuous running but gets broken into season chunks for accounting?" | "an idea, not a ruling". Full text there | TM part2 §8 (25); adjudicated in SI (status PROPOSED) |

---

## 2. Era, regime, strife, arc, story, and the ending

Binds: chronicle readers, era cut, courts, strife, ending.

| # | plain statement | Jordan's words | where |
|---|---|---|---|
| R4 | All five share one span form; regime becomes a span; story is its own span. All five are temporal | "Yes, add regime; one common span form for all five." (9); "Remember that era regime strife arc story are ALL temporal as the legibility of aggregates of character(s) and events within contexts" (8) | TM part2 §2; part11 §2 |
| R5 | A regime ends when the form of rule changes or another faction takes the realm's seat | "Yes, that rule for ending a regime matches. Note that it can be held as a dynamic rule set so that rules can evolve over time, but there is internal resistance and \"precedent\" for acting in a way contrary to a presumed rule but enough actions over time could change the rule maybe" (10) | TM part2 §2 |
| R6 | Rules are how a faction wants to choose, operate and decide | "Rules are how a faction wants to choose and operate and decide" (11). Changing rules: "Tentative for that now, ..." (12) | TM part2 §2, §3 |
| R16 | Regimes turn over more often than eras | "yes, regimes turn over more frequently than eras. that is obvious" (30) | TM part2 §2 |
| R17 | Each of the order is subsumed by the one above in how long it lasts and how many people it takes in (not in causation) | "subsumed in terms of temporal and population scales" (31) | TM part2 §2 |
| R18 | A change of ruler does not by itself start a new era; many rulers in a short span make a turbulent era | "actually, no" and "there could be many different rulers in a shorter span of time which would mean it is a turbulent era" (33), withdrawing "yes, change of ruler is a new era" (32) | TM part2 §2 |
| R19 | An era is demarcated by major strife resolved and a period of stability, both | "so an era requires major strife resolutions as well as a period of stability to demarcate" (34) | TM part2 §2 |
| R20 | An era is known by its character | "eg an era of peace, an era of war, an era of change" (35) | TM part2 §2 |
| R21 | The game is about gaining control of the peninsula by domination, treaties or both, and ends by ushering in an era of peace and stability | "the game is, overall, about trying someone trying to gain control over the peninsula be it through some combination of direct military domination and diplomatic machinations with treaties, both soft power and hard power, and it needs to end by ushering in an era of peace and stability which means that all of the caste politics and religious conflicts and so on are all resolved enough" (41) | TM part2 §2. Recorded as agreeing with `GD-1`; the code counts territory only |
| R22 | States at every scale are read by that trajectory, and that is how strife functions; control and peace can pull against each other | "so that overall trajectory is what the states from all these different scales of play and rings and characters and settlements and so on need to be understood in those terms in order for strife to function" (42); "yes, correct" (43) | TM part2 §2; part10 §4 |
| R24 | The reader of the five is built in the next plan's first stage, once its short design is done; computed after a run, never stored, changes nothing in play | "yes, and they move only when hungry, homeless or in danger" (46), the "yes" answering "Should the part that reads era, regime, strife, arc and story be built in the first stage instead of near the end? I recommend yes, once its design is done." | TM part2 §2; SI "Later the same day" |
| R25 | The smaller the span, the harder it holds the people in it; an era holds most gently | "yes, smaller spans hold harder; regime is the government; rest as recommended" (47) | TM part2 §2; part11 §4 |
| R26 | A regime is the government. [ASSUMPTION: the like-minded group of A-82, A-83, A-94 is called a camp] | (47) | TM part2 §2 |
| R27 | A trouble is resolved when an act ends it and nothing from it is still held; a kept law counts; going quiet does not count toward the ending | (47), "rest as recommended"; the recommendation is quoted in (47)'s note and TM part10 question 2 | TM part2 §2 |
| R28 | Once peace has held the needed time the game ends for certain (no roll). [ASSUMPTION: two seasons, `GD-1`, shown and not objected to] | (47), "rest as recommended"; TM part10 question 3 | TM part2 §2 |
| R29 | A war lasting two seasons ends an era of peace. [ASSUMPTION: dated to the outbreak, as the question put it; a shorter war does not end it] | "yes, a war lasting two seasons ends an era of peace because a war broke out" (48) | TM part2 §2; part11 §1, §2 |

Tentative, recorded as such:

- Order of the five (28): "each word in the following list is subsumed by what is above it, ie in hierarchical order of biggest scale but gentlest harness: era (realm) / regime (factions, politics between factions) / strife (stressors that are demands/issues for factions, stressors that impact settlements and characters) / arc (medium to long-term character or settlement narrative trajectory) / story (narrative sequencing of events) ... something like that" (TM part2 §2, §8).
- "or perhaps it is a diamond where strife causes the biggest changes" (29). [ASSUMPTION in file on how it is read.]

Direction given without a ruling number:

- (6) "Is there a way to evaluate every action taken and the contents therein within the contexts of era regime strife arc story? Basically a way to key log something for post hoc evaluation and fitting to produce narrative legibility?"
- (36) "ensure fable considers all five spans/types" and "ensure we consider how this would propagate throughout the entire season loop complete with subsystems as relevant in terms of how to corral probabilistic events into something cohesive and legible"
- (40) on matrices: "it's this idea of recording states and generating matrices from primitives which is the most difficult thing to code and harness: how do we gather settlement cohort demands/obligations/needs over a period of time, ... it's like it needs to be a crazy vectorized system" (recorded in TM history as "the central problem")

---

## 3. Events, decks, strife cards, thresholds

Binds: matter step, `tensions.yaml`, write table, `architecture/meta/01_AXIOMS.md` AX-5.

- **E1, `ED-IN-0517`** (CN, `editorial_ledger_in.jsonl`; status `ruled`), 23 December. Words: "Content needs to include event decks and, perhaps, strife deck." / "October ruling seems wrong: we need to have a way to generate events that are NOT caused by characters like weather and climate, threadwork events, external actors/nations" / "Strike that October ruling. I think I made it with the idea that there are not event decks to be used for characters themselves".
  Ruled: the game needs events no character causes (at least weather and climate, threadwork events, external actors and nations); event decks are needed; a strife deck is possible, not decided. The October 2026 answer to M16 (`ED-IN-0301` as to M16, and workplan v10's narrowing) is struck whole; the rest of `ED-IN-0301` stands.
  Assumptions inside the row, not ruled: a card never chooses or acts for a character; the seated foreign persons stay.
  Not ruled: event kinds, draws, rates, deck shape, whether the held threadwork verbs return.
  Also CN `01_events_and_decks.md` §1.
- **E2, triggers** (TM part2 §8; TM part10 §1 and §6 treat them as Jordan's). "remember that we can use thresholds and densities and saturations to trigger events/cards/occurrences/conditions" (37). "it doesn't all have to be 100% granular bottom up--we can still have set pieces that are probabilistic gatherings as per strife cards" (38). "it's not chance so much as what are the saturations/aggregates of character/settlement/territory/faction states/matrices and consequently what kind of strife card is called upon to coalesce and orchestrate activity" (39), recorded as correcting Claude's reading of (38) as a draw by chance.
  Plain statement in TM part10 §6: the kind of strife card is read from state, not drawn. Not given an R number.

---

## 4. Factions, orders, war, courts

- **F1, `ED-FA-0058`** (SI, `editorial_ledger_fa.jsonl`; status `ratified`). Asked 23 December: "Can peace be offered by letter, or must an envoy carry it? ... I recommend letter." Words: "Both as each method has pro and con".
  Decides: peace can be offered by letter and by envoy. Binds: war, `covenant`, `give`, letters and interception. TM part2 §4 and VD `02_changes.md` change 17 follow it.
- **F2, `ED-FA-0059`** (same file; `ratified`). Asked 23 December: "Should feeling toward a lord affect whether an order is obeyed? At present it has no effect. I recommend yes, with some chance left in." Words: "Yes, but ensure consequences for not obeying".
  Decides: regard toward the issuer affects obedience, and not obeying has consequences; building is owed. Binds: orders (`comply`, `evade / defy`), chooser. VD changes 13 to 15.
- **F3, `ED-FA-0080`** (same file; `ratified`), 24 December. Asked "Should rulers be able to pardon prisoners, the losing side in a war be able to surrender, and heirs be able to inherit a title?" Words: "Yes, yes and yes" (register and SI: item 3 of "1 sure / 2 not yet. leave to coordinating session / 3 Yes, yes and yes / 4 Yes").
  Decides: the hold `ED-IN-0515` kept on `pardon`, `surrender`, `succeed` is lifted. Rules nothing on threadwork rows, who may declare war, or how the three acts work. Binds: courts, war, offices.

## 5. Settlements and people

- **S1, `ED-SE-0076`** (SI, `editorial_ledger_se.jsonl`; `ratified`), 24 December. Words: "yes, and they move only when hungry, homeless or in danger" (TM part2 §8 (46)). Decides: the common people move only then. A-56 stands. Binds: `migrate`, cohorts. VD `00_head.md` (change 21 c); NP §2, §3.
- **S2, `ED-WR-0077`** (CN, `editorial_ledger_wr.jsonl`; `ruled`), 24 December. Asked "Should each world start with an old grievance? Without one, some kinds of strife never start. I recommend yes, at the start only." Words: "Yes" (item 5 of "1 Yes / 2 Yes / 3 Both as each method has pro and con / 4 Yes, but ensure consequences for not obeying / 5 Yes"; REG relays the string). Decides: each world opens with one, at the start only. Binds: world build, strife. The card design is not ruled.
- **S3, `ED-WR-0078`** (same file; `ruled`), 24 December. Words: "follow recommendations". Decides: a settlement group is not tried; once local offices exist the place's leader answers for it. Recommendation as put: CN `00_head.md` §5. Binds: courts, cohorts.

## 6. World and lore

- **W1, `ED-WR-0076`** (CN; `ruled`), 23 December. Words: "Calamity is the site of a former populated region. It is present at some point in repository, likely find closer to repository start." Decides (as recorded): the Calamity site is the Southernmost (T15 Askeheim), once inhabited. The built realm's one broken harbour does not carry it. [ASSUMPTION in row: cities stand, nobody lives there.] Binds: geography, `boot/realm.py`, threadwork events.
- **W2, `ED-WR-0079`** (CN; `ruled`), 24 December. Words: "follow recommendations". Decides: foreign powers act through envoys and trade and get no armies for now; events may still act from outside. Binds: factions, war, events.
- **W3, `ED-WR-0080`** (CN; `ruled`, confidence medium), 24 December. Words, two messages: "For these, have you looked at the unshallowed repository from the beginning repository to look at the work and writings for things like the lowenritter and risk breakers?" and "or parliament? or our historical research to infill around what isn't explicitly stated by me?" Recorded as a reading of two questions: trace each subject through the whole history; fill silences from historical research, marked as proposed infill. Binds: content work.
- **W4, `ED-WR-0081`** (CN; `ruled`), 24 December. Words (with https://valoria.fandom.com/wiki/Valoria_Wiki): "it's the starting point. changes have been made from it, but it's the root". Decides: the wiki is the root of the lore; deliberate later changes stand over it. The row says the site refused automated reading and its text has not been seen. Binds: all lore.

## 7. Process, plan and build (binds sessions, not game mechanism)

| id | words | decides | where |
|---|---|---|---|
| P1 (R7) | "Did you perform any curious adversarial steelman critiques with Opus for these proposals/thoughts on time? If no, that must be done before you show it as a proposal" (20); "yes, add that rule to CLAUDE.md." (21) | A design proposal gets an Opus steelman critique before Jordan sees it. Written into `CLAUDE.md` §0 on TM; TM raises the line cap 645 to 649 | TM part2 §8; TM `CLAUDE.md` |
| P2 | "No it isn't a docs job" (16); "Just produce md files as you go" (17) | how that session worked | TM part2 §8 |
| P3 | "This time discussion should become its own session for interrogation." | the time model got its own session | NP `2026-12-23-season-time-model.md` |
| P4 | "1 sure" | the draft next plan may be published to read; publishing approves nothing | SI "Later the same day"; NP commit `1c034322` |
| P5 | "2 not yet. leave to coordinating session", later "nope. it's yours now." | the draft plan is not adopted; adoption of the plan is the coordinating session's call (not merging to `main`) | SI; REG "Who adopts the plan" |
| P6 | "This is the new coordinatiom season for all open sessions/branches/PRs. Once the open ones are individually complete in terms of proposals and findings, you will collate all that work into this session, ... Fable! will then carefully adjudicate reconcile unify and orchestrate all of that work ..., and then Opus will plan out how to code everything required in a parallelized manner for a new workplan where we can fan out sessions for fast building for Sonnet to execute" | stages: hand-back, collate, Fable adjudicates, Opus plans, Sonnet builds | REG, first section (full text) |
| P7 | "All open sessions are allowed to use Fable to carefully interrogate ideas/concepts/proposals as well as to unify/orchestrate/reconcile/design contents" | widens `CLAUDE.md` §10 for sessions open on 2026-12-24; marked RULED in REG's `CLAUDE.md` | REG; REG `CLAUDE.md` §10 |
| P8 | "as soon as new workplan has been carefully written then reviewed for accuracy and quality, spawn all agents to work on it" / "use workplan v16 as example for how to allow for many agents" / "our goal is to work as much as possible across as many sessions as possible to maximize work with goal of using up all tokens by 23:59 December 24 PST" | build order and deadline | REG "Build order and deadline" |
| P9 | "yes, merge them into main yourself as they pass" | the coordinator merges the build sessions' PRs; #768 to #774 not covered. The meaning of "pass" there is the session's own | REG "Merging" |
| P10 | "be very careful and thorough with this fable pass which will include a lot of logical extrapolation and reasoning as well as being audited throughouy the process for quality I guess" (44); "also from your collation and current proposal state, have Fable perform an intensive steelman adversarial critique to improve upon everything and correct all issues ..." (49) | Fable passes asked for on the time design; REG says the result will be part 12 (not on the branch at the head read) | TM part2 §8; REG |
| P11 | "use fable to interrogate each and every verb time/action/wiring in terms of coding and architecture then correct and discuss all as required for use in comprehensive workplan" (relayed) | a verb interrogation is running on #773, to land in `proposals/2026-12-24-verb-interrogation/` (not on the branch at the head read) | REG |
| P12 | "compile all messages and work from this session so far, ... then pass to Opus to carefully audit and vet, complete with stress tests, how time can function in this game and how subsystems can hook into it properly" (15); "Perform a premise check on what a season means ..." (18, 19) | work orders, since done | TM part2 §8 |

---

## Conflicts and supersessions

Each line: the two records, both cited. "Replaced" appears only where a file says so or where the later words are explicit.

### A. Season and time

| # | earlier or one side | later or other side | what the files say |
|---|---|---|---|
| C1 | "those **three** things that can be done" (`ED-IN-0516` item 2) | five scenes (ruled 2026-09-02, `engine/season/data/fixtures.py`, cited NP brief §1 and TM part6 §1); five meetings or fights started (R11) | the count differs; no file read remarks on it |
| C2 | "Slot versus days seem to be mutually exclusive to me" (TM §8 (13)) | "Both." (R8) | TM part2 §3: replaced by R8 |
| C3 | Time counted in turns: TM part7, and part8 §6 question 4 recommending turns | days (TM §8 (24), R14, R23; TM part9) | TM part2 §0: the turns and half-turns of parts 7 and 8 are superseded |
| C4 | count cap is "for administrative verbs that are not orders like petitioning" (TM §8 (24)) | cap of five also on meetings and fights started (R11) | SI "Jordan's answers": the second answer replaces the "I think" position that the count was for administration only |
| C5 | R2 / `ED-IN-0516` (3): the cap is on paperwork or written pieces; R1 makes "written" the test | orders are not counted (TM §8 (24), R13; `ED-IN-0360`) | TM part9 §2: "five written pieces a season, orders excepted"; part9 §3 says its trial counted letter orders against R13 |
| C6 | cap on every written piece started (R2; VD "five written pieces"; TM part9 §2) | cap only on writing that asks something of a person who owes you nothing (SI §7.1, proposed); "Written work that asks for something is capped" (NP §3 Time, calls it ruled) | three scopes for one cap; no words of Jordan's narrow it to asking |
| C7 | R2: the first reply to a thing sent to you is free; a reply to that reply counts | "responding to individual petitions can be done in a sequential batch that also does not count" (`ED-IN-0516` item 2) | the batch wording covers petition responses as a set; R2 frees the first reply. No file read reconciles them |
| C8 | R3: extra slots for seat holders answering callers | SI §8 decision 3 (recommended): answering costs only days, which makes R3's extra slots unnecessary; TM part9 §2 reads R3 as callers heard per day [ASSUMPTION] | R3 is not withdrawn by any words read |
| C9 | A-62, a refused Scene counts (`04` Part D row 51) | "proposing a refused scene shouldn't cost a slot" (TM §8 (3), "I think") | taken as standing; amendment owed (TM part9 §5). Also TM part4 §2 cites A-81 (every scene changes something, refusals included) |
| C10 | `04` once-a-season calendar and no clock in the season (`loop/driver.py`) | R9, R14 | amendments owed |
| C11 | `04` §A.3 row 15 | R3 | TM: overrules; amendment owed |
| C12 | the term "changing your own seat" withdrawn (R15; SI says it is not to be used in the model, "here or in the proposed text below") | SI §7.1 rules: "A setting of your own seat simply stands until you change it" | the file's own proposed text still uses a form of the withdrawn wording; SI §8 decision 6 also says "sets something of your own seat" |
| C13 | R15 "takes none of your days" (a free act) | the order definition offered with "or changes your own seat" (SI answer 4) | SI: only the first half was answered; the second half was asked again and became R15 |
| C14 | `ED-IN-0516` status `proposed`, `needs_jordan: true`, days and budget "OPEN" (NP) | R2, R8, R14, R23 (TM) | the row has not been updated; `ED-IN-0518`, which would record TM's rulings, is unwritten (REG). The R-numbers live only in TM's proposal files |

### B. Spans and the ending

| # | one side | other side | what the files say |
|---|---|---|---|
| C15 | "yes, change of ruler is a new era" (TM §8 (32)) | "actually, no" (33), R18 | withdrawn |
| C16 | A-84: an era ends on a death, change of rule, war or peace; A-86 adds a ruler's conversion | R18, R19 | TM: replaced; that A-86 falls with it is [ASSUMPTION]. The code still implements A-84 |
| C17 | R19: an era is demarcated by major strife **resolved** and a period of stability | R29: a war **breaking out** and lasting two seasons ends an era of peace | R29 is a second way an era ends; TM part11 §2 carries both as separate rows. TM part10 §10 had proposed it "by symmetry with R19" |
| C18 | A-82, A-83, A-94: a regime is a camp of people who share opinions | R5, R26: a regime is the government | settled by R26; "camp" is [ASSUMPTION] |
| C19 | TM part10: arcs and stories hold nobody (influence choices "no", §2 table); "Maybe we just ignore the arcs now" (`ED-IN-0225`, 2026-09-13, cited TM part10 §2) | R25: the smaller the span the harder it holds | TM part2 R25 replaces part10's view; TM part11 §4 adds a weight for arcs and stories. TM part10's detail tables were not rewritten |
| C20 | R21, R28: ends by an era of peace, for certain | code: ending counts territory only and is rolled (`rosters.yaml: endings`, `data/fixtures.py`) | code not yet changed |
| C21 | NP §3: the era and story reading "waits for its design", "not yet written (PR #769)" | TM part11 is written (proposed) | NP is stale on this |
| C22 | TM part11 §1 and §5: stage one is the reader only, eras as cut today | R24 wording: reader built first "once its short design is done"; "the design follows Jordan's sight of the Fable review" (TM part2 R24) | NP puts "Era and story reading" in stage A; the two agree on stage, not on whether the design is finished |

### C. Events, content, factions

| # | one side | other side | what the files say |
|---|---|---|---|
| C23 | October 2026 M16 (`ED-IN-0301`, workplan v10): no actorless fourth motion, deck not adopted | `ED-IN-0517` | struck whole |
| C24 | AX-5: the world moves by itself in three ways (`architecture/meta/01_AXIOMS.md`) | `ED-IN-0517` | contradicted; edit owed |
| C25 | strife card called by state, "not chance", "No draw" (TM §8 (39); TM part10 §6) | CN `01_events_and_decks.md` §3, §5: cards are drawn, including a "strife start card" at world build, and "No card should raise strife during play" | both put their cards in `tensions.yaml`. CN is a proposal; TM part10 is proposed; only Jordan's words and `ED-IN-0517`, `ED-WR-0077` are ruled |
| C26 | `ED-IN-0517`: threadwork events are wanted | `ED-IN-0515` (18 December): threadwork verbs held | `ED-IN-0517` leaves open whether the verbs return; NP §2 keeps thread acts held |
| C27 | `ED-IN-0515`: `pardon`, `surrender`, `succeed` held | `ED-FA-0080` | hold lifted. Branches other than SI still carry only the hold |
| C28 | `ED-FA-0058`, `0059` `proposed`, `needs_jordan: true` (main and the other branches) | `ratified` on SI | VD `00_head.md` notes the same |
| C29 | A-21: covenants are made in person | `ED-FA-0058`: peace by letter | VD change 17: the `peace` form alone travels by letter [VD's call]; TM part2 §4: covenants and challenges stay in person |
| C30 | `ED-WR-0079`: no foreign armies | `ED-IN-0517`: external actors/nations act on the world | consistent as recorded; listed because both bind the same subsystem |
| C31 | `ED-WR-0076` [ASSUMPTION] cities stand, nobody lives there, against the geography infill's "No cities" | CN `01` §4 states it without the marker; CN `11` records the contradiction and says `ED-WR-0076` sides with a once-peopled region | marker dropped in `01` |

### D. Process

| # | one side | other side | what the files say |
|---|---|---|---|
| C32 | `CLAUDE.md` §10: `fable` is "NOT synthesis or artifact authorship" (RULED) | P7: open sessions may use it to unify, reconcile and design | widened for sessions open on 2026-12-24 only. SI's adjudication, written by Fable, predates the recorded widening and was asked for by Jordan |
| C33 | R7 names an Opus critic | P10, P11 ask for Fable critiques | both on record |
| C34 | "not yet. leave to coordinating session" (said while another session held that role; NP header, VD) | "nope. it's yours now." (REG) | adoption is the session on REG |
| C35 | TM `CLAUDE.md` raises the line cap to 649 | REG `CLAUDE.md` fits its ruling within 645 | two branches edit the cap rule differently; REG reports no textual merge conflict between them |
| C36 | dates: `ED-FA-0058`, `0059`, VD call the same-season, peace and regard answers "23 December" | TM §8 (23) dates "1 Yes" 2026-12-24 | same set of answers, two dates (commit times are UTC; VD's commit `b5dd8dfd` is 02:14 UTC on the 24th) |

ID and merge matters (not rulings): #768 and #771 conflict in `references/id_reservations.yaml` and `editorial_ledger_in.jsonl` (REG). `ED-IN-0516` is held by #768, `0517` by #771, `0518` owed by #769.

---

## Stated as ruled, but no words of Jordan's found

"Not found" means not in the files read; a transcript may hold them.

| item | where it is stated | what is there instead |
|---|---|---|
| Only a faction's head declares war | VD `00_head.md` "Followed here", change 22; NP §2 | a v16 recommendation and "Approve rulings" (16 December); VD and NP mark it an assumption that this covered it; REG says `ED-FA-0080` rules nothing on it |
| A pardon lifts the sentence and leaves the verdict; theft out of scope | VD; NP §2 | same basis |
| The council's licence for a levy stays (`ED-WR-0025`) | VD | "decided under your delegation; overrulable" |
| Written work "that asks for something" is capped | NP §3 Time, under "Ruled so far" | R1, R2 and TM §8 (24); see C6 |
| "Office-holders get extra room to answer callers" read as several callers a day | TM part9 §2 | R3's words are about slots; the per-day reading and its numbers are [ASSUMPTION] |
| Part 9 §2's other contents (day lengths, a day not used is gone, whoever calls a gathering attends, a refusal costs no count, long work takes weeks) | TM part9 status "RULED as the model to design around" | R23's question named ninety days, the two fives, travel and long jobs, free orders; part9 §1 says it "did not name the rest of §2 one by one" |
| Camp as the name for the like-minded group | TM part2 R26 | [ASSUMPTION] |
| Ending needs two seasons of peace; R29 dated to the outbreak | TM R28, R29 | [ASSUMPTION], shown and not objected to |
| A card never chooses or acts for a character | CN `01` §1; TM part10 §6 | [ASSUMPTION] in `ED-IN-0517`, from "I think I made it with the idea ..." |
| Covenants and challenges stay in person | TM part2 §4 | A-21, an earlier ruling, words not quoted |
| "assign this" and "raise army" cost no scene (A-104) | VD change table | `ED-IN-0360`, earlier; words not quoted |
| What makes `ED-WR-0078`, `0079` | "follow recommendations" | the rulings' content is the recommendation as put, not Jordan's wording |
| `ED-WR-0080` as a standing instruction | CN ledger | two questions from Jordan, read as an instruction |

---

## Still open for Jordan (as the files record it)

Time and spans:
- The `management_orders` list, which R13 may replace with a test (TM part2 §2, part9 §4; NP §7; REG).
- Whether a letter that asks for something waits for an answer (assumed yes; TM part2 §4).
- Whether era, regime, strife, arc and story rules for factions are settled (tentative; TM part2 §4).
- Every order carried out by a named person (SI §8 decision 5; TM part9 §4 marks it [ASSUMPTION]; no answer recorded).
- Whether the time of year matters, winter (TM part5 §5 question 1; no answer found).
- Building the days model in one step or two (TM part9 §5; NP §3 Time).
- `ED-IN-0516` row still `needs_jordan: true`.
- TM part2 §0 says the questions of parts 10 and 11 are answered (R25 to R29). REG's table entry that #769 is "waiting on Jordan: four questions", and its note on the war question, predate those answers.

Events and content:
- Event kinds, draws, rates, deck shape, whether a strife deck exists, whether held threadwork verbs return (`ED-IN-0517`). CN `00_head.md` §5, at head `b20b500f`, lists three open questions of its own (at `de945d0b` it said none): how far Parliament binds the sovereign (the early text has it recommend and the sovereign decide with a veto; the built consent rule lets it block outright); whether the Holy See is the head of the Church or a body above the Confessor, and who elects; whether Hafenmark is on the sea.
- Authored content shipped as assumptions for Jordan to correct (CN `04_first_content.md`; NP §2).

Verbs, factions, plan:
- Threadwork rows `tie`, `knot`, `thread_read`, `telling_privacy` (`ED-IN-0515`; VD `00_head.md`; REG).
- How pardon, surrender and succeed work; who may declare war (`ED-FA-0080`).
- Redefining `corpus_run` check R3 to any seed 0 to 2 (`ED-IN-0515`).
- Requirement 1's pass rule, one run or two of three (REG, an older hold one session names). Rewritten pass conditions to be shown before replacing (NP §2).
- A council's grant of a levy, to be designed and shown; the days-model building packages, to be shown (NP §3).
- Whether #768 may push a one-row `HANDOFF_IN.md` fix (REG: unanswered).
- VD's "Calls taken, yours to overrule" table (seven calls) and NP §2 "Taken unless you say otherwise".

Not looked for: whether any of the older `needs_jordan` rows on `main` are closed by these rulings.
