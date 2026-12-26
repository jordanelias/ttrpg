#!/usr/bin/env python3
"""movement_probe.py -- how do bodies move on the mass-battle field, and what does a blow from the side or rear do?

WHAT IT MEASURES, on small hand-built fields fought through the module's `run_battle` (`preset`: whole fields through `resolve_field`). One section per question, run
in this order when none is named:

  speeds           cells a tick by troop type, with its discipline
  diag             a routed step straight ahead against a diagonal one
  longleg          a route 20 cells sideways, in an army whose field runs one bout and six
  route_then_file  the column a unit keeps after its route ends and it advances
  routstand        how far a broken unit moves, and the unit behind it
  ret              does the winning horse come back onto the enemy foot, with and without a no-pursuit order
  ring             a defender struck from the front, two sides, three, four
  line             line against line, aligned and offset: the stand draws on interior and end units
  envelop          the sim harness's envelopment preset, wings released and wings frozen (the control)
  arc              one attacker on the front, the flank and the rear: stand draws, wins, damage multiplier
  march            a lone Discipline 5 body sent obliquely at a far enemy: cells made in 36 ticks, against straight ahead
  preset           the balanced doctrine's army of 2,000 against its army of 1,500 in whole fields: how many end undecided

HAND-RUN, and in no gate. From the repo root:

    PYTHONHASHSEED=0 PYTHONPATH=. python systems/mass_battle/sim/movement_probe.py [section ...] [--fields N] [--first-seed S]

FIGURES ARE REPORTED IN `proposals/2026-12-25-mb-movement-and-routes.md` (sections 2 and 3) and
`proposals/2026-12-25-mb-movement-and-routes_part3.md` (section 6), `ED-MB-0165`; `march` and `preset` are the two checks of
`proposals/2026-12-25-mb-movement-formation-frontage-audit_part4.md` section 6 row 2, `ED-MB-0166`.

WHAT IT DOES NOT SHOW. Every field here is built by hand: it is evidence that an act EXECUTES, not that the game
forms that field. No balance claim follows from it.
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from engine.dice_engine import draw

import modules.mass_battle.orchestration as orch  # noqa: E402
from engine.season.queries.inputs import MassBattleInput  # noqa: E402
from modules.mass_battle import massbattle, rngsource  # noqa: E402
from modules.mass_battle.geometry import CELL_RADIUS  # noqa: E402
from modules.mass_battle.hierarchy.units import Army, Order, Unit  # noqa: E402
from modules.mass_battle.orchestration import run_battle  # noqa: E402
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow  # noqa: E402
from modules.mass_battle.resolution import tracing  # noqa: E402
from modules.mass_battle.troop_types import table  # noqa: E402
from modules.mass_battle.troop_types.registry import ROLE_OF, stats_for  # noqa: E402
from systems.mass_battle.sim.engine import build_army, build_envelopment  # noqa: E402

# Every number below is a size, place or count chosen for the probe's own hand-built fields; none is a game magnitude.


def army(name, faction, units, disc=5, morale=6, command=4):  # [JUSTIFIED: the probe's own army sheet]
    return Army(name=name, faction=faction, power=4, command=command, discipline=disc, discipline_start=disc,  # [JUSTIFIED: the probe's own army sheet]
                morale=morale, morale_start=morale, units=units)


def unit(tt, row, col, adv, troops=400, width=8, depth=2, **kw):  # [JUSTIFIED: the probe's own body size]
    return Unit.of_type(tt, 'Line', 2, (row, col), troops=troops, width=width, depth=depth, advance_dir=adv, **kw)  # [JUSTIFIED: the probe's own tier]


def seeded(name, s):
    return rngsource.using(draw.seeded(draw.H2(name, s)))


def centroid_of(snap_sub):
    ps = [c['pos'] for c in snap_sub['cells']]
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)) if ps else None


def positions(rec):
    return [e for e in rec if e['cat'] == 'positions']


def fight_bouts(ua, ub):
    """Up to three bouts, stopping when a side is out; the last bout's result."""
    for _b in range(3):  # [JUSTIFIED: the probe's own run length]
        res = run_battle(ua, ub, max_ticks=18)  # [JUSTIFIED: the probe's own run length]
        if ua.routed or ub.routed or ua.rallied or ub.rallied:
            break
    return res


