# [canonical: mass_battle_v30.md §A.3 TroopCount/block_size, §A.4 morale triggers,
#  §A.7 battle turn structure, §A.12 rout/pursuit; params/mass_combat.md;
#  derived_stats architecture — TroopCount as granular health pool]
#
#   v12 note #4 — VOLLEY HP SCALING (retired, B19.51): a volley's loss is the drawn count of men (`core/volley.py`), added to `hp` as it is;
#   the flat Size-to-troops scale this note recorded, and the per-target formula before it, are gone.
#
#   G-3 CONTINUOUS EFFECTIVE SIZE — HP represents TroopCount at Company scale.
#   effective_size = hp / h_per_size (FLOAT, not floored to integer).
#   Pool formula uses continuous effective_size: a unit at 280/400 troops
#   fights at effective_size 2.8, not Size 2. Pool degrades continuously
#   as casualties mount, producing proportional combat degradation instead
#   of step-function drops at Size boundaries.
#   [canonical: mass_battle_v30.md §A.3/§A.4 — "TroopCount = Size × block_size",
#    "Size = floor(TroopCount / block_size)"; derived_stats architecture
#    from 2026-04-19 session — continuous TroopCount as granular health pool]
#
#   G-3 LETHALITY RECALIBRATION — damage scaled so 3-phase battles (18 ticks)
#   produce ~30% casualties on the losing side. Historical battles ended by
#   rout at 10-30% casualties; 30% chosen as gameplay-appropriate threshold
#   (enough fighting to feel consequential, army survives to fight again).
#   HP = TroopCount; damage = soldier casualties (no scaling).
#   Morale triggers fire on loss_pct (HP percentage) at 30%/50%.
#   [canonical: Jordan direction — "3-phase battles should be damaging, not
#    eliminating"; "30% rout threshold, not 10-15%"]
#
#   Cross-side cell contention (resolve_cross_side_contention). After both
#   sides advance, cells from opposing sides may end the phase at the same
#   absolute position (over-run).
#
#   Rule (per Jordan design 2026-05-12, full spec):
#     "if they were to occupy the same cell, then the troop with higher speed
#      gets priority for taking up that adjacent cell while the other remains
#      in place. if they have the same speed, then the troop with the greater
#      size gets that space. if they are the same size, then it's randomized."
#
#   Implementation (conservative subset):
#     - STRICT speed differential only: faster cell wins, loser cells that
#       moved this turn revert to pre-move snapshot.
#     - Tied speed → NO movement resolution (combat decides via engagement).
#     - Size and random tiebreakers DEFERRED until cavalry units exist: applying them per contested
#       position per turn produces battery noise in symmetric matchups without modelling anything
#       historical (equal infantry formations don't resolve by random; they resolve by combat).
#
#   Charge-through (cavalry past static infantry) and end-of-phase
#   displacement (opponent shifts back when overlapping with cavalry) are
#   noted in code but NOT WIRED — no cavalry in current battery.
#   Framework supports: _moved_this_turn tracking, _prev_offsets snapshot,
#   pre-existing cell_last_speed. Wiring requires power × facing inputs.

import math
from modules.mass_battle.troop_types import table as _troop_table   # `between_turn_recovery`'s `fatigue.lull_recover`
from engine.dice_engine import fmath
from collections import namedtuple
from engine.dice_engine import draw as _draw  # the one keyed draw (B06): `stand_draw`'s key
from engine.dice_engine.dice_engine import Degree, DEGREE_LABEL, degree_from_net, degree_label  # the one degree ladder (A-5); the field grades nothing of its own
from engine.dice_engine.sigma_leverage import pool_of, roll_net_continuous  # the one sampler and pool rule (A-5, A-6)
from modules.mass_battle import rngsource  # single owner of engine randomness (see rngsource.py)

# [canonical: designs/provincial/mass_battle_v30.md §map — 25×25 grid, 5-cell buffer per side]
from modules.mass_battle.config import *
from modules.mass_battle.core.exchange import BEHIND_LINE, _contact_axis  # P-A: constants extracted to mass_battle/config.py; the support draw's depth axis
from modules.mass_battle.core.exchange import *  # [Stage-1] pool primitives extracted to core.exchange
from modules.mass_battle.core.state import *  # [Stage-1] morale/discipline/rout transitions extracted to core.state
from modules.mass_battle.core.attrition import *  # [Stage-1] Lanchester attrition law extracted to core.attrition
from modules.mass_battle.core.contact import *  # [Stage-1] targeting/contact extracted to core.contact
from modules.mass_battle.core.contact import _post_cell  # where the commander is: `stand_fall` asks the cells nearest it
from modules.mass_battle.core.contact_draw import resolve_melee_pair, pursuit_damage, captured_share, REARGUARD_PENALTY, _momentum_speed, LEVEL_CHARGE_CAP  # B19.10 (ED-1043): the melee pair's resolution and the pursuit
from modules.mass_battle.core.volley import volley_phase, _atom_distance  # B19.10 (ED-1043): Phase 2 volley
from modules.mass_battle.troop_types.registry import *  # [Stage-1] troop-type stats/roles extracted
from modules.mass_battle.hierarchy.units import *  # [Stage-1] Unit/Army data model extracted
from modules.mass_battle.hierarchy.units import _FEINT_KEYWORDS  # `_feint_baits`: the instruction keywords that declare a feint (B20.10)
from modules.mass_battle.resolution import *  # [Stage-1] sigma head (roll/degree/morale-sigma/trace) — restored: import rode into hierarchy with the class block
from modules.mass_battle.resolution import _subunit_braced  # the one brace reading `stand_draw` and the charge's situation share
# [canonical: designs/provincial/mass_battle_v30.md §units — 15×15 cell unit grid fits T4 pattern]
# [canonical: designs/provincial/mass_battle_v30.md §deployment]



# [canonical: mass_battle_v30.md §Scale — T1=100(1 size), T2=200(2), T3=400(4), T4=800(8), base 100]

# F-i: Cell support stacking [canonical: Jordan handoff §(1)]
# [canonical: Jordan handoff §(1) — depth-1: full, depth-2: 0.7, depth-3: 0.5, floor 0.3]

# F-ii: Puncture mechanism [canonical: Jordan handoff §(2)]

# F-iii: Cascading resolution [canonical: Jordan handoff §(3)]

# ─── PHASE / TICK STRUCTURE ────────────────────────────────────────────
# A "tick" is one resolution cycle (volley + advance + engagement). A "phase"
# is a block of TICKS_PER_PHASE ticks corresponding to one cavalry charge-and-
# return cycle (approach + gallop + impact + contact + disengage/reform).
# A pre-modern battle is then ~3-6 phases, matching the 30-90 minutes of
# active fighting found in hoplite, medieval, and early-modern accounts.
# [canonical: Jordan design — phase = gallop and charge cycle, ~5-6 ticks per
#  Operational Studies Group's "three-hex charge would take about 5 minutes",
#  with reform-to-position adding 1-2 ticks; hoplite phalanx fighting bounded
#  ~10-15 minutes by exhaustion before rotation/withdrawal]

# ─── TROOP COUNT / BLOCK SIZE (bottom-up lethality) ─────────────────────────
# [canonical: designs/provincial/mass_battle_v30.md §A.3 — "1 Size = block_size soldiers"]
# [canonical: derived_stats architecture (2026-04-19) — "TroopCount = Size × block_size"]
# HP = TroopCount = Size × BLOCK_SIZE. Damage from combat = soldier casualties.
# No LETHALITY_SCALE — casualty rates emerge from pool/TN/DR mechanics directly.
# At Company scale: Size 4 unit = 400 soldiers = 400 HP. Pool=8, ~3 successes/tick
# = ~3 soldiers killed/tick = 0.75%/tick = ~13% per 3-phase turn. Emergent.

# ─── MORALE EROSION (fully emergent) ───────────────────────────────────
# [canonical: designs/provincial/mass_battle_v30.md §A.4 morale triggers]
# Morale eroded by damage_taken / (discipline × command) each tick.
# NO thresholds. Rout point emerges from unit stats:
#   morale 6, damage ~3/tick, disc=5, cmd=4: erosion 3/20 = 0.15/tick
#   morale 6 → 0 in 40 ticks × 0.75%/tick = ~30% casualties to rout.
#   cmd=6: 45% to rout. cmd=2: 15%. Generalship dominance (T1) is structural.
# Morale is now float (accumulates fractional erosion). Rout at morale ≤ 0.
# No morale floor — general's contribution is in the denominator.
# [canonical: designs/provincial/mass_battle_v30.md §A.4 — "Generalship dominates"]

# G-2 rout-at-threshold constants (phase-boundary morale check for exhausted units)
# [canonical: mass_battle_v30.md §A.4 — morale floor = 1 while general present;
#  G-2 overrides this for exhausted+damaged units at phase boundary]
# [canonical: mass_battle_v30.md §A.4 — cap −3 per Cascade Phase for non-general morale loss]

# ─── DISCIPLINE DEGRADATION WITH CONTINUOUS EFFECTIVE_SIZE (D-6) ─────────
# [canonical: params/mass_combat.md §Discipline Degradation —
#  "Discipline degrades when Size lost > Discipline AND asymmetric"]
# Reinterpreted for continuous: check cumulative HP loss as fraction of
# h_per_size at each phase boundary. Fires when cumulative_loss in eff_size
# terms exceeds 1.0 AND loss is asymmetric. Each time it fires, threshold
# resets (so it can fire again after another 1.0 eff_size loss).
# [ASSUMPTION: threshold 1.0 eff_size maps to "Size lost > 1" in original]

# ─── PHASE-BOUNDARY HOOKS ───────────────────────────────────────────────────
# Called once per phase boundary. Order is canonical:
# discipline → morale → rout → rally → reform. (Stamina is the column ledger, `percell.update_stamina`, each tick.)
# v15 populates morale_check_phase, rout_resolution.
# rally_check and reform_check remain empty (future cycles).


def rally_check(unit_a, unit_b, phase_idx):  # noqa: ARG001
    """Empty phase-boundary hook, and it stays empty: a rally is the end-of-field draw (`rally_roll`), made once when the field's one side is
    routed, never at a phase boundary. (16_PESSIMIST_MB_rout_has_two_exits step 1.)"""
    pass

# G-8 reform flag: `REFORM_CHECK_ENABLED` (EngineConfig; default ON).

def reform_check(unit_a, unit_b, phase_idx):  # noqa: ARG001
    # [canonical: mass_battle_v30.md §A.5; PP-241 — Reform Phase Discipline restoration:]
    #   an unengaged unit gains +1 Discipline; requires the general's Command to be at least
    #   one above the unit's current Discipline, and Command of at least two; a Command of one
    #   cannot restore (the Command-asymmetry rule).
    # [canonical: mass_battle_v30.md §A.7 Phase Reform — non-engaged units restore Discipline.]
    """G-8 Reform: an unengaged unit restores one step of Discipline toward its start,
    gated by the general's Command. Flag-gated (REFORM_CHECK_ENABLED, which defaults
    to True, so the check runs unless a variant EngineConfig turns it off). Canon Reform also recovers Morale and merges sub-units —
    not implemented here (separate, morale/lifecycle-touching).
    [ASSUMPTION: cadence — fires per phase-boundary, bounded by discipline_start so a unit
     only recovers what it lost. Canon Reform is once-per-turn (the Reform Phase); the sim's
     phase-boundary count varies with the turn cap, so per-boundary+cap is the conservative
     mapping pending a once-per-turn ruling.]
    """
    if not REFORM_CHECK_ENABLED:
        return
    if find_contacts(unit_a, unit_b):
        return  # any contact pair -> both units engaged (1v1) -> no reform this boundary
    for u in (unit_a, unit_b):
        if u.routed or u.disordered:
            continue
        # Command-asymmetry (PP-241 on the citation line above): one cannot restore;
        # restoration needs Command at least one above the (per-subunit) current Discipline.
        if u.command < 2:
            continue
        for atom in u.units:
            if atom.routed or atom.disordered:
                continue
            if u.command < atom.eff_discipline + 1:
                continue
            if atom.eff_discipline < atom.eff_discipline_start:
                atom.restore_discipline()   # +1 toward start, routes own-else-Army (byte-exact single-subunit)
        u.check_drift()


def phase_boundary(unit_a, unit_b, phase_idx):
    """Run the phase-boundary hook sequence in canonical order.
    Called every TICKS_PER_PHASE ticks within run_battle."""
    discipline_check_phase(unit_a, unit_b, phase_idx)
    morale_check_phase(unit_a, unit_b, phase_idx)
    rout_resolution(unit_a, unit_b, phase_idx)
    rally_check(unit_a, unit_b, phase_idx)
    reform_check(unit_a, unit_b, phase_idx)

# v9 Volley (Phase 2 ranged fire) [canonical: mass_battle_v30.md §A.7 Phase 2; PP-503]
# TN for Volley success rolls. Standard d10: TN 6 success rate ≈ 0.5/die.
# [canonical: mass_battle_v30.md §A.7 PP-503 — "TN 6 [PROVISIONAL]"]
# [canonical: mass_battle_v30.md §A.7 PP-503 — "Roll [Power stat] dice"]
# Volley pool = Power dice; not the engagement pool formula.
# Ranged DR table [canonical: params/mass_combat.md §Ranged DR Table — Volley Phase, PP-188]
# Keys: (armour_class) → DR vs Piercing. Sim default: Light armour (DR 1).
# Ranged_DR_None=0, Light=1, Medium=2, Heavy=3 (Piercing column).
# Default DR vs Piercing (ranged) applied to ALL volley targets. Medium-armoured
# infantry (typical Veteran/Professional tier) = DR 2 vs Piercing. Configurable via
# Atom.armour_class in future iterations.
# [canonical: params/mass_combat.md §Ranged DR Table — Medium vs Piercing = 2]
# [canonical: params/mass_combat.md §Ranged DR Table — default DR vs piercing 2]
# Minimum cell-distance for Volley targeting. Distance ≤ 1 = adjacent/melee contact;
# ranged units historically stop firing once enemy closes to hand-to-hand range.
# [canonical: mass_battle_v30.md §A.7 Phase 2 vs Phase 5 — Volley is pre-Engagement;
#  once contact made, units fight in melee not volley]
# Initial deployment is row 5 vs row 15 = 10 cells apart. Range 8 means ranged
# units must close 1-2 cells (or wait for enemy to approach) before volley begins.
# Historical longbow at Crécy/Agincourt: effective fire began ~100 paces (~5 cells)
# but harassment fire extended further. Range 8 captures both regimes.
# [canonical: references/historical/precedents_warfare.md — effective volleys at
#  100-200 paces; killing zone was the final approach to contact]

