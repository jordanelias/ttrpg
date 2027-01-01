"""core/contact_draw.py -- the contact draw (MBA-04) and the melee pair that calls it; the pursuit.

`ContactVector` and `contact_casualties` (B19.11, MBA-04 step 1) are the contact draw itself, a pure function of the vector, the
measured table and a handed-in `z`. `resolve_melee_pair` (moved out of `resolve_engagements` at B19.10, ED-1043) builds the two vectors
of one contact per tick (B19.12, MBA-04 step 2: `contact_vector`, the builder) and draws each side's casualties: the pool, the sigma
head, the opposed degree and the degree-to-damage table left the melee pair here. EVERY CELL IN CONTACT ROLLS FOR ITSELF (ED-MB-0167,
`_side_rolls` / `cell_felled`), keyed `(field, bout, tick, striker, struck, cell)` on the field's `Draw` (`contact_key`, A-30), so it takes
nothing from the field's stream and a change elsewhere never re-keys it. `pursuit_damage` is a pursuing body's attack on a routed army (B19.58: the plain contact draw from the rear, on its own key `pursuit_z`). `_momentum_speed`,
`_cell_damage_weights` and `_accum_cell_damage` are the helpers the pair's block calls (`_momentum_speed` is also called by `orchestration._pair_reads`): they moved with it so this module imports
nothing from `orchestration` (no cycle). A flag or a value read here is read from THIS module's namespace: a test or an instrument that
flips one (the planted `EXPOSURE_BASE = 0`, MBA §4.2) patches it here."""
from dataclasses import dataclass, replace

from engine.dice_engine import draw as _draw  # the one keyed draw (B06): the contact draw's `z`
from engine.dice_engine import fmath  # the one owner of `sqrt`, `powf` and the left-to-right sum
from engine.dice_engine.dice_engine import degree_from_net, degree_label  # the one degree ladder (A-5); the field grades nothing of its own
from engine.dice_engine.sigma_leverage import pool_of, roll_net_continuous  # the one sampler and pool rule (A-5, A-6)
from modules.mass_battle import rngsource  # single owner of engine randomness (see rngsource.py)
from modules.mass_battle.config import *
from modules.mass_battle.core import contact_table  # the measured felling chances the draw reads (passed in as `table`)
from modules.mass_battle.core.attrition import engaged_files
from modules.mass_battle.core.exchange import _support_at, ranks_behind
from modules.mass_battle.geometry import looks_at
from modules.mass_battle.equipment.armour import TIERS as _ARMOUR_TIERS, dr_vs_piercing
from modules.mass_battle.percell import _defender_depth, column_stamina_share, dice_name, file_keys, slot_of
from modules.mass_battle.resolution import _morale_sigma, _subunit_braced, roll_pool, trace_event
from modules.mass_battle.troop_types.registry import is_mounted
from modules.mass_battle.troop_types.table import loadout_for_names, matchup_row, climbing_arm_of, pole_in_hand, side_arm_of, side_hand_of, WILDCARD, PURSUIT

__all__ = ['ContactVector', 'contact_mu_var', 'contact_casualties', 'contact_vector', 'contact_z', 'fighter', 'fights',
           'commitment', 'resolve_melee_pair', 'cell_felled', 'pursuit_damage', 'pursuit_z', 'captured_share', 'REARGUARD_PENALTY', 'EXPOSURE_BASE',
           '_momentum_speed', '_cell_damage_weights', '_accum_cell_damage']

# ─── the vector's factors (MBA §1.3 step 2, §1.4), read from the exported troop file (`references/troops.yaml: contact`) ───────────
EXPOSURE_BASE_SEED = 0.1   # [seed, B19.12: the troop file's `contact.exposure.base` is null (uncalibrated; MBA-08 sets it by T-1 and
#   T-2). 0.1 rounds a tick is the value at which the reference mirror field reads its pre-B19.12 casualties: the gauge's Line tier-3
#   mirror, friction off, n 60, mean casualties 5.6% against 5.5% on the pool (0.05: 3.0%; 0.2: 10.8%). Well under one round a tick,
#   as MBA §1.4 requires. Read only while the troop file's value is null; MBA-08 writes the calibrated value there and deletes this.]
EXPOSURE_BASE = contact_table.value('contact.exposure.base')         # duel rounds a front man fights a tick in an even, faced contact
if EXPOSURE_BASE is None:
    EXPOSURE_BASE = EXPOSURE_BASE_SEED
POSTURE_K = contact_table.value('contact.exposure.posture_k')        # posture = 1 + POSTURE_K x (cA + cB)
MOUNT_ARMOUR = contact_table.value('contact.mount_armour')            # a horse's cover, where a pole arm strikes it and not the rider
COVER_WALLS = contact_table.value('contact.exposure.cover.walls')    # the defender's cover behind walls (`massbattle._run_and_grade`)
LEVEL_INTENT_OFFENSE = contact_table.value('contact.levels.intent_offense')
LEVEL_INTENT_DEFENSE = contact_table.value('contact.levels.intent_defense')
LEVEL_TERRAIN_DIE = contact_table.value('contact.levels.terrain_die')
LEVEL_CHARGE_CAP = contact_table.value('contact.levels.charge_cap')
LEVEL_MORALE_NEAR_ROUT = contact_table.value('contact.levels.morale_near_rout')
POSTURE_FLOOR = 0.25   # [seed: MBA §1.4 "floored at 0.25" -- the troop file carries no row for it; two holders still trade]
FALLBACK_ARM = 'arming'   # [ASSUMPTION: a body whose troop row names no arm (the unmustered `infantry`) fights with the arming sword,
#                           the duel's reference weapon -- basis: the troop file's `arming` arm; reversible: this name]


