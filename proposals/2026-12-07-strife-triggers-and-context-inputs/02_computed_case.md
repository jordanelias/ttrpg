# A computed case that names a person, so the court can detain (B51.20)

## Status: PROPOSED. Design only; resolves nothing at runtime (CLAUDE.md §0.05). Every drafted value is `[ASSUMPTION; Jordan to correct]`. Reverting it means dropping the build; nothing has been written.
## Lane: WR (Batch B51, item B51.20; Opus Stage 0b.4; M2 link 8, ED-WR-0024). Read against the tree at `39e0488fb`. All paths are under `engine/season/`. Probes ran with `PYTHONHASHSEED=0` and were not kept.

## 0. Is the gap still open? The plan's cut condition, read first

The plan says to re-read this item after S-R04.c3.06 (`R04.c3j/1`, "`open_case` declined at formation by the opener's belief") and to cut it if that closes the gap. It does not close it, and none of the rows built since closes it either.

| row | on this tree? | what it changed | closes which question |
|---|---|---|---|
| S-R04.c3.06 | **no.** PR #700's merge subject: "S-R04.c3.01 MATTER dockets a held petition; c3.06 read and reverted". `ED-IN-0503`: "S-R04.c3.06 reverted, docket as a Record". `decision/options.py::opening_set` has no scope decline for `open_case`. | nothing. Built, it would only remove Candidates (an accused outside the bench's scope). It names no arrangement. | none |
| S-R04.c3.01 (`ec59acf4c`) | yes | `loop/matter.py::dock_petitions`: MATTER dockets a held petition for the judge it is addressed to. The item is `_docket_item(matter, None, rid)`, so it names **no arrangement**. | none: its items dispose `oblige` (`state/gate.py::UNDECLARED_DISPOSAL`) |
| S-R04.c3.02 (`d70eaa34e`) | yes | the `warrant` row. It forms only on a `Docketed` referent (`world_q.accused_before`: a living person a live docket item names before the asker's bench). `_eff_warrant` mints `issue`'s `dispensation` with `terms` = the accused, which `rosters.yaml: warrant_sourced` (`arrest: dispensation`) makes an arrest warrant. `issue` still forms on a `Proposition` (B21.54 stands). | **(3)**, see §3 |
| B28.02 | yes | `delivery_sourced`: a held paper is tendered to its addressee. | none: it carries a writ and names no accused |
| B50.02 (`39e0488fb`) | yes | `world_q.carried_row`: a carried petition is heard under `FALLBACK_ROW` (`arbitration`, `disposes: oblige`), or under `determining_arrangement()` (`parliamentary_debate`, `disposes: Record`) where it names a rung that needs a count. | none: neither row disposes `detain` |

**The gap, measured on this tree.** A docket item made by computed play names either no arrangement (`open_case`, `dock_petitions`) or `arbitration` (`carry`). `_eff_determine` therefore opens an `oblige`, never a `detain` (`loop/effects_information.py:821`: `kind = ... UNDECLARED_DISPOSAL` where the row is `None`). The two rows that dispose `detain` are `legal_trial` and `examination` (`arrangements.yaml:383`, `:421`), and no computed act names either one. **Questions (1) and (2) are open. Question (3) is answered by S-R04.c3.02.**

## (1) The operand: which row a computed case is heard under

**The AX-2 condition already holds for every computed case.** `open_case` declares `referent_class: Accusable` (B27.30). `world_q.accusables_held` stamps a person only where `person_q.holds_dispute` reads, from the opener's own ledger, a deed of his that the opener condemns. The row's typed cell adds `own_ledger` of `subject` (conjunct `charge`). "A person whose condemned deed the opener's own ledger holds" therefore describes every `open_case` computed play can form. The rule needed is only: **which row is the case heard under.**

**The rule.** Where the act names no arrangement, the case is heard under the row that the **authority of the seat exercised** prosecutes:

- `authority` = `data/rosters.py::AUTHORITY_BY_FACTION[<the faction of Act.via>]`. This is the same reading `state/gate.py::seat_has_authority` makes for `may_determine`'s fourth conjunct.
- `row` = a new two-member roster, `rosters.yaml: case_rows` `[ASSUMPTION; medium; Jordan to correct; revert: delete the roster, and every computed case names no row, as today]`:
  - `polity: legal_trial` (`detain`; rite `accusatorial`, the rite that has an accuser, which S-R04.c3.04's `accuser` key on the case file already names);
  - `church: inquisition_hearing` (`ban`).
- The loader refuses a member whose row's `authority` is not its key, or whose row `_determinable` rejects. An authority with no member (`guild`, `parties`) names no row, so it disposes `oblige` as today.

**Why the seat's authority and not a table of wrongs.**

1. **Precedent decides the mapping (ladder step 4).** The `arrangements.yaml` header to the SC-03a rows already reads the kinds by the nature of the bench: "a SECULAR bench imprisons (`legal_trial` ...) ... the Church's bench, whose terminal outcome is excommunication -> `ban`" (`arrangements.yaml:376-379`). The roster writes that reading down once.
2. **It cannot wedge (ladder step 5).** `may_determine` conjunct 4 refuses a seat whose authority differs from the row's. A row chosen by the **opener's** authority passes that conjunct for the opener's own bench. `open_case`'s `authority` conjunct (`basis: scope`, `sits_over` the matter's place) already asks that bench for the ground conjunct 3 asks (`sits_over` the party's home). Where the accused has since moved off that ground, `may_determine` refuses the opener exactly as it does today. That is named here and not changed. A row chosen any other way could dock a matter that no bench over it may determine, and it would sit on the docket until it lapses.
3. **Leaving the Church out would be scripting drift.** At seed 0, four seasons, all six computed cases that opened were opened by Church seats (`off_cardinal_justice`, `off_senior_inquisitor`; §4). A roster that names only `polity` would special-case an authority. Under the rule as written, the Church's case bans and the Crown's case detains, and both come from the one column.
4. **The draw grades the outcome, in code.** `data/arrangements.py::kind_at` gives each of `legal_trial`, `inquisition_hearing` and `arbitration` one kind at every band, because `disposes_by_band` is empty for all three. `_eff_determine` therefore opens the restraint at Overwhelming, Success and Partial (`DISPOSING_BANDS`), with the band as the edge's `degree`. At Failure, `_failed` writes the case file's `failed` and `dismissed` stages and opens nothing. A table mapping wrongs to rows would grade a second time and has no source to author it from. ⚠ `arrangements.yaml: disposal` lists `tenure:oblige` at Partial for `detain` (and no tenure at Partial for `oblige`), but `_eff_determine` reads `kind_at` and not that table. So in code a Partial verdict detains, graded Partial. This disagreement predates this design and binds today's `oblige` rows the same way. It is named here, not decided: a weak case that still imprisons is a cost the build names in its commit.

**Is the row needed now that a warrant can arrest? Yes, for a narrower reason.** S-R04.c3.02 already lets a docketed accused be taken into custody (§3), so the obvious cut is `case_rows` itself. That cut takes one thing away. The arrest is the executor's resisted draw, made before any hearing, so after the cut the trial that follows can only oblige: **no hearing's outcome restrains**. The row is needed for the verdict, not for custody. (`arrangements.yaml: disposal.detain` also lists `record:acquittal` at Failure, but nothing in `loop/` performs that write, so this design claims nothing for it.)

**Where it is derived: world-side in `_eff_open_case`, not person-side in `operands_for`.** This departs from the INSTRUCTION's wording, but not from its LEAST CODE line, which says "Opus recommends the owner (the court), not the operand rule". It is decided by precedent (`_eff_carry` calls `world_q.carried_row`, the B28.04 and B50.02 owner, inside the effect) and by architecture:

- opening a case is a remit act and is not drawn (`_eff_open_case`'s docstring), so no person-side reader (`View.odds`, the believed proceeding) needs the row before the act;
- the derivation reads `a.via`, which the fold already holds, and asks nothing about the person's beliefs;
- `decision/options.py::opening_set` is a function edited one splice at a time (v16 §1.4.9's table), and this rule does not need it.

**The edit, at its owner.** `_eff_open_case`: `arrangement = d.get(DOCKET_ARRANGEMENT)`, and where that is `None`, `arrangement = case_row(w, a.via)`. The one reader is `world_q.case_row`, placed beside `carried_row`. One quantity, the row a docket item is heard under, then has one derivation per docketing route in one module: `carried_row` from the petition for `carry`, and `case_row` from the seat for `open_case`. They read different inputs because the acts differ: a complaint carried by right, and a case opened by remit. `_eff_open_case`'s docstring line "WHICH arrangement a computed case is heard under is NOT DERIVED here -- no source exists" is rewritten to cite the roster. A hand-built act that names a row keeps it, and the existing declines are unchanged. The case file's `arrangement` key and its stages (`_declared_stages` of the row's rite) follow from the row. `_eff_determine` is **not** edited, because it already reads `docketed_under` and opens the row's kind (§5's prototype shows it does).

## (2) The refusal: the same case answers a held `compliance.withheld`

**What an official holds after a refusal, measured.** This used the hand-built scene of `tests/test_fa_decree_binds.py::_recall_scene`: the Duke issues a writ through `off_duke`, which grants `determine` and `issue`; its addressee answers `evade / defy`; the Duke witnesses the answer. Afterwards:

- `person_q.suspicions(duke)` is `{OTHER: 1}`;
- `world_q.accusables_held(w, duke)` is `()`, and `holds_dispute(duke, OTHER)` is `False`;
- **no `open_case` Candidate forms on the refuser.**

The answer claim is about the **writ**, not about the man who answered it (`suspicions`' docstring: "the answer claim names the writ and not its answerer"). The dispute owner therefore never sees it. The only reader that pairs the refusal to the person is `suspicions`, which `world_q.recalls` uses to open a recall at `Fixtures recall_suspicion` (3).

**The rule: one term, on the one owner.** `questions_for`'s `accusable` stamp (`world_q.py:8283`) also carries the persons whom `suspicions(p, admit=commanded)` reads above 0. `admit` is `recalls`' own command basis, so a refusal of a writ the seat did not command counts for nothing. The new reader is `world_q.refusers_held(w, p)` `[ASSUMPTION; medium; Jordan to correct; revert: drop the term]`. Everything downstream is unchanged and is (1)'s: `open_case` forms on the refuser, and the case is heard under the row of the authority of the seat he opens it through. **One design serves both uses.** A refusal of the Crown's writ is a Crown case, and a won Crown case detains.

- **The duty of office still governs who can be tried (B21d.05, not changed).** `open_case` is an opponent row with `regard_sign` -1. Against a man the opener's ledger names on a seat of the opener's own faction, the Candidate forms only through a seat that outranks that man's named station down its chain (`decision/options.py::_duty_exempt`), or past `betrayal_band` (2.0). A superior's writ to a subordinate officer of his chain is the usual case, and it passes. A refusal by a **peer** officer of the issuer's faction forms no case: it adds no grievance, so `_betrays` cannot lift the decline. A peer is answered, if at all, by `recalls` (where `may_dismiss` admits his seat), not by a case. (In the prototype, `officers_named(duke)` was `{}`, so the decline was not exercised there.)
- **The case comes before the recall, not instead of it.** A case is available at the first refusal held. The recall (`revoke` of the refuser's seats) waits for `recall_suspicion` (3). The case reaches a man with no seat, whom the recall cannot touch.
- **Rejected: depositing `compliance.withheld` about the answerer** (adding it to `rosters.yaml: kinds_about_the_actor`, B27.29's precedent). `suspicions` pairs an answer by the writ it names (`c.subject in made`). Moving the deposit to the person would leave `suspicions` and `recalls` reading nothing, a read/write asymmetry (CLAUDE.md §0.1 pt 1).
- **Rejected: widening `holds_dispute` or `accusables_held`.** `disputes_held` composes on `accusables_held`, so a refusal would become a duel occasion (`challenge`) against a man beside the issuer. The refusal joins the `Accusable` stamp line only, after `disputes_held` has read `accused`.
- **AX-2 holds.** `suspicions` reads the official's own ledger (the writs he made and the answers he holds). No other person's ledger is read, and no writ names a person, so B21.54 stands.
- **Named limit: the charge.** A refusal case's file carries the charge `said_of` picks about the refuser, which is whatever the official holds about him (the prototype's was `exists:Person`). `_opener_cites` reads the same claims, so the refusal is not entered as a filed item. The disposal does not read the charge, but the sitting's items may (a thinner case loses more often). This is a cost the build measures and does not fix: fixing it would mean a second pairing rule beside `suspicions`.
- **Named limit: a refusing village.** M2 link 8's refusing village is a cohort. `accusables_held` excludes a cohort on either side, and the build's `refusers_held` keeps that exclusion, so a village's refusal is still answered by `march` and `requisition`. This design answers a **person's** refusal only.

## (3) Pre-trial `arrest`: answered by S-R04.c3.02, nothing to design

The plan kept `arrest` for "a warrant `determine`'s resolution may later supply". The tree now supplies one earlier than that. Once a matter is on the docket, the judge whose bench sits over it can issue a `warrant` on the accused (`Docketed`, `accused_before`), and the warrant is the `dispensation` that `arrest`'s `warrant_sourced` line reads. `arrest`'s `detain` then opens on the seat that issued the warrant (`_eff_arrest`). Pre-trial custody, verdict custody (§1) and release (`pardon`, `Restrained`, closing both `detain` and `ban`) now each have an act. **Superseded (ladder step 1): S-R04.c3.02 is the successor; nothing is built here.** At the readings in §4, `warrant` is attempted 0 times, because the same gate (§4) holds it.

## (4) The cost, read on the base [ENTRY]

**The question.** Does a computed case survive to `determine` within two seasons? **Answer: no. No computed case reaches `determine` at seeds 0, 1 or 2, in two seasons or in four.** The cause is downstream of this design: `determine` forms on no docketed matter.

| `39e0488fb`, realm seeds 0 / 1 / 2 | two seasons | four seasons |
|---|---|---|
| `open_case` attempted | 1 / 0 / 0 | 12 / 1 / 0 |
| `case.opened` | 0 / 0 / 0 (seed 0's one attempt: `case.unauthorized`) | 6 / 0 / 0 (all in season 3; all by Church seats, `off_cardinal_justice` ×5 and `off_senior_inquisitor` ×1) |
| other docketing | none | seed 1: `matter.docketed` 1 (`dock_petitions`, row `None`), `petition.carried` 1 (`arbitration`) |
| docket items with a `date` (a sitting slot) | 0 | **0 of 8.** `slot_for` is `None` for every matter |
| `convene` attempted, `date.fired` | 0, 0 | seed 0: 1, 1; seed 1: 2, 1. Each was `off_guild_leader` at `set_s_021`; seed 0's six matters stand at `set_s_034` |
| bench holders with a sitting before them (`sittings_before`) | none | none (10 at seed 0, 8 at seed 1) |
| `determine` attempted · `warrant` · `arrest` | 0 · 0 · 0 | 0 · 0 · 0 |
| disposal edges opened by `determine` | 0 | 0 (`determine` never ran) |
| `compliance.withheld` | 2 / 0 / 1 | 2 / 2 / 2 |

**Why `determine` never forms.** `determine` declares `referent_class: Party` (B32.24). `world_q.parties_before` stamps only a person on the docket of a **fired sitting** before the asker's bench (`sittings_before`, which requires a docket item with a `date` at a venue whose firing the judge holds). `_eff_open_case` fills a slot only where `slot_for` finds a convened Date at a venue holding the matter's place. Otherwise it appends a **dateless** item, which `sittings_before` skips ("a dateless item is no sitting"). At seed 0 the opener (`p_npc_038`, the cardinal justice) holds a seat granting `convene`, and he convenes nothing for his own six cases.

**Who holds the refusals (two seasons).** At seed 0, `p_npc_041` refused a writ of `p_npc_003`, made through `off_restoration_leader`, which grants `issue` only and no `determine`. `suspicions(p_npc_003)` is `{}`, so the issuer holds no answer. The other refusals at seeds 0 and 2 are a guard cohort's (`cohort_guard_off_duchess_hafenmark`), which no case can name. **§2's term would therefore stamp nobody at two seasons on the base**, and its build is EQUAL there by this reading. That is a reading of who holds what, not a run of the build.

**What this costs the build.**

- **Its realm line is zero until a computed docket item gets a sitting.** That link (a `convene` answering a docketed matter, or `_eff_open_case` docking into a slot it can create) belongs to the docket and sitting owners (`R04.c3`: B28.31 reads "`determine` executing"; `convene`'s re-entry, v16 part 2 R-04.a). It is not built here. The build therefore carries a hand-built falsifier (§5), and its commit body says that its realm reading waits on that link.
- **Declared hash mover (behaviour):** EQUAL wherever no computed case opens (seeds 0 to 2 at two seasons, by the table above). It moves at seed 0, four seasons. The six case files' `arrangement` would become `inquisition_hearing`, and their stages would change from `arbitration`'s rite (`default`) to `inquisitorial`. No edge changes there, because no `determine` runs.
- **The plan's premise, re-read.** The INSTRUCTION's "`determine` acts 3 to 4 per four-season run" is not reproduced on this tree at seeds 0 to 2 (attempted 0). S-R04.c3.01's own body records "determine **formed** 0 -> 4" at seed 1, four seasons, on its branch, and R04.c3j/1's close notes that "formed determine is not executed determine".

## (5) The falsifier the build carries

**Test** (game-state; lane `season_loop` by tree, `conftest.py: TREE_LANE`; the suite is `fa`, the same as `tests/test_fa_decree_binds.py`, whose `_recall_scene` it reuses). It is hand-built because §4's gate is not this design's:

1. `off_duke` (Valorsmark, so `polity`; it grants `issue` and `determine`) issues a writ to `OTHER`, whom the Duke's ledger names on no seat of his faction. `OTHER` answers `evade / defy`, and the Duke witnesses it.
2. **Formation:** `opening_set` for the Duke forms an `open_case` Candidate on `OTHER` that carries **no** `arrangement` key. Before the build, no such Candidate forms (measured, §2).
3. **The court:** the Candidate's act, folded through `off_duke`, emits `case.opened`, and the docket item names `legal_trial`, derived by `_eff_open_case`. The case file's `arrangement` is `legal_trial`.
4. **The verdict:** `determine` by the Duke through `off_duke` on `OTHER`, at Success, opens a live `detain` owned by `OTHER` on `off_duke`.

**Controls, in the same file:**

- `OTHER` **complies** instead of defying: no `open_case` Candidate on him (measured: none).
- The same act **naming** `arbitration` keeps it, and the verdict opens an `oblige`, so a named row wins over the derived one.
- A **peer** officer of the Duke's faction, named in the Duke's ledger on a seat of rank equal to his, refuses: no `open_case` Candidate forms (the duty decline, §2).
- A seat whose faction maps to no `case_rows` member (a Guilds seat, authority `guild`) docks with a `None` row and obliges, as today.

**Prototype run on this tree (monkeypatched in a probe, not kept; the `issue` and `determine` draws forced to Success).** The refusal stamp was added over `accusables_held`. `open_case` then formed on the refuser. Folded with no arrangement, it docketed `(OTHER, None)`, and `determine` opened `oblige` on `off_duke`. Folded naming `legal_trial`, it docketed `(OTHER, 'legal_trial')`, and `determine` opened **`detain`** on `off_duke`. The complied control formed no `open_case`. This shows the fold, `_eff_open_case`'s decline rules and `_eff_determine` admit the chain unedited. Only the two derivations (§1, §2) are missing.

**The plan's withdrawal falsifier, run against this design.** It does not name a person in a writ: `issue` keeps `referent_class: Proposition`, so B21.54 stands. It does not read another person's ledger: §2 reads `suspicions` of the opener's own ledger, and §1 reads the seat exercised. **It stands.**

## What this design does not do

- It does not give a computed docket item a sitting (§4). Until something does, no computed `determine`, `warrant` or verdict `detain` runs. The build's realm line waits on that link.
- It does not file the refusal as the case's charge (§2, named limit).
- **On the base, the refusal half reaches nobody yet** (§4). The issuers of the refused writs at two seasons hold no bench, or did not hear the answer. The term is live code that fires when a judge's writ is refused in his hearing. Until then it is paper, and this design claims nothing for it in the realm.
- It does not answer a cohort's refusal (§2, named limit), and it does not make a docketed **complaint** a prosecution. `dock_petitions` (row `None`) and `carry` (`arbitration`) still oblige. A petition is a private complaint, and a case opened by remit is the bench's own.
- It does not touch `decision/options.py`, `_eff_determine`, `may_determine` or B21.54.

**Build owed (a later WR position; it waits on B50.02, landed at `39e0488fb`, and on B51.17):** the `case_rows` roster and its loader check, `world_q.case_row`, one line in `_eff_open_case`, `world_q.refusers_held`, one term on `questions_for`'s `accusable` line, and §5's test file. It declares MOVER(behaviour) as §4 states.
