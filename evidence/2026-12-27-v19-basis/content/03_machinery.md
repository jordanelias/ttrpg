# The small additions the cards need

Prepared 26 December 2026 for the planner of workplan v19. Nothing here is built. Read against `origin/main` at `303638db5`
(paths are under `engine/season/`). "B1" to "B7" and "C1" to "C5" are the decisions taken on Jordan's behalf on 26 December (branches `rulings-b`, `rulings-c`), assumed here and not built.

## 1. In one table, in order

| | addition | in a sentence | needed by | waits on |
|---|---|---|---|---|
| 1 | **OLD QUARRELS** | seven rows of data, and one line so that three of them plant ill will | the seven opening cards | nothing |
| 2 | **DRAW** | choose the card first and then its place, and let a card that fell rest | every card that falls in play | nothing |
| 3 | **ANY SITE** and **CONDITIONS** | the storm's harm works on fields too; three new conditions | *river takes the low fields*, *crop that comes up wrong*, *fever on the road*, and the season of *hard winter* | 2; the storm half of B1; and B5 before the two that take food are loaded |
| 4 | **ROADS** | a card can lengthen journeys for a season | *hard winter*, *river is up*, *road that took too long* | 2 |
| 5 | **PAPER** | a card can put a sealed instruction in an office-holder's hands | the two envoy cards | 3 (same file) |
| 6 | **LANDINGS** | a card can halve what one harbour brings in for a season | *late ship* | 3 (same file); B5 |
| 7 | **TWO PLACES** and **INSTRUCTED** | the two prompts v17 already designed (OCC-1) | the torn-ground and envoy cards | SPR-1; 5 |
| 8 | **ASKS** | a petition carries one to three concrete asks | the old quarrels; hunger petitions | B4, which is its first third |
| 9 | **REFUSAL** | a town or a garrison refused may stop answering its lord | strife without a fight | B2, 8 |
| 10 | **BROKEN GRANT** | people can act on a promise taken back | endings that begin the next quarrel | 8 |
| 11 | **LAST STRAW** | an unanswered wrong and a fresh event together prompt somebody to act | all strife | 8 |
| 12 | **SPOKEN OF** | the person talked about is prompted | rumour, feuds | nothing |
| 13 | **SOLDIERS' TERM** | a body kept under arms over a year may ask to go home | mutiny in play | 8, 9 |
| 14 | **SPEAKER** | a refusing town may raise its own speaker | towns that govern themselves | 9, C4, **and Jordan** |
| - | **PAY** | soldiers are owed something | arrears in play | **not in v19** (section 4) |

Items 1 to 7 are the deck. Items 8 to 13 are the middle of strife, and matter more to play: they give every quarrel somewhere to go, whether it came from a card or not.

**If only four are built:** DRAW, ROADS, ASKS, REFUSAL.

**How to judge any of them.** The audit found that a loud event with nothing to do about it brought no acts, and that a prompt decides most choices where it applies. So each item below is compared with the *same world, same seed, with only its row removed*. Counting acts in one arm shows nothing.

---

## 2. The deck

