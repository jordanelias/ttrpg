"""Edits to S-R05 .. S-R09 and §5."""
import lib
from lib import rep, app, ins_after, land

# ======================= S-R05 =======================
C = '§4 S-R05'
rep('H179,H175', "**Row today:** not met (R-05.a, .b, .c `unread`; v14 §8.5 read 21 / 19 / 21 of 70 built out). **Outcome:** every row of the verb table executes in a seeded realm or is gone; threadwork reaches a season; dead settings, fields and code are deleted with their `FORK:` rows.",
    "**Row today:** not met (R-05.a, .b, .c `unread`; built out reads 20 of 72 at seed 0 and 18 of 72 at seed 1, two seasons, `a5271c2`; v14 §8.5's 21 / 19 / 21 of 70 is not reproduced) [from H175]. **Outcome:** every row of the verb table not HELD executes in a seeded realm or is gone; dead settings, fields and code are deleted with their `FORK:` rows. (v15's 'threadwork reaches a season' is struck: threadwork is left dead for now, Jordan; its rows are HELD, §7 C1 [from H179].)", C)
rep('H178,H175,H186,H179', "**Realm falsifiers.** At S-R05's close, every row of §2 executed in 2 of 3 at 4 seasons, or deleted; R-05.a (`corpus_run --seasons 2`), R-05.b and .c (`aperture 2 --seeds 0 1 2`) re-run. Thread: `thread_read` formed, attempted and executed in 2 of 3 (B35.07's gate; control: parent sha, formed 4 attempted 0); `coherence.changed` above 0 (control: parent sha). The deletion group (S-R05.01 to .04) is a declared READING, not a re-record: its PR body quotes the seed-0 hash before and after (an encoding move), tallies equal and the executed-verb list unchanged at seed 0, two seasons (control: the parent sha's tallies); the re-record is S-R05's close (§1.3 (c)).",
    "**Realm falsifiers.** At S-R05's close, every row of §2 neither LIVE nor HELD executed in 2 of 3 at 4 seasons, or deleted; a LIVE row is read by its owning position's line and is not deleted [from H178]; R-05.a (`corpus_run --seasons 2`), R-05.b and .c (`aperture 2 --seeds 0 1 2`) re-run, R-05.b read per verb as executed (its count of rows 'built out' reads a built row that never executes as built) [from H175]. (v15's thread falsifier and `coherence.changed` are struck: `coherence.changed` has no emitter, and threadwork is HELD [from H179].) The deletion group (S-R05.01 to .04) is a declared READING, not a re-record: its PR body quotes the seed-0 hash before and after (an encoding move), tallies equal and the executed-verb list unchanged at **seeds 0, 1, 2**, two seasons (a setting read only in another seed's events, such as `field_morale_loyalty_gain` when a field fights, is invisible at seed 0) (control: the parent sha's tallies) [from H186]; the re-record is S-R05's close (§1.3 (c)).", C)
rep('H179', "**Also moves:** R-04 (the deletions shrink every slate); R-06, R-07 (B35.08, .09, .13, .25 make thread claims witnessable).",
    "**Also moves:** R-04 (the deletions shrink every slate).", C)
rep('H179', "- `R05.thread` · WR · `threadwork`, `wr_season` · write set §1.4.11 (main: `modules/threadwork/`, new: B35.05 moves the oracle there; the thread rows of `verb_table.yaml` and `rosters.yaml`; `Person.coherence`'s one writer) · MOVER (encoding and behaviour) · any.",
    "- `R05.thread` · **HELD** (threadwork is left dead for now, Jordan; hold or delete is his, §7 C1): not opened, not counted live, not claimed; its rows below are kept so a ruling can act on them [from H179].", C)
app('H184,H187', "`telling_privacy` (with `Claim.visibility`'s arm and `confidence.broken`), `fault_step`, `record_concluders`",
    "`rival_gain` leaves this list (B98.16 keeps it on: one key, one owner) [H187]; 7 of the 11 are read at their control value (zero weight is not no reader), four have no live reader, and D2's roster gain is added [H184]", C + ' S-R05.01')
