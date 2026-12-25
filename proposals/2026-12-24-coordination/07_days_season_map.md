# The ninety-day season against the code: what assumes five laps, how to build it, what Layer 1 must say

## Status: PROPOSED. An input to the stage-4 plan. Ratifies nothing; edits no ratified document. Nothing here is built.

Written 2026-12-24 against `4d501e5f2` (last commit touching `engine/season/`: `b15d24647`).

Sources, in order of precedence: Jordan's rulings (time model part 2 §2, R1 to R29); time model **part 12**
(`origin/claude/quirky-davinci-5ti0g2` @ `43c59d319`), which replaces part 9 §2, part 10 §4 to §6 and part 11 §2 to
§4; part 9 §5; the season-idea adjudication §7 (`origin/claude/epic-allen-o75h44`).

**How to read the marks.**

- `[P12]`: rests on part 12's own text, which is PROPOSED. It changes if Jordan corrects one of part 12's
  "say if wrong" items or open questions.
- `[I]`: my inference. `[grep]`: the line was found by search and the function body was not opened. Everything else in
  section 1 was read in the function body.
- **Nothing was executed for this file.** Every statement about behaviour is from reading.

**Three words.** A *lap* is one pass of today's loop. A *stretch* is a run of days in which everyone chooses once.
The *core* is the piece that cannot be divided (section 2, piece C).

**What is ruled and what is not.** Ruled: the ninety-day season as the one to design around, with adjustable lengths
(R23); days (R14, an approval to amend, not to build); five meetings or fights and five written pieces (R2, R8, R11);
arrival in the same season (R9). **Not ruled:** building it first as five stretches of eighteen days. That is
the adjudication's recommendation, repeated in part 12 §B1. Sections 1 and 2 assume it.

---

## 1. Where the code assumes laps, one scene a lap, or once a season

Paths are under `engine/season/`. A "season" test compares against `w.tick`, which is the season's number.

### 1.1 The loop itself

| file, function | assumes | the ruled season needs |
|---|---|---|
| `loop/driver.py` `season` :282, `laps` :352 | the number of passes is `scene_budget`, the same fixture as a person's allowance | its own count of stretches, and the days in each |
| same, before the loop :350 | CALENDAR and MATTER run once, before anyone acts | MATTER stays once (the accounts). CALENDAR also runs at the start of each later stretch, or nothing set in motion can come due the same season (R9) |
| same, `pending_matter` :357, :419 | CALENDAR's and MATTER's events join the first lap's fan-out only | true for MATTER. A date that comes due in stretch 3 must be witnessed in stretch 3 |
| same, reset :346 | `_spent`, `_realised`, `_refused`, `_deliberated_at` are emptied each season | the two counts restart. A refused request must stay refused across the boundary "until something changes" `[P12]`; today the season's end forgets it |
| same, bookkeeping :381-412 | an act done once is barred for the rest of the season; a refusal is stamped `(season, lap)` | the stamp becomes `(season, day)`. The bar itself is `opportunity_key`'s (1.3) |
| same, log append :413 | events enter `w.log` after RESOLVE and ENCOUNTER have both finished the lap | acts on day 3 and day 15 of one stretch are folded together, so the later one cannot read the earlier one in the log (piece C, question 1) |
| same, close :423-429 | CENSUS, the endings read and `w.tick += 1` happen once | unchanged. Row 45 stands |
| same, return :435 | `rounds` is the lap count | reports stretches; many instruments read the key (1.8) |
| `loop/driver.py` `_questions_at_barrier` :268 | "since I last chose" is a `(season, lap)` pair | `(season, day)` |
| `loop/driver.py` `__init__` :189 | refuses `scene_budget` under 1, as "a season with no lap" | the refusal belongs to the stretch count |
| `loop/calendar.py` `calendar` :33 | a date fires when `due_at <= w.tick`; `due_at` is a season number; vacant dates lapse and undated matters are given a slot in the same call | `due_at` is a season and a day; it fires in the stretch that holds the day. Lapse and re-slot still happen once a season |
| `loop/deliberate.py` `deliberate` :68 | `scene_budget` is the person's base (:84-88; its comment already warns of the two meanings) | two counts of five, and days |
| same, release loop :244 | at most `scenes_per_lap` (1) scene leaves per lap | as many things as fit the stretch's days |
| same, debit :251 | a refused act costs its scene (cites row 51) | a refused meeting costs the day and no count (row 51, section 3) |
| same, :163 | no plan is stored; each lap asks again from nothing | R10's plan: kept, changeable until a thing begins |
| same, `ask_budget` :159 | one number, less what was spent | days left in the stretch and season, plus both counts |
| `loop/deliberate.py` `_qualify_by_lap` :387 | ids carry `:r<lap>`; lap 0 is unmarked | ids must stay distinct when one person does the same thing twice in one stretch: qualify by day |
| `loop/deliberate.py` `_closed_by_refusal` :295 | a refusal closes an opportunity for this season, lifted by news stamped `(when, lap)` | same rule, day stamp, survives the season's end `[P12]` |
| `loop/resolve.py` `resolve` :1797, `_canonical_order` :71 | the order is five strata, then a hash | day comes first in the key, then strata, then hash |
| same, rivals :80-116 | rivals are only over a seat, a Record or a larder; the order is a hash (`rival_precedence="hash"`), and under `draw` the odds are the actor's own skill (`seam/wrappers/sigma.py` `precedence_net` :680) | several callers for one person on one day (1.9, item 1) |
| same, site clamp :1945-1994 | changes to a site are summed and clamped once a pass | still once per fold; if a stretch is folded in day groups this becomes once per group |
| `loop/encounter.py` `encounter` :55 | every fight declared in the lap is fought after every other act of the lap | a fight on day 3 must not follow a letter on day 15 (piece C, question 1) |
| same | `march` is declared and fought in one pass | muster, march by legs, then a field of three days |
| `loop/witness.py` `witness` :581 | everything reaches everyone in the pass it happened in. About 21 places stamp `Claim(when=w.tick, lap=self.lap)` | what is seen lands that day; what is written lands on the day it arrives, perhaps next season |
| same, `newly_held` :794 | a paper is new if held since this season | new since the last fold |
| `loop/witness.py`, presence | who saw it is read from where people stand when the lap ends | where they stood on the day it happened |
| `loop/matter.py` `matter` :544 | harvest, upkeep, wear, sickness, terms, lapses, once | unchanged; correctly once |
| same, travel pass :1103-1197 | a road leg ends at the next season's MATTER; `road_hazard` is drawn there once per traveller | legs end on days; the hazard belongs to the journey |
| `loop/matter.py` `dock_petitions` :461 | petitions reach the docket once a season, one per seat | a petition reaches the docket when it arrives |
| `loop/matter.py` `_standing_crossings` :385 | compares claims with `(when, lap)` | day stamp |
| `loop/census.py` `census` :31 | reads this season's demands for unnamed persons, once at the end | may stay once. A person needed on day 10 is then not named until the season ends; the core does not have to solve it `[I]` |