# [canonical: mass_battle_v30.md §ED-816 shape mods; -99 = structural sentinel (−∞ pool)]
# [canonical: v11 — gap=-99 removed for GappedLine. Gap effect is geometric:
#  no cells at the gap column means no engagement there. Per-cell angles handle
#  the flanking naturally. Structural sentinel only retained where cell is absent.]

# ─── CELL PATTERNS ───────────────────────────────────────────────────────────
# [canonical: mass_battle_v30.md §Shapes — per-tier cell grid dimensions, Jordan design]

from modules.mass_battle.geometry import *  # P-A stage 2: geometry extracted

# ─── ATOM ────────────────────────────────────────────────────────────────────

def _cascade_depth_key(pair):
    """Sub-phase ordering: foremost attacker resolves first.
    [canonical: Jordan handoff §(3) — tip arrives first]"""
    atom_a = pair["atom_a"]
    pos = atom_a.cell_positions()
    rows = [pos[c][0] for c in pair["a_cells"] if c in pos]   # the contact cells' live rows (floats)
    if not rows: return 999  # [canonical: sentinel: 999 = no-cells max distance]
    if atom_a.advance_dir == -1:
        return min(rows)
    return -max(rows)

# === SIGMA-LEVERAGE HEAD constants + helpers (prototype, sim-tunable) ===
# === GRADED MORALE / DAMPED ROUT (Jordan directive 2026-05-31: damp rout, more attrition; morale = inspiration not fact) ===

# Perception model (Jordan 2026-05-31; grounded in visual physiology + military scholarship):
#   human horizontal visual field ~190-210deg -> REAR BLIND ARC ~150deg, visible +/-105deg.
#   Pinning models the attentional lock of an engaged cell separately (fixing-force doctrine).
# Pocket / gap-trap (Polybius: maniple gaps "lured hoplites in... surrounded"; also the concave Cannae pocket):
# an enemy cell that penetrates LEVEL between two of our cells (attackers on both lateral sides, same rank) is
# surrounded -> not refusable. Mirror-safe: parallel lines put attackers AHEAD (a different rank), never beside
# on both flanks; only a penetration into a gap/concavity produces it.
# Oblique-offense ROLL-UP (Leuthen/Leuctra: a concentrated DEEP wing crushes a thinner enemy wing at the point of
# contact). At an in-contact pair, depth is measured PARALLEL to the contact vector for BOTH sides (Jordan's
# vectorized depth). If the attacker's local push-depth exceeds our supporting depth by more than a margin, that
# local superiority rolls the cell up. Fires ONLY where neither wrap nor pocket fired (no double-count) and only
# in contact (a recessed/refused cell that no one is yet in contact with is not rolled up -- this protects a
# deliberately thin Cannae centre). Mirror-safe: equal formations have equal depth, so excess <= 0 everywhere.
# A roll-up is a FLANK phenomenon: you concentrate a wing and roll the enemy line up FROM ITS END (Leuthen,
# Leuctra). The interior of a line is not directly rolled up -- its collapse is a downstream morale consequence.
# So the roll-up penalty bites only on cells at the defender's lateral extreme; a recessed/penetrated centre
# (e.g. a Cannae concave) is handled by the pocket, not the roll-up.
# A roll-up breaks a still-FORMED but out-massed wing (a deep wing rolling a thinner one by design); it must not
# mop up a cell already attrited to a single rank -- that cell is already losing on troop count, and penalising it
# again double-counts attrition. So the defender cell must retain real depth (>= floor) to be rollable.

from modules.mass_battle.percell import *  # P-A stage 3: percell extracted


def _cell_shares(pairs):
    """[the pair rule's edit 4, B19.12] One pass over a tick's pairs counting, per side, the pairs each contact cell is in; the count
    rides on the pair as `a_share` / `b_share` (`{cell id: m}`), and `core.attrition.engaged_files` counts the cell at `1 / m` in each.
    So a cell adjacent to two enemy bodies lends half its men to each contact, and the same cells grouped into more bodies put the
    same men in the front (`16_PESSIMIST_MB_partition_and_the_pair_rule`: a force's result does not depend on how many bodies its
    cells are grouped into). It replaces the retired `_convergence_scale` and `pair_pool_contribution`'s share, and their "known
    accepted residual" (a cell in two pairs counted in full in both). Computed on the FULL tick by `resolve_engagements_cascading`, for
    the reason the face set is: a cascade sub-phase is not the tick."""
    count_a, count_b = {}, {}
    for p in pairs:
        for c in set(p["a_cells"]):
            k = (id(p["atom_a"]), c); count_a[k] = count_a.get(k, 0) + 1
        for c in set(p["b_cells"]):
            k = (id(p["atom_b"]), c); count_b[k] = count_b.get(k, 0) + 1
    for p in pairs:
        p["a_share"] = {c: count_a[(id(p["atom_a"]), c)] for c in set(p["a_cells"])}
        p["b_share"] = {c: count_b[(id(p["atom_b"]), c)] for c in set(p["b_cells"])}


def _compute_atom_sides(pairs):
    """The set of DISTINCT octagon FACES (F/L/R/B) each defender subunit is struck on this TICK, ONE face per contacting enemy body, read by
    `_contact_face` (the reader `_arc_of` also uses) on the two bodies' contact cells. Computed ONCE on the FULL tick's pairs (like the cell
    shares) and threaded into every cascade sub-phase's resolve_engagements, so the graded MULTI-SIDE SHOCK (2 sides x1.5, 3 x2.0) sees every
    face an enveloped body is struck on."""
    sides = {}
    for _p in pairs:
        for _datom, _aatom, _dcells, _acells in ((_p["atom_b"], _p["atom_a"], _p["b_cells"], _p["a_cells"]), (_p["atom_a"], _p["atom_b"], _p["a_cells"], _p["b_cells"])):
            if not _dcells or not _acells:
                continue   # a contact with no cells on a side has no bearing, and is no face
            sides.setdefault(id(_datom), set()).add(_contact_face(_datom, _aatom, _dcells, _acells))
    return sides


def _merge_cell_damage(dst, src):
    """[ED-MB-0040] Merge one cascade sub-phase's per-cell damage into the tick's accumulator."""
    for k, (atom, cells) in src.items():
        slot = dst.get(k)
        if slot is None:
            dst[k] = (atom, dict(cells))
        else:
            acc = slot[1]
            for cell, d in cells.items():
                acc[cell] = acc.get(cell, 0.0) + d


def _expire_charger_latches(unit_a, unit_b, pairs):
    """[ED-MB-0041 Tier-2] Drop each atom's latched charger-role for opponents it is no longer touching.

    The latch (`atom._pressing`, set in resolve_engagements) holds "I charged this body" across the ticks
    after impact, because momentum is an impulse and the braced-wall repel must not expire with it. It has
    to be released when the bodies part, or a cavalry subunit that charged a pike wall, broke off, and
    later engaged a DIFFERENT wall would arrive already flagged as its charger.

    Computed from the FULL tick's pair list by resolve_engagements_cascading, for the same reason
    `_compute_front_fixers` is: a cascade sub-phase group is not the tick, and clearing from a partial
    view would expire latches for pairs that are still very much in contact.
    """
    live = {}
    for p in pairs:
        a, b = p["atom_a"], p["atom_b"]
        live.setdefault(id(a), set()).add(id(b))
        live.setdefault(id(b), set()).add(id(a))
    for u in (unit_a, unit_b):
        for atom in u.units:
            pressing = getattr(atom, '_pressing', None)
            if pressing:
                pressing &= live.get(id(atom), set())


def _compute_front_fixers(pairs):
    """[ED-MB-0041 Tier-2] THE single owner of the atomized fixing-force relation, computed on a
    pair list: {id(defender): {id(enemy) that is contacting its FRONT arc}}.

    A subunit engaged on its FRONT by an enemy body cannot wheel as a body to face a SEPARATE
    detachment on its flank/rear -- so that detachment's hit lands with the zone penalty (the
    envelopment of a fixed unit). "Fixed" is emergent from frontal contact and requires a DIFFERENT
    enemy subunit than the flanker, so it is impossible in any single-subunit clash. Centroid-based,
    per contacting pair.

    SCOPING: computed ONCE on the full tick by resolve_engagements_cascading and threaded in (a cascade
    sub-phase group is not the tick: a defender pinned frontally by a body in group 0 and flanked by a
    detachment in group 1 must see the fixer in group 1), the same treatment eng_counts/atom_sides get."""
    def _su_centroid(_su):
        _cs = _su.cells()
        return (sum(r for r, c in _cs) / len(_cs), sum(c for r, c in _cs) / len(_cs)) if _cs else None
    ff = {}
    for _p in pairs:
        for _d, _e in ((_p["atom_a"], _p["atom_b"]), (_p["atom_b"], _p["atom_a"])):
            _dc = _su_centroid(_d); _ec = _su_centroid(_e)
            if _dc is None or _ec is None:
                continue
            _fz0, _ = octagon_angle(_ec, _dc, _d.front())
            if _fz0 == "GREEN":
                ff.setdefault(id(_d), set()).add(id(_e))
    return ff


