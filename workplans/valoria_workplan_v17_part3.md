# Valoria workplan v17, part 3: the verbs

## Status: ADOPTED 2026-12-24 with the head, by the coordinating session (`ED-IN-0519`); not Jordan's rulings except where quoted.

Follows `workplans/valoria_workplan_v17.md` (the head), which owns the rules, the pass, the owners and the id blocks.
Where this part and the head differ, the head wins, except that a card's write set wins over the head's §5 table.

**Contents.** 1 sources and rules · 2 tracks at a glance · 3 shared functions and rows · 4 cards that can start now ·
5 cards that wait · 6 the prompts · 7 not built.

---

## 1. Sources and rules

**What is decided** is `COORD/12_verbs.md` and `COORD/20_reconciled.md`. This part adds no design. **[I]** marks a coding
choice of mine that they leave open.

| written here | is | read with, after `git fetch origin` |
|---|---|---|
| W1, K2, V5, N2, F4 and so on | a row of `12_verbs.md` (W, K, V), `20_reconciled.md` (F, N, R) or `10_decisions.md` (C, J, O; V rows too) | on `claude/ecstatic-meitner-s2rpsu`; the session's first message carries the rows |
| VD | the verb design, `562c3a578` | `git show origin/claude/friendly-cannon-gku8qu:proposals/2026-12-23-verb-design/<file>`. "Change N" is in `02_changes.md`; "VD 05, `carry`" is that verb's entry in the part numbered 05 |
| VI | the verb interrogation, `d9834fa17` | `git show origin/claude/epic-allen-o75h44:proposals/2026-12-24-verb-interrogation/<file>` |

Rules added to the head's §2:

1. **The test first,** in the file the card names, failing on today's code. A test whose assertion states the old rule is
   rewritten to the new one and named in the pull request, never loosened.
2. **A verb row edit** moves `season_registries.json`: re-derive it (`tools/export_season_registries.py --build`).
3. **A new event kind** needs a line wherever the kind it replaces is listed: `git grep -n "<old kind>"` over
   `engine/season/*.yaml`, `*/*.yaml`, `*.py` and `references/names_index.yaml`. Give each hit a decision in the pull request. A card that adds a kind may always write that kind's one row in `references/names_index.yaml`, and re-derives with `tools/export_names.py --build`.
4. **Every card here moves the season's hash** unless it says EQUAL. Name the mover; PINS re-records.
5. **`played:`** uses `python -m engine.season.harness.aperture 2 --seeds 0 1 2`. It shows whether a thing happens, not how often.
   A verb that needs an unmerged card to happen says which.
6. **Nobody tunes a weight,** no verb is renamed in code (V7), and nothing is added to `management_orders` (F7).
7. **Suites** are short as in part 2 (`fa in` is `--suite fa_season,in_season`). A card always also runs its own test file.
8. **Line numbers** are of `main` at `806545a9` and move. Function names were checked there.

**Sizes.** S: one function or a few rows. M: two to four functions. L: a day for one session.

---

## 2. Tracks at a glance

A track is one session taking its cards in the order shown. **Bold cards can be written at once.**

| track | cards in order | first merge waits on | model |
|---|---|---|---|
| REFUSE | **1** the fold refuses the impossible · 2 typed relations where a fight or a store decides · 3 whose store it is · 4 a swap asks the other side | L4, then L5's second (F12) | **1: Opus.** Rest Sonnet |
| BONDS | **1** three lost rolls get their own kind · **2** four bond effects · 3 no bond in absence · 4 peace by letter or envoy · then part 2's ACCORD | nothing | Sonnet |
| NEWS | **1** four small corrections · **2** what is worth saying · 3 an account names whom it concerns · 4 a won argument leaves its point · 5 a lie met by what one saw · 6 a lie about who did it | nothing | Sonnet |
| ORDERS | **1** a dismissal misinforms nobody · **2** seats go to persons · 3 a failed defiance, and a reading that answers · then part 4's ORD-1 | nothing | Sonnet |
| ARMY | **1** units under the ceiling · **2** two army orders · **3** the battle order is read · 4 armies at the start | nothing | Sonnet |
| WAR | **1** challenges · **2** weights, fronts · 3 sieges · 4 a march needs men · 5 capture holds someone · 6 who may declare, last | nothing | Sonnet |
| GOODS | **1** work where you stand · **2** half a measure · **3** a teacher's skill · 4 craft | nothing | Sonnet |
| COURTS | **1** the right room · 2 presence at an arrest, a questioning, a seizure, a speech · 3 the sitting, with part 2's ADJOURN · 4 the sentence follows the charge · then part 4's CRT-1, CRT-2 | REA-1 | Sonnet |
| CHOOSE | **1** liking only where it is a reason · 2 a refusal is remembered | L5's second | Sonnet |
| NOTICE | **1** no draw for the person it was done to · **2** a warrant is not an errand · 3 a watch is no blindfold · 4 a letter read on the way | L4 | Sonnet |
| OFFER | **1** not someone found absent · **2** a charge is a wrong · 3 offers that state a need · 4 an order names a place · 5 no empty speech · 6 tell, tend, exchange | L4 and L5's second | Sonnet |
| PROMPTS | **1** mend what is worn · **2** being asked · 3 to 9 the rest, one row at a time (§6) · part 4's OCC-1 · part 2's GRADES last | L4 (F1) | Sonnet |

**Twelve sessions can start at once.** Six have a first merge that waits on nothing: BONDS, NEWS, ORDERS, ARMY, WAR, GOODS. The
other six write now and merge behind L4, L5 or REA-1, all running. A session whose next card waits takes another track's bold card.

**Longest chain:** L5 → OFFER/2 → PROMPTS/3 (courts are called) → COURTS/4 → NEWS/6. Merge these first.

**Already running, not carded:** L4, L5, L6, REA-1, PROMPTED, SPANS, HARDSHIP, DAYS-DATA. T0 to T6 are part 2's.

---

## 3. Shared functions and rows

**A card is the only permission.** Where two cards touch one function or one verb row, this table gives each its part.

