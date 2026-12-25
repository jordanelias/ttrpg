# Valoria workplan v17, part 4: world content, events, institutions and people

## Status: ADOPTED 2026-12-24 with the head, by the coordinating session (`ED-IN-0519`); not Jordan's rulings except where quoted.

Follows `workplans/valoria_workplan_v17.md` (the head), which owns the rules, the pass, the owners of shared functions and the
id blocks. Where this part and the head differ, the head wins.


**Contents.** 1 rules for every card here · 2 the tracks at a glance · 3 X, the schema step (running) · 4 people, aims and seats ·
5 places and the map · 6 cards, law and seeded claims · 7 rosters · 8 code · 9 not ready, and not built · 10 for Jordan.

**What is decided** is `COORD/13_content.md`; a card's handle (K03, E05a) is its row there. This part adds no design. Where a card had to
choose something that file leaves open, the choice carries `[ASSUMPTION; Jordan to correct]`.

---

## 1. Rules for every card here

They add to the head's §2 and are not repeated on the cards.

1. **Sources that are not on `main`** are read with `git show <ref>:<path>` after `git fetch origin`:

   | written here | is |
   |---|---|
   | CN 04 | `origin/claude/hopeful-heisenberg-8v2k8d` (`79b578b13`), `proposals/2026-12-23-content-and-events/04_first_content.md`; the other CN numbers are the files beside it |
   | VD 8 | `origin/claude/friendly-cannon-gku8qu` (`562c3a578`), `proposals/2026-12-23-verb-design/02_changes.md`, change 8 |

2. **Order of authority for facts about the world:** `canon/`, then the data the game reads, then the early writing CN quotes, then CN's
   "PROPOSED INFILL". A fact from the last two is marked `[ASSUMPTION; Jordan to correct]` on its row. CN's `[run]` figures are one reader's, mostly one seed.
3. **File and key names.** X's merged names win over the ones written here (`deck/weather.yaml`, `offices/crown.yaml`, `claims/charters.yaml`,
   `venues/crown.yaml`). If X shipped no loader for a field the card needs, that is `STOPPED`, never a second loader.
4. **A data card writes its own file and its own test file, nothing else.** An id belonging to another card's file is used only if it is on X2's list.
5. **An occasion row is never written by a content card.** All of them are card OCC-1 (§8), in the PROMPTS track.
6. **"Control"** as a test means: build the same seed twice, once with only the new row removed. In 2 of 3 seeds an act about the affected
   person or place is done by someone who held the fact, is not refused, and is absent from the control; and something it changed is read in a later season.
   If the control needs an unmerged card, the pull request says which under `played:` and is judged on the card's hand-built test.
7. **Every field written must be read by a named function.** Name it in the pull request. A field nothing reads is left out.
8. **No content sets an outcome.** A row may say what is so, what someone holds, or what someone wants. It may not say what a person does.
   No row carries a day length, a season of the year or winter (`13_content` §1.5).
9. **Cast.** No new named person. Cite rulings `ED-IN-0517` and `ED-WR-0076` to `0081` only on the pull request's `rests on:` line until they are on `main`.
10. After changing an exported file, run `python tools/export_season_registries.py --build`. Every content card moves the realm hash: say so
    under `hash:`, and leave the stored results to PINS (re-recording group 5).
11. Holes are numbered from the PEOPLE block (H-2201 to 2240) or the EVENTS block (H-2241 to 2280), as §2 says. The coordinator hands each
    session a run of five.

**Sizes.** S: one table or one function. M: several tables, or one function and its data. L: a whole file of rows read against long sources.

---

## 2. The tracks at a glance

The twenty data cards, PEO-1 to CLM-3, write disjoint files and can be written at once when X merges; the few with another wait merge after it.
Code cards share files with part 3 and take their turn.