rep('H187', "`intent_disclosure`, `rival_gain`, `telling_privacy`", "`intent_disclosure`, `telling_privacy`", C)
rep('H187', "| S-R05.01 | delete 11 settings:", "| S-R05.01 | delete 10 settings:", C)
rep('H185', "`Proposition.support`, `Act.reads`, the `record.staged` and `tenure.graded` emits; `Rung.dates/sites/records` with an A-97 node citing `ED-IN-0409` (5), listed for overrule; `Act.changes`, `.contests`, `.stratum` only if `04` §B.9 does not list them |",
    "`Proposition.support`, `Act.reads`, the `record.staged` and `tenure.graded` emits; `Rung.dates/sites/records` with an A-97 node citing `ED-IN-0409` (5), listed for overrule (they need a Layer-1 edit, and `04` §B.3 is not edited to match the code, CLAUDE.md §0.05); `Act.contests`, `.stratum` only if `04` §B.9 does not list them. [from H185] `Act.changes` is struck: it is read (`resolve.py:925`, `effects_economy.py:91`) |", C)
app('H181,H049', "**less `foreign_kinds`** (B36.17 reads it); exact-file `FORK:` rows",
    "the 'two report functions' are three callerless functions, named: `tenure_kinds_without_an_opener`, `rows_without_a_producer`, `assume_partition_row`; `stubwire`, `BandExtension`, `effective_ob` and the degree-sweep builders are listed with their tests and anchors [H181]; `removal_arm` is deleted after R01.readers merges (it is test-called only) [H049]", C + ' S-R05.03')
app('H183', "the 13 process-only blocking validators read once against their `role:` lines",
    "the list is named in the PR body; it holds at most nine, since the freshness, naming, design-prose-quarantine and ED-citation gates (which stay) were counted in v15's 13", C + ' S-R05.04')
rep('H180', "| S-R05.05 | revert B25.19, .20, .28 under P8 (built past a held STOPS IF; `tie_gain` inert); `tie` then faces §2's test | del | the reverted commits | D3 (e) |",
    "| S-R05.05 | **HELD with threadwork** [from H180]: revert B25.19, .20, .28 under P8 (built past a held STOPS IF; `tie_gain` inert). Held because B25.19 is the `tie / knot` split that B35.09, .24, .28, .30 build on, and the three items name no separable commit (they sit inside the squash `81e3897`; `git log --grep=B25.19` finds only it), so 'the reverted commits' names no git object; if it proceeds after the ruling it is written as an edit, not a `git revert` | del | `verb_table.yaml` (`tie`), `data/fixtures.py` (`tie_gain`) | D3 (e) |", C)
app('H173,H186', "`ED-IN-0409` (5) cited as R-05.b's ruling",
    "read after the R04 and S-R08 positions that own the formed-but-never-attempted rows (36 of 72 never attempted at seed 0, 2 seasons) [H173]; every reading at seeds 0, 1, 2, never seed 0 alone [H186]", C + ' S-R05.06')
# held rows
rep('H179', "| B35.01 to .20, .22 to .30 | the thread ground's", "| B35.01 to .20, .22 to .30 | **HELD** (§7 C1) [from H179]: the thread ground's", C)
rep('H179', "| B36.10, B98.21, .63 to .66 | `thread_read` aimed at a place;", "| B36.10, B98.21, .63 to .66 | **HELD** (§7 C1): `thread_read` aimed at a place;", C)

