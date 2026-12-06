"""Compare an arm's act.py JSON against a control's, season by season. usage: cmp.py CONTROL.json ARM.json [ARM2.json ...]"""
import sys, json
from collections import Counter
ctl = json.load(open(sys.argv[1]))
def short(r, upto):
    ps = r['per_season'][:upto]
    return [(p['tick'], p.get('hash'), p.get('digest_beh_act'), p.get('folded_cum'), p.get('acts_store'), p['deaths'],
             p['seats_held_end'], p['seats_vacated(held->empty)'], p['seats_turned(held->other)'], p['seats_refilled(empty->held)'],
             p['tenure.closed'], p['tenure.opened'], p['succession.claimed'], p['clock_true']) for p in ps]
for path in sys.argv[2:]:
    r = json.load(open(path))
    n = min(len(ctl['per_season']), len(r['per_season']))
    print('=' * 100); print(path, 'sets', r['sets'], 'plants', r['plants'], 'tensions', r['tensions'], 'secs', r.get('secs'))
    print('build_hash ctl/arm', ctl['build_hash'][:16], r['build_hash'][:16], 'born', r.get('born_at_build'))
    for a, b in zip(short(ctl, n), short(r, n)):
        print(' CTL', a); print(' ARM', b)
    if len(r['per_season']) > n:
        for b in short(r, len(r['per_season']))[n:]:
            print(' ARM+', b)
    same_len = len(ctl['per_season']) == len(r['per_season'])
    if same_len:
        vc, va = Counter(ctl['verbs_folded']), Counter(r['verbs_folded'])
        print(' verbs folded delta', {k: va[k] - vc[k] for k in sorted(set(vc) | set(va)) if va[k] != vc[k]})
        ec, ea = ctl['event_kinds'], r['event_kinds']
        print(' event kinds delta', {k: ea.get(k, 0) - ec.get(k, 0) for k in sorted(set(ec) | set(ea)) if ea.get(k, 0) != ec.get(k, 0)})
        print(' never_attempted: newly attempted', sorted(set(ctl['never_attempted']) - set(r['never_attempted'])),
              'newly unattempted', sorted(set(r['never_attempted']) - set(ctl['never_attempted'])))
        print(' strife codes ctl', ctl['strife_codes']); print(' strife codes arm', r['strife_codes'])
    else:
        print(' (different season counts: aggregate deltas not comparable)')
        print(' arm verbs folded', r['verbs_folded'])
        print(' arm never_attempted', len(r['never_attempted']), r['never_attempted'])
        print(' arm strife codes', r['strife_codes'])
    print(' believed clocks arm', r.get('believed_clocks'))
    print(' invariants arm', r['invariant_violations'], '| rival groups', r.get('rival_groups'), '| persons_new', r.get('persons_new'), 'gone', r.get('persons_gone'))
    print(' final hash ctl/arm', ctl['hash'][:16], r['hash'][:16], 'beh', ctl.get('behaviour_digest'), r.get('behaviour_digest'))