def _momentum_speed(atom, contact_cells):
    """F-ii: mean cell_last_speed over the contact cells (ids), read off each cell's own record.
    [canonical: Jordan handoff §(2)]"""
    if not contact_cells or getattr(getattr(atom, '_unit', None), 'climbing', False): return 0.0   # nobody gallops up a ladder: against a standing wall there is no charge and no weight of one
    speeds = [atom.cell_last_speed.get(c, 0) for c in contact_cells]
    return sum(speeds) / len(speeds)


def _cell_damage_weights(atom, cell_mods, red):
    """[ED-MB-0040] Per-cell casualty-allocation weights for one defender in one contact pair.
    weight(cell) = troops_in_cell x that cell's OWN facing multiplier (front 1.0 / flank 1.5 / rear 2.0,
    interpolated from its own arc mod exactly as the subunit scalar is). Jordan: "the cell is the
    primitive... each cell has its own octagon facing... its own capacity to receive damage" — so a rear
    cell of a subunit dies ~2x faster than a front-facing sibling in the SAME subunit, and an enveloped
    body is stripped shell-inward. Troops are read live (`cell_troops`, keyed by the cell id), so an
    already-hollowed cell stops attracting casualties it no longer has."""
    if not cell_mods:
        return {}
    out = {}
    for cid, m in cell_mods.items():
        troops = atom.cell_troops.get(cid, 0.0)
        if troops <= 0:
            continue
        out[cid] = troops * min(red, 1.0 - m * (red - 1.0) / 2.0)
    return out


def _accum_cell_damage(store, atom, weights, dmg):
    """[ED-MB-0040] Split `dmg` across `weights` (see _cell_damage_weights) into
    store[id(atom)] = (atom, {cell id: [dmg of each contact]}), summed exactly once all are in (`orchestration.resolve_engagements`). No weights (all cells empty) -> the caller's aggregate
    total still stands and the residual is reconciled by the aggregate spread at apply time."""
    if dmg <= 0 or not weights:
        return
    tot = sum(weights.values())
    if tot <= 0:
        return
    slot = store.get(id(atom))
    if slot is None:
        slot = (atom, {}); store[id(atom)] = slot
    acc = slot[1]
    for cell, w in weights.items():
        acc.setdefault(cell, []).append(dmg * (w / tot))


def hand_and_weapon(atom, side_on=False, over=False):
    """`(hand, duel weapon)` the men of `atom` strike with: `hand` the column whose class sets how far the ranks behind reach, the weapon the measured table's key. That of the arm in hand (`Unit.in_hand`;
    `contact_table.duel_arm`: its `duel_key`, or a missile arm's `sidearm`), but for the men of an army `climbing` a wall (`Army.climbing`), who have one hand for it (`table.climbing_arm_of`) until they are `over` (`Unit.wall_carried`), and for men struck on the flank or rear (`side_on`), who cannot
    use an arm that serves only to the front (`table.side_arm_of`): these fight with the other arm they carry, or with their `sidearm`, while the unit keeps the first in hand.
    A body whose row names no kit (the unmustered `infantry`) fights with `FALLBACK_ARM`."""
    troop_type, in_hand = getattr(atom, 'troop_type', None), getattr(atom, 'in_hand', 'primary')
    freed = climbing_arm_of(troop_type, in_hand) if getattr(getattr(atom, '_unit', None), 'climbing', False) and not over else None
    if freed is not None:
        return freed
    side = side_arm_of(troop_type, in_hand) if side_on else None
    if side is not None:
        return side_hand_of(troop_type, in_hand), side
    return in_hand, contact_table.duel_arm(loadout_for_names(troop_type, in_hand)[0] or FALLBACK_ARM)


def fighter(atom, side_on=False, over=False):
    """`(arm, armour, skill)` of the men of `atom` as the measured table keys them (MBA §1.1): the duel weapon they strike with (`hand_and_weapon`), the row's armour tier, and the men's martial
    skill (`eff_power`, the troop row's `skill` through the loader's alias until MBA-04 step 8) clipped to the table's grid [1, 5].
    A body whose row names no kit has the catalogue tier its own `dr` reads on the catalogue's DR scale (`equipment/armour.py::dr_vs_piercing`: none 0, light 1, medium 2, heavy 3).
    [ASSUMPTION: skill outside [1, 5] is clipped, not refused -- basis: the table refuses it, and a field must not raise on a body the
    order of battle allowed; reversible: refuse instead]"""
    _arm, armour = loadout_for_names(getattr(atom, 'troop_type', None), getattr(atom, 'in_hand', 'primary'))
    if armour is None:
        dr = atom.eff_dr
        armour = next((t for t in _ARMOUR_TIERS if dr_vs_piercing(t) >= dr), _ARMOUR_TIERS[-1])
    return hand_and_weapon(atom, side_on, over)[1], armour, min(max(float(atom.eff_power), 1.0), 5.0)


def fights(unit, atom):
    """True when `atom` has fighting men (none while it changes the weapon in its hands, `Unit.rearm`; MBA-04 step 4: the routed / broken / disordered tests of the retired per-subunit combat pool,
    moved here unchanged): a routed or disordered body, or one of a routed or disordered army, contributes no attacker (`m = 0`).
    A body at Discipline 0 has lost its formation (§A.4 "Formation broken; cannot attack"): it is marked disordered HERE, and its army
    when every one of its units is (ED-1020: a single disordered section does not zero its healthy siblings)."""
    if unit.routed or unit.disordered or atom.routed or atom.disordered or getattr(atom, 'reforming', False):
        return False
    if atom.eff_discipline <= 0:
        atom.disordered = True
        if all(s.disordered for s in unit.units):
            unit.disordered = True
        return False
    return True