# ======================= S-R06 =======================
C = '§4 S-R06'
rep('H027,H195', "scruple refusals above 0 in 2 of 3 (control: `refusal_axis` at control, 0); ARC-47's beats met on the realm (B39.37; control: the starved-of-news arm, beats unmet).",
    "scruple refusals above 0 in 2 of 3, read through `Scene.forgone` in the trace or a refusal Event emitted under B98.88 (a refusal leaves no Event today) (control: `refusal_axis` at control, 0) [from H195]; `conviction.moved` above 0 in 2 of 3 at 4 seasons, a 0 reverting B98.12 (control: parent sha) [from H027]; ARC-47's beats met on the realm (B39.37; control: the starved-of-news arm, beats unmet); R-06.e's 'n of n' read after S-R06.ch.04 (83 of 86 hold a vector today, seeds 0 to 2) [from H190].", C)
land('H190', C)
rep('H053', "**Also moves:** R-08.a (B45.01's cells; the tie measure is S-R08's); R-02.",
    "**Also moves:** R-08.a (B45.01's cells; the tie measure is S-R08's; S-R06.ch.04 owns the zero ties) [from H219]; R-02. Moved by R02.ch: R-06's aims (B98.14) [from H053].", C)
land('H219', C)
rep('H199,H198', "hot keys `rosters.yaml` `tables.alignment` cells; `Fixtures` `held_reading`, `refusal_axis`, `scruple_temper`, goal-lean settings;",
    "hot keys `rosters.yaml` `tables.alignment` cells; `Fixtures` `held_reading` (created by B38.03; absent today), `refusal_axis`, `scruple_temperature` (v15 wrote `scruple_temper`, which does not exist; `fixtures.py:1040`, H-475, ships 0.0) [from H199];", C)
rep('H198', "(`goals.yaml` `axis:`, `cases/exercises/ARC-47.yaml` (exists; B39.37 edits it), the R-06 block of `requirements.yaml`, `npcs.yaml` manner keys)",
    "(`goals.yaml` `axis:`, `cases/exercises/ARC-47.yaml` (exists; B39.37 edits it), the R-06 block of `requirements.yaml`, `references/npc_registry.yaml` `manner:` keys)", C)
rep(None, "· MOVER · any; closer.\n**Pin boundary:** the union at S-R06's close", "· MOVER · after R02.ch, R04.c1 and R01.readers; before R07.ch (§1.4.3); closer.\n**Pin boundary:** the union at S-R06's close", C)
app('H192', "the five uncelled verbs get alignment cells; `declare`, `march`, `retain` re-read",
    "it clears `conceal`, `train`, `interview` (191 candidates); R-06.a's 'all nonzero' needs the rest named (1,018 of 4,330 candidates carry 0) or its conjunct reworded by S-R06's closer", C + ' B45.01')
rep('H053,H027,H194', "| B98.12, .14, .88 | the crisis of faith drawn at a calibrated obstacle; a goal leans on its own question; a man will not do what he holds wrong, and gives way by a draw |",
    "| B98.12, .88 | the crisis of faith drawn at a calibrated obstacle (its gate test does not exist: 5 tests, not six; after R02.ch) [from H027]; a man will not do what he holds wrong, and gives way by a draw: B98.88 restates what it adds (46 of 46 cast already refuse `forge`, `construe`, `evade / defy`), names B45.01's 0.4/0.6 as drafted values, not refusals, and emits the refusal its line reads [from H194]. (B98.14 moved to R02.ch [from H053].) |", C)
rep(None, "`FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.12`, `#B98.14`; `FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont2.md#B98.88` |",
    "`FORK:81e389745:workplans/valoria_master_workplan_v12_part44.md#B98.12`; `FORK:81e389745:workplans/valoria_master_workplan_v12_part44_cont2.md#B98.88` |", C)
app('H189,H197', "one owner of a person's affiliations; a person holds what he stands for; a faction's poles read by the conviction term; the goal rows' `axis:` drafted",
    "B38.03: 'held' means stands-for for credit and strain, and which affiliations count is re-read (5 are religious; 20 of 46 stand for nothing); `held_reading` is created here [H189]; B38.14 edits the existing owner `FACTION_CREED = roster_map('factions','creed')`, not a second [H197]; B38.03's `DEPENDS ON` B38.02 is placed in R01.readers (§6.1)", C + ' B38 row')
