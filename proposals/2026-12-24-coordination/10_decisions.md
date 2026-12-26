# Decisions: the conflicts and calls, adjudicated

## Status: PROPOSED (2026-12-24). Lane: IN. Input to the plan. Reference only (CLAUDE.md §0.05); builds nothing.

One row for each conflict C1 to C36 of `01_rulings.md`, each of the seven calls in the verb design's `00_head.md`
(V1 to V7), and each item `01_rulings.md` lists as "stated as ruled" or "still open" that needs deciding (O1 to O14).
Each was decided in this order: Jordan's words and later rulings, design documents, precedent in the code, what is
cleanest to build. Four items survive that order and are at the end, for Jordan.

**How to read a row.**

- **Standing** is Jordan's words with their number in `01_rulings.md` (R, T, E, F, S, W, P), or "our call" with its
  basis. "(n)" is the numbered item in the time model's part 2 §8.
- **Owner** paths are under `engine/season/`. Every function named was found in this tree on 2026-12-24 except where
  marked "new". Line numbers are left out on purpose.
- **After** uses the step names of `06_time.md` §3 (A1 the Layer 1 amendment; D1 to D13 the day season; S1 to S9 the
  spans and ending) and "change n" for the verb design's `02_changes.md`.
- **Test** is the observation that would show the decision wrong or unbuilt. None has been run. Nothing here is built.

**Read for this file:** `01_rulings.md` and `06_time.md` in full; the verb design's `00_head.md` in full and changes
13, 14, 15, 17, 22, 23 of its `02_changes.md`; the content proposal's `01_events_and_decks.md` §3 and §4; the time
model's part 12 by its headings and §B4 lines only; `rosters.yaml: management_orders` and `endings`;
`04_CODE_ARCHITECTURE.md` §A.3 row 15; `canon/philosophy/08_history.md` §8.5 (opening lines and a search). **Not opened:** the season-idea adjudication, the next-plan draft, and the time
model's parts 2 to 11, which are taken as `01_rulings.md` and `06_time.md` report them.

## A. The season and time

