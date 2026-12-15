# Era, regime and strife: where the planned work meets the four-seed findings

## Status: PROPOSED, HELD BACK (merge does NOT ratify it) — an evaluation of the resolution plan against the ratified era/regime/strife design (PR #668); reference only, feeds no tool.
## Lane: IN. Companion to `2026-12-14-four-seed-resolution-plan.md`; where the two disagree on BR-1, BR-2, F14 or F19, this file governs.


Written 2026-12-15 against `/home/user/ttrpg` at `933d2341f` (`1aa0d8a9a` plus the two proposal files). Read-only: no repository file was edited and no git write was run. Scratch scripts and outputs are under `/tmp/claude-0/s/492796457768/scratchpad/` (`count_pi.py`, `flows_run.py`, `flows_s{0,1,2}.txt`). Reference only (CLAUDE.md §0.05); it feeds no tool.

**(dump)** = counted from the previous session's `out/v2/seed{1..4}.json` and `_world.json` (8 seasons). **(run)** = a script I ran at the tip, `PYTHONHASHSEED=0`. **(code)** = a line I opened. **(plan)** = a v15 line, or a v12/v14 position text read with `git show 81e389745:…`.

## 1. Verdict

The planned work and the findings meet in five places, and the Fable plan reads three of them wrongly.

1. **F9 is live, not dormant, and BR-2 is built on a false premise.** BR-2 says no proceeding runs in a realm today, that B51.06 therefore cannot be read before R04.c3's S-R04.c3.01, and that it is hash-EQUAL "in a realm where none does". That is wrong. Every `speak`, `argue`, `lie` and `tell` act resolves through `proceeding_input`, which reads the constant strife row into the rite's `turns`, `gravity` and `unrest` (`sigma.py:2218`, `:2240`; `_rite_of` `:2044-2048`). In one season at seed 1 it is called 148 times: `speak`/audience 124, `argue`/conversation 19, `lie` 4, `tell` 1 **(run)**. F10 is true of docketed sittings only. The ordering edge "B51.06 after S-R04.c3.01" is not needed. B51.06 becomes a hash mover as soon as any era condition stands.
2. **After B51.01, B51.06 and B38.57 to .59 land, a reader of these runs would still see `crown`, `plain` and, in at least three seeds of four, `peace`.**
   - B51.01 keeps the age constant `plain` by ruling (R-7).
   - B51.01 derives `crown` from the head seat's holder, and F1 shows that seat never changes.
   - B51.06 maps B38.59's conditions. The war conditions open on a `commitment.made` to a WAR Proposition by a mustering seat. At seeds 1, 3 and 4 the only commit to a WAR Proposition is the declarer's own, and it is written inside `declare`, which emits only `war.declared` (`verb_table.yaml:617`) **(dump)**.
   - `dearth` opens on a realm-rung spell Event that does not exist yet. MATTER's shortfall "EMITS NOTHING" (`matter.py:757`).
   - So F9 is resolved as a mechanism and stays true as an observation, unless R04.c6's spell or a war reader that sees the declarer's commit lands first.
3. **F14's covenant half is resolved by B38.60 for now, and comes back with R04.c3's B28.09.**
   - B38.60 says a terminal-eligible kind whose Event carries no degree concludes nothing (v12 part41, B38.60). All 747 `covenant.offered` Events in the four runs carry `degree: None` **(dump)**.
   - B28.09 then makes `covenant` a drawn drafting task with degree-keyed `emits:` ("`covenant.offered` at the taking bands", v12 part35, B28.09 step 1). After that, an offer nobody has accepted concludes a strand again at Success. So the Fable plan's ordering note (BR-1 step 4 after B28.09) is right. Its mechanics are wrong:
     - `covenant.offered` is already in `joins` (`rosters.yaml:4957`).
     - `concludes` is a subset derived by ED-IN-0316's ratified rule, that a kind concludes only if every code it maps to ends a case (`01_STRIFE_KINDS_DRAFT.md:71`). `test_strife_kinds.py:100` checks it.
     - The revert note BR-1 cites governs `opens`/`joins` moves. It says `concludes` reverts by a code edit (`rosters.yaml:4946-4951`).

     Striking one kind from `concludes` therefore overrides a ratified derivation rule, not a list entry.
   - The `dispensation.issued` half of F14 survives B38.60: 4 to 10 a seed carry a degree, and 2 to 7 of them are Success or Overwhelming **(dump)**.
