"""Compare run_arm outputs against the control at the same seed/seasons. usage: compare.py SEED SEASONS [arm ...]"""
import sys, json, glob, os
from collections import Counter
D = '/tmp/claude-0/s/820534643000/scratchpad/x1'
seed, seasons = int(sys.argv[1]), int(sys.argv[2])
NEVER = ['arrest', 'assign_troops', 'capture', 'confer', 'convene', 'destroy_record', 'disband_unit', 'discharge_troops', 'dispatch',
         'establish', 'fight', 'forgive', 'form_unit', 'found', 'interrogate', 'march', 'marshal', 'move', 'order_unit', 'recruit',
         'requisition', 'restore', 'retain', 'revoke', 'sabotage', 'succeed', 'surrender', 'work']
def load(arm):
    f = f'{D}/r_{arm}_{seed}_{seasons}.json'
    return json.load(open(f)) if os.path.exists(f) else None
C = load('control')
arms = sys.argv[3:] or sorted({os.path.basename(f).split('_')[1] if False else os.path.basename(f)[2:-len(f'_{seed}_{seasons}.json')]
                               for f in glob.glob(f'{D}/r_*_{seed}_{seasons}.json')})
def draw_share(r):
    dd = r.get('deciders', {}); n = sum(dd.values()) or 1
    return round(sum(v for k, v in dd.items() if k.startswith('draw')) / n, 3), n
def kinds_delta(a, c, top=8):
    ks = set(a['kinds']) | set(c['kinds'])
    dl = {k: a['kinds'].get(k, 0) - c['kinds'].get(k, 0) for k in ks}
    dl = {k: v for k, v in dl.items() if v}
    return dict(sorted(dl.items(), key=lambda kv: -abs(kv[1]))[:top])
for arm in arms:
    r = load(arm)
    if r is None: print(arm, 'MISSING'); continue
    if not r['ok']: print(arm, 'ERROR', r.get('error')); print(r.get('tb', '')[-800:]); continue
    line = dict(arm=arm, hash=r['season_hash'][-1][:8], resolved=r['resolved'], events=r['n_events'], deaths=r['deaths'],
                inv=len(r['invariants']), draw=draw_share(r), secs=r['secs'])
    if C and arm != 'control':
        line['hash_eq'] = r['season_hash'] == C['season_hash']
        line['d_resolved'] = r['resolved'] - C['resolved']
        att_new = sorted(v for v in NEVER if r['attempted'].get(v, 0) and not C['attempted'].get(v, 0))
        made_new = sorted(v for v in r['made'] if r['made'][v] and not C['made'].get(v, 0))
        line['never_now_attempted'] = att_new
        line['verbs_newly_made'] = made_new
        line['strife_new'] = sorted(set(r['strife_nonzero']) - set(C['strife_nonzero']))
        line['strife_lost'] = sorted(set(C['strife_nonzero']) - set(r['strife_nonzero']))
        va = Counter(r['attempted']); vc = Counter(C['attempted'])
        dv = {v: va[v] - vc[v] for v in set(va) | set(vc) if va[v] != vc[v]}
        line['d_attempted'] = dict(sorted(dv.items(), key=lambda kv: -abs(kv[1]))[:8])
        line['d_kinds'] = kinds_delta(r, C)
        line['tenure'] = {k: v for k, v in r['kinds'].items() if k.startswith(('tenure.', 'succession', 'person.died', 'office.'))}
    print(json.dumps(line, default=str))
if C:
    print('CONTROL never-attempted (of 28):', [v for v in NEVER if not C['attempted'].get(v, 0)].__len__(), 'strife nonzero', C['strife_nonzero'])
