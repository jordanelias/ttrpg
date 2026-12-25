# Verbs: collation of the premise check and the verb design

## Status: WORKING RECORD. Reference only; ratifies nothing, builds nothing.

For the reconciliation and planning stages (`00_register.md`). Nothing here is new design.

| source | branch @ sha | what it is |
|---|---|---|
| **P** premise check, `engine/season/verb_premise_check*.md` (12 parts) | `claude/verb-premise-check` @ `3fbfad172` (#770) | how the 75 verbs behave today |
| **D** design, `proposals/2026-12-23-verb-design/00`-`07` | `claude/friendly-cannon-gku8qu` @ `562c3a578` (#772) | proposed changes; `PROPOSED`, none built |

Read for this collation: D in full; P's head and parts 8, 10, 11 in full, part 12 in part, headings and openings of 2 to 7 and 9. Nothing was run.
Checked: `engine/season` and `modules` are unchanged from `806545a9` (the measured commit) on the collating branch; the functions of D's spot-checked here exist (see §4 for one name collision); the 16 test files it names exist.

**Possibly superseded soon:** `00_register.md` says the #773 session is re-running all 75 verbs against D and the days model, into
`proposals/2026-12-24-verb-interrogation/`. That directory was not on `claude/epic-allen-o75h44` at `552aa34ed`.

Paths are under `engine/season/` unless they start `modules/`. "Change N" is D `02_changes.md`. **W-name** is this file's label for a verb's "own work" in D `05`-`07`;
D gives those no numbers.

## 1. Shared causes

Measured by P at `806545a9`, built realm of 100 persons, seeds 0, 1, 2, four seasons each, unless the "where" column says otherwise. Run counts, not a balance measurement.

**Headline (P part 8):** 4,246 acts chosen; 1,121 succeeded (26%), 1,643 lost the draw (39%), 1,482 refused (35%). 27 of 75 verbs never chosen (10 never offered,
14 offered and always outscored, 3 queued and never acted on; part 11). 5 more chosen and never succeeded (carry, exchange, forgive, fight, surrender).
Tried directly, 73 of 75 succeeded at least once (part 10; not `knot`; `surrender` only with its siege set by hand).

| # | cause | measured | where | changes |
|---|---|---|---|---|
| C1 | No reason to act: offered, then outscored | median gap below third-best 8.0 to 10.6 points (arrest 50); temperature 0.1. Acts decided mainly by regard 1,953, occasion 691, goals/character 14; 1,588 with no part above half a point, 1,186 of them common groups. 70 standing circumstances, 19 with an answering row | P part 11; D `04` (saved runs of #770) | 8, 11, 15, 16; 10 |
| C2 | The situation never arises (an earlier link broken) | no sitting date scheduled or fired in any seed; nobody in custody in any world; `march_postures` is `storm` only, so no siege | P part 11 | 3, 7, 8, 14, 19, 20 |
| C3 | Word does not reach the person it concerns | warrant text never reaches its officer; bystander learns of a killing 20 of 70; dismissed officer 11 of 60; pardoned man 2 of 25; `dispatch` target heard 18 of 38; filled-seat appointee 60 of 60 by contrast | P parts 6, 7, 12; D `05` | 2, 3, 13, 14, 18 |
| C4 | Acts aimed at people who are not there | refused: interview 169/237, tie 64/85, train 82/126. P part 10: rules that emit one event kind are not told apart, so "absent" as the cause is D's reading | P part 8; D `04` §5 | 1, 6 |
| C5 | An impossible act rolls and "fails", then is retried; refusals forgotten each season | 39% lost the draw; heaviest refusals migrate 627/1,102, requisition 167/186 (160 unlicensed), commit 45/50, tend 86/126 (84 unfed, intended) | P part 8 | 4, 9 |
| C6 | Success reported with no matching write, or a wrong write | every account also reports an army roll; partial `succeed` destroys the claim; `revoke` makes hearers believe the revoker's seat is empty | P findings 1, 7, 9 | 5, W-revoke |
| C7 | Presence, consent or authority not asked | covenant in force against someone who never saw it (realm: 4 of 7 in force, 0 held by the counterparty); `transfer` 27 of 40 strangers emptied a hearth; `work` from anywhere (arranged world only); one unarmed person takes an undefended town | P parts 3, 4, 6; D `07` | 6, W-transfer, W-work, W-march, 20 |
| C8 | An order can be ignored at no cost; its content is thin | 0 of 48 `dispatch` orders said where to go; regard for the issuer plays no part | D `05`; P parts 7, 9 | 13, 14, 15, W-dispatch |
| C9 | What people choose to say | of 547 statements and accounts: 169 only that something exists, 231 that something failed or was refused, 147 anything else | D `06` (from #770 runs) | W-said_of, 5 |
| C10 | Armies start half-made, no unit ceiling | 2, 1, 3 armies on seeds 0-2; 2 of 10 seeds ship a unit over 10,000; opposed marches won 33/72 with an army, 62/72 without (8 seeds); untrained commander's army draws fail 54-60% | P parts 9, 11; D `02`, `07` | 19, A1, A2, W-march |
| C11 | Common people migrate with no stated need | 1,102 of 4,246 acts, about a quarter; mending 88 tries to none at PR #716 (v16 plan's search) | P part 8; D `04` §2 | 21 |
| C12 | Switched off or raising | `craft`, `thread_read` withheld; `knot` raises `Unspecified` | P part 11 | W-craft; rest held |

**Chance control for any re-read (P part 11):** redrawing the same season with nothing changed brought in 3 to 5 verbs and dropped 0 to 4. Of the settings replayed, only regard weight 0,
occasion weight 0 and temperature 5.0 showed an effect; answering every question and three scenes a lap were within chance.

**The one change seen to work (D `04` §2, a trial patched in memory, not committed):** five prompt rows together; `restore` tried 6/15/30 and mended 3/8/12 in three worlds, 0 in six runs without.
It says nothing about the other four rows.

## 2. Proposed shared changes

Size: S = a row or a few lines; M = one function and its test; L = several owners (D's scale). Every case below is unwritten and must fail on today's code first; all season-loop lane.
"Basis": **ruled** (ledger id or Jordan's answer as D or the register gives it), **rule** (Layer 1 / existing code rule), **plan** (a plan recommendation or plan call), **author** (D's own call).
Ledger rows ED-FA-0058, 0059, 0080 and ED-SE-0076 were read on `claude/epic-allen-o75h44`; all `ratified` there (D says they are `proposed` on its own branch).
"T" marks a dependence on the time model (slots, days, seasons); the model is being revised elsewhere and is not merged here.

| # | what it changes | owner files / functions | test (`tests/`) and falsifier | size | after | basis | T |
|---|---|---|---|---|---|---|---|
| 1 | Do not approach someone this person's newest claim says is absent (until the person has travelled) | `decision/options.py::opening_set`; `queries/person_q.py::present_persons` + one reader | `test_vm_s1_a_formation`: no `interview` on a fresh `absent` claim, one after a journey. Fails if absent-person refusals stay within redraw range | S | - | rule (04 §C.3); author | - |
| 2 | Someone an act is done to does not roll to notice it; `dispatch` row gains `counterparty: subject` | `epistemic.py::notice` (reads `_public_edge_ends`); `verb_table.yaml` dispatch | `test_notice_draw`: dismissed officer gets no draw. Fails if dismissed/freed/robbed hold no claim | S | - | author. Reaches nobody new | - |
| 3 | A warrant or charge reaches the named person; loader compares (kind, verb) pairs; row `dispensation: [warrant, open_case]` | `rosters.yaml: read_to_addressee`; `data/rosters.py::check_record_verb_rosters`; read by `loop/witness.py` | `test_fa_decree_binds`: officer across the realm holds the text. Fails if the accused holds the warrant text too | S | - | author | - |
| 4 | Impossible act refused, not "failed": (1) on a lost roll ask the effect whether it would have declined; (2) typed relation only where (1) cannot serve (`capture`, resisted `arrest`, empty store, ruined building; `forgive` gets its first cell) | `loop/resolve.py::_fold`; `verb_table.yaml: requires_typed`; `data/requires.py`; `queries/world_q.py::WorldReader`. Not `loop/predicates.py` | `test_in12_seize`: unlawful seizure on a losing seed is refused; computing every effect leaves the hash unchanged. Fails on any `.failed` whose effect would have declined | M, then S a row | - (lands alone, D `03`) | rule (04 §C.4); author | - |
| 5 | Four false successes (`succeed` keeps title on partial; named `discharge_troops` scales; `requisition` rounds up via `_scaled`; `create_record` earns only its event) and empty speeches not formed (M: stamp `filings` on the question) | `loop/effects_governance.py::_eff_succeed`, `_eff_requisition`; `loop/effects_army.py` (discharge); `loop/effects_information.py::_eff_create_record`, `_eff_speak`; `queries/world_q.py::filings`, `questions_for`; `decision/options.py::opening_set` | one per row, band by band; `test_u7_remit` (levy). Fails on any success event with no change behind it. Speech repair "not traced further" | S each (speech M) | - | rule (04 PART D row 5; A-81); author | - |
| 6 | No covenant on a commit older than the paper; `conspire`, `retain`, `arrest` rows require `with` | `queries/world_q.py::_covenant_strength`; three `verb_table.yaml` rows | `test_instruments`: older commitment gives no force. Fails if a run that had covenants in force has none | S-M | 1 (for the three rows) | author. A party already committed can satisfy a peace only by `release` | - |
| 7 | Only a `warrant`-marked paper licenses arrest (optional key) | `rosters.yaml: warrant_sourced`; `_eff_warrant`; `world_q.py::warrants_for`, `warrants_heard`, `papers_warranted`; `decision/options.py` `warranted` narrowing and `_WARRANT_KINDS` | `test_proceedings_residue`: errand paper licenses no arrest. Fails on an arrest citing `issue`/`dispatch`. Old saves' warrants stop licensing | M | 3 | author | - |
| 8 | Courts and councils called: (1) `matters_awaiting` = persons' cases for that bench; (2) rows `matter`, `council` -> `convene`, both place-limited; (3) `rungs_lacking` from own papers; (4) no levy without vote; (5) sitting news reaches realm; (6) row `party` -> `determine` | `rosters.yaml: occasion_answers`; `world_q.py::matters_awaiting`, `rungs_lacking`, `larders_to_requisition` | `test_authority_occasions`. Fails if councils stop being called or a sitting is called with no case. Trial of 2, 5, 6 alone: 2/1/2 sittings vs 0 | M | 3; **W-open_case** | rows: ruled (ED-FA-0057); content author. One claim per person per sitting, memory effect unmeasured | T: sitting held next season |
| 9 | A refusal bars a retry until news of the target or the claim fades | `loop/deliberate.py::_closed_by_refusal`; `queries/person_q.py::refused_before` | `test_vm_s1_c_persuasion`. Fails if someone hears a gate opened and still does not try | M | 4; read alone | author. A refusal in one office stops it through another (accepted) | T: season boundary |
| 10 | No regard on acts on oneself (except own wound / own trial); `conceal`, `survey` sign 0 | `decision/choose.py::_stance_arm`; `verb_table.yaml: regard_sign` | `test_vm_s1_d_grievance`. Fails if the wounded stop tending or the accused stop speaking | S | - | author; reverses code note CP-T05-02 (no ruling found) | - |
| 11 | Being asked is a reason to `tell`/`lie`, ranked just below a sitting one judges | `world_q.py::questions_for`, `attention_key`; `occasion_answers` row | `test_vm_s1_a_formation`: asked person ranks `tell` in top three. Fails if asked answer no more often | M | - | rows ruled (ED-FA-0057); content author | T: lap-scoped |
| 12 | Without a claim of admission, offer `petition` in place of `commit` | `decision/options.py::opening_set` | fails if fewer join factions | - | **HELD: admitting side undesigned** | author | - |
| 13 | An order unanswered at its last stage leaves the issuer a "withheld" claim (private) | `loop/witness.py` (beside `petition_ignored_by`); `person_q.suspicions` unchanged | `test_vm_s1_b_documents`: undelivered leaves nothing; delivered and ignored counts once | M | 3 | consequence ruled (ED-FA-0059); silence = open refusal is **author** | T: paper stage / deadline |
| 14 | Orders: "addressed to you and unanswered" on `comply`, `evade / defy`, `construe`; stamp issuing seat so regard is toward its believed holder; `evade / defy` sign +1 -> -1 | three `verb_table.yaml` rows + `data/requires.py`; `world_q` stamp (`issuing_seat` exists); `decision/choose.py::stance_referent` | `test_fa_decree_binds`: liked vs hated issuer rank the answers oppositely. Fails if defiance disappears (an earlier edit gave 0 in 40, quoted) | M | - (read with 13) | ruled (ED-FA-0059); mechanism author. Open: whether the addressee knows the sending seat | - |
| 15 | Defiance prompts dismissal: one row `recall` -> `revoke`; threshold stays 3 | `rosters.yaml: occasion_answers` | `test_authority_occasions`: after three ignored seasons `revoke` in top three. Fails if never tried (keep bar; H-1222 stays open) | S | 13; **W-revoke** | ED-IN-0047 (suspicion builds), ED-IN-0515 (regression); row = plan D-38; keeping 3 = author. D: read PR #704 before building | T: seasons |
| 16 | Remaining prompt rows, one at a time, in order: `fabric`->`restore`; being asked (=11); `writ`+`construe`; conclusion->`reconstruct`; unsworn seat->`retain`; army paper->six army orders; warranted paper->`seize`; `detainee`->`interrogate`; `home_away`->`move`; known front->`marshal`, `surrender`; later amends->`forgive` | `rosters.yaml: occasion_answers` (+ producers) | `test_authority_occasions`, per row: situated person ranks it top three, unsituated does not. Fails if it displaces an act that had a reason | S each | order 1 none; others: producer; 3<-14; 5<-6; 6<-19; 7<-7; 8<-prisoners; 10<-20 | ruled rows route (ED-FA-0057); D-8, D-6 roster rules; each row author | T: all weights re-read under days; army rows may be unneeded |
| 17 | Peace by letter or envoy: `peace` form via `covenant`; declared letter/envoy choice; letter delivered for peace only; offer heard prompts `release` | `instruments.yaml`; `rosters.yaml: read_to_addressee`, `choice_sourced`, `occasion_answers`; `world_q.py::side_in` (D `01` also names `at_war`) | `test_instruments`: distant enemy holds terms; homage letter does not travel. Fails if letters arrive and no war ends | M | 3, 6 | ruled (ED-FA-0058); A-21 exception stated | T: letter read within the season |
| 18 | One draw on enemy land decides who learns a letter's text (purpose `intercept:<record id>`); paper does not move | `loop/witness.py` delivery step, beside `epistemic.py::notice`; one fixture | `test_instruments`: intercepting seed. Fails if a letter crossing no enemy land is intercepted, or one crossing never is | M | 17; land fixture with 19 | ED-FA-0058 (the question put named interception); mechanism author. Fixture refuses old saves | - |
| 19 | (a) move army installer `harness/`->`boot/`; (b) an army for each faction able to raise one, units under module ceiling | `boot/realm.py`; `queries/world_q.py::ARMY`; fixtures | (a) `test_boot_module` is red today (2 of 3 fail, per register) and turns green. (b) `test_b23_land`: ceiling on ten seeds. Fails if a march raises or an army lowers the odds | M | (a) none, lands first and alone | rule (04 PART D row 53); (b) author | - |
| 20 | Weigh people not heads; keep newest front claim naming an attacker; siege posture | `world_q.py::occupying_faction`, `fronts_known`; `rosters.yaml: march_postures` | `test_march`. Fails if `marshal`/`surrender` still never offered in a world at war | M | - (D `07` adds: `restore` has mended a garrison in play first; D `02` states no such condition) | author | - |
| 21a,b | A locationless person may set out anywhere; residents of a destroyed place witness it | `world_q.py::WorldReader`; `epistemic.py::_ch_witness_key` | `test_in12_raze`. Trial: 8/8 refused today, 0/8 with (a). Fails if hungry towns never empty | S | any time | author; avoids a Layer-1 amendment | - |
| 21c | `uprooted` (hungry, homeless, in danger) -> `migrate`, offered only to them | new term + row; `decision/options.py` | removes most of ~25% of all acts | M | last and alone; before judging `restore` | **ruled (ED-SE-0076)** | - |
| 22 | Only a faction's head declares war, in a faction where some seat can wage | `loop/effects_information.py::_eff_declare`; `world_q.py::war_targets`, `grievance_creeds`, `claim_creeds`; new predicate beside `state/gate.py::may_wage` | `test_cp_t09_declare`: jarl refused, duke not, Confessor not. Removes 4 of 5 wars in saved runs | M | read 17-20 on played worlds first, or accept war-set worlds | **author** on a v16 plan recommendation; ED-FA-0080 rules nothing on it | - |
| 23 | Cases carry a hearing form: crown `legal_trial` (custody), church its forms (ban) | `loop/effects_information.py::_eff_open_case`; `loop/matter.py::dock_petitions`; one of two half-win readings (`rosters.yaml`, `data/arrangements.py::kind_at`) removed | `test_proceedings_residue`: two forms, two sentences. Fails if a prisoner still acts through an office | M | 8 | **author** (D `00`); PR #771's offence list replaces it | - |

**Stop rule (D `03` §3; author):** after 8, 10, 11, 13-16, 23, re-read R-04 and R-05 (`python -m engine.season.harness.aperture 2 --seeds 0 1 2`); if R-05 has not moved beyond redraw range, stop.
**Re-pin** `tests/_realm_goldens.py` as a plan's groups close, naming what moved it, never per change.

### 2b. Verb-only work (D `05`-`07`; all author's calls unless a basis is named)

Test column is D's "wrong if" (the falsifier); D names no test file for these.

| label | change | owner | size | after | falsifier / note | T |
|---|---|---|---|---|---|---|
| W-carry | venue starts from the seat the paper names; no bench, no venue | `world_q.py::petition_venue` | M | (plus 4) | a paper to a judge in another duchy docketed at home | - |
| W-open_case | charge binds to the wrong behind the dispute (`person_q.holds_dispute`) | `decision/options.py::opening_set` | M | **before 8** | a case on a deed that is no wrong; #771's offence list later defines wrong | - |
| W-convene | seat's ground covers the venue; date is ahead | `loop/predicates.py::_req_convene` | M | - | a duke calls a sitting in another duchy | T: dates |
| W-speak | speaker present at the matter's place | `present_at` relation on the row | M | - | an unsupported speech moves a matter | - |
| W-determine | absent accused: case waits for a seat that reaches them; adjourned sitting keeps the matter open. A-38, ED-SC-0038, A-39 kept | `world_q.py::parties_before`; `_eff_determine` | M+M | - (before any court reading) | ten rulings, one sentence; adjourned matter disappears | - |
| W-argue | a won argument leaves the listener with the position argued | `_eff_argue` | M | - | two topics leave the same claim. A-131 wider, undesigned | - |
| W-construe | a won reading counts as the answer | `rosters.yaml: writ_answers`; `person_q.WRIT_ANSWERED_KINDS` | M | 14 | order still outstanding after a won reading | - |
| W-warrant | row asks for the judging seat's own standing (`bench` basis) | `verb_table.yaml` warrant | S | - | officer lacks `arrest` next lap | - |
| W-capture | prisoner goes to nearest seat above that can hold; none or already held refused before the fight | `loop/effects_combat.py::_eff_capture` | M | (plus 4) | a win holds nobody. Gate licence read, not run | - |
| W-pardon | `brute: seat`, so no roll against the prisoner | `verb_table.yaml` pardon | S | - | pardon denied by the prisoner's roll. Act ruled ED-FA-0080; how, not ruled; nothing prompts it (undesigned) | - |
| W-release | kin tie offered only with a held wrong (need on the row) | `verb_table.yaml`; `opening_set` filter | S | - | kin disowned over nothing | - |
| W-dispatch | `errands` returns person and place; order carries the place; unanswered pair drops out | `world_q.py::errands`; `opening_set` | M | 2 | errand with no place; content of the errand from #771 | - |
| W-defy | failed defiance leaves the order standing and says so (trace readers of `compliance.yielded`) | not named by D | S | 13, 14 | suspicion below 3 after three ignored seasons | T: seasons |
| W-confer | offer only to individuals (stamp with `state/gate.py::may_sit`); empty seat rolls against the task alone | `world_q.py::questions_for`; draw (P part 7 puts the stand-in at `seam/wrappers/sigma.py:1507`) | M+M | - | seat offered to a group; empty seat resists | - |
| W-revoke | the dismissed officer's ban makes no claim about the revoker's seat | `loop/effects_governance.py::_eff_revoke` | M | **before 15** | hearers believe the revoker's seat empty. H-207 limits who can be dismissed (13 pairs, seed 0); read PR #704 | - |
| W-lossy | condition stays within scale | `person_q.py::lossy_copy` | S | - | a half-good look reports above scale | - |
| W-surveil | the watch adds no difficulty (else let its result stand as noticing) | `epistemic.py::notice` | S | - | best watch sees less than a bystander | T: "a season's watch" |
| W-reconstruct | producer from `conclusion_cites`; remove it from the `lead` row | `person_q.py`/`world_q` producer; `occasion_answers` | M+S | 4, 16 | still no conclusion in three worlds, two seasons | - |
| W-interview | drop `interview.disclosed` from `told_on_kinds` | `rosters.yaml` | S | (plus 1, 11) | asked answer no more often than not asked | - |
| W-said_of | drop existence, own failures, refusals, "a conclusion was reached" after subject's deeds are added; a conclusion naming a person first; a wish stays a wish. H-1462 untouched | `person_q.py::said_of`; `rosters.yaml`; `loop/witness.py::_told_items` | M | - | after `reconstruct` then `utter`, nobody holds the name | - |
| W-tell | prefer a claim the listener is not believed to have witnessed; make row capability and roll agree (`copying` vs `argue`) | `opening_set`; `verb_table.yaml` or `sigma.py` | M | W-said_of | non-adding tellings stay the majority. A-122, ED-IN-0282 kept; ED-IN-0327 mechanism unruled | - |
| W-lie | (a) lie leaves out existence; (b) check what was told against what the listener already saw; (c) a lie about who did it | `person_q.py::lie_said_of`; `world_q.py::contradicted_tellers` | S+S+M | (a) lands with (c); (c) after courts rule in play | a listener who saw the truth thinks nothing of the liar. (c) precedent D-44/D-45, author | - |
| W-create_record | optional key naming the person concerned, so delivery leads to `give` | `rosters.yaml: record_kinds`; `_eff_create_record` | M | W-said_of, 5 | no account ever given | - |
| W-forge | best result harder to detect | `rosters.yaml: forge_quality` | S | - | `research` exposes both equally often | - |
| W-conceal | offered only to holder of a hidden deed or a live plot; recorded about the actor | `verb_table.yaml`; `opening_set`; `_eff_conceal` | M | (plus 10) | someone with nothing to hide takes cover | - |
| W-commit | second commit to the same thing refused | `_eff_commit` | S | - | it succeeds | - |
| W-covenant | maker's own commit opens in the same write | `_eff_covenant` | S | (plus 6, 17) | in force and a party holds no claim | - |
| W-oblige | seat must be held; screen word "pledge", code name unchanged | `loop/predicates.py::_req_oblige`; view label | S | - | empty seat accepts | - |
| W-retain | second oath to same seat refused | `_eff_retain` | S | 6, 16 | sworn person holds no claim of it | - |
| W-conspire | first win opens both commitments. ED-IN-0282 kept | `_eff_conspire` | M | 6 | a plot with one member | - |
| W-forgive | difficulty reads `person_q.held_against` | `seam/wrappers/sigma.py::_grievance_of` | S | (plus 4) | large grudge drops as easily as small | - |
| A1 | split troops into units under `MAX_TROOPS_PER_UNIT` | `modules/mass_battle/armyrecord.py::_organise` | M | - | 25,000 men in fewer than three units | - |
| A2 | raise to peace strength, not full | `modules/mass_battle/troop_types/presets.py::plan` | M | - | - | - |
| W-custody | the four army orders anyone may give as themselves refuse a prisoner (H-293; read, not run) | with change 4 | - | 4 | - | - |
| W-order_unit | partial keeps the first ordered field that differs | `loop/effects_army.py::_apply` (but see §4) | S | - | half success refused | - |
| W-march | no side when the marcher is the only claimant with no fit unit; offer narrowed the same way. No war-cause test (ED-IN-0317) | `loop/sides.py::sides_of`; `world_q.py::fields_in_reach` | M | (plus 19, 20) | lone officer marches; army still lowers odds | - |
| W-surrender | siege wears walls by a share each time; answer may come next season | `loop/effects_combat.py::_siege`; `world_q.py::siege_pressed_by` | M | 20, 16 | besieged, outmatched holder not offered it. Act ruled ED-FA-0080; how, not ruled | T: seasons |
| W-marshal | read the order for the target place; units with none use it; screen word "battle orders" | `seam/wrappers/mass_battle.py::field_input`; `modules/mass_battle/massbattle.py::_oob_unit` | M | 16, 20 | order high vs absent, same ending | - |
| W-challenge | face-to-face challenge stands, roll decides how it lands; counts as served; no second while open. Insult is a ground (ruled) | `_eff_challenge`; `world_q.py::served_at` | M | - | spoken, unanswered, never counted declined | T: lapse |
| W-accept | one "still open" reading for prompt and typed cell | `world_q.py::challenges_heard`; row | M | - | a fought challenge fought twice | - |
| W-work | swap minimum-condition check for `present_at` (data only) | `verb_table.yaml` work | S | - | cannot work a new harbour, or can from two provinces | T: long jobs use days |
| W-craft | offer on a workshop where the person stands, make its product, remove the switch in the same commit | switch, offer, recipe | L | **last; a workshop must exist** | person at a stocked smithy not offered | T: long jobs |
| W-tend | round last healing point up; decline on own claim the store is empty (D `04` §5) | `effects_combat.py::_eff_tend`; offer | S+S | - | fed patient one point short cannot be tended | - |
| W-build | move one plan's paying place (new worlds only) | `venues.yaml` | S | W-work | built and worked, never usable | - |
| W-train | roll reads teacher's rank | `seam/wrappers/sigma.py::contest_input` | M | (plus 1) | absent pupils still lead refusals | - |
| W-move | bad roll costs an extra leg; only an obstacle turns back (H-1343: difficulty is Jordan's to correct) | `loop/effects_migration.py::_eff_move` | M | **lands with days season** | any of 200 clear one-step trips turns back | T |
| W-transfer | one relation on the giving store: hold, live there, or govern by seat | `data/requires.py`; `WorldReader`; row | M | - | a seatless stranger empties a hearth. Theft out of scope | - |
| W-exchange | other store's holder is rolled against; unheld refuses; offer only goods heard of | relation from W-transfer; `world_q.governing_hold`; offer | L | W-transfer | two stores neither the actor's still swap | - |
| W-requisition | amount = known shortfall. Council licence stays (ED-WR-0025) | offer / `_eff_requisition` | S | (plus 5, 8) | licensed half takes nothing; levy tried without vote | - |

## 3. The 75 verbs

Verdict: **H** holds, **P** partly, **N** does not (P part 12, from logs; P's head gives a differing code-reading verdict beside it, summarised in the note).
Play: tries (succeeded/lost/refused), or never chosen with why: **NO** never offered, **OS** outscored, **Q** queued only. Changes: numbers from §2, labels from §2b. "-" = D proposes no change.

| verb | today | play | needs |
|---|---|---|---|
| petition | P; filed and held, no grant/refusal | 57 (57/0/0) | - (12 adds a use, held) |
| carry | P; venue from carrier's place | 1 (0/0/1) | W-carry, 4 |
| open_case | P; any claim is a charge; accused not told | 10 (3/0/7) | W-open_case, 3, 23 |
| convene | P; bench mostly does not hear | never, Q | W-convene, 8 |
| speak | P; uncited speech moves nothing | never, OS | W-speak, 5 |
| determine | H; sentence restricts nothing; never reached | never, NO | W-determine, 8, 23 |
| argue | H; topic argued has no effect | 265 (71/149/45) | 1, W-argue |
| construe | P; reading applies to nothing | never, OS | W-construe, 14, 16 |
| warrant | P; officer never told | 1 (1/0/0) | W-warrant, 3, 7 |
| arrest | P; presence not asked; errand licenses it | never, OS | 1, 4, 6, 7 |
| capture | P; may hold nobody | never, OS | W-capture, 4 |
| interrogate | P; yields a grade only | never, NO (no prisoner) | 2; 16 once prisoners exist |
| pardon | P; rolled against the prisoner | never, NO | W-pardon, 2 (service on hold) |
| release | P; own things only; kin disowned | 20 (20/0/0) | W-release, 17 |
| issue | H; roll changes nothing for the ordered | 7 (2/5/0) | - (no verb changes a standing rule: a gap) |
| dispatch | P; no destination | 34 (33/0/1) | W-dispatch, 2 |
| comply | P; obeying a decree performs nothing | 11 (6/5/0) | 14 |
| evade / defy | P; worse than ignoring | 11 (6/5/0) | W-defy, 13, 14 |
| confer | H; no say for appointee; vacant seat "resisted" | 16 (4/1/11) | W-confer, 2 |
| revoke | P; misinforms about the revoker's seat | never, OS | W-revoke, 2, 15 |
| succeed | H (P head: partial loses the claim for good) | never, NO (no seat fell empty) | 5 |
| establish | H | 28 (14/14/0) | - |
| declare | H; war only; anyone who can send troops | 5 (5/0/0) | 22 (with 2, 17) |
| examine | H; can report impossible condition | 35 (8/4/23) | W-lossy |
| research | H | 68 (32/31/5) | - |
| surveil | P; watch misses most | 31 (14/17/0) | W-surveil |
| reconstruct | P; later statement omits the doer | never, NO | W-reconstruct, 4, 16 |
| interview | N; mostly asked of the absent | 237 (18/50/169) | W-interview, 1, 11 |
| survey | N; faction sheet, not land | 42 (14/20/8) | 4, 10 (place sheet undesigned) |
| utter | P; room learns only on success | 146 (67/75/4) | W-said_of |
| tell | P; most honest tellings deliver nothing | 139 (37/86/16) | W-said_of, W-tell, 11 |
| lie | P; cannot be exposed | 48 (15/30/3) | W-lie |
| create_record | P; false army-roll event; never handed on | 214 (108/98/8) | W-create_record, W-said_of, 5 |
| forge | P; holds for papers | 213 (127/70/16) | W-forge |
| conceal | P; hides own name only; offered on anything | 90 (36/50/4) | W-conceal, 10 |
| destroy_record | H | never, Q | - (fed by W-create_record) |
| seize | P; holder mostly never learns; papers only | never, OS | 2, 4, 7, 16 (H-295 land: unruled) |
| commit | P; pledge lost to the dice; admission | 50 (4/1/45) | W-commit; 12 held |
| covenant | P; in force unseen; maker unbound | 141 (64/77/0) | W-covenant, 6, 17, 18 |
| oblige | N; binds only the actor (H-298) | 165 (14/132/19) | W-oblige |
| retain | P; sworn while elsewhere, not told | never, OS | W-retain, 6, 16 |
| conspire | P; first win makes a plot of one | 268 (48/208/12) | W-conspire, 6 |
| forgive | P (P head: holds) | 3 (0/3/0) | W-forgive, 4; amends undesigned |
| tie | H; one-sided | 85 (5/16/64) | 1 only (held) |
| knot | N; no effect, raises (H-182) | never, not runnable | **held** |
| thread_read | P; switched off | never, NO | **held** |
| recruit | P (P head: holds; shipped army far above peace target) | never, OS | 4, 16, 19, A2 |
| form_unit | H | never, OS | 16, 19, A1, W-custody |
| assign_troops | H; no ceiling | never, OS | 16, 19, A1, W-custody |
| disband_unit | H | never, OS | 16, 19, W-custody |
| discharge_troops | H; partial sends full number | never, OS | 5, 16, 19 |
| order_unit | P; all 24 game-formed tries failed | never, OS | W-order_unit, 16, 19, W-custody |
| march | P; needs no troops; army can weaken | 78 (51/0/27) | W-march, 19, 20, A1 |
| marshal | N; order dropped with an army | never, NO | W-marshal, 16, 20 |
| surrender | N; cannot succeed in play | 1 (0/0/1) | W-surrender, 20, 16 |
| seize_place | P; head count decides | 13 (8/5/0) | 20 |
| raze | P; people left nowhere, unaware | never, Q | 4, 21a,b |
| fight | H; bystanders often miss a death | 1 (0/0/1) | - |
| challenge | P; face-to-face never reads declined | 24 (4/8/12) | W-challenge |
| accept | P; declined or fought can be accepted | 2 (2/0/0) | W-accept |
| riot | P; no crowd | 50 (2/46/2) | - |
| sabotage | H; never offered | never, NO (holder unknown) | 4; no row |
| work | P; from anywhere; new building refused | 32 (7/18/7) | W-work |
| craft | H by hand (P head: offered to nobody) | never, NO (switched off) | W-craft |
| tend | H; unfed refusals intended | 126 (11/29/86) | W-tend |
| restore | H; prompt too narrow | never, OS | 16 (row 1); judge after 21c |
| build | P; no right or presence asked | 25 (6/14/5) | W-build, W-work |
| found | P; no right asked, nobody lives there | 13 (4/9/0) | - |
| train | P; teacher need not have skill | 126 (17/27/82) | W-train, 1 |
| move | H; next-door trips often fail (D: ~64%) | 16 (3/12/1) | W-move, 16 |
| migrate | H; mass repeat moves | 1,102 (165/310/627) | 9, 21c |
| give | P; paper or land, not goods | 3 (1/2/0) | 4 |
| transfer | P; no authority asked | 5 (2/2/1) | W-transfer |
| exchange | P; other side never asked | 2 (0/0/2) | W-exchange |
| requisition | P (P head: holds by hand) | 186 (5/14/167) | W-requisition, 5, 8 |

**Where D leaves a premise-check finding unaddressed** (seen in the material read; not a full cross-check): `fight` bystander notice for a killing (P finding, `covert_kinds`);
`build`/`found` no right to the site; `issue`'s roll; `comply` with a decree performing none of it (D `05` keeps "opens a duty"); `conceal` covering only one's own name; `craft` recipes beyond the workshop case.

## 4. What edits the same file or function

Derived from the owners D names (§2, §2b); not traced further into the code. **Same function or row: one builder, in order.**
**Same file, different function:** D does not address it; per this collation's brief, do not run them as separate concurrent tracks without a merge owner.

### 4a. Same function, roster key or row

| point | changes | order D states |
|---|---|---|
| `decision/options.py::opening_set` (the hottest) | 1, 5 (speech), 7 (narrowing), 8.4, 12, 21c, W-open_case, W-release, W-conceal, W-dispatch, W-tell, W-exchange, W-craft, W-tend; possibly W-requisition | W-open_case before 8; 21c last |
| `rosters.yaml: occasion_answers` | 8, 11, 15, 16 (every row), 17, 21c, W-reconstruct | 16 one row at a time; only the first matching row counts, so #771's rows must not duplicate a situation |
| `world_q.py::questions_for` (stamps) | 5, 8/16 producers, 11, 14, W-confer | - |
| `rosters.yaml: read_to_addressee` | 3, 17 | 3 -> 17 |
| `loop/witness.py` delivery / post-read | 3 (reader), 13, 18 | 17 -> 18 |
| `epistemic.py::notice` | 2, 18 (beside), W-surveil | - |
| `data/requires.py` + `world_q.py::WorldReader` | 4 step 2, 14, 21a, W-transfer, W-exchange | W-transfer -> W-exchange |
| `verb_table.yaml` rows | arrest: 4, 6 / conspire, retain: 6 / comply, defy, construe: 14 / forgive: 4 / conceal, survey: 10 / dispatch: 2 | 6 after 1 |
| `loop/effects_information.py::_eff_create_record` | 5, W-create_record | 5 first (D `06`) |
| `_eff_open_case` | 23 (W-open_case is in `options.py`) | 8 -> 23 |
| `loop/effects_governance.py::_eff_requisition` | 5, W-requisition | - |
| `person_q.py::said_of` | W-said_of (used by utter, tell, create_record) | before W-tell, W-create_record |
| `loop/effects_army.py` | 5 (discharge), W-order_unit, W-custody | - |
| war declaration: `_eff_declare` + 3 prompts | 22 (also touches `world_q` beside 17, 20) | after war/peace reads |

### 4b. Same file, different functions

| file | changes |
|---|---|
| `queries/world_q.py` | 4, 5, 6, 7, 8, 11, 14, 17, 19, 20, 21a, 22, W-carry, W-determine, W-dispatch, W-confer, W-lie, W-march, W-surrender, W-challenge, W-accept, W-exchange |
| `rosters.yaml` | 3, 7, 8, 11, 15, 16, 17, 20, 23, W-construe, W-interview, W-said_of, W-create_record, W-forge, W-reconstruct |
| `verb_table.yaml` | 2, 4, 6, 10, 14, W-speak, W-warrant, W-pardon, W-release, W-tell, W-conceal, W-accept, W-work, W-transfer, W-craft |
| `loop/effects_information.py` | 5, 7 (`_eff_warrant`), 22, 23, W-determine, W-argue, W-commit, W-covenant, W-conspire, W-conceal, W-challenge, W-create_record |
| `queries/person_q.py` | 1, 9, W-lossy, W-said_of, W-lie, W-reconstruct, W-construe |
| `loop/effects_governance.py` | 5, W-revoke, W-retain, (W-confer) |
| `loop/predicates.py` | W-convene, W-oblige |
| `loop/effects_combat.py` | W-capture, W-surrender, W-tend |
| `seam/wrappers/sigma.py` | W-train, W-forgive, W-tell, (W-confer) |
| `decision/choose.py` | 10, 14 |
| `data/fixtures.py` (old saves refused) | 18, 19: land together |
| `modules/mass_battle/` | A1 (`armyrecord.py`), A2 (`presets.py`), W-marshal (`massbattle.py`): three different files |
| test files | `test_instruments` 6, 17, 18; `test_authority_occasions` 8, 15, 16; `test_proceedings_residue` 7, 23; `test_fa_decree_binds` 3, 14; `test_vm_s1_a_formation` 1, 11 |
| `tests/_realm_goldens.py` | nearly every change moves the hash; one re-pin owner per group |

**Name check for the planner:** `_apply` exists twice, `loop/effects_army.py:60` and `modules/mass_battle/armyrecord.py:745`. D gives W-order_unit to the loop one, which is the shared body of all
six army effects; confirm where the field is chosen before assigning. There is no `_eff_discharge` by that name; discharge runs through `_apply` and the module.

**Isolated on D's owners** (no other change names the file): W-move (`effects_migration.py`), W-build (`venues.yaml`), A1, A2, 19a (`boot/realm.py`),
W-march's `sides.py` half. Change 9 is alone in `deliberate.py` but also reads through `person_q.py`.

**Dependency chains (D `03`):** 3 -> {7, 8, 13, 17}; 7 -> `seize` row; W-open_case -> 8 -> 23; W-determine and 8 -> court readings -> W-lie(c); 13 -> 15 <- W-revoke; 4 -> 9;
1 -> 6 -> 17 -> 18; 19b -> army rows; 20 -> `marshal`/`surrender` rows; 21c -> judge `restore`.
**Order conflict D reports with another plan draft (#768):** news changes (2, 3, 7) cannot follow courts and orders.

## 5. Held, unverified, or not ruled

**Held**

| item | until |
|---|---|
| change 12, joining a faction | admitting side designed (prompt; one act or two). The joiner's half alone would end joining |
| pardon of a sentence of service | Layer-1 amendment (04 §C.2); D recommends waiting |
| sitting called and held in one season | the days season's amendment |
| `tie`, `knot`, `thread_read` (ED-IN-0515 also names `telling_privacy`) | Jordan |
| `craft` | a workshop exists |
| `forgive` prompt from amends; a `survey` sheet for a place; what prompts mercy; how far character outweighs circumstance | a design; the last after the stop rule |

**Calls D took that Jordan has not ruled** (D `00`, `02`)
- Crown courts sentence to custody, church courts to a ban (23). PR #771's offence list chooses otherwise.
- A person may lie about who did a deed (W-lie c); cited to D-44/D-45, closed by tests, not by Jordan.
- A bad throw slows a journey, not turns it back (W-move). D names it the likeliest to be overruled (H-1343).
- Silence counts like open refusal (13). Threshold of three before dismissal is prompted (15).
- Head may declare if any seat of the faction can wage (needed for the Church); and "only a head declares" itself (22).
- Verb names in code unchanged; only screen words (W-oblige, W-marshal).
- 4 rules that facts about others' rights stay world-only, state of a thing stood beside becomes a belief.

**Ruled, with limits**
- ED-FA-0080: pardon, surrender, succeed may be built. Rules nothing on how they work, or on who declares war.
- ED-FA-0059: regard affects obedience; disobedience has consequences. Mechanism not ruled.
- ED-FA-0058: peace by letter and envoy. ED-SE-0076: common people move only when hungry, homeless or in danger.
- ED-IN-0515: keep the 25 verb rows; `restore` and `revoke` at zero are regressions to repair. Still open there: redefining `corpus_run` check R3.
- ED-FA-0057 (rows and the `occasion` term). The days season was accepted as the one to design around (register; D `00`), not as built.

**Not on D's branch or not reconciled with it**
- D does not carry the #773 rulings' ledger rows and did not compare #773's adjudication with itself (register).
- #771 (content) is not final; D leans on it for offence list, order kinds, mercy cards.
- The time model is being revised (#769; register says a new part will supersede parts 3 to 11). Every **reason** change (8-18, 21c, 23) was scored under five laps and one scene a lap; D says repeat each "offered but outscored" reading under days and tune no row weight before then.

**Unverified**
- No season was run with any change except the mending rows; no suite run. Change 4's fold rule not run (65 effect functions scanned, helpers not traced).
- No verdict, arrest, interrogation or pardon has been seen in play or trial; past `determine` is read from code.
- Whether the addressee knows which seat sent an order (14); whether the gate admits a kept title (5, `succeed`); `capture` through a seat above; whether a false conclusion survives telling; whether a besieged holder hears in time; whether a mended building was a garrison.
- Trials: two seasons, three seeds; direction only. `forge`, `survey`, `surveil` figures quoted from #770, not recounted.
- No campaign-level balance instrument exists (`balance_oracle.py` retired).
- Untrained people fail routine acts about 60% of the time (H-424); affects `tend`, mending, travel; no change proposed.
- P: chains were not tested verb by verb in a played season; logs and probe scripts are not in the repository; its reviewers were the same model family as its author.

**Differences inside the sources, for the adjudicator**
- `revoke` before PR #704: "4 tries to none" (D `02` 15, `04`) vs "4, 8 and 9 times" (D `05`; likely per seed, not stated).
- Ending a war: D `01` names `world_q.py::at_war` as the one edit; D `02` 17 names `side_in`.
- Change 20's precondition about a mended garrison appears only in D `07` `surrender`.
- D `03` §3 counts 23 among changes "that need no decision"; D `00` lists its sentence as a call to overrule.
- Live fault on `main`, independent of D: `tests/test_boot_module.py` fails 2 of 3 (`boot/realm.py` imports `harness/`); fixed by 19a.
