"""core/volley.py -- Phase 2 volley: the range-band missile model (B19.51, MBA-05; MBA §3.1 steps 1-5).

`_atom_distance` and `_volley_density_mult` are the helpers only `volley_phase` calls; they moved here from `orchestration.py` with
it (B19.10, ED-1043) so this module imports nothing from `orchestration` (no cycle). A flag read here is read from THIS module's
namespace: a test that flips one patches it here.

THE MODEL, for each shooting body `s` and the body `d` it picks, in tick `t`:
  band      the shot's distance as a share of the arm's maximum range, against `contact.missile.bands` (close, effective, long): a RANGE BAND
            is that share of the maximum, never a distance in cells of its own;
  shots     `S = men x shots_per_tick[arm]` (the ammunition rule and the no-volley-in-contact rule unchanged);
  hits      `Hh = S x hit[arm, band] x density_d x cover_d x profile_d` (`density_d` is `_volley_density_mult`, `cover_d` the army's `cover`
            the contact draw reads, `profile_d` the target's size class, foot or mounted);
  felling   `f[arm, armour_d]`; a mounted target's `1 - (1 - f_rider) x (1 - f_horse)`, the horse unarmoured (a hit on the horse puts the rider out);
  the draw  `C = clip(mu + z x sqrt(var), 0, men_d)`, `mu = Hh x f`, `var = Hh x f x (1 - f)`, `z` keyed `(field, bout, tick, shooter, target,
            "volley")` on the field's `Draw` (`volley_z`, A-30): it takes nothing from the field's stream. `C` is a count of men (A-29).
Every shooter in range contributes, so the square law holds by construction. The values are `references/troops.yaml: contact.missile` (seeds,
magnitudes uncalibrated), read through `contact_table.value`."""
from engine.dice_engine import draw as _draw  # the one keyed draw (B06): the volley's `z`
from engine.dice_engine import fmath
from modules.mass_battle import rngsource
from modules.mass_battle.config import *
from modules.mass_battle.core import contact_table
from modules.mass_battle.core.contact_draw import fighter
from modules.mass_battle.resolution import trace_event
from modules.mass_battle.troop_types.table import DEFAULT_MISSILE_ARM, is_mounted, volley_arm, volley_range

__all__ = ['volley_phase', 'volley_z', 'volley_mu_var', 'volley_casualties', '_atom_distance', '_volley_density_mult']

MISSILE_BANDS = ('close', 'effective', 'long')   # the three names `contact.missile.hit.<arm>` is keyed by; the edges are `contact.missile.bands`


# [canonical: mass_battle_v30.md §A.7 Phase 2 — Volley fires before Manoeuvre.
#  PP-503: Volley pool = Power dice. Net successes − ranged DR = Size loss.
#  ⚠ PP-503's "vs TN 6" is SUPERSEDED — TN is 7 always (ED-MB-0066, under ED-IN-0196).
#  Damage recorded in Phase 2 but APPLIED at Phase 6 Step 1 (simultaneous with engagement).]

def _atom_distance(atom_a, atom_b):
    """Nearest-cell distance between two atoms. Chebyshev (king-move) on the integer grid; EUCLIDEAN on the
    coordinate field (FIELD_MOVEMENT) so a diagonal approach is not counted 'free' — circular range rings
    (movement-substrate review 06, finding 1 / migration S2). Byte-exact OFF (the Chebyshev branch)."""
    cells_a = atom_a.cells()
    cells_b = atom_b.cells()
    if not cells_a or not cells_b:
        return float('inf')
    best = float('inf')
    for (ra, ca) in cells_a:
        for (rb, cb) in cells_b:
            d = fmath.hypot(ra - rb, ca - cb) if FIELD_MOVEMENT else max(abs(ra - rb), abs(ca - cb))
            if d < best:
                best = d
                if best == 0:
                    return 0
    return best


