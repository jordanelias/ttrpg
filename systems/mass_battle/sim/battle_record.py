#!/usr/bin/env python3
"""battle_record.py -- record every tick of a field fought through the game's own entry, and check its troop counts.

WHAT IT RUNS. `massbattle.resolve_field`, the one path the season reaches. Three functions are wrapped for the length of
the call, each passing its arguments and result through untouched: `massbattle.run_battle` (to hold the two armies and
count bouts), `orchestration.find_contacts` (to keep the contact set the tick was resolved on) and
`orchestration.trace_event` (its `positions` event marks the end of a tick). Nothing here calls anything that draws.

A FRAME is the full state of both armies at deployment, at the end of each tick, and after each bout's exits (rally,
pursuit), with the engine's trace events since the frame before.

THE LEDGER (`check`) reads every frame. C1-C8 are counts (`violations`); the rest are `anomalies`, oddities to look at.
The list is `proposals/2026-12-26-mb-stress-and-history.md` section 3. Tolerances: `record_config.json`.
Reference only, not a source of any value (CLAUDE.md section 0.05).
"""
from __future__ import annotations

import contextlib
import hashlib
import json
import math
import os

from engine.dice_engine import draw
from engine.season.queries.inputs import MassBattleInput
from modules.mass_battle import massbattle, orchestration, resolution
from modules.mass_battle.config import BATTLEFIELD_SIZE, cell_cap_for
from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow
from modules.mass_battle.troop_types.registry import is_mounted


def load_config() -> dict:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'record_config.json'), encoding='utf-8') as f:
        return json.load(f)


# ─── input ───────────────────────────────────────────────────────────────────────────────────────────────────────
def _row(u: dict) -> UnitRow:
    u = dict(u)
    if 'standing_orders' in u:
        u['standing_orders'] = tuple((o[0], dict(o[1]), *o[2:]) for o in u['standing_orders'])
    return UnitRow(**u)


def order_of_battle(side: dict) -> OrderOfBattle:
    rows = tuple(_row(u) for u in side['units'])
    # one cohort a unit, so the outcome's parts and their loss fields are written and can be checked (C8)
    return OrderOfBattle(rows, strategy=side.get('strategy', 'line'), formation=side.get('formation', 'line'),
                         drawn=tuple((r.name, r.name, float(r.troops)) for r in rows))


def geography(terrain: str):
    """(geography, territory, origin, fort_level) that the terrain lookup reads as `terrain`."""
    square = [[0, 0], [10, 0], [10, 10], [0, 10]]
    geo = {'provinces': {'T': {'anchor': [5, 5]}, 'O': {'anchor': [20, 5]}}, 'terrain': [], 'water': {'rivers': []}}  # [JUSTIFIED: harness value (synthetic geography, field length, digest width), no game value]
    fort, origin = 0.0, None
    if terrain == 'uphill':
        geo['terrain'] = [{'type': 'highland', 'polygon': square}]
    elif terrain == 'forest_broken':
        geo['terrain'] = [{'type': 'forest', 'polygon': square}]
    elif terrain == 'river_crossing':
        geo['water']['rivers'] = [{'vertices': [[12, 0], [12, 10]]}]  # [JUSTIFIED: harness value (synthetic geography, field length, digest width), no game value]
        origin = 'O'
    elif terrain == 'walls':
        fort = 1.0
    elif terrain != 'open_flat':
        raise ValueError(f'unknown terrain {terrain!r}')
    return geo, 'T', origin, fort


def build_input(cfg: dict, attacker: dict, defender: dict, terrain: str = 'open_flat', max_bouts: int = 6,  # [JUSTIFIED: harness value (synthetic geography, field length, digest width), no game value]
                entry_stamina=(1.0, 1.0)) -> MassBattleInput:
    """A side is `{'units': [...], 'strategy', 'formation'}` (an order of battle) or `{'weight': n}` (the headcount path)."""
    geo, tid, origin, fort = geography(terrain)
    sides = (attacker, defender)
    oobs = tuple(order_of_battle(s) if 'units' in s else None for s in sides)
    return MassBattleInput(weights=tuple((s.get('weight', 10),) for s in sides), territory=tid, fort_level=fort,
                           stances=(0.0, 0.0), walls_dr=None, origin=origin, geography=geo,
                           condition_scale=cfg['condition_scale'],
                           orders_of_battle=None if oobs == (None, None) else oobs,
                           entry_stamina=tuple(entry_stamina), max_bouts=max_bouts)


