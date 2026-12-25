# Valoria workplan v17, part 5: instruments and repairs

## Status: ADOPTED 2026-12-24 with the head, by the coordinating session (`ED-IN-0519`); not Jordan's rulings except where quoted.

Follows `workplans/valoria_workplan_v17.md` (the head), which owns the rules, the owners of shared functions, the
id blocks and the queue. Where this part and the head differ, the head wins.

**Contents.** 1 what is already running and is not carded here · 2 the unmet pass conditions and who moves each · 3 READ-1 ·
4 READ-2 · 5 PINS · 6 INST: five instrument items · 7 the final reading · 8 unrun readings · 9 looked at and not carded.

**Marks.** **[RAN]** I ran it on 2026-12-24 on the coordinating branch, whose game code equals `main` `806545a9`.
**[READ]** read at the place named. **[I]** inferred. Bare paths are under `engine/season/`, as in the head.
Every command runs as `PYTHONHASHSEED=0 python -m ...` under Python 3.11 (head §2.1).

**Sizes.** S: one function. M: several functions, or a small change with a long reading. Machine time is given only where a
reading of it exists.

---

## 1. Already running: not carded

`COORD/claims.md` is the list. In short: L1 season speed, L2 contact table, L3 the conditions R-08.a and R-07.c, L4 to L6, L8 the span
report, five season-test repair sessions (military, works, knowledge, decision, people), and one session on the failing checks
outside the season lane; also B1, X, NAM-1, PAR-1, REA-1, DTH-1, PROMPTED, ARCH, SPANS, HARDSHIP and DAYS-DATA.

What follows from each:

| when this merges | then |
|---|---|
| L1 | INST-5, if a new profile still shows its target |
| L2 | the coordinator's line on `H-1325`; PINS group 1. **From then on, any edit to `modules/combat/*.py`, `engine/dice_engine/*.py` or `engine/engine_params/combat_engine_v1.json` makes the table stale again** (`export_mb_contact.py --check` prints these three [RAN]) and costs v16's 5 to 8 hours of measuring. A card needing one is `STOPPED` to the coordinator first |
| L3 | INST-1, INST-3 (same file); READ-2 reads R-07.c and R-08.a with the new lines |
| L8 | the merge of SPANS/1, already running |
| the repair sessions | READ-1's first full run |

---

## 2. The unmet pass conditions

Twelve of 35 do not hold in `requirements.yaml` [READ]. No card may edit a condition: a session puts the reading in its message or
pull request, and the coordinator writes `requirements.yaml`.

| condition | what it reads | what moves it | reader |
|---|---|---|---|
| R-01.a | 90 of 97 ARC cases, one seed | J7's default: leave the condition, report it at three seeds | READ-2 |
| R-04.a | `requisition`, `open_case`, `determine`, `convene`, `revoke` do not act through a seat in 2 of 3 seeds | part 3: COURTS, ORDERS, PROMPTS. Causes are already traced (`COORD/02_verbs.md` §1, §3); do not trace again | READ-2 |
| R-04.c2 | `closed False`: `responded 0`, `filled 0`. `H-1251` has it at seeds 0, 1 and 2 | part 3: `revoke`, `open_case` and `arrest` are the responses the reader counts; a refill is `confer` or `succeed` on an emptied seat | READ-2 |
| R-04.c4 | fields are fought in 3 of 3 seeds; whether the beaten leave is not printed by anything | INST-3 | READ-2 |
| R-04.c5 | `challenge` carried out 0, 5, 2 | part 3: WAR/1 | READ-2 |
| R-05.a | 31 verbs never tried, 4 always refused, 1 with no predicate | parts 3 and 4 | READ-2 |
| R-05.b | 26, 26, 25 of 75 built out | parts 3 and 4 | READ-2 |
| R-05.c | 56, 33, 71 acts that wrote nothing | INST-1 separates build from play; it does not meet the condition | READ-2 |
| R-06.a | 4 to 12 of 12 candidates score; `examine` left out | `examine` has an explicit "no lean" on all seven axes (`rosters.yaml: tables.alignment` [READ]). Changing that is content: Jordan's list (§9) | READ-2 |
| R-07.c | the losers' feelings: 0 receipts | L3 | READ-2 |
| R-07.d | its test fails, first at #751 | the season-test repairs | READ-1 |
| R-08.a | nothing printed a tied pair's score | L3 | READ-2 |