### 1.2 What a person decides with

| file, function | assumes | the ruled season needs |
|---|---|---|
| `decision/budget.py` `budget` :18 | returns scenes: base, less the wound penalty, less one for each leg travelled, floor 1 | two counts. The wound goes on reducing the five; the leg penalty goes, or a traveller pays twice `[P12]` |
| `decision/choose.py` `pack_scenes` :1277 | the whole season's remainder is one sum of scene costs; a scene over one slot costs 2 (`extended_scene_cost`); up to 3 interactions a scene | price in days, spend from the right count, stop at the stretch's last day |
| same | distance is priced only when `route_pricing` is on (shipped off) | distance is always days |
| same | management orders form their own free run, but the list is empty (`data/rosters.yaml:1887`) | the hook for free orders (R12, R13); the test becomes "goes to someone under you" |
| `decision/choose.py` `make_chooser` :1053, docstring :880-920 | noise is keyed by season, person, verb and subject, so every lap draws the same noise | decide whether a new stretch draws again; today's answer (no) can stand `[I]` |
| `decision/choose.py` `settle_answers` :649 | one answer to one order in one deliberation | same rule for "yes, no, or another day" |
| `decision/sheet.py` `Offer.cost` about :344, `recap` about :580 | costs shown in scenes; "news since" is `(when, lap)` | days and two counts; day stamp |
| `decision/options.py` :1676, :1693 `[grep]` | the newest claim wins by `(when, lap)` | day stamp |

### 1.3 The carriers and the tables

| file, item | assumes | the ruled season needs |
|---|---|---|
| `state/carriers.py` `Act` :799 | no day, no length, no form | a day, and the form (in person, writing, order, force, alone) where the verb allows more than one |
| `Scene` :678, `cost` :743 | cost 1 or 2; no place and no day | a length in days and a day |
| `Event` | `emitted_at` is the season | also the day |
| `Claim` :350 | `lap` is the one place a lap may be stored, by test | the same field, holding a day |
| `Date.due_at` (a season), `Date.fired` | written at RESOLVE and CALENDAR (`write_matrix.yaml:101-119`) | season and day |
| `Person.travel_leg` :982, `PersonInterior.travel_leg` :1036 | a list of legs whose only use is to cost scenes next season | a journey in progress: from, to, day of departure, day of arrival |
| `state/world.py` `content_hash` | folds every carrier field and `emitted_at` | any new field moves every pinned hash. Do it once |
| `data/verbs.py` `VerbRow` :101 | no column for form, length or small thing | three facts per verb `[P12]`: how it reaches, days, small thing or not |
| `data/verbs.py` `opportunity_key` :2004 | a distinct act happens once a season | a second meeting with the same person about the same matter is lawful on another day; what closes it is "refused until something changes" `[P12]` |
| `data/fixtures.py` | `scene_budget` 5, `scenes_per_lap` 1, `interactions_per_scene` 3, `extended_scene_cost` 2, `budget_leg_penalty` 1, `leg_unit` 2.0 | stretches, days, two counts, days per leg by kind of traveller, winter factor (no value exists `[P12]`) |