| card | builds | writes (under `engine/season/` unless a full path) | waits on | size | block |
|---|---|---|---|---|---|
| **X** | X0, X1, X2 | running, §3 | nothing | | |
| PEO-1 | P01, K10 data | `references/npc_registry.yaml`, `references/names_index.yaml` | X | L | PEOPLE |
| AIM-1 | organisation aims | `goals.yaml` | X2 | S | PEOPLE |
| COH-1 | P02, I06a's men | `cohorts.yaml` | X | M | PEOPLE |
| SEA-1 | I04 | `offices/crown.yaml` | X, AIM-1 | S | PEOPLE |
| SEA-2 | I05b, Church | `offices.yaml` | X | S | PEOPLE |
| SEA-3 | I06a, I07a | `offices/orders.yaml` | X, AIM-1, ROY-1 | S | PEOPLE |
| PLC-1 to PLC-4 | S01, S02a, I07a | `venues/crown.yaml`, `venues/hafenmark.yaml`, `venues/varfell.yaml`, `venues/church.yaml` | X | M each | EVENTS |
| MAP-1 | E05a | `systems/settlements/valoria_geography_v30.yaml` | X | M | EVENTS |
| DEC-1 | K11 | `deck/grievance.yaml` | X | S | EVENTS |
| DEC-2 | E02 | `deck/weather.yaml` | DRW-1, DRW-2 | S | EVENTS |
| DEC-3 | E03 | `deck/sickness.yaml` | DRW-1, DRW-2 | S | EVENTS |
| DEC-4 | E04 | `deck/outside.yaml` | DRW-1, DRW-2, VD 3 | S | EVENTS |
| LAW-1 | K03, K06 tags | `offences.yaml` | X | S | EVENTS |
| LAW-2 | K08 data | `order_kinds.yaml` | X | S | EVENTS |
| CLM-1 | K07a | `claims/charters.yaml` | X | S | EVENTS |
| CLM-2 | W03, S02a | `claims/histories.yaml` | X | L | EVENTS |
| CLM-3 | E07 | `claims/clues.yaml` | X, MAP-1 | M | EVENTS |
| NAM-1 | W02 | `references/names_by_heritage.yaml`, `loop/census.py::_individuate` | nothing to write; X to merge | M | PEOPLE |
| SIT-1 | S01, E05a kinds | `rosters.yaml`: `site_endowment`, `site_kinds` and their number rows | X2 for three ids | M | EVENTS |
| PAR-1 | I01, I02 | `rosters.yaml: office_bodies`; one new reader in `queries/world_q.py` | **nothing** to start | M | PEOPLE |
| DRW-1 | E01 | `data/tensions.py`, `loop/matter.py`, `write_matrix.yaml`, `architecture/meta/01_AXIOMS.md`, three fixtures | X | M | EVENTS |
| DRW-2 | K11, card effects | `data/tensions.py`, `loop/matter.py`, `rosters.yaml: tension_effects`, one line of `season_spell`, one call in `boot/realm.py` | DRW-1 | M | EVENTS |
| DRW-3 | E05a harm | `loop/matter.py` | DRW-2, MAP-1, SIT-1 | S | EVENTS |
| SPR-1 | E05b, T01 | `deck/tear.yaml`, `lattice_coupling`, the `wound:` row's kind, `boot/realm.py` default, `loop/matter.py::_lattice_strain` and `_rupture_rows`, one reader | DRW-3, MAP-1, SIT-1 | M | EVENTS |
| ROY-1 | K10, seed readers, vacant seats | `boot/realm.py`: `build_realm`'s tie block, one new seeder, the seat loop | X, the `boot/` repair | M | PEOPLE |
| DTH-1 | K02 | one new reader in `queries/world_q.py`, one fixture | nothing | M | EVENTS |
| OCC-1 | every content occasion | `rosters.yaml: occasion_answers`, `questions_for` stamps | see card | M | PROMPTS' |
| CRT-1, CRT-2 | K03, K04 code | court effects, `data/arrangements.py` | LAW-1; VD 3, 8, 23 | M each | COURTS' |
| ORD-1 | K08 code | one new reader in `queries/world_q.py` | LAW-2; VD 13, 14 | M | ORDERS' |
| REA-1 | I05a | `state/gate.py::sits_over` and its callers there; `queries/world_q.py::judging_set` and the other `sits_over` calls; one call in `loop/matter.py` | nothing | M | COURTS' |
| SIG-1 | K06 code | `seam/wrappers/sigma.py`, one line of the sitting | LAW-1, PEO-1 | S | EVENTS |
| KNW-1 | P03 | `queries/person_q.py::known_persons` | VD 9, 11 | S | PEOPLE |

**Can start before X merges:** NAM-1 (merges after it), PAR-1, REA-1, DTH-1. **First once it merges:** DRW-1 and ROY-1, because most controls need one of them.

**Who runs the code cards.** OCC-1 goes to the PROMPTS session, CRT-1, CRT-2 and REA-1 to COURTS, ORD-1 to ORDERS, as items of theirs. ROY-1
edits a file ARMY owns: it merges before ARMY's first item, or ARMY's session takes it. `COORD/20_reconciled.md` overrides this when it exists.

---

## 3. X, the schema step: RUNNING

Session `01Ub36iPSvfyukBPnJqdz4BA`, branch `claude/x-content-schema`. It holds `data/files.py`, the family loaders and the new empty data files.
**No other session touches `data/files.py`, `data/cast.py` or a family loader until it merges.**

| part | gives the tracks | shown wrong by |
|---|---|---|
| X0 | a family may be several fragment files (deck, offices, venues, seeded claims); its one loader refuses an id met twice | the realm hash at seeds 0 to 2 moves while the fragments are empty; a duplicate id loads |
| X1 | registry `goals` read, new `beliefs`; `faction` on a cohort; a per-settlement block in venues; on a card a `family` and the effects `seed_fact` and `set_spell`; empty `offences.yaml` and `order_kinds.yaml` with loaders | a misspelt key loads; the hash moves with the fields absent |
| X2 | the agreed ids: seats, Southernmost places and site kinds, cards, offences, order kinds, occasion rows | a track's file fails to load on another track's listed id |

**When it merges the coordinator checks two things** before sending the data cards: the fragment names above against the merged ones, and that
the new families are in `tools/export_season_registries.py`'s list (today `venues.yaml` and `cohorts.yaml` are not).

---

## 4. People, aims and seats

### PEO-1. The 46 people, from what is already written (P01, K10 data)

- **Do.** Fill, for each of the 46 rows: `beliefs` (at most three: a claim, its subject, whether it is about what is or what ought to be),
  `goals` (at most two, in the shape X1 reads, rewritten from the prose now in `goals:`), `traits`, `manner`, `relations`, `kin`, and command
  and healing skill where the writing states one. A secret is a belief its holder has and `unaware` marks for those who do not. Nothing written about a person: leave the field out.