### 1. OLD QUARRELS
- **Touches.** `deck/grievance.yaml`, and one line of `boot/realm.py`. The rows were written out and pass the present loader. A working copy is at `_work/openers.yaml` beside these files; its sentences are placeholders and the ones in `02_cards.md` should be used.
- **Two things the rows alone do not do**, found by building world 0 with each card:
  - *Three of the seven plant no ill will at all* (the toll, the grain, the Guild's shut door). `boot/realm.py::seed_goals` passes a goal's dislike on through the person's loyalty to their faction. The Guild has no authored head to be loyal to, so nothing passes (toll, grain). The Commune's representative is disloyal to Hafenmark, so the dislike turns on the aim itself and not on the other person (shut door). That suits a faction's creed and not a private wrong. A card's own `goal`, aimed at one office, should give its dislike to whoever holds that office regardless. One line; without it the three cards are only a memory and a topic.
  - *None of the seven lets the wronged person petition* (`complaints_held` is empty for all), and only two put the other person among those they might plot against (the passed-over jarl, whose walls), because the rest do not know which office the other holds. Item 8 gives the petition.
- **Also.** Two comments in data are out of date and mislead whoever builds next: `tensions.yaml`'s header says the deck is off (it is on), and `deck/weather.yaml`'s says winter and delay have no value (roads now have days).
- **Works when**, in one season: the world opens with one quarrel; its two holders hold different values of the same fact; the holder of the office named does at least one thing more about the other person than in the same world without the card.
- **Load two now, five later.** One season each showed that *family from Skogheim* and *whose walls* bring acts today and the others next to nothing. Load the other five with item 8, or they are cards nobody can answer.
- **Wrong if.** Across seeds 0 to 8 two different cards lead the same person to the same acts; or the aim follows the *person* after they lose the office.

### 2. DRAW
- **The fault it repairs.** `draw_cards` picks a *place* for each family first, then a card among those that may fall there. A card that can fall in 14 harbours therefore drowns one that can fall in one office. There is also "no chance of nothing": every family with anywhere to fall does so each season. I simulated only the choice (no effects) over twenty seeds of ten years, with the full v19 deck and the starting map:

| rule | cards a season | late ship | hearth fever | hard winter | Prince's schooling | win a duke |
|---|---|---|---|---|---|---|
| today: place first | 3.0 | **30 times in 40 seasons** | 25 | 4 | **1** | **1** |
| card first | 3.0 | 20 | 18 | 3 | 4 | 4 |
| card first, and a fallen card rests three seasons everywhere | 2.6 | 10 | 10 | 7 | 5 | 5 |
| **card first, rests five seasons** | **2.0** | **6** | **7** | **4** | **5** | **5** |

  Under the last rule all fourteen cards in the trial fell between four and seven times in ten years, and some seasons bring fewer than three.
- **The change.** In `loop/matter.py::draw_cards`: swap the order of the two draws, and let `_recently_fallen` also bar the card everywhere for five seasons. The second is one new fixture, `card_rest_seasons`. `card_recurrence_seasons` (8, for one place) stays.
- **And one plain fault.** `PLACE_FINDERS` offers foreign ground: Schoenland's own harbour is in `harbour_town`, and Altonia's land is in `territory`. A card falling there uses one of the season's three and nobody in the realm meets it. Leave foreign roots out of every kind of place except `seat`.
- **Works when.** A run of the draw alone over 40 seasons shows every card between three and nine times.
- **Wrong if.** Any card falls more than once in four seasons on average; or a season with an eligible card in every family has none in twenty seeds; or the same seed gives different draws on two runs.
- **Moves** the pinned results of worlds, since it changes which cards fall.

### 3. ANY SITE and CONDITIONS
- **The change.** B1 turns `_card_site_band` into a share of what the site has, for the harbour. Name the kind of site in the card and accept `field` as well: `{kind: site_share, site: field, per_mille: 200}` on `farming_territory`. Let `store_share` fall on `farming_territory` too; its code already looks beneath the place it is given.
- **Three conditions**, each one line in `PLACE_CONDITIONS` and `CONDITIONS`: `winter`, `spring_or_autumn` (with `spring` for the field), and `guest_from_a_sick_place`: someone at home here stood, last season, in a town where a `sickness` card had then fallen (the town and not the house: hardly anyone travels, and a house is too small a net). All read the calendar, the log, or where people have been. Nothing is stored.
- One card, two conditions: *crop that comes up wrong* needs only `borders_broken_site`, which `farming_territory` allows today.
- **Touches.** `data/tensions.py`, `loop/matter.py`, `rosters.yaml: tension_effects`, `deck/weather.yaml`, `deck/sickness.yaml`, `deck/tear.yaml`.
- **Works when.** In a spring season one field stands a fifth lower, its harvest is smaller by the same measure, and the townspeople have mending on their list. For the fever: put a traveller from a fevered house into another, and the second is eligible next season. Take the traveller away and it is not.
- **Wrong if.** The fever reaches a third of the realm's households in ten years; or fields average under 900 in a run where only crowds act.

### 4. ROADS
- **The change.** One new effect, `road_days`, with either `times: 2` (hard winter) or `legs: 1` (the river, the long road). Like the drought card it writes nothing: `queries/world_q.py::road_days` reads back whether such a card fell this season on the land or town of either end, or one the route passes through. That one function already serves travellers, letters, armies and the courts' summons, so all of them slow together.
- **What people are told.** A journey shows its days before setting out. Those days include a card the traveller knows of, and *leave out* one they do not. The real days are used on the road. On arrival (`loop/effects_migration.py::arrived`) the traveller learns why they were late: snow, the river, or, on the long road, nothing they can name.
- **Touches.** `queries/world_q.py` (one function), `loop/effects_migration.py` (one line), one name in `data/tensions.py`'s list, the page a player reads before travelling.
- **Decide while building.** A journey already under way when a card falls keeps its day (`Underway.until`). Leave it so: cards fall at the season's opening, and the commonest road in the peninsula is three legs (21 days for a traveller, 9 for a letter, 30 for an army). The longest is six (42, 18 and 60), so doubled it is 84, 36 and 120: only a far-marching army overruns the season.
- **Works when.** In one winter season with the card, S-001 to S-002 takes 14 days and not 7, and a letter 6 and not 3. The same season without the card is unchanged.
- **Wrong if.** An army whose doubled road runs past the season (five legs or more; 32 of the 630 pairs of towns) is silently lost, and does not simply arrive in spring; or a summons under a hard winter arrives after the sitting it calls to and the person is judged for not coming. The second is a rule for the courts to honour, and should be tested by hand.

### 5. PAPER
- **The change.** One new effect, `paper_to`, allowed only on `where: {kind: seat}`. It makes one document (a `dispensation`, sealed, with no maker inside the realm) held by the seat's present holder, and gives that person the memory of what it says. The card carries `terms:`, an *office*, which may be a `choose_one` list. `boot/realm.py::seed_content` already makes held documents in this way at the start; this does it at MATTER.
- **It is not an order from anyone in the realm.** It has no stages, so it can never be "ignored" in the sense of ED-FA-0059, and no court here can punish it. What the envoy owes the Emperor is the envoy's own aim, which is already in `goals.yaml`.
- **Touches.** `data/tensions.py`, `loop/matter.py`, one row of `write_matrix.yaml` (MATTER may make a document), `deck/outside.yaml`.
- **Works when.** The envoy, and nobody else, holds the paper and knows it; it can be shown, hidden, copied or stolen like any other.
- **Wrong if.** Anyone else learns of it with no act done; or the envoy has no choice added by it.

### 6. LANDINGS
- **The change.** One effect, `landings_short` (`per_mille: 500`), on `harbour_town`. Read back by `queries/world_q.py::produce_input`, which already hands the harvest each site's condition: that harbour counts at half, for this season only.
- **Works when.** One harbour town takes in half its usual grain and salt that season and all of it the next, and the harbour itself is unharmed.
- **Wrong if.** The town's hunger is recorded as "more mouths than food". A fourth cause should be added where B4 mends that reading: *the ship did not come*.
- **Hold back** until B5's figures are in. Salt was already running out.

### 7. TWO PLACES and INSTRUCTED
Both are designed in v17 part 4 (OCC-1) and need only building. TWO PLACES prompts someone who has stood at two failing places to examine, research, or, for a Church office, open a case or preach. INSTRUCTED prompts whoever holds an unanswered instruction. To v17's `tell`, `issue`, `conceal` add **ask for a meeting** and **offer an agreement** (`covenant`), or the envoy can never actually bring the demand to the court.

---

## 3. The middle of strife

### 8. ASKS
- **What B4 already decides.** A hungry town's petition gains one line, `asks`, with one remedy for each cause of hunger.
- **The rest.** (a) The line becomes a list of one to three. (b) The list of possible asks is one data file in the shape of `order_kinds.yaml`: a name, the act that grants it, the event that shows it granted, and the event that shows it broken. `01_strife.md` section 5 is the draft, nine rows. (c) `complaints_held` accepts one more matter: a wrong from the old quarrels, or a named holder one is aggrieved toward, with the asks that suit it. (d) Granting some leaves the rest open. Saying no is an answer the town hears; the game has no act for it today, only silence, so B4 has to supply one, and this uses the same. (e) `forgive` waits until something has happened about the wrong (`02_cards.md` section 5 shows why).
- **Appeals.** If the matter is the nearest office-holder, the petition goes to the next one up. `governors_named` already walks upward and only needs to skip the person complained of.
- **Touches.** `loop/effects_information.py::_eff_petition`, `queries/world_q.py` (`complaints_held`, `governors_named`, `_answered`), `rosters.yaml` (petition's keys, `occasion_answers.petition_held`), one new data file and its loader.
- **Works when.** In one season built by hand: the Jarl asks the Confessor to *judge* and to *release*; the Confessor grants a hearing and not the release; the Jarl's page shows one granted and one open.
- **Wrong if.** Over eight seasons lords grant nearly everything or nearly nothing; or petitions crowd out other acts beyond the share B7 allows for one act (a quarter); or an ask can be granted by an act that would have happened anyway, so nobody chose it.

### 9. REFUSAL
- **The change.** B2 defines a risen town (`risen(town)`), read from the log and stored nowhere, with three doors shut: raising soldiers, taking stores, giving orders. Give it a second way in. A crowd whose petition was refused or left a season without answer may refuse, by the act it already has (`evade / defy`), with *its own petition* as what it stands on. This is the refusal kind `compliance.withheld`, which the game already counts as the opening of strife.
- **What it leaves out.** Work goes on, so refusing never starves the people who refuse. No draw against walls: it is a decision and cannot be "put down" by a roll. Soldiers in the town make it obey while they stay, exactly as B2 says.
- **Why it is not a bias towards revolt (J-6).** It opens only after a petition and an answer, it hands land to nobody, and any grant ends it.
- **Garrisons.** The same act for a guard body, against whoever commands it.
- **Touches.** `verb_table.yaml` (`evade / defy` accepts a petition), `queries/world_q.py::risen` (new under B2), `rosters.yaml: occasion_answers` (one row, `petition_refused`).
- **Works when.** By hand, in one season: a town asks, is refused, and refuses; its lord tries to raise men there and is told why they cannot; the lord grants, and next season they can.
- **Wrong if.** More than one town in ten is refusing in an ordinary season; or refusals never end; or no lord ever answers one, which makes it scenery.

### 10. BROKEN GRANT
- **What runs.** Papers such as an immunity or a charter say what the lord may not do. `queries/world_q.py::breaches` finds, for each party, a paper they saw broken, and stamps a prompt called `breach`. No row says which acts answer it, so nothing follows.
- **The change.** One row: `breach` is answered by `petition`, `evade / defy`, `open_case` and `conspire`. And one repair: a grant whose paper is *destroyed or revoked* no longer counts as in force, so stripping a charter reads as no breach at all. Read a grant ended early by its maker as broken.
- **And a limit found in reading.** Only a party who *saw* the breach counts it. For a town that is right: it happened there.
- **Works when.** By hand: the lord frees a town of levies, levies it next season, and the town is prompted and may refuse at once, without asking first. Without the row nothing changes.
- **Wrong if.** Lords stop granting because every grant costs them later; compare grants before and after.

### 11. LAST STRAW
- **The change.** One prompt, `last_straw`, read from the person's own memory: they hold a wrong or a petition with no answer, *and* a memory from this season or last of an event on a short list touching the same lord or town. The list, in data: that lord's death, an arrest or a taking there, a killing or wounding by the lord's people, a levy, a tear card, a neighbouring town's refusal being granted, and **any of these heard of from someone else, true or false**. It is answered by the acts already open to that person: petition, refuse, plot, leave; and riot for the hungry alone (B3).
- **A lord's death does one thing more.** Petitions unanswered by the dead are put to whoever takes the seat, who has refused nothing yet.
- **Touches.** `rosters.yaml` (one list, one row), `queries/world_q.py::questions_for` (one stamp).
- **Works when.** By hand, two arms: an old wrong with no arrest, an arrest with no old wrong, and both. Only the third prompts. Then the same with the arrest merely *lied about*.
- **Wrong if.** More than one named person in ten is prompted in an ordinary season; then the list is too long. Shorten it, and do not weaken the prompt.

### 12. SPOKEN OF
- **The change.** One prompt: a person holds a memory that someone told somebody something about *them*. Answered by asking the teller for a meeting, `challenge`, `tell`, `forgive`, `open_case`.
- **Check first.** The memory of a telling records that a telling about the subject occurred. Whether it also names the teller to the person told of it was not settled by reading.
- **Wrong if.** It answers praise; ask only for claims the subject would count against the teller.

### 13. SOLDIERS' TERM
- **The change.** One reading over facts kept already: a body under arms for more than four seasons since it was formed or last discharged, or on another's ground while its ration ran short. It is stamped as a complaint with one ask, *send us home*.
- **Works when.** By hand: a body formed five seasons ago petitions its commander; one formed last season does not.
- **Wrong if.** The three standing garrisons petition for ever from the fifth season. **They would, as written**, because they stand from the start. So count only bodies *away from their home town*.

### 14. SPEAKER (Jordan's choice)
- **What it would be.** A town that has refused for a whole season may raise one of its own as speaker: a new person with a name (C4 supplies the way) who holds an office over that town alone, made by nobody above. The lord may confirm them, bargain, or arrest them.
- **The two options.** *(a) A town's refusal stays a refusal*, a bargaining position without a head, and all rule still comes down from above; order and rank stay as the setting describes them. *(b) A town can make its own ruler*, so self-governing towns can appear, spread and join, which the setting has never had and which gives common people a way to power. The two make different games.
- **Recommended:** (a) for v19, with (b) kept as designed here. Refusal must first be seen to work. B2 assumes that some leader may rise from a crowd that rose; if Jordan picks (b), this is that leader.

---

## 4. Pay is its own card, and not yet

Soldiers' arrears need something to be paid *in*. There is no coin in play, though coin is on the list of goods, and food reaches people by itself. Building pay would mean putting coin into the world, into chests and hands, and giving it uses. That is a decision about goods (audit finding A-F2), with strife as one result. When it is taken, pay adds a third fact to SOLDIERS' TERM ("a season's keep was not given") and no other strife machinery. Until then *unpaid garrison* stays an old memory at the start.

---

## 5. What can be built side by side

| track | items | files it owns |
|---|---|---|
| **Data** | 1 | `deck/grievance.yaml`; one line of `boot/realm.py::seed_goals` (ROY-1's file); the two stale comments |
| **Deck** | 2, then 3, then 5, then 6 | `data/tensions.py`, `loop/matter.py`, `deck/{weather,sickness,tear,outside}.yaml` |
| **Roads** | 4 | `world_q.road_days`, `loop/effects_migration.py` |
| **Petitions** | B4, then 8, then B2, then 9 | `loop/effects_information.py`, the petition functions in `world_q.py`, `verb_table.yaml` |
| **Prompts** | 7, 12, then 10, 11, 13 | `rosters.yaml: occasion_answers`, `world_q.questions_for` |

- Data and Roads run beside anything. Roads adds one name to a list the Deck track owns; agree the name first.
- `queries/world_q.py` (12,500 lines) and `rosters.yaml` are shared by three tracks. They touch different functions and rows, so they will merge, but the last two tracks should not be open on the same day as each other if it can be avoided.
- The prompts for torn ground (7) land on SPR-1's own branch, as v17 already orders.
- The storm part of B1 and item 3 change the same function. Give both to one builder.