### 1.4 Things that travel, and things that are sent

| file, function | assumes | the ruled season needs |
|---|---|---|
| `loop/effects_migration.py` `_relocate` :223, `_eff_move`, `_eff_migrate`, `_eff_comply` :132 | the traveller leaves and arrives in one act; an order's journey too | nobody is anywhere but on the road until the day of arrival, and can be met only there `[P12]` |
| same, `_turned_back` :115 | a bad throw sends him home at once | a journey turned back costs the days ridden `[P12]`. The verb-design branch proposes "slows, does not turn back", to land with days |
| `loop/effects_information.py`, `give` about :1485 | goods and papers change hands at any distance in the same act | in person it needs a meeting; sent, it takes days |
| `queries/world_q.py` `_last_journey` :4053, `road_input` :4080 | a journey is a pair of instant changes of place; one hazard draw a season | reads the stored journey |
| `loop/witness.py` letters, orders, decrees (`addressee_reads`, the petition block after :800) | the addressee knows it in the pass it was written | the day it reaches him |

### 1.5 Courts and dates

| file, function | assumes | the ruled season needs |
|---|---|---|
| `loop/effects_governance.py` `_eff_convene` :515, `when` :559 | a court is called for next season. CALENDAR runs before anyone acts, so one called this season cannot sit this season | a day, which may be in this season (R9) |
| same, the date's id | one date per season, seat and place | one per day |
| `loop/effects_information.py` `_eff_determine` :788 | an adjourned sitting still disposes of the matter. Its own docstring (B24.38) says so and that no computed sitting reaches it | adjourning keeps the matter open and sets a new date `[P12]` (owed before building, §B7) |
| same, challenge window | `served season + challenge_answer_ticks` | seasons or days: undecided. Part 12 leaves terms in seasons, but a challenge answered next season contradicts "comes to you, you answer" `[I]` |
| `queries/world_q.py` `sittings_before` :839 | the judge is asked only if his "date came due" claim is stamped with the due season | the due day |
| `queries/world_q.py` `sitting_asked` :439, `fired_tick` :423, `reopening_barred` :406 | seasons | day where they order events; seasons where they count a term |
| `queries/world_q.py` `lapsing_items` :990 | `docket_lapse` in seasons | unchanged |
| `queries/world_q.py` `asked_questions` :8481 | a person asked a question attends to it only in the season he was asked | he may be asked on day 88: until answered or lapsed |

### 1.6 War and long work

| file, function | assumes | the ruled season needs |
|---|---|---|
| `queries/world_q.py` `marches_into` :3172, `_march_acts_this_tick` :3634; `data/requires.py` :870 | one march a season into a territory; two marches in the same lap each see themselves as first | the cap may stay a season's; the count must see acts of earlier days |
| `queries/world_q.py` `siege_pressed_by` :3726 | a siege exists only in the season its march was made | long work that lasts until lifted |
| `queries/world_q.py` `occupying_faction` :3657, `withdrawals` :6520 | read from this season's earlier laps, so a battle in the last lap opens no occupation and no retreat | read by day, and across the season's end |
| `loop/effects_combat.py` :816, :1020, :1321 `[grep]` | a withdrawal is open "in the season's later laps"; forgiveness is stamped `(when, lap)` | later days; day stamp |
| `queries/world_q.py` `rattled_since` :1183 | since the season began | unchanged, or days `[I]` |
| `seam/wrappers/mass_battle.py` `_entry_stamina` :249 | tiredness carried in seasons, because the lap is not in the World | may stay (the carry is off); days become possible |
| `epistemic.py` `_watches` :731, `_surveil_band` :753 | a watch counts for later laps of its own season only | long work across days and the season's end |
| `build`, `restore`, `work` (`loop/effects_founding.py` `_eff_build` :260) | each is one act, one scene | long work: days, holds you in place |

### 1.7 The pairing key: the place most likely to break silently