def volley_z(bout, t, side, slot_s, slot_d):
    """The standard normal of one body's volley in one tick (MBA §3.1 step 5): the field's `Draw` key re-mixed with
    `volley|bout|tick|shooter|target` (`draw.H2`) and read by `Draw.normal` on its own key. One key per purpose (A-30): it takes nothing from
    the field's stream, so a replay reproduces the tick and no other draw re-keys it. `bout` is the army's `run_battle` count, `side` the
    shooting army's side ('A' or 'B': the first or second army `volley_phase` is handed), `slot_s`/`slot_d` the two bodies' places in their armies."""
    key = _draw.H2(rngsource.get().key, f"volley|{bout}|{t}|{side}{slot_s}|{slot_d}")
    return _draw.seeded(key).normal(0.0, 1.0)


def _band(distance, greatest):
    """The range band of a shot `distance` cells off from an arm whose range ends at `greatest`: `contact.missile.bands` are the shares of the
    arm's maximum that close and effective end at; the rest is long."""
    close_edge, effective_edge = contact_table.value('missile.bands')
    share = distance / greatest
    return MISSILE_BANDS[0] if share <= close_edge else (MISSILE_BANDS[1] if share <= effective_edge else MISSILE_BANDS[2])


def _rate_arm(arm):
    """The arm whose seeds a body shoots by: its own where `contact.missile` carries a seed for it, else `DEFAULT_MISSILE_ARM`'s (the tree's
    own precedent for a body with no arm of its own, `table.volley_arm`). [ASSUMPTION: the sling, javelin and siege arms carry no `hit`,
    `shots_per_tick` or `felling_per_hit` seed yet (B19a.01) and shoot by the bow's -- basis: the troop file's own comment ("Only `bow` and
    `crossbow` carry seeds"); `volley_range` still reads the arm's own range; reversible: a seed row per arm in `references/troops.yaml`.]"""
    try:
        contact_table.status(f'missile.hit.{arm}.close')
        return arm
    except ValueError:
        return DEFAULT_MISSILE_ARM


def _felling_per_hit(arm, armour, mounted):
    """`f[arm, armour_d, mounted_d]` (MBA §3.1 step 4): the seed table's chance one hit fells a man of `armour`; a mounted target's hit on the
    horse puts the rider out too, `1 - (1 - f_rider) x (1 - f_horse)`, the horse unarmoured [ASSUMPTION: no troop row carries horse armour]."""
    f = contact_table.value(f'missile.felling_per_hit.{arm}.{armour}')
    if mounted:
        f = 1.0 - (1.0 - f) * (1.0 - contact_table.value(f'missile.felling_per_hit.{arm}.none'))
    return f


def volley_mu_var(men, arm, band, density, cover, mounted, armour):
    """`(mu, var)` of the men one body of `men` of `arm` fells in one tick at a body of `armour` armour in `band` (MBA §3.1 steps 2-5):
    `Hh = men x shots_per_tick x hit[arm, band] x density x cover x profile`, `f` from `_felling_per_hit`, `mu = Hh x f`, `var = Hh x f x (1 - f)`.
    Pure: the missile seeds are the only table it reads."""
    arm = _rate_arm(arm)
    hits = (men * contact_table.value(f'missile.shots_per_tick.{arm}') * contact_table.value(f'missile.hit.{arm}.{band}') * density * cover
            * contact_table.value('missile.profile.mounted' if mounted else 'missile.profile.foot'))
    f = _felling_per_hit(arm, armour, mounted)
    return hits * f, hits * f * (1.0 - f)


def volley_casualties(mu, var, men_d, z):
    """The men felled in one volley: `clip(mu + z x sqrt(var), 0, men_d)` (MBA §3.1 step 5), a continuous count (A-29). Pure: no RNG inside; `z` is
    the standard normal the keyed draw owner hands in."""
    return min(max(mu + z * fmath.sqrt(var), 0.0), max(men_d, 0.0))