def commitment(atom):
    """The body's signed commitment `c` (`STANCE_COMMITMENT` through `eff_stance`, MB-04): aggressive +1, balanced 0, hold and retreat
    -1. A yielding body (`yield_active`, not pocketed) fights in the posture `retreat` (MBA-04 step 4: the retired yield malus). 0 with
    MB_INTENT_RESOLUTION off (the posture and the intent levels are both inert)."""
    if not MB_INTENT_RESOLUTION:
        return 0
    if getattr(atom, 'yield_active', False) and not getattr(atom, 'pocketed', False):
        return STANCE_COMMITMENT['retreat']
    return STANCE_COMMITMENT.get(atom.eff_stance, 0)


def contact_key(bout, t, striker, slot_d, cell):
    """The keyed draw of ONE CELL's blows in one contact in one tick (ED-MB-0167: each cell in contact rolls individually): the field's
    `Draw` key re-mixed with `contact|bout|tick|striker|struck|cell` (`draw.H2`). One key per purpose (A-30): it takes nothing from the field's
    stream, so a replay reproduces the tick and no other draw re-keys it. `bout` is the army's `run_battle` count (`battle_loop.run_battle`
    bumps it), `striker` the body that strikes, named by its army (`percell.dice_name`), `slot_d` the struck body's place in the other army, `cell` the striking cell's id."""
    key = _draw.H2(rngsource.get().key, f"contact|{bout}|{t}|{striker}|{slot_d}|{cell[0]},{cell[1]}")
    return _draw.seeded(key)


def cell_felled(vec, table, rng):
    """The men one striking cell fells: a count of its own duels, not a share of the pair's (ED-MB-0167). `contact_mu_var` gives the
    felling chance of the matchup (`mu / frontage`); the cell's `frontage` men each succeed with it: a binomial on the whole men and one
    Bernoulli on the fraction of a man left over, so the mean is exactly `frontage x chance`. The count stays continuous (A-29) by
    interpolating inside its own probability (`k - 0.5 + the uniform's place in the k-th step`, mean `k`), so more exposure never fells
    fewer. A normal clipped at zero, which the one-pair draw used, would inflate the losses of a cell whose expected count is well
    under one man."""
    front = round(vec.frontage, 6)   # [JUSTIFIED: men; a numerical guard, not a game value: a sliver of float noise in the engaged width must not change which whole number of men rolls]
    if front <= 0:
        return 0.0
    q = contact_mu_var(vec, table)[0] / vec.frontage
    n = int(front)
    u, u_part = rng.u(), rng.u()
    felled = 0.0
    if q >= 1.0:
        felled = float(n)
    elif q > 0.0:
        k, pmf = 0, fmath.powf(1.0 - q, float(n))
        below, cdf = 0.0, pmf
        while cdf < u and k < n:
            pmf *= (n - k) / (k + 1.0) * q / (1.0 - q)
            below, cdf = cdf, cdf + pmf
            k += 1
        if k > 0:
            felled = k - 0.5 + min(max((u - below) / pmf, 0.0), 1.0) if pmf > 0 else float(k)
    if u_part < (front - n) * q:
        felled += 1.0
    return min(felled, max(vec.men_d, 0.0))


def contact_vector(atom_d, unit_d, d_cells, d_share, atom_a, unit_a, a_cells, a_front, a_share, fight_a,
                   exposure_d, levels_d, side_on_d=False, side_on_a=False, support_a=1.0, points_a=False, over=False):
    """The matchup vector of receiving side `d` of one contact (MBA §1.1; the builder MBA-04 step 2 names, "which state is which
    field"):
      `arm_a`, `armour_d`, `skill_a`, `skill_d`, `arm_d`, `armour_a` -- `fighter` of the two bodies, each told whether this contact is on its own flank or rear (`side_on_*`) and whether the wall is carried here (`over`);
          a pole arm or pike set to receive them (`points_a`) strikes a mounted body's horses, not its riders (`MOUNT_ARMOUR`);
      `rounds_d` -- `1 + (K - 1) x (1 - s)`, `s` the column stamina share of d's contact files (`percell.column_stamina_share`, the one
          ledger), `K` the table's last round: a fresh front fights its first round, a spent one its K-th;
      `support_a` -- `(front + support) / front` of the striking cell: its men and the depth-weighted men behind it (`exchange.ranks_behind`,
          `support_weight`), handed in by the caller; 1 where nobody backs it, as in a chase, where every cell is in contact;
      `exposure_d`, `levels_d` -- the caller's (they need both bodies' arcs, postures and the charge read of the pair);
      `frontage` -- the men of the two fronts facing each other, counted on the ATTACKER's front: `engaged_files` of a's contact cells
          (each at `1 / m` of the pairs it is in; on the field path a's own engaged width): each of a's front men fights one duel a
          round against the man before him, so the felled are a's front men times the felling chance. This is the retired owner's own
          direction (`_lanchester_strength` of A's contact set the casualties to B), re-stated as men. [ASSUMPTION: the attacker's front,
          not the smaller of the two -- basis: a body struck obliquely by a front it does not face has a near-zero engaged width of its
          own (the OBB overlap is per side), and the smaller of the two would spare it the blows of the front that faces it; measured
          on the flank row's own field, the defender's losses FELL when a flanker joined. Reversible: this line];
      `men_d` -- d's men in its contact cells at the same shares, the draw's upper clip."""
    arm_a, armour_a, skill_a = fighter(atom_a, side_on_a, over)
    arm_d, armour_d, skill_d = fighter(atom_d, side_on_d, over)
    if points_a and is_mounted(atom_d.troop_type) and not side_on_a:
        armour_d = MOUNT_ARMOUR
    k = contact_table.rounds_k()
    s = column_stamina_share(unit_d, file_keys(unit_d, atom_d, d_cells))
    men_d = engaged_files(d_cells, atom_d, None, d_share)
    frontage = engaged_files(a_cells, atom_a, a_front, a_share)
    return ContactVector(arm_a=arm_a, armour_d=armour_d, skill_a=skill_a, skill_d=skill_d, rounds_d=1.0 + (k - 1) * (1.0 - s),
                         support_a=support_a, exposure_d=exposure_d, levels_d=tuple(levels_d), frontage=frontage, men_d=men_d,
                         arm_d=arm_d, armour_a=armour_a)