| handle | what will be built | standing | owner | after | test that would show it wrong | overrules |
|---|---|---|---|---|---|---|
| C1 | The count is five, not three: a person starts at most five meetings or fights a season. | "yes" (R11), later than the "three" of T3; the unit was also ruled five on 2026-09-02 | `data/fixtures.py` `scene_budget`, read by `loop/deliberate.py::deliberate` | D2 | a person is released a sixth meeting they started in one season | "those three things" in `ED-IN-0516` |
| C2 | Both run out: a meeting needs one of the five and the days it takes. | "Both." (R8) | `decision/budget.py::budget` for the count; the day clock in `loop/driver.py::SeasonDriver.season` | A1, D1 | a person with meetings left and no days left starts one; or with days left and none of the five left starts one | "mutually exclusive" (13) |
| C3 | Time is counted in days; turns and half-turns are not built. | "yes" (R14); "4 Yes" (R23) | `loop/driver.py::SeasonDriver.season`; `state/carriers.py` `Event`, `Act` | A1 | any act or event in a played season carries no day | the time model's parts 7 and 8 |
| C4 | The count caps meetings and fights started as well as written pieces; the days half of (24) stands. | "yes" (R11), later than "I think" (24) | `decision/budget.py::budget`; `decision/choose.py::pack_scenes` | D4 | a sixth started meeting is released because it was not administrative | the half of (24) that kept the count for administration only |
| C5 | An order to someone under you is never counted against the five written pieces. | "it goes to someone under you" (R13); R23's question named "free orders"; A-104, quoted at `rosters.yaml: management_orders` | the per-verb reach fact in `verb_table.yaml`, loaded by `data/verbs.py` | D4, O1 | a lord's sixth written order to a subordinate in one season is deferred for the cap | the trial in part 9 §3 that counted letter orders |
| C6 | The five caps every written piece a person starts that is not an order, announcements included. | "five you start" (R2); no words of Jordan's narrow it to asking | same as C5 | D4 | a sixth letter that only announces is released | the season-idea adjudication §7.1; the next-plan draft's "ruled" label on the narrower cap |
| C7 | No conflict: each petition answered is a first reply, so a batch of any size is free; a reply to a reply counts. | R2 and T3 read together | the written count in `decision/choose.py::pack_scenes`; the docket in `loop/matter.py::dock_petitions` | D4 | an office holder answers eight petitions and the written count moves; or a second reply in one thread does not move it | nothing |
| C8 | A seat holder hears more callers in a day, by the rung of the seat. Since what comes to you is not counted (R11), days are the only limit on answering, so this is the one form R3 can take. | "Yes, seat holders get extra answering slots" (R3). The per-day form and its values (2, 3, 4, 5) are our call, held in configuration | `decision/budget.py::budget` | A1, D1 | a realm seat and a settlement seat hear the same number of callers in a day | `04` §A.3 row 15; the season-idea adjudication §8 decision 3 |
| C9 | Going to someone who refuses costs the days spent and none of the five; both remember it. | "I think proposing a refused scene shouldn't cost a slot" (3), not later contradicted. That the day is spent is our call, from R8 and "travel accounted for" (24) | the debit at release in `loop/deliberate.py::deliberate`; `_closed_by_refusal` | A1, D8 | a refused approach leaves the asker with four; or leaves no claim with either person (A-81 then fails) | A-62, `04` Part D row 51 |
| C10 | Dates are days, and a court or letter set in motion can arrive in the same season. | "1 Yes" (R9); "yes" (R14) | `loop/calendar.py::calendar`; `loop/effects_governance.py::_eff_convene` | A1, D1, D6 | a sitting called on day 10 is first held in the next season | `04` §C.1's once-a-season calendar; `_eff_convene`'s next-tick date |
| C11 | `04` §A.3 row 15 is amended to allow C8, in the A1 edit and before the code. | R3; the amendment is Jordan-ruled, so the spec moves first | `architecture/meta/04_CODE_ARCHITECTURE.md` | first | the row still reads "refused" when D-work opens | row 15 as written |
| C12 | The words are "a standing rule of a place or office you run". "Your own seat" is used nowhere. | "confusing and not intuitive and therefore a premise issue" (27) | on-screen text and plan text only | none | the phrase appears in the plan or in a verb's text | the season-idea adjudication §7.1 and §8 decision 6 wording |
| C13 | An order is only something sent to someone under you. Changing a standing rule is a separate free act, recorded as a cost fact (no days, no count) on whichever verb rows set one. No new verb is decided here. | R13; "yes, that's what I meant by free" (R15) | `verb_table.yaml` | D4 | an act aimed at nobody is treated as an order | the joined definition offered in the season-idea adjudication's answer 4 |
| C14 | `ED-IN-0518` is written recording R1 to R29; `ED-IN-0516` is flipped to ruled with `needs_jordan: false`, its open days and budget items citing R8, R14, R23. | the rulings themselves | `registers/editorial_ledger_in.jsonl`; `references/id_reservations.yaml` | before the plan cites any R number | `python tools/validate_ed_citations.py` fails on a cited id | the row's "proposed" status |

## B. Spans and the ending

| handle | what will be built | standing | owner | after | test that would show it wrong | overrules |
|---|---|---|---|---|---|---|
| C15 | A change of ruler opens no era. | "actually, no" (R18) | `queries/world_q.py::_eras` | S4 | see C16 | (32) |
| C16 | The era cut stops reading a death, a change of rule or a ruler's conversion. A-86 falls with A-84: a conversion is a change in the ruler, which R18 excludes. | R18, R19; A-86 falling is our call | `queries/world_q.py::_eras`, `_turns` | S3, or no era ever cuts | a run with two successions and no war or peace shows more than one era | A-84, A-86 as built |
| C17 | One rule with two directions: the realm enters peace when every major trouble is resolved and stability has held (R19); it leaves peace when a war has stood two seasons (R29). | R19, R29. Two seasons each way, and dating to the outbreak, are our call from `GD-1`, held in configuration | `queries/world_q.py::_eras`; `rosters.yaml: era_conditions` | S3, S4 | a one-season war cuts an era; or a two-season war does not | nothing; the two rulings do not conflict |
| C18 | The regime span follows the form of rule and which faction holds the realm's seat. The like-minded group is shown as a "camp"; its names in code stay. | "regime is the government" (R26), R5. "Camp" is our call | `harness/chronicle.py::tell`; `telling.yaml` | S1 | a regime ends when opinion shifts and the seat and form of rule have not | A-82, A-83, A-94 as the meaning of regime |
| C19 | Arcs and stories weigh on a choice, and weigh hardest. A weight never removes an option or touches dice. | "yes, smaller spans hold harder" (R25), later than "Maybe we just ignore the arcs now" (`ED-IN-0225`) | `decision/choose.py::aim_term` | S2, S9 (last) | two people alike but for an open arc rank an act the same; or an option disappears | part 10 §2's "hold nobody"; `ED-IN-0225` on this point |
| C20 | The game ends when one faction has control and an era of peace has held: counted, never rolled. The `ending_draw` switch is deleted. | R21; R28 ("rest as recommended") | `queries/world_q.py::endings_reached`; `rosters.yaml: endings`; `data/fixtures.py` `ending_draw` | S4, S7, J3 | the same world gives different ending verdicts on two draw seeds; or territory held with a war standing ends the game | the territory-only rows; `ending_draw=True` |
| C21 | Nothing. The next-plan draft's "not yet written" is stale; the reader's design is part 12 §B3. | fact of the tree | none | none | none | the next-plan draft §3 on this |
| C22 | The reader is built in the first stage from part 12 §B3, reading eras as cut today and strife from today's strands, both marked as such. It does not wait on a further showing: it stores nothing and changes nothing in play. | "yes" (R24); not waiting is our call | `harness/chronicle.py::tell`; `harness/arc.py` | nothing | `World.content_hash()` differs between a run with the reader and one without | the note that the design waits on Jordan's sight |

