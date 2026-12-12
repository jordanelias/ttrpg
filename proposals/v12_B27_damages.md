# v12 B27.15 — a remedy to the petitioner's person: the `damages` disposal

## Status: PROPOSED

Design-first (`workplans/valoria_master_workplan_v12_part31.md` `### B27.15`). Reference under CLAUDE.md §0.05: nothing
here is a mechanism, and its `## Status:` line gates nothing. Its build is HELD on this file's merge (ED-1094) and on a
batch naming it, and gates on B12c (the stores lane, `proposals/2026-11-12-subsystem-audit-suite/proposals/14_VERBS_MATERIAL_B_stores.md`).
Written on `0370ba3cc` (B27.01 to B27.13 landed, B27.13 falsified and unbuilt). Every symbol, key and roster cited below
was `git grep`-ed on that tree and is quoted at its line.

**Sources.** PRES (`proposals/2026-11-12-subsystem-audit-suite/proposals/U5c_SC_proceedings_residue.md`) §8 part 2:
*"His person (design-first) … Not built until its design names the amount's owner"*. SC_C
(`16_PESSIMIST_SC_C_a_verdict_names_its_party.md`) "The resolution, decided" 4: *"A remedy to his person is a `damages`
disposal kind: design-first, a store movement the bench orders"*. Ruling A-38 (`unified/DECISIONS_ANSWERED.md:45`):
*"B: the petitioner (or a seat he names)"*. PRES §8 part 1 is built (B27.11); this file is part 2.

**What it changes in `engine/season/` at runtime, once built.** One disposal kind more. A determination under a row that
names `damages` (as its kind, or at a band of its map) moves stores from the party's person-rung to the petitioner's,
through `_shift`, under the determining judge's own act, and opens no edge. No seeded row names it, so the realm does
not move (HASH EQUAL at the build as at this item); the build's gate is a hand-built world.

## The tree this composes on (quoted, `0370ba3cc`)