- **Where sources disagree** use CN 10 (c). In short: Almud's Thread Sensitivity is 0 (`canon/03_canonical_timeline.md:138`); Laskaris protects
  Elske and resists invasion, and does not want to conquer Valoria; Vaynard is not intelligence-themed; Olafsson is Cardinal of Justice; Baralta is
  unmarried and childless. Ehrenwall stays Lisbeth, as the registry has it [ASSUMPTION; Jordan to correct: canon says Sigrid].
- **Push in five parts,** in CN 10 (a)'s order: Crown; Church and Löwenritter; Hafenmark and Varfell; Guilds and Restoration; Wardens and foreign.
- **Sources.** CN 10 (a), (c), (d); `canon/03_canonical_timeline.md` "Key Figures"; `.designs/systems/npcs/reference/npc_roster_v30.md` and `npc_character_analyses_v30.md` (read as reference only).
- **Wrong if.** A field is written that no function reads. After ROY-1: any person's commitment holds a requirement's text, or two people
  with opposed aims on one subject do not take opposite sides (hand-built, one sitting).

### AIM-1. Aims for the bodies that will have members

- **Do.** Add the rows `goals_missing` (`boot/realm.py`) will demand once SEA-1 and SEA-3 seat people: one for `Praefectures` (order and justice in
  the Crown's territories). `Ministries`, `Knights of the Peace`, `Royal Investigators` and `Lions' Table` have rows already; do not add a second.
  Same row shape as the file's head comment gives.
- **Do not** add a row for Lions' Helm: nothing it could do exists.
- **Sources.** CN 07 §2; CN 08 §1b; the `function:` cells of `rosters.yaml: office_bodies`.
- **Wrong if.** A world that seats a member of `Praefectures` refuses to build, or its holder's attention does not shift when the row is removed.

### COH-1. Whose side each crowd is on (P02), and the Order's men (I06a)

- **Do.** Give each of the 51 `cohorts` rows a `faction`: the faction that controls its settlement in the geography file (`controller`, resolved as the cast resolves it).
  One exception, because it is written: the southern Einhir cohort at Oastad (S-034) leans to the Restoration Movement (CN 06, worked example 2).
  The 3 `guards` rows get no new field: a guard's side is its seat's. Then one new `guards` row, `{seat: off_grand_master, weight: 2}`, the weight the two dukes' guards have.
  All [ASSUMPTION; Jordan to correct].
- **Wire the side into one reading:** the one that answers whose a place is. If X1 already did, only the data is left. The shape
  `test_cr107_cohort_identity.py` records for it is one `commit` tie per side (CR-107b). If X1 left it unread, `STOPPED`: the loader is X's.
- **Danger, written at `cohorts.yaml:74-76`:** a `commit` makes the faction occupy the settlement at build. Compare who governs each settlement before and after. If any changes, Oastad above all, `STOPPED`.
- **Wrong if.** Changing one crowd's side leaves the answer to "whose place is this" unchanged (hand-built); or a row with no side loads.
- **Covering test.** `test_cr107_cohort_identity.py`. This card changes the assertion at :122, that no shipped row carries `faction:`. X1 changes the one at :107, that the loader refuses the key.

### SEA-1. A Crown magistrate (I04)

- **Do.** One seat, because one of the 46 fits: `off_governor_ehrenfeld`, holder NPC-083 (registry role "Governor of Ehrenfeld (T14)"), rung `{territory: T14}`,
  body `Praefectures`, remit `[determine, convene]`, conferral `appointed`, revocation as `off_lord_steward`'s row, and `modifier: minor`, which the bench seats below a duke carry. No minister is authored: no writing names one of the 46 as a minister.
- **Sources.** CN 07 §2 (magistrates chair local councils); the registry row; `offices.yaml: off_lord_steward` for shape.
- **Wrong if.** In three seeds over two seasons no act is done through the seat. Then the row comes out and the pull request says so.

### SEA-2. Electors for the two elected heads (I05b)

The election is already built: a vacant `elected` seat is filled by the holders of its faction's seats whose remit has `determine`
(`state/gate.py::may_elect`, `queries/world_q.py::judging_set`). `successions` refuses an elected seat, so it is not used.

- **Do.** (a) In `offices.yaml` add `determine` to the remits of `off_cardinal_fortitude`, `off_cardinal_prudence` and `off_cardinal_temperance`, so the four Cardinals elect the Confessor.
  (b) Varfell: `off_senior_jarl_west` and `off_skald_chief` can already elect the duke; add `determine` to `off_military_jarl` so all three council seats do.
- **`modifier: minor`** goes on all four, as on `off_senior_jarl_west` and `off_skald_chief`. It bears on every act through the seat, not only judging: say so.
- **Two effects to state in the pull request.** `off_senior_inquisitor` also has `determine`, so the Church has five electors, not four. And each of
  these seats may now judge on its own ground. Both [ASSUMPTION; Jordan to correct].
- **Sources.** CN 07 §1.1, §5; the seat rows; `state/gate.py` from the comment above `FILLED_BY`.
- **Wrong if.** Hand-built: empty the Confessor's seat, docket the election, and a Cardinal's `determine` does not fill it; the same for Varfell's duke.
  If no act can docket an election in play, say so under `undone:`: VD's `succeed` work owns that.
- **Note.** `offices/duchies.yaml` is not written: no new ducal seat has a holder among the 46.

### SEA-3. The Order's seats (I06a, I07a)

Ehrenwall, Torsvald and Haldorsen already have seats. Brandt has none.

| seat | holder | body | rung | remit |
|---|---|---|---|---|
| `off_lions_table_officer` | NPC-006 | Lions' Table | T14 | `[convene, dispatch]` |
| `off_knight_of_the_peace` | none | Knights of the Peace | T14 | `[dispatch, determine]` |
| `off_royal_investigator` | none | Royal Investigators | T1 | `[issue, convene]` |
| `off_riskbreaker_commander` | none | Riskbreakers | T14 | `[dispatch, convene]` |

- **Do.** These four rows. All `conferral: appointed`, `revocation: null` (as `off_grand_master`). `off_knight_of_the_peace` judges, so it carries `modifier: minor`; the other three do not. Rungs and remits are [ASSUMPTION; Jordan to correct]; T14 is
  Ehrenfeld, the Order's citadel in the writing. The three empty seats need ROY-1's vacant-seat step; they give whoever may confer them a `vacancy` occasion, which is what makes them more than names.
- **Sources.** CN 08 §1b, §1c, §2b, §2c, §5.
- **Wrong if.** In three seeds over two seasons an empty seat is neither filled nor the object of any `confer`, or Brandt's is never used. That row then comes out.
  Hand-built first: the King can confer each one. If `may_fill` says nobody can, `STOPPED`.

---

## 5. Places and the map

### PLC-1 to PLC-4. Places differ (S01, S02a), and the safe houses (I07a)

Four cards, one file each, all the same work. Together they cover all 37 settlements.

| card | file | settlements | must include |
|---|---|---|---|
| PLC-1 | `venues/crown.yaml` | S-001 to S-015 | Valorsplatz: palace, riverside, cathedral, and the hall Parliament sits in. Ehrenfeld (S-014): citadel, Risk Breaker barracks. The gate camp at Stillhelm. A safe house at Valorsplatz and at Ehrenfeld |
| PLC-2 | `venues/hafenmark.yaml` | S-016 to S-025 | Gransol (S-018): archive, market, lake harbour; no parliament chamber, since there is one parliament (`ED-IN-0353`). The mines at T17 |
| PLC-3 | `venues/varfell.yaml` | S-026 to S-035 | Sigurdshelm (S-031) no longer a copy of Valorsplatz: a jarls' hall and Vaynard's collection, no Royal Court. Grauwald's hidden lodge. Oastad (S-034): shrine and gate camp |
| PLC-4 | `venues/church.yaml` | S-036, S-037 | Himmelenger: cathedral, city, seminary. The Schoenland port |

- **Do.** For each settlement, in X1's per-settlement block: the buildings that differ from its type's standard list, each with the `serves:` tag the base file uses, and a one-line
  `description` taken from the geography file. One or two differences per place are enough. Every building must be one an existing act can use: a hall to convene in, a place to examine, keep records or heal in.
  A place the writing says nothing about gets a difference drawn from its geography `description`, marked.
- **The eight identical towns** are S-002, 003, 019, 020, 028, 032, 033, 034: each needs at least one.
- **Do not** edit `venues.yaml` (GOODS owns it). Where its `seats:` block puts Parliament at Gransol, hand GOODS the one-line change under `for others:`.
- **Past events** of these places are CLM-2's, not here.
- **Sources.** CN 06 (b) "Sub-places" and "Local customs"; `git show cadf9c756^:proposals/2026-07-17-cast-and-culture-expansion.md` C.3; the geography file's `settlements:`.
- **Wrong if.** Two towns of one type and one duchy answer the same to every reader an act uses. Sigurdshelm still has a Royal Court.

### MAP-1. The Southernmost (E05a)

- **Do.** In the geography file: (a) under T15, three unpeopled ruined places with X2's ids: a locked city, snapped ground, oscillating ground; each with name, coordinates inside T15 and a
  `description`; (b) their links in the `settlement_adjacency` block: from S-034 (Oastad) and from S-012 (Stillhelm), and among themselves, and from nowhere else.
- **Do not** touch the `wound:` row: SPR-1 does. Do not touch passes, sea lanes, distances or climate. Every place in the file already has a name.
- **Watch.** Loaders expect a crowd, a controller and an endowment row for a settlement. An unpeopled place needs whatever flag X agreed; none agreed is `STOPPED`. Nobody lives at T15 in the built world (`npcs.yaml` homes Edeyja and Vossen at S-004 and Orm at S-001): move no one.
- **Sources.** CN 04 §1, second table; CN 01 §4 "The Southernmost"; CN 11 §4, row "Former settlements of the Calamity site"; `canon/philosophy/08_history.md` §8.5.
- **Wrong if.** Nobody can reach the locked city from Oastad by `move`; or any crowd, ruler or harvest appears there.

---

## 6. Cards, law and seeded claims

**Every card row** has: `id`, `text`, `source`, `family`, `scale`, `where: {kind, condition}` (a kind of place and a condition from DRW-1's closed list, never a named place), `effects`, `learns`. The table in CN 04 §1 is the source; its "who answers" column is OCC-1's.

| card | rows | what changes | own rule | wrong if |
|---|---|---|---|---|
| **DEC-1** `deck/grievance.yaml` | `old_forgery`: one person knows a charter was forged and who gained. `unpaid_garrison`: a garrison's captain knows a due was never paid | `seed_fact` only: one claim in one person's head and one aim about it | drawn once, beside the tension, at world build. No running due exists; the row says so | control over the first two seasons; or one is drawn after world build |
| **DEC-2** `deck/weather.yaml` | `drought`: a farming territory not already in a poor year. `granary_rot`: stores above two seasons' need. `quay_storm`: a harbour town | drought sets that territory's spell for the rest of the year and never the harvest; rot takes a fifth of the grain; the storm lowers the harbour one band | no hard winter, no delay to travellers | control for each; a harvest already drawn poor is lowered again |
| **DEC-3** `deck/sickness.yaml` | `hearth_fever`: a hungry household with someone living in it. `camp_flux`: a garrison | bodies worsen one step; the garrison's numbers fall | about 21 of 211 households have anyone in them (CN 06): the condition must ask | control for each; or it falls on an empty house |
| **DEC-4** `deck/outside.yaml` | `katepano_instructed`: the envoy learns of a demand for tutors for Prince Torben (`canon/03_canonical_timeline.md:141`). `schoenland_ship_late`: expected goods do not come to a trading harbour | a paper addressed to the envoy alone; the harbour's incoming stores | written against the seat `off_katepano`, not the man. The factor is the Schoenland person already in the cast. No second one | control; or anyone but the envoy holds the instruction before it is told |

All four: size S, sources CN 04 §1 and CN 01 §4. DEC-1 uses only X1's fields, and waits on DRW-2 for its control. DEC-2 to DEC-4 do not load before DRW-1 and DRW-2.
DEC-4 also waits on VD 3 for delivery, `quay_storm` on VD 16's first row for an answer.

### LAW-1. Eleven offences (K03, K06 tags)

- **Do.** Eleven rows from CN 04 §2: the offence, the event on record that proves it, its civil and Church sentence, and a subject tag.
- **Sentences.** Only `detain` and `ban`. Where CN 04 writes an oath, leave the sentence out: the court's own default applies (`13_content` D1). "None" stays none.
- **Conditions written on the row:** killing needs an act behind the death; laying waste is a crime only outside a declared war; unlawful holding only without a warrant; wounding not in an accepted challenge.
- **Tags.** One per offence, chosen from tags people already carry in `pursuits` or `conviction`, or nothing can bear on it. [ASSUMPTION; Jordan to correct]
- **`matter_kinds` gets no tag.** `13_content` asks for one there, but that table lists goods (grain, salt, coin), not matters of dispute.
- **Wrong if.** An event kind the game never writes loads. With CRT-1: a charge naming an unlisted offence opens a case, or `killing` is chargeable for a death by illness.

### LAW-2. Five kinds of order (K08 data)

- **Do.** Five rows from CN 04 §3: `carry_word`, `send_grain`, `mend`, `attend`, `muster`. Each: the verb it names, its arguments, the fact that shows it obeyed. The addressee is always one named person.
- **Leave out** `arrest` (only a warrant licenses it), `bar the road` and `remit a due` (nothing performs them).
- **Wrong if.** A row naming a verb not in `verb_table.yaml`, or a group as addressee, loads. The obedience test is ORD-1's.

### CLM-1. Charters and decrees people hold (K07a)

- **Do.** Six to ten documents, each: kind (from the record kinds that exist), subject, text in one sentence, and the person among the 46 who holds it. At least: the Church's charter to
  Himmelenger, the ducal titles of Hafenmark and Varfell, the Crown's decree that licenses the Guild, the Order's oath to the office of the sovereign.
- **Sources.** `canon/03_canonical_timeline.md` "Altonian Colonial Period", "The Settlement"; CN 08 §1b; CN 09 §10.
- **Wrong if.** After ROY-1: in one season nobody can `examine` or `forge` one; or it exists in the control. Mark a document canon does not state.

### CLM-2. What people remember (W03, S02a)

- **Do.** (a) Three events, each told differently by heritage and by the Church: the Calamity (who is blamed), the Altonian conquest, the secession. Date them as `canon/03_canonical_timeline.md` does, not as the early text's
  "122 years before". (b) For each of the 37 settlements two past events, with a year before the start, as claims its residents hold. Push (a) first, then (b) one duchy at a time.
- **Rule for (b).** Drawn from the geography `description` and CN 06; almost all will be infill and is marked. No named new person in them.
- **Sources.** CN 09 §10 and §C; `canon/philosophy/08_history.md` §8.1, §8.9 to §8.11; CN 06 (c) and its infill table.
- **Wrong if.** Two people of different heritage hold the same account of the Calamity, or cannot dispute it. A resident cannot `tell` a visitor a past event of the place.

### CLM-3. Things to be found (E07)

- **Do.** Eight to twelve clues. Each is a Record at a place that nobody holds: its kind (an existing one, with that kind's exact content keys), its place, and what it says. At least one in each Southernmost place, one at Grauwald's hidden lodge, one bearing on each DEC-1 row. They are found by `research`.
- **Sources.** CN 04 §1, second table; CN 11 §8; CN 06 (b).
- **Wrong if.** Hand-built, after ROY-1: a person at the place who researches does not come to hold what the Record says, or somebody held the Record at the start. If `research` cannot reach a Record nobody holds, `STOPPED`.

### NAM-1. Names for new people (W02). Can start now

- **Do.** (a) `references/names_by_heritage.yaml`: for each of the five heritages (northern, central and southern Einhir, Altonian, Schoenlander) thirty given names and twenty family names. Norse saga names for the
  Einhir, imperial Greek for Altonia, Hanseatic German for Schoenland. No name of the 46. (b) `loop/census.py::_individuate`: the person takes the heritage of the crowd living where they are minted, and a name drawn by the
  world's keyed draw on seed and person id.
- **Decision already made for you.** Where several crowds live there, the heaviest, then the first by id. The person keeps their id; only the shown name changes.
- **Its loader** goes beside the function, with its path in `data/files.py` only after X has merged; until then push without merging.
- **Sources.** CN 09 §1.
- **Wrong if.** A person individuated in play has no name of their heritage; two runs of one seed differ; adding a name shifts any other draw.

---

## 7. Rosters

### SIT-1. What each settlement's ground gives (S01, E05a)

Holds the `rosters.yaml` keys `site_endowment` and `site_kinds`, with the rows those kinds need in `wear_per_season`, `band_floors` and `capacity_floor`.

- **Do.** (a) `site_endowment.settlement` overrides, using **only site kinds that exist**, wherever a settlement's `description` disagrees with its territory's row: an override replaces the territory's list, so Himmelenger is `[seam, field]`; the T17 mining towns
  keep their seams; the eight identical towns differ where the description allows. (b) Three new kinds with X2's ids: locked, snapped and oscillating ground, endowed to MAP-1's three places. Each needs a row in `wear_per_season`, `band_floors` and `capacity_floor`,
  which the loaders check; none gets a `site_yield` or `works_cost` row. Locked ground's wear is 0.
- **The new kinds are read by** DRW-3 (harm) and SPR-1 (spread). Locked ground is spared the spread by SPR-1's rule for kinds that do not wear.
- **Sources.** CN 06 (d) items 7 and 8; the geography descriptions; CN 01 §4.
- **Wrong if.** Two such towns give the same yield in the same year; or a new kind has no reader once DRW-3 and SPR-1 are in.
- **Order.** (a) can merge alone, before MAP-1. (b) merges after it.

### PAR-1. Who sits in Parliament (I01, I02). Can start now

- **Rule, from `ED-IN-0353`.** Only "One parliament." is Jordan's. That it sits at Valorsplatz is that row's [ASSUMPTION]. Its members are not listed: they are the live holders of a seat at territory rank or above, and holders of a recorded service deed [ASSUMPTION in that row].
- **Do.** (a) One reader in `queries/world_q.py`, `members_of(w, body)`, reading a new map in `rosters.yaml: office_bodies`:
  `members: {"Court Parliament": {seat_rung_at_least: territory}}`. If no deed of service is recorded anywhere, build the seat half and say so.
  Read as written the rule also seats Church, Order and Risk Breaker seats, since their ground is a territory: list the roll in the pull request.
  (b) Its use: when VD 8's `council` row convenes the realm's council because a seat was refused for want of a vote (`rungs_lacking`), the members are who is told and who may sit. Until VD 8 merges, build and test (a) and hold the pull request open.
- **Leave alone** the consent rule (`rosters.yaml: consent_acts`) and the bench's quorum. No Speaker, no veto.
- **Sources.** The `ED-IN-0353` row in `registers/`; CN 08 §3b, §3c; `13_content` D11.
- **Wrong if.** The roll is empty at world build or names someone without a seat. Control over three seeds: no `requisition` is licensed (CN saw 27 of 28 refused).

---

## 8. Code

### DRW-1. The season's draw (E01)

- **Do.** At the MATTER step draw from the deck. For each family: find the places its cards allow, draw with the world's keyed draw on seed, year, season and place. Limits, three new fixtures: one card per territory a season, three in the realm,
  eight seasons before a card returns to the same place. "When last" is read from the event log, never stored. Each drawn card writes one `actorless` event naming card and place.
- **Extend the card loader** in `data/tensions.py`, which refuses any key it does not read: `scale`, `where: {kind, condition}`, `learns`, and a closed list of conditions. The list is what the cards in §6 need and no more:
  not already in a poor year; stores above two seasons' need; hungry with someone living there; borders a broken site; the seat is held and its holder free.
- **Also** the `write_matrix.yaml` rows for exactly what cards may change, and AX-5 in `architecture/meta/01_AXIOMS.md` gains its fourth motion, citing `ED-IN-0517` in the pull request only.
- **The grievance and tension families are never drawn here.**
- **Sources.** CN 01 §3, §6, §7; `loop/matter.py::matter`; `data/tensions.py::cards`.
- **Wrong if.** One seed gives two different draws; a card naming a person or place loads; a card changes a cell the write table does not list; a drawn card changes a count of strife with no act in between.

### DRW-2. What a card does (K11 and the effects)

- **Do.** (a) Add five effects to `rosters.yaml: tension_effects`, each with its loader and its write: `store_share` (a share of one store is lost), `site_band` (a site falls a band), `body_step` (a body worsens one step), `garrison_loss` (a garrison's numbers fall),
  `paper_to` (a paper addressed to a seat's holder). Each writes through the function that already owns that write.
  (b) Apply X1's two. `seed_fact`: a claim to one holder, with an aim about it, at world build. `set_spell`: `queries/world_q.py::season_spell` stores nothing, so it reads the drought event back from the log. A drought covers **that territory only, from the event's tick to the end of
  that year, at the largest value in `season_spell_draw`**. (c) Draw one grievance beside `draw_tension` at world build.
- **Shared code.** One line of `season_spell`, and the grievance call in `boot/realm.py`: tell the coordinator before starting.
- **Then** re-read the grievance trigger's "no starting state trips it" note and correct it.
- **Wrong if.** An effect kind off the list loads; DEC-1's and DEC-2's tests; or a drought in one territory changes the harvest of another under the same region, or lasts into the next year.

### DRW-3. Harm on arrival (E05a)

- **Do.** A person whose stay in snapped or oscillating ground began this season worsens one band of body. Once per arrival, by site kind, nobody exempt by name. Locked ground does no harm.
- **Wrong if.** Hand-built: someone who moves in is unhurt; or someone planted there from the start worsens without moving. Nobody lives at T15 in the built world, so the test plants them.

### SPR-1. The spread, its card and the territory's damage band (E05b, T01)

One pull request, because `13_content` forbids the spread before the card and the occasion both exist. PROMPTS commits OCC-1's `failing_together` row onto this branch.

- **Do.** (a) The `wound:` row stays on T15 with condition 0; change only its `kind`, from harbour to X2's oscillating-ground id. That site is the source. Make `build_realm`'s `wound` true by default. (b) `lattice_coupling` from 0 to 250, the lower value `H-235` swept [ASSUMPTION; Jordan to correct].
  (c) Kinds whose `wear_per_season` is 0 are exempt from the pull and from the break's draw (`_lattice_strain`, `_rupture_rows` in `loop/matter.py`) [ASSUMPTION; Jordan to correct]. This spares dwellings, garrisons and training grounds as well as locked ground. Correct the docstring that says "every site, whatever its kind".
  (d) `deck/tear.yaml`, one card `failing_together`: falls on a territory bordering a broken site; changes nothing; tells those who stand at two such places. (e) One reader, `territory_band(w, territory)`: the mean condition of its sites on the existing four-band scale.
- **Changes two existing tests on purpose,** in `tests/test_in35_lattice_coupling.py`; the pull request names both. `test_in35_the_shipped_weight_is_the_control` says the shipped value is 0: it moves to 250.
  `test_the_wound_switch_mints_one_site_on_t15_and_off_is_byte_identical` says a plain build equals `wound=False`: it now equals `wound=True`.
- **`territory_band` must have a caller:** the card's own condition uses it.
- **Wrong if.** Control: decay beside the source is not followed by `examine`, `research` or a Church `open_case`; decay starts at a harbour; a dwelling decays; a territory's band does not move when its sites are lowered.
- **Report** how many territories have decayed after four seasons, coupling 0 against 250.

### ROY-1. World build reads the new data (K10, K07a, S02a, E07)

- **Do.** (a) `build_realm`'s tie block (`boot/realm.py`, about :2419 to :2461) gives each person the proposition they are committed to. It takes the text from `npcs.yaml`'s `want` first, and from `wants_of` only where that is blank. Read the person's registry `goals` and `beliefs` there instead, with the belief's own
  subject as what it is about. A person with neither gets no proposition and no commitment. Leave `wants_of` and the generated `npcs.yaml` alone.
  (b) One seeder reads every claims fragment. A claim goes to its holder, a held document to its holder. **A clue is a Record of an existing kind, its rung the place, with no holder.**
  (c) A seat row whose holder is null is built vacant. (d) A place's `name` and `description` are put on the built place if a reader exists after X; otherwise leave them out.
- **Push (a), (b), (c) as separate commits.** Each is tested with one planted row, so the card does not wait for the data cards.
- **Wrong if.** Any commitment holds requirement text at seeds 0 to 2; a person with no registry aim has a proposition; a planted claim reaches anyone but its holder; a planted clue is held by someone; a vacant seat has a holder or is unknown to the seat above it.
- **Covering tests.** `test_boot_module.py`, `test_in64_cast_integration.py`, `test_in68_goal_seeding.py`.

### DTH-1. Failed harvest and thin stores (K02)

- **Do.** First run three seeds, four seasons, and report how often a place has both a failed harvest and stores below two seasons' need. The two earlier counts disagree (`13_content` K02). Then one reader, `failed_harvest_at(w, rung)`: both conditions, the number of seasons a new
  fixture, 2 [ASSUMPTION; Jordan to correct]. It is local to one place and read only by OCC-1's `dearth` row.
- **Do not touch `ERA_CONDITION_READERS`.** Its `dearth` row is the realm-wide trouble and belongs to part 2's HARDSHIP/1.
- **Sources.** CN 04 §4; `season_band_of`, `larder_input`, `hunger` in `queries/world_q.py`.
- **Wrong if.** Hand-built: a failed harvest with full stores counts, or empty stores after a good harvest do. If it never holds in three seeds, that is the finding: report it and do not tune the number.

### OCC-1. The content's occasions (D4), run by PROMPTS

| row | who has it, from his own ledger | answered by | needs |
|---|---|---|---|
| `dearth` | the place's holder; a resident | `transfer`, `exchange`, `issue`; `petition` | DTH-1 |
| `sickness` | kin of, or the holder over, someone he saw worsen | `tend`; `issue` | DEC-3, DRW-2 |
| `instructed` | the envoy holding an instruction | `tell`, `issue`, `conceal` | DEC-4, VD 3 |
| `summoned` | an accused or witness who learned a date | `speak`, `tell`, `move` | CRT-2 |
| `offence_known` | a judge who knows of a listed offence | `open_case` | LAW-1, CRT-1 |
| `failing_together` | someone who has stood at two decaying places | `examine`, `research`; Church seat: `open_case`, `utter` | committed onto SPR-1's branch |

- **Do.** Add a row and its stamp only when its producer is merged; several pull requests are expected. `migrate` is on no row. The rows `matter`, `council`, `party` and `writ` are VD 8's: do not add CN's names for them.
- **Wrong if.** Two rows match one situation; or per row, the control.

### CRT-1 and CRT-2. Offences and the sitting (K03, K04), run by COURTS

- **CRT-1.** `_eff_open_case` takes its offence from `offences.yaml`; an offence not listed is refused, and so is one whose row's condition does not hold. The sentence is the row's; where it has none, VD 23's default. Wrong if two offences before one bench give one sentence.
- **CRT-2.** After VD 3, 8 and 23: the court is the one the judge's seat gives (civil or Church); setting a date tells the accused and the witnesses. Wrong if a case opened in play has no dated sitting, or the convicted still performs an act of office next season.

### ORD-1. Was the order obeyed? (K08), run by ORDERS

- **Do.** One reader, `order_obeyed(w, record)`, that finds the row's named fact (for `send_grain`, a matching `transfer`). VD 13's consequence reads it. `management_orders` is not yours to delete: part 2's day core (M.C) does that.
- **Wrong if.** An order of `send_grain` counts as obeyed with no matching `transfer`; a refusal does not name the deed refused.

### REA-1. How far a Church court reaches (I05a), run by COURTS. Can start now

- **Do.** For a Church judging seat, reach depends on whose land the accused stands on: Church land, yes; Crown land, yes only if the Crown's holder or `off_archbishops_rep` has given leave on record; Hafenmark, no; Varfell, yes (the writing has the Jarl Council resist, and nothing carries that yet: say so); land nobody holds, no.
  Keep it as a small table by faction, not as `if` lines on names.
- **Where.** Where a bench's ground is asked, which is `sits_over`: in `state/gate.py` through `scope_reaches`, `may_determine` and `may_appeal`; in `queries/world_q.py` through `judging_set` and its other callers; and one call in `loop/matter.py`. Every caller must agree, so grep `sits_over(` and name each in the pull request.
  **Not `purview_reaches`,** which also decides orders and appointments. `gate.py` may not import `queries/`, so the faction holding the land (`world_q.holder_faction_of`) is passed in.
- **If no existing record can carry "leave"** Crown land reads as no, and the pull request says so. If the table would need a new roster key, name it `church_reach`, and this card owns it.
- **`offices.yaml` is not edited:** `off_confessor`, `off_cardinal_justice` and `off_senior_inquisitor` keep `scope: {realm: true}`; the table narrows it.
- **Sources.** CN 07 §1.1 "Jurisdiction by who holds the land".
- **Wrong if.** Hand-built: a Church case against an accused standing at Gransol is docketed or decided; the same case at Himmelenger is not. An order or appointment by a Church seat changes.

### SIG-1. What the case is about matters to those who judge it (K06)

- **Do.** In the sitting, `bears` is an empty dict (`seam/wrappers/sigma.py:2712`, whose comment says it has no carrier). Fill it from the tag of the offence on the matter's docket item: `{tag: 1.0}` where the side called "for" is the accuser, `{tag: -1.0}` where it is the accused. `bearing`, `conflict` and `_holds` already read it. An offence with no tag, or a matter with no offence, leaves it empty.
- **Wrong if.** Swapping the offence for one with another tag leaves the pool of a person whose pursuit or conviction carries the tag unchanged, or accuser and accused get the same sign.

### KNW-1. Known by standing (P03)

- **Do.** `known_persons` also returns those known by standing. The claims exist: `boot/realm.py::seed_held_by` already gives everyone a `held_by` claim for each seat whose ground covers their home. For each seat and rung the holder has such a claim about, add the person `believed_holder` names. Seed nothing and read nothing from the world.
- **Watch.** `known_persons` takes claims and an actor id, and `believed_holder` takes the person. Share its newest-claim scan; do not write a second.
- **Wrong if.** A villager cannot name the King, or can name a villager two duchies away. Report the change in candidates per person: this widens every list built from it.

---

## 9. Not ready, and not built

**Not ready: one thing missing each.** The coordinator answers or drops it.

| what | missing |
|---|---|
| I09a, the Wardens as a body with seats | a body must belong to a member of `rosters.yaml: factions`, and the Wardens are none. Either they become a faction, or they stay two people with no body. The card is written once that is said |
| empty minister, bishop and Lions' Helm seats | people (`13_content` J2) or anything for them to do |

**Not built,** with the reasons in `13_content` §4: sureties, appeal and precedent; dues, pay and tithe; `bar the road`; hard winter and any delay to travellers; forgetting as lost memory; heads for settlements, communities and families; rites and Church ranks;
the Order's split; guilds and the rest of the Restoration; regency; arcs; a calendar; marriage; bands on Church influence; truce and ransom; goods and prices; new thread verbs. Called cards for strife wait for part 2's trouble table.

---

## 10. For Jordan

Nothing here waits for an answer. The four questions are `13_content` §6, numbered there J1 to J4 (not the head's J numbers). The defaults built on:

| question | built meanwhile |
|---|---|
| how far Parliament binds the sovereign | the vote stays needed, and Parliament is made able to give it (PAR-1) |
| may the cast grow past 46 | no |
| do the held threadwork verbs return | no; the Southernmost and its spread are events and places only |
| what the castes are | none is authored |

He is also asked, by mark on the row, about: Ehrenwall's first name (PEO-1), five Church electors (SEA-2), whose side each crowd is on (COH-1), and every row drawn from infill.