def resolve_engagements(unit_a, unit_b, pairs, t=None,
                        eng_counts=None, atom_sides=None, front_fixers=None):
    """Resolve all contact pairs.
    F-i: support from ranks behind reaches the draw as `support_a` (`exchange._pair_troops`).
    F-ii: puncture bonus from momentum differential.
    F-iii: per-cell facing comes from the subunit's LIVE `cell_facing_vec` (via get_cell_facing),
    read inside _octagon_cell_mods.
    t: current battle tick (None -> old instantaneous-brace behaviour; see resolution._brace_setup_ok),
    threaded to the charge's `situation_of` and `_charge_shock_sigma` reads. [ED-1095]
    eng_counts/atom_sides: [B6] precomputed on the FULL tick by resolve_engagements_cascading and threaded
    in so the multi-side shock + encirclement penalty see the whole tick's engagement, not a cascade group;
    None -> computed locally from `pairs` (direct callers / non-cascading path -> identical, same pairs).
    B19.12 (MBA-04 step 2): each pair is resolved by the contact draw (`core/contact_draw.py::resolve_melee_pair`); there is no pool.
    A pair without `a_share`/`b_share` (a direct caller's) gets them from `_cell_shares` over `pairs`, as the cascade gives the full
    tick's."""
    if any("a_share" not in p for p in pairs):
        _cell_shares(pairs)
    dmg_a, dmg_b = 0, 0
    cell_dmg_a, cell_dmg_b = {}, {}   # [ED-MB-0040] {id(atom): (atom, {abs_cell: dmg})}, MB_CELL_DAMAGE only
    # [ED-MB-0075 option (2)] Army-level envelopment-shock flags, OR-accumulated over every pair this call
    # resolves (mirrors dmg_a/dmg_b's own per-pair accumulation, at the same Army granularity
    # cascade_morale_hit consumes). Set below in place of the old pre-combat delta-sigma penalty; consumed
    # by run_battle's per-tick loop (discipline-gated erosion) after damage commits, not here.
    shocked_a = shocked_b = False
    if eng_counts is None:
        eng_counts = count_engagements_per_atom(pairs)
    # MULTI-SIDE = the set of DISTINCT octagon SIDES a subunit is struck from, aggregated over its contact
    # pairs' real attacker-cell BEARINGS (front / left / right / rear, relative to the struck unit's front),
    # not the arc-blind pair COUNT (`eng_counts`). Only computed under the octagon-damage flag (it drives
    # the graded multi-side shock in the damage block).
    # [B6] MULTI-SIDE = distinct FACES a subunit is struck on (see _compute_atom_sides). Threaded in from
    # the FULL tick by resolve_engagements_cascading; else computed here from `pairs` (identical when pairs
    # IS the full tick). Only under the octagon-damage flag (it gates the graded multi-side shock below).
    if atom_sides is not None:
        _atom_sides = atom_sides
    elif MB_OCTAGON_DMG:
        _atom_sides = _compute_atom_sides(pairs)
    else:
        _atom_sides = {}
    # A (atomized fixing-force, subunit-scale) -- see _compute_front_fixers for the mechanism and for
    # why it must be scoped to the FULL tick rather than a cascade sub-phase group. Threaded in by
    # resolve_engagements_cascading; a direct caller (tests / non-cascading path, where `pairs` already
    # IS the full tick) gets it computed here instead -- identical math either way.
    _front_fixers = _compute_front_fixers(pairs) if front_fixers is None else front_fixers
    for p in pairs:
        atom_a, atom_b = p["atom_a"], p["atom_b"]
        # Per-cell octagon angle — per-cell raw vectors, not centroid-to-centroid
        # [canonical: Jordan design — octagon, GREEN<45°, YELLOW 45-90°, RED≥90°]
        # For each contact cell-pair, compute angle using defender's per-cell facing vector.
        # Average the modifier across all contact cell-pairs per side.
        def _per_cell_angle_mod(defender_subunit, defender_cells, attacker_cells, attacker_subunit, fixed_by_other=False):
            # The contact reports cell ids; every geometric read below is on their live float positions.
            _dpos = defender_subunit.cell_positions()
            defender_ids = [c for c in defender_cells if c in _dpos]
            _apos = attacker_subunit.cell_positions()
            attacker_cells = [_apos[c] for c in sorted(set(attacker_cells)) if c in _apos]
            if not defender_ids or not attacker_cells: return 0
            # Use attacker CENTROID rather than nearest-cell to avoid non-determinism
            # when a defender cell is equidistant between attacker cells (e.g. Arrowhead tip
            # embedded between two Line rows). [canonical: Jordan design]
            atk_cr = sum(r for r,c in attacker_cells) / len(attacker_cells)
            atk_cc = sum(c for r,c in attacker_cells) / len(attacker_cells)
            atk_centroid = (atk_cr, atk_cc)
            mods = []
            op = _oriented(defender_subunit)   # kept: the NOMINAL frontage span (_dc below) reads the starting formation's labels
            seen = set()
            _pc_refuse = PER_CELL and MB_REFUSE
            atk_sorted = sorted(set(attacker_cells)) if _pc_refuse else None
            if _pc_refuse:
                _dcols = [_dpos[cid][1] for cid in defender_ids]
                _dmin, _dmax = min(_dcols), max(_dcols)
                # F1 structural: envelopers = attacker cells wrapped BEYOND the defender's frontage span
                # (past either flank). Mirror-stable BY CONSTRUCTION — equal-width formations produce NO
                # wrappers, so a frontal/mirror clash incurs no envelopment penalty regardless of integer-
                # movement stagger. Also fixes the enveloper self-flank (F2): the wider side's narrower
                # enemy cannot wrap it, so an enveloper is never penalised for its own inward-rotated facing.
                # F3 (mirror fix): only a NOMINALLY WIDER attacker can wrap. Width = column SPAN (extent)
                # of the static oriented pattern, symmetric under A<->B — a true mirror has equal span ->
                # NO wrappers regardless of dynamic drift (mirror == refuse-off). SPAN not distinct-count, so
                # a gapped formation (GappedLine) is correctly "wide" by its reach.
                _dc = [t[3] for t in op]; _def_front = max(_dc) - min(_dc) + 1
                _ac = [t[3] for t in _oriented(attacker_subunit)]; _atk_front = max(_ac) - min(_ac) + 1
                if _atk_front > _def_front:
                    _wrappers = [a for a in atk_sorted if a[1] < _dmin or a[1] > _dmax]
                else:
                    _wrappers = []
                # full defender footprint, for vectorized depth resistance: reserves resist the wrap
                # measured along the WRAPPER'S approach vector, not the Y-column (Clausewitz reserves;
                # Jordan's geometric correction). Captured once per call.
                _def_cells = list(defender_subunit.cells())
                _atk_full = list(attacker_subunit.cells())   # full attacker footprint, for roll-up push-depth
            for cid in defender_ids:
                if cid in seen: continue
                seen.add(cid)
                d_pos = _dpos[cid]
                facing = defender_subunit.get_cell_facing(*cid)
                if _pc_refuse:
                    # Envelopment + refusal (fixing-force doctrine). A cell PINNED in front (attacker
                    # engaged adjacent in the front arc) cannot reorient; a flanker outside the cell's
                    # FOV cannot be seen. The cell REFUSES (turns to face -> no penalty) only if NOT
                    # pinned AND it can see the threat; otherwise the rear penalty lands. The threat is a
                    # STRUCTURAL wrapper (attacker beyond the defender frontage) in this cell's REAR.
                    pinned = False
                    for a in atk_sorted:
                        _z, _a = octagon_angle(a, d_pos, facing)
                        # (c) FOV blind arc GATES reaction: a threat in the rear blind arc cannot be perceived,
                        # so it cannot pin. Reuses FOV_HALF_DEG; no-op unless the facing model is enabled.
                        if MB_FACING_MODEL and MB_FACING_FOV_GATE and _a > FOV_HALF_DEG:
                            continue
                        if (((a[0]-d_pos[0])**2 + (a[1]-d_pos[1])**2) ** 0.5 <= MB_PIN_REACH
                                and _a < 45.0):  # [canonical: Jordan design — octagon zones; NOT in mass_battle_v30.md, which contains no octagon model (ED-MB-0041 verified: 0 occurrences)]
                            pinned = True; break
                    worst_mod = 0; worst_ang = 0.0; worst_pos = None
                    for a in _wrappers:
                        zone, ang = octagon_angle(a, d_pos, facing)
                        if zone == "RED" and MB_ENVELOP_MOD < worst_mod:
                            worst_mod = MB_ENVELOP_MOD; worst_ang = ang; worst_pos = a
                    if worst_mod < 0 and (not pinned) and worst_ang <= FOV_HALF_DEG:
                        worst_mod = 0   # refused: free to turn AND can see the threat
                    # A (atomized detached-flank / envelopment of a fixed unit): if no wider-line wrap
                    # fired, a cell whose SUBUNIT is fixed frontally by a separate body (fixed_by_other)
                    # with the attacker bearing on its flank/rear arc takes the zone penalty -- independent
                    # of attacker frontage-width. The detachment strikes the flank/rear of a fixed unit.
                    # [canonical: Cannae 216 BC; du Picq -- the unseen attack on a pinned line.]
                    if worst_mod == 0 and fixed_by_other and MB_FIXING_FLANK:
                        _fz, _fa = octagon_angle(atk_centroid, d_pos, facing)
                        if _fz in ("YELLOW", "RED") and ANGLE_DEF_MOD[_fz] < 0:
                            worst_mod = ANGLE_DEF_MOD[_fz]; worst_ang = _fa
                            worst_pos = min(attacker_cells,
                                            key=lambda a: (a[0]-d_pos[0])**2 + (a[1]-d_pos[1])**2)
                    if worst_mod < 0:
                        # depth resists the wrap, measured PARALLEL to the wrapper's approach (Jordan):
                        # a flank wrap is blunted by ROW depth, a rear wrap by FILE depth -- not the
                        # Y-column. A cell hit along X no longer draws spurious support from y-1.
                        _cd = _support_along_vector(d_pos, worst_pos, _def_cells)
                        worst_mod *= 1.0 / (1.0 + MB_ENVELOP_DEPTH_RESIST * max(0.0, _cd - 1.0))
                    # pocket / gap-trap: only where the WRAP did not already fire (worst_mod==0). The gap-
                    # flanking maniples sit WITHIN the defender's span (not wrappers), so a cell trapped level
                    # between them gets the pocket; a Horseshoe's concave wings are BEYOND the span (wrappers),
                    # so those cells take the depth-scaled wrap instead — no double-count. Enemy level on BOTH
                    # lateral sides; not refusable. Mirror-safe (parallel lines never put enemies beside on both).
                    if worst_mod == 0:
                        _hl = _hr = False
                        for a in atk_sorted:
                            if abs(a[0] - d_pos[0]) <= 0.5:
                                _dcol = a[1] - d_pos[1]
                                if -MB_POCKET_REACH <= _dcol < 0: _hl = True
                                elif 0 < _dcol <= MB_POCKET_REACH: _hr = True
                        if _hl and _hr:
                            worst_mod = MB_POCKET_MOD
                    # oblique-offense roll-up: fires only where neither wrap nor pocket fired, and the
                    # cell is actually in contact. Depth is measured PARALLEL to the contact vector for
                    # both sides (Jordan); if the nearest attacker's local push-depth out-masses our
                    # supporting depth past the margin, the local concentration rolls the cell up
                    # (Leuthen deep wing vs thin wing). A recessed/refused cell with no attacker in
                    # contact is NOT rolled up -- protects a deliberately thin Cannae centre.
                    if worst_mod == 0:
                        _cols = [c for (_r, c) in _def_cells]
                        _cmn = min(_cols); _cmx = max(_cols)
                        _is_wing = ((d_pos[1] - _cmn) <= MB_ROLLUP_FLANK_REACH
                                    or (_cmx - d_pos[1]) <= MB_ROLLUP_FLANK_REACH)
                        _na = None; _nd = 1e9
                        if _is_wing:
                            for a in atk_sorted:
                                _dd = ((a[0] - d_pos[0]) ** 2 + (a[1] - d_pos[1]) ** 2) ** 0.5
                                if _dd < _nd:
                                    _nd = _dd; _na = a
                        if _na is not None and _nd <= MB_ROLLUP_REACH:
                            _ds = _support_along_vector(d_pos, _na, _def_cells)
                            _ap = _support_along_vector(_na, d_pos, _atk_full)
                            _excess = _ap - _ds
                            if _excess > MB_ROLLUP_MARGIN and _ds >= MB_ROLLUP_MIN_DEPTH:
                                worst_mod = max(MB_ROLLUP_CAP,
                                                -MB_ROLLUP_PER_RANK * (_excess - MB_ROLLUP_MARGIN))
                    mods.append(worst_mod)
                else:
                    zone, _ = octagon_angle(atk_centroid, d_pos, facing)
                    mods.append(ANGLE_DEF_MOD[zone])
            return sum(mods) / len(mods) if mods else 0

        # [ED-MB-0018, Jordan 2026-07-22] The OCTAGON = a DAMAGE-RECEIVED MULTIPLIER, not a dice penalty.
        # This computes the pure per-cell FACING ARC that feeds that multiplier -- SEPARATE from
        # `_per_cell_angle_mod` above (which bundles the wrapper/pocket/roll-up tactical POOL penalties of
        # the legacy paradigm Jordan is replacing). Three Jordan requirements are modelled here:
        #   (1) arc = damage multiplier: front GREEN 0, flank YELLOW -1, rear RED -2 -> mult 1.0/1.5/2.0.
        #   (2) reaction is NOT instantaneous: a cell hit outside its front arc keeps its EXPOSED facing
        #       (penalty stands) until it has had FACING_REACTION_TICKS to wheel -- and only if it can SEE
        #       the threat (within FOV) and is not pinned frontally. A REAR strike (in the blind arc) is
        #       never seen -> the cell never turns -> the 2x lands for the whole engagement (the surprise
        #       rear attack). The per-cell reaction clock persists on the subunit across ticks.
        #   (3) multi-side compounding is applied by the CALLER (eng_counts>=2 -> *(1+MULTI_SIDE_SHOCK)):
        #       orderly rank-relief collapses when hit from >=2 sides -- worse than a mere halving.
        # Uses the LOCAL attacker centroid (attacker cells within OCTAGON_LOCAL_REACH of each defender
        # cell; global fallback) so a wing cell of a WIDE line in a head-on clash stays GREEN instead of
        # reading the whole enemy line's centre as an oblique (flank) bearing -- verified front->1.00x,
        # rear->2.00x exactly. [canonical: Jordan design -- octagon damage multiplier; du Picq flank/rear
        # lethality + reaction time under surprise]
        def _octagon_cell_mods(defender_subunit, defender_cells, attacker_subunit, attacker_cells):
            """[ED-MB-0040] THE single owner of the per-cell octagon arc (Jordan: "each cell has its own
            octagon facing"). `defender_cells` / `attacker_cells` are the two sides' contact cell ids, read at their live float
            positions. Returns {cell id: arc_mod} — 0 (GREEN/front) .. -2 (RED/rear) per ANGLE_DEF_MOD,
            each cell judged against ITS OWN facing, its own local attacker centroid, its own pin/FOV state and
            its own reaction clock. The subunit scalar (`a_arc`/`b_arc` at the call site) is the troop-blind
            MEAN of this map; MB_CELL_DAMAGE reads the map itself so casualties land on the cells that are actually
            exposed instead of being averaged into one subunit scalar and smeared back uniformly."""
            if not defender_cells or not attacker_cells:
                return {}
            _apos = attacker_subunit.cell_positions()
            atk = [_apos[c] for c in sorted(set(attacker_cells)) if c in _apos]
            _dpos = defender_subunit.cell_positions()
            if not atk:
                return {}
            _rs = getattr(defender_subunit, '_react_since', None)
            if _rs is None:
                _rs = {}; defender_subunit._react_since = _rs
            mods = {}
            seen = set()
            for cid in defender_cells:
                if cid in seen or cid not in _dpos:
                    continue
                seen.add(cid)
                d_pos = _dpos[cid]
                facing = defender_subunit.get_cell_facing(*cid)
                near = [a for a in atk
                        if (a[0]-d_pos[0])**2 + (a[1]-d_pos[1])**2 <= OCTAGON_LOCAL_REACH ** 2]
                if not near:
                    near = atk
                lc = (sum(r for r, c in near) / len(near), sum(c for r, c in near) / len(near))
                zone, ang = octagon_angle(lc, d_pos, facing)
                m = ANGLE_DEF_MOD[zone]
                _rk = cid
                _clear = True   # clear this cell's reaction clock unless it is actively counting toward a wheel
                if m < 0:
                    # frontally pinned? an attacker in the front arc within reach holds the cell so it
                    # cannot wheel to face the flank/rear threat (the fixing-force half of envelopment).
                    pinned = False
                    for a in atk:
                        _z2, _a2 = octagon_angle(a, d_pos, facing)
                        # [canonical: Jordan design — octagon zones; NOT in mass_battle_v30.md, which contains no octagon model (ED-MB-0041 verified: 0 occurrences)]
                        if (_a2 < 45.0
                                and (a[0]-d_pos[0])**2 + (a[1]-d_pos[1])**2 <= MB_PIN_REACH ** 2):
                            pinned = True; break
                    can_react = (ang <= FOV_HALF_DEG) and (not pinned)   # must SEE it AND be free to turn
                    if can_react:
                        if FACING_REACTION_TICKS <= 0:
                            m = 0                       # reaction delay disabled -> instant face
                        elif t is None:
                            pass                        # [ED-MB-0018 fix, arc-critic A4] no tick context -> cannot
                            #                             time the wheel -> penalty STANDS (was: instant-face footgun
                            #                             that silently zeroed every flank/side penalty on a t=None call)
                        else:
                            # [ED-MB-0018 fix, reaction-critic R1/R2] Frame-INDEPENDENT consecutive-tick counter,
                            # idempotent within a tick. Stored as (last_tick, count): survives run_battle's per-turn
                            # `t` restart (a continuous multi-turn flank keeps accumulating -- no absolute-tick
                            # arithmetic, which previously left a cell "stuck" penalized when t reset below its
                            # stamp), and a cell struck in >=2 pairs in ONE tick advances the counter ONCE (same
                            # `t` -> no double-count, which previously made a 2-sided cell's wheel order-dependent).
                            # The clock is RESET at engagement boundaries (reset_positions / reset_morale_between_
                            # battles) so it never leaks a stale stamp into a later, asymmetric re-engagement.
                            _prev = _rs.get(_rk)
                            if _prev is None or _prev[0] != t:
                                _cnt = (0 if _prev is None else _prev[1]) + 1
                                _rs[_rk] = (t, _cnt)
                            else:
                                _cnt = _prev[1]
                            _clear = False              # actively counting toward the wheel -> keep the clock
                            if _cnt >= FACING_REACTION_TICKS:
                                m = 0                   # reaction window elapsed -> wheeled to face -> penalty drops
                    # else (rear/blind or pinned): never wheels -> full penalty persists; clock cleared below
                if _clear:
                    _rs.pop(_rk, None)   # faced/green, rear/blind/pinned, or no-tick -> not counting -> reset clock
                mods[cid] = m
            return mods

        a_fixed_other = bool(_front_fixers.get(id(atom_a), set()) - {id(atom_b)})
        b_fixed_other = bool(_front_fixers.get(id(atom_b), set()) - {id(atom_a)})
        a_angle_mod = _per_cell_angle_mod(atom_a, list(set(p["a_cells"])),
                                           list(set(p["b_cells"])), atom_b, a_fixed_other)
        b_angle_mod = _per_cell_angle_mod(atom_b, list(set(p["b_cells"])),
                                           list(set(p["a_cells"])), atom_a, b_fixed_other)
        # [B19.63, MBA-06 step 2] A contact's first tick: the charge is read once (its situation and matchup row); a row that makes the charger
        # draw its will check ends the tick here for a Failure (no contact, the charger halts), and the row's first-tick exposure and levels
        # enter the contact draw below.
        reads = _pair_reads(p, unit_a, unit_b, t)
        charge = charge_of(reads, t)
        if charge is not None and not charge_closes(charge, p, t):
            continue
        if STAND['arm'] == 'on':   # [B19.54] the stand draw's charge and flank/rear sites; at `off` the pair reads as it did
            stand_sites(reads, t, charge, getattr(unit_a, '_bout', 0))
        _pair_a, _pair_b, _sh_a, _sh_b = resolve_melee_pair(
            p, atom_a, atom_b, unit_a, unit_b, a_angle_mod, b_angle_mod, a_fixed_other, b_fixed_other, eng_counts, _atom_sides,
            _octagon_cell_mods, cell_dmg_a, cell_dmg_b, t, first_tick=_first_tick(charge, p))
        dmg_a += _pair_a
        dmg_b += _pair_b
        # A broken unit raises no envelopment shock: only a unit still standing does. Its stand draws (`stand_sites`) are not touched here.
        if _sh_a and not atom_b.routed: shocked_a = True
        if _sh_b and not atom_a.routed: shocked_b = True
    return {"dmg_a": dmg_a, "dmg_b": dmg_b, "engagements": len(pairs),
            "cell_dmg_a": cell_dmg_a, "cell_dmg_b": cell_dmg_b,
            "shocked_a": shocked_a, "shocked_b": shocked_b}