`(subject, when, lap)` is not only an order. It is how a person's ledger works out that two claims came from
**one event**. `queries/person_q.py` `_seen_index` :602, `deed_doer` :628, `deed_counterparty` :720 and
`holders_named` :3105 all join on it. If `lap` becomes a day, then:

1. all claims one event gives one person must carry the **same** day. A letter's content and the news of its
   writing must not be stamped with different days unless the pairing is meant to break;
2. two events on one day about one subject now collide less often than two in one lap, so some pairings will
   change. That is a real change of outcome and will move the pins;
3. `boot/realm.py` :938 and :1017 store a **seat's index and a creed's index** in `lap`, purely to keep pairs apart.
   Those are not days, and must move to another key or a reserved range.

`person_q.py` has 52 reads of `.lap`, `world_q.py` 17, `witness.py` 21, `options.py` and `sheet.py` 7, `matter.py` 1.
The newest-first comparisons among them (`world_q.py` :1540-1578, :5576, :6255, :7479-7749 `[grep]`) survive a day
unchanged. The joins are the ones to check by hand. This is CLAUDE.md §0.1 point 1: a missed writer fails with
no error.

### 1.8 Instruments and tests

These call `SeasonDriver(w).season(choose, None, contest_max_depth=...)`. **Keep that signature** and most need only
their lap wording changed. All `[grep]` or partly read.

- `harness/play_surface.py`: `SurfaceRow.lap` :331; asks the player once per deliberation; has no calendar, no days
  and no reasons to stop. It is the largest change here.
- `harness/port_oracle.py` :103: one digest per lap, exported by `tools/export_oracle_pins.py`.
- `harness/probes.py`: `_one_pass` :198 sweeps `scenes_per_lap` up to `scene_budget`; :381, :1092, :1421, :1683, :2163,
  :2440, :2506, :2657, :2886 read `scene_budget` as an allowance or as a lap count. Each must be told which.
- `harness/storybar.py` (`--at SEASON LAP`), `chronicle.py`, `corpus_run.py`, `interactions.py`, `soak.py`, `scenarios.py`,
  `scene.py`, `headless.py`: label or count laps.
- `tests/test_season_shape.py` `test_u2_the_round_index_is_a_driver_local_and_no_carrier_but_claim_has_one`: asserts that
  only `Claim` has a `lap`. It enforces row 17's reading and must be rewritten **after** row 17 is amended, not before.
- Other tests that state today's shape: `test_u2_the_one_round_arm_resolves_acts`,
  `test_u5a_core_owed.py` :61, `test_play_surface.py` :295, `test_migrate_capacity.py` :100, `test_route_leg.py` :160,
  `test_travel.py`, `test_in36_march_cap.py`, `test_sc01_fired_slot.py`, `test_refusal_memory.py`, `test_fi03_trail.py` :801.
- `tests/_realm_goldens.py` is read by about 20 test files. All seeded pins move at the core.
- `requirements.yaml` R-03 (:336 on) is measured by the `test_u2_` tests and worded in laps.

### 1.9 Two things the proposals rely on that I did not find in the code

1. **"The existing draw weighted by rank" for several callers.** Part 12 takes this from Part D row 36 and marks it
   unchecked. Row 36 does say it. The code does not do it: rivals are over a seat, a Record or a larder, never a
   person's time; the shipped order is a hash; and `precedence_net` reads the actor's own skill and no rank. It has to be built.
2. **The visited person loses time (A-63).** `harness/scene.py` :109 says this debit is "the fold's". I found none in
   `loop/`: `deliberate` debits only the actor. This too has to be built.

Checked by searching `loop/`, `queries/`, `seam/`, `decision/`, `state/` and `data/` for the ruling numbers, the
clause names, `precedence` and `seat_rank`.

### 1.10 Correctly seasonal: leave alone

Harvest, upkeep, wear, sickness; memory fade and eviction (`state/ledgers.py`); `oblige_term`, `docket_lapse`,
`strand_lapse`, `practice` windows; army readiness (`world_q.py` :3780-3866); CENSUS; `endings_reached` :4422;
`w.tick += 1`. Part 12 §B2 keeps the first four in seasons.

---

## 2. The build, in pieces

**Place in the order.** Part 12 §B7 puts the season fifth. Step 1 (the reader) is being built elsewhere and is left
out. Steps 2 to 4 (what prompted each act; ways for troubles to end; the era rule) come before it and are not cut
here. One overlap: step 2 adds a field to `Act`, and the core adds others. **Landing both in one change re-pins once
instead of twice** `[I]`; the plan must choose.

**Rules on every piece.** Nothing ships unused or switched off (2026-12-14): a column with no reader merges with its
first reader. Pins move as the plan's groups close, not per piece. Each piece's own test fails first.

### 2.1 Before the core

