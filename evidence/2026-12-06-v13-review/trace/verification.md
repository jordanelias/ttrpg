# Self-verification (hand pass)

Each row below was re-derived by opening the cited source at the cited line (Read/grep in this session), independently of the
scripts, and compared with what the tables say. "Agrees" means the table row matches the source; "DEFECT -> fixed" means the hand
pass found the script wrong, the script was changed, and the row was rebuilt and re-checked.

| # | table / row | what the table says | what the source says (file:line) | verdict |
|---|---|---|---|---|
| 1 | kinds `scar.taken` | emitter resolve.py:1151, fanned=log-only, log_only_unread; run 992 emitted / 0 witnessed | `loop/resolve.py:1151` builds `Event(kind=SCAR_TAKEN)`, `:1153` `w.log.append(ev)` only; the comment at `:1139-1142` says it is NOT in the list `resolve` returns. The `earns=SCAR_TAKEN` at `:1136` rides a `.write(change=...)` with no `emits=` | agrees (after DEFECT 1 below) |
| 2 | kinds `claim.deposited` | emitter witness.py:820 (gate emission at WITNESS), log-only, 5 runtime readers incl. matter.py:396 | `loop/witness.py:818-821` `w.write(..., emits="claim.deposited")`; `state/world.py:1779-1780` buffers an emission for WITNESS only when `step is Step.MATTER`; `loop/matter.py:396` `w.last_emission_of("claim.deposited", c.id)` | agrees |
| 3 | kinds `person.individuated` | census.py:92, log-only, no runtime reader | `loop/census.py:89-92` `emits="person.individuated"` at CENSUS (after the last WITNESS, `loop/driver.py:400`); grep finds no runtime reader; the engine's own `hole_register.yaml:4570` says it "reaches no ledger" | agrees |
| 4 | kinds `standing.band_crossed` | log-only (return discarded), read by world_q `occasioned_by` | `loop/matter.py:397-400` builds the Event, logs it and appends it to `out`; `_standing_crossings` returns `out`; its one call `loop/matter.py:591` discards the value (comment `:590`: "Logged and kept out of `emitted`") | DEFECT 2 -> fixed (first build said fanned=yes) |
| 5 | kinds `finding.none` | in undeposited_kinds; `field_read_never_written` (claim-predicate reader) | `data/rosters.py:923` UNDEPOSITED_KINDS; `loop/witness.py:897` deposits no event-kind claim for it; `queries/person_q.py:444` `PAIRED_KINDS = DEED_KINDS - KIND_VERB` (4 verbs emit it, so it is in); `person_q.py:373` `if c.predicate in PAIRED_KINDS` | agrees; caveat: the reader is a SET test over a derived roster, not a reader that names `finding.none` |
| 6 | kinds `bond.formed` | only emitter verb `tie / knot`, not resolvable | `verb_table.yaml:2477` is the `tie / knot` row; rosters.json `resolvable` (from `loop/driver.py::resolvable_verbs()`) has 69 of 70 verbs, missing exactly `tie / knot` | agrees |
| 7 | kinds `date.fired` | emitter calendar.py:62 via FIRED_KIND, fanned=yes | `loop/calendar.py:58-62` `w.write(..., emits=FIRED_KIND)`; `queries/world_q.py:467` FIRED_KIND = `date.fired`; `calendar.py` returns `w.log[_mark:]` (its last line), which the driver hands to WITNESS (`loop/driver.py:340,396`) | agrees (0 in the run: no Date came due in 2 seasons) |
| 8 | fields `Rung.yield` | written once (MATTER, gated), no runtime reader | `loop/matter.py:914-916` `object.__setattr__(r, "yield", dict(produced))` inside the lambda handed to `w.write`; `grep '"yield"'` over engine/season (non-test) finds no getattr reader | agrees |
| 9 | fields `Office.upkeep` | read (world_q), never written, never passed to a constructor | reader `queries/world_q.py:3740` `if off.upkeep is not None`; the only game constructions, `boot/realm.py:2077-2085` and `:2135-2138`, pass no `upkeep` (harness constructions are apparatus) | agrees |
| 10 | fields `Date.fired` | written, never read | `loop/calendar.py:60` `d.__setitem__("fired", True)`; calendar selects dates by `d.get("due_at")` (`:45`); `grep '"fired"'` finds only the write and a docstring | agrees |
| 11 | matrix_xcheck `Rung.dates` | row has steps, nothing writes it | `write_matrix.yaml` row `Rung.dates` steps CAL/RES with an `unproduced:` cell; no `.dates` write or read on a Rung in runtime code (every `.dates` is `World.dates`) | agrees |
| 12 | folds `resolve.py:_conviction_crisis` | GATE fold writing Person.conviction, emits nothing | `loop/resolve.py:1200-1207`: `perform` assigns `conviction`; `w.write(..., change=Change(...))` with no `emits=`; no Event is built in the def | agrees |
| 13 | fields/folds `Person.scar` under row `Person.conviction` | gated write of scar under the conviction row (`_drawn_crisis`) | `loop/resolve.py:1286-1293`: `perform` writes `p.scar` (`:1290`) and the write is `record_kind="Person", fieldname="conviction"` with `fields=("conviction", "scar")`; `:1297` appends `conviction.moved` Events to `events` (the fold's out-list) | agrees |
| 14 | edges E `_eff_march -> Person.weight` | LINK-UNVERIFIED: no weight write in the march | `grep -n weight loop/effects_combat.py`: only fixture names at `:658`, `:796-797`; `_eff_march`'s casualties write `body` (`:829`, `:852`) and `stance` (`:841`) | agrees (the link does not exist) |
| 15 | kinds (claim) `grade` | read by runtime code, constructed only by the harness | `queries/person_q.py::PERSON_PREDICATES` = {church_standing, grade, heritage, office, residence}; `agreement` (`:2830`, `_pair(..., PERSON_PREDICATES)`) and `dissents` (`:3002`) read it; `harness/probes.py:652-655` are the only `Claim(..., "grade", ...)` | agrees; see FINDING A |
| 16 | fields `DocketItem.arrangement` (and petition/case) | first build: written, never read (edges A0083/A0084/A0447-9 ONE-WAY) | `loop/effects_information.py:212-231` `_docket_item` writes `{DOCKET_ARRANGEMENT: ...}` -- a CONSTANT key (`queries/world_q.py`: DOCKET_ARRANGEMENT = `arrangement`), read the same way elsewhere | DEFECT 3 -> fixed (dict-key scan now resolves constant keys and dict literals; readers 4/7/1) |
| 17 | fields `Date.convening_attached` / edge A0163 `ConveningCondition.attached` | written once, never read; the matrix row names a key no code uses | `loop/effects_governance.py:531` `date["convening_attached"] = True` inside `_eff_convene.perform`; `grep convening_attached` finds no other site; no code reads or writes a key `attached` | agrees |
| 18 | edges C0001/C0002 `regard`/`stance_toward` -> `choose._stance_arm` (score terms stance_term, score_terms) | `decision/choose.py:207` `_stance_arm`: `stance_toward(p, subject)` at `:215` (legacy arm), `regard(p, subject, fx)` at `:230` | agrees |
| 19 | matrix_xcheck gate-write coverage | 27 distinct game `.write(..., record_kind=...)` sites across all rows | `grep -rn "record_kind=" engine/season --include=*.py` minus tests/harness/def/comment lines: 27 lines | agrees (count) |

## Defects the hand pass found in the scripts (all fixed before the final build)

1. **EARN counted as an emission** (build_kinds.py): `Subject(..., earns=K)` inside a `.write(change=...)` with no `emits=` was counted as a
   fanned emitter, so `scar.taken` read `fanned=yes` with a generic WITNESS fold, contradicting the run (992 emitted, 0 witnessed).
   Fix: an earn is an emitter only when its def's gate write carries `emits=`; inside an effect it is `earn-on-act-path`; otherwise
   `earn-without-emission` (column `earn_sites`). Also: a kind inside the id hash `H(... f"{KIND}:...")` of an `Event(...)` was classified as a
   separate read and so as a kind-specific "fold" -- the classifier now lets an enclosing emitting call win (lib.py PASS 1).
2. **Return-discarded Events** (build_kinds.py): an Event appended to a list the def returns was taken as fanned without checking that a caller
   uses the return; `standing.band_crossed` was mis-stated as witnessed. Fix: follow the def's call sites; if every one is a bare expression
   statement the fate is `LOG-ONLY(return discarded by every caller)`.
3. **Dict keys spelled by constants** (build_fields.py): the dict-modelled kinds (Date/DocketItem) were scanned for literal keys only, so
   `DOCKET_*`-keyed writes and reads were invisible and three verb-chain edges were falsely ONE-WAY. Fix: keys resolved through the module
   namespace; dict literals and `dict(k=...)` count as INIT.
4. (found while checking 9-10) Constructor positional order for `Rung` (`Rung(id, kind, **kw)`) was taken from the sorted `_DECLARED` set,
   crediting `dates` with 11 constructions; fixed (`POSITIONAL`). `Receipt` constructions now credit the inherited `StateChange` fields.
5. (found while checking gate status) `self` in an untracked class (SeasonDriver, `_Believed`) fell through to UNIQUE attribution, crediting
   `SeasonDriver.lap` writes to `Claim.lap`; `self` is now typed to its own class and such sites are TYPED-OTHER (attributed to no carrier).
   A lambda handed to `.write(` through a conditional expression (`matter.py:338`) was not recognised as GATED; fixed. Name-collision in the
   GATED-VIA-CALLER call-site index (`modules/combat/wrapper.py::_wound` vs `effects_combat._eff_kill._wound`) fixed by resolving call sites
   to the same file / an importing file.

## Findings the hand pass surfaced beyond the flags

- **FINDING A -- the standing gap has no production input.** `decision/options.py::standing_of` (`:1847-1866`) is
  `scale if paired == 0 else (dis * scale) // paired`, where `paired` comes from `person_q.agreement` -> `_pair(..., PERSON_PREDICATES)`.
  No production `Claim(`/`Observation(` site whose predicate RESOLVES statically is in PERSON_PREDICATES (claim_sites.tsv: only `grade`,
  harness-only); five DYNAMIC sites remain unresolved (`f.kind`, `t.kind`, `predicate`, two pass-throughs), so the static half is not a proof --
  the run is: run_probe.json holds 0 claims with any of the five predicates in any ledger after 2 seasons on both seeds. So in the run every person's standing is
  `condition_scale` (the maximum gap), no band can cross, and `standing.band_crossed` was emitted 0 times -- consistent with the trace.
  (Derived from the code + run counts; not separately executed as a `standing_of` sweep.)
- **FINDING B -- two silent RESOLVE writes.** `resolve.py:_conviction_crisis` (Person.conviction) and the S27.3 accumulator write in
  `resolve.py:resolve` (`:1844`, Site.condition) emit no kind of their own (the accumulator's acts carry the success Events; the crisis has no
  Event at all), and `_scar_witnesses`' Events are log-only. A witness can therefore never hold a claim that someone's conviction moved by the
  undrawn crisis arm.

## Determinism

`bash run_all.sh --twice` (two full builds, every output byte-compared; log `run_all_twice.log`): **15 of 16 outputs byte-identical**
(rosters.json, callgraph.json, kinds.tsv/.json, kind_refs.tsv, claim_sites.tsv, unrostered_kinds.tsv, fields.tsv/.json, field_sites.tsv,
matrix_xcheck.tsv, folds.tsv/.json, edges.tsv/.json). The one difference was summary.md's header line, which printed git HEAD -- and HEAD
moved between the two builds (another session committed `evidence/` files: `e907c6e5b` -> `1c6adb812`) while the traced trees did not
(`engine/season` 88c44522..., `modules` 005eba24..., `references/module_contracts.yaml` a6ddd64f... at both). Fixed: summary.md now prints the
traced TREE hashes; regenerated twice from the same tables -> byte-identical (`cmp` clean). The tables were not rebuilt after that fix
(build_summary.py reads only the tables).

`run_probe.py` was run once (seeds 0,1 x 2 seasons; 3 m 47 s); its content hashes (`fab1b4f303925354...`, `e64518a15d8ea7b3...`) are the
engine's own determinism witness (`World.content_hash`) and were not re-run twice (cost); the trace tables read its counts only.
