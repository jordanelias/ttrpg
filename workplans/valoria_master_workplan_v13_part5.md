# Workplan v13 — part 05: Batch B45-settings-and-nine (IN), the B98 insertions, the B28 verb-row inserts

## Status: RATIFIED, ED-IN-0406 (adopted 2026-12-05; a body part of workplan v13; its B98 insertions, corrections and B28 verb-row inserts were applied in place to the v12 part files at adoption and the sections that held them deleted; resolves nothing at runtime, CLAUDE.md §0.05; not canon)

## Written against: the working tree at `9dd9455b7` (read 2026-12-05). Every command quoted under a `SOURCE:` was run on that tree, `PYTHONHASHSEED=0` where seeded; a probe script named here lives in the session scratchpad and is not kept.

**What this part holds.** One small batch, plan text applied at adoption, and the carriers table.

1. **`B45-settings-and-nine`** (lane IN): the content and data rows the reviews found owed to THE NINE and to the hole register, none of them code: the five verbs' alignment cells R-06.a and R-08.a read (B45.01, CONTENT), R-06's two conjuncts the register can never count (B45.02), the seven B24 rows and H-483/H-666 whose register text promises a B98 sweep that is not a setting at control (B45.03), and the one question that survives the ladder, J-10 (B45.04, LEDGER).
2. **Applied at adoption** (no section left here): six new B98 positions (B98.91 to B98.96) and the corrected B98.05, B98.21 and B98.90 text, in `valoria_master_workplan_v12_part44*.md`; the verb-row edits B28.02 to B28.09 and B28.33's `IDS:` line, in `valoria_master_workplan_v12_part35*.md`. Only the head's §11.2 count row is left, below.
3. (folded into 2)
4. **`## Requirement carriers`**: for each unmet conjunct, the v12 or v13 batch that reads it once (B), (C) are in.

**Words.** A *setting at control* and a *flip*: `valoria_master_workplan_v13.md` §13. A *brute* row: `engine/season/rosters.yaml: brute_kinds` (a verb that never rolls). No word is coined here.

---

## Batch B45-settings-and-nine · lane IN · wave W? · step S? · HASH MOVER, one re-pin
INVOCATION: /methodology-execute Batch B45-settings-and-nine
IN-FLIGHT ROW: registers/handoffs/HANDOFF_IN.md, Open table
GATE: Batch BA1-cast-content @ce61cbf3055cd6326cb2f9ea6330af4ce5d4fc45 (the alignment table's shape and the cast whose pursuits score the cells; landed)
GATE: Batch B10-character @c21e451f19f778fcd80d8c15e712b9b86ef61640 (`celled_verbs`, the RANKING lines, the refusal axis the cells feed; landed)
SERIAL EDGES: none within the batch (four items, four distinct files or keys). With other batches, by file: `engine/season/rosters.yaml` `tables.alignment.cells` is also edited by B28 (its `deed:` cells, rows appended under each axis: different keys, the plan's §2.1 (f) append rule) — no gate; `engine/season/requirements.yaml` R-06 is also written by B39 (R-06.e's `reading:`) and B99 (every `holds`, `status:`) — B45.02 edits R-06.b's `text:` and deletes R-06.c, keys neither writes; `engine/season/hole_register.yaml` rows H-483, H-661 to H-671 are edited by no remaining batch (`git grep -n "H-66[1-8]\|H-671\|H-483" workplans/` names only B24's landed block and B98.90's heading). **Read-after-write edges this batch creates for the head:** B45.01 → B98.88 (its licence reads the `deontological_instrumental` cells, two of which B45.01 adds); B45.01 → B99 (R-06.a, R-08.a); B45.03 → B98.94, B98.96 (their register rows' text only); B45.04 → B28.02, .05, .06, .08, .09 (J-10's row must be raised before B28 opens: the inserts in part 35 ship the plan's assumption and name the revert).
PARALLEL ITEMS: B45.01 ‖ B45.02 ‖ B45.03 ‖ B45.04. Four files (`rosters.yaml`, `requirements.yaml`, `hole_register.yaml`, `registers/editorial_ledger_sc.jsonl` + `references/id_reservations.yaml`), no edge between them; B45.01 is the one mover and the others are hash-EQUAL text edits, so it is a set under §2.1 (f) only with B45.01 committed first or alone; read: B45.02 ‖ B45.03 ‖ B45.04 built together, B45.01 alone.
REQUIREMENT: R-06.a, R-08.a → `python -m engine.season.harness.corpus_run --seasons 2` at seed 0: `RANKING EXCLUDES` no longer names `conceal`, `interview`, `sabotage`, `tend`, `train` (it may name a verb B28 or a later batch makes formable: quoted, not asserted); R-06 → `python -m engine.season.harness.register --requirements` reads R-06 `of 4 conjuncts` and every check exits 0; no `status:` and no `holds` edited (A-114; B99 alone).
DIALS AT CONTROL: none. B45.01's cells ship at drafted values for Jordan's correction (D-19), not at control; no item ships a setting.
UNDECIDED:
  (U1) **The five cells' values** are drafted, not sourced (no proposal cells these five; `rosters.yaml` `uncelled:` lines 5457-5473 and the `interview` nulls at 5634, 5690, 5742, 5797, 5856, 5915, 5963 say so). Each is marked `[ASSUMPTION; content; Jordan to correct]` with its one-line reason, IN-08's method. The other reading, leaving them for Jordan, is what BA1.05's STOPS IF did and why R-06.a has no carrier (review D (a)); drafting changes less than a requirement nobody can meet.
  (U2) **Other uncelled verbs B28 makes formable.** `forgive` and `covenant` are `uncelled:` (`rosters.yaml:5445`, `:5474`); once B28.05 and B28.09 build them out, the corpus may list them under `RANKING EXCLUDES` and R-06.a reads `no` again. Not drafted here (the request names five); B99 quotes the line, and if it names them their cells are the same content pass, IN-08's method.
  (U3) **R-06.c deleted rather than rewritten** (B45.02). The other reading, `expects: signature_breaks 0 of 15`, makes R-06 unmeetable on content the reading itself says is "none a ruling to fix" (`requirements.yaml:772-774`); deletion changes less.
