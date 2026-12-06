"""A5 leverage probe (scratch; edits no repo file). One realm, real chooser, N seasons, arms flip shipped values IN-PROCESS only.
usage: lev.py ARM SEED SEASONS OUT.json
ARM: ship | aim1 | needfirst | needfirst_aim1 | mortal | season_bite | all
"""
import sys, json, time
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH
import engine.season.queries.world_q as WQ

arm, seed, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
arms = set(arm.split('+'))
if 'needfirst' in arms:
    _orig = WQ.attention_key
    def attention_key(w, p, ambs=None, refs_of=None):
        k = _orig(w, p, ambs, refs_of)
        def key(q):
            t = k(q)
            return ((-1,) + t[1:]) if q.source == 'need' else t
        return key
    WQ.attention_key = attention_key
w = build_realm(seed, None)
fx = w.fixtures
if 'aim1' in arms: fx = fx.sweep('aim_gain', 1.0)
if 'risk' in arms: fx = fx.sweep('risk_gain', 0.1)
if 'mortal' in arms: fx = fx.sweep('illness_rate', 0.05)
if 'scale' in arms: fx = fx.sweep('stance_scale', 0.8)
if 'aim10' in arms: fx = fx.sweep('aim_gain', 10.0)
w.fixtures = fx
dec = Counter(); src = Counter(); topv = Counter(); share = Counter(); srcdec = Counter()
NAMES = ('pursuit', 'stance', 'fit', 'aim', 'risk', 'duty')
def watch(p, q, ranked, terms, sampled):
    src[q.source] += 1
    if not ranked: return
    r = CH.deciding_term(ranked, terms, sampled[0], CH.own_temperature(p, w.fixtures))
    dec[r['decider']] += 1; srcdec[(q.source, r['decider'])] += 1
    i = next(j for j, c in enumerate(ranked) if c is sampled[0])
    t = terms[i]; tot = sum(abs(x) for x in t) or 1.0
    for nm, x in zip(NAMES, t): share[nm] += abs(x) / tot
    topv[(q.source, sampled[0].verb)] += 1
d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
t0 = time.time()
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
kinds = Counter(e.kind for e in w.log)
acts = [(a.actor, a.verb, str((a.payload or {}).get('subject')) if isinstance(a.payload, dict) else None) for a in d.resolved]
KEY = ['person.died','tenure.closed','succession.claimed','office.established','confer.held','war.declared','field.won','field.lost','field.drawn',
       'rung.seized','march.declared','residence.changed','travel.moved','site.restored','site.worked','dispensation.issued','compliance.given',
       'compliance.withheld','stance.moved','petition.carried','plot.laid','plot.joined','duel.yielded','argument.won','pursuit.moved','declare.refused']
res = {'arm': arm, 'seed': seed, 'seasons': n, 'secs': round(time.time()-t0), 'acts': len(acts), 'events': len(w.log),
       'verbs': dict(Counter(a[1] for a in acts).most_common()), 'src': dict(src), 'dec': dict(dec),
       'srcdec': {f'{a}|{b}': v for (a, b), v in srcdec.items()},
       'share_mean': {k: round(v / max(1, sum(dec.values())), 3) for k, v in share.items()},
       'need_top_verbs': dict(Counter({v: c for (s, v), c in topv.items() if s == 'need'}).most_common(12)),
       'key_kinds': {k: kinds.get(k, 0) for k in KEY}, 'acts_list': acts,
       'seated': sum(1 for o in w.offices.values() if any(True for _ in [0])) if hasattr(w, 'offices') else None}
json.dump(res, open(out, 'w'))
print(json.dumps({k: v for k, v in res.items() if k not in ('acts_list',)}, indent=None)[:3000])