app('H196', "ARC-47 on the realm: her resolve armed by news, starved of it, armed by a lie",
    "owns the followable arc (12 of 86 complete want-act-write, 1 cites it: `fable_rewrite.md` §D, not re-run); after R04.c1's B39.12", C + ' B39.37')
rep('H198', "| S-R06.01 | BA1's held manner rows drafted and shipped `[ASSUMPTION; Jordan to correct]` | `npcs.yaml` |",
    "| S-R06.01 | BA1's held manner rows drafted and shipped `[ASSUMPTION; Jordan to correct]` (owner re-pointed: `npcs.yaml` has no manner key) [from H198] | `references/npc_registry.yaml` |", C)
ins_after('H193,H190', "| S-R06.02 | the PC tradition content",
    "| S-R06.ch.03 | `decision_spread`'s common set taken per stratum (cast, cohorts), its size printed beside distinct tops, one failing-arm test under `--control` (R-06.d's control sits inside noise on a common set of 2 today; the recorded 261 of 516 no longer matches) [from H193] | `harness/decision_spread.py` | PR #685 W6, D7 |\n"
    "| S-R06.ch.04 | the three vectorless guard cohorts get a projected vector or leave the pursuit chooser (today they choose by the dice: all 11 zero-tied slates of 305, each picking `oblige`; R-06.e reads 83 of 86, not n of n) [from H190, H219] | `boot/realm.py::seat_cohorts` | this row (findings R-S-R06-3, -4; R-S-R08-6) |", C)

# ======================= S-R07 =======================
C = '§4 S-R07'
rep('H200', "**Outcome:** regard moves in a realm (`stance.moved` is 0 today, so the regard that leads four picks in five is fixed at build): a beaten rival and a survivor hold a grudge,",
    "**Outcome:** regard moves in a realm for reasons a reader can name (regard is computed when read, and 769 of 7,310 pairs already move; v15's 'fixed at build' was false [from H200]): a beaten rival and a survivor hold a grudge,", C)
rep('H200,H144,H207,H208', "**Realm falsifiers.** `stance.moved` above 0 in 2 of 3 (control: the regard writers at control, 0 as today); R-07.c at 4 seasons in 2 of 3 after S-R04 closes (losers' stance receipts above 0; control: parent sha, no field); `said_choices` above 1 and a told claim that differs from the teller's own in 2 of 3 (control: `said_choices` 1).",
    "**Realm falsifiers.** Read through T0.04's regard reader (`RegardParts` per pair, season against season), not `stance.moved` (declared only by `forgive`) [from H200]: on the pairs each owner touches, regard moves in 2 of 3 beside its control: a beaten rival toward the victor (B32.33, B23.18), a survivor (S-R07.02), kin harm (B37p.02), an unmet due (B38.07), a sentence's hearers (B98.48), a distrusted teller (B98.16), a notice drawn (B98.18) [from H208]; R-07.c at 4 seasons in 2 of 3 after S-R04 closes (the losers' regard toward the victor; control: parent sha, no field) [from H144]; a teller's choice read in events (`said_choices` is a setting, not an observation) and a told claim that differs from the teller's own, in 2 of 3 (control: `said_choices` 1) [from H207].", C)
rep('H211,H099', "functions: `person_q.py` (`dues_unmet`, `regard`, `_bond`), `effects_governance.py::_eff_succeed` (shared file with c2, c3: distinct function),",
    "functions: `person_q.py` (`dues_unmet`, `regard`, `_bond`), `effects_governance.py::_eff_succeed` (the same function as c2's B37p.03: c2 merges first) [from H099],", C)
