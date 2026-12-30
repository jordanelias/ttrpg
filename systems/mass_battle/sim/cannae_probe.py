#!/usr/bin/env python3
"""cannae_probe.py -- can the field's own orders of battle produce the links of Cannae?

WHAT IT MEASURES. Cannae staged in the module's own entry (`massbattle.resolve_field`) with orders of battle built
ONLY from what a unit row offers: formation, post, posture, depth, and standing orders from the closed sets
(`orderofbattle.ORDER_TRIGGERS` / `ORDER_BEHAVIOURS`). Over n seeded fields per arm it counts who routed, how far the
centre gave ground, whether the wings and the horse reached the Roman foot, which orders fired and the failed stand
draws. The deployments are a tenth of Polybius' figures (3.113 to 3.117). Nothing in it names a side or a unit to
produce a result: the arms differ only in the Carthaginian order of battle.

  plan        the envelopment formation; the centre gives ground (`yielding`), the African wings hold and are released
              when the enemy comes within reach, the horse does not chase a broken enemy (so it stays on the field)
  wings_hold  THE CONTROL: the same field, the wings never released
  no_yield    the plan, but the centre stands instead of giving ground
  bait        the plan, but the centre starts giving ground only when the enemy comes within reach
  line        the same troops in one plain line, no standing order at all

HAND-RUN, and in no gate. It takes several minutes. From the repo root:

    PYTHONHASHSEED=0 PYTHONPATH=. python systems/mass_battle/sim/cannae_probe.py [arm ...] [--seeds N] [--first-seed S] [--depth D] [--lights] [--rows]

`--lights` adds each side's light missile troops, which opens the field to their range.

FIGURES ARE REPORTED IN `proposals/2026-12-25-mb-movement-and-routes.md` (sections 2 and 3) and
`proposals/2026-12-25-mb-movement-and-routes_part3.md` (section 6), `ED-MB-0165`.

WHAT IT DOES NOT SHOW. The field is built by hand: it is evidence that an act EXECUTES, not that the game forms this
field. Being "struck" on a flank is geometric (cells within reach, off the line of advance); a wing that stands while
the enemy comes up beside it counts.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from engine.dice_engine import draw

from engine.season.queries.inputs import MassBattleInput  # noqa: E402
from modules.mass_battle import massbattle  # noqa: E402
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow  # noqa: E402
from modules.mass_battle.resolution import tracing  # noqa: E402

ARMS = ('plan', 'wings_hold', 'no_yield', 'bait', 'line')

# Every troop count below is a tenth of Polybius' figure (3.113 to 3.117); every other number is the probe's own
# reading, place or count. None is a game magnitude.


def rome(depth, lights):
    """Side A. Deep, aggressive centre; horse on both wings (the line formation's default posts for mounted: left, right).
    `depth` is in cells; 4 gives the Roman foot the same frontage as the Carthaginian foot line (Polybius 3.113: deeper,
    not wider)."""
    foot = [UnitRow(f'legions_{i}', 'heavy_infantry', 2350, depth=depth, posture='aggressive') for i in (1, 2, 3)]  # [GROUNDED: Polybius 3.113, at a tenth]
    horse = [UnitRow('roman_horse', 'cavalry', 250, posture='aggressive'),  # [GROUNDED: Polybius 3.117, at a tenth]
             UnitRow('allied_horse', 'cavalry', 350, posture='aggressive')]  # [GROUNDED: Polybius 3.113, at a tenth]
    extra = [UnitRow('velites', 'skirmishers', 400)] if lights else []  # [GROUNDED: Polybius 3.113, at a tenth]
    return OrderOfBattle(tuple(foot + horse + extra), strategy='line', formation='line')


def carthage(arm, lights):
    """Side B, by arm (see the module docstring)."""
    if arm == 'line':
        centre = [UnitRow(f'centre_{i}', 'spearmen', 1200) for i in (1, 2)]  # [GROUNDED: Polybius 3.114, at a tenth]
        wings = [UnitRow(f'africans_{s}', 'heavy_infantry', 600) for s in ('l', 'r')]  # [GROUNDED: Polybius 3.114, at a tenth]
        horse = [UnitRow('heavy_horse', 'cavalry', 650), UnitRow('numidians', 'light_cavalry', 350)]  # [GROUNDED: Polybius 3.113, at a tenth]
        extra = [UnitRow('slingers', 'sling', 300)] if lights else []  # [GROUNDED: Polybius 3.113, at a tenth]
        return OrderOfBattle(tuple(centre + wings + horse + extra), strategy='line', formation='line')
    if arm == 'no_yield':
        centre_orders = ()
    elif arm == 'bait':
        centre_orders = (('enemy_range:4', {'yielding': True}),)
    else:
        centre_orders = (('immediate', {'yielding': True}),)
    centre = [UnitRow(f'centre_{i}', 'spearmen', 1200, post='centre', standing_orders=centre_orders) for i in (1, 2)]  # [GROUNDED: Polybius 3.114, at a tenth]
    release = () if arm == 'wings_hold' else (('enemy_range:6', {'stance': 'aggressive'}),)
    wings = [UnitRow(f'africans_{s}', 'heavy_infantry', 600, post=p, posture='hold', standing_orders=release)  # [GROUNDED: Polybius 3.114, at a tenth]
             for s, p in (('l', 'left'), ('r', 'right'))]
    # The horse carry the order to go round the enemy (`Flanker`, the `envelop` instruction): at Cannae they rode round behind the Roman foot (Polybius 3.116).
    horse = [UnitRow('heavy_horse', 'cavalry', 650, role='Flanker', post='left', posture='aggressive', standing_orders=(('enemy_broken', {'pursue': False}),)),  # [GROUNDED: Polybius 3.113 and 3.116, at a tenth]
             UnitRow('numidians', 'light_cavalry', 350, role='Flanker', post='right', posture='aggressive', standing_orders=(('enemy_broken', {'pursue': False}),))]  # [GROUNDED: Polybius 3.113 and 3.116, at a tenth]
    extra = [UnitRow('slingers', 'sling', 300)] if lights else []  # [GROUNDED: Polybius 3.113, at a tenth]
    return OrderOfBattle(tuple(centre + wings + horse + extra), strategy='envelopment', formation='envelopment')


def record(arm, depth, lights, max_bouts=6):  # [JUSTIFIED: the probe's own limit on the field's length]
    return MassBattleInput(weights=((10,), (10,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None, origin=None,  # [JUSTIFIED: even weights, no fort, neutral stances]
                           geography={}, condition_scale=1000, orders_of_battle=(rome(depth, lights), carthage(arm, lights)),  # [JUSTIFIED: the scale a share is quantised onto]
                           max_bouts=max_bouts)


def _cells(sub):
    return [c['pos'] for c in sub['cells'] if c['troops'] > 0]


def _centroid(ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)) if ps else None


def fight(arm, seed, depth, lights):
    inp = record(arm, depth, lights)
    with tracing(spatial=True) as rec:
        out = massbattle.resolve_field(inp, draw.seeded(draw.H2('cannae', seed)))
    snaps = [e for e in rec if e['cat'] == 'positions']
    a_names, b_names = ([u.name for u in oob.units] for oob in inp.orders_of_battle)
    m = {'ended': out.ended, 'bouts': out.bouts, 'ticks': out.ticks, 'rome_share': out.attacker.share, 'carthage_share': out.defender.share,
         'rome_routed': out.attacker.routed, 'carthage_routed': out.defender.routed,
         'orders_fired': [(t, u, tr) for t, u, tr in out.report.orders_fired],
         'flanked_phases': [p.flanked for p in out.report.phases]}
    # link observables, from the per-tick positions (geometry only; Rome advances toward -row, so its rear is +row)
    first = snaps[0]
    b0 = {n: _centroid(_cells(s)) for n, s in zip(b_names, first['b']['subunits'])}
    gave = {n: 0.0 for n in b_names}
    routed_at = {}
    contact = {}
    for k, e in enumerate(snaps):
        bs = dict(zip(b_names, e['b']['subunits']))
        as_ = dict(zip(a_names, e['a']['subunits']))
        for n, s in list(bs.items()) + list(as_.items()):
            if s['routed'] and n not in routed_at:
                routed_at[n] = k + 1
        for n in ('centre_1', 'centre_2'):
            c = _centroid(_cells(bs[n]))
            if c and not bs[n]['routed']:
                gave[n] = max(gave[n], b0[n][0] - c[0])          # Carthage faces +row; giving ground is moving toward -row
        standing_b = [(bn, _cells(s)) for bn, s in bs.items() if not s['routed']]
        # where each Carthaginian body touches the Roman FOOT, read against Rome's line of advance (-row): bearing from the Roman cell to the striker
        for an in a_names[:3]:  # [JUSTIFIED: the three Roman foot units, listed first]
            if as_[an]['routed']:
                continue
            for ap in _cells(as_[an]):
                for bn, b_cells in standing_b:
                    for bp in b_cells:
                        dr, dc = bp[0] - ap[0], bp[1] - ap[1]
                        if dr * dr + dc * dc <= 1.6 * 1.6:  # [JUSTIFIED: the probe's own touching distance]
                            ang = math.degrees(math.atan2(abs(dc), -dr))      # 0 = dead ahead of the Roman (toward -row), 180 = dead astern
                            kind = 'front' if ang < 60 else ('flank' if ang <= 120 else 'rear')  # [JUSTIFIED: the probe's own front, flank and rear bearings]
                            contact.setdefault(bn, {}).setdefault(kind, 0)
                            contact[bn][kind] += 1
    m['centre_gave_rows'] = {n: round(v, 2) for n, v in gave.items() if n.startswith('centre')}  # [JUSTIFIED: print rounding]
    m['routed_at_tick'] = routed_at
    m['contact_cellticks_on_roman_foot'] = contact
    m['wings_struck_flank_or_rear'] = sum(contact.get(n, {}).get('flank', 0) + contact.get(n, {}).get('rear', 0) for n in ('africans_l', 'africans_r'))
    m['horse_struck_rear'] = sum(contact.get(n, {}).get('rear', 0) for n in ('heavy_horse', 'numidians'))
    m['horse_struck_any'] = sum(sum(contact.get(n, {}).values()) for n in ('heavy_horse', 'numidians'))
    m['stand_draws'] = {}
    for (_b, _t, side, _unit, kind, band) in out.report.draws:
        if kind == 'stand':
            m['stand_draws'].setdefault(side, {}).setdefault(band, 0)
            m['stand_draws'][side][band] += 1
    m['roman_parts'] = [(p.id, p.share, p.routed, round(p.fight_loss, 3), round(p.pursuit_loss, 3), round(p.captured, 3), p.ended)  # [JUSTIFIED: print rounding]
                        for p in out.attacker.parts]
    return m


def summary(arm, n, first_seed, depth, lights):
    rs = [fight(arm, s, depth, lights) for s in range(first_seed, first_seed + n)]
    agg = {'arm': arm, 'n': n,
           'ended': {k: sum(r['ended'] == k for r in rs) for k in sorted({r['ended'] for r in rs})},
           'rome_routed': sum(r['rome_routed'] for r in rs), 'carthage_routed': sum(r['carthage_routed'] for r in rs),
           'mean_rome_share': round(statistics.mean(r['rome_share'] for r in rs), 1),
           'mean_carthage_share': round(statistics.mean(r['carthage_share'] for r in rs), 1),
           'mean_bouts': round(statistics.mean(r['bouts'] for r in rs), 2),  # [JUSTIFIED: print rounding]
           'centre_gave_rows_mean': round(statistics.mean(v for r in rs for v in r['centre_gave_rows'].values()), 2),  # [JUSTIFIED: print rounding]
           'centre_routed_fields': sum(1 for r in rs if any(n_.startswith('centre') for n_ in r['routed_at_tick'])),
           'fields_wings_struck_flank_or_rear': sum(r['wings_struck_flank_or_rear'] > 0 for r in rs),
           'fields_horse_struck_roman_foot_rear': sum(r['horse_struck_rear'] > 0 for r in rs),
           'fields_horse_struck_roman_foot_at_all': sum(r['horse_struck_any'] > 0 for r in rs),
           'fields_roman_horse_routed': sum(1 for r in rs if 'roman_horse' in r['routed_at_tick'] or 'allied_horse' in r['routed_at_tick']),
           'fields_wing_order_fired': sum(1 for r in rs if any(u.startswith('africans') for _t, u, _tr in r['orders_fired'])),
           'stand_failures_rome': sum(r['stand_draws'].get('A', {}).get('Failure', 0) for r in rs),
           'stand_failures_carthage': sum(r['stand_draws'].get('B', {}).get('Failure', 0) for r in rs),
           'roman_depth': depth, 'lights': lights}
    return agg, rs


def main(argv=None):
    ap = argparse.ArgumentParser(description="Hand-run staged Cannae for the mass-battle module.")
    ap.add_argument('arms', nargs='*', help=f"any of: {', '.join(ARMS)} (default: all)")
    ap.add_argument('--seeds', type=int, default=30, help="fields per arm")  # [JUSTIFIED: the probe's own field count]
    ap.add_argument('--first-seed', type=int, default=0, help="first seed")  # [JUSTIFIED: the probe's first seed]
    ap.add_argument('--depth', type=int, default=4, help="Roman foot depth in cells")  # [JUSTIFIED: the probe's own depth, see `rome`]
    ap.add_argument('--lights', action='store_true', help="add each side's light missile troops")
    ap.add_argument('--rows', action='store_true', help="also print the first three fields of each arm in full")
    args = ap.parse_args(argv)
    unknown = [a for a in args.arms if a not in ARMS]
    if unknown:
        ap.error(f"unknown arm(s): {', '.join(unknown)}")
    for arm in args.arms or ARMS:
        agg, rs = summary(arm, args.seeds, args.first_seed, args.depth, args.lights)
        print(json.dumps(agg), flush=True)
        if args.rows:
            for r in rs[:3]:  # [JUSTIFIED: a sample of three]
                print(json.dumps(r, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