## C. Events, content, factions

| handle | what will be built | standing | owner | after | test that would show it wrong | overrules |
|---|---|---|---|---|---|---|
| C23 | Events no character causes enter through the step that already makes such changes. | `ED-IN-0517` (E1): "Strike that October ruling" | `loop/matter.py::matter`, which already takes `actorless` events | C24 | a played season with a season card loaded shows no event without an actor | the October answer to M16 in `ED-IN-0301` |
| C24 | AX-5 is amended to add a fourth way the world moves: an event no character causes. | `ED-IN-0517` | `architecture/meta/01_AXIOMS.md` AX-5 | first, with A1 | AX-5 still says "exactly three" when card work opens | AX-5's count |
| C25 | One deck file, two families. A strife card's kind is read from state and never drawn; within a kind the card may be drawn. Weather, sickness, the tear and the outside world are drawn from the world's seed. The opening grievance is drawn as the world is made. A card starts no trouble; a strife card gathers one already standing. | "it's not chance so much as what are the saturations" (39); `ED-IN-0517`; `ED-WR-0077` (S2) | `data/tensions.py::parse` (today refuses a firing condition); `boot/realm.py::draw_tension`; `loop/matter.py::matter` | S3c, crossing counts, D5 for travel effects | the same state on two draw seeds calls different strife kinds; or a strife card fires with its line uncrossed | the content proposal's reading that every card is drawn |
| C26 | Threadwork events are built as the tear family, answered by verbs that already exist. The threadwork verbs stay held. | `ED-IN-0517` for the events; `ED-IN-0515` names the verbs as Jordan's | same as C25 | C25 | a tear card needs `tie`, `knot` or `thread_read` to be answerable | nothing. See J2 |
| C27 | `pardon`, `surrender` and `succeed` are in the game. | "Yes, yes and yes" (F3) | `loop/effects_governance.py::_eff_pardon`, `_eff_succeed`; `loop/effects_information.py::_eff_surrender` | change 8 and change 23 for pardon; change 20 for surrender | none of the three is chosen in a played world over seeds 0 to 2 | the hold in `ED-IN-0515` on these three |
| C28 | `ED-FA-0058` and `ED-FA-0059` are ratified on every branch; the ratified rows win at merge. | F1, F2 | `registers/editorial_ledger_fa.jsonl` | merge | either row reads `proposed` on `main` after merge | the `proposed` copies |
| C29 | Only the peace form travels by letter. Every other covenant, and a challenge, stays in person. | "Both as each method has pro and con" (F1) was asked about peace alone; A-21 stands for the rest | `instruments.yaml` (a peace form); `loop/effects_information.py::_eff_covenant`; `rosters.yaml: read_to_addressee` | changes 3 and 6 | a letter of homage travels; or a distant enemy never holds peace terms sent by letter | A-21 for the peace form only |
| C30 | No conflict: an outside card acts through an envoy or a cargo. | `ED-WR-0079` (W2); `ED-IN-0517` | `data/tensions.py::parse` | C25 | an outside card gives a foreign power an army | nothing |
| C31 | The Southernmost is on the map as a once-peopled region where nobody lives now. That its cities still stand stays a marked assumption, and the marker goes back into the content proposal's `01` §4. `canon/philosophy/08_history.md` §8.5, which that section cites, was opened: no line containing "cit" (city, cities) is in that file. | "Calamity is the site of a former populated region" (W1); standing cities are our assumption | `boot/realm.py`; `data/geography.py` | content work | the built realm has no such site, or has people living in it | the geography infill's "No cities" as to once-peopled; the unmarked statement in the content proposal |