| shared thing | who holds which part, in merge order |
|---|---|
| `decision/options.py::_opening_set` | OFFER, all of it, except the block that fills `warranted` (:447 to :466), which is NOTICE/2's |
| `queries/world_q.py::questions_for` | one stamp each: ORDERS/2 the `vacancy` stamp; OFFER/4 `errand`; OFFER/5 the speech stamp; PROMPTS every other |
| `rosters.yaml: occasion_answers` | PROMPTS alone (F1) |
| `rosters.yaml: read_to_addressee` | NOTICE alone after L5; BONDS/4's row is asked of it by message (F4) |
| `rosters.yaml: record_kinds` | the `dispensation` row NOTICE/2; the `account` row NEWS/3 |
| `rosters.yaml: writ_answers` | ORDERS/3 |
| `data/requires.py`, `world_q.py::WorldReader` | REFUSE alone. Other cards use only relations that exist |
| `epistemic.py::notice` | NOTICE/1, then NOTICE/3 |
| `loop/witness.py` | `_told_value` NEWS/1; `_told_items` NEWS/2; the delivery block NOTICE |
| `loop/effects_information.py` | `_eff_create_record`, `_eff_argue`, `_argued` NEWS · `_eff_commit`, `_eff_covenant`, `_eff_conspire` BONDS · `_eff_open_case`, `_eff_determine` COURTS · `_eff_warrant` NOTICE · `_eff_conceal`, `_eff_speak` OFFER · `_eff_challenge`, `_eff_declare`, `_eff_surrender` WAR |
| `loop/effects_governance.py` | `_eff_revoke`, `_eff_confer` ORDERS · `_eff_requisition` GOODS |
| `loop/effects_combat.py` | `_eff_tend` GOODS · `_siege`, `_eff_march`, `_eff_capture` WAR |
| `seam/wrappers/sigma.py` | `_grievance_of` BONDS/2 · `contest_input` GOODS/3 · `_opposite_of` ORDERS/2. Part 4's SIG-1 and part 5's INST-5 touch others |
| row `conspire` | BONDS/1 its `emits`; BONDS/3 its cell |
| row `give` | BONDS/1 |
| rows `arrest`, `interrogate`, `seize`, `speak`, `carry`, `warrant` | COURTS |
| row `retain` | BONDS/3 |
| rows `transfer`, `exchange`, `forgive`, `tend`, `requisition`, `capture`, the four army rows' cells | REFUSE |
| rows `conceal`, `survey`: `regard_sign` only | CHOOSE/1 |
| row `dispatch` | NOTICE/1 |
| row `accept` | WAR/1 its notes and kinds; REFUSE/2 its cell |
| `rosters.yaml: event_reach`, the `date.fired` line | PROMPTS/3 |
| a test file two cards name | each adds its own functions beside the ones they resemble, never at the end of the file |
| rows `work`, `craft` | GOODS |
| row `tell`: `capability` | NEWS/2 |
| `instruments.yaml` | BONDS/4 adds `peace`; ACCORD its own row. Part 4 edits neither |
| `boot/realm.py` | ROY-1, then ARMY/4, then DRW-2 and SPR-1, each its own function |

On the days spine the same functions are edited by part 2's cards; the spine's holder takes `main` in.

---

## 4. Cards that can start now

### BONDS/1 · W2, three lost rolls get their own kind

**Build.** `give`, `oblige` and `conspire` emit at `Failure` the same kind they emit when refused (`give.refused`, `duty.refused`,
`plot.refused`). The driver therefore reads a lost roll as a refusal and lets it be tried again at once. Give the `Failure` band its own kind:
`give.declined`, `duty.declined`, `plot.declined`. The refusal column keeps the old ones.
**May write.** Those three rows' `emits`; each list that names the old kind as a person's "no" (rule 3; `harness/strife_moves.yaml`'s
`RU` line and the `never:` list in `rosters.yaml` are two); `references/names_index.yaml`, three event rows; tests `test_give.py`,
`test_vm_s1_b_documents.py`, `test_cp_t09_conspire.py`, `test_vm_s2_b_word.py` where they assert the lost kind.
**Sources.** W2; VI `00_head.md` §4 fault 2, §7.1; `loop/driver.py`, the block that fills `_refused_acts`. **Waits on.** Nothing.
**Wrong if** a pledge lost to the dice is formed again by the same person to the same seat in the same season; or a refused one no longer
reads as refused. **Suites** `fa in`. **Model** Sonnet. **Size** S.

### BONDS/2 · four bond effects

**Build,** one commit each:

1. `_eff_commit`: a second live commit by one person to one thing is `NO_CHANGE`.
2. `_eff_covenant`: the maker's own `commit` to the terms opens in the same write, as `_eff_conspire` does for a plot.
3. `_eff_conspire`: the first won invitation opens both commits, the plotter's and the invited person's, in the write that mints the plot.
4. `_grievance_of` also reads `queries/person_q.py::held_against`, so a large grudge kept as feeling is harder to drop.
5. `loop/predicates.py::_req_oblige`: the seat must be held.

**Do not** add a decline to `retain`: it has one (VI §7.9). Do not rename `oblige`; its screen word becomes "pledge" where a view prints it.
**May write.** The functions named; `verb_table.yaml`'s notes on them; `write_matrix.yaml` only if the gate refuses 3, with its reason; tests
`test_in12_covenant.py`, `test_cp_t09_conspire.py`, `test_in10a_oblige_formable.py` and one new file.
**Sources.** VD 06, `commit`, `covenant`, `conspire`, `forgive`, `oblige`. **Waits on.** Nothing. After BONDS/1 (same session).
**Wrong if** a second commit to the same thing succeeds; an offer's maker holds no commit to it; a plot is laid with one member; a grudge of −3
and one of −1 are dropped at the same difficulty; an empty seat takes a pledge. **Suites** `fa in`. **Model** Sonnet. **Size** M.

### NEWS/1 · four small corrections

**Build,** one commit each:

1. `queries/person_q.py::lossy_copy` takes a `ceiling`, applied to a condition only. Its two callers pass `Fixtures.condition_scale`: `loop/witness.py::_told_value` and `loop/effects_information.py::_account_of`.
2. `loop/effects_information.py::_eff_create_record`: the account branch passes `earns="record.created"` to `_mint_document`, as the last line
   does (without it the event also reports an army roll taken up). No other branch changes.
3. `rosters.yaml: told_on_kinds` loses `interview.disclosed`; correct the note above it.
4. `rosters.yaml: forge_quality.bands`: `Overwhelming` 2, so the best forgery is harder to find `[ASSUMPTION; Jordan to correct]`.

**Sources.** W5; VD 06, `examine`, `create_record`, `interview`, `forge`; change 5's table. **Waits on.** Nothing. L1 edits other functions of `person_q.py`.
**May write.** The above, both callers included; tests `test_information_cluster.py` and one new file.
**Wrong if** any of 100 half-good looks at condition 900 reports above the scale; an account's events hold `record.taken_up`; the person interviewed
holds the asker's own claim as news; over many seeds `research` exposes a brilliant and a good forgery equally often.
**Suites** `fi in`. **Model** Sonnet. **Size** S.

### NEWS/2 · what is worth saying

**Build.**

1. `queries/person_q.py::said_of` drops what is never news: that something exists, the speaker's own failures, refusals, "a conclusion was reached".
   The kinds are a short list under `rosters.yaml: said_slants` beside its arms. Drop them **after** the subject's own deeds join the pool, or they return.
2. A conclusion that names a person is picked before anything else. `H-1462`'s setting (`said_slant`) is not touched.
3. `loop/witness.py::_told_items` hands on a wish as a wish: "it ought to be eight" is not heard as "it is eight".
4. The `tell` row's `capability` says `copying` while the roll reads `argue`. Set the row to `argue` `[ASSUMPTION; Jordan to correct]`: telling is
   speech, as `challenge`'s cell already reads. First show which skill the roll reads today; if it reads `copying`, leave the row and say so.

**May write.** `said_of`; `_told_items`; `rosters.yaml: said_slants` and its loader in `data/rosters.py`; the `tell` row's `capability`; tests in `test_information_cluster.py`.
**Sources.** VD 06, "One fault runs through", `utter`, `tell`. **Waits on.** NEWS/1 (same session).
**Wrong if** after `reconstruct` and then `utter` nobody in the room holds the name; or a statement that only says something exists is still made while
the speaker holds other news of that subject; or a wish arrives as a fact. **Suites** `fi in`. **Model** Sonnet. **Size** M.

### ORDERS/1 · W5, a dismissal misinforms nobody

