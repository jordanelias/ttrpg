#!/usr/bin/env python3
"""run_cases.py -- fight case files over many seeds, check every tick's troop counts, score predicates, draw every tick.

A CASE is a JSON file (`cases/*.json`): two sides, a terrain, one or more arms (a history arm and its control) and
predicates. A stress scenario is the same shape without predicates.

    PYTHONPATH=. python systems/mass_battle/sim/run_cases.py systems/mass_battle/sim/cases/cannae.json --out DIR
    ... --seeds 20 --jobs 4      # fields per arm, processes
    ... --no-draw                # ledger and predicates only

Writes under DIR: `<case>/<arm>/frame_NNN.svg` with `index.html` for the first seed (and for any seed that breaks a
count), `<case>/<arm>/changes.jsonl` (the transcript, one line a frame), and `<case>/result.json`. All derived: delete
and re-run. Reference only, not a source of any value (CLAUDE.md section 0.05).
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import multiprocessing
import os
import subprocess
import sys
import time
import traceback

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(_HERE))))   # repo root
import systems.mass_battle.sim.battle_record as br                              # noqa: E402
import systems.mass_battle.sim.tick_diagram as td                               # noqa: E402

SIDES = {'attacker': 'A', 'defender': 'B'}


# ─── predicates ──────────────────────────────────────────────────────────────────────────────────────────────────
def _units(frame, side):
    return {u['name']: u for u in frame['armies'][SIDES[side]]['units']}


def _first_routed(frames, side, unit):
    for f in frames:
        u = _units(f, side)[unit]
        if u['routed']:
            return f['k']
    return None


def _touches(frames, side, unit, arc=None, by_units=(), other_unit=None):
    """True if `side`'s `unit` is ever in contact (with `other_unit` / `by_units` when named), struck on `arc` when one is
    asked. The arc is the engine's own reading of that contact (`battle_record`, from `orchestration._arc_of`)."""
    me, them = SIDES[side], 'B' if side == 'attacker' else 'A'
    for f in frames:
        mine, theirs = f['armies'][me]['units'], f['armies'][them]['units']
        for ia, ib, _ac, _bc, arc_a, arc_b in f['contacts']:
            i, j = (ia, ib) if me == 'A' else (ib, ia)
            u, v = mine[i], theirs[j]
            if u['name'] != unit or (other_unit and v['name'] != other_unit) or (by_units and v['name'] not in by_units):
                continue
            if arc is None or (arc_a if me == 'A' else arc_b) == arc:
                return True
    return False


def fell_back(frames, side, unit) -> float:
    """The furthest `unit` moved back from its furthest point forward, in cells, before it routed. Each step is the mean
    movement of the cells alive in both frames, so men falling off the front do not read as a retreat."""
    at, furthest, worst, was = 0.0, 0.0, 0.0, None
    for f in frames:
        u = _units(f, side)[unit]
        if u['routed']:
            break
        now = {cell[0]: cell[1] for cell in u['cells'] if cell[3] > 0}
        both = [now[c] - was[c] for c in now if was and c in was]
        if both:
            at += u['advance'] * sum(both) / len(both)
        furthest = max(furthest, at)
        worst = max(worst, furthest - at)
        was = now
    return worst