## D. Process

| handle | decision | standing | owner | after | what would show it wrong | overrules |
|---|---|---|---|---|---|---|
| C32 | Fable may reconcile and design in sessions open on 2026-12-24. | P7 | `CLAUDE.md` §10 | none | none | the older limit, for those sessions only |
| C33 | The rule in `CLAUDE.md` names Opus, as Jordan said. A Fable pass is extra, when asked for. | P1 (20, 21); P10, P11 | `CLAUDE.md` §0 | C35 | a design proposal reaches Jordan with no critique recorded | nothing |
| C34 | The coordinating session adopts the plan. | "nope. it's yours now." (P5) | the coordinating session | none | none | "leave to coordinating session" as said to another session |
| C35 | One `CLAUDE.md` carries both the critique rule and the Fable widening. The cap rises only if both do not fit in 645, in that commit, saying what was added. | P1, P7; the file's own cap rule | `CLAUDE.md` | merge | `wc -l CLAUDE.md` exceeds the stated cap | whichever branch's cap line loses |
| C36 | Nothing. The same answers, dated by Jordan's day in the ledger and by UTC in the time model. | fact | none | none | none | nothing |

## E. The seven calls in the verb design

| handle | what will be built | standing | owner | after | test that would show it wrong | overrules |
|---|---|---|---|---|---|---|
| V1 | A crown court sentences to custody, a church court to a ban on office and oaths; the content proposal's offence list replaces this default when it lands. One of the two readings of a half win's sentence is removed first. | our call: the forms in `arrangements.yaml` already say this | `loop/effects_information.py::_eff_open_case`; `loop/matter.py::dock_petitions`; `data/arrangements.py::kind_at` | changes 8 and 23 | ten rulings under two forms give one sentence; or a prisoner in custody still acts through an office | every sentence being service to the judge's seat |
| V2 | A person may lie about who did a deed. | our call: D-44 and D-45 as closed (only people cause errors) | the `lie` row in `verb_table.yaml`; its effect function was not located for this file | courts ruling in play | no court in a played world ever rules against the wrong person because of a lie | nothing |
| V3 | A bad throw on an ordinary journey adds days. Only an obstacle turns a traveller back, and that costs the days ridden. Nothing changes before journeys take days. | our call: "days-based with travel accounted for" (24) gives the direction; the present difficulty is a recorded assumption (H-1343) | `loop/effects_migration.py::_eff_move` | D5, built with it | a journey next door with an open road fails to arrive | the 64% turn-back; the next-plan draft's building it before D5 |
| V4 | An order whose last stage falls due unanswered, having reached its addressee, counts as an open refusal does. The giver learns privately. | "Yes, but ensure consequences for not obeying" (F2); weighing it the same is our call, from the ignored petition | `loop/witness.py`, beside `queries/world_q.py::petition_ignored_by`; `queries/person_q.py::suspicions` is not edited | change 3 | an order never delivered counts; or one delivered and ignored counts twice or not at all | silence costing nothing |
| V5 | Three seasons of defiance prompt dismissal: one row, the number unchanged. | our call: `recall_suspicion=3` in `data/fixtures.py`; `ED-IN-0047` | `rosters.yaml: occasion_answers` | V4; the `revoke` repair | after three seasons of ignored orders `revoke` is not in the giver's first three | nothing |
| V6 | Only the holder of a faction's head seat declares war, and may do so if any seat of that faction can wage it. Built as the default; see J1. | our call; no words of Jordan's were found for either half | `loop/effects_information.py::_eff_declare`; one new predicate beside `state/gate.py::may_wage`, asked by `queries/world_q.py::war_targets`, `grievance_creeds`, `claim_creeds` | read with the war and peace changes | a jarl declares; or the Confessor is refused | wars declared by anyone who can wage |
| V7 | A verb's name in code is never changed; only the word on screen. | our call: an act's id contains the verb's name, so a rename moves that verb's draws and orphans old logs | `verb_table.yaml` | none | a renamed verb's seeded runs keep their hash (they will not) | renaming `oblige` in code |