rep('H211', "hot keys `Fixtures` `dues_valence`, `stance_scale`, `kin_bond`;", "hot keys `Fixtures` `dues_valence`, `stance_scale`, `kin_bond`, `deed_counterparty`, `rival_gain`, `stance_polarity`, `sentence_gain` [from H211];", C)
rep(None, "· MOVER · after S-R08 and R01.motion (B38.07 reads B38.04); closer, closing after S-R04 closes.",
    "· MOVER · last of the train: after R01.motion (B38.07 reads B38.04), R04.c2, c2d, c3, c4w and R06.ch (§1.4.3); closer, closing after S-R04 closes.", C)
app('H201', "a landed claim leaves its beaten rivals a grudge; the loser's grudge names the victor",
    "B32.33 owns contest aftermath (succession, duel, argument, case and election leave no mark today; only the lost-field fold writes a grudge); after c2's B32.14 and c2d's deaths", C + ' B32.33')
app('H203', "a lapsed due lowers regard for the believed holder, on",
    "B38.07 builds `dues_unmet` and its valence (an unmet due has no code today: `term.matured` carries no alignment cell); B98.71 and B38.04 read it", C + ' B38.07')
app('H144', "R-07.c's `argv` read at 4 seasons, 2 of 3 (one season today)",
    "its counter reads the loser's regard toward the victor through T0.04", C + ' S-R07.01')
app('H202', "the `_bond` ruling it needs is held for Jordan (§7)", "carried unchanged (§7 C8); the survivor's grudge reads near nil today (fight-caused regard about -0.07)", C + ' S-R07.02')
app('H187,H204', "a sentence moves the hearers' regard",
    "B98.16 keeps `rival_gain` (0.0 to 0.5; it leaves S-R05.01's list) [H187]; B98.48 reads nothing until S-R04.c3.01 dockets (no sentence is pronounced in the realm today): after c3 [H204]; B98.07 drops its edges to the pointer rows B98.09, .11 (§6.1)", C + ' B98.07 row')
app('H206', "a grudge pulls toward a hostile act: drafted `regard_sign` cells",
    "flips the four hostile rows (`open_case`, `surveil`, `raze`, `seize` read -50 toward the hated today, inverted, H-337)", C + ' B45.05')
rep('H098,H205', "| B37p.01, .02 | kin: a releasable `kin` kind and its edges; harm to kin weighs as harm to oneself (`kin_bond` drafted, on) | ch | `rosters.yaml`, `queries/person_q.py::_bond` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part34_cont.md#B37p.01`, `#B37p.02` |",
    "| B37p.02 | harm to kin weighs as harm to oneself: `kin_bond` drafted and on, read in `_bond` through the kin edge (one reading: the text's `_bond` edit and the card's setting are one change) [from H205]; B37p.01 moved to R04.c2 [from H098] | ch | `queries/person_q.py::_bond`, `data/fixtures.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part34_cont.md#B37p.02` |", C)
app('H207,H210', "the telling ships `unshared_first` and `seen_since_move` if not already; `self_told_floor` at its gate",
    "B98.17's line reads the teller's choice in events [H207]; B98.94 is realm-inert by its own STOPS IF (hash equal; 2 of 86 persons marked unaware): its gate restated or it is deferred at S-R07's close [H210]", C + ' B98.17 row')
app('H209', "the named teller on reach, designed first", "B44.09 owns the teller chain (99.8% of hearsay names no teller: chains {0: 9,088, 1: 20})", C + ' B44.09')

# ======================= S-R08 =======================
C = '§4 S-R08'
rep('H214', "**Outcome:** people stop spending half their season pressing duties on one another (`oblige`: 48% of acts at a worth of 0.03);",
    "**Outcome:** people stop spending half their season pressing duties on one another (`oblige`: 48% of acts; the median worth over 8,751 candidates is 0.0255) [from H214];", C)