def _side_rolls(atk, unit_atk, a_cells, a_links, a_widths, a_share, fight_a, a_mods, dfd, unit_d, d_cells, d_share, d_mods,
                d_weights_red, exposure_base, levels_d, bout, t, store, unnerved=()):
    """Every cell of the striking body in this contact rolls for itself (ED-MB-0167) against the cells IT touches: their own facing
    (`d_mods`, the octagon arc) sets the exposure, their own files' fatigue the round. A broken cell strikes nobody, nor one `unnerved` by a charge before it struck. The felled are
    written on the touched cells (`store`, `_accum_cell_damage`), and the total returned."""
    behind = ranks_behind(atk, a_share or a_cells) if fight_a and SUPPORT_STACK_ENABLED else {}
    broken = getattr(atk, 'cell_broken', None)
    troops = atk.cell_troops
    if a_links is None:   # a contact that names its cells and no links (a hand-built pair): every one of them touches every one
        a_links = {c: d_cells for c in a_cells}
    striker, slot_d = dice_name(unit_atk, atk), slot_of(unit_d, dfd)
    points = _subunit_braced(atk, t) and pole_in_hand(atk.troop_type, atk.in_hand)   # a line set to receive horse
    total, apos, dpos = 0.0, atk.cell_positions(), dfd.cell_positions()
    for c in sorted(set(a_cells)):
        if troops.get(c, 0.0) <= 0 or c in unnerved or (broken is not None and broken(c)):
            continue
        # a man strikes only the enemy he looks at; one who has come up beside him strikes first, until he has turned
        targets = [d for d in a_links.get(c, ()) if dfd.cell_troops.get(d, 0.0) > 0 and looks_at(apos[c], dpos[d], atk.get_cell_facing(*c))]
        if not targets:
            continue
        mods = {d: d_mods.get(d, 0.0) for d in targets}
        mean_mod = sum(mods.values()) / len(mods)
        arc = min(d_weights_red, 1.0 - mean_mod * (d_weights_red - 1.0) / 2.0)
        side_on_a, side_on_d = a_mods.get(c, 0.0) <= -0.5, mean_mod <= -0.5   # struck nearer the flank than the front: the other arm
        if not fight_a:
            continue
        # a wall: where it is carried, the men who held it have no cover and the men who stormed it have both hands, for the blows of both. Until then the stormers strike one-handed, and are struck as men on a ladder only to the end of
        # the bout in which their unit first came to blows; those still there after the lull are up (`ED-MB-0193`)
        over = dfd.wall_carried(targets) if unit_atk.climbing else unit_d.climbing and (0 < getattr(dfd, '_fought', 0) < bout or atk.wall_carried([c]))
        hand = hand_and_weapon(atk, side_on_a, over)[0]   # the arm it uses sets how far the ranks behind reach
        support = 1.0 + sum(m * _support_at(depth, atk.troop_type, hand) for depth, m in behind.get(c, ())) / troops[c]
        vec = contact_vector(dfd, unit_d, targets, d_share, atk, unit_atk, [c],
                             None if a_widths is None else a_widths.get(c, 0.0), a_share, fight_a,
                             exposure_base * arc * (1.0 if over else unit_d.cover), levels_d, side_on_d, side_on_a, support_a=support, points_a=points, over=over)
        felled = cell_felled(vec, contact_table, contact_key(bout, t, striker, slot_d, c))
        total += felled
        if store is not None:
            _accum_cell_damage(store, dfd, _cell_damage_weights(dfd, mods, d_weights_red), felled)
    return total


def _morale_level(unit, atom):
    """The body's own morale as a level in skill steps (<= 0): `_morale_sigma`'s graded shape (0 at full morale, the full scale near
    rout) scaled to `contact.levels.morale_near_rout`. It lowers what the body inflicts, as it lowered its offence net."""
    return _morale_sigma(unit, atom) / MORALE_SIGMA_SCALE * LEVEL_MORALE_NEAR_ROUT if MORALE_SIGMA_SCALE else 0.0