def resolve_engagements_cascading(unit_a, unit_b, pairs, t=None):
    """F-iii: cascading sub-phase resolution with facing rotation.
    [canonical: Jordan handoff §(3)]

    Contacts sorted by attacker depth (tip first). Each sub-phase resolves
    one depth group, then rotates engaged cells' facings toward their attacker.
    Later sub-phases see FLANK/REAR angles on already-rotated cells.
    Effect requires tight formation (TIP_SUPPORT_GAP=1 or 2) so multiple
    Arrowhead rows are simultaneously adjacent to Line cells.
    t: current battle tick, threaded to resolve_engagements for the brace-setup-delay gate. [ED-1095]"""
    # [the pair rule's edit 4, B19.12] Count, per side, the pairs each contact cell is in ONCE on the FULL tick's pairs, before any
    # cascading sub-phase split below: a cell in a pair of an early sub-phase and a pair of a later one is in two pairs this tick.
    _cell_shares(pairs)
    # Compute the multi-side face set AND the per-atom engagement count ONCE on the FULL tick's pairs (exactly
    # as the cell shares are), then thread them into every sub-phase's resolve_engagements: a depth-group split
    # would feed each sub-call only its group's pairs, so an encircled body would show 1 face / 1 engagement
    # per call and the multi-side shock + encirclement penalty would never fire.
    full_sides = _compute_atom_sides(pairs) if MB_OCTAGON_DMG else {}
    full_eng = count_engagements_per_atom(pairs)
    full_fixers = _compute_front_fixers(pairs)   # [ED-MB-0041 Tier-2] full-tick scope, not per-group
    _expire_charger_latches(unit_a, unit_b, pairs)   # [ED-MB-0041 Tier-2] see the latch note in resolve_engagements
    if not CASCADING_ENABLED:
        return resolve_engagements(unit_a, unit_b, pairs, t=t,
                                   eng_counts=full_eng, atom_sides=full_sides,
                                   front_fixers=full_fixers)

    total_dmg_a = total_dmg_b = 0
    total_cell_a, total_cell_b = {}, {}   # [ED-MB-0040] per-cell damage merged across sub-phases
    # [ED-MB-0075 option (2)] OR-accumulated across every sub-phase — a unit flagged shocked in ANY
    # sub-phase this tick stays shocked for the tick, mirroring total_dmg_a/total_dmg_b's own summing.
    shocked_a_any = shocked_b_any = False
    resolved_keys = set()

    # Sort by attacker depth; group into sub-phases by proximity (1-row buckets)
    keyed = sorted(((_cascade_depth_key(p), p) for p in pairs), key=lambda kp: kp[0])
    sorted_pairs = [p for _k, p in keyed]
    if not sorted_pairs:
        return {"dmg_a": 0, "dmg_b": 0, "engagements": 0, "cell_dmg_a": {}, "cell_dmg_b": {},
                "truncated_groups": 0, "truncated_pairs": 0, "truncated_troops": 0.0,
                "n_groups": 0, "shocked_a": False, "shocked_b": False}

    groups = []
    cur_group = [sorted_pairs[0]]
    cur_depth = keyed[0][0]
    for d, p in keyed[1:]:
        if abs(d - cur_depth) <= 1:
            cur_group.append(p)
        else:
            groups.append(cur_group)
            cur_group = [p]
            cur_depth = d
    groups.append(cur_group)

    total_engagements = 0
    # [ED-MB-0048 / plan-v2 A3] Engagement groups past MAX_SUB_PHASES deal zero damage that tick; the
    # truncation is recorded in the result dict (`truncated_*`) so it is visible without a bespoke probe.
    # Truncation drops the DEEPEST-sorted groups (`sorted_pairs` is ordered by `_cascade_depth_key`, tip
    # first), so its bias is systematic against deep formations; engaged-troop WEIGHT (from
    # `_pair_engaged_troops`, the single owner of "troops actually in contact plus depth-weighted support")
    # expresses that where a count of ticks-that-truncated cannot. No RNG draws, no writes to engine state.
    # `n_groups` is the control: carried against the bound MAX_SUB_PHASES it turns "0 truncations" into a
    # headroom reading. MAX_SUB_PHASES itself is CALIBRATED-DEBT (config.py:106).
    truncated_groups = 0
    truncated_pairs = 0
    truncated_troops = 0.0
    n_groups = len(groups)
    for sub_idx, group in enumerate(groups):
        if sub_idx >= MAX_SUB_PHASES:
            for _dropped in groups[sub_idx:]:
                truncated_groups += 1
                for _p in _dropped:
                    # Same already-resolved filter the live path applies, so a pair that a
                    # previous sub-phase already resolved is not double-counted as "dropped".
                    if (id(_p["atom_a"]), id(_p["atom_b"])) in resolved_keys:
                        continue
                    truncated_pairs += 1
                    truncated_troops += (_pair_engaged_troops(_p["atom_a"], _p["a_cells"], _p["atom_b"], _p["b_cells"])
                                         + _pair_engaged_troops(_p["atom_b"], _p["b_cells"], _p["atom_a"], _p["a_cells"]))
            break
        active = [p for p in group
                  if (id(p["atom_a"]), id(p["atom_b"])) not in resolved_keys]
        if not active:
            continue
        result = resolve_engagements(unit_a, unit_b, active, t=t,
                                     eng_counts=full_eng, atom_sides=full_sides,
                                     front_fixers=full_fixers)
        total_dmg_a += result["dmg_a"]
        total_dmg_b += result["dmg_b"]
        total_engagements += result["engagements"]
        shocked_a_any = shocked_a_any or result.get("shocked_a", False)
        shocked_b_any = shocked_b_any or result.get("shocked_b", False)
        if MB_CELL_DAMAGE:   # [ED-MB-0040] accumulate this sub-phase's cellular placement
            _merge_cell_damage(total_cell_a, result.get("cell_dmg_a", {}))
            _merge_cell_damage(total_cell_b, result.get("cell_dmg_b", {}))
        for p in active:
            resolved_keys.add((id(p["atom_a"]), id(p["atom_b"])))
            # Engaged cells turn toward their opponents via the live `cell_facing_vec` slew in _node_advance
            # (MB_FACING_ATTENTION), which is what the octagon reads.

    return {"dmg_a": total_dmg_a, "dmg_b": total_dmg_b, "engagements": total_engagements,
            "cell_dmg_a": total_cell_a, "cell_dmg_b": total_cell_b,
            "truncated_groups": truncated_groups, "truncated_pairs": truncated_pairs,
            "truncated_troops": truncated_troops, "n_groups": n_groups,
            "shocked_a": shocked_a_any, "shocked_b": shocked_b_any}

# ─── VOLLEY (Phase 2 — ranged fire at distance): `core/volley.py`, imported above (B19.10) ──

# ─── WORKBENCH TRACE SNAPSHOTS (read-only; gated by tracing_on(), zero cost when tracing is off) ──
# [tick-by-tick visualizer, Jordan directive 2026-07-01] Extends the existing observe-only trace seam
# (resolution.tracing()/trace_event, a scoped buffer) with a spatial 'positions' event per tick. Uses
# atom.cells() zipped against _oriented(atom)'s stable (orig_r,orig_c) ids — both iterate in the
# SAME order (cells() is itself built by iterating _oriented(self)), so this is a correct pairing on BOTH
# the integer-grid and coordinate-field paths. Callers gate on tracing_on()
# so this construction (and its cost) is skipped entirely for every normal battle run.
def _cell_snapshot(atom):
    cells = []
    for cid, pos in zip(atom.cell_ids(), atom.cells()):
        fr, fc = atom.get_cell_facing(*cid)
        cells.append({'id': list(cid), 'pos': [pos[0], pos[1]],
                       'troops': round(atom.cell_troops.get(cid, 0.0), 1),
                       'facing': [fr, fc], 'halted': cid in atom.halted_cells})
    return cells

def _subunit_snapshot(atom):
    return {'shape': atom.shape, 'troop_type': atom.troop_type, 'unit_type': atom.unit_type,
            'role': atom.role, 'instructions': list(atom.instructions),
            'routed': atom.routed, 'broken': atom.disordered, 'stance': atom.stance,
            'cells': _cell_snapshot(atom)}

def _unit_snapshot(unit):
    return {'name': unit.name, 'faction': unit.faction,
            'hp': round(unit.hp, 1), 'hp_max': unit.hp_max,
            'morale': unit.morale, 'discipline': unit.discipline, 'stance': unit.stance,
            'routed': unit.routed, 'broken': unit.disordered,
            'subunits': [_subunit_snapshot(a) for a in unit.units]}


# ─── [ED-MB-0052 / plan-v2 §5 C1] PER-PHASE CASUALTY ATTRIBUTION ─────────────
# Every hp loss is tagged with WHERE it came from and WHEN. This is load-bearing, not decoration:
# it is the only way to measure §0's inverted causal shape — the engine kills the loser and THEN
# breaks him, where history breaks him and then kills him — and the only way to check that a change
# advertised as a no-op (A2's sigma snap, B1c's re-key) really is one, per source rather than in aggregate.
#
# BINDING RULES for anything on this seam, and each one is checked rather than promised:
#   * ZERO RNG draws and NO float writes to engine state. This function reads two numbers the caller
#     already has and appends a dict. It cannot perturb what it observes.
#   * `trace_event` is a no-op when tracing is off, so with tracing off the engine is byte-identical.
#   * INSTRUMENTING MUST NEVER RESTRUCTURE THE INSTRUMENTED. The damage sites keep their existing
#     arithmetic and ordering exactly; attribution is observed AROUND each assignment (before/after),
#     never by routing the assignment through a new owner, which would change float ordering.
#
# `delta` is the ACTUAL hp movement including the `max(0, …)` clamp, not the nominal damage — the
# two differ on the killing blow, and conservation must be stated in the quantity that actually
# moved or it fails on every battle that ends in annihilation.
def attribute_hp_loss(unit, before, after, source, t=None, phase=None):
    """Record one attributed hp loss. Pure observation; no-op when tracing is off."""
    if not tracing_on():
        return
    delta = before - after
    if delta == 0:
        return
    trace_event('casualty', unit=getattr(unit, 'name', '?'),
                faction=getattr(unit, 'faction', '?'),
                source=source, t=t, phase=phase,
                before=before, after=after, delta=delta)