def far_holder(col_shift=0):
    """A small enemy a long way off, holding: something for the measured side to advance on. `col_shift` moves it along
    the columns."""
    return army('B', 'B', [unit('heavy_infantry', 40, 100 + col_shift, 1, stance='hold')])  # [JUSTIFIED: the probe's own far-off body]


def speeds(seed, fields):
    out = {}
    for tt in ('levy', 'skirmishers', 'light_infantry', 'spearmen', 'heavy_infantry', 'pike', 'archers', 'infantry',
               'knights_templar', 'light_cavalry', 'mounted_archers', 'cavalry'):
        try:
            su = unit(tt, 200, 100, -1)  # [JUSTIFIED: the probe's own start square]
        except Exception:
            out[tt] = 'ERR'
            continue
        ua = army('A', 'A', [su])
        ub = far_holder()
        with seeded('probe_speed_preset', seed), tracing() as rec:
            run_battle(ua, ub, max_ticks=5)  # [JUSTIFIED: the probe's own run length]
        tr = [centroid_of(e['a']['subunits'][0]) for e in positions(rec)]
        st = stats_for(tt)
        # the first tick is left out of the rate
        out[tt] = ((st or {}).get('discipline'), round(math.hypot(tr[-1][0]-tr[1][0], tr[-1][1]-tr[1][1])/(len(tr)-2), 3))  # [JUSTIFIED: first tick left out]
    print('SPEED cells/tick (discipline, speed):', json.dumps(out))


def diag(seed, fields):
    def spd(off):
        su = unit('levy', 200, 100, -1, discipline=5)  # [JUSTIFIED: the probe's own body]
        # reaches into the unit: its anchor is read to lay the route from where it stands, and read again for the step
        ar, ac = su._node_anchor
        su.orders = (Order('immediate', {'route': ((ar+off[0], ac+off[1]),)}),)
        ua = army('A', 'A', [su])
        ub = far_holder()
        with seeded('dbg', seed):
            run_battle(ua, ub, max_ticks=2)
        a = su._node_anchor
        return round(math.hypot(a[0]-ar, a[1]-ac)/2, 3)  # [JUSTIFIED: per tick over the two ticks run]
    print('STEP cells/tick over 2 ticks: ahead', spd((-6, 0)), 'diagonal', spd((-6, 6)))  # [JUSTIFIED: the probe's own waypoints]


def longleg(seed, fields):
    """A foot unit (discipline 4) in an army whose field runs one or six bouts, routed 20 cells sideways: where is it
    after 4 calls of 18 ticks?"""
    res = {}
    for bouts in (1, 6):  # [JUSTIFIED: the two field lengths compared]
        su = unit('heavy_infantry', 200, 100, -1)  # [JUSTIFIED: the probe's own start square]
        sib = unit('heavy_infantry', 200, 140, -1)  # [JUSTIFIED: the probe's own start square]
        # reaches into the unit: anchor, route budget, route and route index are read straight off it
        ar, ac = su._node_anchor
        su.orders = (Order('immediate', {'route': ((ar, ac - 20),)}),)  # [JUSTIFIED: the probe's own route]
        ua = army('A', 'A', [su, sib])
        ub = far_holder()
        ua.max_bouts = ub.max_bouts = bouts
        with seeded('longleg', seed), tracing(spatial=False) as rec:
            for _b in range(4):  # [JUSTIFIED: the probe's own run length]
                run_battle(ua, ub, max_ticks=18)  # [JUSTIFIED: the probe's own run length]
        ev = [e['cat'] for e in rec if e['cat'].startswith('route')]
        a = su._node_anchor
        res[bouts] = {'budget': su._route_speed_budget(), 'moved_cols': round(ac - a[1], 2), 'rows_moved': round(ar - a[0], 2),  # [JUSTIFIED: print rounding]
                      'route_events': ev, 'route_left': len(su.route) - su._route_idx}
    print('LONGLEG 20 cells sideways, 72 ticks:', json.dumps(res))


