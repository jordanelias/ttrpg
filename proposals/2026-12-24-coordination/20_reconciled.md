# Reconciled: where the adjudicated files and the plan's cards collide

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing. The workplan head names this file as what settles a function claimed twice (`workplans/valoria_workplan_v17.md` §5, §5.1); a card follows it.

Only collisions are here: between `10_decisions.md`, `11_time.md`, `12_verbs.md`, `13_content.md` and the cards of
`workplans/valoria_workplan_v17_part2.md` and `_part4.md`. Where the files agree, nothing is said. Each row gives the
decision and the text that changes. No text outside this file was edited by it, except `12_verbs.md`, which was
written with these decisions in it.

**Order used to decide:** Jordan's words as `01_rulings.md` records them; then `10_decisions.md`; then a card that is
already written (a session may be building from it); then what is cleanest to build.

**Read for this file:** `10_decisions.md` in full; `11_time.md` §1 to §3, §5, §6; `13_content.md` §1, §2, §5, §6 and
its other rows by search for the shared owners; part 2 of the plan §1, §2, §5 (SPANS/1, SPANS/3 to 5, HARDSHIP),
§6 (all cards but M.D7, M.D10, M.D11), §7; part 4 §1, §2, LAW-1, LAW-2, PAR-1, DRW-1, DTH-1, OCC-1, CRT, ORD-1, §9,
§10; the head's §5, §5.1, §8. **Not opened:** the rest of parts 2 and 4; part 5; `01_rulings.md` beyond R11, R13,
R19, R29; any game code. Function names are as the sources give them. Nothing was run. Part 3 of the plan did not
exist when this was written.

## 1. One function or roster key claimed twice