def interval(rate: float, n: int, z: float = 1.96) -> list:  # [JUSTIFIED: harness value (report statistics and process settings), no game value]
    """The Wilson 95% interval of a share `rate` seen in `n` fields."""
    mid = (rate + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(rate * (1 - rate) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(max(0.0, mid - half), 2), round(min(1.0, mid + half), 2)]


def evaluate(cfg, pred, out, frames) -> bool:
    k, a = pred['kind'], pred['args']
    o = {'attacker': out.attacker, 'defender': out.defender}
    lost = {s: 1.0 - o[s].share / cfg['condition_scale'] for s in o}
    other = lambda s: 'defender' if s == 'attacker' else 'attacker'
    if k == 'wins':
        me, them = o[a['side']], o[other(a['side'])]
        return bool((them.routed or them.conceded) and not (me.routed or me.conceded))
    if k == 'loss_between':
        return a['min'] <= lost[a['side']] <= a['max']
    if k == 'loss_ratio_at_least':
        return lost[a['loser']] >= a['ratio'] * max(lost[other(a['loser'])], 1.0 / cfg['condition_scale'])
    if k == 'unit_breaks':
        return _first_routed(frames, a['side'], a['unit']) is not None
    if k == 'unit_stands':
        return _first_routed(frames, a['side'], a['unit']) is None
    if k == 'breaks_before':
        first = _first_routed(frames, a['side'], a['unit'])
        second = _first_routed(frames, a['other_side'], a['other_unit'])
        return first is not None and (second is None or first < second)
    if k == 'side_breaks':
        return bool(o[a['side']].routed)
    if k == 'gives_ground':
        return fell_back(frames, a['side'], a['unit']) >= a['cells']
    if k == 'struck_on':
        return _touches(frames, a['side'], a['unit'], a['arc'], tuple(a.get('by_units') or ()))
    if k == 'contact':
        return _touches(frames, a['side'], a['unit'], other_unit=a['other_unit'])
    if k == 'pursuit_share_at_least':
        by = collections.Counter()
        for f in frames:
            by.update(br.casualties(f, SIDES[a['side']]))
        total = sum(by.values())
        return bool(total) and by['pursuit'] / total >= a['share']
    raise ValueError(f'unknown predicate kind {k!r}')


# ─── one field ───────────────────────────────────────────────────────────────────────────────────────────────────
def _provenance(case, path, arm, seed, sha):
    return f"case {case['id']} ({os.path.basename(path)})  arm {arm}  seed {seed}  code {sha}  entry massbattle.resolve_field"


def one(job) -> dict:
    cfg, case, path, arm, seed, outdir, draw_it, sha = job
    started = time.time()
    res = {'case': case['id'], 'arm': arm, 'seed': seed}
    try:
        side = case['arms'][arm]
        inp = br.build_input(cfg, side['attacker'], side['defender'], case.get('terrain', 'open_flat'),
                             case.get('max_bouts', 6), tuple(case.get('entry_stamina', (1.0, 1.0))))
        out, frames = br.fight(inp, f"{case['id']}:{arm}" if not case.get('draw_label') else case['draw_label'], seed)
        ledger = br.check(cfg, inp, out, frames)
        if ledger['refused']:
            res['refused'] = ledger['refused']
            res['seconds'] = round(time.time() - started, 1)
            return res
        res.update(ended=out.ended, ticks=out.ticks, bouts=out.bouts, frames=len(frames),
                   A_share=out.attacker.share, B_share=out.defender.share,
                   A_routed=out.attacker.routed, B_routed=out.defender.routed,
                   A_men=sum(u['troops'] for u in frames[0]['armies']['A']['units']),
                   B_men=sum(u['troops'] for u in frames[0]['armies']['B']['units']),
                   contact=any(f['contacts'] for f in frames),
                   digest=br.digest(out, frames),
                   predicates={p['id']: evaluate(cfg, p, out, frames) for p in case.get('predicates', [])})
        for kind in ('violations', 'anomalies'):
            res[kind] = dict(collections.Counter(v['rule'] for v in ledger[kind]))
            first = {}
            for v in ledger[kind]:
                first.setdefault(v['rule'], v)
            res[kind + '_first'] = first
        if draw_it == 'yes' or (draw_it == 'if_violated' and ledger['violations']):
            folder = os.path.join(outdir, case['id'], arm if seed == 1 else f'{arm}_seed{seed}')
            os.makedirs(folder, exist_ok=True)
            title = f"{case.get('title', case['id'])}: {arm} arm  ({side['attacker'].get('label', 'A')} blue v {side['defender'].get('label', 'B')} red)"
            svgs = td.draw_all(cfg, frames, ledger, title, _provenance(case, path, arm, seed, sha))
            for i, svg in enumerate(svgs):
                with open(os.path.join(folder, f'frame_{i:03d}.svg'), 'w', encoding='utf-8') as f:
                    f.write(svg)
            with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
                f.write(td.viewer(title, len(svgs)))
            with open(os.path.join(folder, 'changes.jsonl'), 'w', encoding='utf-8') as f:
                for i, fr in enumerate(frames):
                    f.write(json.dumps({'frame': i, 'bout': fr['bout'], 't': fr['t'], 'stage': fr['stage'],
                                        'changes': td.transcribe(frames[i - 1] if i else None, fr)}) + '\n')
    except Exception:
        res['error'] = traceback.format_exc()[-1500:]  # [JUSTIFIED: harness value (report statistics and process settings), no game value]
    res['seconds'] = round(time.time() - started, 1)
    return res


# ─── many ────────────────────────────────────────────────────────────────────────────────────────────────────────
def summarise(cfg, case, rows) -> dict:
    out = {'id': case['id'], 'title': case.get('title'), 'arms': {}}
    for arm in case['arms']:
        rs = [r for r in rows if r['arm'] == arm]
        ok = [r for r in rs if 'ended' in r]
        summary = {'fields': len(rs), 'errors': [r['error'] for r in rs if 'error' in r][:2],
                   'refused': next((r['refused'] for r in rs if 'refused' in r), None)}
        if ok:
            mean = lambda k: round(sum(r[k] for r in ok) / len(ok), 1)
            summary.update(
                ended=dict(collections.Counter(r['ended'] for r in ok)),
                A_routed=sum(r['A_routed'] for r in ok), B_routed=sum(r['B_routed'] for r in ok),
                mean_A_share=mean('A_share'), mean_B_share=mean('B_share'), mean_ticks=mean('ticks'),
                no_contact=sum(not r['contact'] for r in ok), A_men=ok[0]['A_men'], B_men=ok[0]['B_men'],
                predicates={p['id']: round(sum(r['predicates'][p['id']] for r in ok) / len(ok), 2)
                            for p in case.get('predicates', [])})
            for kind in ('violations', 'anomalies'):
                total = collections.Counter()
                first = {}
                for r in ok:
                    total.update(r[kind])
                    for rule, v in r[kind + '_first'].items():
                        first.setdefault(rule, dict(v, seed=r['seed']))
                summary[kind] = dict(total)
                summary[kind + '_first'] = first
        out['arms'][arm] = summary
    preds = []
    meets = lambda p, rate: rate >= cfg['usually_rate'] if p['expect'] == 'usually' else rate <= cfg['rarely_rate']
    for p in case.get('predicates', []):
        arms = {name: out['arms'].get(name, {}) for name in ('history', 'control')}
        rate, control = (arms[n].get('predicates', {}).get(p['id']) for n in ('history', 'control'))
        holds = None if rate is None else meets(p, rate)
        # evidence about the cause only when the history arm meets it and the control does not
        discriminates = None if rate is None or control is None else holds and not meets(p, control)
        n = sum(arms['history'].get('ended', {}).values())
        preds.append(dict(p, history_rate=rate, control_rate=control, holds=holds, discriminates=discriminates,
                          history_95=None if rate is None else interval(rate, n)))
    out['predicates'] = preds
    return out


def main(argv=None) -> int:
    cfg = br.load_config()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cases', nargs='+')
    ap.add_argument('--out', required=True)
    ap.add_argument('--seeds', type=int, default=cfg['seeds_default'])
    ap.add_argument('--jobs', type=int, default=os.cpu_count())
    ap.add_argument('--no-draw', action='store_true')
    args = ap.parse_args(argv)
    sha = subprocess.run(['git', '-C', _HERE, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    cases = []
    for path in args.cases:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        cases += [(path, c) for c in (data if isinstance(data, list) else [data])]
    jobs = [(cfg, case, path, arm, seed, args.out,
             'no' if args.no_draw else 'yes' if seed == 1 else 'if_violated', sha)
            for path, case in cases for arm in case['arms'] for seed in range(1, case.get('seeds', args.seeds) + 1)]
    rows = collections.defaultdict(list)
    left = collections.Counter(j[1]['id'] for j in jobs)
    by_id = {c['id']: c for _p, c in cases}
    with multiprocessing.Pool(args.jobs, maxtasksperchild=8) as pool:  # [JUSTIFIED: harness value (report statistics and process settings), no game value]
        for r in pool.imap_unordered(one, jobs):
            rows[r['case']].append(r)
            left[r['case']] -= 1
            if not left[r['case']]:
                s = summarise(cfg, by_id[r['case']], sorted(rows[r['case']], key=lambda x: (x['arm'], x['seed'])))
                os.makedirs(os.path.join(args.out, r['case']), exist_ok=True)
                with open(os.path.join(args.out, r['case'], 'result.json'), 'w', encoding='utf-8') as f:
                    json.dump(s, f, indent=1)
                for arm, a in s['arms'].items():
                    print(f"{r['case']:<28} {arm:<8} n={a['fields']:<3} "
                          + (f"ERROR {a['errors'][0][-300:]}" if a['errors'] else f"REFUSED {a['refused']}" if a['refused'] else
                             f"ended {a['ended']} share A {a['mean_A_share']} B {a['mean_B_share']} ticks {a['mean_ticks']} "
                             f"nocontact {a['no_contact']} viol {a['violations']} anom {a['anomalies']}"), flush=True)
                held = [f"{p['id']}:{'ok' if p['holds'] else 'NO'}{'*' if p['discriminates'] else ''}({p['history_rate']}/{p['control_rate']})"
                        for p in s['predicates'] if p['holds'] is not None]
                if held:
                    print(f"{'':<28} predicates {' '.join(held)}", flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