def route_then_file(seed, fields):
    """A unit with a sibling finishes a route 6 cells to one side, then advances: once with the enemy ahead of the
    column it deployed on, once with the enemy ahead of the column its route ends on."""
    side = -6  # [JUSTIFIED: the probe's own route]

    def go(enemy_shift, ticks):
        """The unit's column offset from deployment at each tick, and the tick its route ended (None: it did not)."""
        su = unit('heavy_infantry', 200, 100, -1, discipline=5)  # [JUSTIFIED: the probe's own body]
        sib = unit('heavy_infantry', 200, 140, -1, discipline=5)  # [JUSTIFIED: the probe's own body]
        ar, ac = su._node_anchor
        su.orders = (Order('immediate', {'route': ((ar, ac + side),)}),)
        ua = army('A', 'A', [su, sib])
        ub = far_holder(enemy_shift)
        cols, ended = [], []
        # patches the engine: `orchestration.turn_to_face_aggressors` is wrapped to read the unit's column once a tick,
        # and put back afterwards
        real = orch.turn_to_face_aggressors

        def hook(a, b):
            r = real(a, b)
            cols.append(round(su._node_anchor[1] - ac, 2))  # [JUSTIFIED: print rounding]
            if su.route and su._route_idx >= len(su.route):
                ended.append(len(cols))
            return r
        orch.turn_to_face_aggressors = hook
        try:
            with seeded('rtf', seed):
                run_battle(ua, ub, max_ticks=ticks)
        finally:
            orch.turn_to_face_aggressors = real
        return cols, (ended[0] if ended else None)

    cols, _end = go(0, 18)  # [JUSTIFIED: the probe's own run length]
    print('ROUTE-THEN-ADVANCE column offset from deployment per tick (route ends at -6):', cols)
    cols, end = go(side, 30)  # [JUSTIFIED: the probe's own run length]
    print("ROUTE-THEN-ADVANCE, enemy ahead of the route's end: column offset from deployment, by tick, from the tick the "
          'route ends:', {t: cols[t - 1] for t in range(end, len(cols) + 1, 2)} if end else 'the route did not end')  # [JUSTIFIED: every second tick]


def routstand(seed, fields):
    A = unit('heavy_infantry', 104, 100, -1, discipline=5)  # [JUSTIFIED: the probe's own body]
    B = unit('heavy_infantry', 100, 100, 1, discipline=5)  # [JUSTIFIED: the probe's own body]
    B2 = unit('heavy_infantry', 96, 100, 1, discipline=5)  # [JUSTIFIED: the probe's own body]
    ua = army('A', 'A', [A])
    ub = army('B', 'B', [B, B2])
    B.set_morale(0.0)  # the front unit starts broken
    with seeded('probe_rout', seed), tracing() as rec:
        run_battle(ua, ub, max_ticks=12)  # [JUSTIFIED: the probe's own run length]
    ps = positions(rec)
    c0 = centroid_of(ps[0]['b']['subunits'][0])
    c1 = centroid_of(ps[-1]['b']['subunits'][0])
    d0 = centroid_of(ps[0]['b']['subunits'][1])
    d1 = centroid_of(ps[-1]['b']['subunits'][1])
    print('ROUTSTAND broken unit moved', round(math.hypot(c1[0]-c0[0], c1[1]-c0[1]), 2), 'cells in', len(ps),  # [JUSTIFIED: print rounding]
          'ticks; the unit behind it advanced', round(d1[0]-d0[0], 2))  # [JUSTIFIED: print rounding]