# ─── recording ───────────────────────────────────────────────────────────────────────────────────────────────────
def _snap(army) -> dict:
    units = []
    for i, s in enumerate(army.units):
        body = getattr(s, '_node_facing', None)
        cells = []
        for cid, (r, c) in zip(s.cell_ids(), s.cells_float()):
            f = s.cell_facing_vec.get(cid, body) or (s.advance_dir, 0)
            cells.append((cid, r, c, s.cell_troops.get(cid, 0.0), f[0], f[1]))
        units.append({'i': i, 'name': s.name or f'unit{i}', 'type': s.troop_type, 'routed': bool(s.routed),
                      'disordered': bool(s.disordered), 'yielding': bool(getattr(s, 'gave_ground', False)),
                      'stance': s.eff_stance, 'morale': float(s.eff_morale), 'troops': float(s.troop_total()),
                      'advance': s.advance_dir, 'pursuit_lost': float(s.pursuit_lost),
                      'captured': float(s.captured_men), 'cells': cells})
    return {'hp': float(army.hp), 'hp_max': float(army.hp_max), 'routed': bool(army.routed),
            'rallied': bool(army.rallied), 'morale': float(army.morale), 'units': units}


@contextlib.contextmanager
def _observe(frames: list):
    state = {'armies': None, 'bout': 0, 'seen': 0, 'contacts': []}
    real_run, real_find, real_trace = massbattle.run_battle, orchestration.find_contacts, orchestration.trace_event

    def frame(stage, t):
        a, b = state['armies']
        buf = resolution._SCOPED_TRACE.get() or []
        events = [e for e in buf[state['seen']:] if e['cat'] != 'positions']
        state['seen'] = len(buf)
        frames.append({'k': len(frames), 'bout': state['bout'], 't': t, 'stage': stage,
                       'armies': {'A': _snap(a), 'B': _snap(b)}, 'contacts': state['contacts'], 'events': events})
        state['contacts'] = []

    def find(unit_a, unit_b):
        pairs = real_find(unit_a, unit_b)
        ia = {id(s): i for i, s in enumerate(unit_a.units)}
        ib = {id(s): i for i, s in enumerate(unit_b.units)}
        # the last two are the engine's own answer to "on which arc is this unit struck" (`orchestration._arc_of`), A's then B's
        state['contacts'] = [(ia[id(p['atom_a'])], ib[id(p['atom_b'])], sorted(p['a_cells']), sorted(p['b_cells']),
                              orchestration._arc_of(p['atom_a'], p['atom_b'], p['a_cells'], p['b_cells']),
                              orchestration._arc_of(p['atom_b'], p['atom_a'], p['b_cells'], p['a_cells']))
                             for p in pairs]
        return pairs

    def trace(cat, **kw):
        real_trace(cat, **kw)
        if cat == 'positions':
            frame('tick', kw['t'])

    def run(unit_a, unit_b, **kw):
        state['armies'] = (unit_a, unit_b)
        state['bout'] += 1
        if state['bout'] == 1:
            frame('deploy', 0)
        state['contacts'] = []
        result = real_run(unit_a, unit_b, **kw)
        frame('end_of_bout', result['turns'])
        return result

    massbattle.run_battle, orchestration.find_contacts, orchestration.trace_event = run, find, trace
    try:
        yield
    finally:
        massbattle.run_battle, orchestration.find_contacts, orchestration.trace_event = real_run, real_find, real_trace


def seed_draw(label: str, seed: int):
    return draw.seeded(draw.H2(f'mbrecord:{label}', seed))


def fight(inp: MassBattleInput, label: str, seed: int, record: bool = True):
    """(outcome, frames). `record=False` is the control for the claim that recording changes nothing."""
    frames: list = []
    if not record:
        return massbattle.resolve_field(inp, seed_draw(label, seed)), frames
    with _observe(frames), resolution.tracing(spatial=True):
        out = massbattle.resolve_field(inp, seed_draw(label, seed))
    return out, frames


def digest(out, frames) -> str:
    """One hash of the outcome and every frame's state, for the determinism check."""
    h = hashlib.sha256(repr(out).encode())
    for f in frames:
        h.update(repr((f['bout'], f['t'], f['stage'], f['armies'], f['contacts'])).encode())
    return h.hexdigest()[:16]  # [JUSTIFIED: harness value (synthetic geography, field length, digest width), no game value]


