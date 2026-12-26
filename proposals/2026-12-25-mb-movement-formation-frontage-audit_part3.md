# Movement, formation and frontage in mass battles: the record and the evidence

## Status: PROPOSED (2026-12-25, lane MB; `ED-MB-0166`). Part 3 of 4. Reference only: it resolves nothing at runtime, and merging the pull request that carries it ratifies nothing in it.

The statements S1 to S11 are Jordan's, set out verbatim and numbered in part 1, section 0
(`proposals/2026-12-25-mb-movement-formation-frontage-audit.md`). Section A is the repository's own record, read from
the unshallowed history and the hidden trees at `origin/main` = `25ad388af`. Section B is the research.

Short paths: `L-mb` = `registers/editorial_ledger_mb.jsonl`; `L-arc` = `registers/editorial_ledger_mb_archive.jsonl`;
`L-main` = `registers/editorial_ledger.jsonl`; `S22` = `.audit/2026-07-22-mass-battle-stress-test/`. An id's effective
status is its last row. A quotation attributed to Jordan that lives only in a code comment, audit note or proposal is
that file's claim of a ruling, not a ledger ruling, and is marked where it occurs.

## A. The repository's own record

### A1. Jordan's rulings that bear on the eleven statements

Rulings on other matters (cell density, unit sizes, ration units and the like) are left out, as is the 2026-12-25
request itself, which is part 1, section 0. Quotations are as the record holds them, including its own ellipses.