def _volley_density_mult(target_unit):
    """Missile-vulnerability of the TARGET formation: packed/deep columns catch overshoot and
    cannot disperse, so they bleed more under volley (Carrhae/Agincourt/Crecy); a dispersed or
    shallow line takes far fewer hits. 1.0 at the reference line density. Ranged-only path ->
    the melee gauge never reaches it (byte-exact).
    [bottom-up: col_grid density = troops/cell x ranks. historical anchor: massed-formation missile losses.]"""
    if not MB_VOLLEY_DENSITY_ENABLED:
        return 1.0
    grid = getattr(target_unit, 'col_grid', None)
    if not grid:
        return 1.0
    mean_density = sum(b.density for b in grid) / len(grid)
    return max(MB_VOLLEY_DENSITY_FLOOR, min(MB_VOLLEY_DENSITY_CAP, mean_density / MB_VOLLEY_DENSITY_REF))

def volley_phase(unit_a, unit_b, tick=0):
    """Phase 2 Volley. Each ranged atom selects nearest in-range enemy atom and fires.
    Returns dict of the men felled on each side (applied simultaneously at end of turn): `loss_a`/`loss_b` are the sums of the bodies' drawn
    casualties `C` (module docstring); `tick` is the tick the draws' keys carry (`battle_loop.run_battle` passes it; a lone call reads tick 0).
    [canonical: mass_battle_v30.md §A.7 Phase 2 Volley fires before Manoeuvre; the casualty law is MBA §3.1]
    """
    if not VOLLEY_ENABLED:
        return {"loss_a": 0, "loss_b": 0, "shots": 0}

    loss_a = loss_b = 0
    shots = 0

    bout = getattr(unit_a, '_bout', 0)

    def fire(shooter_atom, shooter_unit, target_unit, side):
        """Pick nearest in-range target atom and draw the men its volley fells there (the module docstring's model); `side` is the shooting
        army's place in the call ('A' or 'B'), part of the draw's key."""
        if shooter_atom.unit_type != "ranged":
            return 0, None
        # [DG-2 §2.3/2.5, Jordan-ruled "build it now" 2026-07-08] "No volleying while yielding" --
        # a body actively repositioning doesn't also fire, matching the existing 'kite' precedent.
        # `yield_active` is already melee-only-gated, so this only ever fires for a ranged atom in
        # the (currently unreachable, by construction) case its unit_type somehow flips mid-battle;
        # kept for defence-in-depth, not because it's expected to trigger today.
        if shooter_atom.yield_active:
            return 0, None
        # [A6, ED-MB-0067 Part A -- squad-engagement synthesis, "Missile ammunition and resupply"]
        # Ammunition: a subunit out of volleys stops contributing missile output entirely -- there
        # is no melee-fallback concept for a 'ranged' unit_type in this sim (confirmed by grep for a
        # stance/profile switch keyed on ammo), so "stops firing" is the whole effect.
        # Unit.eff_volleys (own-else-inherited-Army) -- NOT a per-column-block
        # ledger: ammo tracked on a column position other units could occupy would either regenerate for free
        # (MB_CLOSE_RANKS=1) or stop being metered (MB_CLOSE_RANKS=0) -- see percell._ColBlock's own note and
        # Unit.volleys' own note.
        if MB_AMMO_ENABLED and shooter_atom.eff_volleys <= 0:
            return 0, None
        target_atoms = target_unit.units
        # [B19.21] The shooter's reach is its own arm's `range` (`references/troops.yaml: arms.<key>.range`), no longer one band for every arm.
        least, greatest = volley_range(shooter_atom.troop_type)
        # E (atomized archer targeting): an archer ORDERED to a specific or weakest target fires at IT when
        # in range, else the nearest -- so archers can be directed at a flanker / priority unit. Gated by
        # MB_VOLLEY_TARGETING + an explicit order; default (no order) = nearest (the exact prior logic) ->
        # byte-exact. The ORDERED portion is concentrated on the target subunit downstream (apply_to_subunit);
        # unordered fire stays faction-spread. [canonical: longbow fire discipline, Crecy/Agincourt; §A.7.]
        _ordered = None
        if MB_VOLLEY_TARGETING:
            _oti = getattr(shooter_atom, 'order_target_idx', None)
            if _oti is not None and _oti < len(target_atoms):
                _ordered = target_atoms[_oti]
            elif getattr(shooter_atom, 'target_condition', None) == 'weakest':
                _cand = [t for t in target_atoms if t.cur_troops > 0
                         and least <= _atom_distance(shooter_atom, t) <= greatest]
                if _cand:
                    _ordered = min(_cand, key=lambda t: sum(t.cell_troops.values()) if t.cell_troops else 0)
        best_target = None
        best_dist = float('inf')
        if _ordered is not None and _ordered.cur_troops > 0 and least <= _atom_distance(shooter_atom, _ordered) <= greatest:
            best_target = _ordered
            best_dist = _atom_distance(shooter_atom, _ordered)
        else:
            for t in target_atoms:
                if t.cur_troops <= 0:
                    continue   # a wiped atom is no target: the volley goes to the next in range (it lands on its atom, not the army)
                d = _atom_distance(shooter_atom, t)
                if least <= d <= greatest and d < best_dist:
                    best_dist = d
                    best_target = t
        if best_target is None:
            return 0, None
        # THE MODEL (B19.51, MBA §3.1): the band from the distance as a share of the arm's maximum, the hits from the body's men and its arm's
        # seeds, the felling chance from the target's own armour tier and whether it is mounted (`contact_draw.fighter`, the one reading of
        # a body's armour), and one draw on the volley's own key. The shooter's men are its live men (`cur_troops`), the clip the target's.
        # Every shooter in range contributes (the square law by construction); no pool, no `dr`, no `K_SQUARE x eff_size`.
        band = _band(best_dist, greatest)
        dens = _volley_density_mult(target_unit)
        _arm, armour_d, _skill = fighter(best_target)
        mu, var = volley_mu_var(shooter_atom.cur_troops, volley_arm(shooter_atom.troop_type), band, dens, getattr(target_unit, 'cover', 1.0),
                                is_mounted(best_target.troop_type), armour_d)
        slot_s = next(i for i, u in enumerate(shooter_unit.units) if u is shooter_atom)
        slot_d = next(i for i, u in enumerate(target_atoms) if u is best_target)
        z = volley_z(bout, tick, side, slot_s, slot_d)
        out = volley_casualties(mu, var, best_target.cur_troops, z)
        # [A6] Decrement THIS shooter's own ammo on every tick it actually fires (a real target was
        # found and a shot resolved) -- not merely eligible to. drain_volleys floors at 0.
        if MB_AMMO_ENABLED:
            shooter_atom.drain_volleys(1)
        trace_event('volley', shooter=getattr(shooter_unit, 'name', '?'), d=best_dist, band=band, mu=round(mu, 3), var=round(var, 3),
                    z=round(z, 3), dens=round(dens, 3), loss=round(out, 2))
        return out, best_target

    landed_a = []   # (target atom, men felled): every draw lands on the atom it was drawn on (`best_target`), not on the army
    landed_b = []
    for atom in unit_a.units:
        dmg, tgt = fire(atom, unit_a, unit_b, 'A')
        if tgt is not None:
            loss_b += dmg
            shots += 1
            landed_b.append((tgt, dmg))
    for atom in unit_b.units:
        dmg, tgt = fire(atom, unit_b, unit_a, 'B')
        if tgt is not None:
            loss_a += dmg
            shots += 1
            landed_a.append((tgt, dmg))

    return {"loss_a": loss_a, "loss_b": loss_b, "shots": shots,
            "landed_a": landed_a, "landed_b": landed_b}