---

## 3. READ-1: is `main` green?

**One session, for the whole run. Changes no file. Branch: none.**

**Does.** On each sha the coordinator sends:

1. Check the sha out in its own worktree. Collect the season test files (351 today [RAN]) and cut them into four lists by position:
   `ls engine/season/tests/test_*.py | awk -v k=0 'NR%4==k'` (with k=1, 2, 3 for the other lists).
2. Run each list as one background job, one after another:
   `python -m pytest <list> -q -n auto --dist worksteal -m "not shipped_pin" -rfE --durations=20`.
   Four lists, because the whole lane has taken up to 3 h 10 min and one background job is stopped at 2 hours.
3. Compare the `FAILED` and `ERROR` ids with `COORD/known_reds.md`. Re-run each new one alone, once. An id that then passes is reported as "passes alone".
4. For each id that fails twice, find the first bad merge: run **that one test** over `git log --first-parent --merges <last sha read>..<sha>`,
   halving. For the first run the lower end is `806545a9`; an id already red there has no bad merge and is reported as "red at the start".
5. Report by the head's `RED` message, one per merge, naming all its ids. End the turn.

**Waits on.** The first full run waits until the repair sessions have merged or stopped. Before that, only a file the coordinator names.

**Must not.** Repair anything; run the lane twice on one sha; treat a `shipped_pin` test or the lane-count check as a new red between groups.

**What would show it wrong.** It reports green while a red exists: so on the first run it must list at least one id from the known-red list,
or say which merge repaired each. A run whose passed, failed, skipped, xfailed, xpassed and error counts do not sum to the selected count of `pytest --collect-only -q` with the same list and the same `-m` did not happen.

**Size.** M per sha, mostly machine time.

---

## 4. READ-2: do the pass conditions hold?

**One session. Changes no file.** Runs each command below **once** per sha, in this order, and stops at a sha when the coordinator says a newer one matters more.

| # | command | gives |
|---|---|---|
| 1 | `engine.season.harness.aperture 2 --seeds 0 1 2` | R-04.a (`via` column), R-04.c5, R-05.b, R-05.c |
| 2 | `engine.season.harness.decision_spread --decisions --seed s`, s = 0, 1, 2 | R-08.a: L3's line "ties at the top", and how many of them stand at score 0; R-08.a holds only if corpus ties are read too. With no tie printed, report "unread", not "holds" |
| 3 | `engine.season.harness.corpus_run s --seasons 2`, s = 0, 1, 2 | R-01.a (`check R3 not True:` lists), R-05.a, R-06.a; also the count of cases that read `HALTS` |
| 4 | `engine.season.harness.aperture 4 --seeds 0 1 2` | R-04.c4 (with INST-3), R-07.c (with L3) |
| 5 | `engine.season.harness.governance_spine play s 8 --world realm`, s = 0, 1, 2 | R-04.c2; its stored command runs seed 0 only |
| 6 | `pytest -q engine/season/tests/test_field_scene.py engine/season/tests/test_squad_field.py tests/valoria/test_army_battle.py` | the test halves of R-04.c4 and R-04.c5 |