| piece | what | files | blocked by | who |
|---|---|---|---|---|
| **A. Amendments** | the text in section 3, once Jordan approves | `architecture/meta/04_CODE_ARCHITECTURE.md`, `architecture/holonic_ARCHITECTURE.md`, `architecture/meta/07_DYNAMICS.md` | Jordan | Sonnet, from section 3 |
| **B1. Split `scene_budget`** | a new fixture for the number of passes, read by `driver.py` :191 and :352; `scene_budget` stays the person's allowance, read by `deliberate.py` :88. Both 5. **No outcome changes**, so the realm hashes must be equal before and after; that equality is the test. Classify each harness and test read in 1.8 as one or the other. Saves are refused, since the fixtures' digest moves | `data/fixtures.py`, `loop/driver.py`, `loop/deliberate.py` (comment), `harness/probes.py`, the tests in 1.8, `hole_register.yaml` H-10 and H-124, the `sim_params.json` export | nothing | **Sonnet, now** |
| **B2. How each verb reaches** | the form, days and small-thing facts for 75 verbs, from part 12 §B2's table, with a loader that refuses a missing or unknown value | `data/verb_table.yaml`, `data/verbs.py` | nothing to write; **merges with C**, its first reader | **Sonnet**, transcribing `[P12]` |
| **B3. Days on the road** | one function: days between two places for a traveller, a rider or an army, from `route_over` :92 and `leg_points_of` :110. Values 7, 3, 10 `[P12]`. No winter value: raise it, do not invent one | `data/geography.py`, `data/fixtures.py`, a new test | as B2; merges with D1 | **Sonnet** |
| **B4. Adjourning keeps the matter open** | on `adjourn`, `_eff_determine` opens no edge, leaves the matter on the docket and sets the next date (next season until days exist) | `loop/effects_information.py` `_eff_determine`, one court test | nothing in the engine. **Coordinate with the verb-design court changes (8, 23), same function** | **Sonnet**. ⚠ no computed sitting adjourns today, so the test is hand-built and play will not show it |

### 2.2 The core: piece C, which cannot be divided

**One session, one branch, one re-pin.** The person's stretch, the day on each act, the fold's order, the dates that
fire, and the stamp on what is learned are one fact read in five places. Any half of it either runs with two
different clocks, or fails silently as in 1.7.