def resolve_melee_pair(p, atom_a, atom_b, unit_a, unit_b, a_angle_mod, b_angle_mod, a_fixed_other, b_fixed_other, eng_counts,
                       _atom_sides, _octagon_cell_mods, cell_dmg_a, cell_dmg_b, t=None, first_tick=None, unnerved=None):
    """One contact pair's melee resolution, by the contact draw (B19.12, MBA-04 step 2): each side's casualties are the other side's
    measured felling chance over its exposure and support, drawn once on its own key, and land on the receiving side's contact cells.
    Returns `(cas_a, cas_b, shocked_a, shocked_b)`: the casualties to A and to B (the caller accumulates them) and the two
    envelopment-shock flags the pair set. `cell_dmg_a`/`cell_dmg_b` are the caller's per-cell accumulators, written in place.
    `_octagon_cell_mods` is the caller's closure (it closes over the tick `t`). `first_tick` (B19.63, MBA-06 step 2) is `(side, row, prep)` on
    the first tick of a charge whose matchup row exists, else None: `side` ('a' | 'b') the charger, `row` the row's `first_tick` block, `prep` the
    struck wall's `_wall_prep` (0..1). The row's exposures MULTIPLY the two sides' exposure and its levels ADD, each scaled by `prep` from the
    identity (exposure 1, levels 0) to the row's full strength, so a deep, disciplined wall reads the row whole and a raw one barely at all:
    the reciprocal charge-recoil is the braced rows' `exposure_a`, no longer a constant.

    THE LEVELS (MBA §1.3 step 2), in skill steps, one step a die-equivalent (the tree's conversion: `SIGMA_PER_D` sigma a die, one die
    a point of skill). Each is a term of the retired sigma head, kept in the role and the sign it had there: a term that raised a side's
    offence net is a level on the OTHER side's felling chance (`on_b` collects A's offence terms, `on_a` B's). So the vector of the
    receiving side carries every level of the contact that bears on it -- its own posture against the attacker's, the attacker's
    terrain, morale and momentum -- and there is no `levels_a` (the attacker's terms ARE `levels_d`'s; the other side's are the mirror
    vector's). Intent (`contact.levels.intent_*`), terrain dice (`terrain_die`) and morale (`morale_near_rout`) read the troop file's
    seeds; the puncture, which has no row there, keeps its die count (`PUNCTURE_CAP`) at one step a die. A charge's moral shock is not a
    level here: it is the stand draw's (`orchestration.stand_draw`; B19.63). `RANGED_MELEE_SIGMA` is dropped (a missile troop
    fights with its own sidearm, in the table) and `MB_STAM_SIGMA` is dropped (fatigue is `rounds_d`).

    THE EXPOSURE (MBA §1.4): `EXPOSURE_BASE x posture x arc_d x crowding_d x cover_d`; `posture = 1 + POSTURE_K x (cA + cB)` floored at
    `POSTURE_FLOOR`; `arc_d` the octagon multiplier of d's contact cells (front 1.0, flank 1.5, rear 2.0, the mean arc as the retired
    damage multiplier read it); `crowding_d = 1 + MULTI_SIDE_SHOCK x (sides - 1)` on the faces d is struck on; `cover_d` the army's
    `cover` (walls, `massbattle._run_and_grade`) where the wall is not carried (`_side_rolls`). Under MB_OCTAGON_DMG off the arc is 1 and the legacy angle and encirclement penalties
    are levels (one step a die), as they were dice."""
    shocked_a = shocked_b = False
    on_a, on_b = [], []          # levels in skill steps on A's felling chance (B's offence terms) and on B's (A's offence terms)
    fight_a, fight_b = fights(unit_a, atom_a), fights(unit_b, atom_b)
    if not MB_OCTAGON_DMG:
        # [ED-MB-0018] legacy path: the octagon is an angle penalty on the struck side's own offence (a_angle_mod <= 0 when A
        # flanked) and the encirclement penalty fires on >= 2 pairs; under MB_OCTAGON_DMG both are the arc and the crowding below.
        on_b.append(a_angle_mod)
        on_a.append(b_angle_mod)
        if eng_counts.get(id(atom_a), 0) >= 2: on_b.append(-ENCIRCLEMENT_PENALTY)
        if eng_counts.get(id(atom_b), 0) >= 2: on_a.append(-ENCIRCLEMENT_PENALTY)
    if PUNCTURE_ENABLED:
        a_mom = _momentum_speed(atom_a, p["a_cells"])
        b_mom = _momentum_speed(atom_b, p["b_cells"])
        a_pen = (a_mom - b_mom) if a_mom > b_mom else 0.0
        b_pen = (b_mom - a_mom) if b_mom > a_mom else 0.0
        if PER_CELL:
            # Increment 5: intrinsic charge (cavalry) presses while out-momentuming; the
            # DEFENDER's engaged-column depth absorbs the charge — deep absorbs, thin is punched through.
            if a_pen > 0: a_pen += atom_a.charge_pen
            if b_pen > 0: b_pen += atom_b.charge_pen
            a_pen = max(0.0, a_pen - _defender_depth(unit_b, p["b_cells"], atom_b))
            b_pen = max(0.0, b_pen - _defender_depth(unit_a, p["a_cells"], atom_a))
        if a_pen > 0: on_b.append(min(PUNCTURE_CAP, int(a_pen)))
        if b_pen > 0: on_a.append(min(PUNCTURE_CAP, int(b_pen)))
        # Phase 3: a landed charge also delivers a DEFENDER moral shock (du Picq), gated by the defender's preparedness: the charger's PHYSICAL
        # penetration (the puncture above) is distinct from the defender's MORAL collapse. [B19.63] That shock is the stand draw's
        # (`orchestration.stand_sites`, scaled by the matchup row's `stand`), not a level on the casualty count.
        if PER_CELL:
            if a_pen <= 0 and MB_ENVELOP_SHOCK and b_fixed_other and b_angle_mod <= -0.5:
                # B (envelopment shock): a subunit FIXED frontally by a separate body and struck on its flank/rear cannot face
                # the new threat. [ED-MB-0075 option (2)] Flag only: a contributing cause of morale collapse, checked against
                # Discipline once per UNIT per TICK in run_battle's loop, not a second combat-effectiveness term.
                # [canonical: Cannae 216 BC; du Picq Battle Studies -- the unfaceable attack on a pinned line.]
                shocked_b = True
            if b_pen <= 0 and MB_ENVELOP_SHOCK and a_fixed_other and a_angle_mod <= -0.5:
                shocked_a = True   # A (envelopment shock), mirror of the B branch above
            # The charger LATCH (the recoil's gate until B19.63; now `orchestration.stand_sites`' first-tick read of a charge).
            # [ED-MB-0041 Tier-2] CHARGER-ROLE LATCH: `a_mom > b_mom` identifies the charger on the tick of impact (momentum is an
            # impulse); the role is latched while the pair stays in contact (`_pressing`, cleared by `_expire_charger_latches`).
            _a_press = getattr(atom_a, '_pressing', None)
            if _a_press is None: _a_press = atom_a._pressing = set()
            _b_press = getattr(atom_b, '_pressing', None)
            if _b_press is None: _b_press = atom_b._pressing = set()
            if a_mom > b_mom: _a_press.add(id(atom_b))
            if b_mom > a_mom: _b_press.add(id(atom_a))
    # INTENT [ED-MB-0029]: a body's own commitment raises what it inflicts (cX x intent_offense) and what it suffers (cX x
    # intent_defense: aggressive EXPOSES, holding BLUNTS); with the posture factor below, two holders grind slowly and two aggressors
    # trade fast and bloody. Balanced = 0 -> inert.
    c_a, c_b = commitment(atom_a), commitment(atom_b)
    if c_a or c_b:
        on_b.append(c_a * LEVEL_INTENT_OFFENSE + c_b * LEVEL_INTENT_DEFENSE)
        on_a.append(c_b * LEVEL_INTENT_OFFENSE + c_a * LEVEL_INTENT_DEFENSE)
    if atom_a.overextended: on_b.append(-OVEREXTEND_PENALTY)   # chasing a feigned flight, out of order: −2D, a skill step a die
    if atom_b.overextended: on_a.append(-OVEREXTEND_PENALTY)
    # [MB-05] A.9 terrain dice (`Army.terrain_off_d`/`terrain_def_d`, set by `massbattle._run_and_grade`): a side's own offence dice,
    # less the enemy's defence dice. Guarded so an untouched pair adds nothing.
    _ta = unit_a.terrain_off_d - unit_b.terrain_def_d
    _tb = unit_b.terrain_off_d - unit_a.terrain_def_d
    if _ta: on_b.append(_ta * LEVEL_TERRAIN_DIE)
    if _tb: on_a.append(_tb * LEVEL_TERRAIN_DIE)
    _ma, _mb = _morale_level(unit_a, atom_a), _morale_level(unit_b, atom_b)   # graded morale effectiveness (du Picq), per subunit
    if _ma: on_b.append(_ma)
    if _mb: on_a.append(_mb)
    # [ED-MB-0018] The octagon arc of each side's contact cells (`_octagon_cell_mods`, the single owner: 0 front .. -2 rear per cell,
    # reaction-gated) read as exposure: a man struck from the flank cannot keep his distance (MBA §1.4). The subunit scalar is the
    # MEAN of the map (1 - arc x (RED - 1) / 2, capped at RED); under MB_CELL_DAMAGE the same map yields the per-cell allocation weights.
    _red = OCTAGON_DMG_MULT["RED"]
    _a_cm = _b_cm = {}
    arc_a = arc_b = crowd_a = crowd_b = 1.0
    if MB_OCTAGON_DMG:
        _a_cm = _octagon_cell_mods(atom_a, sorted(set(p["a_cells"])), atom_b, p["b_cells"])
        _b_cm = _octagon_cell_mods(atom_b, sorted(set(p["b_cells"])), atom_a, p["a_cells"])
        a_arc = sum(_a_cm.values()) / len(_a_cm) if _a_cm else 0.0
        b_arc = sum(_b_cm.values()) / len(_b_cm) if _b_cm else 0.0
        arc_a = min(_red, 1.0 - a_arc * (_red - 1.0) / 2.0)
        arc_b = min(_red, 1.0 - b_arc * (_red - 1.0) / 2.0)
        # MULTI-SIDE crowding, GRADED by the number of DISTINCT faces struck (`_atom_sides`): 2 sides x1.5, 3 x2.0, 4 x2.5.
        _na = len(_atom_sides.get(id(atom_a), ()))
        _nb = len(_atom_sides.get(id(atom_b), ()))
        if _na >= 2: crowd_a = 1.0 + MULTI_SIDE_SHOCK * (_na - 1)
        if _nb >= 2: crowd_b = 1.0 + MULTI_SIDE_SHOCK * (_nb - 1)
    posture = max(POSTURE_FLOOR, 1.0 + POSTURE_K * (c_a + c_b))
    base_a = EXPOSURE_BASE * posture * crowd_a   # without the arc and the cover: each struck cell's own
    base_b = EXPOSURE_BASE * posture * crowd_b
    # [B19.13, MBA-04 step 6] The pair carries each side's exposure on the contact, as a multiple of the base, to the column ledger
    # (`percell.update_stamina` scales the tick's drain by it, MBA §1.4): a man in a hot contact tires faster. At `EXPOSURE_BASE = 0`
    # (the plant) the ratio is 1 `[ASSUMPTION: no division by the planted zero -- the plant empties the draw, not the ledger]`.
    if first_tick is not None:
        _side, _ft, _prep = first_tick
        _m_c, _m_d = 1.0 + (_ft['exposure_a'] - 1.0) * _prep, 1.0 + (_ft['exposure_d'] - 1.0) * _prep
        _l_c, _l_d = _ft['levels_a'] * _prep, _ft['levels_d'] * _prep
        # `levels_a` bears on the charger's own draw (casualties to the charger), `levels_d` on the struck side's; zero adds nothing.
        _c_on, _d_on = (on_a, on_b) if _side == 'a' else (on_b, on_a)
        if _side == 'a':
            base_a, base_b = base_a * _m_c, base_b * _m_d
        else:
            base_b, base_a = base_b * _m_c, base_a * _m_d
        if _l_c: _c_on.append(_l_c)
        if _l_d: _d_on.append(_l_d)
    exp_a, exp_b = base_a * arc_a * unit_a.cover, base_b * arc_b * unit_b.cover   # the pair's mean, for the column ledger and the report
    p["stamina_scale_a"] = exp_a / EXPOSURE_BASE if EXPOSURE_BASE else 1.0
    p["stamina_scale_b"] = exp_b / EXPOSURE_BASE if EXPOSURE_BASE else 1.0
    a_share, b_share = p.get("a_share"), p.get("b_share")
    bout = getattr(unit_a, '_bout', 0)
    # [ED-MB-0167] Each cell in contact rolls for itself; no one draw decides a pair. `cas_a` is what B's cells felled of A's.
    cas_a = _side_rolls(atom_b, unit_b, p["b_cells"], p.get("b_links"), p.get("b_widths"), b_share, fight_b, _b_cm, atom_a, unit_a,
                        p["a_cells"], a_share, _a_cm, _red, base_a, on_a, bout, t,
                        cell_dmg_a if MB_CELL_DAMAGE else None, (unnerved or {}).get(id(atom_b), ()))
    cas_b = _side_rolls(atom_a, unit_a, p["a_cells"], p.get("a_links"), p.get("a_widths"), a_share, fight_a, _a_cm, atom_b, unit_b,
                        p["b_cells"], b_share, _b_cm, _red, base_b, on_b, bout, t,
                        cell_dmg_b if MB_CELL_DAMAGE else None, (unnerved or {}).get(id(atom_a), ()))
    trace_event('melee', exp_a=round(exp_a, 4), exp_b=round(exp_b, 4),
                cas_a=round(cas_a, 2), cas_b=round(cas_b, 2), arc_a=round(arc_a, 4), arc_b=round(arc_b, 4),
                side_a=bool(set(_atom_sides.get(id(atom_a), ())) - {'F'}), side_b=bool(set(_atom_sides.get(id(atom_b), ())) - {'F'}))   # struck on a side or behind, by place: the field's report (`flanked`)
    return cas_a, cas_b, shocked_a, shocked_b