| bears on | id and date (where) | his words | what it decided | state |
|---|---|---|---|---|
| S4, S9, S10; facing | `ED-MB-0018`, 2026-07-22/23 (`L-arc`, superseding row 2026-10-06) | "the facing octagon is a damage-received multiplier -- attacks from behind do like TWICE as much damage as from the front; cells are NOT able to turn around instantaneously upon contact -- there must be time spent to react, at least a couple ticks; PLUS if attacked from MULTIPLE SIDES the rotate-in/out support logic is divided AND compromised by shock+distraction, so it's extra bad, not just a divide-by-two" | Octagon is a damage-received multiplier; turn delay; multi-side penalty on support. Reaffirmed by `ED-MB-0067` C2 | resolved (built) |
| S2 | `ED-MB-0028`, 2026-07-23 (`L-arc`; `S22/rotation_model_v1.md`) | "as cells lose troops, unengaged troops from other cells fill them in to keep engaged cells at prescribed density; coverage shrinks as minimums aren't met — the internal-subunit version of rotating troops". The fuller form in `rotation_model_v1.md` adds "(2) subunits ... can rotate with other subunits where there is a blended relational cell exchange over ticks ... so that you can rotate out a subunit. not all troop losses are necessarily deaths — ... there needs to be some ability for a subunit to recover troop count" | Support from behind within a unit; relief between subunits; recovery of count | T1 built (`close_ranks`); T2 (blended cell exchange) and T3 (recovery) not built as that note describes |
| S2 | `ED-1017`, 2026-06-17 (`L-main`) | paraphrase in the record: "a fresh rear/reserve subunit relieves an exhausted engaged one" (a directive; not quoted) | Per-subunit stamina, so that depth and relief are justified | resolved |
| S1 | `ED-MB-0040`, 2026-07-24 (`L-arc`; `S22/cell_primitive_damage_v1.md:4-7`) | "the cell is the primitive", "each cell has its own octagon facing", "each cell has its own capacity to receive and issue damage", "flank/rear damage is supposed to be cellular", "damage is supposed to be done to cells", "we are supposed to have damage only being emitted by cells in direct contact" | Per-cell facing and damage | resolved (built, `MB_CELL_DAMAGE`) |
| Cannae; S8 | note under `ED-MB-0040`, 2026-07-24 (`S22/cell_primitive_damage_v1.md`, "Jordan's specification": an audit note; no ledger row holds the words) | "cannae battle will still require the ability for cannae centre units to be defensive, to move forward then bait enemy and withdraw so they get pulled in and ensure that the cavalry (which must be fast) has the time to make contact from behind for encircle before the centre units get close to routing, so pathing timing is huge." | Cannae is a matter of timing: give ground, and the horse arrives first | open as a premise (staged in `ED-MB-0165`; wings turning in does not beat wings standing) |
| S1 | `ED-MB-0042`, 2026-07-25 (`L-arc`; `S22/adversarial_deep_audit_v1.md:523`; `tests/valoria/test_cell_morale.py`) | "the cell needs to be the primitive for morale, discipline, quality, stamina, route, health, armour, facing, damage, troops count, etc"; test case "a cell should be able to have worse morale than another cell in same subunit" | Per-cell state | resolved for morale; other states not all moved |
| Cannae; envelopment | `ED-MB-0035`, 2026-07-24 (`L-arc`) | "maintain distance ... a radius since it's a field coordinate, which helps define wheeling"; "envelopment needs cavalry that moves quickly" | Cavalry orbital wheel | resolved |
| Cannae; envelopment | `ED-MB-0017`, 2026-07-22 (`L-arc`; `config.py:408`) | "cavalry has to be 2-3/tick or higher; infantry marched to keep formation, cavalry did not" | Speed of the envelopers | resolved |
| Cannae; envelopment | `ED-1096` (audit of 2026-07-02) (`L-main`; `.audit/2026-07-02-mass-battle-movement-pathing-audit/README.md:20,26,275`) | "the wings must go WIDER/further away from centre/their opponent to attack from side, and if they are to go from behind, they must literally go behind their opponent"; "the left wing goes wide then cuts back in to attack from side; right wing wheels from behind to attack from point between center and left wing" (a capability, not a script); path budget "use a formula based upon like 0.5×speed×maximum-ticks-in-battle ..." | Envelopment pathing and routes | resolved (routes built, `ED-MB-0069`) |
| S1, S3 | 2026-07-02 gate 3, deferred under `ED-MB-0001` (the same audit README, about lines 184 and 200) | "The unit's face their movement path, but their field of vision is turned towards their target. So this means that while they are very responsive to adjust ... their sides are still exposed." Sequencing: gates 1 and 3 "AFTER we confirm that envelopment/pincer/wheeling/etc with pathing/routing is confirmed to work" | Body facing as against attention | open: deferred by him, unbuilt |
| S3 | `ED-MB-0081`, 2026-11-01 (`L-mb`) | paraphrase in the record: "a cell under attack rotates to face its aggressor unless it is caught between two, then it faces the averaged position" | Cells turn to face | resolved (`turn_to_face_aggressors`); the rear-blind exception (FOV 105°) kept by agent assumption 2026-11-02, "Jordan to correct" |
| S1 (facing zones) | `ED-MB-0079`, 2026-11-01 (`L-mb`) | "troops have geometry. they cannot overlap."; "it has to be octagon due to the facing", then "or circle" and "you can do circle" | A body is a circle; the octagon stays as facing zones | resolved |
| S1, S9; envelopment | `ED-MB-0067` (C1, C2, C3), 2026-09-25 (`L-mb`, second row; `proposals/2026-09-25-squad-engagement-synthesis.md` Part C) | "c1 cell / c2 multiply damage, which in turn helps collapse morale and checks against discipline and stuff / c3 retain discipline, fold in pressure carefully into it / c4 fog only combined with a roll to identify it / c5 default / c6 ..." (C6: directives a to d confirmed) | Movement and facing are per cell; envelopment's payoff; Discipline stays; one span ladder | ruled; the C2/C3 coupling built (`ED-MB-0077`) |
| S2 | `ED-MB-0041` item (a) J-18, 2026-10-06 (`L-arc`) | "adopt plan recommendations then" | Support stack capped at the ranks the weapon reaches; "depth's value lives in the relief terms and the refill". The option itself was the plan's recommendation ([medium; Jordan to correct]) | resolved, built (2026-10-08) |
| S11 (shape) | `ED-909` with `ED-907`, `ED-908`, 2026-06-09 (`L-main`) | paraphrase in the record: "Jordan adjudication ... (resolving options a+b+c)"; no verbatim | Line, Arrowhead/Wedge, GappedLine and Column are subunit shapes; Envelopment and Refused Flank are army-level | closed |
| S11; Cannae | `ED-1088`, 2026-07-02 (`L-main`) | "correct, retire them. those are emergent outcomes." | Horseshoe and RefusedFlank retired as shapes | resolved |
| Cannae (the yielding centre) | `ED-MB-0005` (DG-2), 2026-07-08 (`L-arc`; `proposals/mass_battle_fighting_withdrawal_v1.md`) | "build it now" | Fighting withdrawal (yield) | resolved, built |
| what breaks a unit (S8, S10) | `ED-MB-0031`, 2026-07-23 (`L-arc`; the words are quoted in `modules/mass_battle/config.py` above the rout breakpoint, a code comment's claim) | "routs would occur as early as 15% losses with 30% the upper hand." | A unit breaks at a drawn point in a band of 15 to 30% casualties | resolved, built |
| what breaks a unit (S8, S10) | A-61, 2026-11-12 (`proposals/2026-11-12-subsystem-audit-suite/unified/DECISIONS_ANSWERED.md`, row A-61; the options in `audits/26_MASS_BATTLE_HISTORICAL_ADJUDICATION.md` section 7 of the same suite) | "A: yes, a stand draw beside the band" (the record's wording of his choice of option (a)) | The 15% onset is not edited; "a shock can break a body sooner". The option chosen is described there as one under which "cavalry, flanks and officers decide battles"; the other made the band the only way a body breaks | answered, built (`orchestration.stand_draw`). **Omitted from this section as first written; added after the critic's pass.** It bears directly on part 4's C5 and C7 |
| S4 to S8; envelopment | `ED-MB-0115`, 2026-12-16 (`L-mb`) | "Approve rulings" (taking the recommendation of pull request 686) | The envelopment shock reads the hit as the share of the army's men lost that tick, the form every other morale trigger uses | resolved as a ruling, not built (the old divisor is still in `battle_loop.py`). **Added after the critic's pass**; it bears on part 4's C4 |
| replenishing troops | A-69 and A-78, 2026-11-12 (the same `DECISIONS_ANSWERED.md`) | "armies carry fatigue and losses back. losses are written. however some losses will be due to injury not death or from fleeing, so there is SOME recuperation of numbers afterwards"; "a beaten commander who does nothing recovers some of the troops who were injured or who fled and regrouped" | Recovery of men happens after the battle, in part, unprompted. The record's own reading adds that it is a drawn, graded process and not a fixed share (that reading is the lane's, not his words) | answered; the aftermath is built (`references/troops.yaml: aftermath`). **Added after the critic's pass**; it bears on part 4's B3 |

### A2. What the record shows: several of the eleven statements were already ruled, at least in part

Read against the rows of A1, most statements have an earlier ruling behind at least part of them; S5, S7 and S11 have
none, and S10's ripple has none as such. Jordan's clarification of 2026-12-25, that a unit is increasingly "strained
and hollowed out" (he "never said splits apart"), is later than `ED-MB-0018`'s word "divided" and governs.

| statement | earlier ruling that already says it | what is new on 2026-12-25 |
|---|---|---|
| S1 | `ED-MB-0040` (2026-07-24: "each cell has its own octagon facing"); `ED-MB-0067` (2026-09-25: movement and facing per cell) | the unit's own centroid facing, as the command direction that sets the general orientation of its cells |
| S2 | `ED-MB-0028` (2026-07-23: unengaged troops fill in the engaged cells; coverage shrinks); `ED-1017` (2026-06-17, paraphrase: relief between subunits) | front cells 'healed' by the cells behind them, at those cells' expense |
| S3 | `ED-MB-0081` (2026-11-01, paraphrase: a cell under attack rotates to face its aggressor) | all of the unit's cells actively turning toward the engaged cells |
| S4 | `ED-MB-0018` (2026-07-22/23: "if attacked from MULTIPLE SIDES the rotate-in/out support logic is divided AND compromised by shock+distraction") | a reduced pool of support cells |
| S5 | no earlier ruling found (nearest: `ED-MB-0018`) | the strain of healing toward opposite sides at once |
| S6 | `ED-MB-0018` (multiple sides) | the strain grows with the number of points of contact |
| S7 | no earlier ruling found (nearest: `ED-MB-0018`) | the distance between points of contact |
| S8 | `ED-MB-0018` (multiple sides: "extra bad, not just a divide-by-two") | the pincer named as the worst case |
| S9 | `ED-MB-0018` (2026-07-22/23: "cells are NOT able to turn around instantaneously upon contact -- there must be time spent to react, at least a couple ticks") | command and coordination given as the reason |
| S10 | no earlier ruling found on a ripple as such (nearest: `ED-MB-0018`'s turn delay and rear damage) | the ripple of re-orientation, and the period in which a side or rear attacker holds an advantage |
| S11 | no earlier ruling found on shape changing in contact (`ED-909` and `ED-1088` concern which shapes exist) | cells moving to support and engage while keeping depth |

### A3. Open questions already on record

| where | question |
|---|---|
| `ED-MB-0165` (`L-mb`, open, `needs_jordan` true); part 3, section 7 of `proposals/2026-12-25-mb-movement-and-routes_part3.md` | Six held: "what becomes of the broken with and without a way out; whether a wheel costs what its frontage implies and what the block faces; whether a flank strike is read by angle or by position; the opening distance; whether Discipline slows a march at all; whether a broken unit still shocks its victor." |
| `ED-MB-0165`, same row | Recorded as unbuilt or defective: same-side units brake one another when a block turns (`units.py::resolve_toi_and_commit`); a 48-wide line wheels as fast as a 4-wide; a unit laid abeam is still drawn as flanked; Cannae staging, where wings turning in do not beat wings standing and the horse never returns into the rear. |
| Movement and routes part 2, section A3 | Facing: "faces its movement path" (2026-07-02) against "faces its aggressor" (2026-11-01): "No row relates them." Rear ranks: "damage only being emitted by cells in direct contact" against rear support: the ledger says no row settles it. |
| `ED-MB-0075` to `ED-MB-0077` | Closed by agent; "Jordan to correct" whether the Discipline check is a roll. |
| `ED-MB-0041` (J-19) | Cavalry charge recoil graded by steadiness or brace-gated; ask then. |
| `ED-MB-0045` (`L-arc`, open) | Item (4) not ruled (per-cell CellTable owner; melee attrition back to the locked linear law). |
| `ED-MB-0081` | Whether a cell damaged from its blind arc should turn (agent kept "no"; "Jordan to correct"). |
| `registers/handoffs/HANDOFF_MB.md`, Open table | Movement and routes row ("Jordan rules part 3 section 7"); THE GRID IS NOMINAL row (column ledger `percell.py::file_key` left); Tier-3 remainder row; army-scale reds (`test_envelop_reaches_rear_node` retired, 0/20 both arms). The standing orders there concern tree location and `MB_STOCHASTIC_ROUT`, none facing or support. |
| `proposals/multiunit_envelopment_plan.md` | Cross-unit (N-on-1) envelopment on one field: "PROPOSED — LIVE / UN-ADOPTED ... HELD FOR JORDAN". Its header says Jordan chose Path B (quoted in `S22/ratified_but_unbuilt_backlog.md` as "Decisions (Jordan, 2026-06-22). Path B confirmed — bottom-up emergent"). |
| `proposals/pc_formation_system.md` | "§8 canon reconciliation (strip flat dice rules from mass_battle_v30 §A.6, PARKED as ED-909 follow-up)". |

### A4. Contradictions inside the record

| # | one side | other side | which is later, or state |
|---|---|---|---|
| C1 | "damage only being emitted by cells in direct contact" (2026-07-24) | support ranks add to the pool (`SUPPORT_WEIGHTS`, "[canonical: Jordan handoff §(1)]"); S2 wants rear cells to replenish, not necessarily to strike | `ED-MB-0041`, 2026-10-06 (adopted recommendation: cap at weapon reach, "Jordan to correct") |
| C2 | "units face their movement path, field of vision toward target" (2026-07-02) | a cell turns to face its aggressor (2026-11-01); S1 and S3: all cells actively turning to engaged cells while the unit keeps a command facing | S1 and S3 are later; the first was deferred, not withdrawn |
| C3 | S3: "all of the troops cells are actively turning towards the engaged cells" | the built rule turns only cells with enemy cells within `OCTAGON_LOCAL_REACH`, excluding the rear blind arc (`ED-MB-0081`, agent assumption) | S3 is later |
| C4 | S9 and `ED-MB-0018`: turning takes time | the 2026-07-02 attention is "very responsive", read by the audit as instantaneous (for attention, not body) | 07-22 and 12-25 are later; no conflict if body only |
| C5 | `ED-MB-0067` C1: per-cell movement and facing | concept v5: "Cells never move independently"; also movement part 2 A3(2) separates block facing from cell facing | the ruling (2026-09-25) governs over the concept |
| C6 | `mass_battle_v30` PP-683: encirclement removes the morale cap; 3-direction maximum by Command | engine: envelopment shock and multiplier instead, cap removal "intentionally not wired" (`ED-1039`) | the code and the 2026-06-20 note are later |
| C7 | `mass_battle_v30` §A.6: Shield Wall and Wedge flat dice; sightline 135° | `ED-909` and "formations grant no flat bonuses" (`pc_formation_system`); code FOV half-angle 105° (rear blind arc) against the document's half-angle 67.5° | the code is later |
| C8 | 2026-05-31 design: a pinned (engaged) cell cannot rotate to defend a flank | 2026-11-01: a cell under attack rotates to face its aggressor | later: 11-01 (the turn is rate-limited, not forbidden) |
| C9 | `S22/rotation_model_v1.md`: relief is a blended cell exchange between subunits, with recovery of troop count | 2026-11-12 proposal `maneuver_orders`: "relief moves the fresher unit's columns to the front and that is all"; needs a lull | the proposals are unratified; the directive stands as quoted |
| C10 | route budget ruled over "maximum ticks in battle" | built as one bout | resolved by `ED-MB-0165` fix 4 (counts the field's bouts) |

### A5. The direction of the mass-battle design over time

| date | turn | marker |
|---|---|---|
| 2026-03-29 | Side-level dice pools, "Mass Battle System v3" (§8.9) | commit e9f90b73f, PP-131-148 |
| 2026-04-17/30 | v4 TTRPG/board model: unit stat block, formation table of dice modifiers, morale cascade, PP-683 encirclement | `mass_battle_v30.md`; PP-683..688 |
| 2026-05-11 | Five shapes with empirical dice signatures, on a grid; shape drifts to Line when Discipline falls | `ED-816`, `ED-817`, `ED-821` |
| 2026-05-11/12 | Cells appear: per-cell facing (front, flank, rear), tip support, cell support stack and puncture, per-cell octagon, halt at contact | commits b8e652f22, 899ba9f26, 1daf87bb0, 304df9ea0 |
| 2026-05-15/17 | Cell battlefield geometry with sightline arcs | `mass_battle_v30.md` §A.3b |
| 2026-05-30/31 | Sigma-leverage engine; per-cell density, depth, fatigue; wheel prototypes; movement and perception model (pinned cells, FOV) | 0dea67d12, 52c4d9464, 5418940e5 |
| 2026-06-02/09 | Command-only pool (later reversed); formations carry no flat bonus; three-level command; shapes separated from army-level envelopment | `ED-899`, `ED-907`, `ED-908`, `ED-909` |
| 2026-06-15/17 | Gauge regrounded on history; per-subunit stamina, rout, morale, discipline | `ED-1014`..`ED-1028` |
| 2026-07-01/02 | Continuous field and node cohesion default; Horseshoe retired; routes ruled; envelop and sweep restored on the field path | `ED-1088`, `ED-1089`, `ED-1096`, `ED-MB-0001` |
| 2026-07-08 | Pool derived from troop type, quality, numbers; fighting withdrawal | `ED-MB-0005`, `ED-MB-0006` |
| 2026-07-21/22 | "fields, not grids"; oriented bodies, continuous frontage, weapon reach; integer engine retired | `ED-MB-0011`..`ED-MB-0015` |
| 2026-07-22/23 | Octagon becomes a damage multiplier; reaction ticks; multi-side shock; perimeter faces; `close_ranks`; intent; conditionals | `ED-MB-0018`..`ED-MB-0030` |
| 2026-07-24/25 | The cell is the primitive: per-cell damage, facing, morale; `_envelopment_sigma` removed | `ED-MB-0035`..`ED-MB-0042` |
| 2026-08-24 | One canon engine (cell-based) | `ED-MB-0065` superseding row |
| 2026-09-25/29 | Squad concept reconciled: routes, perception, standing orders; per-cell C1; damage to morale to Discipline; code moves to `modules/mass_battle/` | `ED-MB-0067`..`ED-MB-0077` |
| 2026-10-06/08 | Support stack capped at weapon reach | `ED-MB-0041` |
| 2026-11-01/02 | Circle bodies, no overlap; cells turn to face aggressors; friction-draw question closed | `ED-MB-0079`..`ED-MB-0081` |
| 2026-11-12 | Proposals (not adopted as rulings): 16-man cell, 4 s tick, bouts and lulls, manoeuvres as order rows, stand draw | audit suite `26_MASS_BATTLE_*` |
| 2026-11-13..12-07 | Army orders of battle built; scale 50-100 a cell; grid nominal | `ED-IN-0306`, `ED-MB-0101`, `ED-MB-0102`, `ED-MB-0104` |
| 2026-12-16/17 | Envelopment shock reads share of army lost; calibrated contact table; friction draw deleted | `ED-MB-0115`, `ED-MB-0117`..`ED-MB-0119` |
| 2026-12-25 | Movement and routes fixes; audit of facing, support and contacts opened | `ED-MB-0165`; audit proposal |

Where it is heading, in the record's own terms: "the cell is the primitive" (2026-07-24); "movement and facing: per
cell" (2026-09-25); "the grid is nominal, an overlay for organization" (2026-12-06); envelopment, feigned flight and the
refused flank as "conjunctions of ordinary orders, each able to fail" (movement and routes part 2, section A4, design
intent); "those are emergent outcomes" (2026-07-02). The newest statement (2026-12-25) asks that front cells be
'healed' from support cells, that this get harder with more and farther-apart points of contact, with re-orientation
rippling through the unit, and that shape move and deform in contact while keeping depth. Of that, the record holds a
ruling or built mechanism for per-cell facing, turn delay, front refill and a flat multi-side penalty. No earlier ruling
was found on distance between contact points, pull in opposite directions, or a re-orientation ripple as such
(`ED-MB-0018`'s "divided AND compromised" is the nearest).

### A6. Cannae and encirclement in the record

The record's table of referents has seventeen entries, several grouping more than one item. By kind: Jordan's design
intent (S8's pincer); an audit note quoting him; ledger rows, including gauge rows and the superseded Horseshoe shape
(`ED-816`, `ED-821`); a quarantined design document (`mass_battle_v30.md` §A.12, PP-683); audit records and probes;
`systems/mass_battle/sim/cannae_probe.py` (hand-run, in no gate); proposals; code in the gauge and in four
`tests/valoria` files; and research.

Those carrying his own words:
- S8, "consequently a pincer attack on a unit has the biggest negative impact" (2026-12-25).
- The timing statement in `S22/cell_primitive_damage_v1.md` (audit note; quoted in full in A1).
- `ED-MB-0035`, one of the ledger rows naming Cannae: "envelopment needs cavalry that moves quickly".

The record's measured history of envelopment: `ED-MB-0038` (granularity took it from 0% to about 95% by command
split); `ED-MB-0039`, superseded (smear bug, `ED-MB-0040`); `ED-MB-0165` (2026-12-25: with four fixes the preset
envelopment routs the defender 30/30, and the staged Cannae 25/30 either way).

### A7. What was searched and not found

Searched: `git grep` over `origin/main` for Cannae, pincer, encirclement, envelopment, close ranks, support rank, cell
facing, octagon, cuneus and arrowhead; per-file Cannae counts; a keyword filter over every `registers/*.jsonl`;
targeted reads of `registers/archive/*.yaml` for `ED-816` to `ED-823`; `git log --all --grep` and `-S"Cannae"`; the
2026-05-31 percell-combat notes; `references/restructure_ledger.md`; `hole_register.yaml`; heading scans of the v30
document and the research.

Not found:
- No ruling from Jordan containing "close ranks", "close files", "lapping", "wrap round", "overlap the line", "square"
  (as a formation), "cuneus", "doubling files" or "extend the line".
- No ruling on a formation changing shape during contact (an arrowhead spreading into the melee), other than shape
  drift on lost Discipline (`ED-817`, design-era) and S11.
- No ruled turn rate or angle for cells or blocks.
- No ruling before 2026-12-25 on how the distance between contact points affects support, or on rippling
  re-orientation.
- No definition of "encircled" or "surrounded" in code terms beyond pocketing for a yielding body and the
  distinct-faces count.
- No `hole_register.yaml` row on battle formation, facing, support or envelopment.

Stated limits: not searched exhaustively were the full text of every
`proposals/2026-11-12-subsystem-audit-suite/digests/` file, the `registers/archive/` YAML beyond the ids named (a Cannae
hit sits in `editorial_ledger_archive_796_821.yaml`), pull request bodies on GitHub, and commits whose messages lack the
search terms. The existing research files in the repository were not read in full; the record's descriptions of them
come from headings and counts.

## B. The evidence

[A1] to [A27] are the sources of brief A, `research/historical/mass_battle_support_rotation_and_contact_grounding.md`
(scholarship). [G1] to [G20] are the sources of brief G,
`research/historical/mass_battle_wargame_support_and_facing_grounding.md` (war games and simulations); [GG] is its
source G, the repository's earlier war-game rules brief. A game rule is evidence of how a designer chose to model a
battle, not of how battles went. System counts are of rules read, so a blank in an excerpted rulebook does not prove
absence.

### B1. By statement

| statement | scholarship (brief A) | war games (brief G) | where that leaves it |
|---|---|---|---|
| S1: cells face separately under a command facing | SUPPORTS, moderately, for loose and sub-divided bodies at cohort or company grain [A6, A10, A11]; weak or contrary for locked pike [A7, A26] | 3 face parts separately (DBM, whose element is a piece of the army and not a cell; FoG tabletop; Warmaster) [G1, G17, G8]; SPQR, FoG II, Kings of War, Warhammer, Hail Caesar face the whole unit; none keeps a separate command facing. MIXED / mostly SILENT, weak support | parts facing differently has some support; a command facing over them has none in play |
| S2: front healed from behind | MIXED: strong for relief of lines or units [A1, A2, A8]; moderate for replacing a man who falls [A12, A17]; CONTRADICTS scheduled rotation as a continuous mechanism, or at best unsupported [A1, A3] | 3 replace from behind (Warhammer, Impetus, Hail Caesar for excess only) [G6, G14, G12]; no transfer: DBM, SPQR, Warmaster, Triumph!, Commands & Colors, FoG II. SUPPORTS where bodies are counted, SILENT where cohesion is; moderate | replacement of casualties is supported; a level flow of fresh men is not |
| S3: all cells turn toward the engaged cells | CONTRADICTS as a statement about all men; supports only for designated supports and reserves; fairly strong [A18, A19, A23] | 0 model it; only contacted parts or the whole unit turn (DBM, FoG tabletop, FoG II, Kings of War 4th) [G1, G4, G11, GG]; a Warmaster support must face the same way as the stand it supports [G8]. CONTRADICTS as a default, moderate | contradicted as a default by both |
| S4: several sides, reduced pool of support | With S5: MIXED / mostly SILENT: thinner depth when fighting two ways is supported [A26, A11, A10]; no source addresses a shared supply of fresh men | 0 model one shared, finite supply; FoG tabletop, Warhammer and Impetus have depth benefit lost to another face [G17, G6, G7, G14]. SILENT on the mechanism; SUPPORTS the outcome | depth helping less is supported; the pool is not addressed |
| S5: opposite sides strain support opposite ways | With S4: no source describes men tugged between two sides for replacements; they describe confusion, loss of room and loss of nerve [A1]. Two opposite fronts alone were a drilled, survivable posture [A10, A11, A26] | 1 treats opposite contacts as worse as such (Lost Battles) [GG]; a second opposite flank adds nothing in Warhammer [G6]. SILENT on any pull mechanism | unsupported as a mechanism |
| S6: more points of contact, more stress | SUPPORTS the direction, weakly quantified; no source counts points [A6, A11, A13, A26]. Not monotonic in fact [A11, A9, A6] | 4 grow it with contacts (FoG II / Pike & Shot, Warmaster, Kings of War, Lost Battles) [G4, G5, G8, G9, G10, GG]; Warhammer, DBM, SPQR cap it per face [G6, G1, G2]. MIXED | supported as a tendency, not a strict count |
| S7: farther apart is worse | SILENT: no source compares opposite with adjacent attacks | 0 model separation; contact is classed by face or counted [G1, G6, G9, G4]. SILENT | no evidence either way |
| S8: a pincer is worst | SUPPORTS that double envelopment with the rear closed was the most destructive case [A6, A9, A13, A24]; SILENT / unsupported that separation as such is the cause | 3 make rear worse than flank (Warhammer, Kings of War, Total War) and 7 make being shut in worse still (DBM, SPQR, FoG, FoG II, Warmaster, Commands & Colors, Kriegsspiel) [G6, G10, G20, G1, G2, G8, GG]; only Lost Battles names the opposed pair. MIXED | closed rear is well supported; opposition as such weakly |
| S9: engaged cells cannot turn at once | SUPPORTS, strongly for formed bodies [A26, A17, A7, A15]; against: at Cannae men turned "singly or in companies" [A6], so what was lost was the formation | 4 model it (DBM, SPQR, Warhammer, Kings of War 4th) [G1, G2, G6, G11]; FoG II turns next turn [G4]. SUPPORTS strongly for troops already fighting; CONTRADICTS it for troops not yet fighting at contact [G1, GG] | supported for those already fighting |
| S10: a ripple of re-orientation and a window | MIXED: the advantage is strongly supported [A19, A26, A18]; the ripple-and-recover shape is mostly SILENT, and the harm is as much fear as turning delay [A19] | 3 have a window that closes (Warmaster, FoG II, Kings of War) [G8, G4, G9, G10]; 0 a ripple; DBM, Warhammer, SPQR keep the advantage while contact lasts [G1, G6, G2]. Games DISAGREE on closing; SILENT on a ripple | advantage supported; the ripple is not |
| S11: shape changes, keeping depth | SUPPORTS that shape changes [A1, A9, A14, A16]; MIXED on men deliberately moving up to widen contact: attested for units and reserves, rarely individuals; crowding toward contact is a recorded cause of disaster [A23] | 5 change shape (Warmaster, Warhammer, DBM, Hail Caesar, SPQR) [G8, G6, G7, G1, G12, G2]; FoG II and Kings of War keep a rigid block [G4, G9]. SUPPORTS in finer-grained games; SILENT for wedges | change of shape is supported; no minimum-depth rule or widening wedge found |

**S2: three different things.** The whole question turns on which is meant.

- **(a) Relief of lines.** Well attested. Hastati fall back into the principes' intervals, then triarii [A8]; fresh
  cohorts relieve tired ones at Ilerda and Pharsalus, and ancient authors repeatedly credit fresh against tired as
  Rome's edge [A1, A2]; Britons fought in relays [A10]; Gauls attacking Galba's camp replaced their tired while the
  Romans were too few to do so [A10]. Its mechanics are disputed: Delbrück and Quesada Sanz call the textbook passage of
  lines in contact impossible [A2]; Sabin's stand-off model makes it feasible in a lull [A1].
- **(b) Replacement of an individual who falls or is hurt.** Attested in places. The second man of a file steps up for
  a fallen file-leader [A17]; in the marsh fighting of the Mutina campaign "when one fell he was instantly borne away
  and another took his place" [A12, A1]. Du Picq asserts it as the normal Roman procedure "up to the last rank" [A19],
  which is a theorist's reconstruction.
- **(c) Scheduled rotation of ranks while men are still fit.** No clear ancient evidence. Sabin: "no clear ancient
  evidence for such a constant rotation of ranks within heavy infantry units, and plenty of arguments against it"; the
  best men stood at front and rear, centurions fought continuously in front, and turning every file into a queue "goes
  far beyond the evidence" [A1]. Devereaux: never systematized, and dropping back carried some shame [A3]. For pike and
  hoplite phalanx, depth gives weight, morale and file-closing, not a rota [A7, A4].

The rear does not send a steady stream forward that holds the front's strength level. The attested transfer is driven
by casualties (b) or wholesale (a).

### B2. Where the evidence disagrees with a statement

Neither brief's section of disagreements lists one for S1.

**S2, front cells continually 'healed'.** The evidence gives relief of lines and units, and replacement of men who fall
or are wounded; it does not give a steady flow that restores the front's count while draining the rear, and Sabin rejects
constant rank rotation within units [A1]. Topping up a front cell every tick at the support cells' expense is a design
abstraction: it matches casualty replacement, not fatigue relief, and relief of a tired front seems to have needed a
lull or a whole fresh line. Games that replace front men do it from depth that only shrinks, and Warhammer makes the man
stepping up lose his attack that phase [G6]; many serious designs have no replacement at all and model depth as a combat
factor or staying power [G1, G2, G8].

**S3, all cells turning toward the engaged cells.** Men not in contact mostly held their places, and the authorities
warn against moving engaged or ordered troops [A18]. The turning that is recorded is by drilled sub-units on an order,
or by individuals once the formation had already broken down, and crowding toward the contact is recorded as harmful. No
game system read does this: supporting troops face with the fighting front, in Warmaster a stand facing differently
cannot support [G8], and turning is something contacted elements do, or the whole unit at a price.

**S4, support from a reduced pool.** Neither brief's section of disagreements lists one. Both find the mechanism of a
shared, finite supply unaddressed (B1).

**S5, support strained opposite ways.** Fronting two opposite ways was a named, drilled posture and sometimes succeeded
(the Sambre, Ruspina, the double phalanx) [A10, A11, A26]. Common game practice grades by which face is hit (rear over
flank over front), not by the contacts being opposite; Warhammer gives nothing extra for the second of two opposite
flanks [G6]. Lost Battles is the exception [GG].

**S6, more contacts, more stress.** True as a tendency, but surrounded troops with room, leaders and no other way out
sometimes fought for hours or broke out [A11, A9, A6]. Stress did not convert to collapse mechanically; steadiness and
command mattered.

**S7, the farther apart, the more strained and hollowed out.** Nothing read says opposite attacks are worse than
adjacent ones, so a penalty for separation is unsupported either way, and no game read models distance between contacts.
That is not evidence against the statement; it is without precedent. The disasters on record combine encirclement with
loss of room and of escape.

**S8, a pincer is worst.** Games put the opposition of the contacts second to the face struck, as under S5. The
catastrophic cases in the scholarship are two-sided attack plus rear plus no room [A6, A9, A13, A24], not two sides
alone.

**S9, no instant change of facing on engagement.** DBM and FoG tabletop let unengaged troops that are contacted turn
immediately [G1, GG]; the lock applies to those already fighting.

**S10, the ripple and the window.** The advantage of flank and rear is real, but the sources put much of it in fear and
crowding, which need not wait for, or end with, the turning of men [A19]. Games use a single step (a turn, a test, a
lasting modifier), and several hold that warning removes the window altogether [G4, GG].

**S11, cells moving to support and engage.** Men moving toward contact can crowd the front and destroy its ability to
fight; the scholarship treats spacing to step up and back as part of keeping depth useful [A10, A18]. Game practice
divides: element games reshape, block games do not, and none states a minimum-depth rule.

### B3. Where the sources disagree with one another

| question | position A | position B |
|---|---|---|
| Continuous fighting or pulses | Pulses and lulls, safety distance: Sabin [A1], Goldsworthy, Zhmodikov, Quesada Sanz [A2] | Koon found only Zama as a clear lull in Livy; Devereaux accepts only short step-backs [A3] |
| Passage of lines in contact | Livy 8.8 as practice [A8]; feasible in a lull [A1] | Tactically impossible as described: Delbrück, Quesada Sanz [A2] |
| Rank rotation inside a unit | Du Picq asserts it [A19]; some moderns (Fuller, per [A1]) | No clear evidence: Sabin [A1]; not systematized: Devereaux [A3] |
| Is rank relief possible in contact (games) | Yes, cheaply: Lost Battles lead unit [G13], Impetus 1 [G18] | No, or at a price: DBM [G1], FoG II [G4], Kings of War [G10] |
| What a rear rank does (games) | Replaces the fallen: Warhammer [G6], Impetus [G14] | Adds a factor only: DBM [G1], Warmaster [G8], Triumph! [G15]; only resilience: FoG II [G4] |
| Rear ranks and force | Weight adds force (Polybius [A7]) | Rear cannot push the front forward (du Picq [A19]); Sabin, for Rome [A1] |
| Hoplite push | Literal mass push: Hanson, Schwartz, Bardunias, Lanphier [A5] | Fighting at spear reach, "othismos" figurative: van Wees, Goldsworthy, Krentz [A4] |
| Maniple gaps in contact | Regular modest intervals kept: Taylor [A25, A3] | Closed into a near-continuous, elastic line: Quesada Sanz [A2], Delbrück (small gaps) [A2] |
| Can a contacted part turn (games) | At once and free if not fighting to its front: DBM [G1], FoG tabletop [GG] | Only next turn: FoG II [G4]; not while pinned: SPQR [G2]; not easily at all: Warhammer [G6] |
| Why flank and rear attack kills | Physical: cannot turn [A7, A26]; crowding [A1] | Psychological: du Picq [A19]; organisational [A18] |
| Does the flank advantage end (games) | Ends when the target turns or counter-charges: FoG II [G4], Kings of War [G9] | Lasts while the contact lasts: DBM [G1], Warhammer [G6], SPQR [G2] |
| Does a second attacker on one side add (games) | Yes: Kings of War [G10], Warmaster per stand [G8], FoG II per enemy [G4] | No: Warhammer [G6], DBM [G1] |
| Is depth lost when flanked (games) | Yes: FoG tabletop rear support [G17], Warhammer rank bonus [G6, G7], Impetus (rout on a loss) [G14] | Partly no: 8th edition steadfast survives disruption [G7] |
| Are large flank bonuses right (games) | Large: DBM, SPQR [G1, G2] | Small, "may be exaggerated": Sabin as reported in [GG] |

### B4. How much was read

**Brief A, 27 sources by read grade:** 2 full (the relevant chapter or battle narrative); 20 excerpt, many of them
through a web-fetch tool that returns a summary with short quotations; 3 abstract only; 2 secondary (earlier repository
briefs). **Brief G, 20 numbered sources:** 3 full; 9 excerpt; 8 secondary (rewordings, fan sheets and forum posts). None
of brief G's sources is peer-reviewed. Its source G is the repository's earlier brief, carried at that brief's own
grades.

No source is cited here that was not read at the grade its brief shows. Works brief A read only through others (Zhmodikov
2000; Goldsworthy, both works; Koon 2010; Slavik; Milne 2024; Hanson, Krentz, van Wees, Schwartz, Cawkwell, Bardunias;
Keegan) appear only as reported by a source that was read. Brief A's from-memory notes are not used. The research used
the public web only, and no connector.

**Standard works not opened, scholarship:** Zhmodikov 2000; Koon 2010; Slavik; Goldsworthy, both works (the article
returned 403); Keegan; Matthew; Schwartz; Bardunias; the body of Taylor 2014 (paywalled) and of Rubio-Campillo 2015;
Aelian's and Arrian's own text on two-front phalanxes. Brief A also did not find any comparison of opposite against
adjacent-side attacks, any measured flank or rear multiplier before gunpowder, any measured front-rank endurance time,
or an open quantitative simulation of support, relief or multi-side contact. Swiss all-round defence was seen only on
popular web pages and not used; no chronicle account of the Agincourt crush was read.

**Standard works not opened, war games:** DBMM; DBA 3.0 official; L'Art de la Guerre; Mortem et Gloriam (site returned
403); To the Strongest; the Black Powder, Pike & Shotte and Tercios rulebooks (so nothing here on pike rear ranks
stepping up in those); Warhammer Ancient Battles; the Hail Caesar rulebook; the current Kings of War rulebook
(registration-gated); the Impetus 2 rulebook and errata (site refused); the official Commands & Colors rules (access
denied); Sabin's *Lost Battles* and *Simulating War*; the FoG tabletop rulebook; other Great Battles of History volumes.
No official Total War document on flank or rear values, depth or rank replacement was readable, and no agent-based
simulation was read that models both replacement from the rear and flank contact.