def ret(seed, fields):
    n = fields or 20  # [JUSTIFIED: the probe's own field count]

    def go(s, po):
        Af = unit('heavy_infantry', 104, 100, -1, discipline=5, troops=800, width=8, depth=2)  # [JUSTIFIED: the probe's own foot]
        Ah = unit('cavalry', 104, 116, -1, troops=300, width=4, depth=1)  # [JUSTIFIED: the probe's own horse]
        Bf = unit('heavy_infantry', 100, 100, 1, discipline=5, troops=800, width=8, depth=2, stance='hold')  # [JUSTIFIED: the probe's own foot]
        Bh = unit('cavalry', 100, 116, 1, troops=300, width=4, depth=1)  # [JUSTIFIED: the probe's own horse]
        if po is not None:
            Ah.orders = (Order('enemy_broken', {'pursue': po}),)
        for u, nm in ((Af, 'Af'), (Ah, 'Ah'), (Bf, 'Bf'), (Bh, 'Bh')):
            u.name = nm
        ua = army('A', 'A', [Af, Ah])
        ub = army('B', 'B', [Bf, Bh])
        Bh.set_morale(0.0)  # the losing horse starts broken
        first = None
        with seeded('probe_return', s), tracing(spatial=True) as rec:
            fight_bouts(ua, ub)
        for e in positions(rec):
            bf = e['b']['subunits'][0]
            ah = e['a']['subunits'][1]
            if first is None and any((ac['pos'][0]-bc['pos'][0])**2 + (ac['pos'][1]-bc['pos'][1])**2 <= 1.6*1.6  # [JUSTIFIED: the probe's own touching distance]
                                     for bc in bf['cells'] for ac in ah['cells']):
                first = e['t']
        st = [e for e in rec if e['cat'] == 'draw' and e.get('kind') == 'stand' and e.get('unit') == 'Ah']
        return first, len(st), Ah.routed
    for po in (None, False):
        rs = [go(s, po) for s in range(seed, seed + n)]
        print('RETURN pursue order', po, 'n', n, ': winning horse reached the enemy foot in', sum(1 for r in rs if r[0]),
              'fields; fields with a stand draw on the winning horse', sum(1 for r in rs if r[1]), '; winning horse broke',
              sum(r[2] for r in rs))


def ring(seed, fields):
    n = fields or 20  # [JUSTIFIED: the probe's own field count]

    def one(sides, s):
        D = unit('heavy_infantry', 100, 100, 1, troops=3200, width=16, depth=4, discipline=5, stance='hold')  # [JUSTIFIED: the probe's own defender]
        atk = []
        if 'front' in sides:
            atk.append(unit('heavy_infantry', 107, 104, -1, discipline=5))  # [JUSTIFIED: the probe's own placing]
        if 'rear' in sides:
            atk.append(unit('heavy_infantry', 95, 104, 1, discipline=5))  # [JUSTIFIED: the probe's own placing]
        if 'left' in sides:
            atk.append(unit('heavy_infantry', 101, 89, -1, discipline=5))  # [JUSTIFIED: the probe's own placing]
        if 'right' in sides:
            atk.append(unit('heavy_infantry', 101, 119, -1, discipline=5))  # [JUSTIFIED: the probe's own placing]
        ua = army('A', 'A', atk)
        ub = army('B', 'B', [D])
        with seeded('ring2_' + ''.join(sorted(sides)), s), tracing(spatial=False):
            res = fight_bouts(ua, ub)
        return {'broke': bool(ub.routed or ub.rallied), 'rallied': bool(ub.rallied), 'left': D.cur_troops,
                'pursuit': res['b_pursuit_loss'], 'a_broke': bool(ua.routed or ua.rallied)}
    for sides in (('front',), ('front', 'rear'), ('front', 'left', 'right'), ('front', 'left', 'right', 'rear')):
        rs = [one(sides, s) for s in range(seed, seed + n)]
        br = [r for r in rs if r['broke']]
        print('RING', '+'.join(sides), 'n', n, 'defender broke', len(br), 'rallied', sum(r['rallied'] for r in rs),
              'mean men left when broke', round(statistics.mean(r['left'] for r in br), 1) if br else None,
              'mean pursuit loss', round(statistics.mean(r['pursuit'] for r in rs), 1),
              'attackers broke', sum(r['a_broke'] for r in rs))