**First run:** the base, on `806545a9`, rows 1 to 3 only. This is the "before" that part 3 and part 4 quote, so each track does not take its own. On this sha row 2 prints no tied scores (L3 is not in it): report "not printed".
**Then:** when group 1 closes, when group 2 closes, at 16:00, at 22:00 (the head's stop test), and on any sha the coordinator sends. Rows 4 to 6 run once
per group, not per merge.

**Report.** One table: condition, the printed line at each seed, the same line on the previous sha, and the merges between. For R-01.a give two readings: seed
0 as the condition is written, and the cases that pass in at least 2 of 3 seeds [DEFAULT: J7]. Say "holds" only when the `expects:` text of that condition is met word for word.

**What would show it wrong.** The `CONTROL` line of any `aperture` run does not read `content_hash EQUAL`, or `corpus_run`'s planted control does not read `R3 False -> True`:
that run is void. On `806545a9` row 1 must give 26, 26, 25 built out; if not, the interpreter or the hash seed is wrong, and nothing else it read counts.

**Machine time.** One season at one seed, both arms, took 346 s under a profiler [RAN]. `governance_spine` took 689 s a seed alone and 3,648 s
on a shared machine (v16's reading). Run one command at a time.

**Size.** M per sha.

---

## 5. PINS: stored results, once per group

**One session, opened by the coordinator each time a group closes (head §5.2). Branch `claude/pins-<group>`.**

**May write.** `tests/_realm_goldens.py`; `references/test_lane_caps.yaml`; a stored literal in a season test, only where that test failed on this sha and its pull
request named the mover; `sim_params.json` and `season_registries.json`, only through their exporters.

**Waits on.** The coordinator's message naming the group, the sha, and each merged pull request whose `hash:` line was not EQUAL.

**Does, in one pull request:**

1. **Show the code moved.** `git diff --stat <sha of the last record>..<sha> -- engine/season modules engine/dice_engine engine/engine_params references`. If nothing there changed, record nothing and say so.
2. **Read every value**, each world in its own process, Python 3.11, `PYTHONHASHSEED=0`:
   - `BUILD[0]`: `build_realm(0).content_hash()`;
   - `SHIPPED[(s, n)]`: `w = build_realm(s); populated.run(n, s, w=w); w.content_hash()`, s = 0, 1, 2, n = 1, 2;
   - `CENSUS[(s, n)]` from the same runs: `acts`, the length of `w.log`, and the sha256 of the returned census as sorted JSON;
   - `ARM_OFF[(s, n)]`: the same with `fixtures=DEFAULT_FIXTURES.sweep("task_draw_arm", "off")`;
   - `ONE_INTERACTION_SEASON_1`: seed 0, one season, `interactions_per_scene` swept to 1.

   Take the exact encoding from the tests that read each value (`grep -rl _realm_goldens engine/season/tests`), not from this list.
3. **Read seed 0, two seasons, twice.** Two different hashes means the game is not repeatable: record nothing, `STOPPED`.
4. **Write** the values and one short paragraph in the module's docstring: the group, the sha, the movers by pull request number. A value that moved with no named mover is not written: name the
   first merge that moved it (that one world, over the group's merges, halving) and send it to that session.
5. **Lane counts.** For each lane over its cap, add one `warrants:` entry per merged item, with `batch`, `added` and `behaviour` taken from the item's `for others:` line. **Do not run `--tighten`**: it conflicts with every open branch (`HANDOFF_IN.md`).
6. **Generated files.** `python tools/export_sim_params.py --check` and `python tools/export_season_registries.py --check`; where one fails, `--build`.

**What would show it wrong.** `python -m pytest engine/season/tests -q -n auto -m shipped_pin` still fails on a value this session wrote, or passes on the parent sha as well (then nothing needed recording).
`test_24d_i` was red at v16's count for another reason; it belongs to the repair session that holds it. `python tools/ci_test_lane_ratchet.py` ends `ok`.

**Size.** S to write; the reading is 13 worlds.

---

## 6. INST: five instrument items

One session. Order: INST-2a (`foreign_kinds`), INST-4, then after L3 INST-1, INST-2b (the `aperture` half), INST-3; INST-5 after L1. One pull request each, INST-2a and 2b separately. None changes play: each must read **hash EQUAL** at seed 0, two seasons. A test of an instrument alone observes no game state, so its
falsifier is run once, quoted in the pull request, and not committed (`CLAUDE.md` §0.1 pt 3).

`aperture.py` is held by L3, so INST-1 and INST-3 wait for its merge. INST-2, INST-4 and INST-5 do not.

### INST-1. Do not count the building of the world as play

**Why.** Condition R-05.c fails on 56, 33 and 71 acts that wrote nothing. The realms **before any season is played** already hold exactly 56, 33 and 71 such acts at seeds 0, 1 and 2 [RAN: `build_realm(s)`, then
`storybar.null_scenes`]. They are the failed recruiting rolls made while `boot/realm.py` raises the opening armies: `assign_troops`, `recruit`, `create_record`, `form_unit`, the four verbs the condition names. The
same acts inflate the tried and carried-out counts of those verbs: seed 0, one season, prints `recruit` tried 37 times, offered to 2 people [READ].

**Do.** In `harness/aperture.py::instrumented_season`, take the ids in `w.acts` before the season loop starts. After it, drop those ids from `rows` and `graded_acts`, so every count taken from them is of play alone; `FOREIGN` and `UNROWED` still include the build, and their legend lines say so. Print one
line beside `UNROWED`: `BUILD  acts folded before the first season: <n>, of them writing nothing: <m>`. Nothing is hidden: the build's own count stays on the page.

**Precedent.** R-05.b's text: "a hand-built execution never counts". R-05.c applies ruling A-81, which is about scenes; no scene is played while the world is built.

**May write.** `harness/aperture.py`: `instrumented_season`, `report`, `pooled_report`. Not `storybar.py`: its `null_scenes` already takes `rows`.

**Waits on.** L3.

**Wrong if.** At seeds 0, 1, 2, two seasons, the `NULL SCENES` line does not equal the old figure minus 56, 33, 71; or the `BUILD` line does not read 82, 43, 121 acts on `806545a9`'s armies; or the `BUILT OUT` totals move (they
should not: `built_out` already skips acts the driver did not fold); or `CONTROL` stops reading EQUAL. Expected at two seasons: 0, 0, 0 [I, from the equal counts]. At eight seasons v16 read `tend` and `migrate` there too, and those must remain.

**Then.** The coordinator records both figures (play, build) against R-05.c and leaves it "no": the lost band of these verbs still writes nothing (`verb_table.yaml`, `assign_troops` `writes_note`). **Size.** S.

### INST-2. A lost roll is a declared result, not an undeclared one

**Why.** A verb row lists what it emits when its roll is lost, under `emits_on_refusal: draw`. `data/verbs.py` keeps those kinds apart, in `VerbRow.draw_kinds` and `access_kinds`. `harness/corpus_run.py::foreign_kinds` looks at neither, so
`aperture` reports them as kinds "the acting verb's row declares in neither column": `assign_troops -> assign.balked 21`, though the row declares `assign.balked` (`verb_table.yaml`) [READ]. A real undeclared kind is lost among them.

**Do.** In `foreign_kinds`, also accept a kind in `row.draw_kinds` or `row.access_kinds`. In `aperture`'s per-verb line, split `neither` into `lost` (an Event of the act is of one of those kinds) and `neither` (none is). Do not change the three
values `attempts` returns: many readers unpack them.

**May write.** `harness/corpus_run.py::foreign_kinds`; `harness/aperture.py`: `instrumented_season`, `verb_counts`, `_verb_line`, `_verb_total_line`, `seed_row` and the legend lines. The `aperture` half is a second commit, after INST-1.

**Waits on.** Nothing for `foreign_kinds`; INST-1 for the rest.

**Wrong if.** At seed 0, one season, the `FOREIGN` line still names `assign.balked`, `levy.shirked` or `conceal.failed`, or no longer names `scar.taken` (which no row's lists hold, so it must stay); or `lost + neither` differs from the old `neither` for any verb. **Size.** S.

### INST-3. Print whether the beaten side leaves

**Why.** Condition R-04.c4 needs "a `move` by the beaten side after a fought field". No instrument prints it, and v16 carried an old 0 forward unread. The behaviour exists: `queries/world_q.py::withdrawals` offers a beaten person a way out, and
`tests/test_b23_10_12_c4_05_leave.py::test_the_beaten_side_withdraws_by_its_own_move` folds one.

**Do.** In `harness/aperture.py::fought_fields`, add three counts and print them on the `FOUGHT FIELDS` line:

- `won`: `field.won` Events, whose act gives the target (`payload["subject"]`) and the victor's faction (`seat_faction(w, act.via)`);
- `offered`: people for whom `withdrawals(w, p)` was not empty when they chose. Collect the ids in `instrumented_season`'s `watched_choose`, which only reads;
- `left`: `move` acts that carry a `travel.moved` Event, by a person in `offered`, in the same season and later in the log than the `field.won` on ground they stood on.

A lost march is not counted: `withdrawals` offers a way out only after a won one. Say so in the docstring.

**May write.** `harness/aperture.py`: `fought_fields`, `instrumented_season`, `built_out_lines`. **Waits on.** L3 and INST-1.

**Wrong if.** Pass the collected offers in as an argument, `{(tick, person id): place}`. Replay the planted world of the test above with ONE `SeasonDriver` `d` for both folds: extend `w.log` with each fold's Events, set `d.act_of[e.id] = move` for the hand-folded move, and collect the offers from `withdrawals` between the folds. `fought_fields(w, d, attempts(w, 1), offers)` must read `offered 2, left 1`. Then quote four seasons at seeds 0, 1, 2.

**Then, by the reading:** `left` above 0 in 2 of 3 seeds: the coordinator records R-04.c4. `offered` 0 with fields won: nobody beaten hears of a way out, which goes to WAR with one field followed by hand. `offered` above 0 and `left` 0: they were offered and chose
otherwise, which goes to PROMPTS as "offered but outscored". This item repairs neither. **Size.** M.

### INST-4. Three settings with no register row

**Why.** `corpus_run` marks a case `HALTS` when the game reads a setting that no `site:` in `hole_register.yaml` names (its check R5). `H-1525` recorded 9 of 143 cases so. Comparing every key of `data/fixtures.py` with every `site:` gives three real settings with none [RAN]:

| setting | value and sweep, already written beside it in `data/fixtures.py` | read by |
|---|---|---|
| `field_aftermath` | `withdraw`; control `off` (B20.14) | `loop/effects_combat.py::_eff_march` |
| `believed_field_samples` | 40; 20 and 400 (B20.13) | `seam/wrappers/mass_battle.py`, through `_estimate.samples_of` |
| `site_band_pool_scale` | 1.0, the unscaled count (B12b.05) | the `site_band` branch of the endings reader in `queries/world_q.py`; no shipped row reaches it |

**Do.** Add one row for each, copying the shape of `H-568` (the sister setting `believed_fight_samples`), with the value, sweep, reason and revert that `data/fixtures.py` already states. Invent nothing. `site_band_pool_scale`'s row says that no shipped ending reads it. Point each
setting's `[JUSTIFIED: ...]` comment at its new row, and `_estimate.py`'s fallback label for `believed_field_samples` too. `site_band_pool_scale` has none: add one beside its `[ASSUMPTION ...]` line.

**May write.** `hole_register.yaml` (three rows); the comments beside those three keys in `data/fixtures.py`; the one label in `seam/wrappers/_estimate.py`. **Ids.** Three from the coordinator's H-1702 to 1720, given in the brief.

**Waits on.** Nothing.

**Wrong if.** `corpus_run 0 --seasons 2` still prints a case as `HALTS` for check R5. Run it once before the edit and quote its list: if a halted case reads some fourth setting, name it and add nothing for it. `python -m engine.season.harness.register --requirements` still passes. **Size.** S, plus two corpus runs.

### INST-5. A second speed pass, only if the profile still asks for it

**Why.** In a one-season profile at seed 0 (346 s with the profiler on, both arms) [RAN], working out a person's believed chance of success took 103 s, over 127,074 calls to `seam/wrappers/sigma.py::believed_chance`. Of that, 17 s was `queries/world_q.py::practice`, called 127,246 times. L1 is already working on `practice`, `odds_of` and what
lies under them (`belief_contradicts`, `present_confidence`, `containment.descendants`).

**Do.** After L1 merges, profile again: `python -m cProfile -o <scratch file> -m engine.season.harness.aperture 1 --seeds 0`. If `believed_chance` and what it calls inside `sigma.py` still take 15% or more, remove repeated work there: a value that cannot change during one person's
deliberation is worked out once for that deliberation. Store nothing on the world, and nothing that outlives the call to `choose`.

**May write.** `seam/wrappers/sigma.py`: `believed_chance`, `odds_of`, `_rolled_as`, `believed_input`; `queries/world_q.py::practice`; `believed_odds_query` and `_BelievedQuery`, which hold the value for that one person's `View`. Not `choose.py` (CHOOSE) and not `sides_of` or `occupying_faction` (WAR), though both appear in the profile.

**Waits on.** L1. Any part 3 card that edits one of those five functions goes first.

**Wrong if.** `content_hash()` differs at seeds 0, 1 or 2, two seasons; or the season's wall time, same machine, before and after, falls by less than 5%: then drop it. **Size.** M.

### FIX-1. A mass-battle test that sets the wrong number

Not an instrument, but the only one of the two recorded known reds (`tests/valoria/conftest.py::KNOWN_RED`, `ED-MB-0061`) that needs no decision. Any free session; the `mass_battle` lane.

**Why.** `tests/valoria/test_dg2_yield_residuals.py::test_rally_keeps_pressured_yielding_subunit` writes `ua.morale = 3`. Morale now lives in the cells, so the body still reads 6.0 of 6 and rightly rallies. Written through the owner, `ua.set_morale(3)`, the body reads 3.0 and stays
yielding, as the test demands [RAN, both ways].

**Do.** Change that line to `ua.set_morale(3)`. Delete the test's entry from `KNOWN_RED` in the same commit: the entry is a strict expected failure, so the suite goes red if it stays.

**May write.** That test function; that one entry.

**Wrong if.** `python -m pytest tests/valoria/test_dg2_yield_residuals.py -q` does not pass; or, run once with `ua.set_morale(5)` in its place, the body does not rally: 5 of 6 is above the three-quarter line, so the test must then fail. **Size.** S.

---

## 7. The final reading, 04:00 to 07:00

**Not a build item.** The coordinator freezes one `main` sha at 04:00. Nothing merges after it.

| session | does | from |
|---|---|---|
| FINAL-1 to FINAL-4 | the season lane, `shipped_pin` tests included: files with `awk -v k=0 'NR%4==k'` (with k=1, 2, 3 for the other lists), one list each, as READ-1 step 2 | READ-1 and three free sessions |
| FINAL-5 | READ-2's six commands, then each other `argv` in `requirements.yaml`, each distinct command once | READ-2 |
| FINAL-6 | `python -m pytest tests/valoria -q -n auto`; `python -m pytest engine/tests -q -n auto`; `python tools/m1_acceptance.py --summary` | a free session |

FINAL-5's four-season `aperture` and the three `governance_spine` runs do not fit beside each other on one machine in three hours at v16's shared-box times. If they are not done by 06:30 they are reported as not run, with the last READ-2 reading and its sha beside them.

**Each reports** the sha, the exact commands, the last line of each, every failing id, and for each condition its printed line and whether its `expects:` is met. Repairs nothing. The coordinator writes `requirements.yaml` and the handoff from the six reports.

**What would show it wrong.** Two reports name different shas; or FINAL-1 to 4's counts do not sum to one `--collect-only` of the lane.

---

## 8. Unrun readings: queue only

Machine time, few tokens. Last in the queue (head §6 item 6), one session each, no file changed, nothing set from the result. Start none after 23:00.

### RUN-1. What each of four strife settings does

`H-1596` (2). For each row, one run, 35 to 40 minutes each by its record:
`python -m engine.season.harness.arms --grid --parent <setting>=<control> --treatment <setting>=<shipped> --seeds 0,1 --mirror 2,3 --seasons 4`

| setting | control | shipped |
|---|---|---|
| `grievance_fades` | False | True |
| `aggrieved_threshold` | None | 1.0 |
| `strife_reach` | False | True |
| `court_reads_strife` | False | True |

**Report** each figure the instrument marks as moved (it asks that treatment and parent differ by more than parent and mirror). A setting that moves nothing is said to move nothing.
**Void if** the null arm's printed hash is not the same in all four runs at each seed: they share one sha and the shipped settings, so it must be.
**Waits on.** Group 2 closing: before that it measures a game about to change. **Size.** S.

### RUN-3. The hearing settings

v16's B98.87. `python -m engine.season.harness.pairs proceeding --diff all --seed 0 1 2` with, in turn: `--type conversation --form abridged`; `--type conversation --form full`; `--type rally --room crowd`; `--type legal_trial`; `--type interrogation`. v16 ran these and summarised none
(`v16_part3` §8), so the output is the deliverable: slope, spread and dominant share for each attribute.
**Report as outside the bound** (B24p's, an assumption of ours): a dominant share above 0.90, or an attribute whose slope is 0 in every type. **Not covered:** the three-point sweep of all 55 settings. `--off` turns one setting to its control; the instrument has no way to set a middle value, and none is built for it.
**Waits on.** COURTS' last merge. **Size.** S.

---

## 9. Looked at, and not carded

| item | why |
|---|---|
| `test_stochastic_rout.py::test_per_cell_break_subsumes_the_body_level_one`, the other known red | It is not chance: losses with the body-level draw off and on read 36.6 and 25.5 per cent at 16 battles, 35.4 and 23.8 at 160 [RAN]. The test says the second draw should no longer matter; in the game as shipped it does. Keep the draw and drop the claim, or drop the draw: that is a choice about how battles end. **For the coordinator's list to Jordan.** Default: leave it recorded as red |
| The five partition reds, `H-1523` | Horse always beats levy or shaken foot. The row names the repair as Jordan's correction of the matchup or `stand` values |
| `examine`'s seven "no lean" values (R-06.a) | Whether looking at something expresses a conviction is content. **Same list.** Default: leave it, and R-06.a stays unmet |
| Constants read from `systems/` (head §6 item 8) | The 106 rows of `sim_params.json` [RAN] do not feed the game. 53 are the mass-battle workbench's own test sizes, seeds, ports and bands; 28 are threadwork, which is held; 15 are `fieldwork/sim/knots.py`, 5 `characters/sim/conviction.py`, 5 `overview/sim/ms_track.py`. No file under `engine/season/` or `modules/` imports any of them. Moving them changes nothing in play. **Suggest dropping this from the queue** |
| Tracing why `revoke`, `convene`, `determine`, `requisition`, `open_case` do not act (head §6 item 3) | Done on 23 December by #770, and in `H-1222`. What is left is part 3's building |
| Named-value and behaviour records for the Godot port (v16's B41.08 to .10, .14) | Need `valoria-game` [DEFAULT: J3] |
| The more-than-one parser of `restructure_ledger.md` (`CLAUDE.md` §8) | Its output never reaches the game; not today's work |
| Cutting the test files a mutation sample marked as catching nothing (`HANDOFF_IN.md`) | Removing tests while about 20 sessions rely on them hides breaks. After the deadline |
| Tracing why no act cites its prompt (H-1596 (1)) | PROMPTED is running and its card does this trace |
