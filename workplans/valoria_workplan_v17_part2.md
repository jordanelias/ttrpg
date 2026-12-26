# Valoria workplan v17, part 2: the season in days, the spans, strife, eras and the ending

## Status: ADOPTED 2026-12-24 with the head, by the coordinating session (`ED-IN-0519`); not Jordan's rulings except where quoted.

Follows `workplans/valoria_workplan_v17.md` (the head), which owns the rules, the pass, the owners of shared functions and the
id blocks. Where this part and the head differ, the head wins, except that a card's write set wins over the head's §5 table.

**Sources.** `COORD/11_time.md` decides every row here; its handles (S*n*, X*n*, M.*x*) are used unchanged, and its "shows it wrong" cell is the test unless a card says more.
`COORD/07_days_season_map.md` ("MAP") lists the code sites. Neither is on `main` yet, so a card's rows from both go in the session's first message.
Jordan's words are cited by R number (`COORD/01_rulings.md`). A bare J number is the head's (§8); `11_time.md`'s own questions are written "11_time J1" to "11_time J5". **[I]** marks an instruction of mine about code that `11_time.md` leaves to the builder.

**Contents.** 1 tracks at a glance · 2 rules for this part · 3 running now · 4 what prompted an act, the architecture text, adjourning ·
5 spans, strife, eras, ending · 6 the season in days · 7 not built, and what Jordan's answers would change.

**Sizes.** S: one function. M: several functions or a data family. L: a day's work for one session.

---

## 1. Tracks at a glance

| track | items, in order | branch and target | first item can start | model |
|---|---|---|---|---|
| L8 | S1 | running, into `main` | running | Sonnet |
| B1 | M.B1 | running, into `main` | running | Sonnet |
| PROMPTED | S2 | into `main` | at once | Sonnet |
| ARCH | M.A | into `main`, **merge held (11_time J1, head J6)** | at once | Sonnet |
| ADJOURN | M.B4 | into `main`, done by the COURTS session | with COURTS | Sonnet |
| SPANS | S3c, S3d, S4, S5, S8 | into `main` | S3c at once; its merge after L8 | Sonnet |
| HARDSHIP | S3e, then the reading S6 | into `main` | write at once; merge after S3c | Sonnet |
| ACCORD | S7 | into `main`, done by the BONDS session | after BONDS' peace item and S3c | Sonnet |
| GRADES | S9 | into `main`, done by the PROMPTS session, last | after S2 and the quarrel-closing answers | Sonnet |
| DAYS-CORE | M.C, then holds the spine | `claude/days-spine` | after B1 merges | **Opus, one session** |
| DAYS-DATA | M.B2, M.B3, X21's test; then M.D11 | into `claude/days-spine` | at once | Sonnet |
| DAYS-ROADS | M.D1, M.D2, M.D6 | into `claude/days-spine` | after M.C | **Opus: design page, then build** |
| DAYS-ANSWER | M.D3, M.D4, M.D5, M.D9 | into `claude/days-spine` | after M.C | **Opus: design page, then build** (M.D4: Sonnet) |
| DAYS-WORK | M.D8, M.D7, M.D10 | into `claude/days-spine` | after M.C | **Opus: design page, then build** (M.D7: Opus, no page) |

**At 10:00 six new sessions can start:** PROMPTED, ARCH, SPANS, HARDSHIP, DAYS-DATA, and DAYS-CORE if B1 has merged. ADJOURN, ACCORD and GRADES are items
handed to sessions that part 3 already has. After M.C there are at most three sessions beside the holder (head §5): ROADS, ANSWER and WORK. DAYS-DATA ends before them, and
M.D11 goes to whichever of the three is free first.

**The spans and the days never wait on each other** (`11_time.md` §5). The spans read `emitted_at`, a season, and stay correct when an Event also carries a day.

---

## 2. Rules for this part

1. **What is held for Jordan.** The amended architecture wording (11_time J1, head J6) is not approved. Everything on `claude/days-spine` rests on it: build it, push it, do not merge the spine into
   `main`. ARCH is held the same way. **Nothing else in this part needs it**: L8, B1, PROMPTED, ADJOURN, SPANS, HARDSHIP, ACCORD and GRADES merge on the head's ordinary checks.
2. **Pull requests on the spine.** Adoption does not create `claude/days-spine`: the DAYS-CORE session creates it from `main` when it starts. M.B2, M.B3 and every M.D item open into `claude/days-spine`, with the head's PASS block and one close each. The holder merges them on the head's checks 2 to 8. `base:` is the spine's sha.
   The coordinator's checks run once, on the spine.
3. **Stored results.** On the spine they are expected to read red from M.C on. Nobody re-records them there; PINS does it once, when group 4 closes. S3c, S3d, S3e, S4, S7, S8 and S9 may move them on `main`: name the mover in `hash:`.
4. **Sharing the head's owned functions.** These cards edit functions or keys that another track owns. The card is the permission for the part named, and nothing more.

   | function or key | owner in the head | the item here |
   |---|---|---|
   | `loop/matter.py::matter`, one call line | EVENTS | S3e |
   | `loop/effects_information.py::_eff_determine` | COURTS | M.B4 (done by COURTS) |
   | `queries/world_q.py::_covenant_strength`, `instruments.yaml` | BONDS; EVENTS | S7 (done by BONDS) |
   | `rosters.yaml: occasion_answers` | PROMPTS | S9 (done by PROMPTS) |
   | `decision/choose.py::aim_term` | CHOOSE | S9 |
   | `queries/world_q.py`: `_war_*`, `_occupation_*` | WAR | S3c (SPANS/1); `_occupation_opens` again in S7 (ACCORD) |
   | `data/requires.py`, `loop/effects_combat.py`, the war functions of `world_q.py`, on the spine only | REFUSE, WAR | M.D7 |
   | `loop/deliberate.py`, `decision/choose.py`, `loop/resolve.py`, `loop/witness.py`, on the spine only | CHOOSE, REFUSE, NOTICE | M.C and the M.D items. Those tracks go on editing `main`; the holder takes their changes when it merges `main` in |

5. **Hole ids** (head §5): SPANS H-2281..2300 · PROMPTED H-2301..2308 · HARDSHIP H-2309..2320 · DAYS-CORE H-2321..2335 · DAYS-DATA H-2336..2340 · DAYS-ROADS H-2341..2347 ·
   DAYS-ANSWER H-2348..2354 · DAYS-WORK H-2355..2360. ADJOURN, ACCORD and GRADES use the block of the track that builds them.