4. **F13's instrument half is a refinement, not a conflict.** The ratified kind list knew that `tenure.closed` covers "a death, an expiry or a dismissal; the kind cannot say which" (`01_STRIFE_KINDS_DRAFT.md:52`). The registry declares its `kinds` columns to be upper bounds that act-level signatures refine (`strife_moves.yaml:39-50`). Its game half does edit the basis of a ratified list (ED-IN-0316): the matured `oblige` terms that now dominate the count did not exist when it was ruled (`matter.py:571-574`, IN-10). That edit can be answered on the ladder (step 4: `duty.*` is already `never` for the same reason, `rosters.yaml:4919-4921`). It must be recorded with its revert, not slipped in.
5. **B21s.04 is not hash-EQUAL, and the Fable plan inherits that.** Clause (1) adds eight kinds to `strife_moves.yaml`, among them `war.declared`, `plot.laid` and `plot.joined`. `test_strife_kinds.py:94-97` then requires each kind in exactly one of `opens`/`joins`/`never` in `rosters.yaml`, the ratified game list that `questions_for` reads. Placing `plot.laid` (18 to 19 a seed) and `plot.joined` (21 to 36) is a game decision on F2's evidence. B21s.04 does not name it.

**No brief overwrites ratified canon, and none conflicts with a ruling outright.**
- BR-1's instrument half conforms.
- BR-1 step 4 misreads the roster's mechanics but is moot.
- BR-2's step 1 ("switches on") agrees with v15 `:187` and with CLAUDE.md §0.2's ruling of 2026-12-14.
- H4 is right in substance.
- H1-style control arms are untouched by this design.

One conflict exists inside the planned work itself, and these runs cannot observe it: v15 `:319-320` flips B38.61's vacancy mark on, which ED-WR-0024's R-25 struck (`10_design_ruled_part4.md:37`, `:120`).

## 2. Intersection table