def _is_moving_atom(atom):
    """An atom is included in this tick's advance_cells pass if it has a target, is actively screening as an
    unengaged escort, OR is marching an unfinished route.

    The route case is gated on the node path being active (`hasattr(atom, '_node_anchor')`): on the
    legacy-lattice arm (MB_NODE_COHESION=0) advance_cells' per-cell loop has no route steering and would
    march a route-only atom full-speed along advance_dir forever. On the node path, _resolve_route_goal
    (via _resolve_maneuver_goal <- _node_advance) consumes the route as a real steering goal.

    A single named predicate so the gate lives once and a unit test can call it directly."""
    return bool(atom.target_atom or (atom.escort_of is not None and not atom._escort_engaged)
                or (atom._route_idx < len(atom.route) and hasattr(atom, '_node_anchor')))


from modules.mass_battle.battle_loop import run_battle  # the name is re-exported here

# ─── BETWEEN-TURN CONSTANTS (D-1, D-9) ──────────────────────────────────────
# The multi-turn loops that read these live in systems/mass_battle/sim/multi.py (workbench code), which reads
# them from this namespace at call time; nothing in the season path reads them.
# [canonical: Jordan direction — "we have a bunch of turns throughout the mass
#  battle system. 5 turns in a row attacking. limit of 3 phases per engagement"]

# Between-turn recovery rules (D-9):
# [ASSUMPTION: between-turn recovery constants are tuning parameters —
#  basis: no canonical source specifies inter-turn recovery rates]
# [canonical: params/mass_combat.md §PP-712 — "Discipline persists between battles"]
# (the stamina a lull returns is `fatigue.lull_recover` in `references/troops.yaml`, read by `between_turn_recovery` below)
BETWEEN_TURN_MORALE_RECOVERY = 0    # morale does NOT recover between turns
# HP does NOT recover between turns (casualties are permanent within a battle)
# Discipline persists (canonical PP-712)
# [canonical: designs/provincial/mass_battle_v30.md §A.4 — "Morale reset between battles"]


def between_turn_recovery(unit):
    """Apply between-turn state changes: THE LULL'S RECOVERY (B19.22), the one owner. `massbattle._run_and_grade` calls it on each army
    between two bouts of a field; `systems/mass_battle/sim/multi.py` (the workbench's multi-turn loop) re-exports it, so the oracle
    and the game run one rule (it lived there until B19.22, which `modules/` cannot import). Every
    column block, rested or not, gains `fatigue.lull_recover` of stamina (`references/troops.yaml`), to the cap `STAMINA_MAX`; volleys are resupplied; morale recovers by
    `BETWEEN_TURN_MORALE_RECOVERY` (0 shipped); a yielding body that has rallied returns to the line. A routed or disordered body
    recovers nothing else. Troops are never restored (casualties are permanent within a battle).
    The obedience clocks (`Unit._order_due`, `Unit._obey_block`) are ticks of the bout that set them and `t` restarts each bout, so the lull
    clears both on every atom (`_order_idx` keeps the queue's place: an order held over the lull is drawn afresh next bout).
    [canonical: params/mass_combat.md §PP-712 — discipline persists]"""
    for atom in unit.units:
        atom._order_due = 0
        atom._obey_block = 0
    if unit.routed or unit.disordered:
        return
    for b in (unit.col_grid or ()):   # the one stamina ledger (`_ColBlock.stamina`); None on the PER_CELL-off arm
        b.stamina = min(float(STAMINA_MAX), b.stamina + _troop_table.fatigue()['lull_recover'] / carry_fatigue(unit, b))   # men loaded beyond their strength rest more slowly
    for atom in unit.units:
        # [A6, ED-MB-0067 Part A] Resupply at the between-turn lull. Per-subunit (Unit.resupply_volleys,
        # capped at MB_VOLLEYS_START): not singled out by troop type (a melee atom's volleys count is simply never read -- see fire()'s own
        # unit_type=='ranged' gate).
        if MB_AMMO_ENABLED:
            atom.resupply_volleys(MB_VOLLEYS_RESUPPLY)
    # [ED-MB-0042 sweep] Deliberately a BARE write, not unit.set_morale. Recovery is a bounded INCREMENT,
    # not an absolute statement about the body — and once cells own the state this pool is STALE (erosion
    # goes to the cells and never updates it), so broadcasting it downward would RE-INFLATE damaged cells
    # to the pool's old value. The pool is kept current here for the unseeded path, which still reads it.
    unit.morale = min(unit.morale_start, unit.morale + BETWEEN_TURN_MORALE_RECOVERY)
    for atom in unit.units:        # per-subunit Morale recovery (own-Morale units; inert at RECOVERY=0)
        # [ED-MB-0058, resolving ED-MB-0046] ONE owner, both ownership kinds: `pull_morale`, the RELATIVE
        # owner. Recovery is a bounded INCREMENT, so it must not go through `set_morale` (the ABSOLUTE writer,
        # which sets EVERY cell to one value and would flatten per-cell morale divergence to the mean at every
        # turn boundary). `pull_morale` caps against `eff_morale_start`, derives ONE shift from the aggregate
        # and applies that same shift to every cell, so the body recovers by the right amount and the divergence
        # between its cells survives. Unseeded it reduces to `min(eff_morale_start, eff_morale + R)` written to
        # the scalar.
        #
        # The `or atom.cell_morale` keeps an inheriting-but-cellular body in scope; a body that is NEITHER stays
        # out of it — the unit-pool line above is that body's recovery, and calling `pull_morale` for it would
        # write the unit pool once per subunit and compound the increment.
        if atom.morale is not None or atom.cell_morale:
            atom.pull_morale(BETWEEN_TURN_MORALE_RECOVERY)
    # [ED-MB-0024, DG-2 §2.4 RALLY exit] The between-turn boundary IS the lull (units have disengaged for
    # the turn break -> no active engaged pair). A yielding subunit whose morale has recovered above
    # YIELD_RALLY_MORALE_FRAC of its start reverts to normal combat/stance ("gave ground, pressure
    # relieved, reformed"). Gated OFF -> inert. `pocketed` is cleared alongside (fresh next engagement).
    if MB_YIELD_RALLY:
        for atom in unit.units:
            if atom.yielding and not atom.routed and not atom.disordered:
                if atom.eff_morale >= YIELD_RALLY_MORALE_FRAC * atom.eff_morale_start:
                    atom.yielding = False
                    atom.pocketed = False


# ─── THE STAND (B19.54, 26_MASS_BATTLE_rout_pursuit_and_giving_ground section 1) ─────────────────────────────────────────────────
# What breaks a unit at once, whatever its losses: a draw of its Discipline pool against `STAND['obstacle']` (`references/troops.yaml: stand`), on the one
# sampler and the one ladder. Behind `STAND['arm']`: at `off` no site below runs and a field reads as it did (the casualty band alone breaks a unit).
FOOT_PACE = 1   # [ASSUMPTION: a charge is a closing speed above base pace, base pace being the foot march of a cell a tick (`advance_cells`' `base`) -- basis: `_momentum_speed` reads cells a tick; reversible: this line]
Shock = namedtuple('Shock', 'kind tick arc horse size src', defaults=(0.0, -1))   # `kind` charge | arc | fall | feint (B20.10: the bait's own draw, no term of a shock); `tick`; the struck `arc` front | flank | rear; `horse` the charger is mounted; `size` the charge's moral shock in skill steps (B19.63; 0 for a charge with no matchup row); `src` the charger's slot in its army (-1 for a shock with no charger), so two chargers on one struck unit in a tick draw apart
STAND_STANDS, STAND_GIVES_GROUND, STAND_BREAKS = 'stands', 'gives_ground', 'breaks'


_ZONE_OF_ARC = {'front': 'GREEN', 'flank': 'YELLOW', 'rear': 'RED'}   # `_arc_of`'s names read as the octagon zones `situation_of` takes


_ABEAM_DEG = 90.0   # [canonical: geometry.octagon_angle: the rear hemisphere begins at 90 degrees, ED-MB-0018 octagon arc partition]
_ARC_ABEAM_TOL_DEG = 0.01   # [JUSTIFIED: float drift of the contact means is ~5e-5 of a pitch (above units._BODY_TOL, 1e-9); at the contact distances of one to two pitches that is under 0.003 degrees]
_ARC_COINCIDENT = 1e-6       # [JUSTIFIED: a thousand times units._BODY_TOL (1e-9), far below the 5e-5 drift: two means this close have no bearing]


def _stands_ahead(at, by, facing):
    """Sides are judged by place (decision A, question 8): whoever stands half a cell or more ahead of `at` along `facing` is in front of it,
    whatever the angle of the bearing."""
    return _ahead(at, by, facing) >= CELL_RADIUS


def _contact_face(dfd, atk, dfd_cells, atk_cells):
    """The face of `dfd` that `atk` strikes, in the struck body's frame: `F` front, `L` or `R` its two flanks, `B` rear. The reader of a
    contact's face for the arc (`_arc_of`) and for the face count (`_compute_atom_sides`); `_compute_front_fixers` reads whole-body centroids and is a separate reader."""
    at, by = dfd.mean_position(dfd_cells), atk.mean_position(atk_cells)
    if at is None or by is None or dfd.cur_troops <= 0 or fmath.hypot(by[0] - at[0], by[1] - at[1]) < _ARC_COINCIDENT:
        return 'F'   # no bearing (the two contact means coincide): nothing is struck from a side
    front = dfd.front()
    zone, angle = octagon_angle(by, at, front)
    if zone == 'GREEN' or _stands_ahead(at, by, front):
        return 'F'
    # The rear is behind: past abeam AND at least half a cell back along the front. A striker level with the end of the files is on a
    # flank, though a wheel of a few degrees puts its bearing past 90 (A3's half-cell, ED-MB-0166, for the rear alone).
    behind = -(front[0] * (by[0] - at[0]) + front[1] * (by[1] - at[1])) / fmath.hypot(front[0], front[1])
    if zone == 'RED' and angle >= _ABEAM_DEG + _ARC_ABEAM_TOL_DEG and behind >= CELL_RADIUS:
        return 'B'
    return 'L' if front[0] * (by[1] - at[1]) - front[1] * (by[0] - at[0]) > 0 else 'R'


_ARC_OF_FACE = {'F': 'front', 'L': 'flank', 'R': 'flank', 'B': 'rear'}


def _arc_of(dfd, atk, dfd_cells, atk_cells):
    """The arc `dfd` is struck on by `atk` ("the grid is nominal", Jordan): the octagon zone (`geometry.octagon_angle`, the one owner of the
    45 and 90 degree bounds) of the bearing from the struck unit's contact cells to the attacker's contact cells (the mean live float position
    of each side's cells in this contact), against the struck unit's front as its block is laid out (`Unit.front`: its starting front turned
    by its wheel). It reads one direction per contact, at the place the two bodies meet, so a corner met across the struck unit's front rank
    is struck in front though the bearing between the two whole bodies is oblique, and a flank or a rear is the end of its files or its back,
    wherever its men happen to be looking (the per-man arc of the damage is `_octagon_cell_mods`', on each cell's facing)."""
    return _ARC_OF_FACE[_contact_face(dfd, atk, dfd_cells, atk_cells)]


def _pole_arm(atom):
    """Whether the unit's troop row carries a pole or pike arm (the matchup class `troop_class`); a type with no row does not."""
    try:
        return _troop_table.troop_class(atom.troop_type, atom.in_hand) in ('foot_pole', 'foot_pike')
    except KeyError:
        return False


def _reserve_behind(unit, atom):
    """A held reserve of its own army (the `reserve` instruction), not yet broken, behind the unit along its line of advance and within one order's reach."""
    row, col = atom.centroid()
    for other in unit.units:
        if other is atom or other.routed or 'reserve' not in other.instructions:
            continue
        r, c = other.centroid()
        if (r - row) * atom.advance_dir < 0 and fmath.hypot(r - row, c - col) <= ORDER_OBEY['reach']:   # [ASSUMPTION: "within reach" is the reach of one order, `ORDER_OBEY['reach']`, the one reach the field has at the stated scale; reversible: this line]
            return True
    return False


def _gives_ground_as_ordered(atom):
    """Whether `atom` is giving ground because it was told to (ED-MB-0168): an order set it yielding (`contact._apply_order` marks it), it still has
    the Discipline to yield, it has room (`pocketed` is an enemy behind or the field's edge) and no stand roll has driven half its men."""
    return bool(getattr(atom, '_yield_ordered', False)) and atom.yield_active and not atom.pocketed