## F. Stated as ruled, or left open, and decided here

| handle | what will be built | standing | owner | after | test that would show it wrong | overrules |
|---|---|---|---|---|---|---|
| O1 | "Order" is a relation read on each act: the addressee holds a seat under yours, is sworn or retained to you, or is a unit you command. The empty `management_orders` list and its test are deleted when the relation lands. | R13. Replacing the list is our call: the list is empty and blocked on content, and nothing ships inert | new predicate in `state/gate.py`, beside `may_wage`; `data/rosters.py` `MANAGEMENT_ORDERS` removed | D4 | the same verb aimed at a peer is free; or aimed at a subordinate is counted | `rosters.yaml: management_orders` |
| O2 | A letter that asks binds nobody until answered; one that announces takes effect on arrival. | our call (part 12 §B1) | `loop/witness.py` | D10 | an unanswered request has changed the addressee's obligations | nothing |
| O3 | Every order is carried out by a named person who spends their own days. | our call: `04` §A.3 row 15, a seat's capacity is its named people | `decision/choose.py::settle_answers` | D11 | an order takes effect with no person's days spent on it | nothing |
| O4 | The day season is built in two steps: days inside today's five passes first, then the passes removed. | our call: each step can be hash-checked alone | `loop/driver.py::SeasonDriver.season` | A1 | step one cannot reproduce today's five-pass run when every length is one stretch | building it in one step |
| O5 | A pardon lifts the sentence and leaves the verdict. Theft stays out. | our call: the v16 recommendation | `loop/effects_governance.py::_eff_pardon` | C27 | a pardoned person's verdict is gone from the record | nothing |
| O6 | A council's licence for a levy stays as built. | `ED-WR-0025`, decided under delegation | unchanged | none | none | nothing |
| O7 | A card never chooses or acts for a character; the loader refuses one that names an act for a person. | "not event decks to be used for characters themselves" (E1), read as this | `data/tensions.py::parse` | C25 | a card that sets a person's act loads | nothing |
| O8 | The other contents of part 9 §2 (day lengths, an unused day is gone, whoever calls a gathering attends, long work takes weeks) are built as configuration values, all adjustable. | R23 for the model; the values are our call | `data/fixtures.py` | D1 | a value is fixed in code outside `Fixtures` | nothing |
| O9 | A sentence still being served means the trouble is not resolved; a pardon or release ends it. | "nothing from it is still held" (R27, by "rest as recommended") | the resolution test in `queries/world_q.py` beside `strife_in_force` | S3c | a war reads resolved while its prisoners are held under sentence | part 12's question 2 as an open question |
| O10 | When peace comes the game ends for everyone, told from where the player stands. | our call: R21 says "someone", not the player | `queries/world_q.py::endings_reached` | C20 | the game runs on after the era of peace because the player holds no office | part 12's question 1 as an open question |
| O11 | Event kinds are the content proposal's families. Rates and limits are configuration values marked as assumptions. A strife family exists, called by state (C25). | E1, (38), (39); the numbers are our call | `tensions.yaml` | C25 | more than the stated limit of season cards fires in one territory | nothing |
| O12 | The ledger instruction to trace a subject through the whole history and mark infill stays as written. It binds content work and builds nothing. | W3 | none | none | none | nothing |
| O13 | The `corpus_run` check and requirement 1's pass rule are not changed. | the hold in `ED-IN-0515` stands; no later words | unchanged | none | none | the proposal to redefine them in this plan |
| O14 | The one-row `HANDOFF_IN.md` fix is made by the coordinating session at merge. | our call: a pointer fix | `registers/handoffs/HANDOFF_IN.md` | merge | none | nothing |

## What was dropped, and why