def line(seed, fields):
    """Line against line, no overhang: any 'flank' stand draw on an INTERIOR unit is a corner artefact by construction."""
    n = fields or 20  # [JUSTIFIED: the probe's own field count]

    def one(offset, s, n_b, disc=5, gap=1, w=12, opening=3):  # [JUSTIFIED: the probe's own line layout]
        def row_of(side, count, row, col0):
            specs = [dict(troop_type='heavy_infantry', shape='Line', troops=w * 2 * 50, width=w, depth=2, discipline=disc,  # [JUSTIFIED: the probe's own body]
                          starting_position=(row, col0 + i * (w + gap)), name=f'{side}{i}') for i in range(count)]
            return build_army(specs, side, side, discipline=disc)
        ua = row_of('A', 3, 100 + 2 + opening, 100)  # [JUSTIFIED: the probe's own placing]
        ub = row_of('B', n_b, 100, 100 - offset)  # [JUSTIFIED: the probe's own placing]
        log = []
        # patches the engine: `orchestration.stand_draw` is wrapped to record each stand draw, and put back afterwards
        real = orch.stand_draw

        def spy(unit, atom, shock, cell):   # one roll a struck cell
            r = real(unit, atom, shock, cell)
            log.append((shock.tick, unit.faction, atom.name, shock.kind, shock.arc, r))
            return r
        orch.stand_draw = spy
        try:
            with seeded('lineprobe', s):
                res = run_battle(ua, ub, max_ticks=18)  # [JUSTIFIED: the probe's own run length]
        finally:
            orch.stand_draw = real
        return log, res['winner']

    # [JUSTIFIED: the two layouts: aligned three against three, and offset by half a unit with four on side B]
    for label, offset, n_b in (('LINE aligned 3v3', 0, 3), ('LINE offset half a unit, 3v4', 6, 4)):
        tally = collections.Counter()
        wins = collections.Counter()
        for s in range(seed, seed + n):
            log, w = one(offset, s, n_b)
            wins[w] += 1
            for (_t, side, name, kind, arc_, _r) in log:
                interior = (side == 'A' and name == 'A1') or (side == 'B' and name in (['B1'] if n_b == 3 else ['B1', 'B2']))  # [JUSTIFIED: which units are not at an end]
                tally[('interior' if interior else 'end', kind, arc_)] += 1
        print(label, 'n', n, dict(sorted(tally.items())), 'winners', dict(wins))


def envelop(seed, fields):
    """The sim harness's own preset (`systems/mass_battle/sim/engine.py::build_envelopment`): a centre that pins, two
    wings that hold and are released into the `envelop` instruction; `freeze_wings=True` is its ablation (the wings
    hold all battle). Defender: one line on hold."""
    n = fields or 30  # [JUSTIFIED: the probe's own field count]

    def one(s, freeze, det_type):
        centre = [dict(troop_type='heavy_infantry', shape='Line', troops=1600, width=16, depth=2)]  # [JUSTIFIED: the probe's own centre]
        wings = [dict(troop_type=det_type, shape='Line', troops=400, width=4, depth=2) for _ in range(2)]  # [JUSTIFIED: the probe's own two wings]
        ua = build_envelopment(centre, wings, 'A', 'A', freeze_wings=freeze)
        ub = build_army([dict(troop_type='heavy_infantry', shape='Line', troops=1600, width=16, depth=2, stance='hold',  # [JUSTIFIED: the probe's own defender]
                              starting_position=(ua.units[0].starting_position[0] - 8, ua.units[0].starting_position[1]))], 'B', 'B')  # [JUSTIFIED: the probe's own gap]
        D = ub.units[0]
        with seeded('probe_envelop', s), tracing(spatial=True) as rec:
            res = fight_bouts(ua, ub)
        # geometry: did a wing get behind D (D faces +row: behind is a smaller row than D's rear rank)?
        behind = False
        for e in positions(rec):
            dcells = [c['pos'] for c in e['b']['subunits'][0]['cells']]
            if not dcells:
                continue
            dmin = min(p[0] for p in dcells)
            for w in e['a']['subunits'][1:]:
                for c in w['cells']:
                    if c['pos'][0] < dmin - 0.5:  # [JUSTIFIED: half a cell behind the rear rank]
                        behind = True
        return {'b_routed': bool(ub.routed or ub.rallied), 'a_routed': bool(ua.routed or ua.rallied), 'wing_got_behind': behind,
                'd_loss': 1 - D.cur_troops / D._start_troops,
                'a_loss': 1 - sum(a.cur_troops for a in ua.units) / sum(a._start_troops for a in ua.units),
                'pursuit': res['b_pursuit_loss']}

    for det in ('cavalry', 'heavy_infantry'):
        for freeze in (False, True):
            rs = [one(s, freeze, det) for s in range(seed, seed + n)]
            label = f'{det} wings {"FROZEN (control)" if freeze else "released to envelop"}'
            print('ENVELOP', label, json.dumps({
                'n': n, 'defender_routed': sum(r['b_routed'] for r in rs), 'attacker_routed': sum(r['a_routed'] for r in rs),
                'fields_a_wing_got_behind': sum(r['wing_got_behind'] for r in rs),
                'mean_defender_loss': round(statistics.mean(r['d_loss'] for r in rs), 4),  # [JUSTIFIED: print rounding]
                'mean_attacker_loss': round(statistics.mean(r['a_loss'] for r in rs), 4),  # [JUSTIFIED: print rounding]
                'mean_pursuit_loss_men': round(statistics.mean(r['pursuit'] for r in rs), 1)}))