REARGUARD_PENALTY = 2  # [canonical: §A.12 — "Fast may rearguard at −2D Off"] "−2D" is two skill steps (one die-equivalent a step, the tree's conversion, `resolve_melee_pair`) off the pursuer's felling chance, i.e. a level on the routing unit's draw; read twice below


def pursuit_z(bout, tick, faction, slot, source='exit'):
    """The standard normal of one unit's chase (16_PESSIMIST_MB_rout_has_two_exits step 2): the field's `Draw` key re-mixed with
    `pursuit|source|bout|tick|side|unit slot` (`draw.H2`), as `contact_z` keys a contact. One key per purpose (A-30): a rally, a contact or another
    unit's chase never moves it. `source` is which chase: 'exit' (the rout's exit, `rout_exits`) or 'chase' (inside the bout, `battle_loop.chase_step`,
    a `target`), so the two on one tick for one pursuer do not draw one z."""
    return _draw.seeded(_draw.H2(rngsource.get().key, f"pursuit|{source}|{bout}|{tick}|{faction}|{slot}")).normal(0.0, 1.0)


def pursuit_damage(pursuer_unit, pursuer_atom, routing_unit, *, rearguard=False, tick=0, target=None, touching=None):
    """The men `pursuer_atom` of `pursuer_unit` fells in one chase of the routed `routing_unit`: the PLAIN CONTACT DRAW (`contact_casualties`) on a
    `ContactVector` built as the melee pair builds one (`contact_vector`), the pursuing body the attacker and the routing body the defender, their
    cells in the contact `touching` (`(the pursuer's, the runner's)`; None: every cell of the two), struck from the rear (`arc_d` = `OCTAGON_DMG_MULT['RED']`, the rear arc); the pursuer takes none ("cannot fight
    back"). No casualty scale, no pool and no `routing_unit.dr` is read: the felling chance is the table's, the armour the troop row's.
    THE ROW (B19.64, MBA-04 step 5): the `pursuit` matchup row's `first_tick` is read here on every call, as `resolve_melee_pair` reads a charge's:
    its `exposure_d` multiplies the routing body's exposure and its `levels_d` adds to the levels on its draw (the pursuer's offence terms,
    as in the pair). Its `exposure_a: 0.0` is the fleeing side's answer, none: the pursuer's own draw is not built, so a row that gave it a
    value would be read by nothing (the row is the declaration, as `rearguard` is the cost).
    The defender is the routing army's most numerous unit (its first on a tie) for the vector's arm, armour and skill; `men_d`, the draw's clip,
    is every man the routing army has left. `z` is `pursuit_z`, keyed on the army's `_bout`, `tick`, side, the pursuer's slot and which chase it is (exit or in-bout).
    WHO PURSUES is `orchestration.may_pursue`'s (mounted, or the `pursue` instruction), not `Army.speed`: the CALLER asks it (`rout_exits`, the
    multi-unit loop), since this module cannot import `orchestration` (the cycle `test_import_cycle_game_state_npe` counts). THE COST: a body that pursues and is not mounted (the `pursue` instruction on foot) fights at
    `REARGUARD_PENALTY` skill steps off, and so does a pursuit of a side that withdrew in order (`rearguard`); both stack
    [ASSUMPTION: UNDECIDED 4, two reads of one constant, each a level on the pursuer's felling chance].
    `target` (B19.59, the chase inside a bout): ONE broken unit of a routing army that stands, the defender in place of the army's most numerous
    unit, `men_d` its own men, and the routed test its own `routed` (the army's is not read). None: the army, as `rout_exits` calls it.
    Returns the men felled, 0 for a pursuer routed or disordered, or a routing army (or `target`) that is not routed. Nothing is applied: the caller
    lands them (`distribute_casualties`)."""
    if pursuer_unit.routed or pursuer_unit.disordered or pursuer_atom.routed or pursuer_atom.disordered or pursuer_atom.reforming:   # changing weapon: no blow, as `fights`
        return 0.0
    if not (routing_unit.routed if target is None else target.routed):
        return 0.0
    live = [a for a in (routing_unit.units if target is None else (target,)) if a.cur_troops > 0]
    men = sum(a.cur_troops for a in live)
    if not live or men <= 0:
        return 0.0
    target = max(live, key=lambda a: a.cur_troops)   # `max` keeps the first of equals
    levels = [-REARGUARD_PENALTY] * ((not is_mounted(pursuer_atom.troop_type)) + bool(rearguard))
    exposure = EXPOSURE_BASE * OCTAGON_DMG_MULT["RED"]   # a man in flight has left his wall, and his chaser is over it
    row = matchup_row(WILDCARD, WILDCARD, PURSUIT)   # B19.64: the `pursuit` row, read on every tick of a chase; none = the plain contact draw
    if row is not None:
        exposure *= row['first_tick']['exposure_d']
        if row['first_tick']['levels_d']:
            levels.append(row['first_tick']['levels_d'])
    mine, his = touching or (pursuer_atom.cell_ids(), target.cell_ids())
    vec = contact_vector(target, routing_unit, his, None, pursuer_atom, pursuer_unit, mine, None, None,
                         True, exposure, levels, side_on_d=True, over=True)
    if touching is None:
        vec = replace(vec, men_d=float(men))
    bout = getattr(pursuer_unit, '_bout', 0)
    slot = slot_of(pursuer_unit, pursuer_atom)
    z = pursuit_z(bout, tick, pursuer_unit.faction, slot, 'exit' if target is None else 'chase')
    cas = contact_casualties(vec, contact_table, z)
    trace_event('draw', tick=tick, side=pursuer_unit.faction, unit=getattr(pursuer_atom, 'name', None) or f"{pursuer_unit.name}:{slot}", kind='pursuit', band=degree_label(z, 0))
    return cas


