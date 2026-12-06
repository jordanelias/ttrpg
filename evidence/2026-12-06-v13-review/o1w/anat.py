"""O1 anatomy probe (scratch; edits no repo file). build_realm(seed), real chooser via boot.chooser(watch=), 1 season.
Arms patch the chooser IN-PROCESS only (a scratch copy of score_terms/score_total/TERM_NAMES), never the repo.
usage: anat.py ARM SEED OUT.json   ARM: ship | stake:<gain> | ...
"""
import sys, json, time, statistics as st
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH

arm, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
V18 = ['arrest','confer','convene','dispatch','establish','evade / defy','fight','forgive','found','march','move','requisition','restore','retain','revoke','sabotage','succeed','work']
w = build_realm(seed, None)
NAMES = list(CH.TERM_NAMES)
if arm.startswith('stake'):
    import o1_stake
    o1_stake.install(CH, w, arm)
    NAMES = list(CH.TERM_NAMES)
formed = Counter(); delibs = Counter(); zero = Counter(); sig = defaultdict(Counter); score_by = defaultdict(list); top_by = Counter()
rankpct = defaultdict(list); deltop = defaultdict(list)
dec = Counter(); src = Counter(); topscore = []; ncand = []; tiedn = []
tie_obs = Counter(); tie_exp = Counter(); fieldzero = 0; topzero = 0; nd = 0
def watch(p, q, ranked, terms, sampled):
    global fieldzero, topzero, nd
    src[q.source] += 1
    if not ranked: return
    nd += 1
    tau = CH.own_temperature(p, w.fixtures)
    r = CH.deciding_term(ranked, terms, sampled[0], tau)
    dec[r['decider'] if r['decider'] != 'draw' else 'draw:' + str(r['draw_kind'])] += 1
    sc = [CH.score_total(t) for t in terms]
    best = sc[0]; topscore.append(best); ncand.append(len(sc))
    fieldzero += r['field_zero']; topzero += abs(best) <= 1e-9
    tied = [i for i, s in enumerate(sc) if abs(s - best) <= 1e-9]
    tiedn.append(len(tied))
    if len(tied) >= 2:
        vs = Counter(ranked[i].verb for i in tied)
        if len(vs) >= 2:
            ch = sampled[0].verb
            tie_obs[ch] += 1
            for v, k in vs.items(): tie_exp[v] += k / len(tied)
    seen = set()
    for i, (c, t, s) in enumerate(zip(ranked, terms, sc)):
        formed[c.verb] += 1
        if abs(s) <= 1e-12: zero[c.verb] += 1
        sig[c.verb][''.join(n[0] if abs(x) > 1e-12 else '.' for n, x in zip(NAMES, t))] += 1
        if c.verb not in seen:
            seen.add(c.verb); delibs[c.verb] += 1
            rankpct[c.verb].append(i / max(1, len(ranked) - 1)); score_by[c.verb].append(s); deltop[c.verb].append(best)
    top_by[sampled[0].verb] += 1
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
t0 = time.time()
d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
att = Counter(a.verb for a in d.resolved)
kinds = Counter(e.kind for e in w.log)
refused = Counter()
for e in w.log:
    if e.kind.endswith('.refused'): refused[e.kind[:-8]] += 1
med = lambda xs: round(st.median(xs), 3) if xs else None
res = {'arm': arm, 'seed': seed, 'secs': round(time.time() - t0), 'deliberations': nd, 'src': dict(src), 'acts': sum(att.values()),
       'decider': dict(dec), 'field_zero': fieldzero, 'top_exactly_zero': topzero,
       'cands_median': med(ncand), 'top_median': med(topscore), 'tied_at_top_mean': round(st.mean(tiedn), 2),
       'tie_obs_vs_candidate_share': {v: (tie_obs[v], round(tie_exp[v], 1)) for v in sorted(tie_exp, key=lambda v: -tie_exp[v])[:15]},
       'attempted': dict(att.most_common()), 'refused_kinds': dict(refused.most_common(25)),
       'top_verbs': dict(top_by.most_common(20)),
       'per_verb': {v: {'formed': formed[v], 'delibs': delibs[v], 'zero_share': round(zero[v] / formed[v], 3), 'sig': dict(sig[v].most_common(4)),
                        'score_med': med(score_by[v]), 'score_max': round(max(score_by[v]), 3), 'rankpct_med': med(rankpct[v]), 'top_med': med(deltop[v]),
                        'attempted': att.get(v, 0)} for v in sorted(formed)},
       'key_kinds': {k: kinds.get(k, 0) for k in ['succession.claimed','tenure.opened','office.established','residence.changed','travel.moved','requisition.taken',
                     'site.restored','site.worked','date.scheduled','order.given','march.declared','field.won','field.lost','field.unopposed','rung.seized','war.declared','tenure.closed',
                     'duty.taken','argument.won','covenant.offered','plot.laid','stance.moved','arrest.made','retain.accepted']}}
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps({k: res[k] for k in ['arm','seed','secs','deliberations','src','acts','decider','field_zero','top_exactly_zero','cands_median','top_median','tied_at_top_mean']}))
print('V18', {v: (res['per_verb'].get(v, {}).get('formed', 0), res['per_verb'].get(v, {}).get('attempted', 0)) for v in V18})
print('TURNOVER EVENTS', res['key_kinds'])