| part | files |
|---|---|
| a day on `Act`, `Scene`, `Event`; `Claim.lap` becomes a day; `Date.due_at` gains a day | `state/carriers.py`, `state/world.py` (the gate's Event, `content_hash`), `write_matrix.yaml` |
| the loop over stretches; CALENDAR per stretch; MATTER, CENSUS and the tick once | `loop/driver.py`, `loop/calendar.py` |
| choosing within a stretch's days; several things a stretch; two counts; ids by day | `loop/deliberate.py`, `decision/budget.py`, `decision/choose.py` (`pack_scenes`), `decision/sheet.py` |
| day first in the fold | `loop/resolve.py` (`_canonical_order`), `loop/encounter.py` |
| the stamp and every join on it | `loop/witness.py`, `loop/matter.py` :385, `queries/person_q.py`, `queries/world_q.py`, `decision/options.py`, `boot/realm.py` |
| the shape tests and all pins | the tests in 1.8, `tests/_realm_goldens.py`, exporters |

What the core delivers: five stretches of eighteen days; an act has a day and a length; five and five; writing takes no
days (R1, R2, R11); a refused meeting costs its day and no count. **Travel, letters and marches stay instant until D**,
so the core alone is not the ruled season.

What it reuses: the free run for management orders in `pack_scenes` is the pattern for writing and orders;
`_deliberated_at` is already a stamp per person; `news_since` already takes a season and a finer position.

**Two questions the core's author must settle before writing** (these are choices about code, not about the game):

1. *How a stretch is folded.* (a) One fold with day first in the key: simplest, but every fight still falls after every
   other act, and the log is empty until the end. (b) Resolve, fight and log in day order, one group per day that has
   acts, with one choosing step for the whole stretch. **I recommend (b)** `[I]`: it is the only one where day 3's battle
   precedes day 15's letter, and it reuses the loop body as it is. It costs more folds and clamps a site once a day.
2. *What day an act gets.* The chooser packs days in its own order; the first free day is enough to begin with `[I]`.

**Control.** One stretch of ninety days and one act per person must still run; and the same seed gives the same hash
twice. **Falsifier.** An act on day 3 and one on day 15 of the same stretch, handed over in reverse, still fold day 3 first.
**Who:** not Sonnet. Opus or the session lead, with the pairing joins checked by an independent reader.

### 2.3 After the core

Two pieces that name the same file do not run at the same time, except in `queries/world_q.py` (below).

| piece | what | main files | blocked by | who |
|---|---|---|---|---|
| **D1. Journeys** | a journey is a stored state with an arrival day; nobody is present at either end while riding; the leg penalty goes; the traveller is placed by the calendar on arrival; carries over the season's end | `loop/effects_migration.py`, `loop/matter.py` (travel pass), `loop/calendar.py`, `queries/world_q.py` (road readers), `state/carriers.py` | C, B3 | needs one design answer: where a traveller *is* for every reader that asks (`contain` closed, or a road place). Then **Sonnet** |
| **D2. Letters and orders that travel** | what is written is delivered on its arrival day; asks and announcements differ; decrees and rules hold where word has arrived; carries over | `loop/witness.py`, `loop/calendar.py`, a store for what is under way | C, B3, and verb-design change 3 (text reaches its addressee) | the store is a small design; then **Sonnet** |
| **D3. The answer** | going to someone costs your day; he answers yes, no or another day; yes takes his day; no is remembered until something changes | `decision/options.py`, `decision/choose.py`, `loop/resolve.py`, `loop/deliberate.py` | C | **design first**: what makes a person say no |
| **D4. Several callers** | an office holder hears more callers a day by rank: settlement 2, territory 3, duchy 4, realm 5 `[P12]`. These are not `data/rosters.py` `seat_rank` (a duke is 6 there, the king 7), so they need their own table; the order is a draw rank weighs (1.9 item 1) | `loop/resolve.py`, `seam/wrappers/sigma.py`, `data/fixtures.py` | D3 | **Sonnet** once the weight in the draw is given: no value exists |
| **D5. Orders** | an order costs the giver nothing when it goes to someone under him; the receiver spends his own days and five | `data/rosters.yaml` and `.py`, `decision/options.py`, `state/carriers.py` (`Scene.cost`), `loop/effects_migration.py` (`_eff_comply`) | C, D2 | the "under you" test: **Sonnet**, from part 12's definition (`issuing_seat` :2598 and `seat_rank` exist). How much was already asked weighing in: **design** |
| **D6. Courts by day** | a court called now may sit this season; a sitting takes three days from those who attend; adjourning sets a day | `loop/effects_governance.py`, `loop/effects_information.py`, `queries/world_q.py` (:398-440, :839) | C, B4; D2, so that a summons travels | **Sonnet** |
| **D7. War by day** | muster, march by legs, field of three days, siege as long work, retreat and occupation read by day | `loop/encounter.py`, `loop/effects_combat.py`, `queries/world_q.py` (war readers), `data/requires.py` | C, D1, D8 | **design first**: an army met or recalled on the road |
| **D8. Long work** | building, watching, searching, besieging: days, holds you in place, may be visited, carries over | `loop/effects_founding.py`, `epistemic.py`, `loop/deliberate.py` | C | one state on the person: small design, then **Sonnet** |
| **D9. A day about a place** | no count, up to three small things, may be declined | `decision/choose.py`, `decision/options.py` | C, B2 | **Sonnet** `[P12]` |
| **D10. The plan and the player's calendar** | the stored plan, changeable until a thing begins; one calendar; reasons to stop | `harness/play_surface.py`, `loop/deliberate.py` | C; useful after D1 to D3 | **design first** for the plan; the calendar view is then **Sonnet** |
| **D11. Instruments and wording** | labels, `rounds`, port digests, R-03's measure | `harness/`, `requirements.yaml`, `tools/export_oracle_pins.py` | C | **Sonnet**, beside any D piece |
| **E. Stop only when needed** | stretches end where something needs somebody, instead of every eighteen days | `loop/driver.py`, `loop/calendar.py`, `loop/deliberate.py` | D1 to D3, D10, Jordan | not cut here: step two, not ruled |

**What can run side by side after the core.** D1, D3 and D11 can start at once on separate files. D2 waits for or
shares a session with D1 (both add arrivals to `calendar.py`). D6 follows D2. D3, D8, D9 and D10 all edit the chooser
or `deliberate.py`: one after another, though each can run beside D1. D7 is last of the world pieces.
`queries/world_q.py` is edited by D1, D6 and D7 in different functions; name an owner per function.

```
A -> C          B1 -> C          B2, B3 written beside, merged with C and D1          B4 -> D6
C -> D1 -> D2 -> D5, D6 (summons)          C -> D3 -> D4          C -> D8 -> D7 (also D1)
C -> D9, D11                               D1, D2, D3 -> D10 -> E
```

**Not ready for a Sonnet session without more design:** C, D3, D7, D10's plan, the weighing in D5, and the small store
questions in D1, D2 and D8.

**Known gaps no piece fills.** R15 (changing a rule of a place you run is free) has no verb to apply to. The chooser
does not weigh a journey's length against its worth, so days will be spent badly until it does; part 12 names this
too. Whether ninety days ever run short is untested.

---

## 3. Text for the ratified rows

For Jordan's approval. Nothing here is edited in place. Each keeps the old wording, as earlier amendments do.
`<date>` is the day it lands. R14 approves amending the rules; it does not approve these words.

### 3.1 `04` §C.1, the season (line 536)

**Rests on:** R14 (days), R9 (arrival in the same season), R23. **Not on a ruling:** choosing by stretch.

The block already differs from the code: it shows one pass, and the code runs `scene_budget` of them. Replace it with:

```
season(w):
  for s in stretches(season):                                   -- a stretch is a run of consecutive days; the data says how many
    cal  = Token(CALENDAR,t); calendar(w,cal,s); drop           -- barrier 1 · the dates whose day falls in s
    if s is the first:
      mat  = Token(MATTER,t); matter(w,mat); drop               -- barrier 2 · the accounts, ONCE a season
    cache = cache.build(w); frozen = w.frozen(cache)            -- THE WORLD FREEZES
    scenes = deliberate(frozen,s)                               -- a MAP. No token exists in this scope. Each act is given a day in s
    act  = Token(ACTS,    t); events = resolve(w,act,scenes); drop      -- barrier 3 · in day order
    act2 = Token(ACTS,    t); events += encounter(w,act2,events); drop  -- M4 (`ED-IN-0279` (a), 2026-09-28): folds RESOLVE's own
                                                                 deferrals (`Event.degree == Declared`); shares barrier 3, no new barrier
    cache = cache.build(w)
    intr = Token(INTERIOR,t); witness(w,intr,cache); drop       -- barrier 4 · what is seen, and what has arrived by the end of s
  mat2 = Token(MATTER,  t); census(w,mat2); drop
  t += 1                                                        -- the ONE place the season advances
```

and beneath the existing note on the frozen world:

> ⚠ AMENDED `<date>` (Jordan, R14: "I think it should be days-based with travel accounted for"; R9; R23): the season is
> run in stretches of days, and CALENDAR opens each one, so a thing set in motion this season may come due this season.
> MATTER, CENSUS and the advance of `t` stay once a season. Each barrier's guarantee holds within a stretch: the world
> is frozen from the end of CALENDAR (in the first stretch, of MATTER) to the start of RESOLVE. Read: one pass of
> CALENDAR, MATTER, DELIBERATE, RESOLVE, ENCOUNTER, WITNESS, CENSUS a season.

⚠ If the core takes choice (b) of 2.2, "in day order" on the two ACTS lines becomes one inner loop, `for d in the days of
s that hold acts`, around both. Settle that before this text lands.

### 3.2 `04` Part D row 17 (line 1043)

**Rests on:** R14, R9.

The row refuses a *quantity that advances with nobody acting* (`architecture/ARCHITECTURE_V2.md:96`). A day is a position
in the season, not such a quantity. The amendment says that and keeps the refusal:

```
| 17 | a fourth clock: a quantity that advances with no author. **A day is not one:** it says when in the season an act was done, a date falls or a thing arrives, and nothing grows, fades or decides because a day has passed | the MATTER token; loader invariant 5; the current day is held by the driver, and a carrier may store only the day something happened or is due. ⚠ AMENDED <date> (Jordan, R14, R9): read "a fourth clock", which was applied to any position within the season | MECHANICAL at load |
```

**Changes with it:** the test named in 1.8; and the lap paragraph of the `season` docstring in `loop/driver.py`.
§C.7 (line 845) and Part C's second rejection (line 941) use the term in the kept sense and need no edit.

### 3.3 `04` Part D row 51 (line 1081)

**Rests on:** Jordan's position, "I think proposing a refused scene shouldn't cost a slot" (part 2 §2). **This is not a
numbered ruling, and it overturns one of his (A-62), so it needs his explicit word.** That the day is still spent is
part 12's proposal `[P12]`, one of its "say if wrong" items.

```
| **51** | **an unpriced refusal** | a refused meeting costs the caller the days it took, the road and that day, and does not count against the five he may start; the one who refuses spends nothing; both remember it. An order costs its giver no days and no count, refused or obeyed (A-104, R12, R13). ⚠ AMENDED <date> (Jordan: "I think proposing a refused scene shouldn't cost a slot"; overturns A-62): read "the budget is a Query (#353 §26.3 holds, A-62): a refused Scene counts against it exactly as a made one, because the count is of the cost of Scenes chosen, not of acts made; a Scene carrying only management orders costs 0, refused or made (A-104). *Attempting and being turned away at the venue is a real expenditure of a season.*" <keep the two 2026-11-12 amendment notes here, unchanged> | STRUCTURAL by ordering. **Falsifier: after a refused meeting the caller's count is not what it was before he set out, or his days are; a refusal Event's `changes[]` stays empty** |
```

⚠ **One gap the text leaves open.** "Refused" here means the other person said no. An act the *rules* turn away (wrong
office, thing no longer there), or one lost on a roll, is also called a refusal in the code. Part 12 says a booked thing
whose party is dead, held or gone costs nothing, and is silent on the rest. My reading: a lost roll is a meeting held and
counts; an act the rules turn away costs its days and no count `[I]`.

### 3.4 `04` §A.3 row 15 (line 202)

**Rests on:** R3, "seat holders get extra answering slots". The number per day is how part 12 reads R3 in days, marked
there as inference.

```
| 15 | `budget` includes an `office_bonus` | **refused for what a person starts:** no office adds to the five meetings or the five written pieces. **Allowed for what comes to him:** the holder of an office hears more callers in a day than another person, by the rank of the office (values in the data). ⚠ AMENDED <date> (Jordan, R3: "seat holders get extra answering slots"): read "**refused.** A seat's capacity is its establishment — more named persons, each with their own budget" | Stage 3 §A.3 — *no seat carries a bonus*, now for starting only; R3 for answering |
```

**Changes with it:** the "No seat buys a scene" lines in `decision/budget.py` stay true of the five and need "to start" added.

### 3.5 `holonic_ARCHITECTURE.md` line 1210

**Rests on:** R9, R14; and R-03 (`requirements.yaml`: what occurs after one scene can affect the next), already met
in code, so the sentence is out of date before days are built.

```
- **Reaction inside a season takes as long as the news does.** A person may answer, later in the same season, anything that has reached him; he may not answer what has not. *"You anticipated, or you are late"* holds for whatever happens before word arrives. ⚠ AMENDED <date> (Jordan, R9, R14): read "**No reaction inside a season at person scale.** *"You anticipated, or you are late."*" ⚠ AMENDED 2026-11-12 (Jordan, A-96; A-97, node L1-A96): one named exception, the guard's `capture` formed in the same encounter as a failed attempt on a guarded target (`04` PART D row 52).
```

The guard's exception stays: his is the only act formed without a decision, whatever the calendar. In the first build a reply
comes no sooner than the next stretch; the sentence holds for both builds. The line after it ("But see §40.2 ... the
design has not reconciled the two") should go: with reaction allowed, the conflict it names is gone.

### 3.6 Sentences elsewhere that the five amendments would make untrue

Part 9 §5 does not name these. They should change in the same commit, or two ratified texts disagree.

| where | why |
|---|---|
| `architecture/meta/07_DYNAMICS.md` :193 | the same sentence as 3.5 |
| `04` §B.9 (:425-431) | the shapes of `Act`, `Scene`, `Event` and `Claim` gain a day |
| `04` §B.9, "`Scene` is what the budget counts" | the budget becomes two counts and days |
| `04` Part D row 36 (:1065), §F.26 (:1227); `holonic` :987 and :1179 | the fold's key gains the day in front of the stratum |
| `04` §A.2 (`loop/calendar`, `loop/driver`, `state/ids` rows) | CALENDAR runs per stretch; `t` stays the season |
| `holonic` §23 to §26 (the loop drawing, §24, §26.2, §26.3) | drawn as one pass; "~5 acts" becomes five and five |
| `04` Status line | records the amendment |

**Rows 45 and 21 stand** (part 9 §5): the season still advances once, and no rung gets a clock.

---

## 4. What part 12 could still change here

- **Its "say if wrong" items that reach here, three of seven:** a refused day is lost (3.3, D3); a meeting held on an
  order uses the receiver's own five (D5); winter roads are slower (B3).
- **Marked proposed or inferred in its text, not on that list:** callers a day by rank (3.4, D4); the day about a place
  (D9); what counts as a small thing, and `argue` as a meeting (B2); three days a leg for a rider, ten for an army (B3).
- **Its three open questions** (who wins the ending, sentenced prisoners, which treaties count) touch nothing here.
- **Its order:** if the season moves ahead of §B7 steps 2 to 4, only the shared `Act` change is affected.

## 5. Not verified

- Nothing was run. In particular B1's "no outcome changes" is a claim to test, not a result.
- Sites marked `[grep]`, most of `harness/`, and the internals of most of `person_q.py`'s 52 reads.
- `queries/cache.py`: only its head was read (indexes are dropped at each barrier, none keyed by season).
  `trace_log.py` was not opened.
- `workplans/valoria_workplan_v17_part5.md` appeared, uncommitted, while this was written. It was not checked against
  section 2; its head, when it exists, owns the file assignments.