def stand_draw(unit, atom, shock, cell):
    """`stands`, `gives_ground` or `breaks` for ONE CELL `cell` of `atom`, a unit of the army `unit`, struck as `shock` says (26_MASS_BATTLE section 1;
    ED-MB-0167: each cell rolls individually, no one roll decides for a body). A roll of the unit's Discipline pool against `base` plus the
    `STAND['obstacle']` terms that hold for that cell, graded on `degree_from_net`: Success or better stands, Partial gives ground, Failure breaks.
    Keyed on (the field's key, bout, tick, army, unit, kind, cell) and purpose `stand` (A-30), so no other draw moves it. It changes nothing;
    `stand_cells` is what applies the results."""
    terms = STAND['obstacle']
    braced = _subunit_braced(atom, shock.tick)
    pole = _pole_arm(atom)
    charge = shock.kind == 'charge'
    # a cell that gives ground as ordered is not being beaten: a charge on its front carries no `base`, only what the charger and its own state add
    ordered = charge and shock.arc == 'front' and _gives_ground_as_ordered(atom)
    obstacle = 0 if ordered or shock.kind in ('panic', 'strain') else terms['base']   # panic and strain carry only what presses the cell and what steadies it
    if charge or shock.kind in ('panic', 'strain'):
        obstacle += shock.size   # the charge's moral shock: the matchup row's `stand` over the wall's preparedness (`_charge_size`); or, for panic, the cell's own reading of the breaks beside it (`stand_spread`)
    if charge and shock.horse and not braced and not pole:
        obstacle += terms['charged_by_horse_unbraced']
    if charge and shock.arc == 'front' and (braced or ('hold' in atom.instructions and pole)):
        obstacle += terms['braced_against_front_charge']
    if shock.arc == 'flank':
        obstacle += terms['struck_flank']
    elif shock.arc == 'rear':
        obstacle += terms['struck_rear']
    morale = atom.cell_morale.get(cell, atom.eff_morale) if atom.cell_morale else atom.eff_morale   # the cell's own, where it has one
    if atom.eff_morale_start and morale < 0.5 * atom.eff_morale_start and shock.kind != 'feint':   # a feint's bait is in an army that has routed, so its morale is nothing: the draw reads its Discipline against `base` (B20.10)
        obstacle += terms['shaken']
    if atom.reforming:   # it is changing the weapon in its hands this tick (`Unit.rearm`)
        obstacle += terms['reforming']
    if _reserve_behind(unit, atom):
        obstacle += terms['reserve_behind']
    if ordered and obstacle <= 0:
        return STAND_STANDS   # nothing presses it beyond the step back it was told to take: it is asked nothing
    slot = slot_of(unit, atom)
    key = _draw.H2(rngsource.get().key, f"stand|{getattr(unit, '_bout', 0)}|{shock.tick}|{unit.faction}|{unit.name}|{slot}|{shock.kind}|{shock.src}|{cell[0]},{cell[1]}")
    net = roll_net_continuous(pool_of(atom.eff_discipline, 0.0, 0.0, 1), rng=_draw.seeded(key))
    band = degree_from_net(net, obstacle)
    if band in (Degree.OVERWHELMING, Degree.SUCCESS):
        return STAND_STANDS
    return STAND_GIVES_GROUND if band is Degree.PARTIAL else STAND_BREAKS


def _standing_cells(atom):
    """The cells of `atom` that can be asked to stand: those with men in them that have not broken."""
    return [c for c, men in atom.cell_troops.items() if men > 0 and not atom.cell_broken(c)]


def _beside(a, b):
    """Two live positions are neighbours: within `ADJACENT_FILE`, the neighbourhood `percell` calls the file next to a cell."""
    return fmath.hypot(a[0] - b[0], a[1] - b[1]) < ADJACENT_FILE


def _ahead(a, b, facing):
    """How far `b` lies ahead of `a` along `facing` (negative: behind)."""
    return ((b[0] - a[0]) * facing[0] + (b[1] - a[1]) * facing[1]) / (fmath.hypot(facing[0], facing[1]) or 1.0)


def stand_spread(unit, t, wave=-1):
    """Panic runs cell to cell (ED-MB-0168; ED-MB-0167: each cell rolls for itself), across every unit of the army `unit`: a panicked cell shakes the
    cells beside it whichever unit they belong to, and a steady neighbour of any unit steadies them. Every standing cell beside a cell that has broken
    (or whose body has routed) since the last call rolls to stand, one ring a call -- one a tick on the field -- so a break travels as a wave. Its
    obstacle is the terms of its own state (`stand_draw`), plus `panic` (the one spread number, `references/troops.yaml`) x the share of the cells
    beside it that are panicked; an unbroken neighbour behind it adds `reserve_behind` (support behind);
    its own strain (`support_strain`) is added. No roll is for a body and no cell is pulled to an average. Returns the number of cells newly broken.
    `wave` separates the keys of several calls at one tick. [ASSUMPTION: "behind" is at least `BEHIND_LINE` back along the cell's own facing]"""
    terms = STAND['obstacle']
    atoms = [a for a in unit.units if a.cell_morale]
    pos, panicked, new = {}, set(), []
    for i, atom in enumerate(atoms):
        here = atom.cell_positions()
        gone = {c for c in atom.cell_morale if atom.routed or atom.cell_broken(c)}
        for c in atom.cell_morale:
            if c in here and (c in gone or atom.cell_troops.get(c, 0.0) > 0):
                pos[(i, c)] = here[c]
        panicked.update((i, c) for c in gone)
        new.extend(here[c] for c in gone - atom.panic_seen if c in here)
        atom.panic_seen = atom.panic_seen | gone
    if not new:
        return 0
    broke = 0
    for i, atom in enumerate(atoms):
        if atom.routed:
            continue
        rolls = {}
        for c in sorted(_standing_cells(atom)):
            at = pos.get((i, c))
            if at is None or not any(_beside(at, b) for b in new):
                continue
            nbrs = [k for k, p in pos.items() if k != (i, c) and _beside(at, p)]
            if not nbrs:
                continue
            size = terms['panic'] * sum(k in panicked for k in nbrs) / len(nbrs)
            facing = atom.get_cell_facing(*c)
            if any(k not in panicked and _ahead(at, pos[k], facing) <= -BEHIND_LINE for k in nbrs):
                size += terms['reserve_behind']
            size += atom.strain.get(c, 0.0)   # its support pulled more than one way (`support_strain`)
            rolls[c] = stand_draw(unit, atom, Shock('panic', t, 'front', False, size, wave), c)
        if rolls:
            stand_apply(atom, rolls)
            broke += sum(r == STAND_BREAKS for r in rolls.values())
            trace_event('draw', tick=t, side=unit.faction, unit=getattr(atom, 'name', '?'), kind='panic', band=DEGREE_LABEL[
                Degree.FAILURE if STAND_BREAKS in rolls.values() else Degree.SUCCESS])
    return broke


def stand_cells(unit, atom, cells, shock):
    """Ask each cell of `cells` (`{cell id: the arc it is struck on}`) to stand, one `stand_draw` each, and apply the rolls (`stand_apply`).
    Returns the share of the body's men whose cells broke. One `draw` event names the body's outcome on the trace: Failure where the cells broken
    by this shock hold half the body's men or more, Partial where the body gives ground, else Success."""
    asked = sorted(c for c in cells if atom.cell_troops.get(c, 0.0) > 0 and not atom.cell_broken(c))
    if not asked:
        return 0.0
    rolls = {c: stand_draw(unit, atom, shock._replace(arc=cells[c]), c) for c in asked}
    broke, failed = stand_apply(atom, rolls)
    band = Degree.FAILURE if 2 * broke >= 1 else Degree.PARTIAL if 2 * failed >= 1 else Degree.SUCCESS
    trace_event('draw', tick=shock.tick, side=unit.faction, unit=getattr(atom, 'name', '?'), kind='stand', band=DEGREE_LABEL[band])
    return broke


def stand_apply(atom, rolls, drives=True):
    """What a body's cell rolls (`{cell id: stand_draw result}`) do: a cell that `breaks` breaks (it strikes nobody, shakes the cells beside it
    and counts toward the body's broken share, `Unit.break_cell`); the body gives ground (the `yielding` switch, `gave_ground`) when the men of
    the cells that failed to stand (gave ground or broke) are half the BODY's men or more -- the basis the break rule
    reads (`broken_cell_share`), so a few struck cells never move a body on their own. The body itself breaks by the rule every broken cell
    already answers to (the tick's rout check), never on one roll. Returns `(broke, failed)`, both shares of the body's men."""
    men = atom.troop_total()
    if men <= 0 or not rolls:
        return 0.0, 0.0
    broke = sum(atom.cell_troops[c] for c, r in rolls.items() if r == STAND_BREAKS) / men
    failed = sum(atom.cell_troops[c] for c, r in rolls.items() if r != STAND_STANDS) / men
    for c, r in rolls.items():
        if r == STAND_BREAKS:
            atom.break_cell(c)
    if not atom.cell_morale and 2 * broke >= 1:   # MB_CELL_MORALE off: no cell to break, the body breaks on the share
        atom.set_morale(0.0)
    if drives and 2 * failed >= 1:
        atom._yield_ordered = False   # driven past what it was told: from here it is driven back, not giving ground
        if atom.unit_type != 'ranged':   # the switch is for melee bodies (`Unit.yield_active`); left set on archers it would wait for the day they take up a spear
            atom.yielding = True
        atom.gave_ground = True
    return broke, failed


Charge = namedtuple('Charge', 'side atk dfd unit_atk unit_dfd arc situation row')   # a charge on its first tick; `row` None where the table has none for the pair


def _pair_reads(p, unit_a, unit_b, t):
    """One read of the pair `p` for each unit of it as the struck one (a struck unit that routed already is not read): `(side, atk, dfd, unit_atk, unit_dfd,
    arc, dfd_cells, atk_cells, charging)`, `side` 'a' | 'b' the attacker's, `arc` the struck unit's (`_arc_of`, the one owner of the unit's arc; the
    per-cell arc of the damage is `_octagon_cell_mods`') and `charging` whether the attacker's closing speed was above base pace with no charge latched on
    the struck unit (the first tick of contact by a charger, once per charger and struck unit). Read BEFORE the pair's own resolution: the latch is set there."""
    atom_a, atom_b = p["atom_a"], p["atom_b"]
    out = []
    for side, atk, dfd, unit_atk, unit_dfd, atk_cells, dfd_cells, dfd_links in (
            ('a', atom_a, atom_b, unit_a, unit_b, p["a_cells"], p["b_cells"], p.get("b_links") or {c: p["a_cells"] for c in p["b_cells"]}),
            ('b', atom_b, atom_a, unit_b, unit_a, p["b_cells"], p["a_cells"], p.get("a_links") or {c: p["b_cells"] for c in p["a_cells"]})):
        if dfd.routed:
            continue
        arc = _arc_of(dfd, atk, dfd_cells, atk_cells)
        closing = _momentum_speed(atk, atk_cells) - _momentum_speed(dfd, dfd_cells)
        out.append((side, atk, dfd, unit_atk, unit_dfd, arc, dfd_cells, atk_cells,
                    closing > FOOT_PACE and id(dfd) not in getattr(atk, '_pressing', ()), dfd_links))
    return out


def _class_of(atom):
    """The matchup class of a unit's troop type (`troop_class`), or None for a type the troop file has no row for (it meets no matchup row)."""
    try:
        return _troop_table.troop_class(atom.troop_type, atom.in_hand)
    except KeyError:
        return None


def charge_of(reads, t):
    """The first-tick charge of a pair, as `Charge`, or None where neither unit charges. Its `situation` is `resolution.situation_of`'s (the zone the
    struck unit is hit in, its brace, the momentum, both formations) and its `row` the matchup table's for the two classes in that situation (None:
    no row, the plain contact draw). No troop's name is read: the classes are the columns'. (B19.63, MBA-06 step 2.)"""
    for side, atk, dfd, unit_atk, unit_dfd, arc, _dfd_cells, _atk_cells, charging, _links in reads:
        if charging:
            situation = situation_of(atk, dfd, _ZONE_OF_ARC[arc], t, charging)
            a_cls, d_cls = _class_of(atk), _class_of(dfd)
            row = _troop_table.matchup_row(a_cls, d_cls, situation) if situation and a_cls and d_cls else None
            return Charge(side, atk, dfd, unit_atk, unit_dfd, arc, situation, row)
    return None


def charge_closes(charge, p, t):
    """Whether the charge forms its contact this tick, by its matchup row's `closes` (MBA-06 step 2): `closes` (or no row) always; `draw` a will check
    of the charging unit, its Discipline pool against the row's `close_ob` on the one sampler, graded on `degree_from_net`, keyed on (the field's key, bout,
    tick, the pair's two slots, the charger's side) and purpose `close` (A-30): a Failure is no contact this tick and the charger HALTS (its momentum
    is spent: the H1 refusal, horses will not gallop into the dense mass); `evades` and `refused`: no contact (the kite of an evader is its own
    movement, `MB_KITE_*`, unchanged). The caller skips the pair on False."""
    row = charge.row
    if row is None or row['closes'] == 'closes':
        return True
    if row['closes'] == 'draw':
        unit_a, unit_b = (charge.unit_atk, charge.unit_dfd) if charge.side == 'a' else (charge.unit_dfd, charge.unit_atk)
        slot_a = slot_of(unit_a, p["atom_a"])
        slot_b = slot_of(unit_b, p["atom_b"])
        key = _draw.H2(rngsource.get().key, f"close|{getattr(unit_a, '_bout', 0)}|{t}|{slot_a}|{slot_b}|{charge.side.upper()}")
        net = roll_net_continuous(pool_of(charge.atk.eff_discipline, 0.0, 0.0, 1), rng=_draw.seeded(key))
        trace_event('draw', tick=t, side=charge.unit_atk.faction, unit=getattr(charge.atk, 'name', '?'), kind='close', band=degree_label(net, row['close_ob']))
        if degree_from_net(net, row['close_ob']) is not Degree.FAILURE:
            return True
    for cell in charge.atk.cell_last_speed:
        charge.atk.cell_last_speed[cell] = 0   # halted: the next tick's closing speed is none, and the contact is an ordinary one
    return False


def _first_tick(charge, p):
    """`resolve_melee_pair`'s `first_tick` for `charge`: `(side, the row's first_tick block, the struck wall's _wall_prep)`, or None with no row."""
    if charge is None or charge.row is None:
        return None
    cells = p["b_cells"] if charge.side == 'a' else p["a_cells"]
    return charge.side, charge.row['first_tick'], _wall_prep(charge.unit_dfd, cells, charge.dfd)


