# Premise check: governance, offices, settlements — findings and how to resolve them inside workplan v15 (part 2 of 2)
## Status: PROPOSED. Reference only (CLAUDE.md §0.05). HELD BACK FROM RATIFICATION IN FULL: merging this PR ratifies nothing in it (the exception ED-1094 requires to be loud). It schedules no work; workplans/valoria_workplan_v15.md remains the one active plan. The session that folds it into v15 deletes this file with a FORK: row.
## Lane: IN (cross-cutting; touches FA, SE, SC, MB, GO positions)
## Measured at: 81e3897; engine/ and modules/ byte-identical at 1aa0d8a

Continues `2026-12-14-premise-governance-offices-settlements.md`, which holds the conflict
statement, the reading notes (including the map from the body's "Part N" to section numbers),
and sections 1 to 4. This part holds sections 5 to 9. The folding session deletes both files in
one commit.

---

## 5. Resolution plan, in dependency order

Handles in *italics* are provisional: the folding session assigns the final `S-R0n.nn`.
"Hash" uses v15's classes. No item re-records a pin (v15 §1.3 (c)).

### A1 — extend `B28.03` (track R04.c2): the two answers leave different worlds

- **Owner.** `loop/effects_governance.py::_eff_comply`, `::_eff_evade_defy` (B28.03 writes
  them); `loop/witness.py` (the deposit to the issuer).
- **Change.** None beyond B28.03. Add to its tests and its gate: (1) HAND, same seed, one
  writ: after `comply` the addressee holds an `oblige` edge to the issuing seat carrying the
  writ's id; after `evade / defy` he holds none and the stance row B28.03 names is written;
  the two worlds differ in Tenures or stance, not only in the log. (2) HAND, issuer in another
  place: the issuer's own ledger holds the answer once it is due.
- **Controls.** P as above. N: an addressee the seat does not command gets no answer to give
  (`issue.refused`, already H1). C: no writ, neither edge. M: not a mirror case (nobody stands
  opposite the complier; `form: task`).
- **Realm line** (gate rule: `comply` starts writing): `aperture 2 --seeds 0 1 2`, live
  `oblige` edges carrying the obeyed-writ key above 0 in 2 of 3; control: parent sha, 0.
  Switch: the two verb rows' `writes:` in the same commit. B28.03's `violated_step` may not
  ship at control (v15 §1.2 pt 1): drafted, `[ASSUMPTION; Jordan to correct]`.
- **Rejected.** A flat regard or standing penalty on defiance: suspicion and the recall
  already carry it.
- **Must not disturb.** H5 (a `dispatch` order still moves the man on `comply`, not on defy);
  H6 (lapse). **Hash.** MOVER (behaviour), declared by B28.03.
- **Risk.** B28.03 has a STOPS IF on J-10 (do brute verbs roll: B45.04, v15:411). If the row
  does not roll, the write still lands at one band; the falsifier is unchanged.

### B1 — extend `S-R04.c2.02` (R04.c2): its reading covers the two cases F-04b and F-05 add

- **Owner.** `decision/options.py::opening_set` (after S-R08), `rosters.yaml:
  occasion_answers` (D-38's row), `state/gate.py::may_revoke`.
- **Change.** In the reading it already owes: (a) why the Duke at a recall question is
  offered no `revoke` (the roster comment at `rosters.yaml:5209-5212` says `recalls` has no
  row; the F-04 hypothesis about `referent_named` is unverified); (b) why `revoke` forms on a
  vacant seat. Then its "one edit at the owner", which D-38's row with `narrows:` would be if
  the reading confirms it.
- **Falsifier.** Already v15's: `revoke` executed via a seat; `play 0 8 --world realm`
  closed. Add one HAND clause: on the spine `recall` scenario no `revoke` candidate names a
  vacant seat, and one names the defier's seat (control: parent, 0 and 12).
- **Must not disturb.** H1 (every refusal keyed, hash unchanged on refusal); H2.
- **Hash.** MOVER (behaviour), already declared for the position.

### B2 — one number added to `B37.17`'s readings (R04.c2d): who fills a vacancy

After deaths fire: of seats vacated and filled at 4 seasons × seeds 0 to 2, how many were
filled by the actor on himself, and how many holds lasted under two seasons. A reading. If
every fill is self-conferral, the conferee column's revert (`verb_table.yaml:314`) goes on
the PR's correction list. Nothing built. Hash: EQUAL.

### C1 — extend `B11F1.09` and R04.c6's realm line: relief is read by what it does

- **Owner.** `engine/season/tests/` file B11F1.09 names; the c6 card's falsifier (v15:385).
- **Change.** (1) HAND: a world with one short town and one stocked town on ANOTHER ladder
  under a seat whose purview reaches both. Governed arm: the holder's `transfer` executes and
  the short cohort's body after the season is above the vacated arm's, same seed, in most of
  the seeds run. Vacated arm: the seat closed, the man alive. N arm: a holder whose seat does
  not reach the stocked town is refused by clause. Assert the pair was compared
  (`assert checked >= N`). (2) FIRES: add to c6's line "in each seed where `transfer.made`
  is above 0, one receiving cohort's body at season 4 is above the same seed's control arm";
  the control arm is the one the card already names (`occasion_steps` 0).
- **Rejected.** A new instrument file: `arms.py` (B51.13) or `storybar`'s `--remove` reading
  (as S-R04.c1.01 composes) already gives two arms on one seed.
- **Must not disturb.** H4, H7 (conservation; no people from nothing).
- **Hash.** EQUAL (tests and a reading). **Risk.** If the FIRES clause reads no difference in
  3 of 3, that is F-19 standing on the realm: report it in c6's close, where J1's ruling
  (option B, *S-R04.c6.05*) is the answer; do not build anything else.

### C2 — *S-R04.c6.03*: `scarce.governed` stops hiding its walk

- **Owner.** `engine/season/harness/scarce.py::governed` (lines 149-153).
- **Change.** The builder takes the fixtures it is handed; the tests that need the old walk
  sweep `larder_walk` to `first` at their own call and say why. No game file changes.
- **Falsifier.** The IN-22 chain tests still pass at their swept arm; one test reads the
  shipped arm and asserts what the comment at `:149-151` says (no shortfall is carried), so
  the dead chain is visible, not hidden. Control: the swept arm carries it.
- **Hash.** EQUAL. **Risk.** Several test files call `governed`; find them first
  (`grep -rl "scarce" engine/season/tests`). J1 is ruled for a bounded walk (option B): when
  *S-R04.c6.05* flips, re-read whether the sweep to `first` is still needed and delete it if not.

### J1B — *S-R04.c6.05* (R04.c6, WAITING behind B11F1.09): the larder walk stops at the nearest seated rung

Jordan's ruling on J1 (option B). **Not a one-line flip: the mode does not exist yet.**
- **Owner.** `queries/world_q.py::larder_input` (line 2120: it builds each cohort's ladder, the
  home first, cut at the first id that is not a rung) and `data/fixtures.py: larder_walk` (the
  new value; `through` stays the shipped default until the flip). The cut reuses
  `queries/world_q.py::treasury_above` (line 3635), already "the one owner of *whose treasury
  relieves this place*": the nearest rung strictly above the home at which an Office sits. The
  ladder is cut AT that rung, which stays drawable; what lies above it is not eaten. `[ASSUMPTION;
  the cut sits in `larder_input` so that `modules/settlements/larder.py::larder_draw` stays a pure
  rule over the ladder it is handed and keeps raising on an unknown walk; the implementer confirms
  by reading, and moves it into the module only if the input cannot carry it.]`
- **A town with no seated rung on its ladder** (`treasury_above` is None; Schoenland's is the
  documented case): the ladder is left whole, since stock above with no keeper is nobody's to send
  down. `[ASSUMPTION; Jordan to correct; revert: cut to the home alone.]` Listed for overrule.
- **Trigger (§1.2 pt 5, reachable).** The first S-R04 close reading in which B11F1.09's relief
  `transfer` executes above 0 in 2 of 3 seeds, or a reading in which a cohort starves while its
  lord holds stock and is never offered the act (option B's own condition). If neither happens,
  the item is deleted at S-R04's close and J1 stays recorded as ruled with the reading.
- **Gate rule (§1.2 pt 1): it makes a mechanism START**, so it carries its realm line and its
  switch in one position: the new value, and the flip of the shipped `larder_walk` to it.
  Realm line: `PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`, a
  shortfall claim carried to a seat above 0 in 2 of 3 seeds; control: the parent sha, which reads
  the old value. (Today `scarce.py:149-151` says the shipped walk leaves no shortfall to carry.)
- **Falsifier (HAND).** One chain: cohort, home rung, a seated rung above it, a stocked rung
  above that. New value: the cohort draws no further than the seated rung (the stocked rung's
  units are untouched after the season); control `through`: it draws them. Then the seated
  holder's `transfer` down to the cohort executes and the cohort's body rises above the arm with
  no transfer. A levy by the seat on a stock above the cut is not redrawn by the cohort. Store
  totals are conserved across arms (H4, H7); a seatless ladder is left whole (the ruled edge).
- **Must not disturb.** H4, H7; the standing order that matter moves only by `transfer`
  (`ED-SE-0053`) and delivers nothing across a `contain` edge; the module's raise on an unknown
  walk.
- **Hash.** MOVER (behaviour), declared in the PR body; the closer re-records (P14). `[GAP: a
  balance claim, that towns under thinly stocked seats now starve more, needs a campaign-level
  instrument, which has no live successor (CLAUDE.md §7); the realm line reads sense and
  reachability only.]`
- **Revert** (once the value exists): set `larder_walk` back to `through`, one line.

### D1 — refusals keyed at their owners (two small items)

- *S-R04.c2.04* (R04.c2), `loop/predicates.py::_req_confer`: a conferral on a man barred from
  the seat is refused by a named clause before the draw, asking the gate's own ban predicate
  early, as the function already does for `may_fill` and `may_revoke`. Falsifier: HAND, revoke
  then re-confer → the refusal's `observed` names the ban (parent: `()`); control: an unbanned
  man is seated. Hash: EQUAL in computed play unless a banned re-confer forms; declare a
  READING.
- *S-R04.c6.04* (R04.c6), `loop/effects_founding.py::_eff_found` and
  `loop/effects_migration.py::_eff_migrate`: the unpriced-plan reason rides the Event, not only
  the trace; a migrate to a rung that does not exist emits the verb's own refusal; a migrate
  to a rung that is not a place people live in is refused as B22.06 refuses it for `move`.
  Falsifier: three HAND N-controls, each asserting kind and clause; P: a lawful migrate still
  conserves persons (H7). Hash: EQUAL unless such an act forms; READING.
- **Rejected.** A register-wide sweep for unkeyed refusals (a guard over process).

### D2 — optional, one line (R04.c2): a levy's amount is checked before the draw

`loop/effects_governance.py::_eff_requisition` declines a non-whole amount after the band is
drawn. Ask `whole_amount` in the row's precondition instead. Unreachable from a computed act,
so take it only while editing that function for another reason; otherwise drop it and leave
F-10b unowned. Must keep H4.

### E1 — *S-R04.c2.05* (R04.c2, waiting behind `S-R04.c3.01`): an elected seat is not filled by decree

- **Owner.** `state/gate.py::may_fill` and `loop/predicates.py::_req_confer` (the `basis`
  clause), on the `nominated` precedent.
- **Change.** A `confer` on a seat whose basis is `elected` is refused by clause where an
  electing arrangement names the seat. **Trigger:** the first S-R04 close reading in which an
  election `determine` executes above 0 in 2 of 3. If it never does, this item is deleted at
  S-R04's close and H-292 stays open, with the reading.
- **Realm line.** `matter.determined` on an election above 0 and the seat filled (control:
  parent); `confer` on an elected seat refused by clause (control: parent, seated).
- **Rejected.** Flipping it now: eight realm seats would have no fill route that fires.
- **Must not disturb.** H2 (single holder). **Hash.** MOVER (behaviour). Listed for overrule.

### F1 — extend `B22.31` (R04.c4): what stood in a razed town goes to its parent

- **Owner.** `loop/effects_founding.py::_eff_raze`.
- **Change.** H-228's own named revert: in the same write, each resident's `contain` re-opens
  at the parent rung, the child rungs are razed with their parent, and the town's stock moves
  to the parent with a `stores.changed` receipt (or is receipted as lost: one or the other,
  never silent). Try the gate once. **Stop** if the gate refuses for want of a basis that only
  a Layer-1 edit would give: report, and the item joins v15 §7's L1 list.
- **Falsifier.** HAND: after occupation then raze, no person has a null place, no rung has a
  null parent, the world's stock total moves only by a receipted amount; the displaced cohort
  eats or starves at the parent like any other. Control: parent sha (homeless, body 1000 for
  four seasons; 64 units gone). No realm line of its own: B22.31's line (raze executes)
  gates it; where raze fires, the same three reads are quoted.
- **Must not disturb.** H7 (`seize` conserves persons and stock). **Hash.** MOVER only where a
  raze executes (0 today).

### G1 — a reading added to `B43.04` (R04.c2): what the governance draws compose

For `issue`, `confer` on a vacant seat, `revoke`, `requisition`: print the composed obstacle
record per rung on the spine (is `rank_gap` there, with which sign) and the band shares for
the realm's authored holders at seeds 0 to 2. Report; change nothing. Use
`resolution-diagnostic` for the method. Its output goes on the PR's `[ASSUMPTION; Jordan to
correct]` list (difficulty and `rank_step` are his). Hash: EQUAL.

### W1 — extend `B41.07` (R04.c1): the display words

`dispensation` shows as a decree; `dispensation.ignored` as a decree that carried no force;
`oblige` as taking up a duty; and, from `premise_settlements.md`, `work` and the `starving`
band. Owner: `references/names_index.yaml` through `tools/export_names.py`. Kinds and verb
ids do not change, so `rule_failures` (`rosters.yaml:5192`) and every test stay as they are.
Words drafted `[ASSUMPTION; Jordan to correct]`. Hash: EQUAL `[ASSUMPTION: display names are
outside the world hash; B41.07's own text says where they live]`.

### R1 — register rows (T0.03, or the R04.c2 closer if T0 has merged)

As the stale-row table in section 2. No row is deleted while a `[JUSTIFIED: … H-nn]` tag cites
it (D10).

### Order and what runs in parallel

T0 → S-R08's slate repair (carries B43.11) → then independently: **R04.c2** (A1, B1, D1a, D2,
G1; E1 waits), **R04.c2d** (B2), **R04.c6** (C1, C2, D1b), **R04.c4** (F1, after R09.mb),
**R04.c1** (W1). J1 is ruled (option B), so nothing waits on Jordan; *S-R04.c6.05* waits behind
B11F1.09 on its own trigger. Critical path for the report's main finding: R04.c6's `transfer`
executing (B11F1.09) → C1's FIRES clause → *S-R04.c6.05*'s trigger read → the walk's flip.

---

## 6. Rulings: the five-step ladder applied

| # | question | answered at | answer and reasoning |
|---|---|---|---|
| Q1 | Should a town's fortunes depend on who holds its seat? | steps 3, 4 | **Yes, through his acts and never through a modifier.** Taken decisions: need occasions relief (B11F1.08), a levy on a known larder (B51.17), the starving town asks about its governor (B21s.03, v14 D-33), regard carries the people's view (D-8). Intent: the redesign's P1 and §1.4-1.5. What survives is narrower: how far up a town eats (J1). |
| Q2 | Should a failed order still be answerable? | steps 3, 4 | **Yes.** A writ exists at every band and carries its `force` (B21.56, A-81); B28.03 makes a weak writ easy to evade. The word is fixed in W1. |
| Q3 | Should a holder who moves away keep the seat? | steps 1, 4 | **Yes.** H-309 was settled by the ladder (triage_3:33); the cast has one man in several seats in several places; B37.16 authors where holders live. |
| Q4 | Should `elected` differ from `appointed` in play? | steps 3, 4 | **Yes.** `ED-IN-0256` (2) names three ways a seat is filled; the header maps `determine` to `elected`; `nominated` and `inheritance` already refuse a plain `confer`. Taken as E1, dated on an election firing. Listed for overrule. |
| Q5 | Should a ban reach seats the man already holds? | step 4 | **No.** Authority to strip is asked seat by seat ("rung above of same faction"); the ban is the disposal of one appointed seat's revocation (`state/gate.py:695`). His other seats are another `revoke` by whoever sits above each. H-294 closes with this. |
| Q6 | Seated and unseated reach differ: which is right? | step 1 | **Both, as ruled** (A-22). H-261 stays held as L1-R10. |
| Q7 | Should rank move the roll? | steps 1, 4 | **It is meant to**: `rank_step` ships; standing down the seat is B32.07 and B98.60. Equal sides not being even is Jordan's rule (H-288). G1 reads it; nothing to decide. |
| Q8 | May a superior seat himself in a vacancy? | steps 3, 4 | **Yes, inside one chain** (IN-53 D2, with its revert; A-105 refuses it across chains). B2 reads how often. |
| Q9 | What becomes of people and stock in a razed town? | step 5 | **They go to the parent**, the revert H-228 names. If Layer 1 must change, it stops and joins v15 §7. |
| Q10 | Precedence between decrees | step 1 | Already held: v15 §7 item 8. |
| Q11 | Must an appointee belong to the body? | step 3 | No: H-353, settled (triage_3:80). |
| Q12 | Should capacity follow dwelling condition? | step 3 | The formula is ruled (`ED-SE-0051`). No change. |

**For Jordan: none open.** The one survivor, J1, is ruled (below).

**J1 — RULED: option B (Jordan, 2026-12-15, *"Set J1 to option B in the PR"*).** How far up does
a town eat? This is `ED-SE-0065` call (2). Today a cohort draws from every rung above its home,
so a ruler's levy takes nothing a town will miss, a ruler's relief gives nothing the town would
not have drawn anyway, and a starving town under a full treasury cannot happen. Governing a town
changes its hunger only when grain crosses to another ladder. *Option A (shipped, not chosen):*
keep the full walk; hunger is a realm-wide pool and the seat matters to it only through what
drains the treasury. **Option B (CHOSEN):** the walk stops at the nearest seated rung above the
home, the rule the granary seed already uses (`world_q.treasury_above`), so stock above that is a
holder's to send down by `transfer` and a levy bites. Sense and bound only; no number. Its flip
waits: only after R04.c6 shows relief firing, or towns starve under lords who are never offered
the act (*S-R04.c6.05*, §5). The mode must be built first (§5 and WO-11); the earlier "one-line
revert" was true only once it exists. Revert once built: `larder_walk: through`.

**Listed for overrule, not questions:** E1 (Q4); F1's re-homing (Q9); W1's drafted words;
G1's readings of the draw rates.

---

## 7. For the folding session

### (a) Placing a finding, and ids

1. Find the owner function first. If a v15 position's `owner` column already names it, the
   finding becomes a **condition on that position** ("extend X by Y") and gets no handle.
2. A new handle only when no position owns the function, or the work is a different kind (a
   waiting item, a fixture). Form `S-R0n.<track>.<nn>`, next free on that card (today:
   `S-R04.c2.04`, `.05`; `S-R04.c6.03`, `.04`; confirm against the card at fold time, other
   premise PRs will want the same numbers). A handle keeps its meaning once given (P4).
3. **This PR allocates no id.** No `H-` row and no `ED-` number is written by it. Hole ids:
   the register's highest row at `1aa0d8a` is H-951; T0's B52.02 renumbers four rows to
   H-952..955 and gives every track a block from H-1101; `next_free` after it is H-1541
   (v15:271-288). A finding that needs a row takes it from the block of the track that hosts
   it; a track that runs out asks the coordinator (v15 §1.4.5). ED ids likewise come from the
   host track's block, never from `next_free` by a folding session working beside live tracks
   (CLAUDE.md §4: renumbering does not escape a collision).
4. A finding answered by the ladder closes its register row with the reasoning in `cite:`;
   it gets no position.

### (b) Collisions between this plan's items and v15's tracks

| file · function or key | this plan | v15 owner or sharer | rule |
|---|---|---|---|
| `loop/effects_governance.py::_eff_comply`, `::_eff_evade_defy` | A1 | B28.03 (R04.c2); `::_eff_succeed` is R07.ch's, `::pardon` R04.c3's | same position, no clash |
| `rosters.yaml: occasion_answers.writ` | — | S-R08 only (B43.11) | A1 must not touch the row |
| `rosters.yaml: occasion_answers` new `recall` row | B1 | appended by R04.c2 (D-38) | append at the block's end |
| `decision/options.py::opening_set` | B1 | S-R08 owns; R04.c2 after S-R08 | serialised already |
| `loop/predicates.py::_req_confer` | D1a, E1 | R04.c2 and R04.c1 both list the file | function-level; name `_req_confer` in c2's first commit |
| `state/gate.py::may_fill` | E1 | R04.c2 before R04.c4w; R04.c3 after c2 | E1 lands with c2 or after c3's election reading, never during c4w's edit |
| `loop/effects_founding.py::_eff_raze` | F1 | R04.c4 (B22.30, .31); R04.c6 has `_eff_found`, `_eff_build` | distinct functions; F1 belongs to c4, D1b to c6 |
| `loop/effects_migration.py::_eff_migrate` | D1b | R04.c6 (S-R04.c6.01, B22.06 to .09) | same track; fold D1b into S-R04.c6.01's one edit if the reading lands there |
| `harness/scarce.py::governed` | C2 | no track lists it; 18 test files import `scarce` | C2 names its test files in its first commit |
| `data/fixtures.py: larder_walk`; `queries/world_q.py::larder_input` | J1B (*S-R04.c6.05*) | R04.c6's fixtures fields | a new value only; the flip waits on the trigger; no other track edits the key |
| `references/names_index.yaml` | W1 | R04.c1 (B41.07) | same position |
| `hole_register.yaml` rows | R1 | T0 trims first; append-only after | R1 rides T0.03 or a closer, never a third session |

### (c) The dedupe key

`(owner file::function, the observable that is wrong)`. Two premise PRs that name the same pair
are one position, whatever they called it; the folding session keeps the falsifier that
observes more and quotes both sources. Same function with a different observable is two
conditions on one position. Same observable in different functions means the fact has two
owners: one position, to make it one owner (CLAUDE.md §8).

### (d) Where other premise PRs will likely overlap

Rows tagged "premise-check" in the register already cover: the decree (H-259 to H-262), seats
(H-289 to H-292), removal (H-294), orders (H-298), the larder (H-303 to H-307), standing
(H-309), proceedings (H-287, H-288), decision making (H-346), factions (H-353). Expect
collisions on: `comply` / `evade / defy` (a decision-making or social-contest premise will find
the twin answer and the free refusal: A1, B43.11); `opening_set` forming what the fold refuses
(any premise: S-R08, B1); the social roll's inputs (a proceedings premise: G1, B28.34); the
larder walk and relief (a world or economy premise: C1, J1B); `tend` and hunger (a combat or
bodies premise: B37p.04); display words (every premise: W1 should be ONE table edit for all of
them).

### (e) Fold checklist

1. Re-read `main`: which tracks have merged since `1aa0d8a`? A position already closed is
   deleted from v15 (§1.2 pt 6), so a condition on it becomes a new handle on a live track or
   is dropped with its reason.
2. For each item: dedupe by (c); place by (a); check (b); state its hash class.
3. Every item that makes a mechanism start carries its realm line and its switch (§1.2 pt 1).
   A1 and E1 do; the rest are conditions, readings or EQUAL edits.
4. A waiting item names the position it waits behind and a trigger that can be reached
   (§1.2 pt 5): E1 → S-R04.c3.01, an election `determine` above 0 in 2 of 3. No trigger, no
   item.
5. A Jordan item goes to v15 §7 with its recommendation and its revert, and leaves no position
   blocked on it. **J1 is already answered** (option B, Jordan, 2026-12-15): the folding session
   records that answer on `ED-SE-0065` call (2) as a new ledger row, id from the host track's block
   (§7 (a)), quoting *"Set J1 to option B in the PR"*, BEFORE it deletes these files, so the ruling
   is not lost with them; and it places *S-R04.c6.05* as a waiting item (item 4).
6. Update v15's write-set table (§1.4.11) and the conflict table (§1.4.9) for any file a new
   handle adds (`harness/scarce.py` for R04.c6).
7. Delete this PR's proposal files (both parts) in the fold commit, with one exact-file
   `FORK:` row per file in `references/restructure_ledger.md` (CLAUDE.md §1). v15 stays the one
   plan (§2).
8. One round: the fold is not re-audited (CLAUDE.md §0).

---

## 8. Work orders (run later, on tracks, after the fold)

Common to every order. Read first: `CLAUDE.md` §0, §0.1, §0.4; v15 §1.2 to §1.4; your track's
card. Work in your track's worktree. Name the functions and keys you will edit in your first
commit's body (v15 §1.4.9). Tests observe game state, sit in one suite of
`references/season_test_suites.yaml` (add the file's line), and assert that they asserted.
Mid-work run only the test file you touched. A hash that moves is READ and quoted before and
after at seed 0 in the PR body; never re-record a pin or edit `_realm_goldens.py`,
`results.json` or a `holds:` line. Authored values ship drafted, marked `[ASSUMPTION; Jordan
to correct]` and listed in the PR body. One repair round on a realm line that reads 0, then
revert and report (v15 §1.2 pt 4). Do not edit Layer 1, the quarantined design-document tree,
v15's other tracks' functions, or a number Jordan tunes. Receipt: `handle · files and functions
edited · test file and result · falsifier and control, with what each read · seed-0 hash
before/after · what was not done and why`.

[WRITER'S NOTE: the source text names the quarantined design-document tree by its directory
path here; this document never writes a path with that leading component, so the phrase above
stands in for it.]

**WO-01 (A1; track R04.c2; with B28.03).**
Goal: obeying and defying one decree leave different worlds, and a distant issuer learns
which. Read: `git show 81e389745:workplans/valoria_master_workplan_v12_part35.md` lines
171-213 (B28.03); `loop/effects_migration.py::_eff_comply`; `queries/person_q.py::suspicions`;
`queries/world_q.py::recalls`; `tests/test_fa_decree_binds.py`. Write set: B28.03's own, plus
its test file. Steps: (1) build B28.03 as written; (2) add
`test_comply_and_defy_leave_different_worlds`: one spine world per seed, one writ, two arms;
assert the complier holds an `oblige` edge to the issuing seat that cites the writ, the defier
holds none and his stance toward the issuer moved the way B28.03 says; assert the two worlds'
Tenure or stance sets differ; `assert checked >= ` the number of seeds; (3) add
`test_a_distant_issuer_learns_the_answer`: issuer in another place, his ledger holds the
answer claim after its due tick; control: before the due tick it does not. Run:
`python -m pytest engine/season/tests/<B28.03's file> -q`. Falsifier and control: parent sha
reads identical worlds and an empty issuer ledger; after, they differ. Realm line:
`PYTHONHASHSEED=0 python -m engine.season.harness.aperture 2 --seeds 0 1 2`, obeyed-writ
`oblige` edges above 0 in 2 of 3; control parent 0. Hash: MOVER (behaviour). Do not touch
`occasion_answers.writ` (S-R08's) or `_eff_dispatch`. Stop if B45.04 rules the row does not
roll: keep the write at one band and say so.

**WO-02 (B1; R04.c2; with S-R04.c2.02).**
Goal: the reading explains both refused shapes; the one edit removes them. Read:
`rosters.yaml` lines 5199-5222; `queries/world_q.py::recalls`; `state/gate.py::may_revoke`,
`::may_dismiss`; `decision/options.py::opening_set` (on S-R08's merged tree);
`harness/governance_spine.py::loop_closed`. Steps: (1) reading, written into the commit body:
for the spine `recall` scenario at seeds 0 to 3 list the Duke's candidates at the recall
question and the clause refusing each `revoke`; same for one vacant seat; (2) at most one edit
at the owner the reading names (expected: D-38's `recall` row with `narrows: true`, appended);
(3) test in `tests/test_fa_dismissal.py`: no `revoke` candidate names a seat with no holder; at
a recall question one names the defier's seat; assert both counts were taken. Run that file.
Falsifier: `python -m engine.season.harness.governance_spine play 0 8 --world realm` at seeds
0 to 2, `responded` above 0 and `closed` true in 2 of 3; control: parent, `responded` 0. Hash:
MOVER. Do not weaken `may_revoke`; do not let formation read the World beyond what the roster
comment allows (D-6); if the reading shows the cause is elsewhere, stop and report it.

**WO-03 (B2 and G1; readings; R04.c2d and R04.c2).**
Goal: two numbers for the close bodies; no code. Steps: (1) after deaths fire, at 4 seasons ×
seeds 0 to 2: seats vacated, filled, filled by the actor on himself, holds shorter than two
seasons; (2) for `issue`, `confer` on a vacant seat, `revoke`, `requisition`: the composed
obstacle operands per rung on the spine (is `rank_gap` present, which way does it push), and
the band shares for the realm's seated persons, method per
`.claude/skills/resolution-diagnostic/SKILL.md`. Scripts stay out of the tree. Report in the
PR body under "for Jordan's correction". Hash: EQUAL. Change no value.

**WO-04 (C1; R04.c6; with B11F1.09).**
Goal: relief is judged by what happens to the town. Read: `modules/settlements/larder.py`
docstring; `harness/scarce.py`; `tests/test_in22_shortfall_reach.py`, `test_larder_reach.py`;
B11F1.09's text at `81e389745:workplans/valoria_master_workplan_v12_part29_cont.md:331`.
Write set: one test file in suite `se`; no game file. Steps: (1) hand-build two towns on
different ladders under one seat whose purview reaches both, one short, one stocked, shipped
fixtures; (2) arms on one seed: seat held and acting; seat closed with the man alive; a holder
whose seat does not reach the stocked town; (3) assert: held arm has `transfer.made` and the
short cohort's body after the season is above the closed arm's in most seeds run; the third
arm is refused with a named clause; store totals equal across arms (H4, H7);
`assert checked >= N`. Rebuild the world per arm (a deep copy breaks the log). Run that file.
FIRES clause for the track's realm line: where `transfer.made` is above 0, one receiving
cohort's body at season 4 is above the control arm's (`occasion_steps` 0). Hash: EQUAL. If
the held and closed arms read the same, do not build anything: report it in the close, where
J1's ruling (option B, WO-11) is the answer.

**WO-05 (C2; R04.c6).**
Goal: `scarce.governed` builds on the fixtures it is given. Read `harness/scarce.py` 125-175
and every test importing it (`grep -rl "scarce" engine/season/tests`). Steps: remove the two
sweeps at lines 151 and 153; in each test that then fails, sweep the arm it was measured at
in the test, with a one-line reason; add one test that reads the shipped arm and asserts no
shortfall claim is carried (control: the swept arm carries one). Run the files you edited,
once each. Hash: EQUAL for the realm. Do not change `scarce.build`. If more than six test
files need the sweep, stop and report: a fixture argument may be the smaller edit.

**WO-06 (D1a, D2; R04.c2).**
Goal: a barred man's conferral is refused by name. Read `loop/predicates.py::_req_confer`
and `::_req_succeed` (its `banned` clause, lines 221-238); `tests/test_fa_dismissal.py`.
Steps: add `banned` to `_req_confer`'s declared clauses and ask the same read `_req_succeed`
asks, before `may_fill`; key the refusal in the `confer` row's `emits_on_refusal`. Test:
revoke an appointed holder, confer him back → `observed` names the clause; control: an
unbarred man is seated; a barred man's OTHER seat still acts (Q5: unchanged). Optional D2,
only in the same sitting: `requisition`'s precondition asks `whole_amount`; test amounts 0,
negative, fractional refused with no draw taken; H4's conservation test still passes. Run the
one file. Hash: READ at seed 0; expected equal.

**WO-07 (D1b; R04.c6; fold into S-R04.c6.01 where its reading lands in the same function).**
Goal: three refusals say why. Read `loop/effects_founding.py::_eff_found`, `::_cost`;
`loop/effects_migration.py::_eff_migrate`; `tests/test_works_founding.py`,
`test_migrate_capacity.py`. Steps: an unpriced plan's refusal carries its reason on the Event;
a migrate to an id that is no rung emits the verb's own refusal; a migrate to a rung people
cannot live in is refused as `move` is under B22.06. Tests: three N-controls asserting kind
and clause; one P-control, persons conserved. Hash: READ; expected equal.

**WO-08 (F1; R04.c4; with B22.31).**
Goal: nothing is left nowhere after a raze. Read `loop/effects_founding.py::_eff_raze` and
its docstring; hole row H-228 (`default`, the named revert); `tests/test_in12_raze.py`;
`architecture/meta/04_CODE_ARCHITECTURE.md` §B.8 (read only). Steps: in `_eff_raze`'s one
write, re-open each resident's `contain` at the parent, raze the child rungs, move the stock
to the parent with its receipt. Test: after occupation then raze, no person without a place,
no rung without a parent, stock total changed only by receipted amounts; the displaced cohort
is fed or starves at the parent over two seasons; control on the parent sha reads the three
defects. **Stop** if the write gate refuses for want of a basis: do not add a basis, do not
edit `04`; report the gate's message. Hash: MOVER only where a raze executes.

**WO-09 (W1; R04.c1; with B41.07).**
Goal: the words a player reads say what the thing is. Read `references/names_index.yaml`,
`tools/export_names.py`, B41.07's text. Steps: display rows for `dispensation`,
`dispensation.issued`, `dispensation.ignored`, `oblige`, `work`, the `starving` band; run
`python tools/export_names.py` and its `--check`. Change no kind, verb id or roster key.
Words drafted and listed for Jordan. Hash: READ; expected equal.

**WO-10 (E1; R04.c2; WAITING).** Do not start until an S-R04 reading shows an election
`determine` executing above 0 in 2 of 3. Then: refuse `confer` on an `elected` seat an
electing arrangement names, by the `basis` clause, on the `nominated` precedent
(`loop/predicates.py:176-180`); test both arms; realm line as section 5, E1. If the trigger is
not met at S-R04's close, delete the item and leave H-292 open with the reading.

**WO-11 (J1B; R04.c6; WAITING).** Do not start until the trigger of *S-R04.c6.05* is met: a
reading in which B11F1.09's relief `transfer` executes above 0 in 2 of 3 seeds, or one in which a
cohort starves while its lord holds stock and is never offered the act. Goal: the larder walk
stops at the nearest seated rung (Jordan's ruling, option B). Read: `modules/settlements/larder.py`
(the module docstring and `larder_draw`'s walk check); `queries/world_q.py::larder_input` (line
2120) and `::treasury_above` (line 3635); `data/fixtures.py` line 823-825 (`larder_walk`, its
`[ASSUMPTION]` and `[JUSTIFIED]` tags); `engine/season/queries/inputs.py::LarderInput`;
`harness/scarce.py` lines 149-153; `tests/test_larder_reach.py`, `test_in22_shortfall_reach.py`.
Write set: `queries/world_q.py::larder_input`, `data/fixtures.py: larder_walk` (the new value and,
in the same commit, the flip of the shipped default: gate rule), one test file in suite `se`.
Steps: (1) add the third walk value to `Fixtures.larder_walk`'s accepted set (find where the set
is checked; `larder_draw` still raises on anything but its two); (2) in `larder_input`, for the new
value cut each cohort ladder at the rung `treasury_above` names for its home, that rung kept, and
hand the module `walk="through"` over the shorter ladder; where `treasury_above` is None leave the
ladder whole; (3) test, rebuilding the world per arm: one chain (cohort, home, seated rung, stocked
rung above): under the new value the stocked rung is untouched and the cohort goes short; under
`through` it is drawn; the seated holder's `transfer` then feeds the cohort and its body ends
above the no-transfer arm's; a seatless chain draws as `through` does; total stock is conserved;
`assert checked >= N`; (4) flip the shipped value; run `PYTHONHASHSEED=0 python -m
engine.season.harness.aperture 2 --seeds 0 1 2` before and after on the merged tree, quoting the
sha: shortfall claims carried above 0 in 2 of 3 seeds, control (parent) reads the old value;
(5) re-read whether `scarce.governed`'s sweep (WO-05) is still needed and delete it if not. Run
only the test files you edited, once each. Hash: MOVER (behaviour); read and quote seed 0 before
and after; never re-record a pin. Stop after one repair round if the realm line reads 0, revert
the flip (keep the mode) and report. Do not choose a number, do not edit `larder.py`'s rule, do
not add a delivery that skips `transfer`.

**No work order** for F-06, F-08, F-16, F-17, F-18, F-22 (answered or cut), or
the register rows (R1 rides T0.03 or a closer). J1 itself is ruled; its work is WO-11.

---

## 9. Residual uncertainty

- `[UNOPENED]` `decision/options.py` (so B1's cause is S-R04.c2.02's reading to make, not
  mine); `state/gate.py` bodies (so F1's gate basis and D1a's exact read are untested);
  whether `issue` composes `rank_gap`; T0.03's exact deletion list; B32.05's text.
- `[ASSUMPTION]` a levy by an ancestor seat costs the levied cohort nothing under the shipped
  walk: read from two docstrings and F-19's identical arms, not run as its own arm.
- `[ASSUMPTION]` display names lie outside the world hash.
- `[GAP]` H-304 (a starving cohort tends itself whole) was run by neither pass;
  `premise_settlements.md` link 8 reads `tend` refused for want of a ration, which suggests
  the row is stale. One probe on `scarce` settles it; B37p.04 owns the verb.
- `[GAP]` F-19's realm arm is n = 1 seed, 3 seasons. C1's FIRES clause is the first reading
  that could confirm or refute it on the realm.
- `[CONFIDENCE: high]` Part 1's statuses where a v15 line and a triage line are both quoted;
  `[CONFIDENCE: medium]` E1's sequencing and F1's feasibility; `[CONFIDENCE: low]` that W1
  costs no hash move.
- This plan was written in one round and is not re-audited.