# ─── the ledger ──────────────────────────────────────────────────────────────────────────────────────────────────
def casualties(frame: dict, side: str) -> dict:
    out: dict = {}
    for e in frame['events']:
        if e['cat'] == 'casualty' and e['faction'] == side:
            out[e['source']] = out.get(e['source'], 0.0) + e['delta']
    return out


def _overlaps(a: dict, b: dict, depth: float):
    """Opposing live cells closer than one pitch less `depth`, bucketed so the scan is near linear."""
    grid: dict = {}
    for u in b['units']:
        for _cid, r, c, n, _fr, _fc in u['cells']:
            if n > 0:
                grid.setdefault((int(r), int(c)), []).append((r, c, u['name']))
    worst, count, who = 0.0, 0, None
    for u in a['units']:
        for _cid, r, c, n, _fr, _fc in u['cells']:
            if n <= 0:
                continue
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    for rr, cc, name in grid.get((int(r) + dr, int(c) + dc), ()):
                        pen = 1.0 - math.hypot(r - rr, c - cc)
                        if pen > depth:
                            count += 1
                            if pen > worst:
                                worst, who = pen, f"{u['name']}/{name}"
    return count, worst, who


def check(cfg: dict, inp: MassBattleInput, out, frames: list) -> dict:
    tol, violations, anomalies = cfg['troop_tol'], [], []

    def bad(rule, f, side, what):
        violations.append({'rule': rule, 'frame': f['k'], 'bout': f['bout'], 't': f['t'], 'side': side, 'what': what,
                           'stage': f['stage']})

    def odd(rule, f, side, what):
        anomalies.append({'rule': rule, 'frame': f['k'], 'bout': f['bout'], 't': f['t'], 'side': side, 'what': what})

    if isinstance(out, dict):
        return {'violations': violations, 'anomalies': anomalies, 'refused': out}
    first = frames[0]
    oobs = inp.orders_of_battle or (None, None)
    for side, oob in zip('AB', oobs):
        army = first['armies'][side]
        if oob is not None:
            if len(army['units']) != len(oob.units):
                bad('C1', first, side, f"{len(army['units'])} units deployed, order of battle names {len(oob.units)}")
            for row, u in zip(oob.units, army['units']):
                if abs(u['troops'] - row.troops) > tol or u['name'] != row.name or u['type'] != row.troop_type:
                    bad('C1', first, side, f"{row.name}: ordered {row.troops} {row.troop_type}, deployed {u['troops']} {u['type']} ({u['name']})")
            want = sum(r.troops for r in oob.units)
            if abs(army['hp'] - want) > tol:
                bad('C1', first, side, f"army hp {army['hp']} != ordered {want}")
    prev, still = None, {}
    for f in frames:
        hit = {'A': set(), 'B': set()}
        for ia, ib, *_ in f['contacts']:
            hit['A'].add(ia)
            hit['B'].add(ib)
        for side, other in (('A', 'B'), ('B', 'A')):
            army = f['armies'][side]
            total = sum(u['troops'] for u in army['units'])
            if abs(army['hp'] - total) > tol:
                bad('C2', f, side, f"hp {army['hp']:.4f} != cells {total:.4f} (gap {army['hp'] - total:+.4f})")
            for u in army['units']:
                cap = cell_cap_for(u['type'])
                low = min((c[3] for c in u['cells']), default=0.0)
                high = max((c[3] for c in u['cells']), default=0.0)
                if low < -tol:
                    bad('C4', f, side, f"{u['name']}: negative cell {low}")
                if high > cap + tol:
                    bad('C5', f, side, f"{u['name']}: cell of {high:.2f} over the {u['type']} cap {cap}")
                if u['troops'] <= tol and not u['routed']:
                    bad('C7', f, side, f"{u['name']}: no men and not routed")
                off = [c for c in u['cells'] if not (-tol <= c[1] <= BATTLEFIELD_SIZE + tol and -tol <= c[2] <= BATTLEFIELD_SIZE + tol)]
                if off:
                    bad('C10', f, side, f"{u['name']}: {len(off)} cells off the field, e.g. ({off[0][1]:.1f},{off[0][2]:.1f})")
            if prev is None:
                continue
            before = prev['armies'][side]
            if [u['name'] for u in before['units']] != [u['name'] for u in army['units']]:
                bad('C6', f, side, 'unit list changed')
            lost = before['hp'] - army['hp']
            named = casualties(f, side)
            if abs(lost - sum(named.values())) > tol:
                bad('C3', f, side, f"hp fell {lost:.4f}, attributed {sum(named.values()):.4f} {named}")
            volleyed = any(e['cat'] == 'volley' for e in f['events'])
            for u0, u in zip(before['units'], army['units']):
                if u['troops'] > u0['troops'] + tol:
                    bad('C4', f, side, f"{u['name']} gained {u['troops'] - u0['troops']:.3f} men")
                if u0['routed'] and not u['routed'] and not army['rallied']:
                    bad('C7', f, side, f"{u['name']}: routed flag cleared without a rally")
                fell = u0['troops'] - u['troops']
                if (fell > cfg['unexplained_loss_men'] and u['i'] not in hit[side] and not volleyed
                        and not named.get('pursuit')):
                    odd('loss_without_contact_or_volley', f, side, f"{u['name']} lost {fell:.1f} men")
                if f['stage'] != 'tick':
                    continue
                pos0 = {c[0]: (c[1], c[2], c[4], c[5]) for c in u0['cells']}
                steps = [math.hypot(c[1] - pos0[c[0]][0], c[2] - pos0[c[0]][1]) for c in u['cells'] if c[0] in pos0]
                if steps and max(steps) > cfg['max_step_mounted' if is_mounted(u['type']) else 'max_step_foot']:
                    odd('long_step', f, side, f"{u['name']}: a cell moved {max(steps):.1f} cells in one tick")
                if u['i'] in hit[side]:
                    flips = 0
                    for c in u['cells']:
                        p = pos0.get(c[0])
                        if p and c[3] > 0 and p[2] * c[4] + p[3] * c[5] < math.cos(math.radians(cfg['facing_flip_deg'])):
                            flips += 1
                    if flips:
                        odd('facing_flip', f, side, f"{u['name']}: {flips} engaged-unit cells turned more than {cfg['facing_flip_deg']} degrees")
                key = (side, u['i'])
                ally_fights = bool(hit[side] - {u['i']})
                if (not u['routed'] and u['i'] not in hit[side] and ally_fights and u['stance'] != 'hold'
                        and steps and max(steps) < cfg['move_eps']):
                    still[key] = still.get(key, 0) + 1
                    if still[key] == cfg['idle_ticks']:
                        odd('idle_while_ally_fights', f, side, f"{u['name']} ({u['stance']}) stood {still[key]} ticks")
                else:
                    still[key] = 0
        n, worst, who = _overlaps(f['armies']['A'], f['armies']['B'], cfg['overlap_depth'])
        if n:
            odd('opposing_overlap', f, 'AB', f"{n} cell pairs deeper than {cfg['overlap_depth']}, worst {worst:.2f} ({who})")
        prev = f

    last = frames[-1]
    for side, o in (('A', out.attacker), ('B', out.defender)):
        army = last['armies'][side]
        want = cfg['condition_scale'] * army['hp'] / army['hp_max'] if army['hp_max'] else 0
        if abs(o.share - want) > 1.0:
            bad('C8', last, side, f"outcome share {o.share}, final state {want:.2f}")
        for p in o.parts:
            if not (-1e-9 <= p.fight_loss <= 1 + 1e-9 and -1e-9 <= p.pursuit_loss <= 1 + 1e-9):
                bad('C8', last, side, f"part {p.id}: fight_loss {p.fight_loss}, pursuit_loss {p.pursuit_loss}")
            if p.captured > 1 + 1e-9 or p.captured < 0:
                bad('C8', last, side, f"part {p.id}: captured {p.captured}")
            unit = next((u for u in army['units'] if u['name'] == p.id), None)
            if unit is not None:
                start = next(u for u in first['armies'][side]['units'] if u['name'] == p.id)['troops']
                lost = 1.0 - unit['troops'] / start if start else 0.0
                if abs((p.fight_loss + p.pursuit_loss) - lost) > 2.0 / cfg['condition_scale']:
                    bad('C8', last, side, f"part {p.id}: fight {p.fight_loss:.4f} + pursuit {p.pursuit_loss:.4f} != lost {lost:.4f}")
                if unit['captured'] > unit['pursuit_lost'] + tol:
                    bad('C8', last, side, f"part {p.id}: captured {unit['captured']:.2f} over pursuit losses {unit['pursuit_lost']:.2f}")
    return {'violations': violations, 'anomalies': anomalies, 'refused': None}