| dropped | why |
|---|---|
| Turns, half-turns and rounds as the unit of time | R14 and R23 chose days |
| The written cap only on letters that ask something | no words of Jordan's narrow R2 (C6) |
| "Answering costs only days, so R3 is not needed" | R3 was not withdrawn; C8 gives it its one consistent form |
| A reconciliation phase before the season | Jordan called it "an idea, not a ruling"; it shows a character what they cannot know, and R10 and R12 already make the slate a plan that can change |
| "A setting of your own seat" | withdrawn by Jordan (C12) |
| A death, a new ruler or a conversion opening an era | R18 (C16) |
| A rolled ending, and an ending on territory alone | R21, R28 (C20) |
| Every card being drawn, strife included | (39) (C25) |
| A limit on tries at refused approaches | the day spent is the limit (C9); no ruling asks for another |
| The `management_orders` list | replaced by the relation (O1) |
| Winter slowing roads | no value exists and no ruling asks for it; day lengths stay adjustable, so it can be added as a value later |
| Faction rules that change by precedent | Jordan: "Tentative for that now" (R6); not built |
| The order of the five as a firm chain, or as a diamond | both tentative in Jordan's words (28, 29); only R17 and R25 are built |
| The slow-journey change ahead of the day season | it is the same edit as D5 (V3) |
| The Holy See's place and whether Hafenmark is on the sea | not conflicts between sessions; content work answers them by W3 and W4 |
| The next-plan draft's own "taken unless you say otherwise" list | not asked of this file, except the journey (V3) |
| The date difference (C36), the stale line (C21) | nothing to decide |

## For Jordan

Four items. Each is built on its default meanwhile.

| handle | the question | default built on | consequence in plain words |
|---|---|---|---|
| J1 | Who may declare war? No words of yours were found; `ED-FA-0080` did not cover it. | Only the holder of a faction's head seat, where any seat of that faction can wage war (V6). | The verb design reports that four of the five wars in its saved runs were declared by people who were not heads; under the default those would be refused. If lesser lords may declare, wars are frequent and local; if only heads may, wars are few and are acts of state. |
| J2 | Do the threadwork verbs (`tie`, `knot`, `thread_read`, `telling_privacy`) come back? You kept these as yours on 18 December and asked for threadwork events on 23 December. | They stay held (C26). | The tear appears, spreads and can be examined, researched and reported. Nobody can work on it by threadwork. |
| J3 | Which treaties count as control of the peninsula? R21 says control may come by treaties; the code has no treaty record, and canon `GD-1` names numbers that no longer exist, so its wording is yours to amend. | The other side accepts your faction as holder of the realm's highest office (part 12's recommendation). `GD-1` is not edited. | Under the default a diplomatic win needs every rival to concede the top seat. A looser test makes peaceful wins common; a stricter one makes conquest the only practical road. |
| J4 | How far does Parliament bind the sovereign? The content proposal reports that the early text has it recommend, with the sovereign deciding and holding a veto; the built rule lets it block outright. You ruled the early text the root, with deliberate later changes standing over it (W4). Whether the built rule was deliberate is not recorded. | The built rule stands: Parliament can block. | Under the default a sovereign can be stopped by Parliament. Under the early text Parliament advises and the sovereign's refusal is final, which makes the crown much stronger. |

## Ruling, 2026-12-25 about 03:25 UTC (Jordan, verbatim)

> "For all sessions requiring my approval: yes, approve for now so long as it is rational and complies with premise"

Applied as: every item then waiting on Jordan is approved at the recommended option, where that option is
rational and complies with the premise. Each such choice is provisional and reversible, and is marked
"approved for now" where it is built. The holds on PR 775 (architecture wording) and PR 813 (ninety-day
season) are lifted. It does not lift a test, a gate or a CLAUDE.md rule: nothing is merged with a new
failing test, no exemption narrows a test (PR 873 stays out), and nothing inert ships (PR 863 stays out).
An item with no rational, premise-compliant option stays open, with the reason.


## Ruling restated, 2026-12-25 about 04:40 UTC (Jordan, verbatim)

*"refer to proposals etc where I stayed that there should be fatigue and movement speed penalty for a unit that
carries multiple weapons eg pikes and arming swords, bows and spears as opposed to units that are only pikes or only
bows"*. First stated 2026-11-12 (`proposals/2026-11-12-subsystem-audit-suite/AUDIT_BRIEF.md`, "Mixed weapons per unit,
with a cost"): the unit may fight in either mode; the price is a slower, more tiring unit; one rule over any troop type,
primary and secondary weapon. Ruled to be built.

## Ruling, 2026-12-25 about 04:35 UTC (Jordan, verbatim)

*"all of these sessions should have been using methodology execute. so please run methodology close on ALL work
sessions, ensure commensurate interdependencies and remerge"* and *"use opus extra at minimum for reviewers here"*.
Applied: reviewers run Opus at extra-high effort or higher; builds use methodology-execute and are closed with
methodology-close before merge.