| planned item (handle, ED, file:line) | finding(s) | relation | evidence |
|---|---|---|---|
| B51.01 constitution in force (ED-WR-0024 R-5, R-7, R-26; v15 `:316`) | F9 (regime and age half) | OBSERVES-WITH-A-BLIND-SPOT | B51.01's text: `AGE` stays `"plain"`, a constant; the shipped realm reads `crown`; STOPS IF it reads other (v14 part4, B51.01). F1: the head seat never changes in 4 × 8 seasons, so `constitution_in_force` reads `crown` throughout. The mechanism replaces the constant; the observation in these runs is unchanged |
| B51.06 court reads the era's conditions (ED-IN-0408 (1), R-8; v15 `:316`) | F9 (strife half), F10 | RESOLVES as mechanism; DEPENDS-ON B38.59's openers for an observation | `proceeding_input` reads `CONTEXT["strife"][STRIFE]` (`sigma.py:2218`) into `turns`/`gravity`/`unrest` (`:2044-2048`); 148 calls in one season at seed 1 **(run)**, so it binds now, not after S-R04.c3.01. Its map's keys need B38.59 conditions: see row below |
| B38.59 era's named conditions (v15 `:319`; v12 part41 B38.59) | F7 (war), F5 (famine), F9 | DEPENDS-ON emitters these runs lack | `foreign_war`/`civil_war` open on `commitment.made` to a WAR Proposition by a mustering seat. Seeds 1, 3, 4: the only WAR commit is `p_npc_089`'s own, inside the `declare` write (emits `war.declared` only, `verb_table.yaml:617`). Seed 2: six other commits to Njal's war, mostly cohorts **(dump)**. `dearth` opens on a realm-rung spell Event (B98.27-.31, R04.c6, v15 `:435`); the tip's shortfall emits nothing (`matter.py:757`) |
| B38.57 era turn rule (v15 `:319`) | F1, F19, "an era turns" (S-R01 outcome, `:298`) | OBSERVES-WITH-A-BLIND-SPOT | Rule turns need a head-seat `tenure.opened/closed` (none, F1). The `troubled` condition opens on the first non-content realm-rung opening: a realm strand opens on `march.declared` or `compliance.withheld` in every seed (readings; seed 4's is unplaced, rung `None`). So "an era turns" is met once, early, by a foreign march or a refused writ, and then stays open while the strand stays open. Nothing a principal does turns it |
| B38.60 strand concludes on its drawn degree (v15 `:319`) | F14, H4 | RESOLVES the covenant half until B28.09 (R04.c3) gives `covenant.offered` a drafting degree; PARTIAL (dispensation half) | `covenant.offered` degree None 192/181/187/187 → concludes nothing under B38.60. `dispensation.issued` Success+Overwhelming 2/2/3/7 → can still conclude on a faction-Proposition term (F18). The concluded strands whose code string ends `NG/XS` (seed 1 `3c5939e3`, seed 2 `8307aedb`, seed 3 `07de7fc1`) would read open; seed 2 `a9a11ea2` (`CP/IN`, `tenure.opened` at Success) stays concluded [inference from degrees, not run] |
| B21s.04 instrument reads emitted kinds (v15 `:321`; v12 part35_cont) | F13, F19, F2, F7 | PARTIAL for F13; CONFLICTS with its own EQUAL class for F2/F7 | Clause (2) (office on DN/DR): all deaths in these runs are cohorts, so DN reads 0 after. Clause (1) adds `war.declared`, `plot.laid`, `plot.joined` and five more to `strife_moves.yaml`; `test_strife_kinds.py:94-97` then forces a placement in `rosters.yaml` `strife_kinds` (game-read, ED-IN-0316). Does not name `tenure.closed`'s cause |
| strife_kinds lists (ED-IN-0316; `rosters.yaml:4953-4963`) | F13, F19 (DA, FA) | INDEPENDENT of planned work; the Fable plan misattributes F19 | DA's kinds (`commitment.ended`, `stance.moved`) and FA's (`travel.moved`, `residence.changed`) are `never` by the ratified list (`rosters.yaml:4960`; `01_STRIFE_KINDS_DRAFT.md` NEVER table). Their unreachability is ratified design. No planned item reaches them, so "F19 ADDRESSED" is wrong for DA/FA; DR waits on R04.c2d's named deaths |
| B51.05 strand lapse (v15 `:316`) | F14 (open-forever strands) | INDEPENDENT here | Lapse needs dormancy and no open referent; the realm strands in these runs take moves every season (74 to 121 moves) **(readings)**, so it would not fire on them [CONFIDENCE: medium] |
| B51.04/.11/.15 grievance, gathering, defiance (v15 `:316`) | F5 (no relief), F16 | INDEPENDENT of these findings' claims | Their triggers read a person's own grievance toward a holder; the runs record no `petition` answer to hunger (F5). They add occasions; whether starving cohorts petition is their realm line, not a finding here |
| B36.06 chronicle starts from a close (v15 `:308`) | F12 | INDEPENDENT of era/regime/strife | Readers' track; nothing in B51 or B38.57-.64 touches `chronicle.py` |
| v15 `:187` "ED-IN-0408's three switches built on" | (c) below | no conflict | Matches CLAUDE.md §0.2 (2026-12-14) |
| v15 `:319-320` B38.61 "switch on", B98.77 flipped | none (F1 shows no vacancy) | CONFLICTS with ED-WR-0024 R-25 (plan vs ratified design); not observable in these runs | `10_design_ruled_part4.md:120`: "`era_mandatory_vacancy` stays False and is not in B98's list"; `:37` "measured: no effect" |

## 3. Ratified-design test of BR-1 and BR-2

**What the ratified design defines** (ED-IN-0316; `01_STRIFE_KINDS_DRAFT.md` §5, §6; `rosters.yaml:4911-4963`):
- A strife move is an Event whose kind is in `opens` or `joins`.
- `opens` starts a strand alone. `joins` attaches only in company. `never` is ordinary life.
- `concludes` is the subset of `opens`/`joins` whose every code ends a case in the study (`01:71`).
- The world reading also opens by content (`check_strife_openers`, `world_q.py:7981`) and by march side (`OPENING_MARCH_SIDES`).
- `world_q.Era` is "the realm's one flow: a SCOPE over every move…" (`world_q.py:8097-8103`). B38.57 re-cuts it by rule and condition turns, and B38.59 gives it named conditions.
- B51.06's court reads **those conditions** (v14 part4 B51.06 (2): "`proceeding_input` reads the current era's conditions (B38.59 …)"). The court's **age** is a separate constant (R-7; B51.01 (4)).

**(a) A matured-term `tenure.closed` treated as non-strife.**
- *Instrument half:* a refinement, no conflict. The registry calls its `kinds` "upper bounds", and act-level signatures exist exactly to separate cases a kind cannot (`strife_moves.yaml:39-50`). The kind list says of `tenure.closed`: "a closure is a death, an expiry or a dismissal; the kind cannot say which" (`01:52`). A `cause_verb` signature is the registry's own tool. One correction: BR-1 Shape A keys on the causing act's verb, but a matured term's `causes` is `t.term.declared_by` (`matter.py:581`), the act that declared the term. The cause verb therefore reads `oblige` (145/137/174/146 a seed) or `confer` (2/0/5/0) **(dump)**, never `revoke`. Shape A works as written: `classify` reads `rd.cause_verb(e)` (`strife.py:102`), which resolves the first cause that is an act (`state/attribution.py:72-75`), so a matured term reads `oblige` and never `revoke`.
- *Game half:* the kind list's basis has changed, and ED-IN-0316 must be reopened on the record, not by stealth. When the list was ruled, `tenure.closed` counted 13 at seed 0 and 17 at seed 1 (`01:52`). Matured `oblige` terms began only with IN-10 (`matter.py:571-574`), and they now make up 98% of the kind (145 of 147 actorless closures at seed 1) **(dump)**. Both of BR-1 step 3's options keep the ratified principle ("would … strand ordinary life", `rosters.yaml:4919-4921`; `duty.*` is `never`). Option (b), a `duty.*` kind for a matured duty term, edits no ratified list at all. It is answerable at ladder step 4: the precedent is `duty.*` in `never`. Not a conflict.

**(b) Moving `covenant.offered` from `concludes` to `joins`.** This misreads the roster. The kind is already in `joins` (`:4957`), and `concludes` is derived by ED-IN-0316's rule (`01:71`), so striking it overrides the rule for one kind. The cited revert note (`rosters.yaml:4946-4947`) covers moves between `opens` and `joins`. It says reverting `concludes` is "a code edit at `Move.terminal`'s construction" (`:4948-4950`). Not needed on the tip (B38.60; degrees None). Needed after B28.09, and then it is a design choice about what a settlement is (an offer that would hold, or one accepted). The architecture answers it (step 5) without touching the rule: the covenant's acceptance is a `commit` (`verb_table.yaml:381`), and `commitment.made` is `never` (`rosters.yaml:4960`). So the person reading has no concluding kind for acceptance, and the cleanest owner is B38.60's eligibility clause. It can be extended to "a `Record`-minting terminal concludes only when its in-force reader is above 0" (B28.09's `covenant_in_force`). That is one predicate in `world_q.py` and no list edit. [ASSUMPTION; Jordan to correct]

**(c) "Three switches shipped off" against CLAUDE.md §0.2.** No conflict now:
- ED-IN-0408's text ships `court_reads_strife`, `grievance_fades` and the gathering's settings at control.
- v15 `:187` records them "built on (R01.motion) … RULED 2026-12-14", and `:316` says "**Built on**". BR-2 step 1 follows v15.

Two related settings remain off in a way v15 does not treat. Neither is observable in these runs:
- `turmoil_vassal_war_on=False` (`fixtures.py:2195`) is kept off by ED-WR-0025 (3), and v15 does not name it.
- B38.61's mark is flipped **on** at v15 `:319-320` against R-25. Under §0.2's "one without [a justification] is deleted", R-25's "measured: no effect" (`10_design_ruled_part4.md:37`) argues for deletion, not for on.

**(d) The ordering edge "B51.06 after S-R04.c3.01".** The edge is unnecessary and its premise is false. Proceedings run on the tip: 148 `proceeding_input` calls in season 0 at seed 1, through the `proceeds:` rows of `argue`, `speak`, `lie` and `tell` (`verb_table.yaml:123`, `:2168`, `:743`, `:2330`; `seam/contest.py:268-276`) **(run)**. [UNVERIFIED: how many were the chooser's believed-odds builds (`sigma.py:2721`) and how many resolutions; both read the constant.] The real dependency of B51.06's realm line is on **an emitter for a B38.59 condition**:
- the war rows read a `commitment.made` that, at seeds 1, 3 and 4, nobody but the declarer makes, and he makes it without that kind;
- the `dearth` row reads R04.c6's spell (v15 `:435`).

So the edge belongs to "B51.06's realm line after a B38.59 condition can open in a realm", not to R04.c3.

**Where the Fable briefs misread the design.**
1. BR-2 Why: "No proceeding runs in a realm today". Proceedings run; sittings do not.
2. BR-2 Hash class: "EQUAL in a realm where none does". It is a MOVER once a condition stands.
3. BR-2: "the `war` strife row is the condition most likely to read first". B38.59's war rows key on `commitment.made` by a mustering seat, not on `war.declared`.
4. BR-2 Do-not: "Do not confuse `world_q.Era` … with the `eras`/`ages` table". This is right about the age, but the court *does* read `world_q.Era`'s conditions (B51.06). The write-up's "era" as a flow is the thing B51.06 feeds into the court, so the charge that the write-up "conflated them" is half right.
5. BR-1 step 4: wrong list mechanics (above).
6. Findings table, F19 "ADDRESSED". DA and FA are unreachable because their kinds are `never` by the ratified list. That is design, not a planned fix.

## 4. Reality check against the dumps

**What the four 8-season runs show (dump, readings):**

**Era (the flow's scope):**

| seed | eras | strands | concluded strands |
|---|---|---|---|
| 1 | 3 (last open, 86 moves) | 4 | 1 |
| 2 | 1 (open, 104 moves) | 8 | 2 |
| 3 | 3 | 4 | 1 |
| 4 | 2 | 3 | 0 |

The realm-rung strand in each seed holds 74 to 121 moves and opens on the Altonian march (seeds 1 and 2) or on `compliance.withheld` (seeds 3 and 4). Every concluded strand but one ends in a run of `NG/XS`, which is `covenant.offered`. The one exception is seed 2's `CP/IN`, a `confer`.

**Regime:** `crown` on every proceeding, by the constant. The head seat's holder never changes (F1).

**Strife on the court:** `peace` on every proceeding, by the constant. Proceedings run on the tip (148 in season 0 at seed 1 **(run)**); sittings do not (F10).

**Matured terms inside strands.** I ran the world reading at 4 seasons on the tip **(run)**, `flows_in` with each `tenure.closed` whose Event has no act counted:

| seed | strand moves | matured-term closures | share | `content_hash` |
|---|---|---|---|---|
| 1 | 14 | 5 | 36% | `4b0dfae9…` |
| 2 | 13 | 5 | 38% | `b054a09a…` |
| 0 | 14 | 2 | 14% | `8fec2267…` |

The realm strand at seeds 1 and 2 is `march.declared`, `field.unopposed`, `army.arrived` (degree `Unopposed`) and four matured closures. All three seeds pass BR-1 step 3's "more than one move in ten" stop (seed 0 at 14%, seeds 1 and 2 by a wide margin), so the game half is not optional. Between 14% and 38% of the strife flow the court will read is staffing churn. In passing, seed 0's realm strand holds a `field.lost` by season 4, which H1's control ("`field.won + field.lost` 0, as today") should be re-read against. (I printed eras' conclusion, not each strand's, so S-R01's "0 today" for concluded strands is not re-read here.)

**Which findings stay true after B51.01, B51.06, B21s.04 and B38.57 to .60 land, with nothing else changed:**
- **F9, regime and age:** true. `crown` by derivation (F1), `plain` by ruling (R-7).
- **F9, strife:** true at seeds 1, 3 and 4 (`peace`). The war rows see no `commitment.made`, and `dearth` has no spell. Seed 2 may read `war` if one of the six other commits to Njal's war is a mustering seat's [UNVERIFIED].
- **F10:** true (sittings are R04.c3's).
- **F13:** true in the game reading. B21s.04 does not touch it; only BR-1's added steps do. The instrument's BR/RV columns stay inflated until BR-1 step 1 lands.
- **F14:**
  - false for covenants (B38.60: no degree) until B28.09, then true again;
  - still true for content-free dispensations (F18).
- **F19:** DN no longer counts cohort deaths (B21s.04 (2)), so DN reads 0. DR, DA and FA are still unreachable.
- **"An era turns":** met once per seed by the `troubled` condition at the first realm-rung opening, then frozen while that strand stays open, which B38.60 makes more likely.

A reader of these runs would see one turn into a troubled era near season 0 and nothing after. The reader would also see a court context that still reads `crown`/`plain`/`peace`.

## 5. Gaps this session's evidence exposes, and corrections to the Fable plan

**Gaps (observed, not covered by any planned item):**
1. **B38.59's war rows cannot see the war these runs fight.** `declare` opens the declarer's own commit inside its one write and emits only `war.declared` (`verb_table.yaml:617`, its `writes_note`). At seeds 1, 3 and 4 that commit is the only one on the WAR Proposition **(dump, world tenures)**. A `foreign_war` row keyed on `commitment.made` (v12 part41 B38.59) therefore never opens on a foreign war. Nothing in v15 covers this. It is owned by R01.motion (B38.59). The fix is a reader edit (also open on `war.declared`, or read the commit Tenure), not a new kind.
2. **The famine these runs show is not B38.59's `dearth`.** The runs' hunger is settlement cohorts dying in seasons 5 to 7. The tip emits nothing for a shortfall (`matter.py:757`). `dearth` opens on a realm-rung spell Event in its Failure band, owned by R04.c6 (B98.27 to .31, v15 `:435`). No card links the two, so after both land the court reads `famine` only in a year the realm spell fails, not when people starve. S-R01's falsifier (2) "a hunger season precedes a gathering (control: the `dearth` row off)" (v15 `:299`) shares the ambiguity: which "dearth row" is meant is not named.
3. **B21s.04 forces game-list decisions it does not declare** (§1 item 5; `test_strife_kinds.py:94-97`). The eight kinds include `plot.laid`/`plot.joined` (18 to 19 and 21 to 36 a seed) and `war.declared`. Each needs an `opens`/`joins`/`never` placement in `rosters.yaml`, which `questions_for` reads. If `joins`, it is a MOVER, and it decides whether F2's plots ever appear in a strand.
4. **S-R01's "strands concluded above 0" may read 0 after B38.60 lands.**
   - Every concluded strand in these runs but one ended on `covenant.offered`, which has no degree.
   - The one survivor (seed 2, `CP/IN`) is a `confer`'s `tenure.opened`.
   - Until a proceeding docketed by R04.c3 yields `matter.determined` at Success, the realm line depends on `dispensation.issued` with faction-Proposition terms (F18) or on `confer`.

   H4's quote of "1 of 4, 2 of 8, 1 of 4 at eight seasons" is a pre-B38.60 figure and should be marked so.

**Corrections to the Fable plan's statuses:**
- F14: PARTIAL → **covenant half RESOLVED by B38.60 on the tip, reopened by B28.09; dispensation half PARTIAL.**
- F19: ADDRESSED → **PARTIAL.** B21s.04 (2) removes cohort deaths from DN. DR waits on R04.c2d. DA and FA are `never` by ratified design, so their unreachability is not a defect to fix.
- F9: PARTIAL, but for a different reason. The missing piece is not "a proceeding runs" (proceedings run now) but "an era condition can open in a realm".
- F10: stays ADDRESSED for sittings. Its statement should say "docketed sitting", because conversation and audience proceedings run.
- Ordering constraint 1 (B51.06 after S-R04.c3.01): **drop it.** Replace it with "B51.06's realm line reads on a tree where a B38.59 condition can open" (gap 1 or R04.c6's spell).

## 6. Recommendations (each answered on the ladder where it can be)

1. **BR-2 (B51.06):** rewrite its Why, its Hash class and ordering edge 1 as §5 says. Read its realm line on the conversation and audience proceedings that run today, counting proceedings whose strife key is not `peace`. Ladder step 1: the premise is superseded by the code (`sigma.py:2218`; 148 calls a season **(run)**).
2. **B38.59 (R01.motion):** the `foreign_war`/`civil_war` opener also reads the declarer's commit as written by `declare` (`war.declared`), so a declared war is a condition from its declaration. Ladder step 5 (the architecture: one reader of "at war" already exists, `world_q.at_war`). Mark it `[ASSUMPTION; Jordan to correct]`.
3. **BR-1 step 4:** withdraw the list move. On B28.09's merge, B38.60's eligibility reads the covenant's in-force reader before a covenant offer concludes. This is one predicate at `flows_in`'s `Move.terminal`, with no edit to `concludes` or to ED-IN-0316's rule. Ladder step 5 (B38.60's eligibility clause is already the owner; the precedent is "a terminal-eligible kind with no degree concludes nothing").
4. **BR-1 game half:** take option (b), a `duty.*` kind for a matured duty term, at ladder step 4 (precedent: `duty.*` in `never`, `rosters.yaml:4919-4921`, `:4960`). It edits no ratified list and needs no `oblige` special case. Record it in R01.motion's ED block with its revert.
5. **B21s.04:** reclassify it as MOVER where a new kind enters `opens`/`joins`, and name each kind's placement in the commit body. Default by precedent (`01` §5: "a petition, a treaty or a death would otherwise manufacture strands"): `plot.*` and `war.declared` in `joins`, nothing new in `opens`. Ladder step 4.
6. **v15 `:319-320` (B38.61, B98.77):** strike the flip and delete `era_mandatory_vacancy` at S-R05's deletion group. Ladder step 1: superseded by R-25 (`10_design_ruled_part4.md:120`). §0.2 then deletes a switch measured to do nothing.

**For Jordan:** nothing new survives the ladder. If R01.motion finds that recommendation 3 cannot be built without touching `concludes`, then "does a covenant offer that would hold, but is unaccepted, conclude a strand" becomes a choice between two readings of the ratified XS code (`strife_moves.yaml:103`, ends 4). That is the only item here that could reach him.

## 7. Does the plan make era, regime and strife move play? (added after a second check)

**Verdict: strife partly, era and regime not yet, and no realm line in v15 would show the difference.** "Move play" is J-3's goal (`proposals/2026-12-07-strife-triggers-and-context-inputs/00_head.md` §1): era, regime and strife reach the six chooser channels and the court context, so a person chooses or may act differently because of them. v15 builds the mechanisms (B51.01, .02, .04, .06, B38.57 to .60) and gives their slice one outcome sentence, "wrongs and hunger become petitions, a gathering and defiance; an era turns; a strand concludes" (`workplans/valoria_workplan_v15.md:298`).

| strand of the goal | built by | would a v15 realm falsifier observe it moving play? |
|---|---|---|
| **Strife as a trigger** (a person's grievance forces an occasion; J-4, J-6) | B51.04, .11, .15 (R01.motion) | **Yes, one chain.** Falsifier (2): "one chain where a hunger season precedes a gathering", control the `dearth` row off (`:299`). One chain in the nine slices' favoured seeds is thin, but it is a FIRES line with a control |
| **Strife as court context** (`turns`, `gravity`, `unrest`; `arrangements.yaml:236-249`) | B51.06 | **No.** No falsifier reads the context a proceeding ran under. Today all 148 calls a season read `peace` (**run**); nothing in v15 would turn that into a count above 0 |
| **Era turning** | B38.57 to .59 | **No.** The outcome says "an era turns" but falsifiers (1) to (3) (`:297-299`) do not read an era. Today the era opens once, early, on a foreign march or a refused writ, and nothing a principal does turns it (§2, B38.57 row) |
| **Regime (constitution) changing what may be done** | B51.01 (reader), B51.02 (`unlawful` not offered) | **No, and it cannot yet.** Under `crown` `unlawful` is empty (`arrangements.yaml:239`), and the head seat never changes (F1), so B51.01 reads `crown` throughout. The route that changes a constitution, a Record, is **design-first only** (B51.52, `:316`); no built position changes the constitution in force. So B51.02's refusal has nothing to refuse in a shipped realm |
| **Regime as a camp of shared opinion** (channels 3 to 5: regard lean, credit, manner) | B38.17 to .23 (`creed_bodies`, `credit_form`) | **[GAP]** I did not trace these channels or their falsifiers; this section does not claim either way |

Two conditions the era needs from other tracks are missing from the dumps, so even a built B51.06 would read `peace` at three seeds of four: a `foreign_war` opener on the declarer's own commit (recommendation 2 of section 6 covers it) and a realm spell Event for `dearth` (R04.c6's B98.27 to .31; MATTER's shortfall "EMITS NOTHING", `engine/season/loop/matter.py:757`).

**What this means.** v15's own gate rule (§1.2 pt 1) says a position that makes a mechanism start carries a realm line and its switch. B51.01 and B51.06 start mechanisms and carry none. This is the gate rule applied, not a new rule, so it answers on the ladder (step 4, precedent) without Jordan. The line below is drafted as BR-7 for the harmonisation session.

### BR-7: a realm line that shows era, regime and strife moving play (R01.motion; lane WR; MOVER)

- **Goal.** Each of the three inputs is observed to change something a person or a proceeding does in a shipped realm, against a control with the input off.
- **Where it reads.** S-R01's falsifier list gains three lines; where an emitter lives on another track (R04.c4 war, R04.c6 spell), the line is read by the closer of the later of the two tracks and cross-referenced as an *also moves* line (v15 §1.2 pt 7). It is not gated on a track that cannot yet satisfy it, which §1.2 pt 4 would otherwise revert.
- **Lines** (seeds 0, 1, 2; 4 seasons; `PYTHONHASHSEED=0`; "2 of 3" as v15):
  1. *Strife input moved.* A proceeding resolved under a strife row other than `peace`: count above 0 in 2 of 3. **Control:** B51.06's switch at its control value, where every call reads `peace` (148 calls a season at seed 1, today). Instrument: the one function B51.06 reads the context through, wrapped in a scratch script and not committed (BR-2's method).
  2. *Era turned.* A second era opened by a rule or condition turn after the first season, in 2 of 3. **Control:** `era_turns` on the parent sha, which opens once. Read by `world_q.era_turns`, not by a strand's opener.
  3. *Regime moved something.* The same act refused `unlawful` under one constitution and admitted under another, **in a hand-built world** (HAND, as the proposal's §7 already specifies), plus a count of constitutions in force in the shipped realm. Expect 1 (`crown`) until B51.52 builds a Record route; the line then reads "regime does not move play in the shipped realm" and says so. That is the honest reading, not a failure to hide.
- **Do not.** Do not name a faction or a person to make a line pass (scripting drift). Do not edit B51.06 to force a non-`peace` row. Do not read a count of tables as movement.
- **Falsifier of this brief.** Land B51.06 with its switch on and the war and spell emitters absent: lines 1 and 2 must read 0, as predicted. If they read above 0 without those emitters, section 1 point 2 of this file is wrong.

## Tags

- [ASSUMPTION] Recommendations 2 to 5 are drafted answers on the ladder and are open to Jordan's correction. None is built.
- [GAP] I did not split the 148 `proceeding_input` calls into believed-odds builds and resolutions, and I did not read whether the seed-2 commits to Njal's war come from mustering seats.
- [UNVERIFIED] The post-B38.60 concluded-strand counts in §2 and §5 are inferred from Event degrees, not run. B38.57 to .60, B28.09 and B51.01/.06 were read as instruction text at `81e389745`, not built.
- [CONFIDENCE] High on the `covenant.offered` degrees, the proceeding calls, the WAR commits and the list mechanics (each counted or opened). Medium on the era-turn prediction and on B51.05's non-firing.