rep('H213,H221,H222,H223,H217', "**Realm falsifiers** (control: parent sha unless named). `oblige` at or below 24% of acts (basis: the pre-B48 control reading, `evidence/2026-12-14-state-of-the-union/survey_gameplay.md:45`; 48% today); distinct verbs attempted above 36 of 72 by the noise band (basis: today's count at seed 0, `survey_gameplay.md:16`); no verb above half of chain ends (88% today, `fable_rewrite.md` §C); each new occasion row's verb attempted above 0 in 2 of 3 (control: `occasion_steps` 0; its execution is read by the owning R-04 track); B43.11: 8 spine worlds × 2 seasons, no man gives both answers (control: the reverted row, 8 of 8) and `compliance.withheld` above 0 at one seed (if 0 everywhere, defiance died: add a regard-toward-issuer term, not the twin);",
    "**Realm falsifiers** (control: parent sha unless named). `oblige`'s share of acts below a 3-seed control on today's tree by the noise band (v15's 24% bar was one seed's pre-B48 reading, `evidence/2026-12-14-state-of-the-union/survey_gameplay.md:45`; 48% today) [from H213]; distinct verbs attempted above 36 of 72 by the noise band over seeds 0 to 2 (seeds 0 and 1 both read 36) [from H221]; no verb above half of chain ends, read with `chronicle --chains --min-depth <d>` over verbs, not Event kinds (88% today, `fable_rewrite.md` §C) [from H222]; the first and third lines fall together, and the occasion-row line needs S-R08.03 [from H213]; each new occasion row's verb attempted above 0 in 2 of 3 (control: the parent sha; `occasion_steps` ships 4.5, not 0) [from H223]; B43.11: 8 spine worlds × 2 seasons, no man gives both answers (control: the reverted row, 8 of 8; B43.11's own edit leaves 1 of 8 at seed 5) [from H217] and `compliance.withheld` above 0 at one seed (if 0 everywhere, defiance died: add a regard-toward-issuer term, not the twin);", C)
rep('H224', "hot keys `rosters.yaml` `occasion_answers` existing rows and `steps:`; `world_q.py::questions_for` (owner); `Fixtures` `choice_temperature`, `occasion_steps`, `rival_precedence` ·",
    "hot keys `rosters.yaml` `occasion_answers` existing rows, `narrows:` rows and `steps:`; `world_q.py::questions_for` (owner); `Fixtures` `choice_temperature`, `occasion_steps`, `rival_precedence`; `modules/social_contest/roll.py::obstacle` (S-R08.05) [from H224] ·", C)
rep('H224', "(owner of `decision/options.py` `OCCASION_NARROWS`, `opening_set`; `decision/choose.py`; `decision/score_parts.py`)",
    "(owner of `decision/options.py` `OCCASION_NARROWS`, `opening_set`; `decision/choose.py`)", C)
app('H212,H216', "a READING of what fans `oblige` to about 30 candidates on a median slate of 60 (H-493)",
    "the fan comes from seat news told to everyone at build (A-32, deliberate, H-493: median 50 candidates, about 29 `oblige`), narrowed without undoing A-32 [H212]; the share freed lands on `move` (+17 points; 2 of 82 execute), which S-R04.c6.01 reads after the repair [H216]", C + ' S-R08.01')
rep('H215', "| S-R08.02 | then at most one edit at the owner so `oblige` forms only on a named occasion (B49.02's precedent) | `decision/options.py` | the same |",
    "| S-R08.02 | then at most one edit so `oblige` forms only on a named occasion (B49.02's precedent): the precedent is a `narrows:` roster row, which `options.py:315` already reads, so this is a roster edit [from H215] | `rosters.yaml` (`narrows:`) | the same |", C)
rep('H225,H148', "| S-R08.03 | occasion rows drafted: `challenge → accept`, `works → found, build, work`, `tend`, `retain` `[ASSUMPTION; Jordan to correct]` | `rosters.yaml` | G1 step 4 |",
    "| S-R08.03 | occasion rows drafted: `challenge → accept` (its effect is S-R04.c5.01's), `works → found, build, work` `[ASSUMPTION; Jordan to correct]`; `tend` and `retain`, which v15 listed as rows, are cells (`analysis_fable.md:149`) and are drafted as cells in `tables.alignment` [from H225, H148] | `rosters.yaml` | G1 step 4 |", C)