| symbol | where | the line, quoted |
|---|---|---|
| `DISPOSABLE_KINDS` | `engine/season/state/gate.py:235-237` | `DISPOSABLE_KINDS = frozenset(` / `{UNDECLARED_DISPOSAL} \| {kind for row in ARRANGEMENTS.values() for kind in kinds_of(row)` / `if kind in TENURE_KINDS and kind != SEAT_DISPOSAL})` |
| what it means | `state/gate.py:224` | `the kinds a determination opens ON \`via\`` |
| its gate reader | `state/gate.py:1717` | `and ((opened and t.kind in DISPOSABLE_KINDS)` |
| `RECORD_DISPOSAL` | `state/gate.py:231` | `RECORD_DISPOSAL = "Record"` |
| `PETITIONED_DISPOSALS` | `state/gate.py:240` | `PETITIONED_DISPOSALS = frozenset({SEAT_DISPOSAL, RECORD_DISPOSAL})` |
| `DETERMINABLE_DISPOSALS` | `state/gate.py:241` | `DETERMINABLE_DISPOSALS = DISPOSABLE_KINDS \| PETITIONED_DISPOSALS` |
| `_determinable` | `loop/effects_information.py:217` | `return kinds_of(row) <= DETERMINABLE_DISPOSALS and row["close"] != "consent"` |
| `_DISPOSES_LITERALS` | `data/arrangements.py:74` | `_DISPOSES_LITERALS = frozenset({"Record", "none", "yield"})` |
| the row's kind check | `data/arrangements.py:413` | `if kind not in _DISPOSES_LITERALS and kind not in TENURE_KINDS:` |
| a `disposal:` row per kind | `data/arrangements.py:417` | `if kind not in disposal_table:` |
| B27.02's band map | `data/arrangements.py:396` | `` `disposes:` IS ONE KIND, OR A MAP FROM BAND TO KIND `` |
| `kind_at` | `data/arrangements.py:480` | `return row["disposes_by_band"].get(band) if row["disposes_by_band"] else row["disposes"]` |
| `kinds_of` | `data/arrangements.py:485` | `return frozenset(row["disposes_by_band"].values()) if row["disposes_by_band"] else frozenset({row["disposes"]})` |
| B27.11's key | `data/arrangements.py:89` | `_DISPOSES_TO_VALUES = frozenset({"petition"})` |
| B27.11's reader | `loop/effects_information.py:742` | `if kind == UNDECLARED_DISPOSAL and row is not None and ARRANGEMENTS[row]["disposes_to"] == "petition":` |
| `DISPOSING_BANDS` | `data/verbs.py:1623` | `DISPOSING_BANDS = frozenset(band for band, writes in VERB_TABLE["determine"].writes_by_degree.items() if any(pair.startswith("Tenure.") for pair in writes))` |
| C-1's report | `data/verbs.py:1611` | `if any(kind not in _DISPOSES_LITERALS and "determine" not in (openers.get(kind) or ()) for kind in kinds_of(row)):` |
| the Record band check | `loop/effects_information.py:760` | `if seat is None or (res is not None and _MINTED not in VERB_TABLE[a.verb].writes_at(res.degree)):` |
| `_MINTED` | `loop/effects_information.py:58` | `_MINTED = "Record.exists"` |
| the petitioned-row decline | `loop/effects_information.py:499` | `if arrangement is not None and ARRANGEMENTS[arrangement]["disposes"] in PETITIONED_DISPOSALS and petition_seat(w, petition) is None:` |
| `_shift` | `loop/effects_shared.py:183` | `def _shift(src, dst, kind: str, amount) -> None:` |
| `whole_amount` | `loop/effects_shared.py:150` | `return isinstance(amount, int) and not isinstance(amount, bool) and amount >= 1` |
| a side that is no rung | `loop/effects_economy.py:243` | `if src is None or dst is None:` (`_eff_transfer`, then `return NO_CHANGE`) |
| a person IS his person-rung | `state/world.py:1367-1368` | `_node = self.rungs.get(who)` / `if _node is not None and _node.kind == "person":` |
| `rung_kinds` | `rosters.yaml:275` | `values: [person, hearth, community, settlement, territory, province, duchy, realm]` |
| a petition's content | `rosters.yaml:196` | `petition:     [terms, to, from]` |
| the creating act | `queries/world_q.py:2334-2339` | `def _creating_act(w: World, rid: str):` … `return causing_act(w, made) if made is not None else None` |
| `default_store_kind` | `data/fixtures.py:659` | `default_store_kind="grain",        # \`H-121\`, swept grain / salt / coin` |
| `stakes_ob` | `data/fixtures.py:1499` | `stakes_ob={kind: 0 for kind in roster("tenure_kinds")},   # \`H-428\`, swept 0 (control, SHIPPED) / 0.5x / 1x / 2x` |
| its key check | `data/fixtures.py:2192` | `if stakes != kinds:` (`kinds` = `set(roster("tenure_kinds"))`) |
| `_stakes_kind` | `seam/wrappers/sigma.py:920-924` | `opened = [k for k in fx.get("stakes_ob") if verb in _OPENERS_FROM_EFFECTS.get(k, ())]` … `return disposed if disposed in opened else None` |
| `(Rung, stores)` at ENCOUNTER | `write_matrix.yaml:417-419` | `field:   "stores"` / `steps:   [MAT, RES, ENC]` |
| the bases bind Tenures | `architecture/meta/04_CODE_ARCHITECTURE.md:600` | `kind is Tenure => one of:` |
| the gate never sees stores | `loop/effects_governance.py:656-657` | `NOT a Tenure write, so F3 asks nothing of it: the seat's authority` / `over the rung is the precondition's \`purview\` conjunct, and the gate never observes stores` |
| no effect folds a party's act | `loop/effects_information.py:680-681` | `the Acts a fold resolves are minted at DELIBERATE and enter \`w.acts\` at RESOLVE` / `alone, so no effect can form or fold a party's act` |

## (1) `damages` is a disposal kind beside `oblige`, `detain` and `ban`

**Copied** (PRES §8 part 2; the item's point 1): "`oblige` runs from a person to a seat (`04` §B.7), so a remedy to a
person is a store movement the bench orders: a disposal kind `damages` beside `oblige`, `detain` and `ban` (a
`transfer` from the party's rung to the petitioner's, with its `stakes_ob` row), adding one member to
`DISPOSABLE_KINDS`."

**Read against the tree, one word of it cannot land as written, and the reading taken is stated.** `DISPOSABLE_KINDS`
is no longer a list anyone adds to: it is *derived* from the rows, and only over `TENURE_KINDS` (`gate.py:235-237`); its
meaning is *the kinds a determination opens ON `via`* (`gate.py:224`), and its gate reader admits an OPENED Tenure of a
kind in it (`gate.py:1717`). `damages` opens no Tenure. Put into that set it would be read as an edge kind, which is
this item's falsifier (PRES §8: *"No new edge kind, no new gate basis"*). So the one member lands where the tree's other
non-Tenure disposal landed. Ladder step 4, precedent: `RECORD_DISPOSAL` (CR-36, B21c.04) is a disposal the determining
act writes itself, opening no edge; it is a literal in `_DISPOSES_LITERALS` and a named constant in `state/gate.py`
joined into `DETERMINABLE_DISPOSALS`, the set `_determinable` reads. `damages` takes the same three seats:

1. `data/arrangements.py::_DISPOSES_LITERALS` gains `"damages"` (so `_load_arrangement`'s kind check at `:413`,
   `_load_disposal`'s at `:321` and C-1's report at `data/verbs.py:1611` all admit it as a literal, not a Tenure kind).
2. `state/gate.py` gains `DAMAGES_DISPOSAL = "damages"`, joined directly:
   `DETERMINABLE_DISPOSALS = DISPOSABLE_KINDS | PETITIONED_DISPOSALS | {DAMAGES_DISPOSAL}`. **Not** into
   `PETITIONED_DISPOSALS`: that set's other reader, `_eff_open_case` at `effects_information.py:499`, declines a row in
   it whose petition names no seat, and a damages petition names a person, not a seat.
3. `arrangements.yaml: disposal:` gains a `damages` row (the loader refuses a kind with no row, `:417`), stating every
   band and `impasse`, `oblige`'s row with its Tenure write replaced: Overwhelming `["stores:damages", "regard+",
   "precedent"]`, Success `["stores:damages", "regard+"]`, Partial `["docket:adjourned"]`, Failure `["grievance",
   "docket:other_forum"]`, impasse `["docket:other_forum"]`; `rosters.yaml: disposal_writes` gains the one id
   `stores:damages` (no `weight`: it deposits no claim, `loop/witness.py:524-527` acts only on a weighted
   `SITTING_CLAIMS` write). `[ASSUMPTION: the row's cells — basis: ladder step 4, `oblige`'s row (`arrangements.yaml:307-312`),
   the disposal whose Partial is `docket:adjourned` though the effect opens it graded; the table is the sitting's
   description, and which kind a band disposes is the band map's (point 4), not this row's.]`

**The movement itself** is `transfer`'s body, `_shift(src, dst, kind, amount)` (`effects_shared.py:183`), the one body of
every act that moves stores between two rungs; no second mover is written. *The party's rung* and *the petitioner's*
are their person-rungs: a person-kind rung whose id is the person's (`state/world.py:1367-1368`). The petitioner is the
actor of the petition's creating act (`world_q._creating_act`, `:2334`), read through one new public reader beside
`petition_seat` (`world_q.petitioner(w, petition)`), never the petition's present holder (a petition may be `give`n and
`carry`d by a courier, `effects_information.py:574`). `[ASSUMPTION: the two readings — basis: "his person" (PRES §8 part
2) is the person, and a person's own `person`-kind rung is the one store that is his and nobody's household; the
petition's `from` (`rosters.yaml:196`) is the PLACE it rose from (`_eff_petition`'s docstring), so paying it would be a
remedy to a place. Revert: read `containing_rung_of` for both sides (the hearth), one line in the effect.]`

**`stakes_ob`.** Its key set is exactly `tenure_kinds`, refused otherwise (`fixtures.py:2192`), and `_stakes_kind`
finds a kind only among those some effect's `Tenure(...)` literal opens (`sigma.py:920-924`), so on this tree a
`damages` row would carry no stakes term at all (the `Record` rows' reading). The row the copied text names lands on
B12c: MAT_B §4 already widens the table beyond Tenure kinds (*"`Fixtures stakes_ob` (SC-B's table) gains
`requisition: 0.5`"*), and the build gates on B12c, so it composes on that widened key check rather than writing one.
No edit here: `_stakes_kind` is not edited to name `DAMAGES_DISPOSAL`. The stake kind is derived from the row's
effects, as `seam/wrappers/sigma.py:917-920` already does (`_OPENERS_FROM_EFFECTS`, never a verb's or a kind's
name); the pricing term is inert at the shipped value `0` (every other row's control, H-428) and is deferred to
B12c, with the widened key check, and swept with H-428's arms; its live value is `[ASSUMPTION]` and listed for
Jordan (D-19).

**Falsifier (1).** `DAMAGES_DISPOSAL in DISPOSABLE_KINDS` after the build, or any `Tenure(...)` constructed with kind
`"damages"` (`git grep -n '"damages"' engine/season/loop/`), or a new name in `rosters.yaml: tenure_kinds`: each is
the new edge kind this item refuses. **Control:** the three shipped Tenure kinds stay `DISPOSABLE_KINDS` exactly
(`test_verdict_witnessed.py:25`'s `DISPOSALS`), and a determination under an `oblige` row opens its `oblige` as before.

## (2) The amount's owner: a key of the arrangement row, `award:`

**The open point PRES names**, settled by CLAUDE.md §0's ladder. Steps 1 and 2 do not answer it (nothing superseded
it; its subject lives). Step 3 does not: PRES §8 part 2 says only *"Not built until its design names the amount's
owner"*, and MAT_B §2 sizes a `transfer` by its operand, which a determination does not carry. **Step 4 answers it**,
by eliminating two of the three places the item names and taking the third on its precedent:

| candidate | what the tree says it is | verdict |
|---|---|---|
| a `stakes_ob` row | the OBSTACLE term, *"THE WEIGHT OF WHAT AN ACT WOULD TAKE OR IMPOSE, in obstacle, by the Tenure kind it opens"* (`fixtures.py:1494`, read by `sigma.py::_stakes_term`) | **rejected.** One number would size two quantities (how hard the verdict is to reach, and what it moves): an S defect (*calculations consistent in methodology*). It keeps its own job in (1). |
| the petition's `terms` | what the petition is ABOUT, the matter `carry` dockets (`_eff_carry`: *"the matter is the petition's `terms`"*); for a damages case it names the party | **rejected.** The amount would need a fourth content key on `petition` (`rosters.yaml:196`), which no computed petition can fill (`H-80`, the single-referent limit `_eff_petition`'s row records): a key only a hand-built act writes. |
| **an arrangement row's key** | the row already owns *what* a determination disposes (`disposes:`); B27.01 put a per-forum whole number beside it, `ballots` (`arrangements.py:456`: `ballots = row.get("ballots", 1)`) | **taken.** The size of what a row disposes sits with the kind it disposes: one owner of the disposal. |

So: **`award:`**, the ordinary word for the sum a court orders paid (CLAUDE.md §4), a whole number of units of
`default_store_kind` (`fixtures.py:659`, H-121, the one owner of an undeclared store kind; no second kind fixture).
Loaded by `_load_arrangement` on `quorum`'s two-way discipline (`arrangements.py:443-453`): **required exactly when
`DAMAGES_DISPOSAL in kinds_of(row)`, refused otherwise**, and refused unless `whole_amount` holds. `_ARRANGEMENT_KEYS`
gains it and the returned dict carries it. It is read by one reader, `_eff_determine`'s damages site, so B27.16's
review (*a key lands WITH the reader that needs it*) keeps it.

**Not scaled by the band.** B27.02 made the band map the one place a verdict's degree chooses its consequence (A-80);
running `award` through `_scaled`/`task_fraction` as well would answer one question twice. A row that wants a smaller
remedy at Partial maps Partial to another kind (point 4); under `damages` itself Partial adjourns
(`docket:adjourned`, the row's own cell) and the effect declines there, the matter staying docketed.

**What the party holds.** The amount moved is `min(award, the party's person-rung's store of the kind)`; where that is
less than one whole unit the determination declines (`NO_CHANGE`, `determine.refused` on the `write` clause) and the
matter stays docketed. Ladder step 5: refusing every partial payment would let any party holding less than the award
escape every damages verdict and keep his matter on the docket indefinitely; `min` confines that residue to the party
who holds none of the kind, and conserves exactly (`_shift`). `[ASSUMPTION: partial payment — basis: step 5 as stated;
revert: decline unless the whole award is held, `transfer`'s and `requisition`'s precondition shape.]`

**Values.** No seeded row carries `disposes: damages`, so the build ships no `award` value and the realm hash does not
move. The first `award` authored on a seeded row has no source and is `[ASSUMPTION]`, listed for Jordan (D-19), with
the `stakes_ob` size of (1).

**Falsifier (2).** A row naming `damages` with no `award:` loads, or a row with `award:` and no `damages` loads, or
`award: 0` loads: each is a key without its reason or a reason without its key. A determination under such a row that
moves a number other than `min(award, held)`. **Control:** a row with `award: 3` over a party holding 2 moves 2; over a
party holding 0 declines and the docket item still names the matter.

## (3) The movement is the bench's act, under no new basis

**Read against `04` §C.2's bases.** Every basis there is a clause of one condition: `kind is Tenure => one of:`
(`04_CODE_ARCHITECTURE.md:600`). A `(Rung, stores)` write is not a Tenure write; the gate never observes stores
(`effects_governance.py:656-657`, `_eff_requisition`'s docstring, the same split `may_renew`'s states). So the store
movement asks **no** basis; `determination` is not engaged (no edge opens), and the authority to order it is what the
fold already asks before the body runs, the row's `bench` conjunct (`may_determine`). The write passes the matrix:
`(Rung, stores)` is writable at ENCOUNTER (`write_matrix.yaml:417-419`, `_eff_march`'s precedent), the step at which
`determine`'s contest folds.

**So it is `_eff_determine`'s act, the `determination` row's own effect**, at a fourth disposal site beside the
Tenure site, the seat-`hold` site and the Record site (`effects_information.py:747-767`): the party's person-rung and
the petitioner's are resolved, the band's `writes:` must name `Rung.stores` (read off the table, never spelt: the
Record site's check at `:760` is the precedent), the amount is (2)'s, and `Change` names BOTH rungs, the party's first,
each `Subject.entity("rungs", id, earns=band_kind, fields=("stores",))` (`_eff_transfer`'s G4 shape, `effects_economy.py`
after `:243`) — the `stores` receipt the item's build gate reads. The matter leaves the docket in the same `perform`
as every disposal. `verb_table.yaml: determine` `writes:` gains `Rung.stores` at Overwhelming and Success only,
check-only on every other row as `Record.exists` is. Partial does not declare it and so the effect declines there
(`NO_CHANGE`, the matter stays docketed), the row's own `docket:adjourned`: the Record site's precedent
(`effects_information.py:752-761`, *a band that does not [name the write] (Partial: the disposal table's
`docket:adjourned`) declines*). Declines, each `NO_CHANGE` before anything is built: a docket item
naming no petition, a petition with no creating act, either person with no person-rung (`_eff_transfer`'s *a side that
is no rung*, `:243`), and (2)'s held-nothing case. A party who is his own petitioner moves nothing (one store) and G4's
no-op receipt refuses it with no line here.

**REJECTED: a follow-on act of the party's** (the bench rules, the party then pays by his own `transfer`). Ladder step
5 with step 4: no effect can form or fold another person's act (`effects_information.py:680-681`, B24.31's paragraph on
the `consent` row, the same wall); the party's later `transfer` would wait on a chooser that has no reason to form it
(`places_in_need` is B12c's, and names no debt); and an unpaid order would need a carrier of the debt between two
persons, which `oblige` cannot be (Person → Seat, `04` §B.7): a new edge kind. Ladder step 4 for the taken reading:
`_eff_requisition` already moves a rung's stores its actor does not own, under the precondition's authority and no
gate basis.

**Falsifier (3).** `state/gate.py` gains a basis name, `tenure_write_basis` gains a clause, or the damages write is
admitted only because some new branch of the gate reads `"damages"`: each is the new gate basis this item refuses. A
damages determination whose Event names no `(Rung, stores)` receipt, or names one rung only (half a transfer:
matter left the world). **Control:** the same determination with `award` absent from the planted row (the loader
refuses it) or with the row naming `oblige` moves no store; total stores of the kind over all rungs are equal before
and after the damages determination (MAT_B §6's conservation reading).

## (4) The band map's place for `damages`, and `disposes_to: petition` for a person

**A band may name it.** B27.02's map is `disposes: {band: kind}`, every value passing the one kind check
(`arrangements.py:412-419`), so with (1)'s literal a row may write `disposes: {Overwhelming: damages, Success: damages,
Partial: oblige}`. Which bands may be named is `check_disposes_bands`' (`data/verbs.py:1626`): `DISPOSING_BANDS`, the
bands whose `determine` `writes:` names a `Tenure.` field (`verbs.py:1623`): Overwhelming, Success, Partial. Adding
`Rung.stores` to those cells leaves that set as it is, and `Failure` stays refused (its write is B27.01's `failed`
stage). `kind_at(row, band)` (`:480`) is the one reader of the band's kind, and `kinds_of(row)` (`:485`) what
`_determinable` and the two checks below read. Two reads that today take the scalar `row["disposes"]` must ask
`kinds_of` for `damages` instead, or a band-mapped row with damages at one band slips past them: `_eff_open_case`'s
docking decline (a row that may dispose `damages` docks only an item naming a petition, `:499`'s shape: else
`_eff_determine` declines that matter at every sitting, the wedge `_determinable`'s docstring promises never to dock)
and the `award:` requirement of (2). `sigma.py::_stakes_kind` reads the scalar before any roll (`:923`) and keeps
doing so (its documented reading: the row's one kind is the `Success` entry, `arrangements.py:397-398`).

**`disposes_to: petition` is not read for `damages`.** B27.11's key answers *which seat* an `oblige` binds the party to
(`_DISPOSES_TO_VALUES = frozenset({"petition"})`, read only `if kind == UNDECLARED_DISPOSAL`, `:742`), and `detain` and
`ban` already ignore it (`arrangements.py:460-461`: *"A restraint (`detain`, `ban`) keeps the bench's seat whatever the
key says"*). `damages` has no seat: whom it serves is its definition, the petitioner's person. So the key gains no
member (`petitioner` would be a second owner of what the kind already says) and the effect reads it for `oblige` alone,
as today. On a mixed map with `disposes_to: petition`, Partial's `oblige` opens on the petition's seat (B27.11) and
Success's `damages` pays the petitioner's person: one petition, two readings, each by its kind. Ladder step 4 (the
restraint precedent), with A-38's *"the petitioner (or a seat he names)"*: the person half is this kind, the seat half
is B27.11's key.

**Falsifier (4).** A map naming `damages` at `Failure` loads (`check_disposes_bands` must refuse it); `disposes_to`
gains a value, or `_eff_determine` reads it on the damages site; a band-mapped row with `damages` at Success only docks
an item naming no petition. **Control:** the same map with `oblige` at every band and `disposes_to: petition` opens its
`oblige` on the petition's seat exactly as B27.11's test does.

## The gate this design states for its build

A hand-built world (no seeded row moves): a petition filed by P whose `terms` names party Q, docketed by `open_case`
under a planted row `disposes: damages`, `award: 2`, Q's person-rung holding 3 of `default_store_kind`; a determination
at Success. **Reads:** Q's store falls by 2 and P's rises by 2; the Event's changes name both rungs with field
`stores`, earning `matter.determined`; no Tenure is opened; the docket item's matter is `None`. **Control:** the same
world under the row with `disposes: oblige` (no `award:`) moves no store and opens the `oblige` as today. Lane:
`engine/season/tests/test_verdict_ladder.py` (B27.02's band-map file) or a new
`engine/season/tests/test_damages.py` registered in `references/season_test_suites.yaml`; the build's author decides.
Hash: EQUAL (no seeded row names the kind). Glossary: a *damages* and an *award* row land with the build, not here.

## What this file does not decide

Whether a seeded forum ever disposes `damages`, and at what `award` (D-19, with the `stakes_ob` size). Whether an
unmet award should leave a debt behind it rather than a partial payment: that would need a person-to-person carrier,
which PRES §8 refuses; not proposed.