**Build.** `loop/effects_governance.py::_eff_revoke` opens a `ban` whose object is the dismisser's own seat, under the act's one kind,
`tenure.closed`. Hearers read it as that seat falling empty. The ban must make no claim about the dismisser's seat: give it its own earned kind, or
none if the write allows it, so that only the dismissed person's seat reads as vacant.
**Then read, and report without changing:** PR #704's merge (`git log --grep "#704"`), after which nobody chose `revoke` (it had been tried 4, 8 and 9 times). Say in one
paragraph whether its narrowing or the missing prompt row explains the zero. The row is PROMPTS/6's; the bar of three stays (V5).
**May write.** `_eff_revoke`; the `revoke` row's `emits`; tests `test_fa_dismissal.py`, `test_notice_draw.py`.
**Sources.** W5; VD 05, `revoke`; VI `01_court.md`, `revoke`; `ED-IN-0515`. **Waits on.** Nothing. L6 edits other functions of the file.
**Wrong if** anyone who hears of a dismissal believes the dismisser's seat is empty; or no longer learns the dismissed person's seat is.
**Suites** `fa in`. **Model** Sonnet. **Size** M.

### ORDERS/2 · seats go to persons

**Build.** (a) The `vacancy` stamp in `questions_for` names a seat only for candidates `state/gate.py::may_sit` admits, so `confer` is never offered on a group. Where the
candidate is chosen in formation and not in the stamp, stamp the admissible persons and ask OFFER for the one filter line. (b) An empty seat does not resist: in
`seam/wrappers/sigma.py::_opposite_of`, `confer` on a seat with no holder is rolled against the task alone.
**May write.** The `vacancy` stamp; `_opposite_of`, the `confer` case; `_eff_confer` only if (b) needs it; tests `test_authority_occasions.py`, `test_vb_c_turnover.py`.
**Sources.** VD 05, `confer`. **Waits on.** Nothing to write; merge after L6, which edits `sigma.py` and `gate.py`.
**Wrong if** a body of guards is offered a lordship; or a `confer` on an empty seat emits a kind that says someone resisted. **Suites** `fa in`. **Model** Sonnet. **Size** M.

### ARMY/1 · W6, units under the ceiling

**Build.** `modules/mass_battle/armyrecord.py::_organise`: `form` gives a kind of troops as many units as `config.py::MAX_TROOPS_PER_UNIT` requires, within `UNIT_CAP`; `assign` never fills a unit past it.
What cannot be placed waits. The rule is the one `massbattle.py::_unit_counts` works out for unorganised sides: read it and use its arithmetic, not a second one. Then
`troop_types/presets.py::plan` raises an army to its peace strength and not its full strength, so a war has someone to recruit. The peace share is `armyrecord.py::FOOTING_SHARE['peace']`; add no constant. `plan` forms its units itself, one per type: it splits each type by the same ceiling.
**May write.** `_organise`; `plan`; one test in `tests/valoria/` for the module; `test_b23_land.py` for the realm; `_unit_counts`, only to move it to a file both can import.
**Sources.** W6; VD 07, "The army". **Waits on.** Nothing.
**Wrong if** 25,000 waiting men end, after repeated success, in fewer than three units; or a unit passes the ceiling on any of ten seeds. **Suites** `mb`. **Model** Sonnet. **Size** M.

### ARMY/2 · two army orders

**Build.** In `loop/effects_army.py`: (a) `discharge_troops` with a named number is scaled by the band, as the unnamed form is (`loop/effects_shared.py::_scaled(..., ceil=True)`). (b) `order_unit` at `Partial` keeps the
first ordered field **that differs**, so a change of standing order alone is not refused. The cut is in `modules/mass_battle/armyrecord.py::_apply`, the `Partial` branch of `order_unit`; edit that one.
**May write.** `_apply` and the discharge effect there, or the module's `_apply` for (b); test `test_vm_mil_c_muster.py`.
**Sources.** W5; VD 07, `discharge_troops`, `order_unit`. **Waits on.** Nothing. The military repair session edits that test file: take its merge in.
**Wrong if** a named 100 at a half success reduces the army by 100; or a half success that would change only the standing order is refused. **Suites** `mb`. **Model** Sonnet. **Size** S.

### ARMY/3 · the battle order is read

