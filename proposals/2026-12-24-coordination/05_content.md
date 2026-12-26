# Content-and-events work, collated for reconciliation

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing, rules nothing.

Source: branch `claude/hopeful-heisenberg-8v2k8d` at 79b578b13, `proposals/2026-12-23-content-and-events/`, parts 00 to 11 ("CN 00" to "CN 11"). Compared with VD (`claude/friendly-cannon-gku8qu` at 562c3a578, `proposals/2026-12-23-verb-design/`; "VD 8" is change 8 of its `02_changes.md`) and TM (`claude/quirky-davinci-5ti0g2` at e54c34d8e, `proposals/2026-12-23-season-time-model_part2` to `part11`; TM's other parts were searched by heading only except 2, 9, 10, 11). `01_rulings.md` and `02_verbs.md` in this directory index the rulings and the verb changes; they read an earlier head of CN.

This file adds no design. Play figures and "nothing does X" claims are CN's own and were not re-run. Sizes (S a row or a few lines, M one function and its test, L several owners), the "buildable" column and the file split in §3 are this collator's planning estimates, not CN's.

Sections: 1 standing of claims; 2 buildable pieces; 3 parallel tracks; 4 open questions; 5 disagreements with VD and TM.

**Core finding (CN 00 §1).** The loop has machinery for courts, orders, war, news and office, and little content that says when to use it or what follows. A piece counts only when it is written, loaded, called up, used, carried forward and met by a non-ruler (CN 00 §2). It passes when, in 2 of 3 seeds against a control with the row removed, the act is about the affected person or place, its actor held the fact, it was not refused, it is absent in the control, and something it changed is read later (CN 00 §3).

## 1. Ruled, proposed, assumed

### 1.1 Ruled by Jordan (as recorded; CN cites them)

Rows opened for this collation (`ED-IN-0517`, `ED-WR-0076` to `0079`, `0081`) are on CN's branch. `ED-IN-0517`, `ED-WR-0077` and `0081` were checked and are **not on `main`**.

| ruling | says |
|---|---|
| `ED-IN-0517` | events no character causes are needed (weather, climate, threadwork, foreign actors); event decks, perhaps a strife deck; the October "no" is struck. "A card never chooses or acts for a character" is recorded there as an assumption |
| `ED-WR-0076` | the Calamity site (T15, the Southernmost) is a former populated region. "Cities stand, nobody lives there" is an assumption (`01_rulings.md` C31) |
| `ED-WR-0077` | each world starts with an old grievance, at the start only |
| `ED-WR-0078` | a settlement group is not tried; once local offices exist the place's leader answers ("follow recommendations") |
| `ED-WR-0079` | foreign powers act by envoys and trade; no armies for now (same answer) |
| `ED-WR-0080` | trace each subject through the whole history; fill silences from research, marked as infill (a reading of two questions; not opened here, taken from `01_rulings.md`) |
| `ED-WR-0081` | the Valoria wiki is the root of the lore; later changes stand over it. CN has not read it |

Earlier rulings CN relies on, **not re-opened here**: changes to peninsular society come from characters' choices (2026-08-31); stored counts belong to the game (`ED-IN-0343`, `0345`); one parliament and who sits (`ED-IN-0353`); Mayor, Community Leader, Family Head are titles (2026-09-02); threadwork in scope (`ED-WR-0010`); the cast is closed at 46 named people for now (`ED-WR-0011`); peace is each committed person releasing (`ED-IN-0288`); Löwenritter a sub-faction of the Crown, Risk Breakers guard the royal house (`ED-IN-0293`); Schoenland neutral (`ED-IN-0356`); the Church owns its own territory (`ED-IN-0342`); keep the 25 verb rows (`ED-IN-0515`); deck answers A-50, A-51, A-52; March 2026 ballot answers on people (R-69, R-70, R-72, R-75). CN also reports the 24 December ruling on pardon, surrender and inheritance, and says it did not find the row (`01_rulings.md` gives it as `ED-FA-0080`).

### 1.2 Proposed (none ratified; CN 00 says merging ratifies neither order nor card design)

The order of work (CN 00 §4); the six-part "content counts" rule and the control test; the one-deck design, card families and card schema (CN 01); every owner file and step in CN 02; the offence, order and occasion tables (CN 04); every "owner" column and fill order in CN 05 to 11.

### 1.3 Assumed (marked as such in CN)

- All of CN 04: `[ASSUMPTION; medium; Jordan to correct]`, none built or loaded.
- Card limits: one season card per territory and three per realm a season, no recurrence in a territory for eight seasons, k² eligible cards for k draws (CN 01 §4).
- The number of seasons below which stores "will not last" (CN 04 §4).
- Every "PROPOSED INFILL" block (CN 05, 06, 07, 08, 09, 11): historical analogues, some from unopened web summaries or memory.
- Standing policy CN invokes: other content is drafted, shipped switched on, marked and listed for correction (v16 §1.2 pt 2; v16 is spent).

## 2. Buildable pieces

Paths are under `engine/season/` unless they start at `references/`, `systems/`, `modules/`, `architecture/`. **DATA** = content rows; **code** = a new effect, reader or loader field. **Ready**: **yes** = no further design or ruling (numbers and names marked as assumptions); **design** = a mechanism or schema is not yet specified; **ruling** = blocked on §4; **reconcile** = §5 first. "Step" is CN's order of work.

### 2.1 Routes the rest uses (steps 0 to 2, 4)

| id | piece | files | kind | needs | size | ready |
|---|---|---|---|---|---|---|
| K01 | Repairs: `restore` and `revoke` chosen again; an errand is not a warrant | `rosters.yaml: occasion_answers, warrant_sourced`; `queries/world_q.py`; `loop/effects_governance.py` | code | **owned by VD** (7, 15, 16 row 1, the `revoke` repair) | M | yes, in VD |
| K02 | `dearth` occasion: harvest failed and stores will not last; holder moves or buys grain, residents petition | `rosters.yaml: occasion_answers`; a fact reader in `queries/` | code + DATA | nothing. CN asks to measure first how often it holds (0, 1, 0 of 20, 13, 14 hunger sightings in a failed territory) | M | yes |
| K03 | Offence list and a sentence each (11 rows, CN 04 §2) | `rosters.yaml` (new table) | DATA + loader | VD `open_case` charge repair | M | reconcile (D1) |
| K04 | A case is heard: judge calls a sitting; bench, accused, witnesses learn it; court by the judge's seat; one source for the half-win sentence | `rosters.yaml: occasion_answers, read_to_addressee`; `loop/effects_information.py`; `loop/matter.py`; `data/arrangements.py` | code | VD 3, 8, 23 (same work) | L | reconcile (D4) |
| K05 | Sentences performed (surety, adjournment, precedent, loss of office or standing, acquittal); appeal | `loop/effects_information.py::_eff_determine`; `arrangements.yaml: disposal` | code | K04 | L | design |
| K06 | Matter tags, so what people want and believe bears on a sitting (`sigma.py:2712` sets `bears = {}`) | `rosters.yaml` (tag column per matter or charge); `seam/wrappers/sigma.py` | DATA + code | K04; CN says it unblocks little before sittings happen | M | yes (the topic list is infill) |
| K07 | Evidence tied to the matter; precedent, debt, confession as proof; seeded charters and decrees | `seam/wrappers/sigma.py::_items_of`; `boot/realm.py`; seed data | code + DATA | K06 | L | design |
| K08 | Order kinds (8, CN 04 §3); an order is obeyed as the deed it names | `rosters.yaml` (new `order_kinds`); `loop/effects_information.py`; `queries/world_q.py` | DATA + code | K01; VD dispatch repair; TM R13 | L | reconcile (D2, D3); "bar the road" needs a new effect |
| K09 | Dues, remission in a bad year, unpaid wages, tithe | `order_kinds`; `instruments.yaml`; a due on the place | code + DATA | K08 | L | design (rates, dates, refusal) |
| K10 | One home for aims; a person argues their own want, not test text (`boot/realm.py:154 wants_of`) | `goals.yaml`; `references/npc_registry.yaml` (`goals`, new `beliefs`); `boot/realm.py`; `data/cast.py` | code + DATA | nothing | M | yes |
| K11 | A card effect that puts a fact in a head; strife start cards (two drafted: unpaid garrison, old forgery) | `data/tensions.py`; `tensions.yaml`; nine strife categories as data; `boot/realm.py` | code + DATA | nothing; check against the grievance trigger's threshold | M | yes (`ED-WR-0077`); deck file shared (D5) |

### 2.2 Deck, weather, outside events (step 5)

| id | piece | files | kind | needs | size | ready |
|---|---|---|---|---|---|---|
| E01 | One deck: season draw, families, eligibility, limits, recurrence read from the record; write-table rows; AX-5 gains a fourth way the world moves | `data/tensions.py`; `tensions.yaml`; `loop/matter.py`; `write_matrix.yaml`; `architecture/meta/01_AXIOMS.md` | code | K02 | L | reconcile (D5) |
| E02 | Weather cards: drought, storm on the quay, rot in the granary, hard winter | `tensions.yaml`; a set-spell effect | DATA | E01; storm needs `restore` and a time rule; winter needs a time rule and duchy reach | S each | yes for drought and rot; others design (D10) |
| E03 | Disease: hearth fever, camp flux | `tensions.yaml`; healing skill in `references/npc_registry.yaml` | DATA | E01 | M | yes |
| E04 | Outside: Katepano instructed, Schoenland ship late | `tensions.yaml`; a way for an event to inform one person; an office or second person for Schoenland | DATA + code | E01 | M | design (news to one person; a second person against the closed cast) |
| E05 | The Southernmost: places, two gate camps, things to find; harm on arrival; spread switched on from the oscillating ground; "Failing together" card | `systems/settlements/valoria_geography_v30.yaml`; `rosters.yaml` site kinds; `boot/realm.py`; `loop/matter.py`; fixtures (`wound`, `lattice_coupling`) | DATA + code | E01 for the card only; places need nothing | L | places yes; spread design (weight, H-235) |
| E06 | Forgetting: what a visitor keeps | `loop/witness.py` | code | E05 | M | design (CN 11: the ruling is facts kept, not knowable; older texts say memory lost) |
| E07 | Records, clues, hidden places for `examine`, `research`, `surveil` | `boot/realm.py`; `modules/fieldwork/`; seed data | DATA + code | nothing for seeding | M | yes to seed; deeper inquiry design |

### 2.3 Institutions, people, places (steps 2, 6, 7; data with few readers is filled with the first step that reads it)

| id | piece | files | kind | needs | size | ready |
|---|---|---|---|---|---|---|
| I01 | Parliament members and a bench (`ED-IN-0353`), speaker, roll, quorum | `offices.yaml`; `rosters.yaml: office_bodies`; `boot/realm.py` | DATA + code | nothing | M | yes for members |
| I02 | Summons and sitting: who, when, for what; unblocks requisition and cession (27 of 28 refused) | `arrangements.yaml`; `rosters.yaml`; `queries/world_q.py` | code | I01; VD 8 council row | M | ruling Q1 for how far it binds |
| I03 | Local officials: a head per settlement, community leader, family head; lords, counts | `offices.yaml` (by template per rung); `boot/realm.py` | DATA + code | K08 | L | ruling Q6, Q7 (who appoints; counties); who holds them with a closed cast is unsaid |
| I04 | Crown: ministers, magistrates, Rectorates, court absence | `offices.yaml`; `goals.yaml`; `instruments.yaml` | DATA | I01 for nomination | M | yes (infill) |
| I05 | Church: sees, clergy, parishes, electors, ranks with gates, investigation stages, jurisdiction by holder, sanctions, rites, tithe | `offices.yaml`; `arrangements.yaml`; `instruments.yaml`; `rosters.yaml` | DATA + code | K04; K09 for tithe | L | ruling Q2 to Q5; jurisdiction (ED-670) is written |
| I06 | Löwenritter: marshals, knights, pay, oath and what a release does (the Split), Peace and Investigator seats, heir for a coup | `offices.yaml`; `cohorts.yaml`; `arrangements.yaml`; `rosters.yaml: successions`; `queries/` | DATA + code | I-pay needs K09 | L | seats yes; Split and pay design |
| I07 | Risk Breakers: commander, agents, covert acts, exposure, safe houses, an enemy (cults, criminals: unwritten) | `offices.yaml`; `rosters.yaml: covert_kinds`; `venues.yaml`; `goals.yaml` | DATA + code | I02 for inquiry | L | seats yes; debt and enemies design |
| I08 | Guilds: trades, ranks, roll, court, charters | `rosters.yaml`; `offices.yaml`; `arrangements.yaml` | DATA + code | G01 | M | design (which trades exist where is unwritten) |
| I09 | Restoration cells and stages; Wardens as a body; town holders | `rosters.yaml`; `goals.yaml`; `offices.yaml` | DATA + code | K11 | M | Wardens yes; Restoration leader unruled, and R-75's three people meet the closed cast |
| I10 | Succession order, regency, what "unfit" means | `rosters.yaml: successions`; `offices.yaml` | DATA + code | - | M | ruling Q8 |
| P01 | Named people: beliefs, goals, traits, secrets, relations, kin, attributes (81 of 460), command and healing | `references/npc_registry.yaml`; `references/names_index.yaml` (former names); `rosters.yaml: lifepath_templates` | DATA | K10 (`goals` is unread today; `beliefs` and `secrets` are new fields) | L | yes for most; contradictions in §4.2 |
| P02 | A side for each of 54 cohorts | `cohorts.yaml` and its loader | DATA + code | - | S | yes |
| P03 | Who knows of whom by standing (`ED-IN-0334`) | `queries/person_q.py` | code | - | M | design |
| P04 | Arcs as condition rows ("what they would do") | a new rows file beside `goals.yaml` | DATA + code | K10 | L | ruling (CN 10: ask before building) |
| S01 | Places differ: names and descriptions read into the world, per-settlement site and venue overrides, Varfell seat no longer a copy of the capital | `boot/realm.py:2497`; `venues.yaml` (new per-settlement block); `rosters.yaml: site_endowment.settlement`; geography file | code + DATA | - | M | yes; a new site kind needs a yield or verb that reads it |
| S02 | Sub-places, Goldenfurt and other local people, local custom, past events per settlement | `venues.yaml`; `references/npc_registry.yaml`; seeded claims | DATA | S01 | L | people blocked by the closed cast; places and claims yes |
| S03 | Cohorts split into households with heads | `boot/realm.py`; `cohorts.yaml` | code | I03 | M | design |

### 2.4 World custom, goods, war, land, thread (steps 3, 6, 8)

| id | piece | files | kind | needs | size | ready |
|---|---|---|---|---|---|---|
| W01 | Calendar and feasts; quarter days; gathering places as news pools | a new data file under `references/`; `loop/calendar.py` | DATA + code | TM days model | M | reconcile (D7) |
| W02 | Names for new people by heritage; `name` on places | a names file under `references/`; `loop/census.py`; geography file | DATA + code | - | S | yes |
| W03 | History: differing accounts of three events seeded as claims | `boot/realm.py`; seed data | DATA | K11 | M | yes; conquest date is open (Q9) |
| W04 | Marriage form and kin seeding | `instruments.yaml`; `npcs.yaml`, `cohorts.yaml` | DATA + code | - | M | design (no sex field; no births under the closed cast) |
| W05 | Legal standings, literacy, faith vocabulary and household rites | `rosters.yaml`; readers in eligibility and news | DATA + code | - | M | standings ruling Q10; literacy and vocabulary design |
| W06 | Counts and bands that change what people may choose (Church influence, turmoil), recovered triggers from before `245bd401d`; officers' occasion to seize | `rosters.yaml: clocks, casus_grounds`; `queries/world_q.py`; `queries/clock.py` | code + DATA | K04, K08 | L | design (feeds and bands unruled; TM part10 §4 overlaps) |
| W07 | War endings: peace and truce terms, ransom | `instruments.yaml`; `rosters.yaml` | DATA + code | VD 17 | M | peace in VD; truce and ransom design (D9) |
| W08 | Envoy, alliance, trade, marriage forms; neighbouring lands block | `instruments.yaml`; geography file `foreign` block | DATA | E04 | M | design |
| G01 | Goods and produce by place, coin and a mint, price bases | `rosters.yaml: matter_kinds, recipes`; geography file | DATA + code | S01 | L | design (which verb moves goods) |
| G02 | Works declared in play; works that blunt a disaster; authored armies; army upkeep; marches that gather a force; arms | `venues.yaml`; `boot/realm.py`; `references/troops.yaml`; `loop/matter.py` | code + DATA | VD 19 (armies), E01 | L | armies in VD; rest design |
| G03 | Regional climate, harsh winter on, pass closure, sea lanes, one distance scale, route pricing on | geography file; `rosters.yaml: season_terms`; `data/geography.py`; fixtures | DATA + code | TM | M | reconcile (D10); Hafenmark's coast Q3 |
| G04 | Named points of interest for `survey` | geography file `poi_catalog` | DATA | a reader | S | yes to write; no reader |
| T01 | A damage band per territory read from site condition; thread event cards; Church thread offence | `queries/`; `tensions.yaml`; `arrangements.yaml` | code + DATA | E01, E05 | L | design |
| T02 | Threadwork verbs and two-quantity Coherence | `verb_table.yaml`; `systems/threadwork/sim/` | code | - | L | held (`ED-IN-0515`); `ED-IN-0517` leaves their return open |
| V01 | What verbs lack beyond the above (CN 03): forged contents (`forged_key`), siege posture, electors and an occasion to vote, gifts and coin by `give`, a `migrate` reason | `rosters.yaml`; `offices.yaml` | mixed | VD owns most (19 to 21) | - | see VD |

## 3. Parallel tracks and file split

**Content files are shared far more than pieces are.** `rosters.yaml` alone takes rows from K01 to K04, K06, K08, I01, I05 to I07, S01, W05, W06, G01, G03. Loaders refuse unknown keys (deck), lack fields (cohort faction; per-settlement venues) or skip them (registry `goals`). So a short **serial schema step** comes first: the loader fields for K10, K11, P02, S01 and the empty `offences` and `order_kinds` tables.

After it, these can be authored at the same time, one session per row, no file in two rows:

| track | owns | pieces authored |
|---|---|---|
| A people | `references/npc_registry.yaml`, `references/names_index.yaml` | P01, K10 data, people parts of S02 |
| B places | the geography file, `venues.yaml` | S01, S02 places, E05 places, G04, G03 geography, I07 safe houses |
| C offices | `offices.yaml` | I01, I03, I04, I05 to I09 seats |
| D aims and cohorts | `goals.yaml`, `cohorts.yaml` | organisation aims for I-rows, P02, I06 bodies of men |
| E deck | `tensions.yaml`, `data/tensions.py` | K11, E02 to E04 card rows (E01's loop code is in track H) |
| F law and forms | `arrangements.yaml`, `instruments.yaml` | I05 sanctions and stages, I02 summons rows, W04, W07, W08 |
| G new files | names-by-heritage, calendar, strife categories, seed charters and histories (each new, under `references/` or a named seed file) | W01 data, W02 names, W03, K07 documents |
| **H integrator, one session** | `rosters.yaml`, `write_matrix.yaml` | all roster rows handed in by A to G and by the VD work |

Code files must be **serialised**, and VD writes to most of them: `queries/world_q.py`, `boot/realm.py` (VD 19), `loop/effects_information.py` (VD 17, 23), `loop/witness.py` (VD 13, 18; CN E06), `loop/matter.py` (VD 23; CN E01, E05), `queries/person_q.py` (VD 9, 11; CN P03), `seam/wrappers/sigma.py` (CN K06, K07 only: this is the one code track CN could run beside VD).

Cross-track references are by id (a seat, person, place or faction), so ids are agreed before authoring. Realm hashes are re-pinned by group, not per track.

## 4. Open questions for Jordan

### 4.1 The three CN 00 §5 puts to Jordan

| q | question | CN recommends | blocks |
|---|---|---|---|
| Q1 | How far does Parliament bind the sovereign? Early text: recommends, monarch decides and vetoes. Built consent rule: blocks outright | must be asked, may refuse; sovereign may override at a cost in loyalty | I02, I06 and I07 inquiry powers; also VD 8 step 4 (D11) |
| Q2 | Is the Holy See the head of the Church or a body above the Confessor, and who elects (bishops or the College)? | the head's office, elected by the bishops | I05 electors, sees, prelates |
| Q3 | Is Hafenmark on the sea? | yes, as the game data has it | G03 sea lanes, Gransol trade |

### 4.2 Raised in CN 07 to 11 as the owner's, not carried into 00 §5

| q | question | blocks | CN's lean, where it gives one |
|---|---|---|---|
| Q4 | Which sees exist; bishops between parish and Cardinal? | I05 | infill: one per duchy |
| Q5 | Tithe share, date, what refusal brings | K09, I05 | infill: a tenth yearly |
| Q6 | Who appoints a village or parish head? | I03, I05 | infill: lord nominates, bishop admits (parish) |
| Q7 | Do counties exist in play? | I03 | none |
| Q8 | What makes a monarch unfit; who speaks for the Imperial Court? | I10 | none |
| Q9 | Altonian conquest 122 years before Solmund (early lore) or about 50 after (canon)? | W03, history text | "check first" |
| Q10 | Which legal standings exist (who may testify, sue, own)? | W05 | infill: enrolled, free, unenrolled |
| Q11 | May arcs be built as condition rows? | P04 | ask first |
| Q12 | Facts about people: Ehrenwall's first name; Almud's sensitivity (registry 28, canon 0); Baralta childless or two sons; are "Cesare" and "Lorenzo" people? | parts of P01 | canon or the later record for the first three, owner to confirm |
| Q13 | Threadwork: what happens at stability 0; do held thread verbs return; map v2's second river | T01, T02, G03 | none |

Not listed by CN as a question but unanswered in it: **who holds the new seats** (I01, I03 to I07) and the three R-75 Restoration figures, given the cast closed at 46 (`ED-WR-0011`).

Many of these may be answerable without Jordan under CLAUDE.md §0; this collation did not test them.

## 5. Where CN appears to disagree with, or collides with, VD and TM

| # | CN | VD or TM | nature |
|---|---|---|---|
| D1 | offence table gives sentences per offence: detain or ban, plus oath, and "none" (CN 04 §2) | VD 23 defaults the sentence by court (crown custody, church ban) | VD names it and yields when CN's list lands. CN's "oath" sentences meet VD's hold on pardoning service |
| D2 | `arrest` is an order kind, "the only order that licenses arrest" (CN 04 §3) | VD 7: only a paper the `warrant` verb marked licenses arrest; an arrest citing an `issue` or `dispatch` paper is VD's failure case | **conflict** unless the `arrest` kind is the warrant itself |
| D3 | a new `order_kinds` list, apart from `management_orders`; orders by characters and groups | TM R13: an order goes to someone under you, and may replace the list; TM part9 §4 assumes a named person carries out every order; orders cost no days, travel at a rider's pace. VD: dispatch takes its kinds from CN | to reconcile: one definition of an order; groups as performers |
| D4 | occasions: bench -> `determine`, `speak`; accusation -> `open_case`; charged -> the act named; dearth; sickness | VD 8, 11, 14 to 16 write the same table (`party` -> `determine` only; `writ` -> answer the order); TM part11 §4 extends it with weights ordered era < regime < strife < arc < story | **collision**: VD 03: only the first matching row counts, so one situation must not get a row from each. Three writers |
| D5 | cards are drawn, with a start-only strife card; "no card should raise strife during play" (CN 01 §3, §5) | TM part10 §6: a strife card is called by a trouble crossing a line, "not chance"; relief hearing, succession sitting, parley, muster, assize | **conflict** (`01_rulings.md` C25). Both widen `tensions.yaml`, whose loader today refuses firing conditions |
| D6 | one waiting case gives its judge reason to sit (step 2; VD 8 agrees) | TM part10 §6: assize when cases at a venue pass N; one gathering per place at a time | two triggers for one sitting |
| D7 | infill proposes fixed courts: routine sittings (CN 05), one after harvest (CN 08), quarter days (CN 09) | TM: a season opens with accounts and a council; gatherings otherwise called by state or by a person | overlap to decide; nothing of CN's infill is ruled |
| D8 | "no reason to move is written anywhere"; put it in decision weights (CN 03); leaving is an act "theirs" (CN 01 §3) | VD 21(c), ruled `ED-SE-0076`: common people move only when hungry, homeless or in danger, by a new term | CN is stale |
| D9 | peace terms at step 6, with truce | VD 17 builds a `peace` form (letter or envoy) earlier; no truce | same work in two places |
| D10 | storm and hard-winter cards follow "the time model"; CN 11 wants about 20 km a day on a road and a harsh-winter arm; CN 09 gives 15 to 20 miles | TM part9 gives day values (road leg seven) and no weather or season-of-year rule (TM part5 §5 asks whether it matters) | **gap**: CN depends on a rule TM does not have; scales not cross-checked |
| D11 | how far Parliament binds is open; recommends override | VD keeps the levy licence (decided under delegation) and VD 8 offers no levy without the vote | depends on Q1 |
| D12 | step 0 does `restore` first | VD 03: build the row any time, but do not judge `restore` before 21(c) lands | ordering only |
| D13 | cites PR #772 `03_court_custody_seats.md` for errand against warrant; says the pardon ruling's row was not found | VD now has it as 02 change 7 and part `05`; row is `ED-FA-0080` | stale references |

No disagreement seen on: the season staying the unit for harvest and card draws (TM keeps a ninety-day season); a sitting held the season after it is called until the days model lands; armies written at world build (VD 19 does it); threadwork verbs held.