app('H223', "a ruler who knows a stocked larder is offered `requisition` on it",
    "its control is read at the shipped `occasion_steps` 4.5, not 0; a verb formed by one person cannot tell", C + ' B51.17')
app('H217', "the writ row lists `comply` only: `writ: {answered_by: [comply]}`; ledger row `ED-FA-0059`",
    "its own falsifier fails on its edit (1 of 8 spine worlds, seed 5, still gives both answers, on both arms): the second answer-former is traced before the line is written; `compliance.withheld` stays in `ED-IN-0316`'s opens list", C + ' B43.11')
app('H218,H026', "`choice_temperature` re-derived by H-96's rule on the repaired slate (replaces B52.07, R1); re-read at THE COUNT",
    "its test reads the slate share directly (`read_decisions`' common set excludes `oblige`) [H218]; the closer quotes the tie/outvoted split of `Scene.decided` (v15's 75.8% and 76% readings merged them) [H026]", C + ' S-R08.04')
rep('H224', "| S-R08.05 | H-676: `resolution-diagnostic` on the ceiling (on the sum or the score), then the ceiling where sibling rolls put it | `[ENTRY]` | D10 |",
    "| S-R08.05 | H-676: `resolution-diagnostic` on the ceiling (on the sum or the score), then the ceiling where sibling rolls put it [from H224] | `modules/social_contest/roll.py::obstacle` | D10 |", C)
app('H220', "`rival_precedence` ships `hash` (the tie order; ED-IN-0405 (1))",
    "drops its `DEPENDS ON` B47.03 (cut; `ED-IN-0405` (1) already states the reason)", C + ' B47.04')

# ======================= S-R09 =======================
C = '§4 S-R09'
rep('H226,H232,H227', "**Re-readings (they hold or read `yes` today), not falsifiers of slice work:** R-09.b (`POOLS ROLLED` prints \"two actors at different pools: yes\" on a non-combat verb), now beside its default-pool control (`cast_attributes=False`, authored capabilities stripped) run once and quoted; R-09.a, .c, .d, .e.",
    "**Re-readings (they hold or read `yes` today), not falsifiers of slice work:** R-09.b, read as two people doing the same act at different pools across a season (today one verb at one pair in one tick satisfies `POOLS ROLLED`) [from H226], beside its default-pool control (`cast_attributes=False`, authored capabilities stripped) run once and quoted; R-09.a, .c, .d, .e. The closer reads the season-scale chain with the realm line (no conjunct names a chain) [from H227]. GO.03 and GO.04's Godot side is in `valoria-game` and exempt (`ED-GO-0010`) [from H232].", C)
rep('H230,H231,H239', "B19.68's six-arm criterion met (control: the multiplier arm kept); `ceiling_form` becomes `soft` only if the calibration grid reads green at it (control: `hard`, today's).",
    "B19.68's six-arm criterion met (control: the deleted draw; v15's 'multiplier arm kept' was not real, since `unit._friction` is written at `orchestration.py:835,837` and read nowhere) [from H230]; `ceiling_form` becomes `soft` only if the calibration grid reads green at it (control: `hard`, today's); partition rows 1 and 6 green with the mirror arm, T-9 read at a fixed unit count and on the headcount path, and a FIRES line on fields fought in the realm `[GAP: its count is not given by the source; R09.mb names it at its open, with a control]` [from H231]. **The closer's Phase 1** adds the mass-battle premise sentences (as S-R04's) [from H147].", C)
rep('H239', "- `R09.mb` · MB · `mass_battle`, `mb_season` · write set §1.4.11 · MOVER (fields; a reading, re-recorded by S-R09's closer) · after T0 (`mb_contact.json`, FIELD_PINS); before R04.c4 (`troops.yaml`).",
    "- `R09.mb` · MB · `mass_battle`, `mb_season` · write set §1.4.11 · MOVER (fields; a reading, re-recorded by S-R09's closer) · after T0 (`mb_contact.json`, FIELD_PINS); before R04.c4 (`troops.yaml`). **Its order:** S-R09.mb.02 (`_arc_of`) first, after T0's B52.05 and .06, then .03, .04, B19.67, .68, .69; field goldens re-recorded at S-R09's close [from H239].", C)