6. **Suites** on a card are short: `fa in` means `python tools/tests_for_diff.py --suite fa_season,in_season --run`. `mb` adds `mass_battle`, `sc` adds `social_contest`.
   Every write set also includes the track's hole rows, the item's test file, and the generated files the edit changes.
7. **Tests.** Build the smallest world that shows the thing (`tests/_gov_fixtures.py`, `_utter_helpers.py`, or `build_realm(0)`). No card here needs more than one season to pass its test, except where it counts two quiet seasons;
   there, set the ticks by hand on planted Events and do not play them out.
8. **Design first.** Eight M.D cards say *Opus: write one page of design first*. The page goes at the top of the pull request's body, opened as a draft: one answer for each silent point on the card, with the source or `[ASSUMPTION; Jordan to correct]`. Prefer the answer that adds no
   new number, store or rule. Where two answers would give materially different games, `STOPPED` with that one question. Then build. The lists are what the sources leave silent as I read them; add any the code shows.

---

## 3. Running now

### L8 · S1, the span report

Running on `claude/l8-span-report`. Write set, from its first commit: new `harness/spans.py`; `harness/chronicle.py` (the era lookup in `tell` moves into `era_finder`); new `tests/test_span_report.py`.
It writes nothing in play and marks strife "from today's strands" and eras "as cut today". **Standing:** R24, R4. **Wrong if** the same seed gives a different `World.content_hash()` with the report run.
**Then:** SPANS S3c may merge. S3c and S5 later change what this report reads, and own `harness/spans.py` for that.

### B1 · M.B1, two readings of one number

Running on `claude/b1-split-scene-budget`; first push read at 06:05. The number of passes in a season gets its own setting, `season_laps`, read in `loop/driver.py::season`; `scene_budget` stays a person's allowance; both are five.
**Write set.** `data/fixtures.py`; `loop/driver.py` (`season`, and the refusal in `__init__`, about :191); the comment in `loop/deliberate.py`; `harness/probes.py`; the tests MAP §1.8 names; `H-10` and `H-124`; the `sim_params.json` export.
**Wrong if** any hash moves. **Then:** DAYS-CORE starts. Needs no architecture text: it changes no rule.

---

## 4. Three independent items

### PROMPTED · S2, each act records what prompted it

**Why.** R24's stories follow what led to what, and today the record loses it: with the cause link required, the people with a thread fall from 37 and 33 to 0 and 1 (`H-1596`).

**Build.** One field on `Act`, `prompt`: the id of the Event that prompted it, or `None`. `loop/resolve.py::_act_events`, which builds each Event's `causes`, sets it: the `formed_by` id where there is one, else the first id
`_occasion_ids` returns, else `None`. A new reader `prompt_of(w, act)` beside `actor_of` is the only way anything reads it.
Repair the answer where it is wrong [I]: today `_occasion_ids` returns nothing for an act on a stamped occasion whose class has no row in `standing_occasion_opened_by`, and falls to the question's own Event otherwise. Look the act's subject (or the `slot` its
`occasion_answers` row names) up in `Question.occasions` first, then find the Event that opened that thing. A standing want with no Event behind it stays `None`.

**May write.** `state/carriers.py::Act` (the field, outside equality as `after` is); `loop/resolve.py`: `_occasion_ids`, `_act_events`; `state/attribution.py::prompt_of` (new); `rosters.yaml: standing_occasion_opened_by` (missing rows only); one test file, suite `in`.

**Sources.** `11_time.md` S2; `loop/resolve.py::_occasion_ids` and `queries/world_q.py::occasioned_by` docstrings.

**Waits on.** Nothing. Trace one such person yourself and quote the three steps.

**Wrong if.** In one season, a `comply` does not name the order's Event as its prompt; or an act from a standing want names any; or a prompt names an Event later in the log than the act's own. Also quote `python -m engine.season.harness.arc --seed s --seasons 4 --threads` at seeds 0 and 1, before and after:
unchanged at 0 and 1 means the fault is in `arc.py`, which is SPANS'; say so and stop.

**Suites** `in ch`. **Hash** expected EQUAL (acts are not hashed); if `causes` changes move it, name that. **Size** M. **Also for M.C:** DAYS-CORE adds fields to the same carrier, so this merges first if both are ready.

### ARCH · M.A, the amended text (merge held)

**Build.** Text only. Put MAP §3.1 to §3.6 into the ratified files as it stands there, each amendment dated 2026-12-24 with Jordan's words, the old wording kept. In MAP §3.6's sections change only the words it names. Two choices MAP leaves open are settled by `11_time.md`:

- §C.1 is written with an inner loop, `for d in the days of s that hold acts:`, around resolve, encounter and the append to the log, since M.C folds day by day (MAP §3.1's note);
- row 51 keeps MAP §3.3's reading of the gap: an act the rules turn away costs its days and no count; a lost roll is a meeting held and counts (X2).

**May write.** `architecture/meta/04_CODE_ARCHITECTURE.md` (§A.2, §A.3 row 15, §B.9, §C.1, Part D rows 17, 36, 51, §F.26, the Status line); `architecture/holonic_ARCHITECTURE.md` (the line at :1210; :1211, "But see §40.2", deleted; MAP §3.6's sections);
`architecture/meta/07_DYNAMICS.md` (:193). Row 36 gains the day in front of the stratum and nothing else: its rank-weighted draw stays as worded and unbuilt (X10).

**Do not touch** AX-5: that is part 4's, on another ruling.

**Waits on.** Nothing to write. **Merge held** for Jordan's yes to the words (11_time J1, head J6). The pull request body lists the five rows, old and new, so he can answer from it alone. Say plainly that row 51 reverses his A-62.

**Wrong if** any amended row carries no ruling, or two amended rows say different things about one act. No test: text. `python tools/validate_ed_citations.py --path <file>` must show no new failure. **Size** S.

### ADJOURN · M.B4, adjourning keeps the matter open (a COURTS item)

**Build.** When a sitting's last move is the bench's `adjourn` (`world_q.adjourned_by`), `_eff_determine` opens no disposal edge, leaves the matter on the docket and writes the adjourned stage as it does now. It mints a `Date` for next season at the same venue and holder and points the matter's own docket item
at it, so no second slot forms. A sitting whose band is Failure keeps today's path (`_failed`).

- The adjourned sitting emits `matter.undetermined`, earned by the case file's stage. The verb row lists that kind at Failure only, so add it to the other three bands [ASSUMPTION; Jordan to correct]. `emits_at` is unpacked by position in this function: append it last.
- The venue and holder are those of the `Date` the item already names (the case's `convene`). An item with no Date is `STOPPED`.

Delete the docstring's sentence that the disposal is not held back.

**May write.** `loop/effects_information.py::_eff_determine`; `verb_table.yaml`: `determine`'s `emits`; `write_matrix.yaml`'s Date or DocketItem rows if the gate refuses the write; one test beside `tests/test_sc_hearing_sitting.py`.

**Waits on.** The COURTS session, which owns this function: take it with COURTS' own `_eff_determine` changes, as its own commit. No architecture text.

**Wrong if** a hand-built sitting that adjourns leaves the matter off next season's docket, or without a date. No computed sitting adjourns today, so `played:` will read 0: write that and do not chase it. **Suite** `sc`. **Hash** EQUAL. **Size** S.
**Later:** M.D6 turns the new date into a day.

---

## 5. Spans, strife, eras and the ending

SPANS is one session taking five items in turn, because four of them edit the same reading. HARDSHIP runs beside it on other functions. **Ways for a trouble to end (S3a) are part 3's** (WAR, BONDS, COURTS, ORDERS): until they are in,
S4 and S8 are correct and rarely turn in play. Their `played:` line then names the unmerged item, as head §3.2 check 6 allows.

### SPANS/1 · S3c, one reading of the troubles that stand

**Build.** A new query `troubles(w)` beside `ERA_CONDITION_READERS`, returning one row per matter in log order: kind, place, sides, the opening Event and its season, the closing Event and its season or `None`, and `major`. It is worked out at each call and stored nowhere.

- It reads the four existing rows of the table and no new ones. The rows' open and close functions must say *which* matter they open or close, not only that one did.
- A war's sides are its Proposition's two factions, `subject` and `value`.
- One matter is one opening. A war is its declared Proposition: a second commit to it is the same war, a new declaration after the first ended is another.
- **Major:** `civil_war`, `foreign_war`, `occupation`, `contested`, `dearth` and `schism` where they have a reader; or any war, occupation or disputed office between holders of realm or duchy offices, ranked as they stood when it opened. `troubled` by itself is not major.
- Its first reader is `strife_in_force`: a court reads the conditions standing **now**, not every one that stood at some time in the era.

**May write.** `queries/world_q.py`: `ERA_CONDITION_READERS` and its `_contested_*`, `_war_*`, `_occupation_*` functions, `_reader_turns`, `strife_in_force`, and the new query; `harness/spans.py`, so its strife section reads `troubles` and drops its "from today's strands" mark for these kinds; one test, suite `fa`.
**Not** `at_war` (WAR).

**Sources.** `11_time.md` S3c, §1 items 4 and 6; time model part 12 §B4 "Major" (quoted above).

**Waits on.** Nothing for `world_q.py`, which goes first; the `harness/spans.py` part follows L8's merge.

**Wrong if.** Two wars between the same two sides, one season apart, read as one matter or carry one length; or a war closed two seasons ago still gives a court the war row; or a second commit to a standing war adds a matter.
**Suites** `fa sc in`. **Hash** may move, through courts only. **Size** M.

### SPANS/2 · S3d, when a trouble is over

**Build.** `open_referents` stops counting any restraint on any party for any cause. A trouble between people is over when its closing act has landed and no `detain` or `ban` *that its own acts made* is still in force. It is also over when one side has nobody left: every
person on it is dead and no heir, successor or faction carries it. A hardship is over when its shortage ends (S3e). Silence never closes one.

- Only the restraint test changes. `at_war` and `docketed` still hold a trouble open as they do now, and a side with nobody left ends it without a terminal move `[ASSUMPTION; Jordan to correct]`.
- *Its own acts* [I]: the act that opened the restraint is a move of a strand that also holds one of the trouble's Events, or was done on a field fought between its two sides while it stood.
- A prisoner sentenced by a court for such an act is still held (11_time J3's default). Exchanged, released and pardoned are not.

**May write.** `queries/world_q.py`: `open_referents`, `open_referents_known`, `_concluded`, `concluded`, and the closing half of SPANS/1's query; tests in `tests/test_strife_flows.py`, whose two open-referent tests state the old rule and are rewritten, not loosened.

**Waits on.** SPANS/1.

**Wrong if.** A war whose commits have ended, with one captive of it still held, reads closed; or the same war reads open once he is released; or a captive taken in an unrelated matter holds it open; or a quarrel whose other side is wholly dead reads open.
**Suites** `fa in`. **Hash** may move. **Size** M.

### HARDSHIP/1 · S3e, hardship has a start and an end

**Build.** Each crossing is written once as an Event, by a new function beside `_standing_crossings` in the same shape (it records and decides nothing), called once from `matter` after the larder's accounts.

- *Hunger*, for a settlement: opens when `world_q.hunger` reads `starving`; closes only when it reads `fed`. The bands between change nothing. No new number.
- *Dearth*, for the realm: opens when at least half of its peopled settlements have hunger standing; closes when fewer than a quarter do. `[ASSUMPTION; Jordan to correct]`: two settings in `data/fixtures.py`, with a hole row.
- Two rows in `ERA_CONDITION_READERS`, `hunger` and `dearth`, and their kinds in `_ERA_EMITS`. `hunger` is added to `rosters.yaml: era_conditions`; it is never major, dearth is. `telling.yaml` needs one neutral row for it: `harness/chronicle.py::load_telling` refuses a
  condition with no name. `_eras` ignores `hunger` until SPANS/3. **This item owns the `dearth` row**; part 4's DTH-1 is a separate reader of one place and registers nothing here.
- The Event kinds go in `rosters.yaml: logged_kinds`, whose keys `data/rosters.py::check_logged_kinds` holds to a closed set: extend both.

**May write.** `loop/matter.py`: one new function and one call line in `matter`; `rosters.yaml`: `era_conditions`, `logged_kinds`; `data/rosters.py::check_logged_kinds`; `telling.yaml`, one row; `data/fixtures.py`: two keys; `queries/world_q.py`: the two new rows and their kinds; one test, suite `se`; and `tests/test_strife_flows.py::test_a_condition_whose_event_kind_no_row_emits_reads_na`, whose set of unread conditions becomes `{schism}`.

**Waits on.** Nothing to write the crossing; merge after SPANS/1, whose row shape it fills. Tell EVENTS the call line's place, since that track edits `matter` too.

**Wrong if.** Stores hovering at the line for three seasons write more than one crossing; or a settlement fed for a season still reads hungry; or the crossing kills, moves or prompts anyone.
**Suites** `se wr fa`. **Hash** moves: new Events. **Size** M.

### HARDSHIP/2 · S6, how often each line would be crossed (a reading)

No file changes. Seeds 0, 1, 2, four seasons: how often each hardship line and each major trouble opens and closes in a season, from `troubles(w)`. Reported in one message.
**Take it before SPANS/3 merges.** The time model measured 23 of 38 settlements starving by season three at seed 0: if dearth stands in every season of every seed, the realm can never be at peace nor the game end, and the coordinator must hear it first.
Do not change the line to make the number better. **Waits on** HARDSHIP/1. **Size** S.

### SPANS/3 · S4, the one era rule

**Build.** The realm is at peace or it is not.

| | rule |
|---|---|
| at the start | peace if no major trouble stands, else not |
| to peace | when no major trouble has stood for two seasons; dated to the last resolution |
| from peace | when one major trouble has stood for two seasons; dated to its opening |
| a new ruler, a change of rule, a ruler's conversion | cuts nothing (R18) |
| name of a stretch not at peace | `war` if a war stood in it, otherwise `change` |
| name of a stretch at peace | `peace`; `change` if the realm's highest office changed hands three times in it. The name decides nothing |

Two settings, not one: seasons a major trouble must last to end a peace (2; R29 for a war, any other trouble is our call), and quiet seasons (2, `[ASSUMPTION; Jordan to correct]`).
Counted so: a trouble has *stood* `last - opened + 1` seasons, `last` being its closing season or, if it stands, this one; the realm has been *quiet* `tick - last resolution` seasons. Both need 2 or more.
 `Era` keeps its fields, so the readers that take `era.conditions` go on working, and gains its name.

**May write.** `queries/world_q.py`: `_eras`, `_era`, `_turns`, `_troubled_turns` (deleted if nothing reads it), `Era`, `open_era`; `rosters.yaml: era_conditions` note; `telling.yaml: era_names`, with rows for the three names; `data/fixtures.py`: two keys;
`harness/chronicle.py`: `era_finder`, `load_telling`, `era_name` (the names are keyed by standing, condition and regard; the three new names are chosen before that key and the loader checks they exist); `harness/spans.py`, to drop "as cut today"; the era tests in `tests/test_strife_flows.py`.

**Waits on.** SPANS/2 and HARDSHIP/1; HARDSHIP/2's report read.

**Wrong if** (planted Events at set seasons). A war of one season inside a peace cuts an era, or one of two does not cut at its outbreak; a change of ruler alone cuts one (it does today); peace is dated to the day it is recognised and not to the last resolution.
**Suites** `fa in sc`. **Hash** moves if a court or a prompt reads the era; say which. **Size** L.

### SPANS/4 · S5, regimes

**Build.** A regime is cut where the form of rule changes or another faction takes the realm's highest office, and nowhere else (R5, R26). "Another faction" is `faction_holding` of the newly seated holder differing from that of the last one. The rule turns `_turns` used to give the eras become this reading. An empty seat does not end a regime.
**May write.** `queries/world_q.py`: `_rule_replay` and one query `regimes(w)` beside it; `harness/spans.py`'s regime section, which then reads it. **Waits on.** SPANS/3 (same function).
**Wrong if** a successor of the same faction and form cuts a regime, or a different faction taking the office does not. **Suites** `fa in`. **Hash** EQUAL. **Size** S.

### ACCORD · S7, a treaty that counts as control (a BONDS item)

**Build.** A covenant in which one faction accepts another as holder of the realm's highest office and keeps its own lands binds its territories to that faction. One new instrument form with that one term, on the covenant machinery that exists, and one query
`bound_to(w, faction)` listing the territories so bound. While it stands, an army of the accepted faction on that ground is there by leave: `_occupation_opens` reads no occupation. No other covenant counts (11_time J2's default).

**May write.** `instruments.yaml` (one row; tell EVENTS); `queries/world_q.py`: `bound_to` (new), and in `_occupation_opens` the one test for leave. No new verb: `covenant` makes it, `release` ends it.

**Waits on.** SPANS/1; BONDS' item for peace by covenant or letter. Which territories the *accepting* side holds is `governing_hold`'s answer, not a stored list.

**Wrong if** such a covenant is made and the territories do not read as bound, or is released and they still do; or an alliance of another form binds any. **Suites** `fa`. **Hash** EQUAL unless one is made in play. **Size** M.

### SPANS/5 · S8, the ending

**Build.** The game ends when one faction holds or binds every settled territory, no major trouble stands, and two seasons have passed since the later of the last major resolution and the last change of control. Counted, never rolled (R21, R28).

- Delete `ending_draw`, `ending_draw_pool_step`, `ending_draw_ob`, `_ending_draw_rows`, `_ending_degree` and the branches that read them.
- The quiet count is SPANS/3's setting. The last change of control is the latest opening Event among the holds and covenants the condition stands on.
- Keep the gate that an act opened at least one edge the condition stands on: the realm as built still reaches nothing.
- `endings_near` returns `(ending, places held or bound, troubles standing)` for each row, by name and place. Never one figure. `driver.py` keeps calling both functions, so it is not edited.
- `theocracy` (a report, `victory: false`) stays, read by the same quiet rule `[ASSUMPTION; Jordan to correct]`. The `site_band` form stays as it is; no shipped row uses it.
- `harness/scenarios.py::realm_ending` no longer asks `has_continuation`: a reached `victory` row ends the run for every seat (R28). It returns `realm_ended`, and nothing says "won" or "lost", until 11_time J5 is answered.
  `theocracy`, being no victory row, no longer stops a run by itself.

**May write.** `queries/world_q.py`: `endings_reached`, `endings_near`, `_ending_verdict`, `_eligible_endings`, `_reached` and the deletions; `rosters.yaml: endings`; `data/fixtures.py`: the three keys; `harness/scenarios.py::realm_ending`; `harness/play_surface.py`, where it prints an ending; and, rewritten to the new rule and
not loosened: `tests/test_in27_endings.py`; `tests/test_play_surface.py` at :347, :362, :447 and :474; `tests/test_scenarios_runner.py` at :89; `tests/test_in30_faction_props.py` at :76, which uses `_control` from the first. List `H-524` under `for others:`. Do not edit canon (`GD-1`, 11_time J4).

**Waits on.** SPANS/3. ACCORD for the "binds" half: before it, only holding counts, and the card is still complete.

**Wrong if.** Control and quiet for one season ends it, or for two does not, on any seed; taking the last town does not restart the count; one major trouble standing lets it end; a seat with a living continuation plays on; two draw seeds give different answers for one world.
**Suites** `in ch`. **Hash** EQUAL (a report, not a write). **Size** M.

### GRADES · S9, smaller spans hold harder (a PROMPTS item, last)

**Build.** The loader refuses the file unless the grades keep this order: the times < what my office or the law asks < a trouble I am party to < my own aim < something just done to me (R25). Each `occasion_answers` row names which of the five it is, under one key, `span: times | office | party | aim | personal`; the office and aim weights are the
existing ones, `duty_weight` and `aim_gain`. `aggrieved` (2.0, under `field` at 6) must rise above it: 7 `[ASSUMPTION; Jordan to correct]`. Change no grade the order does not force. `steps: 0` on `faction_seat` narrows and is outside the order.
The rows are ordered among themselves and `duty_weight` below `aim_gain`; the weight check is skipped when either is 0 (the controls). Steps and weights are different scales: do not compare them, and say so in the pull request.

**May write.** `rosters.yaml: occasion_answers` (one key per row, and the grades the order forces); its loader in `data/rosters.py`; the check beside `aim_gain` in `decision/choose.py::aim_term`, agreed with CHOOSE.
A person's own want scores 0.0 there today, by its docstring; giving it a weight is not decided, so do not.

**Waits on.** PROMPTED; the answers that close a quarrel (part 3); every other PROMPTS row. The head's rule stands: nobody tunes worth before DAYS merges or is dropped at 22:00. If neither has happened by 23:00, this joins the queue.

**Wrong if** the loader accepts two grades swapped; or, in one season, a person with a fresh personal slight and an office duty open acts on the duty first in 2 of 3 seeds. **Suites** `ch in`. **Hash** moves. **Size** M.

---

## 6. The season in days

**The whole of this section is built on `claude/days-spine` and its merge into `main` is held** for Jordan's yes to ARCH's text (J6), and for the 22:00 test (head §9).

### DAYS-DATA/1 · M.B2, how each verb reaches

**Build.** Three facts for each of the 75 verbs, under the keys `how`, `days` and `small`, in one new top-level block `reach:` of `verb_table.yaml`, keyed by verb, so that tracks editing verb rows on `main` do not collide with it [I]: how it reaches, its days, and whether it is a small thing. The loader puts them on `VerbRow` and refuses a verb
with no row, an unknown value, or a row for no verb.

| reaches | verbs |
|---|---|
| `person` | covenant, challenge, tend, interview, interrogate, tie, knot, train |
| `either` | argue, commit, confer, exchange, lie, give, surrender, oblige, release, retain, conspire, tell, utter |
| `writing` | convene, dispatch, establish, declare, issue, warrant, requisition, marshal, open_case, pardon, petition, revoke, succeed, recruit, form_unit, assign_troops, disband_unit, discharge_troops, order_unit, transfer |
| `force` | arrest, fight, capture, accept, march, raze, riot, seize, seize_place |
| `journey` | carry, migrate, move |
| `sitting` | determine, speak |
| `place` | destroy_record, found, build, restore, craft, sabotage, examine, research, surveil, thread_read, work |
| `alone` | comply, conceal, create_record, evade / defy, forge, forgive, construe, survey, reconstruct |

- **Small things:** tell, lie, interview, train, challenge. Every other `person` or `either` verb done in person is a meeting, `argue` included.
- **Days:** `writing` and the written use of `either`: 0. A meeting, a fight, a small thing, and `alone`: 1. `covenant`, a sitting, and `march`'s field: 3. Every other `force` verb (arrest, capture, accept, raze, riot, seize, seize_place): 1. A journey: its road (M.B3), so the row reads `road`.
  At a place: found and build 30, restore and craft 20, surveil and research 10, the rest 1. The at-a-place values are `[ASSUMPTION; Jordan to correct]`, inside the ruled model's ten to thirty.
- `comply` takes the days of what was ordered; its row says `ordered`.
- `either` is in person when both stand in the same settlement and in writing otherwise `[ASSUMPTION; Jordan to correct]`.

**May write.** `verb_table.yaml: reach`; `data/verbs.py`: `VerbRow` (three fields) and its loader; one loader test, suite `in`. **Waits on.** Nothing. **Merges into the spine with M.C**, its first reader.
**Wrong if** a row removed, or a value misspelt, still loads. **Size** S.

### DAYS-DATA/2 · M.B3 and X21, days on a road; who is under you

**Build, two small readers.**

1. `days_between(a, b, kind, geo, ...)` beside `leg_points_of` in `data/geography.py`: legs times 7 for a traveller, 3 for a rider or letter, 10 for an army, in settings. `a` and `b` are settlement geography ids, as `route_over` takes them; a caller finds them by
   `ancestry`. The same place is 0 and a blocked road `None`. Winter changes nothing and no winter setting is added.
2. `under(w, giver, via, addressee)` in `queries/world_q.py` beside `commands`: true when the addressee holds an office beneath the giver's in the chain, or is sworn or retained to them, or is a unit they command. Compose it from `commands`, `faction_q.subordinates` and the
   existing `retain` and unit readers. It drops `commands`' third class (an unseated person in the seat's land), who is not on the ruled model's list. It deletes nothing: **M.C alone deletes
   `management_orders`**, because three functions it rewrites read it.

**May write.** The functions and keys named; `data/fixtures.py`: three keys; `tests/test_route_leg.py`; one test for `under`.
**Waits on.** Nothing to write. The first reader is M.D1's and the second M.C's, so 2 lands with M.C and 1 with M.D1.
**Wrong if** a two-leg road does not read 14, 6 and 20; or one verb sent to a subordinate and to a peer reads the same. **Suites** `wr ch`. **Size** S.

### DAYS-CORE · M.C, the core (Opus, one session; not Sonnet, and not divisible)

**Build.** Five stretches of eighteen days. MAP §2.2's file table is the list of parts; MAP §1.1 to §1.3 and §1.7 the sites. Settled, so do not reopen:

| question | answer |
|---|---|
| how a stretch is folded | everyone chooses once for the stretch; then, for each day in it that holds acts, in order: resolve, fight, append to the log. Then witness once for the stretch (`11_time.md` M.C; MAP's choice (b)) |
| what day an act gets | the person's first free day, in the order they chose [I] |
| an act that runs past the stretch | it takes the first days of the next. One that would run past the season's end is not begun until M.D8 lets it carry over [I] |
| dates | `due_at` is a season and a day; a date fires in the stretch that holds its day. Lapse and re-slotting stay once a season, in the first stretch |
| MATTER, CENSUS, the endings read, the tick | once a season, as now |
| the first count | five meetings or fights you **started**. Up to three things done in one meeting spend one. Being drawn in spends none (X1, X11). One held on an order spends one of the holder's (X7) |
| the second count | five written pieces, announcements included. An order (`under`) and the first reply to something sent to you do not count (X5, X21) |
| days | writing 0; everything else its row in `reach:` |
| a refusal | no count; the day is spent. Turned away by the rules: days and no count. A lost roll: a meeting held (X2) |
| a wound | reduces each five as it reduces scenes now. The loss per road leg goes with M.D1 |
| fresh noise each stretch | no: today's keying stands |
| the challenge window, and other terms in seasons | stay in seasons (X24) |
| `boot/realm.py` keeping an index in `Claim.lap` | move both to negative values, reserved for the building of the world and never a day [I] |

`Claim.lap` keeps its name and holds the day. Every claim one Event gives one person carries one day.

**May write.** On the spine: the files of MAP §2.2's table. It alone holds `loop/driver.py`, `loop/deliberate.py` and `loop/calendar.py` throughout; an M.D card that names one of them edits the function it names, in its turn. `data/fixtures.py`: the day settings, each one value, `[ASSUMPTION; Jordan to correct]` where TM 12 marks
them so. `scenes_per_lap` and `extended_scene_cost` are deleted if nothing reads them. `management_orders` is deleted whole, here and by nobody else: the roster, `data/rosters.py::MANAGEMENT_ORDERS`, its line in
`data/verbs.py`, and its reads in `loop/deliberate.py` (:170), `decision/choose.py::pack_scenes` (:1362) and `state/carriers.py::Scene.cost` (:750); `tests/test_management_orders.py` is rewritten to X21's rule. The shape tests of MAP §1.8 are rewritten to the amended rows 17 and 51; the others keep `season(choose, None, contest_max_depth=...)`.

**Waits on.** B1 to merge. PROMPTED, if it is ready, first (same carrier). M.B2 and `under` merge into the spine with it. Writing begins without ARCH; merging does not.

**Steps, each pushed.** (1) the day on `Act`, `Scene`, `Event`, `Date`, and the stamp, with one stretch of ninety days: same acts as one lap. (2) Five stretches and dates. (3) Day-ordered folding. (4) The two fives and the days. (5) The pairing joins: `person_q._seen_index`,
`deed_doer`, `deed_counterparty`, `holders_named`, and `matter.py::_standing_crossings`, each opened and listed in a commit body as kept or changed.

**Then one independent reader** (Opus, read-only, `valoria-critic`) checks step 5's list and nothing else. This is part of the item, not a second review.

**Wrong if.** Acts on day 3 and day 15 of one stretch, handed over in reverse, do not fold day 3 first; a battle on day 3 is missing from the log a letter of day 15 reads; one stretch of ninety days with one act a person does not run; two claims from one Event to one person carry different days; the same seed twice gives two hashes; a
person starts a sixth meeting, or an order to a subordinate moves the written count.
**Suites** `in ch fi sc`. **Size** L.

**Then it holds the spine.** Takes `main` in every few hours; merges the items below; runs two seasons at seeds 0, 1, 2 at 21:00 and reports before 22:00: whether they finish, the machine time, which items are in, and `aperture`'s counts beside `main`'s.

**What the spine needs to be worth merging** [I, for the coordinator to confirm]: M.C, M.D1, M.D2, M.D3 and M.D8, so that no half-calendar reaches `main`. M.D4, M.D5, M.D6, M.D9, M.D10 and M.D11 may follow as ordinary items into `main`. Without M.D7 an army still crosses the realm in a day while a letter
takes weeks: if it is not in, the merge message says so.

### DAYS-ROADS/1 · M.D1, journeys

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: what each reader that asks where a person is gets while they ride (presence, purview, eating, custody, guards); whether prisoners and companions ride with them; where someone turned back ends up; what happens if they die on the road or the place is razed before they arrive; how the one hazard draw scales with length.

**Build.** A journey is a state on the person: from, to, day of departure, day of arrival, replacing `travel_leg`. While it runs they are in no place, seen by nobody and met by nobody; `calendar` places them on the arrival day, in this season or the next.

- A bad throw lengthens the journey and does not send them home. Only an obstacle stops it: turned back, they lose the days ridden. One that cannot start costs nothing (X19).
- `road_hazard` is drawn once for the journey, not once a season. `budget_leg_penalty` and `route_pricing` are deleted; the chooser always prices distance in days, through `days_between`.
- `migrate`, `comply`'s order journeys and an envoy use the same body. `march` does not: M.D7.

**May write.** `loop/effects_migration.py` (all but `_eff_comply`'s answer half); `loop/matter.py`'s travel pass (deleted from there); `loop/calendar.py::calendar`, the arrivals; `state/carriers.py` and `state/world.py` for the state and its hash; `queries/world_q.py`: `_last_journey`, `road_input`, `place_of`;
`decision/budget.py::budget`, the leg term; `decision/choose.py::pack_scenes`, the leg price; the two settings; `tests/test_travel.py`, `test_route_leg.py`, `test_migrate_capacity.py`.

**Waits on.** M.C and `days_between`.
**Wrong if** a two-leg ride begun on day 80 does not arrive on day 4 of the next season; or the rider is found in either town on day 85; or a road blocked on day 4 of 7 costs other than four days.
**Suites** `wr se ch`. **Size** L.

### DAYS-ROADS/2 · M.D2, letters and orders that travel

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: a letter to someone on a road, dead or held; a blocked road, where the days read `None`; when each witness of a proclaimed decree learns of it, by person or by place; whether word may arrive first by another route; a letter written while riding.

**Build.** What is written reaches its addressee on its arrival day, at a rider's pace, this season or next.

- What is under way is one collection on the world [I]: the Event, the addressee and the arrival day, counted from the writer's place to the addressee's place on the day of writing. It is hashed. `witness` delivers what is due by the stretch's end, wherever the addressee then is, and stamps the arrival day.
- A letter that asks binds nobody until answered; one that announces takes effect on arrival. An offer stands until its withdrawal arrives. A decree binds where word of it has arrived.
- Who may read what is unchanged: L5's and NOTICE's delivery rules decide *whether*, this decides *when*.

**May write.** `loop/witness.py::witness`, the addressee branch; `state/world.py`, the collection; `loop/calendar.py::calendar`, if delivery is due before choosing; `queries/world_q.py::writs_addressed`, so that an order not yet arrived is not offered an answer.

**Waits on.** M.D1; L5 merged and taken into the spine.
**Wrong if** an order written on day 10 over two legs is known to its addressee on day 15, or unknown on day 16; or a letter written on day 88 is lost at the season's end; or its writer does not know their own letter at once.
**Suites** `fa fi`. **Size** M.

### DAYS-ROADS/3 · M.D6, courts by day

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: which day the caller picks beyond the earliest lawful one; what an absent party or judge does to the sitting; how three days are taken from people already busy; how `slot_for` and the once-a-season re-slotting treat days.

**Build.** `convene`'s `when` is a day, no earlier than its summons can arrive. A court called today may sit this season. A sitting takes three days from the bench and from those who attend. A gathering whose people are all under the caller is an order; otherwise one written piece; the caller attends and it is one of their meetings (X6).
Two dates of one seat and place in one season have two ids. M.B4's adjourned date becomes a day.

**May write.** `loop/effects_governance.py::_eff_convene`; `loop/calendar.py::calendar`; `queries/world_q.py`: `sittings_before`, `sitting_asked`, `fired_tick`, `asked_questions`, and only the comparisons that order events. **Waits on.** M.D2; M.B4 merged. COURTS owns `_eff_convene` on `main`: read its last merge first.
**Wrong if** a court called on day 5 for day 40 does not sit in that season's third stretch; or calling only one's own officers moves the written count, or adding one outsider does not. **Suites** `sc fa`. **Size** M.

### DAYS-ANSWER/1 · M.D3, the answer

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: when the answer is worked out, since everyone chose before the stretch was folded; which score counts as no; which day "another day" is; how news is judged to be about the matter; a meeting that needs three people; whether the common people answer.

**Build.** Going to someone costs the caller that day. The one approached answers yes, no or another day, ranked by the chooser they already have. Yes takes the same day from them. Force and a summons ask nobody.

- With no free day in the stretch the answer is another day, and the meeting is dated in a later stretch; neither count moves until it begins.
- A no stands, across the season's end, until news about the matter that the asker did not cause reaches them. Both remember it. `_refused` therefore stops being emptied each season.
- If either is dead, held or gone when a dated meeting comes due, it lapses, costs nothing, and the other learns why.
- What makes someone say no is not a new rule: it is the score of the act for them, by the terms they already weigh it with. If no term gives a score for being asked, `STOPPED`.

**May write.** `decision/choose.py::settle_answers` and a sibling for a request; `loop/deliberate.py`: `_closed_by_refusal`, and the debit in `deliberate`; `loop/driver.py`: the two lines that empty and fill `_refused`; `loop/resolve.py`, only where an unanswered meeting would otherwise be folded; `tests/test_refusal_memory.py`.

**Waits on.** M.C.
**Wrong if** A approaches B, B says no, and A's count moves, or A's day is not gone, or either forgets; or B, with no day left, gives anything but another day; or a second ask with no news is offered.
**Suites** `ch in`. **Size** L.

### DAYS-ANSWER/2 · M.D4, several callers

**Build.** An office holder hears two callers in a day at a settlement, three at a territory, four at a duchy, five at the realm; anyone else one (R3). Their own five do not grow. Callers beyond that are told "another day", in the order acts are ordered today. No rank-weighted draw.
**May write.** `decision/budget.py::budget`; M.D3's request function in `decision/choose.py`; `data/fixtures.py`: one table, by the rung of the office, separate from `rosters.py::seat_rank`. Someone with several offices uses the highest; an office on no rung hears one. **Waits on.** M.D3.
**Wrong if** three callers on one day are not all heard by a duchy holder, or two are heard by a person with no office; or two input orders of the same callers give two answers. **Suites** `ch fa`. **Size** S.

### DAYS-ANSWER/3 · M.D5, orders

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: what an order put off is kept as, and until when; how putting off differs from L5's silence that counts as an answer; the order in which someone takes several orders; an order passed further down; an order to a unit.

**Build.** An order costs its giver no days and no count, on any day. The receiver spends their own days, and their own five where it needs a meeting or a letter; they obey, put it off when it does not fit their days, or refuse. Regard for the giver weighs in that (L5's work; do not add a second weight). An order to an empty post lapses, and the
giver learns why (X22). No tally of what was already asked.

**May write.** `decision/choose.py::settle_answers`; `loop/effects_migration.py::_eff_comply`, the answer half; `queries/world_q.py::writs_addressed`. **Waits on.** M.D2 and M.D3; L5 in the spine.
**Wrong if** ten orders to one officer move the giver's counts; or the officer carries out more than fits their days; or, same seed, low regard for the giver refuses no more often than high; or an order to a vacant office produces an act. **Suites** `fa ch`. **Size** M.

### DAYS-ANSWER/4 · M.D9, a day about a place

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: how the place and the people are picked; what makes someone decline; how such a day competes with a meeting when days are packed; whether the common people can be spoken to.

**Build.** A day at a place carries up to three small things, to people there. It costs a day and no count, and takes none of the others' day; they may decline. An office holder is reached only as a caller (M.D4).
**May write.** `decision/choose.py::pack_scenes`; `decision/options.py`, only to hold back an office holder as the target of a small thing. OFFER owns `opening_set`: a filter beside it, not inside. **Waits on.** M.D3, M.D4.
**Wrong if** the fourth small thing in a day happens; or those spoken to lose a day; or a seat holder is told something in passing. **Suites** `ch fi`. **Size** S.

### DAYS-WORK/1 · M.D8, long work

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: whether costs are taken at the start or the end; what a half-done work leaves; whether it may be dropped, and by whom; what sickness, capture, a summons or an order does to it; several people on one work.

**Build.** One state on the person: the act, where, the days needed and the days done. It holds them in place: they may be visited, and may meet who is there; that day is added to the work's length (X4). They start nothing elsewhere. It carries over the season's end. The effect lands when the days are done.
For found, build, restore, craft, surveil and research; a watch counts for every day it lasts.

**May write.** `state/carriers.py` and `state/world.py`, the state and its hash; `loop/deliberate.py::deliberate`, free days; `loop/calendar.py::calendar`, completion; `loop/effects_founding.py::_eff_build` and its siblings for the days; `epistemic.py`: `_watches`, `_surveil_band`.

**Waits on.** M.C. `deliberate` is also M.D3's: ROADS, ANSWER and WORK tell the holder before editing it, and the holder orders them.
**Wrong if** a 20-day job with one visit does not end on day 21; or the person starts something in another place meanwhile; or a job begun on day 80 is lost at the season's end. **Suites** `se fi ch`. **Size** M.

### DAYS-WORK/2 · M.D7, war by day (Opus)

**Build.** Muster and march take ten days a leg; a field three days; a siege is long work for its commander and lasts until lifted. Retreat and occupation are read by day, across the season's end.
**An army on its march** (the one answer `11_time.md` §4 leaves to this plan) `[ASSUMPTION; Jordan to correct]`: it is treated like any traveller. It is in no place and meets nobody. An order recalling it reaches its commander where the march ends, on the day the march ends if the letter came earlier.

**May write.** `loop/encounter.py::encounter`; `loop/effects_combat.py`: `_eff_march`, `_siege`; `queries/world_q.py`: `marches_into`, `_march_acts_this_tick`, `siege_pressed_by`, `occupying_faction`, `withdrawals`, `rattled_since`; `data/requires.py`, the march cap; `tests/test_in36_march_cap.py`. These are WAR's on `main`: read its last merges first, and send `STOPPED` if one
changes a rule this card states.

**Waits on.** M.D1 and M.D8.
**Wrong if** an army two legs away fights there before day 20; or a siege begun in one season is gone the next; or two marches into one territory on two days of one season each count as the first. **Suites** `mb fa`. **Size** L.

### DAYS-WORK/3 · M.D10, the plan and the player's calendar

**Opus: write one page of design first (§2.8), then build.** Silent in the sources: where the plan is kept, since choosing may write nothing to the world; what is kept when a person chooses again each stretch; which broken plans are remembered as broken word, and by whom; what halting does to acts already under way.

**Build.** What a person packed is kept as their plan and may change until a thing begins; news received changes only the days after it. For the player: five stretches, said to be stretches; one calendar marked firm, asked or their own; what binds them; what they sent and the last word they have of it. Days run on when nothing is planned, and they may halt
them (X9). The days stop for them only when something of theirs is about to begin, something asks an answer, a plan can no longer happen, force is used on them, or the season ends. An obeyed order goes to a list; a refused one stops them.

**May write.** `harness/play_surface.py`; `loop/deliberate.py::deliberate`, the kept plan; `tests/test_play_surface.py`. **Waits on.** M.D1, M.D2, M.D3.
**Wrong if** an obeyed order's report raises a stop, or a refused one does not; or an empty plan stops for idleness; or the calendar shows something no claim of theirs holds. **Suites** `ch in`. **Size** M.

### M.D11, instruments and wording (first free DAYS session)

**Build.** Labels, `storybar --at`, and the port digests say stretch and day. `season()`'s `rounds` key keeps its name and counts stretches. `harness/probes.py`'s sites (MAP §1.8) each say whether they mean the passes or the allowance, which B1 has already split.
**May write.** `harness/` files MAP §1.8 lists, not `play_surface.py`; `tools/export_oracle_pins.py`. R-03's new wording goes under `for others:`, since the coordinator writes `requirements.yaml`. **Waits on.** M.C.
**Wrong if** `git grep -n -w -E "laps?" engine/season/harness` still finds a printed label meaning a pass. That check is run once and not committed. **Suites** `in`. **Hash** EQUAL to the spine's. **Size** S.

---

## 7. Not built, and what an answer would change

**Dropped by `11_time.md` §4; no card may bring one back:** stopping only when something needs a person (M.E), winter roads, a rank-weighted draw among callers, rising petitions, meetings on the road, limits on tries, a reconciliation before the season, threshold cards,
readers for creed and caste, a verb that changes a standing rule.

| Jordan's question (`11_time.md` §6) | built on meanwhile | if he answers otherwise |
|---|---|---|
| 11_time J1, the words of the five amended rows | ARCH as MAP §3 has them; merge held | ARCH's text changes. If he did not mean to reverse A-62, one line of M.C: a refused approach costs one of the five |
| 11_time J2, which treaties count | **answered 2026-12-26 (R32):** only acceptance of the highest office, as built | nothing |
| 11_time J3, sentenced prisoners | **answered 2026-12-26 (R31):** still held unless both sides accepted the sentences in the terms | owed: terms that can accept sentences; nothing carries them yet |
| 11_time J4, canon `GD-1` | **answered 2026-12-26 (R33):** canon amended to "no major trouble standing", as built | nothing |
| 11_time J5, how the ending is told | **answered 2026-12-26 (R30):** it ends for every player, told from where they stand, no "won" or "lost" | owed: that telling; `realm_ending` returns only a name |

**Known when it ships.** A person with no office has five meetings in ninety days and is approached about once in three seasons, so late stretches may stay empty until letters and gatherings arrive in them. Nobody has tested whether the days ever run short. DAYS-CORE's 21:00 report gives the first figures.