def arc(seed, fields):
    """D faces +row, 8 wide x 2 deep, on hold. One attacker of the same kind a few cells off the named face.
    front: laid facing -row, below D's front.  rear: laid facing +row, above D's back.  flank: laid facing -row ABEAM of
    D's right end (it cannot be laid facing a column), so it slides in side-on."""
    n = fields or 30  # [JUSTIFIED: the probe's own field count]

    def strike(where, s):
        D = unit('heavy_infantry', 100, 100, 1, stance='hold', discipline=5)  # [JUSTIFIED: the probe's own defender]
        if where == 'front':
            A = unit('heavy_infantry', 105, 100, -1, discipline=5)  # [JUSTIFIED: the probe's own placing]
        elif where == 'rear':
            A = unit('heavy_infantry', 95, 100, 1, discipline=5)  # [JUSTIFIED: the probe's own placing]
        else:
            A = unit('heavy_infantry', 100, 112, -1, discipline=5)  # [JUSTIFIED: the probe's own placing]
        ua = army('A', 'A', [A], disc=5)  # [JUSTIFIED: the probe's own discipline]
        ub = army('B', 'B', [D], disc=5)  # [JUSTIFIED: the probe's own discipline]
        with seeded(f'probe_b_{where}', s), tracing(spatial=False) as rec:
            res = run_battle(ua, ub, max_ticks=18)  # [JUSTIFIED: the probe's own run length]
        mel = [e for e in rec if e['cat'] == 'melee']
        st = [(e['side'], e['band']) for e in rec if e['cat'] == 'draw' and e.get('kind') == 'stand']
        return {'arc_b': statistics.mean(e['arc_b'] for e in mel) if mel else None,
                'stand_B': [b for sd, b in st if sd == 'B'], 'stand_A': [b for sd, b in st if sd == 'A'], 'winner': res['winner']}

    for where in ('front', 'flank', 'rear'):
        rs = [strike(where, s) for s in range(seed, seed + n)]

        def band(key, b):
            return sum(r[key].count(b) for r in rs)
        bands = ('Failure', 'Partial', 'Success', 'Overwhelming')
        mult = round(statistics.mean(r['arc_b'] for r in rs if r['arc_b'] is not None), 3)  # [JUSTIFIED: print rounding]
        print('ARC', where, 'defender stand draws', sum(band('stand_B', b) for b in bands), 'failed', band('stand_B', 'Failure'),
              '; attacker stand draws', sum(band('stand_A', b) for b in bands), 'failed', band('stand_A', 'Failure'),
              '; A wins', sum(r['winner'] == 'A' for r in rs), 'B wins', sum(r['winner'] == 'B' for r in rs),
              '; damage multiplier on defender', mult)


def closest_pair(events):
    """The smallest distance, in pitches, between two cells of ONE unit at the end of any traced tick (1.0: they touch)."""
    least = math.inf
    for e in positions(events):
        for side in ('a', 'b'):
            for sub in e[side]['subunits']:
                at = [c['pos'] for c in sub['cells']]
                for i, p in enumerate(at):
                    for q in at[i + 1:]:
                        least = min(least, math.dist(p, q))
    return least / (2.0 * CELL_RADIUS)