| # | the key or function | who claims it | decision | text that changes |
|---|---|---|---|---|
| F1 | `rosters.yaml: occasion_answers` | `12_verbs.md` W7 (changes 8, 11, 15, 16; V5); L4's `uprooted` row; change 17's prompt to `release`; W-reconstruct; `13_content.md` §5 (the integrator writes every occasion row); part 4 OCC-1 (six rows, run by PROMPTS); part 2 GRADES (S9, one key per row) | **PROMPTS is the one writer.** Every other track hands a row in by id. The one exception is L4's `uprooted` row, which is already built and merges before PROMPTS' first item. Rows are kept in S9's order, strongest first (something just done to me, my own aim, a trouble I am party to, what office or law asks, the times), because only the first row a person matches counts. A new row goes in at its place in that order and changes no grade. | `13_content.md` §5, row H: occasion rows leave the integrator and go to PROMPTS (part 4 rule 5 already says so). `12_verbs.md` W7 stands. |
| F2 | the same key: a person who matches two rows | `uprooted` to `migrate` (L4, `ED-SE-0076`) and `dearth` to `petition` (OCC-1) both fit a hungry resident. `13_content.md` D8 and OCC-1 say "`migrate` is on no row" | `uprooted` sits above `dearth`. Dearth holds before hunger does (a failed harvest and thin stores), so residents petition first and leave only once hungry. D8's sentence means no *content* row answers with `migrate`. | OCC-1: "`migrate` is on no row of this card; the `uprooted` row is L4's". `13_content.md` D8: the same clause. |
| F3 | the same key: a grade raised in play | `13_content.md` D6 (the assize card raises the `matter` row's grade) against S9 (the loader holds the grades to one order) | The raise stays inside the row's own band (what office or law asks). It never lifts `matter` above a trouble the person is party to. | `13_content.md` D6 gains that clause. GRADES is unchanged. |
| F4 | `rosters.yaml: read_to_addressee` | L5 (change 3: `dispensation: [warrant, open_case]`); change 17 (the peace form, C29); `13_content.md` K04 and CRT-2 (the accused and witnesses learn the date); DEC-4 (needs change 3); part 2 M.D2 (when it arrives) | Order: L5, then NOTICE owns the key. BONDS' peace row and anything CRT-2 needs are asked of NOTICE by name. CRT-2 adds no row for the accused, who is reached by L5's `open_case` row; it asks for one only if witnesses are shown not to learn the date through change 8's sitting news. M.D2 edits when, never whether, and only on the spine. | `13_content.md` K04's owner cell: `read_to_addressee` comes out; "asks NOTICE" goes in. |
| F5 | the per-verb time fact in `verb_table.yaml` | part 2 DAYS-DATA/1 (a top-level `reach:` block: how it reaches, days, small thing) against the verb interrogation's T1 (a `time:` column on every row, twelve classes) | **One home: the `reach:` block**, keyed by verb and off the rows, so tracks editing rows on `main` do not collide with it. No `time:` column. `order` and `desk` are not values anywhere (F6, Q-answered 1). The block gains one value, F9. | `12_verbs.md` K10 and T1 already say this. DAYS-DATA/1 takes the corrections in §2 below. |
| F6 | "is this addressed to someone under you" | `10_decisions.md` O1 (a new predicate in `state/gate.py` beside `may_wage`); `11_time.md` X21 and DAYS-DATA/2 (`queries/world_q.py::under`, composed from `commands` and `faction_q.subordinates`); the interrogation (each order verb's own command-basis precondition) | `queries/world_q.py::under`, once. It composes readers that exist; the state layer is not where a query over offices and oaths belongs. The predicate V6 adds beside `may_wage` (who may declare war) is a different one and stays. | `10_decisions.md` O1's owner cell. |
| F7 | deleting `rosters.yaml: management_orders` | O1 (when the relation lands); `13_content.md` decision 3 and D3 (in the commit that lands `order_kinds.yaml`); the interrogation's T1; DAYS-DATA/2 and ORD-1 (the day core alone) | The day core (M.C) deletes it, because it rewrites the three functions that read it. Nobody fills it. If the spine does not merge at the head's 22:00 test, the coordinator queues one item for `main`: `under` replaces the list's three readers and the list goes. An empty list is not left in place past this plan. | `13_content.md` decision 3 (last sentence) and D3; `10_decisions.md` O1's "after" cell. |
| F8 | regard for the giver of an order | L5, change 14 (`decision/choose.py::stance_referent`, and the sign on `evade / defy`); `11_time.md` X14 and M.D5 (`decision/choose.py::settle_answers`) | `stance_referent` is the one owner. M.D5 adds no weight (its card already says so). | `11_time.md` X14's owner cell. |
| F9 | an act that changes a standing rule | `10_decisions.md` C13 (a free cost fact on whichever rows set one); the interrogation (three rows do today: `establish`, `marshal`, `order_unit`); `11_time.md` §4 and part 2 §7 ("no verb does it"; dropped) | The three rows are standing-rule acts: no days, no count. No new verb is built for tolls or laws. DAYS-DATA/1 lists all three under `writing`, where they would spend a written piece; they get their own value, `rule`. | DAYS-DATA/1: a ninth value `rule` for those three rows. DAYS-CORE's "second count" row: "a standing rule does not count". `11_time.md` §4 and part 2 §7: "a *new* verb that changes a standing rule". |
| F10 | whether an order was answered | L5, change 13 (unanswered at the last stage counts as a refusal, V4); part 4 ORD-1 (`order_obeyed`, the fact that shows the deed done); part 2 M.D5 (the receiver may put an order off; its card asks how that differs from silence) | Three readings of one thing, in this order. Change 13 reads "answered" from `rosters.yaml: writ_answers`, not from two verb names. Putting off is an answer the giver learns, added to that list by M.D5; it does not stop the last stage falling due. ORD-1's fact is what change 13's consequence reads at the last stage: answered "I will" with the deed not done counts once, as silence does. | `12_verbs.md` §1 (L5, item 2) says the first. M.D5's design page takes the second as settled. ORD-1 is unchanged. |
| F11 | what an order may name | `12_verbs.md` T5 and W-dispatch (`errands` returns person and place); part 4 LAW-2 (`order_kinds.yaml`: five kinds, each with its deed and the fact that shows it obeyed); `13_content.md` D2 (`arrest` is not an order kind) | `order_kinds.yaml` is the one list of deeds. W-dispatch carries the person and the place and reads the deed from that list; T5 adds no second structure. An arrest is an errand whose paper cites a warrant (change 7). | `12_verbs.md` T5 is read with this row. |
| F12 | `queries/world_q.py::WorldReader`, `data/requires.py` | L4 (21a); L5 (14a, "addressed to you and unanswered"); REFUSE (owner; change 4 step 2) | L4 merges, then L5, then REFUSE's first item. | The head's §5 table, REFUSE row: its first merge waits on L4 **and L5's second**. |
| F13 | the dearth reading | `13_content.md` K02 ("the same reader ... registered in `ERA_CONDITION_READERS`"); part 2 HARDSHIP/1 (owns the `dearth` row there); part 4 DTH-1 (a reader of one place; "do not touch" the table) | The cards stand: HARDSHIP/1 owns the row, DTH-1 is a separate reader of one place. The line itself is one configured value (§2, N3). | `13_content.md` K02's owner cell. |
| F14 | amending AX-5 | `10_decisions.md` C24 ("first, with A1"); part 4 DRW-1 (in the commit that builds the draw); part 2 ARCH ("do not touch AX-5") | DRW-1, in the same commit as the code that needs it. | `10_decisions.md` C24's "after" cell. |
| F15 | ending a war | `11_time.md` S3a (`world_q.py::at_war`: peace is the release of the commits that wage it); change 17 as `02_verbs.md` gives it (`side_in`); SPANS/1 ("not `at_war`: WAR") | WAR owns `at_war` and its rule is not changed: a war ends when the commits that wage it are released. BONDS' peace item makes acceptance of the terms release them. S3a's test is the test. | none; part 3's BONDS card names `at_war`'s rule as given, not `side_in`. |
| F16 | the journey and the homeless | L4, 21a (a person with no location may set out for anywhere); part 2 M.D1 (while riding, a person is in no place) | 21a's relation reads "their place was closed by an event", never "has no location". M.D1's journey is a state the relation can tell from homelessness. | `12_verbs.md` §1 (L4, item 1). M.D1's card gains: "a rider is not homeless for change 21a". |
| F17 | `T0` to `T6` and the M rows | the verb interrogation's day items; `11_time.md` M.A to M.D8 | They are the same pieces. Part 2's cards build them; part 3 schedules none. | `12_verbs.md` §3 says so. The head's §5.1 row for verbs reads `12_verbs.md`, not `12a`, `12b`, `12c`. |

## 2. One number set two ways

| # | the number | set where | decision | text that changes |
|---|---|---|---|---|
| N1 | days for each verb | DAYS-DATA/1 (found and build 30, restore and craft 20, surveil and research 10, a small thing 1, `covenant` 3, an army 10 a leg) against the interrogation's §6 (build, found and research 1; restore, surveil and `work` 10 to 30; raze 10; train 10; `covenant` 0; march 7 a leg) | The card's figures, which are `11_time.md` X12's. Every one is a configured value and none is a rule, so the interrogation's differing figures are not adopted and nothing waits on them. | none in the card. `12_verbs.md` K10. |
| N2 | which verbs are small things, and which spend a count | DAYS-DATA/1 (small: tell, lie, interview, train, challenge; `utter` a meeting; `covenant` in person; create_record, forge, survey alone) against the interrogation (in passing: utter, tell, lie; create_record, forge, survey and `covenant` written pieces) | Four corrections to the card, each from a decision and not from a new judgment of the verb. (a) `utter` is a small thing: it only tells (X8's own test), and as a meeting the commonest speech would spend one of five. (b) `covenant` stays in person (C29: only the peace form travels by letter). (c) A paper made and sent to nobody (create_record kept, forge, survey; `transfer` from one's own store) spends no written piece: the cap is on what is sent (X5's standing, "to prevent spamming"). (d) F9's `rule` value. Everything else in the card stands. | DAYS-DATA/1: `utter` added to small things; `transfer` noted as written only through an office. |
| N3 | the dearth line | DTH-1 (a new fixture, stores below two seasons' need); HARDSHIP/1 (two keys for the crossing); DRW-1 and DEC-2 (a card condition, "stores above two seasons' need") | One configured value, owned by HARDSHIP/1. DTH-1 and the card condition read it and add their own second condition. | DTH-1: "reads HARDSHIP/1's value" in place of "a new fixture". |
| N4 | what ends an era of peace | `10_decisions.md` C17 (a war that has stood two seasons, R29); `11_time.md` S4 and SPANS/3 (any major trouble that has stood two seasons; "our call") | A war, as Jordan's words have it: "a war lasting two seasons ends an era of peace because a war broke out". Any other major trouble keeps the realm from *entering* peace (R19) and keeps the game from ending (S8), and ends no peace. | SPANS/3's "from peace" row and its first setting; `11_time.md` S4, third sentence. |

## 3. One ruling read two ways

| # | the ruling | the two readings | decision | text that changes |
|---|---|---|---|---|
| R1 | R11, "five you start; what comes to you does not count", for a meeting or fight held on an order | `11_time.md` X7 and DAYS-CORE (it spends one of the five of whoever holds it); the verb interrogation (the person ordered spends days only; `arrest` and `seize` never count) | X7 is the default: the one carrying the order starts the meeting, and R11 caps what a person starts. The answer to the order is free. Both readings are defensible and give different games, so it is question 9. | `12_verbs.md` K7. No card changes. |
| R2 | R3, R9, R14, R23, for when the amended architecture rows land | `10_decisions.md` C11 ("first", before the code; its test fails if row 15 is unamended "when D-work opens"); `11_time.md` J1, part 2 rule 1 and the head's J6 (the text and the whole spine are held from `main` until Jordan has read the words) | The hold stands. C11 means before the code reaches `main`, not before it is written on the branch. | `10_decisions.md` C11: "after" reads "before the spine merges", and its test reads "when the spine merges". |
| R3 | R2, "five written pieces you start", for official acts aimed at nobody under you | the verb interrogation (a free `desk` class; its question 1); `10_decisions.md` C6, C7 and `11_time.md` X5, X6 (every written piece that is not an order counts; a first reply is free; a call to a sitting is an order only when all called are under the caller) | C6, C7, X6. No `desk` class. A charge, a pardon, a declaration or a claim made of one's own motion is a written piece; made in answer to something brought to the actor, it is free. | `12_verbs.md` K2. DAYS-DATA/1 already lists the five under `writing`. |
| R4 | X24, terms counted in seasons | DAYS-CORE (the challenge window stays in seasons); the verb interrogation's T3 (convert it to days) | It stays in seasons. | `12_verbs.md` K4. |
| R5 | the hold on prompts for army orders and dismissal | `11_time.md` §5 (held until M.D5); `10_decisions.md` V5 (the dismissal row waits only on V4 and the `revoke` repair); the verb interrogation (making thirteen acts free got none of them used in its run, so free orders do not replace the rows) | The rows are added when their producers land and do not wait for M.D5. Their worth is not tuned until the day season merges or is dropped (the head's rule). | `11_time.md` §5, "Held until a piece here lands": army-order and dismissal prompts come out of that sentence. |
| R6 | `ED-SE-0076` and D8 | see F2 | see F2 | see F2 |

## 4. A question asked of Jordan in one file and answered in another

| # | asked in | answered by | so |
|---|---|---|---|
| A1 | the verb interrogation, question 1 (are a ruler's or judge's official acts free?) | `10_decisions.md` C6, C7; `11_time.md` X6 (R3 above) | not asked. It is an overrulable call; its cost is named in `12_verbs.md` §4. |
| A2 | the verb interrogation, question 2 (should rulers be able to set a toll or a law?) | `10_decisions.md` C13; `11_time.md` §4 (F9 above) | not asked, and not built in this plan. |
| A3 | the verb interrogation, question 3 (do called-up villagers lose their labour?) | nothing in this plan reads it; the interrogation itself recommends it as later work | not asked. Until someone designs it, an army costs its villages nothing. |
| A4 | `11_time.md` J3 (a war is settled but its prisoners are under sentence: is it over?) | `10_decisions.md` O9, on R27 ("nothing from it is still held") | answered: no, it is not over. Not asked. Part 2 §7's J3 row comes out. |
| A5 | `11_time.md` J5 (how is the ending told if someone else brings the peace?) | `10_decisions.md` O10; R28 | answered: it ends for everyone and is told from where the player stands. Not asked. Part 2 §7's J5 row comes out. |
| A6 | part 4 §9 (are the Wardens a faction?) | the card itself: "the coordinator answers or drops it" | not Jordan's. |

## 5. Calls that stand unless Jordan overrules them

Not questions. Each is decided, and each costs something in play that he may not want.

- **A refused approach costs the day and none of the five** (C9, X2). It reverses his earlier A-62; see question 8.
- **Only a war ends an era of peace** (N4). A famine two seasons long does not.
- **A ruler's or judge's official act of their own motion is one of their five written pieces** (R3). A judge who
  charges people unasked has five such acts a season, shared with their letters.
- **Silence to an order counts as open refusal, and three seasons of it prompt dismissal** (V4, V5).
- **Wiping out a line ends a quarrel with it** (`11_time.md` S3d).

## 6. Questions for Jordan: the one list

Nine, from every file. Each is built on its default meanwhile, and none stops a session. The workplan head's own
questions about process (its J1, J2, J3, J7) are not repeated here.

| # | question | also numbered | default built on | what it means in plain words |
|---|---|---|---|---|
| 1 | Who may declare war? | `10_decisions.md` J1; head J5 | Only the holder of a faction's head seat, and only where some seat of that faction can wage war. | In the saved runs four wars in five were declared by people who were not heads. Under the default those are refused: wars are few and are acts of state. If lesser lords may declare, wars are frequent and local. |
| 2 | Do the held threadwork verbs (`tie`, `knot`, `thread_read`, `telling_privacy`) come back, now that you have asked for threadwork events? | `10_decisions.md` J2; `13_content.md` J3 | They stay held. | The tear appears, spreads, and can be examined, researched and reported. Nobody can work on it by threadwork. |
| 3 | Which treaties count as control of the peninsula? | `10_decisions.md` J3; `11_time.md` J2 | Only one in which the other side accepts your faction as holder of the realm's highest office and keeps its own lands. | A win by diplomacy needs every rival to concede the top seat. If any alliance counted, a diplomat could win by signing papers that bind nobody; if none did, conquest would be the only road. |
| 4 | Canon `GD-1` ends the game on Accord and Political Stability, two numbers the game no longer has. Will you amend it? | `11_time.md` J4; the second half of `10_decisions.md` J3 | The code reads "no major trouble stands" in their place. Canon is not edited. | Until you amend it, canon and the game say different things about how the game ends. |
| 5 | How far does Parliament bind the sovereign? | `10_decisions.md` J4; `13_content.md` J1 | The built rule stands: a cession or a levy needs a council's recorded vote. Parliament is given members so the vote can be had. | Under the default Parliament can stop a sovereign. Under the early writing it advises and the sovereign's refusal is final, which makes the crown much stronger. |
| 6 | May the cast grow past the 46 named people? | `13_content.md` J2 | No. A new seat is held by one of the 46 or left empty; a place's holder answers for its people. | Local heads, bishops and the Restoration's three leaders do not exist as people. Villages and sees have nobody of their own to act for them. |
| 7 | What are the castes? The ending needs caste politics settled, and the game holds no caste. | `13_content.md` J4 | None is authored. The ending does not test caste. | The game can end with questions of caste untouched, because it cannot see them. |
| 8 | The ninety-day season rewrites five ratified architecture rows. One of them reverses your earlier ruling that a refused approach costs a slot, on the strength of "I think proposing a refused scene shouldn't cost a slot". Are the words yours to approve before the day season merges? | `11_time.md` J1; head J6; part 2 rule 1 | Yes: it is built on its own branch and not merged until you have read the text. A refused approach costs the day and none of the five. | If you would word a row differently, the text changes. If you did not mean to reverse the earlier ruling, being refused costs one of the five again. If you do not answer, the game keeps five laps a season. |
| 9 | When an officer holds a meeting, makes an arrest or fights because they were ordered to, does it use one of their own five? | new: `11_time.md` X7 against the verb interrogation | Yes. | Under the default an officer carries out at most five such orders a season and puts the rest off, so a lord needs several officers. If no, a lord with willing officers meets, arrests and fights through them without limit, held back only by their days. |

Two more from the day-season design pages (`14_days_design.md`), both affecting only the held spine:

| 10 | Must a judge be at the court to judge? | M.D6 | Yes. | At seed 0, 36 settlements have a bench and a judge stands in 7 of them, so there are fewer rulings. If no, judges rule from wherever they are. |
| 11 | Is every office holder out of reach of a passing word, so that one must go and see them? | the time model's X8 | Yes. | That is 33 of the 46 named people: speaking to them costs a meeting. If no, a passing word reaches them free. |

From the instrument cards (part 5 §9), neither urgent: `examine` carries "no lean" on all seven temperament axes, which keeps
requirement R-06.a unmet, and giving it one is content; and one mass-battle test is recorded as failing on a gap that
holds at 160 battles (`test_per_cell_break_subsumes_the_body_level_one`), which needs a ruling on which behaviour is right.

One thing only Jordan can supply, which is not a decision: an export of the Valoria wiki (`13_content.md` §6).

## 7. Not settled here

- Part 3 of the plan did not exist. F1, F4, F10, F11, F15 and R5 are written for its cards to take.
- N2 (c) rests on reading the written cap as a cap on what is sent. If Jordan meant all paperwork, `create_record`,
  `forge` and `survey` each spend a written piece.
- "Only the first matching row counts" (F1, F2) is as the verb design and `13_content.md` report the loader; it was
  not read from code here.
- No collision was looked for inside a single file, or in the cards not listed under "Read for this file".