COST: content and data; producer `valoria-author` on `sonnet`, `high`; B45.01's values `opus` reads once against each verb row before the commit (a judgment node, CLAUDE.md §10); the close's terminal critique `opus`.
IDS: ED-SC-0055 (B45.04). ED-IN 0 of 406-420 (released); ED-SC-0056..0062 released; H 0 of H-1001..H-1020 (released: no item writes a hole-register row; B45.03 edits existing rows' text).
EST: 4.1 h [estimate: v12 §5's formula, 0.4 h × 4 + 2.5 h close]
C(B45-settings-and-nine): this block; `engine/season/rosters.yaml` (`tables.alignment`: `cells`, `uncelled`); `engine/season/data/verbs.py` (`_load_alignment`, `_check_alignment_density`, `celled_verbs`); `engine/season/verb_table.yaml` (the five rows, read only); `engine/season/requirements.yaml` (R-06); `engine/season/harness/register.py` (`_check_row`'s met rule, `:790-798`); `engine/season/harness/conviction_spread.py` (`main`); `engine/season/hole_register.yaml` (H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671); `registers/editorial_ledger_sc.jsonl`; `references/id_reservations.yaml`; instruments `corpus_run`, `register`, `decision_spread`; the permanent surface.
PARALLEL: with every batch of its wave: no remaining batch writes the keys it edits (SERIAL EDGES above). It must merge before B98 and B99 open (the head adds it to their gates) and B45.04 before B28 opens.

| pos | item | source | state | hash | gates on |
|---|---|---|---|---|---|
| B45.01 | the five uncelled verbs get alignment cells | R-06.a, R-08.a (review D (a)); `rosters.yaml:5457-5473`, `:5634` | CONTENT | MOVER(behaviour) | Batch BA1, Batch B10 |
| B45.02 | R-06's two conjuncts the register cannot count: R-06.c deleted, R-06.b's false sentence corrected | R-06.b, R-06.c; `register.py:792-797`; `conviction_spread.py:311-344` | BUILD | EQUAL | — |
| B45.03 | eight register rows stop promising a B98 sweep; H-666's sweep moves into its live domain | H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671 | BUILD | EQUAL | — |
| B45.04 | J-10, with its facts corrected, raised as one `needs_jordan` row | J-10 (`V12_FOR_JORDAN.md:248`); ED-IN-0379; B21.14 | LEDGER | EQUAL | — |
| B45.99 | close readings | v12 §1 | BUILD | EQUAL (the re-pin is B99's, P15) | B45.01 to B45.04 |
| STOP. Batch B45-settings-and-nine closes here | | | | | |

### B45.01 — the five uncelled verbs get alignment cells · R-06.a, R-08.a · CONTENT · HASH MOVER(behaviour)
- SOURCE: `python -m engine.season.harness.register --requirements` @9dd9455b7 → `R-06  partial  2 of 5 conjuncts`, `R-08  partial  2 of 3 conjuncts`; `engine/season/requirements.yaml:736` (R-06.a `holds: "no"`, line `RANKING EXCLUDES ['conceal', 'interview', 'sabotage', 'tend', 'train'] (no celled axis: declared uncelled: or all-null)`) and `:971` (R-08.a, the same line); `:739-741` ("the remaining cells are Jordan's or the CHAR content pass's (BA1.05's STOPS IF)"). At HEAD: `conceal`, `sabotage`, `tend`, `train` are `uncelled:` (`rosters.yaml:5457-5473`, each "NOT CELLED BY THE PRODUCER … #453 §9.x gives the row no lean"); `interview` is `null` on all seven axes (`:5634`, `:5690`, `:5742`, `:5797`, `:5856`, `:5915`, `:5963`, the last "CONFLICT resolved to null: the old -0.3 was a price"). No remaining v12 item authors them (`git grep -n "RANKING EXCLUDES\|uncelled" workplans/` names B99's argv table and B28.02's "CHAR's to author" for `give` only). Review D (a), re-verified.
- ADVANCES: R-06.a, R-08.a (`RANKING EXCLUDES` empties of these five; `RANKING DISCRIMINATION` counts their candidates).
- INSTRUCTION: in `engine/season/rosters.yaml` `tables.alignment`: delete the four `uncelled:` entries `conceal`, `sabotage`, `tend`, `train`; give each of the five a cell on all seven axis rows (a number, or `null`), the `interview` nulls replaced where a number is drafted. Every non-null cell carries `# B45.01 [ASSUMPTION; content; Jordan to correct; revert: the cell null (and, for the four, the verb back in `uncelled:` with its old reason)]: reasoned -- <reason>`. `selfish_selfless` stays `null` for all five (draft §3.4: "for whom" is the `beneficiary:` column's, `rosters.yaml:5557-5560`). The drafted values (D-19), each read off the verb's own row (`verb_table.yaml`: `writes`, `emits`, `beneficiary`, `eligibility`) and an existing cell of the same shape (S: one methodology):

  | verb | axis | cell | reason (one line; the sibling cell it is scaled from) |
  |---|---|---|---|
  | `conceal` | `partisan_equitable` | -0.3 | a cover taken for one's own advantage (`beneficiary: actor`); `forge`'s -0.5, smaller: nothing counterfeit is made |
  | `conceal` | `grandiose_humble` | 0.5 | the act is not to be seen: the direct opposite of putting oneself forward before witnesses; `speak`'s -0.4 mirrored |
  | `conceal` | `deontological_instrumental` | 0.4 | concealment as a means to an end; `lie`'s 0.5, smaller: nothing false is told |
  | `sabotage` | `precedent_substantive` | 0.4 | unmaking what stands (`writes: Site.condition`, `emits: site.damaged`); `reconstruct`'s -0.4 mirrored |
  | `sabotage` | `partisan_equitable` | -0.4 | harm done for one's side (`beneficiary: actor`); between `forge`'s -0.5 and `conceal`'s -0.3 |
  | `sabotage` | `grandiose_humble` | 0.3 | done unseen (`eligibility: presence:<site>`, no announcement); smaller than `conceal`, the act itself leaves a mark |
  | `sabotage` | `deontological_instrumental` | 0.6 | damage as a means; `transfer`'s 0.6 and below `forge`'s 0.8 |
  | `tend` | `precedent_substantive` | -0.2 | returns a body toward what it was (`writes: Person.body`); `restore`'s -0.2, the same reading for a person |
  | `tend` | `grandiose_humble` | 0.4 | care given at a bedside, broadcast by no channel; `conceal`'s direction, smaller |
  | `train` | `hierarchical_equal` | 0.3 | raising another's capability narrows the gap between them (`writes: Person.capability`, `beneficiary: subject`); `surveil`'s magnitude |
  | `train` | `precedent_substantive` | -0.3 | a craft handed on as it is held; `oblige`'s -0.3, `research`'s direction |
  | `interview` | `precedent_substantive` | -0.3 | an answer sought in what a witness remembers (`emits: finding.made`); `research`'s -0.7 direction, smaller: one person, not the archive |
  | `interview` | `partisan_equitable` | 0.3 | an inquiry hears the other's account; the impartial pole, at the smallest magnitude the table uses |

  Every other (verb, axis) pair of the five is `null`. No `deontological_instrumental` cell on `interview` (its old cell was a price, `:5963`'s CONFLICT note; not revived).
- WHERE: `engine/season/rosters.yaml::tables.alignment.uncelled` (four keys removed) and `::tables.alignment.cells.<axis>` (five verb keys per axis).
- TESTS: none new. The loader is the test: `_load_alignment` / `_check_alignment_density` refuse an un-celled verb, an off-roster axis or a non-number (`data/verbs.py:2887-2925`, `:2956`); `python -m pytest engine/season/tests/test_realm_requirements.py -q` (the lane file reading `celled_verbs`).
- FALSIFIER and CONTROL: FALSIFIER: after the commit `corpus_run --seasons 2` still lists any of the five under `RANKING EXCLUDES` (the cells did not reach `celled_verbs`, `data/verbs.py:3027`). CONTROL: the realm hash at seed 0, one season, before the commit equals the batch's base reading; the `tables.alignment` `sweep` arm `uniform` (`rosters.yaml:5544`) is the table's own control and is not touched. Probe already run (in-process, no file edit; scratchpad `b45_cells_probe.py`): `_load_alignment(cells=<the drafted table>, uncelled=<the four removed>)` → loads, and returns the thirteen cells above with `None` elsewhere.
- GATE: `python -m engine.season.harness.corpus_run --seasons 2` → the `RANKING EXCLUDES` and `RANKING DISCRIMINATION` lines quoted before (`reading @<base sha>`) and after; `python -m engine.season.harness.decision_spread --decisions --seed 0` → the `all referents` line quoted before and after (R-06.d's share is read, not asserted); the realm hash (`HASH READING`) at seed 0 after one season → moved (declared), quoted. The conjuncts' `reading:` records (R-06.a, R-08.a) are written by the last `Item:` commit; `holds` stays as it is (A-114).
- HASH MOVERS: every seeded world in which a person forms one of the five (their choice score is no longer 0.0 on every axis) or witnesses one (a witness now judges a sabotage or a cover by its cells: `rosters.yaml:5459-5460`, `:5471-5472`). Declared; the re-pin is B99's (P15).
- DEPENDS ON: EXISTS-IN-TREE `data/verbs.py::_load_alignment`, `::celled_verbs`, `harness/corpus_run.py` (the RANKING lines); V12 Batch BA1 (landed); V12 Batch B10 (landed).
- LEAST CODE: (1) cut: no — R-06.a names these verbs and the rule (`requirements.yaml:723-727`) is RULED-derived; (2) a ruling with no code: no — a cell is a value, not a ruling, and "Jordan's" left it carrier-less for a whole plan; (3) edit the owner in place: **chosen** — 13 cells and 4 deleted `uncelled:` lines in the one table `_load_alignment` reads; (4), (5) not needed. Net: about +20 YAML lines, 0 code.
- LAYER: Layer 2 (a registry code reads at runtime, CLAUDE.md §0.05). `04` rows read: §B.13 invariant 8 ("alignment keys ⊆ axes × verbs, and not all zero"), §A.2 (`data/`). One owner: `rosters.yaml: tables.alignment` through `data/verbs.py::_load_alignment`. No seam, import, Key-substrate or `.designs` read.
- PARALLEL: with B45.02 to B45.04 (other files); with B28 (same file, other keys: B28's `deed:` cell rows). Serial before B98 (B98.88's licence reads the new `deontological_instrumental` cells of `conceal` 0.4 and `sabotage` 0.6: with `refusal_axis` armed some persons refuse them, which its gate 2 counts) and before B99.
- COST and TIER: content; `sonnet`, `high`; `opus` reads the thirteen cells against the five rows once.
- LANDS IT: B45's producer; `Item: B45.01`, `[skip ci]`; the PR body lists the thirteen cells for Jordan (D-19).

### B45.02 — R-06's two conjuncts the register cannot count: R-06.c deleted, R-06.b's false sentence corrected · R-06.b, R-06.c · BUILD · HASH EQUAL
- SOURCE: `engine/season/harness/register.py:792-797`: a row is `met` only if every conjunct `holds: yes` (`for c in cs: if c.get("holds") != "yes": bad.append(...)`); an `unread` conjunct is skipped only for the reading checks (`:778-779`). So R-06.b's text "written at `holds: unread` so it neither holds nor blocks `met`" (`requirements.yaml:747-748`) is false: an unread R-06.b blocks R-06's `met` for ever. R-06.c: `expects: "passes"` (`:758`) over `python -m engine.season.harness.conviction_spread`, whose `main` returns 0 unconditionally (`conviction_spread.py:311-344`, `return 0` after printing; the only other exit is 2 for a missing `--candidate` path) and which states "The instrument does not choose between these" (`:340-342`). Its reading: exit 0 and `signature_breaks: 13 of 15 pursuits, 45 clauses` (`requirements.yaml:761-770`), "none is a ruling to fix" (`:772-774`). Review D (a) "AMBIGUOUS EXPECTS", re-verified by reading both files.
- ADVANCES: R-06 (its row can reach `met` on conjuncts that can be read).
- INSTRUCTION — the ladder, applied: R-06.c. (1) superseded: no. (2) irrelevant: no. (3) design document: R-06.c's own text names `16_PESSIMIST_CHAR_B`'s readings, which measure the table, not a run. (4) precedent: R-07.a's argv was repaired to an executable expression when the original could not be read (`requirements.yaml:852-855`, B02.05). (5) architecture: CLAUDE.md §0.1 pt 2 (an assertion must be able to observe the failure it excludes) and §0.2 (done means the behaviour executes): `conviction_spread` measures the table and cannot fail; the executing reading of "convictions spread decisions" is R-06.d (`decision_spread --decisions`, strict-top share above the control arm), which holds `yes`. **Ruled: "passes" cannot mean exit 0, and no predicate of that instrument is a run; R-06.c is deleted, its last reading quoted in the commit body.** `[ASSUMPTION; ladder step 5; Jordan to correct; revert: restore the conjunct as at 9dd9455b7]`. R-06.b: its UNDECIDED ("drop it as retired, or keep it so", `:747`) is answered by the register's code (step 5): "keep it so" is not a state the register has; keep the conjunct and correct the sentence to "B99 reads it like any other: a passing run is `yes`; it saturates and discriminates nothing (v11's note), which its reading's `does_not_show` says". No `holds`, no `status:` edited.
- WHERE: `engine/season/requirements.yaml` (R-06: delete conjunct `R-06.c`; R-06.b's `text:` last sentence).
- TESTS: none new. `python -m engine.season.harness.register --requirements` (the validator that reads the file) → exit 0, R-06 `of 4`.
- FALSIFIER and CONTROL: FALSIFIER: `register --requirements` refuses the edited row (a conjunct-id gap or a `partial` with no `yes`). CONTROL: the other eight rows' lines byte-equal before and after.
- GATE: `python -m engine.season.harness.register --requirements` → nine lines, R-06 `partial  2 of 4`, exit 0, quoted.
- HASH MOVERS: none (the file is read by the register and `m1_acceptance`, not by the loop).
- DEPENDS ON: EXISTS-IN-TREE `harness/register.py::check_requirements`, `requirements.yaml` R-06.
- LEAST CODE: (1) cut: **chosen for R-06.c** (−23 YAML lines); (2) a ruling with no code: chosen for R-06.b (one sentence); (3)–(5) not needed. Net: about −22 YAML lines, 0 code.
- LAYER: Layer 2's acceptance surface (`requirements.yaml`, "mechanism rather than prose", `register.py:802-805`). `04` row read: §C.12 cites `requirements.yaml` as the requirements surface (`04:956`). One owner: `requirements.yaml` through `register.check_requirements`. No seam, import or `.designs` read.
- PARALLEL: with B45.01, B45.03, B45.04; with B39 (it writes R-06.e's `reading:`, another key).
- COST and TIER: edit; `sonnet`, `medium`.
- LANDS IT: B45's producer; `Item: B45.02`, `[skip ci]`.

### B45.03 — eight register rows stop promising a B98 sweep; H-666's sweep moves into its live domain · H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671 · BUILD · HASH EQUAL
- SOURCE: `python - <<'E'` over `yaml.safe_load(open('engine/season/hole_register.yaml'))['rows']` @9dd9455b7: each row's `unblocks:` names "B98's sweep" (H-661, H-663, H-664, H-666, H-667, H-668, H-671) or "B98's flip of the floor" (H-483); `FIX(<key>)` on the same tree: `sitting_exchanges` 1, `answer_step` 0.25, `answer_ob` 2, `evidence_cap` 2.0, `evidence_from` 'case_file', `first_heard_ob` 1, `lean_level` 'minor' (each a first value shipped at B24.11, B24.17 or B24.37, not a control: `data/fixtures.py:1934-1968`), `self_told_floor` 0.0 (the control, `:1659`). No B98 position names any of them (`grep -n "sitting_exchanges\|answer_step\|answer_ob\|evidence_cap\|evidence_from\|first_heard_ob\|lean_level\|self_told_floor" workplans/valoria_master_workplan_v12_part44*.md` → only B98.90's heading "H-661..H-664 block"). H-666: `modules/social_contest/evidence.py:121` reads `merged = max(top.weight, (1.0 - miss) if cap is None else min(cap, 1.0 - miss))`; `1.0 - miss` is at most 1.0, so every point of the row's sweep `[1.0, 2.0, 3.0]` is inert (the row's own `owner:` says "a re-sweep below 1 is B98's"). Review C rows H-483, H-661 to H-671, re-verified.
- ADVANCES: none of THE NINE; the register's text matches the plan (no row claims a carrier that does not exist).
- INSTRUCTION — each row first decided (setting at control, or not): (a) **H-661, H-663, H-664, H-667, H-668, H-671: not settings at control** (each ships its first value; D-22 binds a control value) and no source states a reading a sweep could be judged against (each row's `cite:` "No document gives/derives/sizes …"; U9's rule: a flip would invent its target). Close: each row's `unblocks:` drops "and B98's sweep of …" and reads "<what it unblocks>; the value is Jordan's to correct (D-19); no B98 position (not a setting at control)". (b) **H-483: a real setting at control** → its `unblocks:` names B98.94 (`valoria_master_workplan_v12_part44_cont2.md`). (c) **H-666: shipped at 2.0, which is control-equivalent** (no cap binds above 1.0), so it is a setting at control in effect: its `sweep:` becomes `[2.0, 0.75, 0.5]` (the shipped point kept first; two points inside the live domain `(top weight, 1.0]`, `[ASSUMPTION: the probed set — basis: the setting's own range, B98 U11's precedent; Jordan to correct]`), its `owner:` sentence "a re-sweep below 1 is B98's" becomes "B98.96 holds it (BLOCKED: no target reading)", `default:` unchanged.
- WHERE: `engine/season/hole_register.yaml` rows H-483 (`unblocks`), H-661, H-663, H-664, H-667, H-668, H-671 (`unblocks`), H-666 (`sweep`, `owner`, `unblocks`).
- TESTS: none new. `python -m engine.season.harness.register --check` (R2 refuses a sweep with fewer than three distinct points).
- FALSIFIER and CONTROL: FALSIFIER: `register --check` reports a violation it did not report at the base. CONTROL: `python tools/ci_sim_fabrication_check.py` → exit 0 before and after (every `Fixtures` setting keeps its row); `DEFAULT_FIXTURES` unchanged (`git diff --stat` names only `hole_register.yaml`).
- GATE: `python -m engine.season.harness.register --check` → each check's violation count not above the base reading (both quoted); `python tools/ci_sim_fabrication_check.py` → exit 0.
- HASH MOVERS: none (the register is read by the corpus grader and the checks, not the loop; CLAUDE.md §3).
- DEPENDS ON: EXISTS-IN-TREE the eight rows; B98.94, B98.96 (`valoria_master_workplan_v12_part44_cont2.md`; named, not built).
- LEAST CODE: (1) cut the promise: **chosen** (text edits on eight rows); (2)–(5) not needed. Net: 0 code, about ±0 YAML lines.
- LAYER: Layer 2 data read by the register (`engine/season/hole_register.yaml`, CLAUDE.md §3: "read by the corpus grader, not the loop"). `04` rows read: §B.13 invariant 11 (every fixture the code names has a register row not graded `absent`). One owner: the register row per setting. No seam, import or `.designs` read.
- PARALLEL: with B45.01, B45.02, B45.04 (other files).
- COST and TIER: edit; `sonnet`, `low`.
- LANDS IT: B45's producer; `Item: B45.03`, `[skip ci]`.

### B45.04 — J-10, with its facts corrected, raised as one `needs_jordan` row · J-10; ED-IN-0379; B21.14 · LEDGER · HASH EQUAL
- SOURCE: `proposals/2026-11-12-subsystem-audit-suite/master/workplan_v12/V12_FOR_JORDAN.md:248` (J-10: do `commit`, `forgive`, `give`, `challenge`, `covenant` roll? plan assumes "they stay efficacy-relevant (they roll) and are NOT marked brute"); the tree @9dd9455b7: `verb_table.yaml` rows `commit` `brute: own`, `forgive` `brute: own`, `give` `brute: own`, `challenge` `brute: counterparty`, `covenant` `brute: seat` (python read of `['verbs']`; landed at `ca3f4bcf7`, B05, 2026-11-18); `registers/editorial_ledger_in.jsonl` ED-IN-0379 (ratified, 2026-11-18): a brute function "names no attribute and does not roll at all"; its cited proposal `proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-13-verb-governing-attributes.md:354-364` (Q2) answered **(A), no roll**, for exactly these five, "carried to B28's lane (B28.02, .05, .06, .08, .09) before B28 opens"; against it, `verb_table.yaml` `confer` (B21.14, merged 2026-11-25 at `52f923a4a`, after ED-IN-0379) left `brute: seat` for a draw in its lane's own item. Review D (b) row J-10 calls J-10 "superseded by B05's merge"; read whole, the tree supersedes the plan's *assumption*, not the question.
- ADVANCES: none of THE NINE directly; it unblocks B28's five draws (R-03.a `BUILT OUT` for `forgive`, `covenant`; R-04 contributor).
- INSTRUCTION — the ladder, applied: (1) superseded: ED-IN-0379 decided (A) for these rows, and the later B21 merge decided the opposite shape for a sibling row (`confer`); neither names the other, so neither supersedes. (2) irrelevant: no, B28 is live. (3) design document: S1-B and S1-D draw all five (B28's sources); Q2 says no. (4) precedent: B21.14 (draw wins, row flips) and B05.24 (no draw) both stand. (5) architecture: either is clean (a brute row, or a governing row); the loader enforces whichever the row says. **Survives**: two defensible options lead to materially different games ("under (A) a commitment is as strong as the chooser made it; under (B) the same choice holds or breaks by a draw", Q2), and either answer overwrites ratified text (ED-IN-0379's Q2 answer, or B28's ratified draws). Write ONE row, `ED-SC-0055`, `needs_jordan: true`, `status: open`, `system: social_contest (SC)`, citing ED-IN-0379, `2026-11-13-verb-governing-attributes.md` Q2, J-10, B21.14 (`verb_table.yaml` `confer` `governing_note`), B28.02/.05/.06/.08/.09, and the B28 verb-row inserts (applied in `valoria_master_workplan_v12_part35.md`); its `description:` states the question, the two options and how each plays, and "the plan builds (B) under `[ASSUMPTION]` with the brute row as the named revert; (A) drops the draw steps of the five B28 items and keeps their non-draw edits". Bump `references/id_reservations.yaml` SC `next_free` 55 → 56 in the same commit. J-10's line in `V12_FOR_JORDAN.md` is corrected to point at the row (the file is REFERENCE; one sentence).
- WHERE: `registers/editorial_ledger_sc.jsonl` (one row); `references/id_reservations.yaml` (SC `next_free`); `proposals/2026-11-12-subsystem-audit-suite/master/workplan_v12/V12_FOR_JORDAN.md` (J-10's row, one pointer).
- TESTS: none (a ledger row is not game state).
- FALSIFIER and CONTROL: FALSIFIER: `python tools/validate_ed_citations.py` refuses the new id or a citation in it. CONTROL: the same command before the commit.
- GATE: `python tools/validate_ed_citations.py` → exit 0; `python tools/currency_consistency_check.py` → exit 0.
- HASH MOVERS: none.
- DEPENDS ON: EXISTS-IN-TREE ED-IN-0379, the five rows, B21.14's `confer` row.
- LEAST CODE: (1) cut: no — B28 cannot load either way without an answer (the inserts in part 35); (2) a ruling: **chosen, but the ladder cannot make it** (above), so it is the one `needs_jordan` row; (3)–(5) n/a. Net: 0 code.
- LAYER: process surface (a ledger), CLAUDE.md §0.05 clause 4; no Layer 2 file. `04` rows: none govern a ledger.
- PARALLEL: with B45.01 to B45.03. Must merge before B28 opens (B28's five inserts cite it).
- COST and TIER: ledger; `opus`, `high` (the options' statement is a judgment node).
- LANDS IT: B45's producer; `Item: B45.04`, `[skip ci]`.

### B45.99 — close readings · v12 §1 · BUILD · HASH EQUAL (the re-pin is B99's, P15)
- INSTRUCTION: the batch's close per the skill: base and close realm hash at seeds 0, 1, 2 (one season) in the commit body (B45.01 the declared mover); `register --requirements` (nine lines), `register --check`, `m1_acceptance --summary`'s verdict line; `python tools/tests_for_diff.py --base <batch-start-sha>`'s lanes (the batch edits registries: the full gates, CLAUDE.md §0.4); no golden re-recorded (P15).
- GATE: the readings quoted; `python tools/export_sim_params.py --check` → exit 0 (no fixture changed: the control that nothing else moved).
- LANDS IT: B45's producer; `Item: B45.99`.

| STOP. Batch B45-settings-and-nine closes here | | | | | |
|---|---|---|---|---|---|

---

## Requirement carriers`**: for each unmet conjunct, the v12 or v13 batch that reads it once (B), (C) are in.

**Words.** A *setting at control* and a *flip*: `valoria_master_workplan_v13.md` §13. A *brute* row: `engine/season/rosters.yaml: brute_kinds` (a verb that never rolls). No word is coined here.

---

## Batch B45-settings-and-nine · lane IN · wave W? · step S? · HASH MOVER, one re-pin
INVOCATION: /methodology-execute Batch B45-settings-and-nine
IN-FLIGHT ROW: registers/handoffs/HANDOFF_IN.md, Open table
GATE: Batch BA1-cast-content @ce61cbf3055cd6326cb2f9ea6330af4ce5d4fc45 (the alignment table's shape and the cast whose pursuits score the cells; landed)
GATE: Batch B10-character @c21e451f19f778fcd80d8c15e712b9b86ef61640 (`celled_verbs`, the RANKING lines, the refusal axis the cells feed; landed)
SERIAL EDGES: none within the batch (four items, four distinct files or keys). With other batches, by file: `engine/season/rosters.yaml` `tables.alignment.cells` is also edited by B28 (its `deed:` cells, rows appended under each axis: different keys, the plan's §2.1 (f) append rule) — no gate; `engine/season/requirements.yaml` R-06 is also written by B39 (R-06.e's `reading:`) and B99 (every `holds`, `status:`) — B45.02 edits R-06.b's `text:` and deletes R-06.c, keys neither writes; `engine/season/hole_register.yaml` rows H-483, H-661 to H-671 are edited by no remaining batch (`git grep -n "H-66[1-8]\|H-671\|H-483" workplans/` names only B24's landed block and B98.90's heading). **Read-after-write edges this batch creates for the head:** B45.01 → B98.88 (its licence reads the `deontological_instrumental` cells, two of which B45.01 adds); B45.01 → B99 (R-06.a, R-08.a); B45.03 → B98.94, B98.96 (their register rows' text only); B45.04 → B28.02, .05, .06, .08, .09 (J-10's row must be raised before B28 opens: the inserts in part 35 ship the plan's assumption and name the revert).
PARALLEL ITEMS: B45.01 ‖ B45.02 ‖ B45.03 ‖ B45.04. Four files (`rosters.yaml`, `requirements.yaml`, `hole_register.yaml`, `registers/editorial_ledger_sc.jsonl` + `references/id_reservations.yaml`), no edge between them; B45.01 is the one mover and the others are hash-EQUAL text edits, so it is a set under §2.1 (f) only with B45.01 committed first or alone; read: B45.02 ‖ B45.03 ‖ B45.04 built together, B45.01 alone.
REQUIREMENT: R-06.a, R-08.a → `python -m engine.season.harness.corpus_run --seasons 2` at seed 0: `RANKING EXCLUDES` no longer names `conceal`, `interview`, `sabotage`, `tend`, `train` (it may name a verb B28 or a later batch makes formable: quoted, not asserted); R-06 → `python -m engine.season.harness.register --requirements` reads R-06 `of 4 conjuncts` and every check exits 0; no `status:` and no `holds` edited (A-114; B99 alone).
DIALS AT CONTROL: none. B45.01's cells ship at drafted values for Jordan's correction (D-19), not at control; no item ships a setting.
UNDECIDED:
  (U1) **The five cells' values** are drafted, not sourced (no proposal cells these five; `rosters.yaml` `uncelled:` lines 5457-5473 and the `interview` nulls at 5634, 5690, 5742, 5797, 5856, 5915, 5963 say so). Each is marked `[ASSUMPTION; content; Jordan to correct]` with its one-line reason, IN-08's method. The other reading, leaving them for Jordan, is what BA1.05's STOPS IF did and why R-06.a has no carrier (review D (a)); drafting changes less than a requirement nobody can meet.
  (U2) **Other uncelled verbs B28 makes formable.** `forgive` and `covenant` are `uncelled:` (`rosters.yaml:5445`, `:5474`); once B28.05 and B28.09 build them out, the corpus may list them under `RANKING EXCLUDES` and R-06.a reads `no` again. Not drafted here (the request names five); B99 quotes the line, and if it names them their cells are the same content pass, IN-08's method.
  (U3) **R-06.c deleted rather than rewritten** (B45.02). The other reading, `expects: signature_breaks 0 of 15`, makes R-06 unmeetable on content the reading itself says is "none a ruling to fix" (`requirements.yaml:772-774`); deletion changes less.
COST: content and data; producer `valoria-author` on `sonnet`, `high`; B45.01's values `opus` reads once against each verb row before the commit (a judgment node, CLAUDE.md §10); the close's terminal critique `opus`.
IDS: ED-SC-0055 (B45.04). ED-IN 0 of 406-420 (released); ED-SC-0056..0062 released; H 0 of H-1001..H-1020 (released: no item writes a hole-register row; B45.03 edits existing rows' text).
EST: 4.1 h [estimate: v12 §5's formula, 0.4 h × 4 + 2.5 h close]
C(B45-settings-and-nine): this block; `engine/season/rosters.yaml` (`tables.alignment`: `cells`, `uncelled`); `engine/season/data/verbs.py` (`_load_alignment`, `_check_alignment_density`, `celled_verbs`); `engine/season/verb_table.yaml` (the five rows, read only); `engine/season/requirements.yaml` (R-06); `engine/season/harness/register.py` (`_check_row`'s met rule, `:790-798`); `engine/season/harness/conviction_spread.py` (`main`); `engine/season/hole_register.yaml` (H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671); `registers/editorial_ledger_sc.jsonl`; `references/id_reservations.yaml`; instruments `corpus_run`, `register`, `decision_spread`; the permanent surface.
PARALLEL: with every batch of its wave: no remaining batch writes the keys it edits (SERIAL EDGES above). It must merge before B98 and B99 open (the head adds it to their gates) and B45.04 before B28 opens.

| pos | item | source | state | hash | gates on |
|---|---|---|---|---|---|
| B45.01 | the five uncelled verbs get alignment cells | R-06.a, R-08.a (review D (a)); `rosters.yaml:5457-5473`, `:5634` | CONTENT | MOVER(behaviour) | Batch BA1, Batch B10 |
| B45.02 | R-06's two conjuncts the register cannot count: R-06.c deleted, R-06.b's false sentence corrected | R-06.b, R-06.c; `register.py:792-797`; `conviction_spread.py:311-344` | BUILD | EQUAL | — |
| B45.03 | eight register rows stop promising a B98 sweep; H-666's sweep moves into its live domain | H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671 | BUILD | EQUAL | — |
| B45.04 | J-10, with its facts corrected, raised as one `needs_jordan` row | J-10 (`V12_FOR_JORDAN.md:248`); ED-IN-0379; B21.14 | LEDGER | EQUAL | — |
| B45.99 | close readings | v12 §1 | BUILD | EQUAL (the re-pin is B99's, P15) | B45.01 to B45.04 |
| STOP. Batch B45-settings-and-nine closes here | | | | | |

### B45.01 — the five uncelled verbs get alignment cells · R-06.a, R-08.a · CONTENT · HASH MOVER(behaviour)
- SOURCE: `python -m engine.season.harness.register --requirements` @9dd9455b7 → `R-06  partial  2 of 5 conjuncts`, `R-08  partial  2 of 3 conjuncts`; `engine/season/requirements.yaml:736` (R-06.a `holds: "no"`, line `RANKING EXCLUDES ['conceal', 'interview', 'sabotage', 'tend', 'train'] (no celled axis: declared uncelled: or all-null)`) and `:971` (R-08.a, the same line); `:739-741` ("the remaining cells are Jordan's or the CHAR content pass's (BA1.05's STOPS IF)"). At HEAD: `conceal`, `sabotage`, `tend`, `train` are `uncelled:` (`rosters.yaml:5457-5473`, each "NOT CELLED BY THE PRODUCER … #453 §9.x gives the row no lean"); `interview` is `null` on all seven axes (`:5634`, `:5690`, `:5742`, `:5797`, `:5856`, `:5915`, `:5963`, the last "CONFLICT resolved to null: the old -0.3 was a price"). No remaining v12 item authors them (`git grep -n "RANKING EXCLUDES\|uncelled" workplans/` names B99's argv table and B28.02's "CHAR's to author" for `give` only). Review D (a), re-verified.
- ADVANCES: R-06.a, R-08.a (`RANKING EXCLUDES` empties of these five; `RANKING DISCRIMINATION` counts their candidates).
- INSTRUCTION: in `engine/season/rosters.yaml` `tables.alignment`: delete the four `uncelled:` entries `conceal`, `sabotage`, `tend`, `train`; give each of the five a cell on all seven axis rows (a number, or `null`), the `interview` nulls replaced where a number is drafted. Every non-null cell carries `# B45.01 [ASSUMPTION; content; Jordan to correct; revert: the cell null (and, for the four, the verb back in `uncelled:` with its old reason)]: reasoned -- <reason>`. `selfish_selfless` stays `null` for all five (draft §3.4: "for whom" is the `beneficiary:` column's, `rosters.yaml:5557-5560`). The drafted values (D-19), each read off the verb's own row (`verb_table.yaml`: `writes`, `emits`, `beneficiary`, `eligibility`) and an existing cell of the same shape (S: one methodology):

  | verb | axis | cell | reason (one line; the sibling cell it is scaled from) |
  |---|---|---|---|
  | `conceal` | `partisan_equitable` | -0.3 | a cover taken for one's own advantage (`beneficiary: actor`); `forge`'s -0.5, smaller: nothing counterfeit is made |
  | `conceal` | `grandiose_humble` | 0.5 | the act is not to be seen: the direct opposite of putting oneself forward before witnesses; `speak`'s -0.4 mirrored |
  | `conceal` | `deontological_instrumental` | 0.4 | concealment as a means to an end; `lie`'s 0.5, smaller: nothing false is told |
  | `sabotage` | `precedent_substantive` | 0.4 | unmaking what stands (`writes: Site.condition`, `emits: site.damaged`); `reconstruct`'s -0.4 mirrored |
  | `sabotage` | `partisan_equitable` | -0.4 | harm done for one's side (`beneficiary: actor`); between `forge`'s -0.5 and `conceal`'s -0.3 |
  | `sabotage` | `grandiose_humble` | 0.3 | done unseen (`eligibility: presence:<site>`, no announcement); smaller than `conceal`, the act itself leaves a mark |
  | `sabotage` | `deontological_instrumental` | 0.6 | damage as a means; `transfer`'s 0.6 and below `forge`'s 0.8 |
  | `tend` | `precedent_substantive` | -0.2 | returns a body toward what it was (`writes: Person.body`); `restore`'s -0.2, the same reading for a person |
  | `tend` | `grandiose_humble` | 0.4 | care given at a bedside, broadcast by no channel; `conceal`'s direction, smaller |
  | `train` | `hierarchical_equal` | 0.3 | raising another's capability narrows the gap between them (`writes: Person.capability`, `beneficiary: subject`); `surveil`'s magnitude |
  | `train` | `precedent_substantive` | -0.3 | a craft handed on as it is held; `oblige`'s -0.3, `research`'s direction |
  | `interview` | `precedent_substantive` | -0.3 | an answer sought in what a witness remembers (`emits: finding.made`); `research`'s -0.7 direction, smaller: one person, not the archive |
  | `interview` | `partisan_equitable` | 0.3 | an inquiry hears the other's account; the impartial pole, at the smallest magnitude the table uses |

  Every other (verb, axis) pair of the five is `null`. No `deontological_instrumental` cell on `interview` (its old cell was a price, `:5963`'s CONFLICT note; not revived).
- WHERE: `engine/season/rosters.yaml::tables.alignment.uncelled` (four keys removed) and `::tables.alignment.cells.<axis>` (five verb keys per axis).
- TESTS: none new. The loader is the test: `_load_alignment` / `_check_alignment_density` refuse an un-celled verb, an off-roster axis or a non-number (`data/verbs.py:2887-2925`, `:2956`); `python -m pytest engine/season/tests/test_realm_requirements.py -q` (the lane file reading `celled_verbs`).
- FALSIFIER and CONTROL: FALSIFIER: after the commit `corpus_run --seasons 2` still lists any of the five under `RANKING EXCLUDES` (the cells did not reach `celled_verbs`, `data/verbs.py:3027`). CONTROL: the realm hash at seed 0, one season, before the commit equals the batch's base reading; the `tables.alignment` `sweep` arm `uniform` (`rosters.yaml:5544`) is the table's own control and is not touched. Probe already run (in-process, no file edit; scratchpad `b45_cells_probe.py`): `_load_alignment(cells=<the drafted table>, uncelled=<the four removed>)` → loads, and returns the thirteen cells above with `None` elsewhere.
- GATE: `python -m engine.season.harness.corpus_run --seasons 2` → the `RANKING EXCLUDES` and `RANKING DISCRIMINATION` lines quoted before (`reading @<base sha>`) and after; `python -m engine.season.harness.decision_spread --decisions --seed 0` → the `all referents` line quoted before and after (R-06.d's share is read, not asserted); the realm hash (`HASH READING`) at seed 0 after one season → moved (declared), quoted. The conjuncts' `reading:` records (R-06.a, R-08.a) are written by the last `Item:` commit; `holds` stays as it is (A-114).
- HASH MOVERS: every seeded world in which a person forms one of the five (their choice score is no longer 0.0 on every axis) or witnesses one (a witness now judges a sabotage or a cover by its cells: `rosters.yaml:5459-5460`, `:5471-5472`). Declared; the re-pin is B99's (P15).
- DEPENDS ON: EXISTS-IN-TREE `data/verbs.py::_load_alignment`, `::celled_verbs`, `harness/corpus_run.py` (the RANKING lines); V12 Batch BA1 (landed); V12 Batch B10 (landed).
- LEAST CODE: (1) cut: no — R-06.a names these verbs and the rule (`requirements.yaml:723-727`) is RULED-derived; (2) a ruling with no code: no — a cell is a value, not a ruling, and "Jordan's" left it carrier-less for a whole plan; (3) edit the owner in place: **chosen** — 13 cells and 4 deleted `uncelled:` lines in the one table `_load_alignment` reads; (4), (5) not needed. Net: about +20 YAML lines, 0 code.
- LAYER: Layer 2 (a registry code reads at runtime, CLAUDE.md §0.05). `04` rows read: §B.13 invariant 8 ("alignment keys ⊆ axes × verbs, and not all zero"), §A.2 (`data/`). One owner: `rosters.yaml: tables.alignment` through `data/verbs.py::_load_alignment`. No seam, import, Key-substrate or `.designs` read.
- PARALLEL: with B45.02 to B45.04 (other files); with B28 (same file, other keys: B28's `deed:` cell rows). Serial before B98 (B98.88's licence reads the new `deontological_instrumental` cells of `conceal` 0.4 and `sabotage` 0.6: with `refusal_axis` armed some persons refuse them, which its gate 2 counts) and before B99.
- COST and TIER: content; `sonnet`, `high`; `opus` reads the thirteen cells against the five rows once.
- LANDS IT: B45's producer; `Item: B45.01`, `[skip ci]`; the PR body lists the thirteen cells for Jordan (D-19).

### B45.02 — R-06's two conjuncts the register cannot count: R-06.c deleted, R-06.b's false sentence corrected · R-06.b, R-06.c · BUILD · HASH EQUAL
- SOURCE: `engine/season/harness/register.py:792-797`: a row is `met` only if every conjunct `holds: yes` (`for c in cs: if c.get("holds") != "yes": bad.append(...)`); an `unread` conjunct is skipped only for the reading checks (`:778-779`). So R-06.b's text "written at `holds: unread` so it neither holds nor blocks `met`" (`requirements.yaml:747-748`) is false: an unread R-06.b blocks R-06's `met` for ever. R-06.c: `expects: "passes"` (`:758`) over `python -m engine.season.harness.conviction_spread`, whose `main` returns 0 unconditionally (`conviction_spread.py:311-344`, `return 0` after printing; the only other exit is 2 for a missing `--candidate` path) and which states "The instrument does not choose between these" (`:340-342`). Its reading: exit 0 and `signature_breaks: 13 of 15 pursuits, 45 clauses` (`requirements.yaml:761-770`), "none is a ruling to fix" (`:772-774`). Review D (a) "AMBIGUOUS EXPECTS", re-verified by reading both files.
- ADVANCES: R-06 (its row can reach `met` on conjuncts that can be read).
- INSTRUCTION — the ladder, applied: R-06.c. (1) superseded: no. (2) irrelevant: no. (3) design document: R-06.c's own text names `16_PESSIMIST_CHAR_B`'s readings, which measure the table, not a run. (4) precedent: R-07.a's argv was repaired to an executable expression when the original could not be read (`requirements.yaml:852-855`, B02.05). (5) architecture: CLAUDE.md §0.1 pt 2 (an assertion must be able to observe the failure it excludes) and §0.2 (done means the behaviour executes): `conviction_spread` measures the table and cannot fail; the executing reading of "convictions spread decisions" is R-06.d (`decision_spread --decisions`, strict-top share above the control arm), which holds `yes`. **Ruled: "passes" cannot mean exit 0, and no predicate of that instrument is a run; R-06.c is deleted, its last reading quoted in the commit body.** `[ASSUMPTION; ladder step 5; Jordan to correct; revert: restore the conjunct as at 9dd9455b7]`. R-06.b: its UNDECIDED ("drop it as retired, or keep it so", `:747`) is answered by the register's code (step 5): "keep it so" is not a state the register has; keep the conjunct and correct the sentence to "B99 reads it like any other: a passing run is `yes`; it saturates and discriminates nothing (v11's note), which its reading's `does_not_show` says". No `holds`, no `status:` edited.
- WHERE: `engine/season/requirements.yaml` (R-06: delete conjunct `R-06.c`; R-06.b's `text:` last sentence).
- TESTS: none new. `python -m engine.season.harness.register --requirements` (the validator that reads the file) → exit 0, R-06 `of 4`.
- FALSIFIER and CONTROL: FALSIFIER: `register --requirements` refuses the edited row (a conjunct-id gap or a `partial` with no `yes`). CONTROL: the other eight rows' lines byte-equal before and after.
- GATE: `python -m engine.season.harness.register --requirements` → nine lines, R-06 `partial  2 of 4`, exit 0, quoted.
- HASH MOVERS: none (the file is read by the register and `m1_acceptance`, not by the loop).
- DEPENDS ON: EXISTS-IN-TREE `harness/register.py::check_requirements`, `requirements.yaml` R-06.
- LEAST CODE: (1) cut: **chosen for R-06.c** (−23 YAML lines); (2) a ruling with no code: chosen for R-06.b (one sentence); (3)–(5) not needed. Net: about −22 YAML lines, 0 code.
- LAYER: Layer 2's acceptance surface (`requirements.yaml`, "mechanism rather than prose", `register.py:802-805`). `04` row read: §C.12 cites `requirements.yaml` as the requirements surface (`04:956`). One owner: `requirements.yaml` through `register.check_requirements`. No seam, import or `.designs` read.
- PARALLEL: with B45.01, B45.03, B45.04; with B39 (it writes R-06.e's `reading:`, another key).
- COST and TIER: edit; `sonnet`, `medium`.
- LANDS IT: B45's producer; `Item: B45.02`, `[skip ci]`.

### B45.03 — eight register rows stop promising a B98 sweep; H-666's sweep moves into its live domain · H-483, H-661, H-663, H-664, H-666, H-667, H-668, H-671 · BUILD · HASH EQUAL
- SOURCE: `python - <<'E'` over `yaml.safe_load(open('engine/season/hole_register.yaml'))['rows']` @9dd9455b7: each row's `unblocks:` names "B98's sweep" (H-661, H-663, H-664, H-666, H-667, H-668, H-671) or "B98's flip of the floor" (H-483); `FIX(<key>)` on the same tree: `sitting_exchanges` 1, `answer_step` 0.25, `answer_ob` 2, `evidence_cap` 2.0, `evidence_from` 'case_file', `first_heard_ob` 1, `lean_level` 'minor' (each a first value shipped at B24.11, B24.17 or B24.37, not a control: `data/fixtures.py:1934-1968`), `self_told_floor` 0.0 (the control, `:1659`). No B98 position names any of them (`grep -n "sitting_exchanges\|answer_step\|answer_ob\|evidence_cap\|evidence_from\|first_heard_ob\|lean_level\|self_told_floor" workplans/valoria_master_workplan_v12_part44*.md` → only B98.90's heading "H-661..H-664 block"). H-666: `modules/social_contest/evidence.py:121` reads `merged = max(top.weight, (1.0 - miss) if cap is None else min(cap, 1.0 - miss))`; `1.0 - miss` is at most 1.0, so every point of the row's sweep `[1.0, 2.0, 3.0]` is inert (the row's own `owner:` says "a re-sweep below 1 is B98's"). Review C rows H-483, H-661 to H-671, re-verified.
- ADVANCES: none of THE NINE; the register's text matches the plan (no row claims a carrier that does not exist).
- INSTRUCTION — each row first decided (setting at control, or not): (a) **H-661, H-663, H-664, H-667, H-668, H-671: not settings at control** (each ships its first value; D-22 binds a control value) and no source states a reading a sweep could be judged against (each row's `cite:` "No document gives/derives/sizes …"; U9's rule: a flip would invent its target). Close: each row's `unblocks:` drops "and B98's sweep of …" and reads "<what it unblocks>; the value is Jordan's to correct (D-19); no B98 position (not a setting at control)". (b) **H-483: a real setting at control** → its `unblocks:` names B98.94 (`valoria_master_workplan_v12_part44_cont2.md`). (c) **H-666: shipped at 2.0, which is control-equivalent** (no cap binds above 1.0), so it is a setting at control in effect: its `sweep:` becomes `[2.0, 0.75, 0.5]` (the shipped point kept first; two points inside the live domain `(top weight, 1.0]`, `[ASSUMPTION: the probed set — basis: the setting's own range, B98 U11's precedent; Jordan to correct]`), its `owner:` sentence "a re-sweep below 1 is B98's" becomes "B98.96 holds it (BLOCKED: no target reading)", `default:` unchanged.
- WHERE: `engine/season/hole_register.yaml` rows H-483 (`unblocks`), H-661, H-663, H-664, H-667, H-668, H-671 (`unblocks`), H-666 (`sweep`, `owner`, `unblocks`).
- TESTS: none new. `python -m engine.season.harness.register --check` (R2 refuses a sweep with fewer than three distinct points).
- FALSIFIER and CONTROL: FALSIFIER: `register --check` reports a violation it did not report at the base. CONTROL: `python tools/ci_sim_fabrication_check.py` → exit 0 before and after (every `Fixtures` setting keeps its row); `DEFAULT_FIXTURES` unchanged (`git diff --stat` names only `hole_register.yaml`).
- GATE: `python -m engine.season.harness.register --check` → each check's violation count not above the base reading (both quoted); `python tools/ci_sim_fabrication_check.py` → exit 0.
- HASH MOVERS: none (the register is read by the corpus grader and the checks, not the loop; CLAUDE.md §3).
- DEPENDS ON: EXISTS-IN-TREE the eight rows; B98.94, B98.96 (`valoria_master_workplan_v12_part44_cont2.md`; named, not built).
- LEAST CODE: (1) cut the promise: **chosen** (text edits on eight rows); (2)–(5) not needed. Net: 0 code, about ±0 YAML lines.
- LAYER: Layer 2 data read by the register (`engine/season/hole_register.yaml`, CLAUDE.md §3: "read by the corpus grader, not the loop"). `04` rows read: §B.13 invariant 11 (every fixture the code names has a register row not graded `absent`). One owner: the register row per setting. No seam, import or `.designs` read.
- PARALLEL: with B45.01, B45.02, B45.04 (other files).
- COST and TIER: edit; `sonnet`, `low`.
- LANDS IT: B45's producer; `Item: B45.03`, `[skip ci]`.

### B45.04 — J-10, with its facts corrected, raised as one `needs_jordan` row · J-10; ED-IN-0379; B21.14 · LEDGER · HASH EQUAL
- SOURCE: `proposals/2026-11-12-subsystem-audit-suite/master/workplan_v12/V12_FOR_JORDAN.md:248` (J-10: do `commit`, `forgive`, `give`, `challenge`, `covenant` roll? plan assumes "they stay efficacy-relevant (they roll) and are NOT marked brute"); the tree @9dd9455b7: `verb_table.yaml` rows `commit` `brute: own`, `forgive` `brute: own`, `give` `brute: own`, `challenge` `brute: counterparty`, `covenant` `brute: seat` (python read of `['verbs']`; landed at `ca3f4bcf7`, B05, 2026-11-18); `registers/editorial_ledger_in.jsonl` ED-IN-0379 (ratified, 2026-11-18): a brute function "names no attribute and does not roll at all"; its cited proposal `proposals/2026-11-12-subsystem-audit-suite/proposals/2026-11-13-verb-governing-attributes.md:354-364` (Q2) answered **(A), no roll**, for exactly these five, "carried to B28's lane (B28.02, .05, .06, .08, .09) before B28 opens"; against it, `verb_table.yaml` `confer` (B21.14, merged 2026-11-25 at `52f923a4a`, after ED-IN-0379) left `brute: seat` for a draw in its lane's own item. Review D (b) row J-10 calls J-10 "superseded by B05's merge"; read whole, the tree supersedes the plan's *assumption*, not the question.
- ADVANCES: none of THE NINE directly; it unblocks B28's five draws (R-03.a `BUILT OUT` for `forgive`, `covenant`; R-04 contributor).
- INSTRUCTION — the ladder, applied: (1) superseded: ED-IN-0379 decided (A) for these rows, and the later B21 merge decided the opposite shape for a sibling row (`confer`); neither names the other, so neither supersedes. (2) irrelevant: no, B28 is live. (3) design document: S1-B and S1-D draw all five (B28's sources); Q2 says no. (4) precedent: B21.14 (draw wins, row flips) and B05.24 (no draw) both stand. (5) architecture: either is clean (a brute row, or a governing row); the loader enforces whichever the row says. **Survives**: two defensible options lead to materially different games ("under (A) a commitment is as strong as the chooser made it; under (B) the same choice holds or breaks by a draw", Q2), and either answer overwrites ratified text (ED-IN-0379's Q2 answer, or B28's ratified draws). Write ONE row, `ED-SC-0055`, `needs_jordan: true`, `status: open`, `system: social_contest (SC)`, citing ED-IN-0379, `2026-11-13-verb-governing-attributes.md` Q2, J-10, B21.14 (`verb_table.yaml` `confer` `governing_note`), B28.02/.05/.06/.08/.09, and the B28 verb-row inserts (applied in `valoria_master_workplan_v12_part35.md`); its `description:` states the question, the two options and how each plays, and "the plan builds (B) under `[ASSUMPTION]` with the brute row as the named revert; (A) drops the draw steps of the five B28 items and keeps their non-draw edits". Bump `references/id_reservations.yaml` SC `next_free` 55 → 56 in the same commit. J-10's line in `V12_FOR_JORDAN.md` is corrected to point at the row (the file is REFERENCE; one sentence).
- WHERE: `registers/editorial_ledger_sc.jsonl` (one row); `references/id_reservations.yaml` (SC `next_free`); `proposals/2026-11-12-subsystem-audit-suite/master/workplan_v12/V12_FOR_JORDAN.md` (J-10's row, one pointer).
- TESTS: none (a ledger row is not game state).
- FALSIFIER and CONTROL: FALSIFIER: `python tools/validate_ed_citations.py` refuses the new id or a citation in it. CONTROL: the same command before the commit.
- GATE: `python tools/validate_ed_citations.py` → exit 0; `python tools/currency_consistency_check.py` → exit 0.
- HASH MOVERS: none.
- DEPENDS ON: EXISTS-IN-TREE ED-IN-0379, the five rows, B21.14's `confer` row.
- LEAST CODE: (1) cut: no — B28 cannot load either way without an answer (the inserts in part 35); (2) a ruling: **chosen, but the ladder cannot make it** (above), so it is the one `needs_jordan` row; (3)–(5) n/a. Net: 0 code.
- LAYER: process surface (a ledger), CLAUDE.md §0.05 clause 4; no Layer 2 file. `04` rows: none govern a ledger.
- PARALLEL: with B45.01 to B45.03. Must merge before B28 opens (B28's five inserts cite it).
- COST and TIER: ledger; `opus`, `high` (the options' statement is a judgment node).
- LANDS IT: B45's producer; `Item: B45.04`, `[skip ci]`.

### B45.99 — close readings · v12 §1 · BUILD · HASH EQUAL (the re-pin is B99's, P15)
- INSTRUCTION: the batch's close per the skill: base and close realm hash at seeds 0, 1, 2 (one season) in the commit body (B45.01 the declared mover); `register --requirements` (nine lines), `register --check`, `m1_acceptance --summary`'s verdict line; `python tools/tests_for_diff.py --base <batch-start-sha>`'s lanes (the batch edits registries: the full gates, CLAUDE.md §0.4); no golden re-recorded (P15).
- GATE: the readings quoted; `python tools/export_sim_params.py --check` → exit 0 (no fixture changed: the control that nothing else moved).
- LANDS IT: B45's producer; `Item: B45.99`.

| STOP. Batch B45-settings-and-nine closes here | | | | | |
|---|---|---|---|---|---|

---

## The head's §11.2 count row (not applied: the head's)

**The head's §11.2 row** (`valoria_master_workplan_v13.md:340`) — "B98's 47 BLOCKED positions | 47 of B98's 86 setting positions (66 of part 2 §4's 105 settings)" is stale. Counted by `awk -F'|' '/^\| B98\.[0-9]/{n++; s=$5; gsub(/^ +| +$/,"",s); if(s ~ /^BLOCKED/) b++; else if (s ~ /^BUILD/) f++; else o[s]++} END{print n, b, f; for(k in o) print k, o[k]}' workplans/valoria_master_workplan_v12_part44.md` @9dd9455b7 → **91 table rows (B98.01 to B98.90 and B98.99) = 90 setting positions + B98.99; 19 BLOCKED, 69 BUILD (flip) + B98.99, 1 READING (B98.87), 1 RETIRED (B98.26)**; three BUILD positions keep a BLOCKED row inside (B98.31, B98.66, B98.67: `awk … if ($5 ~ /BLOCKED/) c++` → 22 state cells naming BLOCKED). Replacement row text: "B98's 19 BLOCKED positions | 19 of B98's 90 setting positions (and a BLOCKED row inside B98.31, B98.66, B98.67) ship at their control value through B99 …". With this part's insertions and B98.05's correction: **96 setting positions: 22 BLOCKED (19 + B98.91, B98.95, B98.96), 71 BUILD (69 − B98.05 + B98.92, B98.93, B98.94), 1 POINTER (B98.05), 1 READING, 1 RETIRED** — recount with the same command on the folded table; the head writes the command's output, not these figures.

The row's figures counted B98.05 as BUILD and omitted B98.91 to B98.96; recount with the same command on the folded table (B98.05 is POINTER; B98.91, B98.95, B98.96 BLOCKED; B98.92, B98.93, B98.94 BUILD).

---

## Requirement carriers

Unmet conjuncts at 9dd9455b7 (`requirements.yaml`, `holds` ≠ `yes`), the batch that reads each before the catch-alls (B36 "each holds", B40 "all nine", B99 "all nine"), after this part. "v13 sibling lanes" are the other gap batches of this directory, not written when this part was; a conjunct marked **catch-all only** has no reader in v12 or this part, and is named so the head can check the siblings.

| conjunct | today | reader (v12 / this part) | can that reader make it true? |
|---|---|---|---|
| R-04.a | no | B12c (`requisition`), B25 (`open_case`), B32 (`determine`, `convene`; `confer` B32.13, `revoke` B32.14 built but not in its REQUIREMENT line) | partly: **`establish` — catch-all only** (no remaining item makes it execute with `via`; review D (a)) |
| R-04.c1 | unread | B22 (`train`), B36 (the chronicle) | yes |
| R-04.c2 | no | — | **catch-all only** (carriers B21, B23 landed; no item targets writs answered in the realm) |
| R-04.c4 | unread | B22 (moved from B20 by `06` §1; B19 and B20 carry the decider) | yes (the decider) |
| R-04.c5 | unread | B19, B20 ((ii), (iii)); B30 (the grid) | (i) the duel in computed play at seeds 0–2: **catch-all only**; B28.06/.07 move the challenge chain but no REQUIREMENT line names (i) |
| R-04.c6 | unread | B12c | yes |
| R-04.c7 | unread | — | **catch-all only** (H-497: the inquiry ending; carriers B11, B24 landed) |
| R-05.a/.b/.c | unread | B35 (M3), B23 contributor, B38 re-read | yes, with `knot` BLOCKED (B35.28) |
| R-06.a | no | **B45.01** (the cells), B99 | yes for the five; U2: `forgive`, `covenant` may join the EXCLUDES line once B28 builds them out |
| R-06.b | unread | B99 (B45.02 removes the false "neither holds nor blocks") | yes (the cast tests pass) |
| R-06.c | unread | **deleted by B45.02** | n/a |
| R-07.c | unread | B22 (as R-04.c4) | yes |
| R-07.d | unread | B99 (passes: `1 passed`, reading @9962cb7) | yes; nothing owed (A-114: only B99 writes `holds`) |
| R-08.a | unread | **B45.01**, B99 | yes, as R-06.a; the tie reading itself is B99's |
| R-09.b | unread | B39.34 | yes |

Left with a catch-all only: **R-04.a (`establish`), R-04.c2, R-04.c5 (i), R-04.c7** — none in this lane (FA, FA, PC, FI); the head checks the sibling lanes' parts for them.

---

## Dropped

- **R-07.d, R-06.b as work items**: nothing owed. R-07.d passes on its own argv (`requirements.yaml:916-920`) and only B99 writes `holds` (A-114); R-06.b passes and is read by B99 (its false sentence is corrected inside B45.02, not an item of its own).
- **A sweep position for H-661, H-663, H-664, H-667, H-668, H-671**: not settings at control (each ships a first value) and no source states a reading to judge a sweep by; a READING position would run instruments and decide nothing (B45.03 closes the promise instead).
- **A new position for H-542, H-543, H-544**: the three rows are read only under `road_hazard` on; they ride B98.95.