**Build.** `seam/wrappers/mass_battle.py::field_input` looks up the attacker's standing order under the place marched *from*; `marshal` writes it for the place marched *on*. Read it for the target.
`modules/mass_battle/massbattle.py::_oob_unit` uses it for a unit that has no order of its own. Views show "battle orders" for `marshal`.
**May write.** `field_input`; `_oob_unit` (one new argument, its side's `retreat_at`) and its two calls in `resolve_field`, with the docstrings there that say an army's side ignores the order; test `test_vm_mil_d_order_of_battle.py`. **Sources.** VD 07, `marshal`; VI `03_force_goods.md`, `marshal`. **Waits on.** Nothing.
**Wrong if** the same battle at the same seed ends the same way with the order set high and then absent, with an army on either side. **Suites** `mb`. **Model** Sonnet. **Size** M.

### WAR/1 · challenges

**Build.**

1. A challenge spoken face to face stands whatever the dice say. The roll decides how it lands; at `Failure` the room laughs and refusing costs nothing. So `_eff_challenge` runs at `Failure` and writes the band as `force`, as it
   does now for the others, and the decline reading (`world_q.py::challenge_declined_by`) charges nothing for a challenge whose `force` is `Failure`.
2. `world_q.py::served_at` counts someone who heard the challenge in person (a firsthand claim of `challenge.issued` on the Record) as served. Its other documents are unchanged.
3. A second challenge to the same person while one is open is refused.
4. `accept`: one reading of "still open". `is_spent` answers the prompt already (`challenges_heard`); make the fold ask the same, and count a lapsed challenge as closed in both. The relation needed in the cell is REFUSE's file: ask it
   by message, or decline in the effect until REFUSE/2.

An insult is a ground (ruled); it is not re-opened here.
**May write.** `_eff_challenge`; the `challenge` and `accept` rows; `served_at`, `challenge_declined_by`, `challenges_heard`; test `test_pc10b_challenge_record.py`.
**Sources.** W4 (`served_at`); VD 07, `challenge`, `accept`. **Waits on.** Nothing.
**Wrong if** a challenge made in person and left unanswered is never read as declined; or a laughed-off one costs its refuser; or a fought challenge is fought twice.
**Played:** condition R-04.c5. **Suites** `fa in pc`. **Model** Sonnet. **Size** M.

### WAR/2 · W6, weights and fronts

**Build.** `world_q.py::occupying_faction` compares the weight of the people (`Person.weight`), not the length of the lists. `world_q.py::fronts_known` keeps the newest claim *that names an attacker*, so a later unnamed one does not hide the front.
**May write.** The two functions; tests `test_march.py`, `test_b23_04_seize_place.py`. **Sources.** W6; change 20. **Waits on.** Nothing. SPANS/1 edits `_occupation_*`, which call the first: merge in whichever order, and re-run its test.
**Wrong if** three soldiers outnumber a cohort of hundreds; or a front known by name is lost to an unnamed later claim. **Suites** `fa mb`. **Model** Sonnet. **Size** S.

### GOODS/1 · work where you stand

**Build.** The `work` row's cell drops the minimum-condition check for the `present_at` relation `restore` uses, with its own refusal clause, so a new building (condition 0) can be worked on and a distant one cannot. In `venues.yaml`, move the paying place of the dwelling
planned for the court (`works_dwelling_court`, S-001 has no timber) to a settlement whose own ground yields it, and correct its comment.
**May write.** The `work` row; that one `venues.yaml` row; tests `test_in45_planned_works.py` and one new case.
**Sources.** W3; VD 07, `work`, `build`. **Waits on.** Nothing. The military repair session edits that test file.
**Wrong if** someone at a new harbour cannot work on it, or someone two provinces away can. **Suites** `se in`. **Model** Sonnet. **Size** S.

### GOODS/2 · W5, half a measure

**Build.** `_eff_requisition`: a half success on one measure takes one (`_scaled(..., ceil=True)`; `_scaled` rounds down by default).
The council's licence stays (O6). `loop/effects_combat.py::_eff_tend`: the last point of healing rounds up.
**May write.** The two functions; tests `test_u7_remit.py`, `test_hunger.py`. **Sources.** W5; change 5; VD 07, `requisition`, `tend`. **Waits on.** Nothing.
**Wrong if** a licensed half success takes nothing; or a fed patient one point short of whole cannot be tended. **Suites** `se in`. **Model** Sonnet. **Size** S.

### GOODS/3 · a teacher's skill

**Build.** Write the test first: a master and a novice each teach `kind` over many seeds. `contest_input` already rolls the skill the act carries (`_skill_carried`, `vocation_sourced`). If the test passes on `main`, change no code, keep the test, and close the card. If it fails, repair only the link that drops the rank and name it. Practising alone is unchanged. An unskilled teacher may still try.
**May write.** `contest_input`, the `train` case, by the row and not by the verb's name if a row cell can say it; the `train` row's `capability`; test `test_vm_mil_b_train.py`. **Sources.** VD 07, `train`. **Waits on.** Nothing; merge after L6, which edits the file.
**Wrong if** a master and a novice teach the same skill equally well over many seeds. **Suites** `mb in`. **Model** Sonnet. **Size** M.

### REFUSE/1 · W1, the fold refuses the impossible

**Build.** `loop/resolve.py::_fold`: on a lost roll, ask the effect what it would have done on a winning one. If it would have declined (`NO_CHANGE`), emit the write clause's refusal, as a won roll does today. The dice are still thrown, so no other draw moves.
The answer is computed and never performed. This one rule covers `arrest`, `seize`, `declare`, `pardon`, `confer`, `conspire`, `retain`, `forgive` and the six army orders.
**First,** the safety case: compute every effect without performing it, over a built realm, and find `World.content_hash()` and `len(w.log)` unchanged. An effect that writes while computing is repaired if the repair is a few lines, else named and `STOPPED`: helpers were never traced.
**Not** in `loop/predicates.py`. Fights are not covered: they leave before the fold (REFUSE/2).
**May write.** `_fold`; any effect whose compute step writes (each named); tests `test_in12_seize.py` and one new file. PROMPTED edits other functions of `resolve.py`.
**Sources.** W1; change 4, step 1. **Waits on.** Nothing to write. Merge after L4 and L5's second (F12), alone, and before REFUSE/2 and the presence cards.
**Wrong if** an unwarranted `seize` on a losing seed reports "resisted"; or computing effects moves the hash; or a lawful act that loses its roll now reads refused. **Suites** `in fa mb`. **Model** **Opus.** **Size** M.

### COURTS/1 · the right room

**Build.** (a) `loop/predicates.py::_req_convene` also asks that the seat's ground covers the place (`sits_over`, as REA-1 leaves it) and that the date is ahead. (b) `queries/world_q.py::petition_venue` starts from the person the paper is addressed to (`to` is a list of person ids; take the first) and walks up
from the rung of the live seat they hold, not from where the carrier stands. If they hold several, take the first whose walk finds a bench; if they hold none, start where they are **[I]**. A matter no bench there can hear gives no venue.
**May write.** The two functions; tests `test_sc_hearing_admission.py`, `test_vb_b_sittings.py`. **Sources.** VD 05, `carry`, `convene`; VI `01_court.md`. **Waits on.** Nothing to write; merge after REA-1.
**Wrong if** a duke calls a sitting in another duchy, or for a past date; or a paper to a judge in another duchy is docketed at home. **Suites** `sc in`. **Model** Sonnet. **Size** M.

### CHOOSE/1 · liking only where it is a reason

**Build.** `decision/choose.py::_stance_arm`: an act on oneself scores no regard, except on one's own wound (`tend`) or when one is on trial (`speak`). State the exception as a property of the row or the question, not as a list of names in code. `conceal` and `survey` take `regard_sign: 0`, as `forgive` does.
This reverses a code note (CP-T05-02) for which no ruling was found: replace the note.
**May write.** `_stance_arm`; the two rows' `regard_sign`; test `test_vm_s1_d_grievance.py`. **Sources.** Change 10. **Waits on.** Nothing to write; merge after L5's second.
**Wrong if** a healthy person's regard for themselves adds to an act; or the wounded stop tending themselves, or the accused stop speaking. **Suites** `ch in`. **Model** Sonnet. **Size** S.

### NOTICE/1 · no draw for the person it was done to

**Build.** `epistemic.py::notice` also excuses from the draw anyone `_public_edge_ends` returns for a changed edge: the dismissed, the freed, the robbed. The `dispatch` row gains `counterparty: subject`. It reaches nobody new: someone in another town still learns when word arrives.
A razed town's residents are L4's and stay as L4 leaves them.
**May write.** `notice`, its excused test; the `dispatch` row; test `test_notice_draw.py`. **Sources.** W4 (change 2 alone); change 2. **Waits on.** Nothing to write; merge after L4, which edits the same line.
**Wrong if** a dismissed officer who was present still gets a draw; or the row changes whom the dice are read against. **Suites** `fi fa`. **Model** Sonnet. **Size** S.

### NOTICE/2 · change 7, a warrant is not an errand

**Build.** `_eff_warrant` marks the paper it writes with one optional key on the `dispensation` row of `record_kinds`; `rosters.yaml: warrant_sourced` says which mark counts. One helper answers "is this a warrant", and all five readers ask it: `warrants_for`, `warrants_heard`,
`papers_warranted`, the `warranted` block of `_opening_set`, and `_WARRANT_KINDS`'s uses. Old saves' warrants stop licensing: say so. Do not read which act made the paper: `decision/` may not import the log.
**May write.** What is named; the loader of `warrant_sourced` in `data/rosters.py`; tests `test_proceedings_residue.py`, `test_in12_arrest.py`. **Sources.** W4; change 7. **Waits on.** Nothing to write; merge after L5's first.
**Wrong if** an errand paper licenses an arrest; or an officer who holds a warrant's text is not offered the arrest. **Suites** `sc fa in`. **Model** Sonnet. **Size** M.

### OFFER/1 · change 1, not someone already found absent

**Build.** One reader in `queries/person_q.py`, used by `present_persons` and `_opening_set`: the people this person's own newest claim says are `absent`. The claim stops counting once the person has travelled since. Someone never sighted may still be tried once: `04` §C.3 forbids an act only on a claim that contradicts it. `requisition`'s `amount` is the taking store's known shortfall, by the `shortfall_sourced` reader `transfer` uses in `_derive_operand`.
**May write.** The reader; `present_persons`; one line of `_opening_set`, and `requisition`'s amount in `_derive_operand`; test `test_vm_s1_a_formation.py`. **Sources.** W3; change 1. **Waits on.** Nothing to write; merge after L4 and L5's second, which both edit `_opening_set`.
**Wrong if** an `interview` forms on a fresh `absent` claim, or none forms after a journey, or a person never sighted is skipped. Quote refusals for absence before and after. **Suites** `in fi`. **Model** Sonnet. **Size** S.

### OFFER/2 · a charge is a wrong

**Build.** `_opening_set` binds `open_case`'s charge to the deed behind the dispute, which `queries/person_q.py::holds_dispute` already finds. Where the judge holds no such deed about the person, the case is not offered.
**May write.** `_opening_set`, the `open_case` charge; test `test_sc_hearing_evidence.py` or a new case beside it. **Sources.** VD 05, `open_case`. **Waits on.** OFFER/1 (same session). **Lands before PROMPTS/3.** LAW-1 and CRT-1 later say what a wrong is.
**Wrong if** a case is opened on a deed that is no wrong (a finished journey, in one run). **Suites** `sc in`. **Model** Sonnet. **Size** M.

### PROMPTS/1 and PROMPTS/2

In §6, with the rest of that track. Both can be written now.

---

## 5. Cards that wait

### REFUSE/2 · W1 step 2, where a fight or a store decides

**Build.** Typed relations, each with its own refusal clause, only where REFUSE/1 cannot serve. Reuse a relation that exists before adding one.

| row | asks |
|---|---|
| `capture` | the subject is not already held, and some seat at or above the actor's can hold them. WAR/5 finds that seat with the same function |
| `arrest`, where it is resisted | what `capture` asks, before the fight |
| `tend`, `requisition` | the store is not empty; the person is left knowing it |
| `forgive` | its first cell: there is something to forgive |
| `accept` | the challenge is still open, by WAR/1's reading |
| `form_unit`, `assign_troops`, `disband_unit`, `order_unit` | the actor is not in custody (H-293). Read first whether a prisoner can give one; if not, say so and leave the rows |

**May write.** Those rows' cells and refusal clauses; `data/requires.py`; `world_q.py::WorldReader`; one test file. The `arrest` cell is COURTS/2's row: it hands this line in.
**Sources.** W1; change 4, step 2; VD 05 "Custody". **Waits on.** REFUSE/1; L4; L5's second; WAR/1 for `accept`.
**Wrong if** a fight is fought for a prisoner no seat can hold; or someone at an empty store tries again the same season; or a sound `tend` is refused. **Suites** `in mb se`. **Model** Sonnet. **Size** M.

### REFUSE/3 · whose store it is

**Build.** One relation asked of `transfer`'s giving store (`from`): the actor holds it, lives there, or governs it through the seat the act names. `purview` alone would refuse a householder their own hearth. Theft stays out.
**May write.** `data/requires.py`; `WorldReader`; the `transfer` row's cell and refusal clause; `loop/effects_economy.py::_eff_transfer` only for its notes; test `test_vm_mat_b_stores.py`.
**Sources.** VD 07, `transfer`; VI `03_force_goods.md`, `transfer`. **Waits on.** REFUSE/2.
**Wrong if** a stranger with no seat empties a hearth; or a householder, or a lord through the seat, is refused. **Suites** `se fa`. **Model** Sonnet. **Size** M.

### REFUSE/4 · a swap asks the other side

**Build.** `exchange` becomes an act between two people. Its cell asks REFUSE/3's relation of `from`. The holder of the other store (`world_q.py::governing_hold`) is its counterparty, and is rolled against by the fairness of the price; a store nobody holds refuses.
The row gains `counterparty`, `contests` and a `Failure` kind of its own (`exchange.declined`), as `retain` has them.
**May write.** The `exchange` row; `loop/effects_economy.py::_eff_exchange`; the price term in `seam/wrappers/sigma.py`, a new function beside `_unwelcome_term`; test `test_in33_exchange.py`.
**Sources.** VD 07, `exchange`. **Waits on.** REFUSE/3. OFFER/6 then narrows the offer.
**Wrong if** two stores neither of which is the actor's still swap; or the other holder never hears; or a fair and an unfair price are refused equally often. **Suites** `se in`. **Model** Sonnet. **Size** L.

### OFFER/3 · offers that state a need

**Build.** Some verbs are offered only to someone who has something. State each need as data and read it in one filter in `_opening_set`: `rosters.yaml: offer_needs`, `{verb: need name}`, off the verb rows for `reach:`'s reason (K10) [I]. Each need is one small function of the person's own claims and ties.

| verb | offered only when |
|---|---|
| `release` of a kin tie | the person holds a wrong against that relative (`person_q.held_against`). Other ties are unchanged |
| `conceal` | the person holds a hidden deed of their own (`person_q.attributed_deeds` over `COVERT_KINDS`), or is in a live plot |

`_eff_conceal` records the cover as about the actor, not about whomever the act was aimed at. Do not move L4's `cohorts_only` into it.
**May write.** The filter; `offer_needs` and its loader; `_eff_conceal`; tests `test_in12_conceal.py`, `test_kin.py`. **Sources.** VD 05 `release`, VD 06 `conceal`; `12_verbs.md` §1, L4 item 2. **Waits on.** OFFER/2.
**Wrong if** kin are disowned over nothing, or someone with nothing to hide takes a cover; or a verb's name appears in the filter's code. **Suites** `in fi`. **Model** Sonnet. **Size** M.

### OFFER/4 · W-dispatch, an order names a place

**Build.** `queries/world_q.py::errands` returns pairs, the person and the place in need that prompted it. The `errand` stamp carries both and `_opening_set` puts the place in the order. A pair already ordered and unanswered drops out.
Second commit, after LAW-2: the order also names its deed from `order_kinds.yaml`, and no second list is made (F11). `errands` reads known shortfalls, so its deed is `send_grain`; the other four kinds have no producer here, and the pull request says so.
**May write.** `errands`; its stamp; the `dispatch` part of `_opening_set`; test `test_vb_a_formation.py`. **Sources.** VD 05, `dispatch`; F11. **Waits on.** OFFER/3, NOTICE/1. The second commit on X and LAW-2.
**Wrong if** an errand carries no place; or whoever complies is not found there; or the same pair is ordered twice while the first stands. **Suites** `fa in`. **Model** Sonnet. **Size** M.

### OFFER/5 · W5, no empty speech

**Build.** A speech is offered only where the speaker has something to cite. `queries/world_q.py::filings` already works that out before the dice: stamp it on the sitting's question, and let `_opening_set` leave an empty speech out. `_eff_speak` loses the branch that announced one.
**May write.** One stamp in `questions_for`; the `speak` part of `_opening_set`; `_eff_speak`; test `test_sc_hearing_evidence.py`. **Sources.** W5; change 5, "`speak` is different". **Waits on.** OFFER/2.
**Wrong if** any `speak` act cites nothing; or someone with evidence is not offered it. **Suites** `sc in`. **Model** Sonnet. **Size** M.

### OFFER/6 · tell, tend, exchange

**Build,** one commit each, all in `_opening_set`: `tell` prefers a claim the teller does not believe the listener already witnessed (that belief may be wrong); `tend` is not offered where the person's own claim says the store is empty; `exchange` offers only goods the person has heard that store holds.
**May write.** Those parts; test `test_vm_s1_a_formation.py`. **Sources.** VD 06 `tell`; VD 04 §5; VD 07 `exchange`. **Waits on.** NEWS/2 for `tell`; REFUSE/4 for `exchange`; nothing more for `tend`.
**Wrong if** tellings that add nothing stay the majority; or a person who knows the store is empty tries to tend. **Suites** `fi se in`. **Model** Sonnet. **Size** M.

### BONDS/3 · W3 and change 6, no bond in absence

**Build.** `world_q.py::_covenant_strength` counts a party other than the maker only if their `commit` is no older than the paper. The `retain` and `conspire` rows ask `with` of the person invited, each with its own refusal clause.
**May write.** The function; the two cells; tests `test_instruments.py`, `test_cp_t09_retain.py`, `test_cp_t09_conspire.py`. **Sources.** W3; change 6. **Waits on.** REFUSE/1, OFFER/1, BONDS/2.
**Wrong if** an older commitment gives a covenant force, or a later one does not; a person in another province is sworn in; or a played world that had covenants in force has none. **Suites** `fa in`. **Model** Sonnet. **Size** M.

### BONDS/4 · change 17, peace by letter or by envoy

**Build.**

1. A `peace` form in `instruments.yaml`, made by `covenant`, whose terms are the war.
2. The act states letter or envoy through `rosters.yaml: choice_sourced`. The maker chooses.
3. A letter is delivered by L5's route: ask NOTICE for the one `read_to_addressee` row. An envoy carries the paper and hands it over with `give`, as built. Every other covenant travels by hand (C29).
4. Accepting releases: the accepting person's `commit` to the peace closes, in the same write, their own live commits to that war (F15). The maker's own commits close in that write too if the gate admits it. If it refuses, do not work round it: the maker and anyone
   else still committed get PROMPTS/8's reason to `release`. Say which it was.

`world_q.py::at_war` is **not** edited: a war ends when the commits that wage it are released (F15). `side_in` is not edited either.
**May write.** `instruments.yaml`, one row; `choice_sourced`, the `covenant` line; `_eff_covenant`, `_eff_commit`; test `test_instruments.py`. **Sources.** `ED-FA-0058`; C29; F4, F15; change 17. **Waits on.** BONDS/3; L5's first.
**Wrong if** a distant enemy does not hold the terms after a letter; a letter of homage travels; or both heads have accepted and released and `at_war` still reads true. **Suites** `fa sc`. **Model** Sonnet. **Size** M. **Then** ACCORD (part 2).

### NOTICE/3 · a watch is no blindfold

**Build.** In `epistemic.py::notice`, a person keeping a watch (`surveil`) has no added difficulty over a bystander. If the best watch still sees less than a bystander, its own band stands as the noticing, with no second draw.
**May write.** `notice`; test `test_notice_draw.py`. **Sources.** VD 06, `surveil`. **Waits on.** NOTICE/1. The days of a watch are part 2's.
**Wrong if** the best watch sees fewer of 100 thefts than a bystander. **Suites** `fi`. **Model** Sonnet. **Size** S.

### NOTICE/4 · change 18, a letter read on the way

**Build.** At the delivery block of `loop/witness.py`: where the road from writer to addressee crosses land held by an enemy of the sender, one keyed draw (`intercept:<record id>`) decides who learns the text, the addressee or that land's holder. The paper does not move. One chance, in `data/fixtures.py`, 0.25 `[ASSUMPTION; Jordan to correct]`, with a hole row.
**May write.** The delivery block; the key; test `test_instruments.py`. **Sources.** `ED-FA-0058`; change 18. **Waits on.** BONDS/4. A new fixture refuses old saves: say so.
**Wrong if** a letter that crosses no enemy land is intercepted, or one that does never is over many seeds; or the interceptor holds the paper. **Suites** `fa fi`. **Model** Sonnet. **Size** M.

### COURTS/2 · W3, presence where it is needed

**Build.** Cells only, each with its own refusal clause. `arrest` and `interrogate`: `with` the subject. `seize`: `with` the paper's holder where a person holds it. `speak`: `present_at` the place of the matter. `carry`: presence at the venue COURTS/1 finds. `warrant`: the judging seat's own standing, by the existing `bench` basis. The road is a separate `move`.
**May write.** Those six cells; tests `test_in12_arrest.py`, `test_in12_interrogate.py`, `test_in12_seize.py`, `test_sc_hearing_evidence.py`. A relation asked of a docket item or a venue that `WorldReader` cannot answer is asked of REFUSE by message.
**Sources.** W3; VD 05, `speak`, `warrant`; VI §6. **Waits on.** REFUSE/1, COURTS/1, OFFER/1.
**Wrong if** an officer in another town is not refused for absence, or an absent person gives a speech; or an officer who travelled there is refused. **Suites** `sc in fa`. **Model** Sonnet. **Size** M.

### COURTS/3 · the sitting

**Build,** two commits. (a) An accused who has left the ground: `queries/world_q.py::parties_before` returns the case to waiting, and it is offered to a seat that does reach them. A judge rules only over people present in their ground; that stays. (b) Part 2's ADJOURN, as its card says.
**May write.** `parties_before`; what ADJOURN names; test `test_sc_hearing_sitting.py`. **Sources.** VD 05, `determine`; part 2, ADJOURN. **Waits on.** COURTS/2.
**Wrong if** a case whose accused left is closed, or waits before a seat that cannot reach them while another can; or ADJOURN's own test. **Suites** `sc`. **Model** Sonnet. **Size** M.

### COURTS/4 · V1, the sentence follows the charge

**Build.** `_eff_open_case` and `loop/matter.py::dock_petitions` name the form of hearing. A crown bench takes `legal_trial` (custody); a church bench takes its own forms (a ban on office and oaths). First remove one of the two readings of a half win's sentence (V1): keep `data/arrangements.py::kind_at`, which calls itself the one reader, and delete the other [I]. V1 places it in `rosters.yaml`; I did not find it there. If there is none, say so and go on.
CRT-1's offence rows replace this default when they land.
**May write.** The three functions; the deleted roster entry; test `test_proceedings_residue.py`. Tell EVENTS: `matter.py` is its file. **Sources.** V1; change 23. **Waits on.** PROMPTS/3, OFFER/2, COURTS/3.
**Wrong if** ten rulings under two forms give one sentence; or a prisoner in custody still acts through an office. **Suites** `sc fa`. **Model** Sonnet. **Size** M. **Then** CRT-1, CRT-2 (part 4).

### ORDERS/3 · a failed defiance, and a reading that answers

**Build,** two commits. (a) A failed `evade / defy` leaves the order standing and says so. Trace every reader of `compliance.yielded` first and list them in the pull request: today it reads as yielding though nothing is obeyed. (b) A won `construe` counts as the addressee's answer: `construe` joins `rosters.yaml: writ_answers`, and its won event joins
`queries/person_q.py::WRIT_ANSWERED_KINDS`. L5's silence rule reads that roster, so it needs no edit.
**May write.** The `evade / defy` row's `draw` clause and notes; the reader in `loop/witness.py` that treats it as an answer, that line only; `writ_answers`; `WRIT_ANSWERED_KINDS`; tests `test_vm_s1_b_documents.py`, `test_fa_decree_binds.py`.
**Sources.** W4; `12_verbs.md` §1 L5 item 2; VD 05, `construe`, `evade / defy`. **Waits on.** L5's second.
**Wrong if** an order is still outstanding after a won reading; or three seasons of failed defiance leave the giver's suspicion below three. **Suites** `fa in`. **Model** Sonnet. **Size** M. **Then** ORD-1 (part 4).

### NEWS/3 · an account names whom it concerns

**Build.** The `account` row of `rosters.yaml: record_kinds` gains one **optional** key naming the person it concerns (a required one makes old saves unreadable). `_account_of` fills it, and the existing delivery prompt then leads to `give`.
**May write.** That row; `_account_of`, `_eff_create_record`; test `test_vm_s1_b_documents.py`. **Sources.** W4; VD 06, `create_record`. **Waits on.** NEWS/2.
**Wrong if** no account is ever offered to the person it concerns; or an old save fails to load. **Suites** `fi in`. **Model** Sonnet. **Size** M.

### NEWS/4 · a won argument leaves its point

**Build.** `_eff_argue`: at the bands that move the hearer, they are also left with the position argued, as something they were told by the arguer. The movement of outlook stays. The topic reaches the effect as `held.get("topic")` and nobody reads it.
**May write.** `_eff_argue`, `_argued`; the `argue` row's `writes` and note; one test. **Sources.** VD 05, `argue`; VI `01_court.md`. **Waits on.** NEWS/2, whose `said_of` words what is told.
**Wrong if** two arguments on opposite topics leave the same claim; or a lost one leaves the hearer any. **Suites** `sc in`. **Model** Sonnet. **Size** M.

### NEWS/5 · a lie met by what one saw

**Build.** `queries/world_q.py::contradicted_tellers` also sets each newly told claim against what the listener already holds firsthand. Today a liar is caught only if the listener sees the truth later. `person_q.py::lie_said_of` also stops denying that things exist, **only in NEWS/6**: alone, that left no lies in the trial.
**May write.** `contradicted_tellers`; test `test_cr27_lie.py`. **Sources.** VD 06, `lie` (b). **Waits on.** NEWS/2.
**Wrong if** someone who saw the truth hears a lie about it and thinks nothing of the liar; or an honest teller is caught over old news. **Suites** `fi`. **Model** Sonnet. **Size** S.

### NEWS/6 · V2, a lie about who did it

**Build.** `lie_said_of` may state a conclusion that names the wrong person, and no longer denies existence. A conclusion already carries a name, so no new kind of claim. First show that a false conclusion passes through telling unchanged; if not, `STOPPED`.
**May write.** `lie_said_of`; test `test_cr27_lie.py`. **Sources.** V2. **Waits on.** NEWS/5, COURTS/4, and one verdict seen in play by READ-2.
**Wrong if** no lie ever names a person; or a hand-built court cannot rule against the wrong person because of one. **Suites** `fi sc`. **Model** Sonnet. **Size** M.

### CHOOSE/2 · change 9, a refusal is remembered

**Build.** `loop/deliberate.py::_closed_by_refusal` reads the bar from the person's own refusal claim (`queries/person_q.py::refused_before`) and not from the season's table, until news of the target or until the claim fades. Accepted and stated: the claim does not record through which office the act was tried, so a refusal in one office stops it in another. `loop/driver.py` is not edited.
**May write.** The two functions; tests `test_vm_s1_c_persuasion.py`, `test_refusal_memory.py`. **Sources.** Change 9; `12_verbs.md` §1, L4's last paragraph. **Waits on.** REFUSE/1 merged and one READ-2 reading after it; then lands alone.
**Wrong if** an act refused in one season is offered in the next with no news; or someone hears a gate has opened and still does not try. Quote every verb whose count leaves the range of the re-runs. **Suites** `ch in`. **Model** Sonnet. **Size** M.

### ARMY/4 · armies at the start of a world

**Build.** Two commits. (a) **Only if** `tests/test_boot_module.py` is still red on `main`: move the installer from `harness/army_presets.py` to `boot/`, with the part of `military_menu` it needs, leaving `harness/` to import it from there. A repair session may have done it: read `main` first. (b) Each faction able to raise an army starts with one, its units under ARMY/1's ceiling, asked through the module
(`world_q.ARMY`). The builder throws no dice: the installer folds its commands with the task draw off.
**May write.** `boot/realm.py`, the last step; the installer; `harness/field_scene.py`'s import; tests `test_boot_module.py`, `test_b23_land.py`. **Sources.** W0, W6; change 19. **Waits on.** ARMY/1; ROY-1, or take ROY-1 first (part 4, §2).
**Wrong if** starting a game imports anything under `harness/`; a unit exceeds the ceiling on any of ten seeds; two builds of one seed differ; or an attack is won less often with an army than without on the same ground. **Suites** `mb in`. **Model** Sonnet. **Size** M.
Part 5's INST-1 counts the acts of world building: tell it the new figures.

### WAR/3 · W6, sieges

**Build.** (a) `besiege` joins `rosters.yaml: march_postures`. The roster's own note asks first that `restore` has mended a garrison in a natural run at seeds 0 to 2: run it after PROMPTS/1 and quote it. If none is mended, `STOPPED` with the reading. (b) `loop/effects_combat.py::_siege` takes a share of the walls each time and never all of them at once, even where one person stands.
(c) `world_q.py::siege_pressed_by` also returns a siege pressed last season, so an answer may come in the next. (d) `surrender` is offered only where such a siege stands (C27).
**May write.** The roster and its note; `_siege`; `siege_pressed_by`; `_eff_surrender` only if (c) needs it; test `test_march.py`. A siege's length in days is M.D7's. **Sources.** W6; C27; VD 07, `surrender`. **Waits on.** WAR/2, PROMPTS/1, ARMY/4.
**Wrong if** a besieged, outmatched holder is not offered `surrender`, or gets an error when choosing it; or one besieging act zeroes the walls; or `surrender` is offered with no siege. **Suites** `mb fa`. **Model** Sonnet. **Size** M.

### WAR/4 · a march needs men

**Build.** `loop/sides.py::sides_of` returns nobody where the only claimant is the marcher and no unit is fit; the existing refusal answers. `world_q.py::fields_in_reach` narrows the offer the same way. No test of the war's cause (`ED-IN-0317`). Where an army is fielded, the commander's other people count too.
**May write.** The two functions; tests `test_march.py`, `test_v14_march_on_a_field.py`. **Sources.** VD 07, `march`. **Waits on.** ARMY/4, WAR/2.
**Wrong if** a lone officer's march sets out; or, over eight seeds, opposed marches are won less often with an army than without. **Suites** `mb fa`. **Model** Sonnet. **Size** M.

### WAR/5 · capture holds someone

**Build.** `_eff_capture` gives the prisoner to the nearest seat at or above the actor's whose holder can hold them (`_may_close_custody`); a warrant's own court still comes first, and a stopped person's rule is unchanged. None such, or already held, is refused before the fight by REFUSE/2, which asks the same function.
**May write.** `_eff_capture` and one helper beside `_warrant_custody_seat`; test `test_in12_arrest.py` or a new file. **Sources.** VD 05, `capture`. **Waits on.** Nothing to write; merge with or after REFUSE/2. The gate must admit custody on a seat above: if it refuses, `STOPPED`.
**Wrong if** a fight won by the captor, with a yield, holds nobody. **Suites** `mb in`. **Model** Sonnet. **Size** M.

### WAR/6 · V6, who may declare. Last, and removable

**Build.** The default to head J5: a declarer holds the faction's head seat, in a faction where some seat can wage. One new predicate beside `state/gate.py::may_wage`, asked by `_eff_declare`, `war_targets`, `grievance_creeds` and `claim_creeds`. Where `world_q.py::head` would prefer a graded `commit` to the seat, the seat wins here. `may_wage` is unchanged: it also decides who keeps a war alive.
One commit, touching nothing else, so that Jordan's answer can remove it.
**May write.** The predicate; the four callers; test `test_cp_t09_declare.py`. **Sources.** V6; change 22 and its table of factions. **Waits on.** WAR/4, BONDS/4.
**Wrong if** a jarl declares; or a duke or the Confessor is refused. Report wars declared per seed before and after. **Suites** `fa in`. **Model** Sonnet. **Size** M.

### GOODS/4 · craft. Last

**Build.** `craft` is offered on a workshop where the person stands and makes what that workshop makes (`rosters.yaml: recipes`). It leaves `withheld_verbs` in the same commit; `thread_read` stays there. The one planned workshop is the smithy at S-025.
**May write.** The `craft` row; its producer in `world_q.py`; `data/fixtures.py: withheld_verbs`; `loop/effects_economy.py`'s `craft` effect if needed; test `test_craft.py`. The offer comes from the row's referent class, not from an edit to `_opening_set`. **Sources.** VD 07, `craft`; H-rows at `craft` in `hole_register.yaml`. **Waits on.** GOODS/1, and a workshop
built in play or by PLC-2's data. If none stands in 2 of 3 seeds within four seasons, it is not built.
**Wrong if** someone at a stocked smithy is not offered it, or anyone elsewhere is; or it is asked for grain. **Suites** `se in`. **Model** Sonnet. **Size** L.

---

## 6. The prompts

**One session, one row to a pull request,** except where a card lands two together. PROMPTS is the only writer of `rosters.yaml: occasion_answers` (F1). Other tracks and OCC-1 hand rows in.

- **Which row counts.** Read in `decision/choose.py::occasion_of` on `806545a9`: a candidate takes the **first match in the question's own list of occasions** whose row lists its verb and whose slot holds that id. The file's row order is not read. So S9's order (F1) is kept by where `questions_for`
  stamps the term, in `held_terms`, as well as in the file, and two rows compete only where they list the **same verb**. A hungry person who matches `uprooted` (`migrate`) and `dearth` (`petition`) keeps both.
- **A row's producer reads the person's own claims and ties** (D-6), and no row pays again what liking already pays (D-8).
- **`steps:` is left out,** so the row has the common worth, unless the card says otherwise. An act offered and outscored is recorded, not re-weighted.
- **The test, per row,** in `test_authority_occasions.py`: the person in the situation ranks the verb in their first three; the same person without it does not.
- **`played:`** gives the verb's count and every verb whose count left the range, against three re-runs of the same season with the row removed (`harness/decision_spread.py`). **Wrong if** the row displaces an act that had a reason.
- **Suites** `in ch`, and the lane of the verb. **Model** Sonnet. **Sources** W7; changes 8, 11, 15, 16.
- **May write,** each: its row; its stamp in `questions_for` and its name in `OCCASION_TERMS`; the producer named; the test.

| card | row and producer | waits on | size |
|---|---|---|---|
| **PROMPTS/1** | `fabric` → `restore`. The term exists. A row `crossed` → `restore` exists too: say in the commit why both are needed, or widen that one. The only row shown to work | nothing to write; merge after L4 | S |
| **PROMPTS/2** | `asked` → `tell`, `lie`: a question put to this person. `attention_key` ranks it just below a sitting one must judge. It ends when they hold a claim of their own answer; silence stays possible. Wrong if people asked answer no more often than people not asked | nothing to write; merge after PROMPTS/1 | M |
| PROMPTS/3 | change 8, landed together: `matters_awaiting` returns persons' cases only, for a seat on that bench or above; council votes get their own term. Rows `matter` and `council` → `convene`, **both** `narrows: true`. `rungs_lacking` reads the votes a seat needs and lacks from its own papers. `larders_to_requisition` offers no levy without the vote. News that a sitting opens (`date.fired`) reaches the realm by a line in `rosters.yaml: event_reach`, as `matter.docketed` has; `date.scheduled` already does, by its stratum. Row `party` → `determine`, stamped only where that judge can rule on that person. Wrong if councils stop being called, or a sitting is called at a bench with no case | L5's first; OFFER/2; COURTS/1. PAR-1 part (b) follows it | L |
| PROMPTS/4 | `conclusion` → `reconstruct`: producer from `person_q.conclusion_cites`, one conclusion within reach and not yet drawn. Take `reconstruct` out of the `lead` row in the same commit. Wrong if still none in three worlds, two seasons | nothing | M |
| PROMPTS/5 | the `writ` row gains `construe` | L5's second; ORDERS/3 | S |
| PROMPTS/6 | V5: `recall` → `revoke`; the term exists. `recall_suspicion` stays 3. Wrong if after three seasons of ignored orders `revoke` is not in the giver's first three. If still never tried, H-1222 stays open | L5's second; ORDERS/1 | S |
| PROMPTS/7 | `seat_unsworn` → `retain` (a held seat nobody is sworn to; producer beside `vacancies`); `warranted` → `seize` (a warranted paper heard of; `papers_warranted`). Two pull requests | BONDS/3 for the first; NOTICE/2 and COURTS/2 for the second | M |
| PROMPTS/8 | `peace_offered` → `release` of one's side of that war: an offer of peace heard, or accepted by the other side. Wrong if offers arrive and no war ever ends | BONDS/4 | M |
| PROMPTS/9 | the army, three pull requests: the commander's own army paper → the six army orders; a front known (`fronts_known`) → `marshal`; a siege pressed on one's place → `surrender`. They do not wait for M.D5 (R5) | ARMY/4; ARMY/3 and WAR/2; WAR/3 | M |

Then OCC-1 (part 4), each row when its producer merges, and GRADES (part 2) last. At 22:00 the head's stop rule applies.

---

## 7. Not built

| what | why |
|---|---|
| joining a faction by asking (change 12) | the admitting side has no design; the joiner's half alone would end joining. Head §6 item 5 |
| `detainee` → `interrogate` | only once prisoners exist in play and it still goes unchosen. The coordinator adds it to PROMPTS after COURTS/4 if READ-2 shows both |
| `home_away` → `move` | asks for a lighter weight than the common one, and no weight is set before DAYS |
| `forgive` when amends are made; what prompts a pardon; a `survey` sheet for a place | not designed. Report, do not invent |
| `tie`, `knot`, `thread_read` | held by Jordan (`20_reconciled.md` question 2) |
| a slow journey in place of a turned-back one | M.D1 (V3) |
| tolls, standing laws, labour lost to a levy | K9 |
| rows for `sabotage` and `raze` | liking pays the first; the second is rightly rare |

**No change needed,** by VI §6: `research`, `destroy_record`, `establish`, `fight`, `riot`, `found`, `issue`, `petition`, `disband_unit`.