def captured_share(pursuer_unit, pursuer_atom, routed_unit, routed_atom, tick=0):
    """Of the men a chase felled of `routed_atom` (a unit of `routed_unit`), the SHARE TAKEN ALIVE (B19.60, 26_MASS_BATTLE section 4; the source's `taken`):
    the pursuer's Discipline pool against `CAPTURED['ob']` on the one sampler (`roll_net_continuous`), graded on the one ladder (`degree_from_net`), the share the
    band's row of `CAPTURED['share']` (`references/troops.yaml: captured`: 0 on Failure, a quarter on Partial, a half on Success, three-quarters on Overwhelming).
    The draw is keyed on the field's `Draw` key, the bout, the routed side and the part's slot, and the purpose `captured` (A-30, `(field, part, "captured")`):
    nothing else moves it. A pursuer under the standing order "no prisoners" (`captured` 0, an order's behaviour) takes none and draws nothing. It changes
    nothing but the trace; `orchestration.captured_exits` is what lands it."""
    if pursuer_atom.captured == 0:
        return 0.0
    ob = CAPTURED['ob']
    slot = slot_of(routed_unit, routed_atom)
    key = _draw.H2(rngsource.get().key, f"captured|{getattr(routed_unit, '_bout', 0)}|{routed_unit.faction}|{slot}")
    net = roll_net_continuous(pool_of(pursuer_atom.eff_discipline, 0.0, 0.0, 1), rng=_draw.seeded(key))
    trace_event('draw', tick=tick, side=pursuer_unit.faction, unit=getattr(routed_atom, 'name', None) or f"{routed_unit.name}:{slot}", kind='captured', band=degree_label(net, ob))
    return CAPTURED['share'][degree_from_net(net, ob).value]