def _charge_size(charge, dfd_cells, t):
    """The charge's moral shock on the struck unit as an obstacle in skill steps (>= 0) for `stand_draw`: `_charge_shock_sigma` (the row's `stand` over the
    wall's preparedness) on the one ladder's step, `LEVEL_CHARGE_CAP` steps at the shock's cap `MB_CHARGE_SIGMA` (the conversion the contact draw's
    charge level made until B19.63). 0 for a charge with no matchup row: the plain contact draw has no impact to add."""
    if charge is None or charge.row is None or not MB_CHARGE_SIGMA:
        return 0.0
    return _charge_shock_sigma(charge.unit_dfd, dfd_cells, charge.row['stand'], charge.dfd, t) / MB_CHARGE_SIGMA * LEVEL_CHARGE_CAP


_ARC_OF_ZONE = {zone: arc for arc, zone in _ZONE_OF_ARC.items()}


def _cell_arcs(atk, dfd, dfd_links):
    """`{struck cell: 'front' | 'flank' | 'rear'}`: for each cell of `dfd` in contact, the arc the cells of `atk` it touches stand in, read off
    where that cell's own men look (its facing; `octagon_angle` on the mean of their live positions, and `_stands_ahead`)."""
    apos, dpos = atk.cell_positions(), dfd.cell_positions()
    out = {}
    for c, touching in dfd_links.items():
        pts = [apos[a] for a in touching if a in apos]
        if not pts or c not in dpos:
            continue
        centre = (fmath.ltr_sum(r for r, _c in pts) / len(pts), fmath.ltr_sum(k for _r, k in pts) / len(pts))
        facing = dfd.get_cell_facing(*c)
        zone, _ang = octagon_angle(centre, dpos[c], facing)
        out[c] = 'front' if _stands_ahead(dpos[c], centre, facing) else _ARC_OF_ZONE[zone]
    return out


def stand_sites(reads, t, charge, bout):
    """The two contact sites of the stand draw, for the pair's `reads` (`_pair_reads`, taken BEFORE the pair's own resolution: the charge latch is set
    there), EACH STRUCK CELL ROLLING FOR ITSELF (ED-MB-0167): a CHARGE (the first tick of contact by an enemy whose closing speed was above base pace,
    once per charger and struck unit) asks every struck cell to stand with the arc it is struck on and the charge's moral shock (`_charge_size`);
    else each struck cell asks once a bout (`bout`: the pair's first army's) on the first tick it is struck on a FLANK or REAR. Each struck cell judges
    its own arc from where its own men look (`_cell_arcs`). A unit that broke already, or has no cell in contact, rolls nothing."""
    for _side, atk, dfd, unit_atk, unit_d, arc, dfd_cells, _atk_cells, charging, _links in reads:
        arcs = _cell_arcs(atk, dfd, _links)
        rolled = getattr(dfd, '_stand_arc_cells', None)
        if rolled is None:
            rolled = dfd._stand_arc_cells = {}
        if arc != 'front':
            dfd._stand_arc_bout = bout   # the unit's own mark: a `flanked` standing order reads it (`contact.check_orders`)
        if charging:
            size = _charge_size(charge if charge is not None and charge.dfd is dfd else None, dfd_cells, t)
            stand_cells(unit_d, dfd, arcs, Shock('charge', t, 'front', is_mounted(atk.troop_type), size, slot_of(unit_atk, atk)))
            rolled.update({c: bout for c, a in arcs.items() if a != 'front'})
        else:
            fresh = {c: a for c, a in arcs.items() if a != 'front' and rolled.get(c) != bout}
            if fresh:
                rolled.update({c: bout for c in fresh})
                stand_cells(unit_d, dfd, fresh, Shock('arc', t, 'front', False))


def _cells_at_post(army):
    """`[(unit, cell)]`: the standing cells nearest the commander's post (`contact._post_cell`), the nearest and those within a neighbour of it."""
    post = _post_cell(army, army.commander_post)
    near = []
    for atom in army.units:
        if atom.routed:
            continue
        here = atom.cell_positions()
        near.extend((fmath.hypot(here[c][0] - post[0], here[c][1] - post[1]), atom, c) for c in _standing_cells(atom) if c in here)
    if not near:
        return []
    edge = min(d for d, _a, _c in near) + ADJACENT_FILE
    return [(atom, c) for d, atom, c in near if d < edge]


def stand_fall(unit, t):
    """The third site: the army's commander is removed from command (`unit.command <= 0`). It is felt first by the cells nearest his post, each rolling
    to stand once, in place of the army-wide `set_morale(0.0)`; cells elsewhere learn of it only as panic reaches them (`stand_spread`)."""
    if getattr(unit, '_stand_fell', False):
        return
    unit._stand_fell = True
    at_post = _cells_at_post(unit)
    for atom in unit.units:
        cells = {c: 'front' for a, c in at_post if a is atom}
        if cells:
            stand_cells(unit, atom, cells, Shock('fall', t, 'front', False))


def _rim_cells(atom, way):
    """The standing cells of `atom` on its side `way`: those with no cell of their own unit beside them and ahead that way."""
    here = atom.cell_positions()
    live = [c for c in _standing_cells(atom) if c in here]
    return [c for c in live if not any(n != c and _beside(here[c], here[n]) and _ahead(here[c], here[n], way) >= BEHIND_LINE for n in live)]


def _front_cells(atom):
    """The cells of `atom`'s front (`_rim_cells` along the unit's front)."""
    return _rim_cells(atom, atom.front())


def support_strain(atom, contacts):
    """`{cell id: strain}` for the cells of `atom` whose support is pulled more than one way (ED-MB-0168; Jordan's statements 4 to 8: one shrinking pool
    refills the front, the further apart the contacts the worse, a pincer worst). `contacts` is `[(enemy unit, atom's contact cells, its contact
    cells)]` of enemies still fighting. Each face struck (`_contact_face`) has a way into the body `a` (the mean contact axis, `_contact_axis`) and a
    weight `q`, the share of the unit's standing men struck from it, so large and small units bear the same. A cell stands behind a face when it is at least `BEHIND_LINE` along `a` from the
    foremost struck cell (the support draw's own depth test). Its strain is `sum(q) - |sum(q a)|` over the faces it stands behind: 0 for one, up to
    `2 q` for two opposite; no scale is chosen, and another contact can only add. Cells behind fewer than two faces carry none."""
    here = atom.cell_positions()
    live = [c for c in _standing_cells(atom) if c in here]
    faces = {}
    for enemy, mine, theirs in contacts:
        mine = [c for c in mine if c in here and not atom.cell_broken(c)]
        theirs = [c for c in theirs if enemy.cell_troops.get(c, 0.0) > 0 and not enemy.cell_broken(c)]
        if not mine or not theirs:
            continue
        axis = _contact_axis(atom, here, set(mine), enemy, theirs)
        face = faces.setdefault(_contact_face(atom, enemy, mine, theirs), [set(), 0.0, 0.0])
        face[0].update(mine)
        face[1] += axis[0] * len(mine)
        face[2] += axis[1] * len(mine)
    if len(faces) < 2:
        return {}
    men = fmath.ltr_sum(atom.cell_troops.get(c, 0.0) for c in live)
    if men <= 0:
        return {}
    pulls = []
    for name in sorted(faces):
        struck, ar, ac = faces[name]
        mag = fmath.hypot(ar, ac) or 1.0
        ar, ac = ar / mag, ac / mag
        q = min(1.0, fmath.ltr_sum(atom.cell_troops.get(c, 0.0) for c in struck) / men)
        pulls.append((q, ar, ac, min(here[c][0] * ar + here[c][1] * ac for c in struck)))
    strain = {}
    for c in live:
        behind = [(q, ar, ac) for q, ar, ac, edge in pulls if here[c][0] * ar + here[c][1] * ac - edge >= BEHIND_LINE]
        if len(behind) < 2:
            continue
        pulled = sum(q for q, _r, _c in behind) - fmath.hypot(sum(q * r for q, r, _c in behind), sum(q * k for q, _r, k in behind))
        if pulled > 1e-9:   # [canonical: epsilon: float residual of two contacts along one line]
            strain[c] = pulled
    return strain


def stand_strain(unit_a, unit_b, pairs, t):
    """The pulled-apart pool, once a tick: every unit's strain is read off the tick's contacts before either army is asked (no order between the sides),
    then each strained cell not already asked by a flank or rear roll this bout rolls to stand against it. One draw a cell a bout (the key carries
    no tick), judged again as the strain grows. A cell that fails to stand breaks or not; strain alone never sets the body giving ground."""
    contacts, engaged = {}, {}
    for p in pairs:
        for atom, cells in ((p['atom_a'], p['a_cells']), (p['atom_b'], p['b_cells'])):
            if cells:
                engaged.setdefault(id(atom), set()).update(cells)
                atom._fought = True   # an army holds while a formed unit of it has not fought (`Army._line_gone`)
        for dfd, atk, mine, theirs in ((p['atom_a'], p['atom_b'], p['a_cells'], p['b_cells']), (p['atom_b'], p['atom_a'], p['b_cells'], p['a_cells'])):
            if not (dfd.routed or atk.routed or atk.disordered):
                contacts.setdefault(id(dfd), []).append((atk, mine, theirs))
    for army in (unit_a, unit_b):
        for atom in army.units:
            atom.strain = support_strain(atom, contacts[id(atom)]) if id(atom) in contacts and atom.cell_morale and not atom.routed else {}
    for army in (unit_a, unit_b):
        bout = getattr(unit_a, '_bout', 0)
        for atom in army.units:
            asked = getattr(atom, '_stand_arc_cells', None) or {}
            rolls = {c: stand_draw(army, atom, Shock('strain', 0, 'front', False, atom.strain[c]), c)
                     for c in sorted(atom.strain) if asked.get(c) != bout and not atom.cell_broken(c)}
            broke = {c: r for c, r in rolls.items() if r == STAND_BREAKS}
            if broke:
                stand_apply(atom, broke, drives=False)
                trace_event('draw', tick=t, side=army.faction, unit=getattr(atom, 'name', '?'), kind='strain', band=DEGREE_LABEL[Degree.FAILURE])
    _ask_spent(unit_a, unit_b, engaged, t)


def _ask_spent(unit_a, unit_b, engaged, t):
    """Tired men with nobody fresh behind them are asked to stand, once a clash (decision A, question 8): each engaged cell whose column has no
    stamina left (the column ledger holds the whole file's) rolls on the ordinary obstacle. A cell that fails to stand breaks or not."""
    bout = getattr(unit_a, '_bout', 0)
    for army in (unit_a, unit_b):
        spent = {b.col for b in (getattr(army, 'col_grid', None) or ()) if b.alive() and b.stamina <= 0}
        if not spent:
            continue
        for slot, atom in enumerate(army.units):
            if atom.routed or not atom.cell_morale:
                continue
            rolls = {}
            for c in sorted(engaged.get(id(atom), ())):
                if file_key(slot, c) in spent and atom.spent_asked.get(c) != bout and atom.cell_troops.get(c, 0.0) > 0 and not atom.cell_broken(c):
                    atom.spent_asked[c] = bout
                    rolls[c] = stand_draw(army, atom, Shock('spent', t, 'front', False), c)
            broke = {c: r for c, r in rolls.items() if r == STAND_BREAKS}
            if broke:
                stand_apply(atom, broke, drives=False)
                trace_event('draw', tick=t, side=army.faction, unit=getattr(atom, 'name', '?'), kind='spent', band=DEGREE_LABEL[Degree.FAILURE])


# ─── PURSUIT (G-11) ─────────────────────────────────────────────────────
# [canonical: designs/provincial/mass_battle_v30.md §A.12-514]
# "Pursuit: Fast units only. Routing unit loses Size equal to pursuer net
#  Offence successes (no Defence) each turn. Recall: Command Ob 2."
# "Routing: Slow/Standard cannot fight back. Fast may rearguard at −2D Off."
# (`pursuit_damage` and `REARGUARD_PENALTY` live in `core/contact_draw.py`, imported above, B19.10)
RECALL_OB = 2  # [canonical: §A.12 — "Recall: Command Ob 2"]


def may_pursue(atom):
    """Who may chase the broken: a unit whose troop type the troop file marks mounted (`registry.is_mounted`),
    or one carrying the `pursue` instruction (the `Pursue` role; light foot told to pursue do, at foot pace).
    The one owner of the predicate; `Army.speed` is not read. `hierarchy.units.ROLE_INSTRUCTION_PRIMITIVES` names it
    for the `pursue` keyword. (16_PESSIMIST_MB_rout_has_two_exits step 3.)"""
    return is_mounted(atom.troop_type) or 'pursue' in getattr(atom, 'instructions', ())


def recall_check(pursuer):
    """The pursuing side's commander attempts to recall a pursuing unit: his pool (`contact.command_roll`, `obey`'s pool rule on his
    record; `COMMAND_DEFAULT` with none) against `obey.task + RECALL_OB`, recalled on Success or better. Returns True if recalled
    (pursuit stops). [27A-5; was a pool of the side's `command` integer against Ob 2; canonical: mass_battle_v30.md §A.12]"""
    net, obstacle = command_roll(pursuer, RECALL_OB)
    band = degree_from_net(net, obstacle)
    trace_event('draw', tick=None, side=getattr(pursuer, 'faction', '?'), unit=getattr(pursuer, 'name', '?'), kind='recall', band=degree_label(net, obstacle))
    return band in (Degree.OVERWHELMING, Degree.SUCCESS)


RALLY_OB = 2  # [ASSUMPTION: the stated step stays 2, the source's former "Ob 2" carried as a step over `obey.task` -- basis: 27_MB_A section 6 states its obstacles as steps over `obey.task`]


