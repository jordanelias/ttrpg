# Trace audit (independent)

Auditor: independent trace auditor; did not build the trace. Subject: /tmp/claude-0/s/820534643000/scratchpad/trace/
Repo HEAD at audit: d639f6682; tree hashes engine/season 88c44522, modules 005eba24, module_contracts a6ddd64f -- IDENTICAL to the
traced trees named in trace/README.md (checked with `git rev-parse HEAD:<path>`).
Committed outputs snapshotted to /tmp/claude-0/s/820534643000/scratchpad/audit/committed/ before the one re-run.

Row format: item | axis | verdict | evidence | correction

## Rows

### Axis 1 LOGIC -- hand re-derivations (batch 1: summary §0 scariest asymmetries + spot checks)

| # | item | axis | verdict | evidence (opened / run) | correction |
|---|---|---|---|---|---|
| 1 | FINDING A: standing gap has no production input | logic | CONFIRMED | `decision/options.py:1847-1866` standing_of = `scale if paired==0`; `person_q.py:2830` pairs on PERSON_PREDICATES = `rosters.yaml:792` [heritage, grade, church_standing, office, residence]; DYNAMIC sites resolve to Event kinds (`witness.py:444` f.kind), Tenure kind `hold` (`gate.py:2030`, docstring says t.kind is `hold` for every seat) and requires-form predicates (`requires.py:691`); run_probe.json: 12,645/9,108 told_by claims exist on seeds 0/1, NONE with a PERSON_PREDICATES predicate | none; but add: standing_of's ONLY runtime caller is `matter.py::_standing_crossings` (callers grep), so the dead input kills exactly one consumer chain (standing.band_crossed -> world_q.occasioned_by) |
| 2 | `scar.taken`/`scar.healed` log-only, unread | logic | CONFIRMED (status) / WRONG (framing) | `resolve.py:1117-1119`, `:1151-1153` Event built, `w.log.append` only; comment `:1139-1143` says it is DELIBERATELY not in resolve's return so WITNESS "fans it to nobody", pinned by `engine/season/tests/test_g4_no_op_receipt.py:289 test_scar_taken_event_deposits_no_claim` | reclassify from "scariest asymmetry" to INTENDED-AND-TESTED (moral layer kept out of WITNESS, #353 §9.3 as quoted at `person_q.py` agreement docstring). Not a work item unless Jordan reverses the design |
| 3 | `_conviction_crisis` silent write of Person.conviction | logic | CONFIRMED (status) / WRONG (framing) | `resolve.py:1176-1182` docstring: shipped arm `rule` = "NOTHING EMITTED (on the scar's precedent...)"; `drawn` arm emits `conviction.moved` into `events` (`:1297`). BUT matrix row `write_matrix.yaml:273-278` Person.conviction declares `emits: conviction.moved`; the gate only enforces emits at MATTER (`world.py:1619-1628`) so an ACTS write may omit it | keep as a REAL but documented asymmetry: declared emission not produced at the shipped arm. Owner = `loop/resolve.py` (fold) + matrix row; a ruling only if the `rule` arm should tell |
| 4 | `_drawn_crisis` writes scar under the conviction row | logic | CONFIRMED | `resolve.py:1286-1293` record_kind Person fieldname conviction, fields=("conviction","scar") | hygiene; matrix row Person.scar exists (`write_matrix.yaml:296`) so the scar half is written under the wrong row only at the non-shipped `drawn` arm |
| 5 | `standing.band_crossed` log-only (return discarded) | logic | CONFIRMED (status) / WRONG (framing) | `matter.py:397-400` builds+logs, appends to `out`; `matter.py:591` bare call; comment `:590` "Logged and kept out of `emitted` (nobody witnesses another's standing)"; matter returns `emitted` + `_emitted_by_write` only (`matter.py:1086-1090`) | log-only is the stated design; the real defect is upstream (FINDING A: it can never fire). Reader `world_q.occasioned_by` reads it from the log, so it is not unread |
| 6 | `claim.deposited` log-only but log-read | logic | CONFIRMED | `witness.py:818-821` emits; `world.py:1779-1780` buffers only `step is Step.MATTER`; comment `matter.py:1081-1085` says deliberately not fanned (loop); `matter.py:396` last_emission_of reader | none (intended; correctly not flagged as unread) |
| 7 | `person.individuated` log-only AND unread | logic | CONFIRMED | `census.py:89-92` emits at CENSUS; driver order `driver.py:400` census after last witness; CENSUS step not buffered (`world.py:1779`); no runtime reader by grep | real asymmetry: an individuated person is never witnessed by anyone (hole_register H row cited by builder). Owner `loop/census.py`/driver step order (Layer-1 §A.2 step order -> Jordan if moved) |
| 8 | `finding.none` field_read_never_written | logic | CONFIRMED (with builder's caveat) | `rosters.py:923` UNDEPOSITED_KINDS; `person_q.py:444` PAIRED_KINDS derived set; `:373` set-membership test. The reader is a SET test over a derived roster, so it does not read finding.none specifically | downgrade to hygiene: a derived-roster membership, not a reader that expects the kind; no consumer is starved |
| 9 | `bond.formed` emitter unreachable | logic | CONFIRMED | `verb_table.yaml:2477` tie / knot; rosters.json resolvable 69/70 | none |
| 10 | `Rung.yield` written never read | logic | CONFIRMED | `matter.py:914-922` setattr in gate lambda; grep `"yield"`/`.yield` in non-test engine/season: only carriers `_DECLARED`, world.py step table, unrelated literals; comment `:921-922` "a receipt field a chronicle may print; no reader in the loop branches on it" | hygiene (intended record); yield.taken Event IS fanned |
| 11 | `Date.fired` written never read | logic | CONFIRMED | `calendar.py:60`; calendar selects on `due_at == tick` (`:45`) so a date fires once without reading `fired`; only readers harness `probes.py:1570`, `storybar.py` | hygiene |
| 12 | `Date.convening_attached` / A0163 ONE-WAY | logic | CONFIRMED | `effects_governance.py:531`; grep finds no other site; engine's own `matrix_rows_without_a_field()` (run) lists ConveningCondition.attached as unmodelled | hygiene; matrix row names a key no code uses (row drift) |
| 13 | `Office.upkeep` / `Office.binds` read never set | logic | CONFIRMED | io_sites K4c.133/136 agree (attr-store 0, ctor-kwarg 0); builder's `realm.py:2077-2085` check | real: a reader branch that can never take its non-default arm; owner = boot/realm (cast) or delete the field |
| 14 | `Act.stratum` / `Act.contests` / `Act.changes` read never set | logic | CONFIRMED | only production Act constructions `choose.py:1402`, `realm.py:1143`, `options.py:654`, `sheet.py:332`, `choose.py:361`, `mass_battle.py:559` pass none; `carriers.py:744-757` comment says the sole explicit stratum caller is probes.py; `resolve.py:1957` sentinel test | hygiene (dead branches); `Act.stratum` sentinel is a CONVENTION defect already self-documented |
| 15 | matrix rows naming no field | logic | CONFIRMED | ran `matrix_rows_without_a_field()`: absent=[Person.claim_ledger, Person.coherence, Proposition.*], unmodelled includes Act[].returned, ConveningCondition.attached, Date.*, DocketItem.* | none |
| 16 | `World.docket` written under row `DocketItem.matter` listed as "gated write under ANOTHER field's row" | logic | WRONG (false positive) | `calendar.py:68-71`: appending a DocketItem dict to `w.docket` IS the (DocketItem, matter) write; DocketItem is dict-modelled (instrument: unmodelled) | drop from the asymmetry list (attribution artefact of dict-modelled kinds); same for `matter.py:577` |

### Axis 3 COMPLETENESS -- the one re-run (`bash trace/run_all.sh`, no `--probe`)

| item | axis | verdict | evidence | correction |
|---|---|---|---|---|
| rebuild reproduces committed tables | completeness | CONFIRMED | `bash run_all.sh` 6m02s exit 0 at HEAD d639f6682 (traced trees identical); `cmp` of all 17 outputs vs the pre-run snapshot in audit/committed/: 17/17 SAME; script sha256 unchanged | none. run_probe.json was NOT regenerated by this (no `--probe`); its content hashes are the builder's single run |

### Axis 1 LOGIC -- batch 2: edges and folds rated LIVE / flagged

| # | item | axis | verdict | evidence | correction |
|---|---|---|---|---|---|
| 17 | Family E link test is a SUBSTRING test | logic | WRONG (method) | `trace/build_edges.py:388-397`: hop type `token` is `ok = tok in src` (docstring/comment text counts); `calls` is a `name(` regex. 6 chains are HAND-CHOSEN (`CHAINS`, :250-325), not enumerated | relabel token-only hops LINK-BY-NAME, not LIVE; E family is a sample, not coverage |
| 18 | E0041 `_eff_recruit -> mass_battle.resolve` "names `mustered`" LIVE | logic | WRONG | `seam/wrappers/mass_battle.py:455` `mustered` there is `world_q.mustered(w, rung, subject)` (a commit∩contain QUERY), a homonym of nothing recruit writes; the real reader of the army Record is `_order_of_battle` (`mass_battle.py:244-249`, `w.records[rid].subject_matter`), a hop the chain omits | status LINK-UNVERIFIED; add hop `Record.subject_matter -> mass_battle._order_of_battle` |
| 19 | E0036 `_eff_march -> Person.weight` LINK-UNVERIFIED (spot check 9) | logic | CONFIRMED (hop) / WRONG (chain conclusion) | no weight write in `_eff_march` (grep: only `matter.py:792,845` write weight; `famine_loss=0` shipped `fixtures.py:729`, so weight only regrows). BUT `mass_battle.py:246-247` sizes an army-Record side's order of battle by `fit = p.body/full` per cohort, and its docstring `:237-238` says a lost field makes "the next field this army fights ... that much smaller" | battle -> next field IS closed through BODY for army-Record sides; open only for headcount sides (`_fed` sums weight, `:409`). Spot check 9's "read from ... the army Record (mustered)" is wrong |
| 20 | E0051 `standing_of -> _standing_crossings` and E0052 `standing.band_crossed -> occasioned_by` LIVE | logic | WRONG | the builder's own FINDING A (confirmed row 1): standing_of returns `condition_scale` for every person, so no band can cross; run=0 | status should be DEAD-BY-INPUT (code path exists, input never produced); the edge table contradicts summary §0 |
| 21 | C0063-C0066 query -> `score_parts._pursuit_parts` / `score_parts.history` LIVE | logic | WRONG | `grep -rln score_parts engine modules tools`: importers are `decision/choose.py` (docstring mention only, :564/:572), `tests/test_self_knowledge.py`, `tests/test_voices.py`; no runtime caller | status TEST-ONLY |
| 22 | C0067-C0075 query -> `decision/sheet.py` (account, chronicle, creation_sheet, development_space, situation) LIVE | logic | WRONG (for the loop) | importers of `decision.sheet`: `harness/scenarios.py:53`, `harness/play_surface.py:60`, `harness/governance_spine.py:57` only; `decision/__init__.py:30` "Imported by module, not re-exported" | status HOST/HARNESS-ONLY (player character-sheet surface; no season-loop consumer) |
| 23 | C0061 `agreement -> standing_of` filed as query->CHOOSER | logic | WRONG | standing_of's only runtime caller is `loop/matter.py:384-385` (MATTER), not decision; `choose.py:464` says "never `standing_of`" | refile under MATTER; DEAD-BY-INPUT per row 1 |
| 24 | C0020-C0024 into `_crime/_duel/_defence_context` "LIVE (caller not reached)" | logic | CONFIRMED (LIVE) | `options.py:734-741` `@_context` registers into `VIOLENCE_CONTEXT_READERS`; `options.py:281-290` reads it in opening_set at DELIBERATE | none; but it is evidence the call graph does not close the `@_context` registry (axis 3) |
| 25 | C0062 `present_confidence -> view_ids` "caller not reached" | logic | CONFIRMED (LIVE) | `loop/deliberate.py:150` `decision.assemble(...)` -> `questions.py:46` view_ids; graph missed a module-attribute call | none; graph gap |
| 26 | fold `_apply_write` listed under "GATE folds that write and emit no kind (a state change no Event records)" | logic | WRONG | `resolve.py:1583-1590` docstring: it RETURNS the StateChanges, which `_act_events` puts on the act's Events (`resolve.py:906` `ev((k,), list(a.changes) + riding)`) | remove from that list; its emissions are the verb row's, recorded |
| 27 | fold `resolve` Site.condition accumulator emits no kind | logic | CONFIRMED (partly) | `resolve.py:1842-1844` write with no `emits=`; the contributing acts' own Events carry the success kinds (builder's FINDING B note) | hygiene: the summed write has no receipt-bearing Event of its own |
| 28 | A0651 `_apply_write -> Tenure.since` DEAD | logic | CONFIRMED | only via verb `tie / knot` (not resolvable); Tenure.since is otherwise written by 20 verb rows (io_sites) | none (the DEAD is about this verb's chain, not the field) |
| 29 | Family A "emits" edges LIVE when the kind is merely deposited by the generic WITNESS fold | logic | CONFIRMED (definition) / weak | README §Definitions; 126 such kinds have no named reader; the generic consumers are `questions_for`/LedgerReader | LIVE here means "reaches a ledger", not "something branches on it"; Fable must not read A-LIVE as a consumer |
| 30 | D0001 `combat.duel_terms` LIVE with carried "? TypeError ... not a callable" | logic | CONFIRMED (benign) | target is a data constant (`module_contracts.yaml:95`) | label DATA-ROLE, not a call edge |

### Axis 2 APPLICATION -- one-season probe (auditor's, seed 0, shipped realm + shipped chooser, `audit/probe1.py`, 108 s; output `audit/probe1.out`)

| # | item | axis | verdict | evidence | correction |
|---|---|---|---|---|---|
| 31 | FINDING A executes as stated | application | CONFIRMED (now by execution) | after 1 season: `standing_of(p) == condition_scale` for 86/86 persons; PERSON_PREDICATES claims 0 at boot and 0 after | builder's "(not separately executed as a standing_of sweep)" is now closed |
| 32 | scar.taken never deposited | application | CONFIRMED | 252 scar.taken Events, 0 scar.taken claims | none |
| 33 | Act.stratum/contests/changes default-only | application | CONFIRMED | 457 resolved acts: 0 stratum != 4, 0 non-empty contests, 0 non-empty changes | none |
| 34 | Office.upkeep / Office.binds default-only | application | CONFIRMED | 34 offices: upkeep None 34/34; binds `'members_by_admission'` (the dataclass default, `carriers.py:1212`) 34/34 | none |
| 35 | Rung.sites / Rung.dates only_default; Rung.yield written | application | CONFIRMED | rungs with non-empty sites 0, dates 0; Rung.yield set on 37 rungs | none |
| 36 | act.refused / act.ineligible never_in_run | application | CONFIRMED (sampling) | 0 each in 1 season while 256 verb-row refusal Events occurred | they are generic fold refusals; verb rows key their own refusal kinds, so 0 is expected, not a defect |
| 37 | scarcity -> shortfall claim -> decision chain (E0013-E0018) LIVE | application | UNVERIFIED (not exercised) | `World._subsistence_shortfall` empty after 1 season; 0 `shortfall:*` claims; run_probe.json 2 seasons x 2 seeds: no `shortfall` stem either | the chain is LIVE by code only; no run in the trace or the audit reaches it. Needs a scarce-world probe before Fable relies on it (`harness/scarce.py` exists) |

### Axis 1/3 -- batch 3: field verdicts the receiver typer gets wrong

| # | item | axis | verdict | evidence | correction |
|---|---|---|---|---|---|
| 38 | `PersonInterior.manner_offset` written_never_read | logic | WRONG | `queries/person_q.py:1619` `for axis, offset in p.manner_offset.items()` in `projected_axes`, reached at runtime from `decision/options.py:873` `project` and `person_q.decisiveness(p: PersonInterior)`; trace credits that read to `Person` only (fields.tsv Person.manner_offset readers = projected_axes, interior_of). The builder's Person->PersonInterior crediting rule covers `decision/` only, not `queries/` which also receives the interior | LIVE. Extend the crediting rule to every def reached from DELIBERATE |
| 39 | `Said.confidence` written_never_read (Y?) | logic | WRONG | `person_q.py:3429-3432` `said = said_of(...)`; `said.confidence` read in `believes`, called at runtime from `seam/wrappers/sigma.py:1890`; also `person_q.py:2315` in `lie_said_of`. Receiver is a call return, untyped -> AMBIG (fields.tsv ambiguous count 7) | LIVE. Every `Y?` row must be hand-checked before use |
| 40 | `PersonInterior.weight` / `.tick` written_never_read (Y?) | logic | CONFIRMED (weakly) | no `p.weight`/`p.tick` read in decision/ or person_q (grep); carriers.py:990 comment "a chooser's callback may ask (harness/probes.py P21)" | hygiene |
| 41 | `Scene.decided`, `StateChange.spec`, `Proposition.support` written_never_read | logic | CONFIRMED (runtime) | readers only in harness: `harness/chronicle.py:232`, `harness/scenarios.py:612`; spec is a receipt field (`world.py:1502`, `matter.py:921` "a chronicle may print") | relevance: output/chronicle fields, not loop asymmetries |
| 42 | io_sites K2x zero-writer/zero-reader `act.refused`, `act.ineligible`, `standing.band_crossed` | completeness | CONFIRMED trace is better | trace resolves the constants FOLD_REFUSED/FOLD_INELIGIBLE/STANDING_CROSSED (`resolve.py:293`, `:1427`, `matter.py:397`); io_sites counts literals only | io_sites Part B rows are wrong for these three, not the trace |
| 43 | io_sites zero-reader `field.drawn`, `siege.pressed`, `travel.failed` | completeness | CONFIRMED trace is better | trace readers via MOVE_KINDS (12 members, `person_q.py:2624`, read `:2714`) and PAIRED_KINDS (14 members, `person_q.py:444`, read `:373`) -- membership tests in small derived rosters, real branches | none |
| 44 | 4 matrix-declared kinds `record.staged`, `tenure.graded`, `coherence.changed`, `condition.attached`: n_emitters=0, n_readers=0, NO flag | completeness | MISSING (flag) | kinds.tsv rows have every flag column empty; only source is a `write_matrix.yaml` `emits:` cell (`:393`, `:459`, `:222`, `:107`); the gate emits only when `emits=` is passed (`world.py:1720-1756`) | add flag `declared_never_emitted` (4 kinds). They are the kind-side of the matrix drift rows already listed |
| 45 | yaml-driven reader `rosters.yaml: tables.clocks.rows[].feeders[].kind` | completeness | MISSING (reader) | `data/rosters.py:2663-2674` builds ClockFeeder from yaml at call time (not a module constant, so `rosters_dump` identity matching cannot see it); read by `world_q.clock` (`:4397`) and `person_q.believed_clock` (`:1031`). Affects 3 kinds the trace calls field_written_never_read: `arrest.resisted`, `commitment.made`, `convene.refused` | low consequence: every clock consumer is behind a switch that ships off (`person_q.py:1036`, rosters.yaml triggers, H-636) |

### Axis 1 -- batch 4: family A sample (15 verbs, seed 15: exchange, argue, train, build, disband_unit, form_unit, arrest, assign_troops, seize, research, order_unit, comply, revoke, pardon, establish; 139 A-edges read)

| # | item | axis | verdict | evidence | correction |
|---|---|---|---|---|---|
| 46 | per-verb chain shape (row -> opening_set -> pack_scenes -> _admits -> resolver -> EFFECTS -> writes/emits) | logic/completeness | CONFIRMED | each verb's hops match rosters.json `effects`/`resolvable`; io_sites K2 rows agree on writes/emits (e.g. research: no effect, writes [] -- io flags `writes=[]`, `no-@effect_for`; trace has no EFFECTS hop) | none |
| 47 | `run` column on "writes" edges | application | WRONG (misleading) | A0054 `_eff_build -> Rung.stores` run=294 while build resolved 0 times (A0049 run=0); A0037 `_eff_arrest -> Tenure.since` run=651 while arrest resolved 0. The figure is the FIELD's total gate writes (all writers), not this edge's | rename the column `field_run_writes` or attribute per verb (run_probe already has `verb_kinds`); Fable must not read it as the edge firing |
| 48 | A "emits" edges with runtime_readers=0 rated LIVE | logic | CONFIRMED (by the README definition) | e.g. A0039-A0041 arrest.refused/resisted/unauthorized, A0245-A0252 establish.* all `fold_sites=1 runtime_readers=0` LIVE | see row 29: LIVE = reaches a ledger |
| 49 | io vs trace on 30 random event kinds (seed 20261206) | completeness | CONFIRMED | 30/30 present with consistent verdicts; where io shows core refs and the trace 0 readers, the io ref is the emitter constant (scar.taken) or a yaml mention (argument.lost in `strife_kinds.lists.never`, which nothing reads: only opens/joins/concludes are read, `world_q.py:6931-6933`) | none |
| 50 | io vs trace on 30 random state fields (seed 77) | completeness | CONFIRMED (with rows 38-39) | 139/139 io carrier fields present in fields.tsv (+68 dict keys/World fields io lacks); count gaps are io homonym inflation (`PersonInterior.name` io 114 vs trace 1; `Office.body` io 7 stores are Person.body) | none |
| 51 | the five script defects the builder says it fixed | logic | CONFIRMED fixed (all five) / one residue | (1) scar.taken now log-only, earn classified; (2) standing.band_crossed now LOG-ONLY(return discarded); (3) DocketItem.* readers 4/7/1 via constant keys; (4) Rung.dates/records/sites n_init 0, only_default Y; (5) `SeasonDriver.lap` sites TYPED-OTHER, `matter.py:338` GATED, `_eff_kill._wound` GATED-VIA-CALLER. RESIDUE of (1): the fix is DEF-LOCAL ("an earn is an emitter only when ITS def's write carries emits="), so an earn built in a helper and handed to another def's write is missed: `state/gate.py:2096-2105 death_subjects` + `gate.py:2030 Subject.seat(... TENURE_CLOSED ...)` (positional, not `earns=`) ride `matter.py:420-424 _die`'s `emits=PERSON_DIED` write, and `world.py:1637-1638` emits the extra `tenure.closed` at MATTER (buffered, fanned). kinds.tsv tenure.closed lists matter.py:557 but not `_die` | add `_die` (and `_eff_kill`, `_eff_march` total arm) as tenure.closed emitters; no flag flips today (tenure.closed has other emitters), but the rule can hide a kind emitted only this way |
| 52 | builder self-report counts | logic | WRONG (minor) | README says verification.md has 17 rows, summary §6 says 15, verification.md has 19; README §Determinism "15/15" vs verification "15 of 16" | cosmetic |

### Axis 3 -- what the stated limits can hide (estimated from the data, not asserted)

| # | item | axis | verdict | evidence | correction |
|---|---|---|---|---|---|
| 53 | 1,221 unattributed access sites | completeness | estimate | field_sites.tsv: 1,154 AMBIG (1,137 READ, 13 WRITE, 4 REPLACE) + 67 TYPED-OTHER; top names id 324, name 130, value 111, subject 96, verb 81, kind 61, weight 56. Being almost all READs, they can only HIDE READERS -> false `written_never_read`; they cannot create false `read_never_written`/`only_default` (none of the 17 ambiguous writes lands on Act.*/Office.*/Rung.*: listed by awk on field_sites). Measured damage: of 11 written_never_read rows, 2 are wrong (rows 38, 39); every `Y?` row is suspect (PersonInterior.weight 56 amb, .tick 21, Said.confidence 7 [proven wrong], Date.id 325) | treat written_never_read as a CANDIDATE list; hand-check every row before it drives work |
| 54 | a second, uncounted hazard: TYPED-but-wrong receivers | completeness | MISSING (limit not stated) | `PersonInterior.manner_offset` has amb=0 yet is wrong: queries/person_q.py annotates `Person` but receives `PersonInterior` (`04` §A.2 row `queries/person_q`: "a `PersonInterior` snapshot only"); the crediting rule covers decision/ only | widen the crediting rule to queries/person_q (the 04 row says it only ever sees the interior) |
| 55 | DYNAMIC claim predicates (5 sites) | completeness | estimate / MISSING families | run_probe.json predicates with NO static family in kinds.tsv: `hold`, `contain.path`, `room`, `purview`, `present_at` (they arrive through `gate.py:2030` t.kind and the observation/told pass-throughs). None has a reader/writer verdict. The code itself says `hold` is written-never-read ("no claim reader is keyed on a `hold` predicate", `gate.py:2026-2028`) | add run-observed predicate stems as families (the run is the only witness for dynamic predicates); `hold` joins field_written_never_read |
| 56 | yaml-driven registries not closed | completeness | MISSING (bounded) | clocks feeders (row 45); `@_context` registry (row 24); module-attribute calls (`decision.assemble`, row 25). Kind-side impact measured: 3 kinds mis-flagged (switched-off consumers). Fixtures are OUT OF SCOPE entirely: io_sites Part B lists 34 zero-reader K8 rows (23 `fold_*` coefficients, `rosters.witness_channel_predicates`, `rosters.knowledge_kinds`, `ENDINGS_CLASSIFIED.yaml`), so the trace's `ORPHAN-INPUT = 0` is an artefact of scope, not a finding | state in summary that ORPHAN-INPUT covers fields/kinds only; take orphan Fixtures from io_sites Part B |
| 57 | the unbuilt "fold" the two halves describe | completeness/saliency | MISSING (link) | `data/fixtures.py:1841-1842`: "THE FOLD'S TABLE (V2 p2 §K): twenty-four coefficients ... The module never reads one; the fold does, from B24p.24, B27.28 (regard and pursuits) and B33.51 (standing, legitimacy and strife)"; each row "revert: none needed, nothing reads it"; only `fold_rig_price` is read (`options.py:661`). `rosters.yaml:1013-1023` sitting_claims: "Regard, pursuits, standing and legitimacy are the fold's". So the trace's 20 unread claim families (sitting:*, field:*, ...) and io_sites' 23 unread fold_* fixtures are ONE missing consumer, already scheduled (B27.28, B33.51) | Fable should treat them as one plan-scheduled gap, not 43 asymmetries |

## Axis 4 OWNERSHIP -- single right owner per asymmetry (CLAUDE.md §0.05 cl.3; `04` §A.2/§B/§C)

| asymmetry | single right owner | two homes? | Layer-1 amendment? |
|---|---|---|---|
| standing input (FINDING A) | producer: `loop/witness.py` (§A.2: "claim deposits into each holder's own ledger"); vocabulary: `rosters.yaml: person_predicates` (one home, `data/rosters.py:1646`). `belief_contradicts` docstring already names the disjoint-vocabulary shape (H-116) | YES, latent: B33.51 schedules "standing" from the proceeding fold (`fixtures.py:1842`) while `person_q.agreement`/`standing_of` computes it from ledger pairs. Pick one owner BEFORE B33.51 builds | no (data + L2); Jordan only if §18.2's reading of standing changes |
| person.individuated unwitnessed | `loop/census.py` emits (§A.2 census row lists `person.individuated`); fan-out rule `state/world.py:1779` (buffers `step is Step.MATTER`, not the MATTER token census holds) | no | moving CENSUS before WITNESS edits §C.1 (RATIFIED) -> Jordan. Buffering the census emission into next season's MATTER fan is L2-only |
| conviction rule-arm silent vs row `emits: conviction.moved` | `loop/resolve.py::_conviction_crisis` + `rosters.yaml: crisis_arms` (H-472) | no | no |
| scar.taken/healed log-only | `loop/resolve.py::_scar_witnesses` (intended, tested) | no | no |
| battle -> headcount side | reader `seam/wrappers/mass_battle.py::field_input` (`weights`, `:310-311`) / `_fed` (`:409`); army-Record sides already read body via `_order_of_battle` (`:246-247`) | YES: field size is read two ways (Person.weight for headcount sides, cohort body fraction for army sides) -- an S "two ladders for one quantity" candidate | no |
| Office.upkeep / Office.binds default-only | values: `boot/realm.py` (authored cast) and `_eff_establish` (new seats); default: `upkeep_of` + fixture `default_upkeep` (one reader) | no | deleting either field edits §B.7 (RATIFIED `Seat := ( …, remit(acts[], binds), …, upkeep, …)`) -> Jordan; authoring values does not |
| Act.stratum/contests/changes/reads | delete from `state/carriers.py::Act` (`resolve.py:1675`: stratum comes from the verb table) | YES: Act.stratum vs VerbRow.stratum; Act.changes vs the fold's own returned changes | no -- §B.9's `Act` tuple has none of the four; deleting moves code TOWARD Layer 1 |
| matrix row `Person.claim_ledger` vs field `Person.ledger` | rename the ROW (`write_matrix.yaml`, data/): §B.2 spells the field `ledger` | one fact, two names | no |
| 4 declared-never-emitted kinds; `Rung.dates`, `Person.coherence`, `Act[].returned` rows unwritten | `engine/season/write_matrix.yaml` (data/); §A.2 `state/gate` row: the gate "emits the row's `emits` kinds" | no | no; but it is a `layer-conformance` Lens B candidate (both halves of the §A.2 gate row) |
| Tenure.degree no reader / tenure.graded never emitted | consumer: a query over disposal edges (world_q/faction_q); hole_register already records it (`hole_register.yaml:3754`) | no | no |
| bond.formed unreachable | `loop/driver.py::resolvable_verbs` / the `tie / knot` row | no | no |
| sitting:* / field:* claims + 23 fold_* fixtures unread | the planned fold (B27.28 regard/pursuits, B33.51 standing/legitimacy/strife) | see standing row | no |
| Rung.yield, Date.fired, Scene.decided, StateChange.spec, Proposition.support | already single-owned writers (matter, calendar, decision, gate, effects_information); readers are chronicle/harness | no | no |

## Axis 5 SALIENCY -- the 20 most consequential asymmetries mapped to premises / conjuncts

Sources: k1.md (K1 whole-game conclusions #1-#6), s6.md §0/§2/§3/§6, `engine/season/requirements.yaml` (THE NINE). N = matters for emergent narrative across scales; H = hygiene.

| rank | asymmetry (trace row, as corrected here) | premise / conjunct it bears on | N/H |
|---|---|---|---|
| 1 | sitting:*/field:*/blows_landed/fight_rounds claims unread + 23 fold_* fixtures unread = the unbuilt proceeding/battle fold | K1 #6 (no-player R fails: "one feud w/o consequence"); s6 §3 "duel consequence (regard/dispute) ... SIL"; R-07.b/R-07.d (attitude changes a decision) | N |
| 2 | FINDING A: standing gap has no input; standing.band_crossed can never fire (E0051/E0052 should be DEAD-BY-INPUT) | Part 1 A1 governance/standing; R-07.d; s6 §4 governance chain stops at 2-3 links | N |
| 3 | scarcity -> shortfall claim -> decision never exercised in any run (E0013-E0018) | s6 §4 settlements: "famine 5-6 links MICRO ONLY; realm grain +42%, 0 short"; R-04.c6 | N |
| 4 | battle -> next field: closed through body for army-Record sides, open for headcount sides (weight never falls; famine_loss 0) | K1 #4a/#5; s6 §3 "whether army-Record sides already scale by body is not stated" -- they do (`mass_battle.py:246-249`, `armyrecord.py:470-472`); R-04.c4, R-07.c | N |
| 5 | bond.formed unreachable (tie / knot not resolvable): no relationship forms in play; bonds only from boot `seed_relations` | R-07 (relationships change decisions); K1 #6 | N |
| 6 | person.individuated never witnessed | settlements <-> persons scale; K1 #6 no-player half | N |
| 7 | Tenure.degree unread / tenure.graded never emitted: a disposal's degree changes nothing | s6 §3 petitions 142/146 strand, concluded 0/3; R-04.a (`determine`) | N |
| 8 | 126 deposited kinds named by no reader (mostly refusals) occupying ledger capacity | K1 #2 (regard-or-draw), s6 §6 #10 (53% of attempts refused, churn); consequence through generic readers UNVERIFIED | N (if generic readers act on them) / H |
| 9 | conviction rule-arm silent while the row declares `conviction.moved` | Part 1 A3 characters; R-06.c (convictions spread decisions) | N (design-documented) |
| 10 | Office.upkeep never authored (all seats pay the fixture default) | Part 1 A4 upkeep ("upkeep choice" dark, s6 §4); R-04.a | N (weak) |
| 11 | DYNAMIC families `hold`, `present_at`, `purview`, `room`, `contain.path` have no verdict; `hold` written-never-read by the code's own docstring | R-02.a (observation changes acts) | H->N unknown |
| 12 | scar.taken/healed log-only | moral layer (#353 §9.3) -- intended | H (intended) |
| 13 | E-family homonym hop E0041 (`mustered`) | evidence quality for R-04.c4 chain | H |
| 14 | C-edges into score_parts (test-only) and sheet.py (host-only) rated LIVE | R-04.c1 (character sheet in the loop) -- sheet is host-side, not loop | H |
| 15 | matrix drift: Person.claim_ledger/ledger, Person.coherence, Act[].returned, Rung.dates, 4 declared-never-emitted kinds | §B.2 `coherence?` unmodelled (prose-writer's coherence tiers have no season carrier) | H |
| 16 | Office.binds default-only | governance variety | H |
| 17 | Act.stratum/contests/changes/reads default-only | none | H |
| 18 | Rung.yield, Date.fired, convening_attached, Scene.decided, StateChange.spec, Proposition.support write-only | chronicle output | H |
| 19 | finding.none in PAIRED_KINDS, undeposited | none | H |
| 20 | `_apply_write`/resolve accumulator "silent writes" | none (rows 26-27: recorded by the act's Events) | H |

## Axis 6 RELEVANCE -- noise that should NOT drive plan work

| item | why noise | evidence |
|---|---|---|
| harness_only_emitter (plague.struck, sitting.decided; claim families complied, grade, is_loyal, is_traitor, original_terms) and the 4 unrostered kinds | apparatus (`harness/probes.py`) | kinds.tsv, unrostered_kinds.tsv |
| test_only_reader (98 kinds) | a test naming a kind the game ignores is a test-shape fact, not a game asymmetry | kinds.tsv column |
| never_in_run (168 kinds / 24 claim families) | 2 seeds x 2 seasons on one world; most are sampling, as the builder says | summary §3 |
| family B (27 LIVE) | LIVE by construction ("order: same season"); carried fields over-approximate | edges.tsv B rows |
| same-step interference (35 of 71 folds) and accumulating folds (18) | over-approximate static read/write overlap; append is the log/ledger's nature | builder's own caveat, summary §2.5 |
| UNGATED runtime writes (37 sites) | driver bookkeeping (`step`, `frozen`, `draw`, `tick`, `_in_parallel_map`) owned by `loop/driver` per §A.2, plus hand-built Event log appends; `_subsistence_shortfall` is ungated but serialized in the content hash (`world.py:451`, `:618`) | summary §2.3; world.py |
| C0063-C0075 (score_parts, sheet.py) | test-only / host-only consumers | rows 21-22 |
| written-only chronicle/receipt fields (row 41, Rung.yield, Date.fired) | outputs for a reader outside the loop | rows 10, 11, 41 |
| scar.taken/healed, claim.deposited, standing.band_crossed log-only | stated designs (rows 2, 5, 6); only standing's upstream input matters | — |
| `run` on A "writes" edges | field totals, not edge firings (row 47) | — |

## Tally

Rows re-derived by hand at file:line or by execution: 57 (rows 1-57; 41 logic, 7 application, 9 completeness/limits). CONFIRMED 33 · WRONG 14 (rows 2,3,5 framing; 16, 17, 18, 19-chain, 20, 21, 22, 23, 26, 38, 39, 47, 52) · MISSING 6 (44, 45, 51-residue, 54, 55, 56/57) · UNVERIFIED 1 (37).
LIVE edges shown wrong: 17 (C0061, C0063-C0075, E0041, E0051, E0052). Rebuild: 17/17 outputs byte-identical. Probe: 1 season, seed 0, 108 s.

## Verdict (≤12 lines)

1. The trace is TRUSTWORTHY AS AN INVENTORY: it rebuilds byte-identically, its kind roster is imported (not grepped), its static fates agree with the run on every kind that ran, and it beats io_sites wherever the two disagree on kinds (it resolves constants and small derived rosters).
2. It is NOT yet trustworthy AS A VERDICT LIST for Fable. Fix first, in this order:
3. (a) Edge statuses: E0051/E0052 -> DEAD-BY-INPUT (FINDING A); C0063-C0075 -> TEST-/HOST-ONLY; C0061 refiled under MATTER; E-family `token` hops relabelled LINK-BY-NAME (substring test), E0041 -> LINK-UNVERIFIED.
4. (b) Spot check 9's chain conclusion: battle losses DO shrink an army-Record side's next field through body (`mass_battle.py:246-249`); only headcount sides are open. K1 #4a/s6 inherit the error.
5. (c) written_never_read is a candidate list: 2 of 11 rows are false (PersonInterior.manner_offset, Said.confidence); widen the Person->PersonInterior crediting to queries/person_q and hand-check every `Y?`.
6. (d) Re-rank the "scariest" list: scar.taken, standing.band_crossed's log-only and the conviction rule-arm silence are stated, tested designs; the real top items are the unbuilt proceeding/battle fold (unread sitting:*/field:* claims + 23 unread fold_* fixtures, B27.28/B33.51), FINDING A's missing input, the never-exercised scarcity chain, and bond formation being unreachable.
7. (e) Coverage gaps to state, not to chase: Fixtures are out of scope (ORPHAN-INPUT=0 is an artefact; use io_sites Part B), yaml clock feeders and the `@_context` registry are not closed, 5 run-observed claim families (`hold` etc.) have no verdict, and the A "writes" `run` column is a field total.
8. With (a)-(d) applied the trace is fit input; (e) needs only a caveat line in summary.md, not more tooling.