@dataclass(frozen=True)
class ContactVector:
    """The matchup vector: one contact and one receiving side `d` (the other is `a`), per tick (MBA §1.1). Every field belongs to the two bodies
    in contact; there is no side-wide value. `arm_d` and `armour_a` are the defender's arm and the attacker's armour: the table is keyed on
    the whole ordered pair of fighter types and a felling chance marginalised over either is undefined (`contact_table`'s signature).
    `men_d` is the men of the defender in the contact cells, the draw's upper clip (§1.3 step 5). `levels_d` are the named levels in
    skill steps that bear on the defender's felling chance (§1.3 step 2), the attacker's offence terms among them; there is no
    `levels_a` (B19.12: the attacker's levels ARE the defender's, and the other side's are the mirror vector's; `resolve_melee_pair`)."""
    arm_a: str
    armour_d: str
    skill_a: float
    skill_d: float
    rounds_d: float
    support_a: float
    exposure_d: float
    levels_d: tuple
    frontage: float
    men_d: float
    arm_d: str
    armour_a: str


def contact_mu_var(vec, table):
    """`(mu, var)` of the defender's casualties in one tick of one contact (§1.3 steps 1-4): the felling chance `h` read from `table` at
    `(arm_a, armour_d, skill_a, skill_d, rounds_d)`; `logit(h') = logit(h) + beta x sum(levels_d)`; `q = 1 - (1 - h')^(r x m)` with
    `r = exposure_d`, `m = support_a`; `mu = F x q`, `var = F x q x (1 - q)` with `F = frontage`. No second variance layer (A-77)."""
    if vec.frontage < 0 or vec.exposure_d < 0 or vec.support_a < 0:
        raise ValueError(f'frontage, exposure_d and support_a are counts and may not be negative: {vec!r}')
    pair = dict(arm_d=vec.arm_d, armour_a=vec.armour_a)
    h = table.felling_chance(vec.arm_a, vec.armour_d, vec.skill_a, vec.skill_d, vec.rounds_d, **pair)
    slope = table.beta(vec.arm_a, vec.armour_d, vec.skill_a, vec.skill_d, **pair)
    h2 = contact_table.expit(contact_table.logit(h) + slope * fmath.ltr_sum(vec.levels_d))
    q = 1.0 - fmath.powf(1.0 - h2, vec.exposure_d * vec.support_a)
    return vec.frontage * q, vec.frontage * q * (1.0 - q)


def contact_casualties(vec, table, z):
    """The defender's casualties in one tick of one contact: `clip(mu + z x sqrt(var), 0, men_d)` (§1.3 step 5), a continuous count (A-29).
    Pure: no RNG inside; `z` is the standard normal the keyed draw owner hands in (one key per purpose, A-30), and the vector is the only input."""
    mu, var = contact_mu_var(vec, table)
    return min(max(mu + z * fmath.sqrt(var), 0.0), max(vec.men_d, 0.0))