def _rally_armour_step(army):
    """`s`: the men-weighted armour step of the routed side's parts, `sum(men x rally_step_of(troop type)) / sum(men)` rounded to the nearest whole step,
    halves up [ASSUMPTION: an obstacle is whole steps on the one ladder; the source says "a step ... weighted by men"]. 0 for a side with no men."""
    men = sum(a.troop_count for a in army.units)
    if men <= 0:
        return 0
    return math.floor(sum(a.troop_count * _troop_table.rally_step_of(a.troop_type) for a in army.units) / men + 0.5)


def rally_roll(army, tick):
    """The routed side's commander rolls to rally it at the field's end (16_PESSIMIST_MB_rout_has_two_exits step 1): his pool (`contact.command_roll`) against
    `obey.task + RALLY_OB + s`, `s` the men-weighted armour step (`_rally_armour_step`: unarmoured foot rally more readily than heavy, mounted less),
    on the keyed draw of the field, the tick and the side alone (A-30), so no other draw moves it. Returns the `Degree` band (`degree_from_net`) and traces
    it, or None when the commander is out (`army.command <= 0`): that side does not roll. It applies nothing: Success or better is a rallied side, Partial
    withdraws in order (pursued at `REARGUARD_PENALTY`), Failure runs; the end of `run_battle` applies it."""
    if army.command <= 0:
        return None
    key = _draw.H2(rngsource.get().key, f"rally|{tick}|{army.faction}")
    net, obstacle = command_roll(army, RALLY_OB + _rally_armour_step(army), rng=_draw.seeded(key))
    trace_event('draw', tick=tick, side=army.faction, unit=getattr(army, 'name', '?'), kind='rally', band=degree_label(net, obstacle))
    return degree_from_net(net, obstacle)


def feigned_retreat_recognized(pursuer):
    """The pursuing side's commander rolls to RECOGNISE a Feigned Retreat as a feint: his pool (`contact.command_roll`) against
    `obey.task + FEIGNED_RECOGNIZE_OB`, recognised on Success or better. Returns True if recognised: the feint has no effect and
    pursuit proceeds normally. [27A-5; was a pool of the side's `command` integer against Ob 2; canonical: mass_battle_v30.md §A.12 Clarification]"""
    net, obstacle = command_roll(pursuer, FEIGNED_RECOGNIZE_OB)
    band = degree_from_net(net, obstacle)
    trace_event('draw', tick=None, side=getattr(pursuer, 'faction', '?'), unit=getattr(pursuer, 'name', '?'), kind='feint', band=degree_label(net, obstacle))
    return band in (Degree.OVERWHELMING, Degree.SUCCESS)


def feigned_retreat_check(pursuer):
    """A pursuer deceived by a Feigned Retreat makes a Discipline check Ob 1 to HOLD (not overextend).
    Returns True if it holds; False if it OVEREXTENDS (chases into the trap).
    [canonical: PP-256 / mass_combat.md §PP-256 — pursuing-side Discipline check Ob 1; hold
     P~87% at Discipline 4, ~40% at Discipline 1]"""
    net = roll_pool(pursuer.discipline)
    trace_event('draw', tick=None, side=getattr(pursuer, 'faction', '?'), unit=getattr(pursuer, 'name', '?'), kind='feint', band=degree_label(net, FEIGNED_RETREAT_OB))
    return net >= FEIGNED_RETREAT_OB


def _feint_baits(army):
    """The units of `army` that declared the feint: those an applied order set `feign` on (`contact._apply_order` marks `_feigner`, whoever gave the order) and those
    carrying a `lure` instruction. A stub army with no `units` has none."""
    return [a for a in getattr(army, 'units', ()) if getattr(a, '_feigner', False) or any(k in _FEINT_KEYWORDS for k in getattr(a, 'instructions', ()))]


def resolve_feigned_retreat(pursuer, feigning_unit, tick=0):
    """Resolve a Feigned Retreat when `pursuer` begins chasing a `feigning_unit`. Inert unless
    MB_FEIGNED_RETREAT is ON. Three-stage (B20.10 puts the bait's own draw first): the bait's own Discipline (`stand_draw` with no shock term, so against `STAND` `base` and
    the terms of its own state) -- a bait that BREAKS (its front first, panic carrying it) is not feigning, its flight is real, nothing else is drawn and the pursuer is neither deceived nor
    overextended (`real`); then recognise (Command Ob 2), then, if deceived, Discipline Ob 1 per §A.12. On a failed Discipline check the pursuer is marked OVEREXTENDED (its next
    engagement pool is cut by OVEREXTEND_PENALTY — see multi.base_combat_pool). Returns a dict
    describing the outcome (`recognized`, `overextended`, `real`), or None if the feint did not apply. The bait's draw is behind `STAND['arm']` (at `off` there is none).
    [canonical: PP-256, mass_battle_v30.md §A.12 / §B.4 tactic card — Overextended]"""
    # [MB-04] A 'lure' instruction (the Feint role) declares the same feint the 'feign_retreat' order
    # pseudo-field does; read live here (hierarchy.units.unit_lures), never copied onto `.feigned`.
    if not MB_FEIGNED_RETREAT or not (getattr(feigning_unit, 'feigned', False) or unit_lures(feigning_unit)):
        return None
    if STAND['arm'] == 'on':
        baits = _feint_baits(feigning_unit)
        for bait in baits:   # the baited front feels it first; panic carries it from there, to quiescence: the field is over, no tick is left
            stand_cells(feigning_unit, bait, {c: 'front' for c in _front_cells(bait)}, Shock('feint', tick, 'front', False))
        wave = 0
        while baits and stand_spread(feigning_unit, tick, wave):
            wave += 1
        for bait in baits:
            if bait.routed or bait.eff_morale <= 0 or 2 * bait.broken_cell_share() >= 1:
                return {'recognized': False, 'overextended': False, 'real': True}
    if feigned_retreat_recognized(pursuer):
        return {'recognized': True, 'overextended': False, 'real': False}
    # Deceived — Discipline check to avoid overextending.
    held = feigned_retreat_check(pursuer)
    if not held:
        pursuer.overextended = True
    return {'recognized': False, 'overextended': not held, 'real': False}


RALLIED_MORALE = 1   # [ASSUMPTION: "one step above zero" is the smallest whole step of the morale scale, not the side's start -- basis: 16_PESSIMIST_MB_rout_has_two_exits step 1 ("not to its start"); reversible: this value]


def rout_exits(unit_a, unit_b, tick):
    """THE ROUT'S TWO EXITS, once, at the end of `run_battle`, when exactly one side is routed (16_PESSIMIST_MB_rout_has_two_exits). Neither routed, or
    both, or a routed army with no men left (`size` 0, destroyed): nothing runs. Otherwise, in this order:
      1. RALLY: the routed side's commander's draw (`rally_roll`). Success or better: the side is `rallied` -- its `routed` clears (army and units),
         its morale is `RALLIED_MORALE`, and it is not pursued. Partial: it withdraws in order and is pursued at the rearguard penalty
         (`rearguard=True`). Failure, or no commander to roll: it runs, and is pursued as it stands.
      2. PURSUIT, unless rallied: the winning army's units in order, each that `may_pursue` and is neither routed nor disordered rolls
         `pursuit_damage` on its own key; the men it fells come off the routed army's hp and cells (`distribute_casualties`), and off each unit's
         `pursuit_lost`. A feint the routed side declared is resolved first (`resolve_feigned_retreat`, reached here for the first time); a
         pursuer that fails it is `overextended`. No recall is rolled: no standing order says "do not pursue" (`recall_check` waits for one).
    Returns `(men of A lost to pursuit, men of B lost to pursuit)`. `tick` is the tick the field ended on, in the draws' keys (A-30)."""
    if unit_a.routed == unit_b.routed:
        return 0.0, 0.0
    routed, winner = (unit_a, unit_b) if unit_a.routed else (unit_b, unit_a)
    if routed.size <= 0:
        return 0.0, 0.0
    band = rally_roll(routed, tick)
    if band in (Degree.OVERWHELMING, Degree.SUCCESS):
        routed.rallied = True
        routed.routed = False
        routed.set_morale(RALLIED_MORALE)
        for atom in routed.units:
            atom.routed = False
            if atom.morale is not None:
                atom.set_morale(RALLIED_MORALE)
        return 0.0, 0.0
    lost = 0.0
    chasers = [a for a in winner.units if not a.routed and not a.disordered and may_pursue(a)]
    if chasers and not winner.routed and not winner.disordered:
        resolve_feigned_retreat(winner, routed, tick)
        for atom in chasers:
            if routed.hp <= 0:
                break
            dmg = pursuit_damage(winner, atom, routed, rearguard=band is Degree.PARTIAL, tick=tick)
            if dmg <= 0:
                continue
            before = {id(a): a.cur_troops for a in routed.units}
            hp_before = routed.hp
            routed.hp = max(0, routed.hp - dmg)
            attribute_hp_loss(routed, hp_before, routed.hp, 'pursuit', t=tick)
            distribute_casualties(routed, dmg, [])
            routed.recalc_size()
            for a in routed.units:
                a.pursuit_lost += max(0.0, before[id(a)] - a.cur_troops)
            lost += hp_before - routed.hp
    return (lost, 0.0) if routed is unit_a else (0.0, lost)


def captured_exits(unit_a, unit_b, chasing, tick):
    """THE CAPTURED, once, at the end of `run_battle` after `rout_exits` (B19.60, 26_MASS_BATTLE section 4): for each unit of either army the other's chase felled men of
    since the last such draw (`pursuit_lost` above what it had seen), `captured_share` of those men are taken alive, and the unit's `captured_men` takes
    them (`massbattle` reads it into `PartOutcome.captured`). Per pursued unit, the pursuer being the one that chased it inside the bout (`chasing`'s entry for it) or,
    for the rout's chase, the army's first unit that `may_pursue` and stands; no such pursuer, no draw. Behind `STAND['arm']`: at `off` nothing runs and
    nothing is captured. The men felled stay in `pursuit_lost`; the captured among them still leave the loser's body (custody is not wired), and the count rides the band's Event."""
    if STAND['arm'] != 'on':
        return
    for routed, winner in ((unit_a, unit_b), (unit_b, unit_a)):
        for atom in routed.units:
            fresh = atom.pursuit_lost - getattr(atom, '_captured_seen', 0.0)
            if fresh <= 0:
                continue
            atom._captured_seen = atom.pursuit_lost
            pursuers = [e[0] for e in chasing.values() if e[1] is atom] or [a for a in winner.units if may_pursue(a)]
            lead = next((a for a in pursuers if not a.routed and not a.disordered), None)
            if lead is not None:
                atom.captured_men += fresh * captured_share(winner, lead, routed, atom, tick)


# ─── MULTI-UNIT BATTLE ORCHESTRATOR (D-3, D-5) ──────────────────────────
# (B17.05: the multi-engagement loops moved to `systems/mass_battle/sim/multi.py`; what stays here is what the season reaches.)
# Models battles with multiple units per side. Each engagement pair runs through
# run_battle (1v1). After all pairs resolve: morale cascade, rout contagion,
# freed-attacker flanking. Between turns: recovery.
# [canonical: designs/provincial/mass_battle_v30.md §A.12 — Morale Cascade,
#  Rout contagion brake, pursuit rules]

# Morale cascade discipline check — Ob 1, fires at Phase 6 Step 3
# [canonical: §A.12 — "all friendly units in the same engagement make a
#  Discipline check (Ob 1). Failure: Morale −1"]
MORALE_CASCADE_OB = 1  # [canonical: designs/provincial/mass_battle_v30.md §A.12]
ROUT_CONTAGION_MORALE_HIT = 1  # [canonical: designs/provincial/mass_battle_v30.md L167]
FREED_ATTACKER_FLANK_PENALTY = 1  # [canonical: §A.4 octagon YELLOW = -1D]


def discipline_check_cascade(unit, tick=None):
    """Discipline check Ob 1 for morale cascade.
    Returns True if unit PASSES (resists cascade). With `tick` the roll is also named in the trace (`kind='shock'`, as the other named draws are).
    [canonical: designs/provincial/mass_battle_v30.md §A.12 — Ob 1 check]"""
    # [canonical: params/mass_combat.md — roll_pool uses TN 7 default]
    net = roll_pool(unit.discipline)
    if tick is not None:
        trace_event('draw', tick=tick, side=getattr(unit, 'faction', '?'), unit=getattr(unit, 'name', '?'), kind='shock', band=degree_label(net, MORALE_CASCADE_OB))
    return net >= MORALE_CASCADE_OB


__all__ = ['morale_check_phase', 'rout_resolution', 'discipline_check_phase', 'rally_check', 'reform_check', 'phase_boundary', 'Unit', 'Army', 'assign_targets', 'resolve_cross_side_contention', 'find_contacts', 'count_engagements_per_atom', '_momentum_speed', '_cascade_depth_key', 'MB_ROLLUP_PER_RANK', 'MB_ROLLUP_MARGIN', 'MB_ROLLUP_REACH', 'MB_ROLLUP_CAP', 'MB_ROLLUP_FLANK_REACH', 'MB_ROLLUP_MIN_DEPTH', 'engaged_files', 'resolve_engagements', 'resolve_engagements_cascading', '_atom_distance', 'volley_phase', 'run_battle', 'BETWEEN_TURN_MORALE_RECOVERY', 'REARGUARD_PENALTY', 'RECALL_OB', 'pursuit_damage', 'may_pursue', 'stand_draw', 'stand_cells', 'stand_apply', 'stand_spread', 'support_strain', 'stand_strain', 'recall_check', 'rally_roll', 'rout_exits', 'captured_exits', 'RALLIED_MORALE', 'MORALE_CASCADE_OB', 'ROUT_CONTAGION_MORALE_HIT', 'FREED_ATTACKER_FLANK_PENALTY', 'discipline_check_cascade', 'roles_for', 'role_allowed', 'stats_for', 'TROOP_TYPE_STATS']