land('H147', C)
app('H238', "the calibration read (exposure, levels, seeds); the side-wide multiplier leaves (six-arm table, criterion, licensed commit); the targets read last",
    "B19.67 sweeps a drafted high-ground share against S-R09.mb.04's readings, marked `[ASSUMPTION; Jordan to correct]`, recorded as #686's F-2 row with `needs_jordan: false`, listed for overrule (ladder step 4: D-19) [H238]; B19.68's control is the deleted draw, and the stale `HANDOFF_MB.md:16` pointer is fixed in S-R09.mb.02's commit [H230]", C + ' B19.67 row')
land('H230', C)
ins_after('H234,H235,H236', "| B19.67 to .69 |",
    "| S-R09.mb.02 | one reader of a contact's arc, in the struck body's frame (`_arc_of`); `_compute_atom_sides`' duplicate and `_nearest_face` deleted (frontal contact by several bodies reads as a side strike today); field-hash MOVER; after T0's B52.05, .06, before B19.67; STOPS if partition row 1 is green on the base [from H234] | mb | `modules/mass_battle/orchestration.py` | PR #686 E1, G1 |\n"
    "| S-R09.mb.03 | the envelopment shock is traced: one `trace_event('draw', kind='shock')`; the roll unchanged (EQUAL) [from H235] | mb | `modules/mass_battle/battle_loop.py` | PR #686 E2, G4 |\n"
    "| S-R09.mb.04 | terrain magnitudes read: T-9 at a fixed unit count and on the headcount path, T-7 on uphill and walled even-foot ground; no band, no tuning (#686's F5 'not graded' claim is a probe artefact) (EQUAL) [from H236] | mb | `tests/sim/gauge_mb.py` | PR #686 E3, G3 |", C)
app('H228', "if BLAKE2b proves impractical, the oracle's mix moves to SHA-256, re-recorded at the next close in its union (§1.3 (b))",
    "the fallback edits this repository's `state/draw.py` and `state/ids.py`, which every seeded hash reads: they are in R09.kernel's write set and the fallback is a MOVER of every pin", C + ' GO.04')

# ======================= §5 =======================
C = '§5'
rep('H078', "and **GO step 9**: B41's behaviour pins (B41.06, .08 to .10, .14) recorded on the count's tree;",
    "and **GO step 9**: B41's behaviour pins (B41.08 to .10, .14; B41.06's export is R04.c1's) recorded on the count's tree;", C)
rep('H078', "| B41.06, .08 to .10, .14 | the oracle pins export and its CI line; each module pinned at its own entry; the halt roster; the scenario worlds; the first behaviour pin and the exit lines | `tools/export_oracle_pins.py`, `harness/port_oracle.py` | `FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md#B41.06` … `_part29_cont.md#B41.14` |",
    "| B41.08 to .10, .14 | each module pinned at its own entry; the halt roster; the scenario worlds; the first behaviour pin and the exit lines (B41.06 moved to R04.c1) [from H078] | `harness/port_oracle.py` (R04.c1's file, read) | `FORK:81e389745:workplans/valoria_master_workplan_v12_part29.md#B41.08` … `_part29_cont.md#B41.14` |", C)
rep(None, "the open items (an unfinished flee) listed.", "the open items (an unfinished flee; the HELD threadwork rows) listed.", C)
rep(None, "| GO.11 | the Godot seat calls the GDScript engine; the pipe client and GO.07's entry point deleted if nothing else reads them |",
    "| GO.11 | the Godot seat calls the GDScript engine; the pipe client and GO.07e's entry point deleted if nothing else reads them |", C)
