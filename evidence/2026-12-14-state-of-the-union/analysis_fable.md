# Why subsystems work when fed by hand and do not start in the realm: diagnosis, scoping against v14, issues, plan

Read-only, 2026-12-14, tree `454f262b2`; reference only (CLAUDE.md §0.05). **(probe)** = my two scratch runs on the shipped realm (`/tmp/claude-0/s/743960779744/scratchpad/fable/rank_probe.py`, seed 0, 2 seasons, 975 folded acts, the trace's own count; `retry_probe.py`, seed 0, 1 season). **(trace)** = the audit's figures (`evidence/2026-12-14-state-of-the-union/`), not re-run. One seed unless stated.

## Verdict

The subsystems do not start because **the plan certifies the hand-fed depth and nothing else**. v14's item-gate rule is "one hand-built world, one season" (v14 §8.3, "An item"; §16.5, P9); realm-scale starting is read only at horizon readings (HZ-A, HZ-B, HZ-C, B99) that mostly carry no bar and no owner for a zero. Inside the code, a verb must pass eight links to start, and the realm breaks them in **six ways shared across subsystems**, not nine separate ways. Of the 43 non-live verbs, 18 break at ranking (formed, offered, worth nothing), 10 at a switch, 8 at a circumstance the world never produces, 7 at admission. B48/B49 cured one of the six for seven verbs. Of 24 subsystem breaks, **14 are scoped in v14 and 10 are UNSCOPED**; of the 14, only four carry a realm-scale gate at the position that builds them (breaks 4, 6, 7, 23); three more only at a B98 flip (2, 15, 20).

## 1. Diagnosis

### 1.1 The chain, as coded

| link | owner | what it needs |
|---|---|---|
| 1 eligible | `decision/options.py::person_side_eligible` (`:193`) | seat, remit, hold or `own` |
| 2 not switched off | `options.py:186-192` | not in `Fixtures.withheld_verbs` (`data/fixtures.py:1383`); `lie_offered` |
| 3 formed | `options.py:224-404` | a referent of the row's class on his Question (`queries/world_q.py::questions_for`, `:7292-7397`, 45 `OCCASION_TERMS` at `:6636`); `if not refs: continue` (`:403`) |
| 4 resolvable | `loop/driver.py::resolvable_verbs` (`:57-128`) | evaluable precondition, an effect, a contest provider (`knot` fails) |
| 5 ranked first | `decision/choose.py::score_terms` (`:677-748`), `_sample_order` (`:1041-1080`) | `score / 0.1 + Gumbel` beats every other candidate (`choice_temperature=0.1`, `fixtures.py:367`) |
| 6 released | `loop/deliberate.py:225` | **one scene per lap** (`scenes_per_lap=1`, `fixtures.py:631`), five laps (`scene_budget=5`, `:303`): at most five scenes a season, from a slate whose median is 60 candidates and maximum 1,041 **(probe)** |
| 7 admitted, executed | `loop/resolve.py::_eligible`, `_admits`, `_fold`; seam wrappers | presence, authority, stores, then the draw |
| 8 consumed | an effect's write read by a later question or verb | a reader |

One fact about links 5 and 6 is not in the audit and explains most of the "offered, never attempted" class: **the draw is over candidate instances, and half of a typical slate is `oblige`.** `oblige` appears 19,096 times over 631 deliberations (about 30 on a median slate of 60), its best score anywhere is 0.033, and it is 483 of 975 folded acts **(probe)**; 52 of 86 persons made three or more in season 0. Where the top of a slate is near zero, count decides, and a verb formed once cannot win.

I tested one further hypothesis and it mostly failed: that a lost `oblige` is retried every lap (`duty.refused` sits in both `emits` and `emits_on_refusal`, and `driver.py:376-389` does not record a refusal as realised). Season 0, seed 0: 257 `oblige` acts on 217 distinct opportunities, 40 repeats (16%), at most 3 per opportunity **(probe)**. Retry is real and small; the slate changes each lap because `questions_for` reads only claims landed since his last deliberation (`driver.py:261`).

So a person spends about five scenes a season, and about half the realm's scenes go to one near-worthless verb. Anything ranked below the first handful never runs.

### 1.2 The six root causes

| # | root cause | kind | verbs (of 43 non-live) | settings (of 109 traced) |
|---|---|---|---|---|
| RC1 | **No worth.** The candidate is formed and offered but no term lifts it: no `occasion_answers` row (`rosters.yaml:5214-5224` has 7 rows for 9 verbs against 45 stamped occasion terms), no sign, an uncelled alignment, or a term that scores *against* it | CODE/DATA | **18** formed-not-attempted | 14 live-on-other-path (they sit behind these verbs) |
| RC2 | **Switched off.** Withheld from formation or shipped at a control value | DATA | **10** (`withheld_verbs`) | **63** (39 gated-off, 24 zero-weight) |
| RC3 | **No circumstance.** Formation needs a referent no producer or starting condition ever supplies | DESIGN, with SEED | **8** (7 unformed + `knot`) | n/a |
| RC4 | **Formed on what admission refuses.** The chooser forms on belief; the fold refuses on presence, authority or stores | CODE | **7** attempted-never-executed (plus live `move` 2 of 82, `surveil` 1 of 8) | n/a |
| RC5 | **No reader or no producer.** The output or input has no other end | DESIGN/CODE | 3 live verbs with a dark consumer | **27** no-reader (23 `fold_*`) |
| RC6 | **The budget is spent elsewhere.** Five scenes a season, and a draw over candidate *instances*: a verb with 19,096 instances beats one with 8 wherever the slate's top is near zero | CODE/DESIGN | amplifies RC1 for all 18 | n/a |

Evidence for RC1, per verb **(probe; score of the verb's best candidate against that slate's top, best position / slate size, persons who formed it)**: `requisition` −0.05 v 8.59, 26/153, 10 persons; `dispatch` 1.09 v 14.08, 23/499, 3; `retain` 0.62 v 9.34, 13/445, 4; `found` −0.10 v 10.0, 417/460, 1; `build` −0.03 v 4.0, 93/106, 1; `work` 0.04 v 4.6, 56/334, 1; `tend` 0.0 v 4.1, 135/281, 1; `fight` 0.42 v 4.0, 57/297, 6; `capture` 0.38 v 9.0, 1; `carry` 0.40 v 15.5, 1; `construe` 0.16 v 8.6, 1; `exchange` −0.09 v 0.41, 3/127, 26; `research` 0.49 v 0.54, 3/60, 5; `pardon` 0.22 v 0.52, 4/92, 8; `thread_read` 8.0 v 8.0, 2/202 (a tied top, lost by count). Three are scored *against*: `forgive` stance −8.0 (dead last on a slate topped at +8.0); `give` −0.54; **`accept` −0.62, 302nd of 303, because `duty_term` charges a challenged office-holder his station (`choose.py:534-541`) and nothing pays for answering.**

RC1 and RC3 compound: eight of the 18 were formed by exactly one person of 86. Thin supply and no worth together are why a hand-built act executes and the realm never reaches it.

The top is not always 8: the median top score is 1.97 and the tenth percentile 0.04 **(probe)**, against the plan's "median top 8.0" (v14 §16.3, an older base). For many persons nothing on the slate has value and the draw chooses by instance count: RC6.

### 1.3 First broken link, per subsystem

| subsystem | first break (observed) | link | root cause | kind |
|---|---|---|---|---|
| Personal combat | `fight` forms only under war, crime, duel or defence (`rosters.yaml:3735`, ED-IN-0337, RULED); the duel route dies at `accept` (formed by 1, ranked 302/303); `capture` 1 person, 0.38 v 9.0; healing `body_mend=False` (`fixtures.py:727`) | 5, then 3 | RC1, RC3, RC2 | CODE + a ruling's consequence |
| Mass battle | 0 army Records at build (`grep army boot/realm.py` empty; `armies_at_build` not in the tree); six army verbs + `marshal`, `surrender` withheld; no hostile neighbour reachable, no defenders (v14 §16.9 (1)); retreat gated by `may_muster` | 2, 3 | RC2, RC3 (seed) | DATA + SEED + DESIGN |
| Social contest | `speak`, `determine` formed by 0; nothing dockets a matter for a person who would take it (H-944, second row, `hole_register.yaml:9404`); upstream `open_case` 2 attempts, 2 `case.unauthorized`; `carry` 1 person, 0.40 v 15.5 | 3 | RC3, RC4, RC1 | DESIGN |
| Settlements | `found`, `build`, `work` one person each, no worth; `transfer` refused `clause:stores`; `migrate` 3 of 3 refused; `exchange` no worth, no `offer` producer (B12c.17 HELD); `craft` withheld | 5, 7 | RC1, RC4, RC2 | DATA + CODE |
| Governance | `writ` pays `comply` and `evade / defy` alike (`rosters.yaml:5216`; 8.60 v 8.63 **(probe)**); `requisition` 684 candidates, none above −0.05; `dispatch` no occasion; `succeed` unformed (nobody dies: `age_step`, `illness_rate` 0.0, `fixtures.py:760-761`); `revoke` and `open_case` refused for authority | 5, 3, 7 | RC1, RC3, RC4 | DATA + CODE |
| Decision layer | `scar_weight_shift`, `confliction_weight`, `risk_gain`, `aim_gain` ship 0 (`fixtures.py:1006, 1014, 1683, 1675`) | n/a | RC2 | DATA |
| Fieldwork | Overwhelming = Success (no reader of the band); `surveil` 7 of 8 refused for presence; `research` 0.49 v 0.54; `thread_read` tied | 8, 7, 5 | RC5, RC4, RC1 | CODE |
| Threadwork | no verb reaches the module; `knot` formed by 86, offered to 0 (no effect) | 4 | RC3, RC5 | DESIGN (B35 unbuilt) |
| World's motion | triggers, tensions, spell draw, deaths, hunger thinning all at control **(trace)** | n/a | RC2, RC5 | DATA + DESIGN |

## 2. Scoping against v14

### 2.1 Each root cause

| # | scoped? | where | does the gate observe the realm start? |
|---|---|---|---|
| RC1 | **In part.** The mechanism exists (B48/B49); "a new verb class joins by one roster row" (§16.3). Rows owed: `heir` (B43.07, landed), need rows (B11F1.08), `lead` (B26.18), `larder → requisition` (B51.17), warrant (landed), `forgive` sign (B28.05), hostile signs (B45.05) | per lane | Mostly no (below). **No row is scoped for `accept`, `found`/`build`/`work`, `dispatch`, `retain`, `fight`, `tend`, `exchange`, army verbs**; §8.5 concedes "verbs with neither an occasion nor a sign (`fight`, `found`, `sabotage`, `retain`)" |
| RC2 | **Scoped, late.** B98-dials: 67 BUILD flips, 20 BLOCKED (heading census), at wave W23, gated on everything | B98 | Flips do read the realm; the conflict with "nothing ships off" is Opus's decision 6 |
| RC3 | **Half.** Armies B22.33; deaths B37.10; heir B43.07; thread B35. `determine`/`speak` (H-944): **UNSCOPED as a build**; `arrest`, `interrogate`, `construe` wait on H-951 rulings; a fought field is §16.9 (1) "will not fix" | | B22.33, B35.07 yes; B37.10 no |
| RC4 | **In part.** `tie` B98.47; `transfer` B11F1.09; `revoke` B32.14; `open_case` B28.36, B51.20. `move` (2 of 82), `surveil`, `interview`: **UNSCOPED** (v14 marks `move` closed by B48/B49) | | B28.36 yes; others no |
| RC5 | **In part.** `fold_*` B27.28/B33.51 (held on H-944); covenant in-force B28.09; coherence B35.10. Overwhelming band, retreat, weather Event: **UNSCOPED** | | n/a |
| RC6 | **UNSCOPED.** §16.3 failure mode (b), "a tie by count: not repaired at the draw … a design call, not pre-built"; failure mode (a), the `oblige` flood, rests on B49.03 and "no roster row for `oblige`" | | WT-7 ("`oblige` not above control; red is STOP") is the only watch, and it reads red on the one-seed control |

### 2.2 Each subsystem break

Gate depth: **FIRES** = the position's own gate reads the shipped realm; **EXECUTES** = pytest on a hand-built world and/or "hash moved".

| # | break | v14 position (one line of its gate) | gate depth | verdict |
|---|---|---|---|---|
| 1 | duel: `accept` never chosen | B28.07: `pytest test_vm_s1_d_grievance.py -k "spent or second_accept"` (it stops a *second* accept) | EXECUTES | **UNSCOPED** as a start; passes while `accept` stays at 0 |
| 2 | own-motive `fight` | B37.13/.14 at control ("`enmity_floor` unreachable … no `fight` forms"); flip B98.50, "more than zero across the eight seeds" | FIRES, at W23 | scoped, late |
| 3 | `capture`, `arrest` | B37.14 (control); B48 WT-4 records "no draw attempts it"; B51.21 `pytest test_strife_reach.py` | EXECUTES | `capture` scoped late; `arrest` **UNSCOPED** (H-951 (a)) |
| 4 | wounds heal | B37p.05: seeds 0-2, two seasons, upward band crossings "quoted"; B37p.04 stops on "count 0" | FIRES (reading) | scoped, sound |
| 5 | flee | none | | **UNSCOPED** (a design call) |
| 6 | armies exist | B22.33: `aperture 2 s`, s = 0, 1, 2 → `army.recruited`, `army.formed`, `army.assigned` out of the never-emitted list | FIRES | scoped, sound |
| 7 | army verbs chosen | B22.23/.34 un-withhold; B22.34: `order.marshaled` out of the never-emitted list | FIRES | scoped; **no owner if they form and score 0** (uncelled, no row; B22.33's falsifier only says "the missing piece is the march candidate") |
| 8 | a field is fought | §16.9 (1): "cannot be moved by the plan alone … cast" | | **UNSCOPED** by declaration |
| 9 | the loser retreats | none (`may_muster`, `state/gate.py:1249-1256` **(trace)**) | | **UNSCOPED** |
| 10 | `determine`, `speak` form | B28.31 READING (`determine` executed above 0, pooled); suppliers B28.04 (`aperture 2 0` → `petition.carried`), B28.36 (`open_case` attempted above 0 in 2 of 3 seeds), B50.02, B51.20 (design; "its build is not scheduled") | FIRES, as readings | **UNSCOPED** as a build; no position owns "a matter is docketed for someone who will take it" |
| 11 | a verdict binds | B27.26, built and falsified, held on #10 | | scoped, blocked |
| 12 | `found`, `build`, `work` chosen | B12c's batch gate read them on `aperture 2 --seeds 0 1 2` and **failed**; the batch closed part-finished with .10, .17, .99 left | FIRES (unmet) | **UNSCOPED** now |
| 13 | `transfer`, `migrate` execute | B11F1.08-.10: pytest `-k`, "hash moved (declared)" | EXECUTES | scoped; start read only at HZ-B |
| 14 | `exchange` | B28.14 DESIGN-FIRST; gate "an accepted offer with a stores term is followed by one `exchange.made`" in a scene test | EXECUTES | scoped; passes with no computed `offer` |
| 15 | the village starves | B98.31, hunger set decided on HZ-B's log | FIRES, late | scoped |
| 16 | obey and defy alike | none | | **UNSCOPED** (Opus decision 4) |
| 17 | `requisition` | B51.17: `pytest test_authority_occasions.py`; "HASH READING … equal" | EXECUTES | scoped; **premise stale** (issue 6); last batch but one of the WR lane |
| 18 | `dispatch` | B43.04 READING; §8.5 "no occasion today" | | **UNSCOPED** |
| 19 | succession, deposition | `heir` row landed (B43.07); B37.10: DEATH CENSUS rows "**(if any)**" | EXECUTES | scoped; B37.10 passes with zero deaths |
| 20 | fear and scars | B98.08 (three arms on HZ-A's log; `scar_weight_shift` stays 0), B98.15 | FIRES, late | scoped; `confliction_weight` no holder |
| 21 | Overwhelming = Success | none | | **UNSCOPED** |
| 22 | presence refusals (`surveil`, `interview`, `move`) | `tie` B98.47 only | | **UNSCOPED** but for `tie` |
| 23 | threadwork reach | B35.10; B35.07: `aperture 2 --seeds 0 1 2` → `thread_read` formed, attempted, executed | FIRES | scoped, sound (`knot`: B35.30 design-first) |
| 24 | the world's motion | B37.10, B98.28/.29/.42, B51 (every dial "at control … every flip is B98's") | EXECUTES, then B98 | scoped, late |

**14 scoped (2, 3-capture, 4, 6, 7, 11, 13, 14, 15, 17, 19, 20, 23, 24); 10 UNSCOPED (1, 5, 8, 9, 10, 12, 16, 18, 21, 22).** Sound as written (gate text read): B22.33, B22.34, B35.07, B37p.04/.05, B28.04, B28.05, B28.36, B98.50. Positions whose gate can pass while the subsystem never starts (§0.1 pt 2): B28.07, B28.14, B11F1.08, .09, .10, B26.12, B26.18, B37.10, B37.13, B37.14, B43.08 to .10 ("movers, hand-built-gated", §16.6), B22.37, B51.04, .11, .17, .21.

### 2.3 The occasion mechanism against its purpose

**Fixed** (survey_gameplay §2, pre-B48 control at `b9bfa3800^`, one seed): `establish` 0 → 14 attempts, `confer` 0 → 11, `convene` 0 → 2, `march` 0 → 1, `revoke` 0 → 1, `move` 0 → 82. The probe confirms the mechanism: `establish` and `confer` carry occasion +9.0 and sit first.

**Not fixed, and why:**
- `requisition`: no row; `petition_held`'s comment excludes it on purpose (`rosters.yaml:5221-5223`); B51.17 sits after B38.
- `dispatch`, `retain`, `found`, `build`, `work`: no row; `found` sits on the same slate as an `establish` paid +9.0.
- `accept`: no row, and a negative duty price.
- `fight`: its contexts never arise (RC3); a term cannot lift an unformed candidate, nor can it for `determine`, `speak`, `succeed`, `arrest`.
- Army verbs: withheld before scoring (`options.py:186`).
- `move`: now chosen, 2 of 82 execute (RC4).
- **Cost:** `oblige` rose from 24% to 48% of acts and total acts fell 1,352 → 1,063 **(trace)**; WT-7's bar reads breached on this one-seed control, which also spans earlier merges.

## 3. Issues

| # | issue | evidence | severity | registered? |
|---|---|---|---|---|
| 1 | **The item-gate rule certifies EXECUTES.** Realm starts are read only at horizons | v14 §8.3, §16.5; §2.2 above: 4 of 14 scoped breaks have a FIRES gate where they are built, 3 more only at B98 | blocks | no (the rule is the plan's) |
| 2 | **Built at control, flipped at B98 (W23).** B37.13/.14, all of B51, B22's flips, B26.18, B11F1.08 ship inert until the last batch but one | part 32 `:46`; v14 part 4 "DIALS AT CONTROL"; B98 census 67/20 | blocks | 00_ADDRESS §8 item 6 |
| 3 | **`oblige` takes half the realm's scenes at a worth of 0.03.** About 30 instances on a median slate of 60; median top 1.97, p10 0.04, so count decides; share 24% → 48% across B48/B49 **(trace)**, WT-7's STOP bar | probe; §16.3 (a), (b) | blocks (half the scenes) | plan names it as watched, not repaired; register no |
| 4 | A lost `oblige` is retried (`duty.refused` in `emits` and `emits_on_refusal`): 40 of 257 acts | probe; `driver.py:376-389` | cosmetic to degrades | no (`grep -c duty.refused hole_register.yaml` = 0) |
| 5 | **H-944 has no owner, and B27 ↔ B28 are circular.** B27's held positions wait on `determine` forming; the suppliers (B28.04, B28.36) sit in B28, whose reading B28.31 depends on "Batch B27 (`determine` executing)"; B50 gates on both | `hole_register.yaml:9404`; part 35_cont `:274`; v14 part 3 `:16-18`; `grep -l H-944 workplans/` empty | blocks | row yes, carrier no |
| 6 | **Stale premise: `occasion_steps` ships 4.5, not 0.** B51's head says "the shipped `occasion_steps` 0.0 … every new row is inert", HASH EQUAL, RE-PIN none; B26.18 and B11F1.08 say "EQUAL at `occasion_steps` 0" | `fixtures.py:1700`; v14 part 4 "DIALS AT CONTROL" | degrades (B51.17 will move a hash the batch calls equal) | no |
| 7 | **B12c's realm gate failed and has no successor.** `found`/`build`/`work` are in no remaining position | part 28 `:17`, `:22` | blocks settlements building | H-166, no batch cites it |
| 8 | **`accept` is priced and never paid**, and the duel is the peacetime route to `fight` under ED-IN-0337 | `choose.py:534-541`; probe 302/303 | blocks personal combat | no |
| 9 | **Mass battle has no authored starting condition.** 0 armies; hostility and defenders are "cast, Jordan's" with no drafted position | §16.9 (1); §8.5 R-04.c4 | blocks | WAR-001, WAR-006 (evidence ids) |
| 10 | **B37.10's gate passes with zero deaths** ("if any") | part 32 `:272` | degrades | no |
| 11 | **HZ-B has no carrier and no bar** (`[ASSUMPTION: its carrier]`, "read, not promised") | v14 §8.3, §8.5 MR-2 | degrades | no |
| 12 | **The trace's "holder" column over-credits.** `accept` → B28.07, `determine` → B32.24 ("forms *only* on a party before the bench", a narrowing) and B44.02 (an instrument's verb set): none starts the verb. "WAITING 43, no holder 0" overstates coverage | positions opened | degrades the deletion and waiting lists | no |
| 13 | `dispatch` has no occasion and no design for one | §8.5 | degrades | plan, conceded |
| 14 | Formation is laxer than admission: `move` 41 `travel.blocked` + 39 failed of 82 **(trace)** | trace_verbs | degrades | H-545/H-168, marked closed |

Checked and sound: B48/B49's term composes as §16.3 says (`choose.py:624-645`); `resolvable_verbs` excludes only `knot`; `forgive`'s −8.0 has its fix in B28.05.

## 4. Plan to resolve all

Amendments to existing positions; a new position only where nothing owns the fact. Every mover is declared and **re-recorded once, at B99 (v14 P15)**. Lanes are named by `python tools/tests_for_diff.py`; the marker below is the expected one. FIRES falsifier form, reused from B22.33 and B28.36: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`, attempted and executed above 0 in at least 2 of 3 seeds, with the named control arm.

| step | amendment | closes | owner | realm falsifier (control) | hash | lane |
|---|---|---|---|---|---|---|
| **S0** | v14 §8.3 "An item": a position whose ADVANCES names a verb or mechanism *starting* gains the FIRES line; its flip lands in the same position (B98 keeps values only). No new instrument | issues 1, 2 | the plan head | n/a (plan text) | none | none |
| **S1** | B45 +1 (IN), B43.04's shape: a READING of what fans `oblige` to 30 candidates a slate (its class is `Office`), then at most one edit at the owner: B49.02's precedent, a `narrows:` row so `oblige` forms only on a named occasion (which occasion is content, drafted). With it, `duty.refused` leaves `emits_on_refusal` (as `bond.refused` for `tie`) [ENTRY: its other readers]. A per-opportunity draw stays a design call (§16.3 (b)) | RC6, issues 3, 4 | `options.py::_opening_set` (`OCCASION_NARROWS`, `:315`); `verb_table.yaml` | `oblige` share of acts at or below the pre-B48 24% and distinct verbs attempted above today's 36 of 72, 2 of 3 seeds (control: parent sha) | MOVER | `-m in_season` |
| **S2** | B45.05 widened (it already drafts signs): rows `challenge → accept`, `works → found, build, work`; **B51.17 moved to here** (its DEPENDS ON is all EXISTS-IN-TREE); a drafted cell for `tend`, `retain` (D-8: a sign where regard carries it). Content, `[ASSUMPTION; Jordan to correct]` | RC1; breaks 1, 12, 17; issues 7, 8 | `rosters.yaml: occasion_answers` (append) | each verb attempted and executed above 0 in 2 of 3 seeds (control: `occasion_steps` 0 arm); WT-7 re-read | MOVER | `-m in_season`, `-m se_season` |
| **S3** | B28 (SC): its gate on B27 reads "B27 at its partial close, naming the held positions"; B28.31 becomes the batch gate (`determine` formed and executed above 0, pooled); a row `matter → speak, determine`; H-944's `cite:` names B28.04 + B28.36 as its carrier; B27.13/.18/.26/.28 un-hold after it | RC3; break 10, 11; issue 5 | `effects_information.py::_eff_carry`, `_eff_open_case`; roster | `petition.carried`, `case.opened`, `matter.determined` each above 0 in 2 of 3 seeds (control: B28's open sha) | MOVER | `-m sc_season` |
| **S4** | B28.07 gains the FIRES line (`accept.declared` above 0, then a duel ending); B42.09 to .12 unchanged | break 1 | B28.07 | as stated (control: S2's row removed) | MOVER | `-m sc_season`, `-m pc_season` |
| **S5** | B22 (MB): B22.33/.34 as written; +1 line in B22.21/.26: the army verbs' cells or a `war_field` row, so B22.33's falsifier has an owner; B22.29 ("one owner says who defends") also admits a routed cross-faction defender to `_withdrawal`, or `field_aftermath` and `_withdrawal` are deleted (Opus's list) | breaks 6, 7, 9 | `seam/wrappers/mass_battle.py`, `state/gate.py::may_muster` | B22.33's gate; retreat: a planted `march` on the shipped realm (`_dispatch_realm`), a `Won` field re-homes at least one defender (control: `field_aftermath: off`) | MOVER | `-m mb_season` |
| **S6** | B43.08 widened under D-19 (drafted values): one landed faction hostile to one reachable neighbour, and members resident at the defended settlements; listed for Jordan | break 8; issue 9 | cast data | `war.declared` and `field.won + field.lost` above 0 in 2 of 3 seeds at 4 seasons (control: parent) | MOVER | `-m fa_season`, `-m mb_season` |
| **S7** | B11F1.08-.10 gain the FIRES line (`transfer.made`, `travel.moved` by a cohort); +1 READING, B43.04's shape: which clause refuses `move`'s 80 of 82, then at most one edit at the owner | breaks 13, 22; issue 14 | `options.py` formation; `effects_migration.py` | executed share of `move` attempts above the 2 of 82 (control: parent) | MOVER | `-m se_season` |
| **S8** | B37 (IN): B37.10's gate reads `person.died` above 0 across seeds 0-2 at 4 seasons (control: `illness_rate` 0); B37.13/.14 ship `enmity_floor` in the realm's band by B98.50's own rule, moved into B37 | breaks 2, 3, 19, 24; issue 10 | `fixtures.py` | B98.50's band; `succession.claimed` above 0 after a holder's death | MOVER | `-m in_season` |
| **S9** | B51: correct the head (4.5 shipped; rows are movers; the re-pin is B99's); each dial ships at its drafted value with a FIRES line | issue 6; break 24 | v14 part 4 | per position | MOVER | `-m wr_season`, `-m fa_season` |
| **S10** | B26 +1 READING then edit: the Overwhelming band's product, or the band cut from the inquiry rows; `surveil`'s presence refusals read with it | breaks 21, 22 | `modules/fieldwork/find.py`, `look_reads` | an Overwhelming find differs from a Success find at n ≥ 200 (control: the band map before) | MOVER | `-m fi_season` |
| **S11** | HZ-B gets a named carrier (the last of S3 to S8 to close) and bars equal to those steps' falsifiers | issue 11 | v14 §8.3 | n/a | none | none |

**Order.** S0 (plan text). S1 then S2, serial on the IN hot files (§8.4 items 1, 3) and before any other step is *read*: both change every slate. Then, lane-disjoint and parallel (§8.2; roster appends "keep both rows"): S3+S4 (SC) ‖ S5 (MB) ‖ S6 (FA) ‖ S7 (SE) ‖ S10 (FI). S8 after B45 and B47 (IN's lane order); S9 after B38 (unchanged edge); S11 before HZ-B; B98's residue, HZ-C and B99 last.

**What the realm does after each, in plain words.** S1: people stop spending half their season pressing duties on one another for no reason, so their five scenes reach other things. S2: a challenged man answers; a holder with an unbuilt works builds it; a ruler who knows a full larder levies it. S3+S4: a petition reaches a room, a case opens, a judge rules; a challenge becomes a duel with a wound or a yielding. S5+S6: lords raise and order armies, a war is declared against a neighbour who has defenders, a field is fought and the beaten side leaves. S7: grain moves to a short town and people who set out arrive. S8: people die and heirs claim; a man with a grievance and hatred may attack. S9: grievance toward a holder becomes petitions and gatherings. S10: an exceptional inquiry finds more than a good one.

**Not planned:** flee (two defensible games: Jordan's); `construe`, `interrogate`, `arrest` (H-951 rulings); `knot` (B35.30); `dispatch` (one question for Jordan: what occasions a dispatch).

**Dependencies on Opus's record** (`decisions.md` did not exist when this was written; not read): (a) the repair batch and green baseline precede S1; (b) the deletion list decides S5's `_withdrawal`, `confliction_weight` and the `fold_*` keys (S3 gives 23 of them a reader's precondition); (c) build-or-delete of WAITING items decides `knot`, `construe`, `interrogate`; (d) obey/defy scoring (break 16) is its decision, and S2's rows must be read after it; (e) `choice_temperature` 0.1 interacts with S1 and issue 3: re-read both after it; (f) "v14 ships on" is S0's second clause, S8 and S9; (g) pin groups: this plan assumes P15, one re-pin at B99.

## 5. Caveats

- Every count is seed 0. The probe is one run of 2 seasons; RC1's per-verb positions are best cases, not rates. [CONFIDENCE: high on the mechanism, medium on which verbs S2's rows will lift]
- I did not open `oblige`'s formation, so what fans it is S1's reading, not my finding; nor every reader of `emits_on_refusal` (S1 may move `aperture`'s "refused" counts and B49.05's refusal memory). The 24% → 48% rise is the trace's one-seed control and spans merges besides B48/B49. [CONFIDENCE: medium]
- I did not open `resolve.py:299` (`own` always true), `gate.py:1249` (`may_muster`), the `move` refusal site, or `modules/fieldwork/find.py`; those rows rest on the premise-checks.
- Plan positions were read at their INSTRUCTION, FALSIFIER and GATE lines, truncated; a FIRES clause past the cut would change a verdict. B22.32, B50.02, B27's +5 inserts and B38 were not opened.
- "14 scoped, 10 UNSCOPED" depends on how the breaks are cut; #7 and #10 are split verdicts.
- S6 drafts cast content the plan reserves to Jordan; it is offered under D-19's drafted-values rule, not as a ruling.
- Every falsifier here is a count above zero, not a balance claim (CLAUDE.md §7: no campaign instrument).