def march(seed, fields):
    """One Discipline 5 body alone, the enemy 50 rows off, straight ahead (the control) or 20 columns aside, on hold: how
    far its centre gets in two bouts of 18 ticks."""
    def go(width, depth, aside):
        su = unit('heavy_infantry', 200, 100, -1, troops=width * depth * 50, width=width, depth=depth, discipline=5)  # [JUSTIFIED: 50 men to a cell]
        foe = unit('heavy_infantry', 150, 100 + aside, 1, troops=width * depth * 50, width=width, depth=depth, discipline=5, stance='hold')  # [JUSTIFIED: the probe's own far enemy]
        ua, ub = army('A', 'A', [su]), army('B', 'B', [foe])
        r0, c0 = su.centroid()
        with seeded('probe_march', seed), tracing(spatial=True) as rec:
            for _b in range(2):  # [JUSTIFIED: 36 ticks]
                run_battle(ua, ub, max_ticks=18)  # [JUSTIFIED: the probe's own run length]
        r, c = su.centroid()
        return math.hypot(r - r0, c - c0), closest_pair(rec)
    for width, depth in ((8, 2), (8, 4), (16, 2), (16, 4), (20, 2)):  # [JUSTIFIED: the probe's own bodies]
        aside, gap_a = go(width, depth, 20)  # [JUSTIFIED: the probe's own offset]
        ahead, gap_b = go(width, depth, 0)
        print(f'MARCH {width}x{depth} cells made in 36 ticks: 20 columns aside {aside:.1f}, straight ahead {ahead:.1f}; '
              f'closest two cells of one unit {min(gap_a, gap_b):.6f} pitches')


def doctrine_army(men):
    """The balanced doctrine's mix of `men`: the first type of each group at its share, the levy taking the rest."""
    rows = [(types[0], round(men * share)) for _group, share, types in table.doctrine_shares('balanced')]
    rows.append(('levy', men - sum(n for _t, n in rows)))
    return OrderOfBattle(tuple(UnitRow(t, t, n, role=ROLE_OF[t]) for t, n in rows), 'line')


def preset(seed, fields):
    """The balanced army of 2,000 against that of 1,500 through `resolve_field`, on open ground: undecided fields."""
    n = fields or 20  # [JUSTIFIED: the probe's own field count]
    ended = collections.Counter()
    ticks, least = [], math.inf
    for s in range(seed, seed + n):
        inp = MassBattleInput(weights=((10,), (10,)), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None,  # [JUSTIFIED: the headcount weights are unread with orders of battle]
                              origin=None, geography={}, condition_scale=100,  # [JUSTIFIED: the scale the shares are quantised onto]
                              max_bouts=table.deployment()['max_bouts'], orders_of_battle=(doctrine_army(2000), doctrine_army(1500)))  # [JUSTIFIED: the two sizes compared]
        with tracing(spatial=True) as rec:
            out = massbattle.resolve_field(inp, draw.seeded(draw.H2('probe_preset', s)))
        out_a = out.attacker.routed or out.attacker.conceded
        out_b = out.defender.routed or out.defender.conceded
        ended['undecided' if out_a == out_b else ('defender' if out_a else 'attacker')] += 1
        ticks.append(out.ticks)
        least = min(least, closest_pair(rec))
    print('PRESET 2,000 v 1,500', 'n', n, dict(sorted(ended.items())), 'median ticks', statistics.median(ticks),
          f'; closest two cells of one unit {least:.6f} pitches')


SECTIONS = {f.__name__: f for f in (speeds, diag, longleg, route_then_file, routstand, ret, ring, line, envelop, arc, march, preset)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Hand-run movement probes for the mass-battle module.")
    ap.add_argument('sections', nargs='*', help=f"any of: {', '.join(SECTIONS)} (default: all)")
    ap.add_argument('--fields', type=int, default=None,
                    help="fields per case in ret, ring, line, preset (default 20) and envelop, arc (default 30)")  # [JUSTIFIED: help text]
    ap.add_argument('--first-seed', type=int, default=0, help="first seed (default 0)")  # [JUSTIFIED: the probe's first seed]
    args = ap.parse_args(argv)
    unknown = [s for s in args.sections if s not in SECTIONS]
    if unknown:
        ap.error(f"unknown section(s): {', '.join(unknown)}")
    for name in args.sections or SECTIONS:
        SECTIONS[name](args.first_seed, args.fields)
    return 0


if __name__ == "__main__":
    sys.exit(main())
