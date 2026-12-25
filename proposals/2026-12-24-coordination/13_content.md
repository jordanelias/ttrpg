# World, content and events, institutions, people, settlements: adjudicated

## Status: PROPOSED (2026-12-24). Lane: IN. Reference under CLAUDE.md §0.05; builds nothing. An input to the stage-4 plan; merging it ratifies no row.

Adjudication of `05_content.md` (its K, E, I, P, S, W, G, T, V pieces, disagreements D1 to D13, questions Q1 to Q13).

| key | source |
|---|---|
| CN *n* | `origin/claude/hopeful-heisenberg-8v2k8d` at `79b578b13`, `proposals/2026-12-23-content-and-events/` part *n* |
| VD *n* | `origin/claude/friendly-cannon-gku8qu` at `562c3a578`, `proposals/2026-12-23-verb-design/02_changes.md` change *n* |
| TM 12 | `origin/claude/quirky-davinci-5ti0g2` at `43c59d319`, `proposals/2026-12-23-season-time-model_part12.md` |
| RUL | `01_rulings.md` in this directory (Jordan's words, by its own keys) |

**How to read a row.** *Standing* is Jordan's words with where they are recorded, or **our call** (decided here under
CLAUDE.md §0's five-step rule; overrulable). *Owner* is the one function or data file the fact lives in; paths are
under `engine/season/` unless they start `references/`, `modules/`, `systems/` or `architecture/`. *After* is what
must land first. *Shows it wrong* is the one-season or hand-built-world test (§0.4 cl.6) whose failure falsifies
the row; CN 00 §3's control (same seed, the row removed, 2 of 3 seeds) is the default form and is written
"control" below. Handles keep `05_content.md`'s ids so the two files join.

**What was not verified here.** No code was run. CN's play figures and "nothing does X" claims are CN's, single
reader and mostly single seed. Line numbers are the sources'. Confirmed to exist in this tree by name: the
`rosters.yaml` tables cited, `state/gate.py::purview_reaches`, `queries/person_q.py::known_persons`,
`queries/world_q.py::rungs_lacking`, `matters_awaiting`, `ERA_CONDITION_READERS`, `boot/realm.py::wants_of`,
`loop/census.py::_individuate`, `data/files.py`, `rosters.yaml: management_orders` (`orders: []`). Files named
`deck/*.yaml`, `offices/*.yaml`, `offences.yaml`, `order_kinds.yaml` and `references/names_by_heritage.yaml` do not
exist; they are proposed. Agrees with the sibling files `10_decisions.md` (C25, V1, its Parliament question) and
`11_time.md` (no winter roads; `management_orders` deleted) on every point they share, except that `10_decisions.md`
says "one deck file" where X0 here makes it one loader over a file per family. Rulings `ED-IN-0517` and `ED-WR-0076` to `0081` are on
CN's branch only, not `main`.

Sections: 1 the five decisions everything else hangs on; 2 disagreements D1 to D13; 3 buildable items; 4 dropped;
5 the file split; 6 for Jordan.

## 1. Five decisions the rest hangs on

1. **One occasion table, one writer, one row per situation.** `rosters.yaml: occasion_answers` takes VD's rows as
   the base (VD 8, 11, 14 to 16). CN adds a row only where VD has no row for the situation (`dearth`, `sickness`,
   `instructed`, `summoned`, `offence_known`). TM 12 B6's grades are a later column on the same rows, never a
   second table. Reason: only the first matching row counts (VD `03_order.md`), so two rows for one situation make
   one of them dead content.
2. **One deck, two ways a card is called, one loader.** *Drawn* cards (weather, sickness, tear, outside; and the
   start-only tension and old grievance) change only a physical or outside fact. *Called* cards are TM 12 B4's:
   a trouble past its line gives an office holder an occasion to call a gathering. Neither raises strife and
   neither acts for a character, so CN 01 §5 and TM 12 B4 both stand; TM 12 B4 says so itself.
3. **An order is one thing: a deed named, sent to a named person under you.** "Under you" is R13's test and
   belongs to the verb and time work. *What deed, and when it counts as obeyed* is the content, in one list.
   `rosters.yaml: management_orders` ships empty and is deleted when that list lands. `arrest` is not an order
   kind: only the `warrant` verb's paper licenses arrest (VD 7).
4. **No new named person is authored (the cast stays at 46).** New seats are data rows held by one of the 46
   where the writing names them, and otherwise shipped as never-held template rows. Parliament's members are the
   holders of seats that already exist. This is the default built on; the question itself is J2.
5. **Content authored now carries no day lengths, no winter and no time-of-year term.** TM 12 has no value for
   any of them and marks winter roads "my proposal; no such value exists". A card or order that needs one waits
   for the days work (`06_time.md` D5).

## 2. The disagreements

| # | decided | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| D1 | The offence row names the sentence; the court's default (VD 23) applies only to an offence with none. The first table uses only sentences the game can perform today, custody and ban; "oath" rows fall to the court default until K05 | our call (VD 23 already yields: "PR #771's offence list replaces the default when it lands") | new `offences.yaml`, read by `loop/effects_information.py::_eff_open_case` | VD 8, VD 23 | hand-built: two offences before one bench give two sentences; an offence with no sentence gives the bench's default | CN 04 §2's oath sentences, for now; one of the two half-win readings (`rosters.yaml` or `data/arrangements.py::kind_at`) is deleted by VD 23, builder opens both call sites first |
| D2 | `arrest` is removed from the order kinds. An order to make an arrest is an errand whose paper cites a warrant; the warrant licenses, the errand does not | our call; VD 7 is a correction of a false licence | `rosters.yaml: warrant_sourced` (VD 7) | VD 3, VD 7 | VD 7's own: an arrest that cites an `issue` or `dispatch` paper | CN 04 §3 "the only order that licenses arrest" |
| D3 | One list of order kinds; each row names the deed, its arguments and the fact that shows it obeyed. Sent only to a named person (the holder or leader of a place, a commander), never to a group. `management_orders` is deleted in the same commit | "it goes to someone under you" (R13, TM 2 §8 item 26); a group answering through its leader follows `ED-WR-0078` ("follow recommendations"); deleting an empty list is CLAUDE.md §0.2 | new `order_kinds.yaml`; obeyed-test in `queries/world_q.py`; "under you" stays VD's and TM's | K01, VD 13, VD 14 | hand-built: an order of kind `send_grain` is recorded obeyed only when the matching `transfer` exists; a refusal records the deed refused; an order addressed to a cohort is refused at load | CN's orders "by characters and groups"; TM 9 §4's open "list or test" (both: the list says what, R13 says to whom) |
| D4 | VD's rows are the table. CN's `waiting case` is VD's `matter`; CN's `the bench` is VD's `party` (answer `determine` only); CN's `charged` is VD's `writ`. CN keeps five new rows (decision 1). Grades come later as a column | our call | `rosters.yaml: occasion_answers`, written by the integrator only (§5) | VD 8 | loader test: two rows whose situation key matches the same fact are refused | CN 04 §4 rows `waiting case`, `the bench`, `charged`; a separate weights table from TM 11 §4 |
| D5 | Decision 2. Old grievance and tension are drawn once at world build. In play, drawn cards never touch a count of trouble; called cards wait for the trouble table (`06_time.md` S3c) and a count of how often each line is crossed | drawn events: "we need to have a way to generate events that are NOT caused by characters like weather and climate, threadwork events, external actors/nations" (`ED-IN-0517`). Called by state: "it's not chance so much as what are the saturations/aggregates ... what kind of strife card is called upon" (TM 2 §8 item 39). Start only: `ED-WR-0077` | `data/tensions.py` (the one loader and draw); card rows per family file (§5) | E01 | a drawn card in a control run changes a trouble count with no character act between; a called card appears in a world where its line was never crossed | CN 01 §5 read as "no strife cards in play"; TM 10 §6 "No draw" read as "no drawn cards" |
| D6 | One trigger at two strengths. A single waiting case gives its judge the occasion (VD 8 `matter`). The assize is the called card for the "cases unheard" trouble and raises the same row's grade; it adds no row and no second sitting. One gathering at a time in a place | our call | `occasion_answers` row `matter`; the line in the trouble table | VD 8 now; the card after S3c | two sittings open at one bench in one season for the same docket | TM 10 §6's assize as a separate trigger |
| D7 | No fixed court days. The only fixed gathering is the season's opening accounts and council (TM 9 §2). Every other sitting is called by a case, a missing vote, or a trouble past its line | our call; the opening council is in the text ruled as the model to design around (R23, "4 Yes") | `loop/calendar.py` (unchanged) | none | not a mechanism: nothing is built | CN 05 routine sittings, CN 08 the sitting after harvest, CN 09 quarter days (all infill) |
| D8 | Common people move only when hungry, homeless or in danger; no card or occasion row lists `migrate` or "leave" as an answer | "yes, and they move only when hungry, homeless or in danger" (`ED-SE-0076`) | VD 21(c) | VD 21 | a cohort moves in a season where none of the three holds | CN 03's "put a reason to move in the weights"; `migrate` in CN 01 §4's weather row |
| D9 | Peace is VD 17 and is built there. Truce and ransom are not built now (§4) | "Both as each method has pro and con" (`ED-FA-0058`) | `instruments.yaml` `peace` form (VD 17) | VD 3, VD 6 | VD 17's own: letters arrive and no war ends | CN step 6 "terms of peace" |
| D10 | Decision 5. Storm ships as harbour damage only; Hard winter is not authored; no distance scale is added by content | our call; time of year is unanswered (TM 5 §5 question 1) | none | `06_time.md` D5 | n/a | CN 04 §1's two time-dependent effects; CN 11's 20 km a day |
| D11 | Build on the consent rule as it stands; make Parliament able to meet (I01, I02) so consent can be given. No override is built | the licence stays: `ED-WR-0025`, ruled on delegation, overrulable. The strength of Parliament is J1 | `rosters.yaml: consent_acts` (unchanged) | I01, I02 | control: with members seated and a summons, at least one requisition is licensed where 27 of 28 were refused | CN's recommended override at a cost in loyalty, until J1 |
| D12 | The `restore` row is built whenever its turn comes and is judged only after VD 21(c) | our call (VD `03_order.md`) | VD 16 row 1 | none to build | VD 16's per-row test | CN step 0's "first" |
| D13 | Cite VD 7 and `05_court_custody_seats.md` for errand against warrant, and `ED-FA-0080` for pardon, surrender and inheritance | "Yes, yes and yes" (`ED-FA-0080`) | n/a | n/a | n/a | CN 00 §4 step 0's references |

## 3. What will be built

"Control" = CN 00 §3's test: same seed with only the new row removed, 2 of 3 seeds, the act about the affected
person or place, its actor holding the fact, not refused, absent in the control, and its change read in a later
season. Every test below is a **game-state** test in the **season-loop** lane unless marked. All content rows ship
switched on and marked `[ASSUMPTION; Jordan to correct]`, as CN 04 marks them.

**Before any of it (not game work):** the rows `ED-IN-0517` and `ED-WR-0076` to `0081` exist only on CN's branch,
and #771 conflicts with #768 in `references/id_reservations.yaml` and `registers/editorial_ledger_in.jsonl`. The
coordinator lands those rows on `main` first; every "standing" cell below cites them.

### 3.1 Schema step (one session, serial, first)

| handle | built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| X0 | A data family may be several fragment files merged by its one loader, which refuses an id met twice; applied to the deck, offices, venues and seeded claims | our call; precedent is one file per data family (`offices.yaml`, `venues.yaml`, `goals.yaml` beside `rosters.yaml`). Serves "work as much as possible across as many sessions as possible" (`00_register.md`) | the paths in `data/files.py` (the one anchor for every registry path); the merge in each family's own loader (`data/tensions.py` for the deck) | nothing | realm hash at seeds 0 to 2 is unchanged with the fragments present and empty; a duplicated id across two fragments refuses to load | `05_content.md` §3's single integrator for card and seat rows |
| X1 | Loader fields the data waits on: registry `goals` read and a new `beliefs`; a `faction` on a cohort; a per-settlement block in venues; a `family` and two effects (`seed_fact`, `set_spell`) on a card; empty `offences.yaml` and `order_kinds.yaml` with loaders that refuse unknown keys | our call (CN 02; `05_content.md` §3) | `data/cast.py`, `data/tensions.py`, the cohort and venue loaders, two new loaders | X0 | each loader refuses a misspelt key; hashes unchanged while the new fields are absent from data | none |
| X2 | Ids agreed before authoring: seat ids, place ids for the Southernmost, card ids, offence and order-kind ids, occasion row ids, in one list the tracks read | our call | `references/names_index.yaml` where a name; the id lists in X1's empty files otherwise | X1 | a track's file loads against another track's ids with no unknown-id refusal | none |

### 3.2 Routes: an occasion, a sitting, an order, a seeded fact

| handle | built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| K02 | A `dearth` fact (harvest failed and stores will not last a set number of seasons) and its occasion: the holder moves or buys grain, residents petition. The same reader is the dearth column the time work needs; it is written once | our call. First report how often it holds over three seeds (CN saw 0, 1, 0 of 20, 13, 14 hunger sightings; TM 12 C14 saw 9 of 17 territories short by season three: the two disagree and the count settles it) | one reader in `queries/world_q.py`, registered in `ERA_CONDITION_READERS`; row `dearth` in `occasion_answers`; the number in `data/fixtures.py` | X1 | control; and hand-built: a place with failed harvest and full stores does not hold the fact | a second dearth reading in `06_time.md` S3b |
| K03 | The offence list: eleven deeds the game can already commit, each tied to the event on record and a sentence of custody or ban | our call; all of CN 04 is assumption | `offences.yaml` | X1; VD's `open_case` charge repair | hand-built: a charge naming an offence not in the list is refused; `killing` is not chargeable for a death by illness | VD 23's default where a row names a sentence |
| K04 | CN's additions to VD's sitting: the court is chosen by the judge's seat; the accused and witnesses learn the date and have the `summoned` occasion | our call | `data/arrangements.py`; rows `summoned`, `offence_known` in `occasion_answers`; `read_to_addressee` (VD 3) | VD 3, 8, 23 | control: a case opened in play is decided at a dated sitting and the convicted is refused an act of office next season | CN's own occasion rows that duplicate VD's (D4) |
| K06 | A subject tag on each offence and matter kind, so what a person wants or believes bears on the sitting about it | our call | tag column in `offences.yaml` and `rosters.yaml: matter_kinds`; the `bears` cell of a sitting in `seam/wrappers/sigma.py` (CN cites `:2712` as setting it empty; that line was not confirmed here) | K03, K10 | CN 05's own: swapping the matter for one with another tag changes the pool of a person whose aim bears on it; today it changes nothing | none |
| K07a | Seeded documents: charters and decrees held by named people at world build | our call | fragment files under the claims seed (track G); `boot/realm.py` reads them | X0 | a seeded charter can be examined and forged in season one; absent in the control | CN K07's new proof kinds (§4) |
| K08 | Five order kinds: carry word, send grain, mend, attend, muster; each obeyed as the deed it names | "it goes to someone under you" (R13); "Yes, but ensure consequences for not obeying" (`ED-FA-0059`) | `order_kinds.yaml`; obeyed-test in `queries/world_q.py` | X1, D3, VD 13, 14 | D3's test | `management_orders`; CN's `arrest`, `bar the road`, `remit a due` kinds |
| K10 | A person's aims come from their own registry row, not from requirement text; `beliefs` are read | our call (CN 10: all 46 are committed to test text today) | `references/npc_registry.yaml` fields; `data/cast.py`; `boot/realm.py::wants_of` | X1 | no person's commitment contains the text of a requirement; hand-built: two people with opposed registry aims argue opposite sides | `boot/realm.py:154`'s source |
| K11 | An old grievance at world build: one card drawn beside the tension puts a wrong in a named person's head with an aim about it | "Yes" to "Should each world start with an old grievance? ... at the start only" (`ED-WR-0077`) | `seed_fact` effect in `data/tensions.py`; rows in the `grievance` fragment | X1 | control: the person acts on the wrong in the first two seasons and not in the control; no card of this family is drawn after world build | the grievance trigger's "no starting state trips it" footing, which is re-read against it |

### 3.3 Deck and events

| handle | built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| E01 | The season draw: families, eligibility by kind of place, the limits (one a territory, three a realm, eight seasons before recurrence, all in fixtures), recurrence read from the record; write-table rows; AX-5 gains a fourth motion | `ED-IN-0517` (words in D5); it strikes the October "no". Limits are our call | `data/tensions.py`; `loop/matter.py` (the draw step); `write_matrix.yaml`; `architecture/meta/01_AXIOMS.md` AX-5 amended in the same commit, citing the ruling | X1; K02 for an answer to exist | same seed gives the same draw; a card naming a particular person or place is refused at load; a drawn card writes nothing the write table forbids | October's M16 (`ED-IN-0301` as to M16) |
| E02 | Weather: drought (sets the year's spell, never the harvest), rot in the granary, storm on the quay (harbour damage only) | `ED-IN-0517` | `deck/weather.yaml` | E01; VD 16 row 1 for storm's answer | control per card; drought does not lower a harvest already drawn poor | Hard winter; storm's hold on travellers |
| E03 | Sickness: hearth fever, camp flux | `ED-IN-0517` (assumed to cover disease as an event no character causes) | `deck/sickness.yaml`; row `sickness` in `occasion_answers` | E01 | control per card | none |
| E04 | Outside: the Katepano is instructed (a paper addressed to the envoy, delivered as a warrant is); the Schoenland ship is late (stores, told to the town and to the Schoenland person already in the cast) | "follow recommendations" (`ED-WR-0079`: envoys and trade, no armies) | `deck/outside.yaml`; row `instructed`; delivery is VD 3's | E01, VD 3 | control; the instruction is held by the envoy alone until told | a new way to inform one person; a second Schoenland person |
| E05a | The Southernmost on the map: locked, snapped and oscillating ground, the gate camps at Oastad and Stillhelm, things to find; harm on arrival in snapped and oscillating ground | "Calamity is the site of a former populated region" (`ED-WR-0076`). "Cities stand, nobody lives there" is an assumption in that row | geography file; `rosters.yaml: site_endowment` kinds; `boot/realm.py` | X2 | a person who moves into snapped ground worsens; one who examines a locked city holds a fact they can tell | the one broken harbour as the Calamity's stand-in |
| E05b | The spread switched on, starting from the oscillating ground, together with the `Failing together` card and an occasion for those who see it. Not before both exist | our call: nothing ships switched off (CLAUDE.md §0.2), and CN's trial had decay reach two territories with nobody answering | `data/fixtures.py: lattice_coupling` (shipped at 0, the control; `H-235` swept 0, 250, 500, and the value chosen is an assumption); the `wound:` row in the geography file moves to the oscillating ground; `deck/tear.yaml`; one occasion row | E01, E05a | control: decay next to the source is followed by `examine`, `research` or a Church `open_case`; no decay starts from a harbour | `lattice_coupling=0` as shipped; the harbour `wound` row |
| E07 | Records, clues and hidden places seeded for `examine`, `research`, `surveil` | our call | claims seed fragments; `boot/realm.py` | X0 | a seeded clue is found in play by a person who did not hold it at the start | none |
| T01 | A damage band per territory, read from site condition on the one four-band scale | our call; "threadwork events" are named in `ED-IN-0517` | one reader in `queries/world_q.py` | E05b | hand-built: lowering site condition in a territory moves its band; two territories with equal condition read equal | a second stability measure |

### 3.4 Institutions, people, places

| handle | built | standing | owner | after | shows it wrong | overrules |
|---|---|---|---|---|---|---|
| I01 | Parliament has members: the holders of the seats that already exist and are entitled to sit | "One parliament." (`ED-IN-0353`) | `rosters.yaml: office_bodies` (membership by seat) | nothing | the body's roll at world build is not empty and names no person without a seat | CN 08's per-territory franchise table (CN itself recommends against it) |
| I02 | A summons: a seat that needs a vote and lacks it has the occasion to convene the body | our call; the same work as VD 8 steps 2 to 4 | VD 8's `council` row; `queries/world_q.py::rungs_lacking` | I01, VD 8 | D11's test | none |
| I04 | Crown offices the writing names (ministers, magistrates) as seats, only where one of the 46 holds them; aims for the Crown as an organisation | our call | `offices/crown.yaml`; `goals.yaml` | X0, X2 | each new seat is used by at least one act in three seeds, or it is removed (a seat nothing uses is inert) | seats with nobody to hold them |
| I05a | Church courts reach by who holds the land: full on Church land, by leave on Crown land, barred in Hafenmark, resisted in Varfell | our call, following ED-670 (status `resolved`; its text was a proposal: full in Church land, permitted in Crown land with cooperation, blocked in Hafenmark, tolerated in Varfell, none on unheld land). That the Church owns its own territory is `ED-IN-0342` | scope on the two Justice seats in `offices/church.yaml`; the reach test in `state/gate.py::purview_reaches` | X0 | hand-built: a Church case against a resident of Hafenmark is refused; the same case on Church land is docketed | the realm-wide scope those seats ship with |
| I05b | Electors for the two `elected` seats that have none: the Church's head (the four Cardinals' seats, marked infill) and Varfell's duke (its council seats) | our call. The Holy See is the head's own body, as the code and the early writing both have it | `offices/church.yaml`, `offices/duchies.yaml`; `rosters.yaml: successions` | X0; VD's `succeed` | hand-built: with the head's seat vacated, the electors can fill it; today nobody can | the later design's Holy See as an outside body; election by a College of five that has no members |
| I06a | Löwenritter seats and bodies of men for the four people who exist; Knights of the Peace and Investigator as seats | "lowenritter is to have military security and stability"; "riskbreakers are part of lowenritter which are Kingdom army" (`ED-IN-0293`, rows of 2026-10-14) | `offices/orders.yaml`; `cohorts.yaml` | X0, P02 | as I04 | none |
| I07a | Risk Breakers: commander and agent seats for the two who exist; safe houses as venues | "riskbreaker goal is to ensure safety of royal family monarch as well as prevent corruption and threats" (`ED-IN-0293`) | `offices/orders.yaml`; venues fragment | X0 | as I04 | none |
| I09a | The Wardens as a body with seats | our call | `offices/orders.yaml`; `goals.yaml` | X0 | as I04 | none |
| P01 | The 46: beliefs, aims, traits, secrets, relations, kin, command and healing skill, from what is already written | our call; where canon and the registry differ, canon's value is written to the registry and marked (Q12) | `references/npc_registry.yaml` | X1 (K10) | every field authored is read by a named function, or it is not authored; K10's test passes on the full registry | registry values that contradict `canon/` |
| P02 | Each of the 54 cohorts has a side | our call | `cohorts.yaml` | X1 | hand-built: a cohort's side enters the one reading that asks whose a place is; a cohort with no side refuses to load | none |
| P03 | A person knows of another by standing and reputation without having met them | "in addition to knowing people directly, you can know OF people due to their reputation and standing" (`ED-IN-0334`) | `queries/person_q.py::known_persons` | VD 9, 11 (same file) | hand-built: a villager can name the King and cannot name a villager two duchies away | none |
| S01 | Places differ: names and descriptions read into the world, site and venue differences per settlement, Varfell's seat no longer a copy of the capital | our call | venues fragments per duchy; `rosters.yaml: site_endowment`; `boot/realm.py` | X0, X1 | two towns of one kind differ in at least one thing an act can read; any new site kind has a yield or a verb that reads it | the eight identical towns |
| S02a | Sub-places and two or three dated past events per settlement, seeded as claims people there hold | our call (infill, marked) | venues fragments; claims seed fragments | S01 | a resident can tell a visitor a past event of the place; absent in the control | CN S02's new local people |
| W02 | Names by heritage for people the census makes; a `name` on places | our call | new `references/names_by_heritage.yaml`; `loop/census.py::_individuate`; geography file | nothing | a person individuated in play has a name of their heritage; same seed, same name | none |
| W03 | Three events (the Calamity, the conquest, the secession) held as differing accounts by heritage and by the Church | our call; conquest dated as `canon/03_canonical_timeline.md` has it (Q9) | claims seed fragment | X0 | two people of different heritage hold accounts that differ and can dispute them | the early text's "122 years before" |

## 4. Dropped or not built now, and why

"Dropped" is out of the next plan. "Waits" names the one thing it waits for; nothing here is a queue item.

| handle | what | why |
|---|---|---|
| K01, V01, G02 armies, W07 peace | repairs to `restore`, `revoke`, the warrant; forged contents, siege, `give`; armies at world build; the peace form | VD's (16, 15, 7, 19 to 21, 17). Building them here would be a second owner |
| K05 | sureties, adjournment, precedent, loss of standing, appeal | not designed; custody and ban are the sentences the game can perform. Waits on a design, after K04 runs |
| K07 rest | precedent, debt and confession as kinds of proof | not designed; nothing reads them |
| K09, Q5 | dues, remission, unpaid wages, tithe | rates, dates and what refusal brings are unwritten, and each is a number the engine would read. With it go `remit a due`, Löwenritter pay and the `Unpaid garrison` card's payer, which is authored instead as a seeded wrong with no running due |
| K08 `bar the road` | an order to turn arrivals back | no such effect exists; an order kind with no deed is inert |
| E02 Hard winter; storm's delay; G03 | winter, regional climate, pass closure, a distance scale, route pricing | decision 5. Waits on the days work and on an answer to whether the time of year matters |
| E06 | forgetting as lost memory | canon's later reading (P-08) is that a visitor keeps the facts and cannot make them knowledge; the memory-loss rule is the older text. What "cannot make knowledge" refuses is not designed |
| I03, S03, Q4, Q6, Q7 | a head for each settlement, community and family; households with heads; sees and bishops; who appoints | every one needs people who are not among the 46 (J2). Until then the place's holder answers for it, which is `ED-WR-0078`'s own wording ("once local offices exist"). Counties: none is built; the map has territories and provinces, and Count is a title (ruled 2026-09-02) |
| I05 rest | rites, ordination, ranks with gates, investigation stages | large, and none has a reader; rites wait on W04 |
| I06 Split and pay, I07 covert kinds and enemies, I08 guilds, I09 Restoration | | Split and exposure are not designed; guilds need goods (G01) and which trades exist where is unwritten; the Restoration's three leaders are outside the cast (J2) |
| I10, Q8 | regency; what makes a monarch unfit | removal stays as built (the Holy See's concurrence and a carried motion). The Imperial Court has no one in the game. Inheritance is VD's `succeed` (`ED-FA-0080`) |
| P04, Q11 | arcs as condition rows | dropped. "If this, the person does that" is an outcome written for a named person (scripting drift). Aims (K10) and the reader of spans (`06_time.md` S1) carry it; `ED-IN-0225` has "Maybe we just ignore the arcs now" |
| W01, D7 | calendar, feasts, quarter days, gathering places as news pools | data with no reader, and fixed days conflict with D7 |
| W04, W05, Q10 | marriage and kin forms; legal standings, literacy, faith vocabulary | no sex field, no births, no reader of standing. Caste is J4 |
| W06 | bands on Church influence and turmoil; the triggers removed at `245bd401d` | not a separate ladder. A band is a line in the one trouble table (`06_time.md` S3c), and the Church's occasion to seize is a called card. Stored counts stay ruled (`ED-IN-0343`); recovering the old triggers would make two ladders for one quantity |
| W07 truce and ransom; W08 | | peace, surrender and pardon end a war; a truce adds a second ending before the first has run. Foreign forms wait on E04 running |
| G01, G02 rest, G04 | goods, coin and prices; works declared in play; named points of interest | no verb moves goods; `poi_catalog` has no reader |
| T02, Q13 | threadwork verbs; two-quantity Coherence; stability 0 | held (`ED-IN-0515`); J3 |
| CN 00 §4 | CN's nine-step order as an order | replaced by §3's "after" column and §5's tracks; its three routes (occasion, sitting, seeded fact) are kept as 3.2 |
| Q3 | Hafenmark's coast | answered by what the game builds: Gransol has a harbour and the geography file describes it as west-sea trade on the Schoenland route; "landlocked" is prose nothing reads. The map's only sea link is Valorsplatz to Schoenland, and no lane is added for Gransol here (G03) |

## 5. The file split

Three kinds of file. A session owns the files in its row and no other.

**Serial, one session, first:** X0, X1, X2 (§3.1).

**Data tracks, all at once after it.** Fragment files (X0) are what make the count large: a track is one file.

| track | owns | items |
|---|---|---|
| A people | `references/npc_registry.yaml`, `references/names_index.yaml` | P01, K10 data |
| B1 to B4 places | one venues fragment per duchy and one for Church land | S01, S02a, I07a safe houses |
| B5 map | `systems/settlements/valoria_geography_v30.yaml` | E05a, place names for W02 |
| C1 to C4 seats | `offices/crown.yaml`, `offices/church.yaml`, `offices/duchies.yaml`, `offices/orders.yaml` | I04, I05a, I05b, I06a, I07a, I09a |
| D aims and sides | `goals.yaml`, `cohorts.yaml` | organisation aims, P02 |
| E1 to E5 cards | `deck/grievance.yaml`, `deck/weather.yaml`, `deck/sickness.yaml`, `deck/outside.yaml`, `deck/tear.yaml` (`tensions.yaml` stays as the tension family, untouched) | K11, E02, E03, E04, E05b |
| F law | `offences.yaml`, `order_kinds.yaml` | K03, K06 tags, K08 |
| G1 to G3 seeded claims | one fragment each: charters and decrees; histories; clues and hidden things | K07a, W03, E07 |
| G4 names | `references/names_by_heritage.yaml` | W02 |
| **H integrator, one session** | `rosters.yaml`, `write_matrix.yaml`, `data/fixtures.py` values | every occasion row (D4), `office_bodies`, `successions`, `site_endowment`, `matter_kinds` tags; rows are handed in by id, not edited in by the tracks |

**Code, serial, in the verb work's order, because VD writes the same files:**

| file | this file's items | VD's |
|---|---|---|
| `queries/world_q.py` | K02, K08 obeyed-test, T01 | 7, 8, 17 |
| `loop/matter.py` | E01 draw | 23 |
| `data/tensions.py` | X1, E01, K11 | none: this one can start at once |
| `seam/wrappers/sigma.py` | K06 | none: this one can start at once |
| `boot/realm.py` | K10, seed readers, S01, E05a | 19 |
| `queries/person_q.py` | P03 | 9, 11 |
| `loop/effects_information.py`, `data/arrangements.py` | K03, K04 | 17, 23 |

Realm hashes are re-recorded once per group of tracks, by the integrator, with the mover named. Every content row
moves them; a track never re-records its own.

## 6. For Jordan

Four. Each has the default the build proceeds on.

| # | question | default meanwhile |
|---|---|---|
| J1 | How far does Parliament bind the sovereign? The early writing: it recommends, the monarch decides and may veto. The game as built: a cession or requisition needs a council's recorded vote | the built rule stays (`ED-WR-0025`) and Parliament is made able to meet and give the vote. No override is built |
| J2 | May the cast grow past the 46 ("for now ... We will return much later", `ED-WR-0011`)? Local heads, bishops, the Restoration's three leaders (R-75) and local people all need it | no. New seats are held by the 46 or not authored; a place's holder answers for its people |
| J3 | Do the held threadwork verbs return, now that threadwork events are wanted (`ED-IN-0517`)? | held (`ED-IN-0515`). The Southernmost, its spread and the tear card are built as events; no thread verb is |
| J4 | The ending needs "all of the caste politics and religious conflicts" resolved enough (R21), and the game holds no caste at all. What are the castes? | none is authored. Believed heritage stays the only reading, and the ending does not test caste until there is one |

One thing only Jordan can supply, not a decision: an export of the Valoria wiki, which `ED-WR-0081` makes the root
of the lore and which refused automated reading. Until then the order of authority used here is `canon/`, then
the data the game reads, then the early writing, with every infill marked.

