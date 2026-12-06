"""Post-hoc reader for long.py pickles (scratch). usage: python analyze.py RUN.pkl [CONTROL.pkl]"""
import sys, pickle, math
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.data.verbs import VERB_TABLE

def load(p):
    return pickle.load(open(p, 'rb'))

def per_season(r):
    print(f"== {r['arm']} seed {r['seed']}: {len(r['snap'])-1} seasons done; build {r['build_secs']}s; secs {r['secs']}")
    print("s | tick | ledger min/med/p90/max/mean | at_cap | evicted (claims; deed) | faded/half/zero % | deeds/triples | reg pairs | judged nz, mean|j| | told nz, mean|t| | max|j+t| | heritage nz | stance rows")
    for i, s in enumerate(r['snap']):
        f = s['fade']; a = max(1, f.get('all', 0))
        parts = list(zip(*s['reg'].values())) if s['reg'] else [(), (), (), ()]
        j = [x for x in parts[1] if x]; t = [x for x in parts[2] if x]; h = [x for x in parts[3] if x]
        jt = [abs(v[1] + v[2]) for v in s['reg'].values()]
        ev = r['evict'][i - 1] if i else None
        nst = sum(len(v) for v in s['stance'].values())
        print(f"{i:2d} | {s['tick']} | {s['lens'][0]}/{s['lens'][1]}/{s['lens'][2]}/{s['lens'][3]}/{s['lens'][4]:.0f} | {s['at_cap']} | "
              f"{(ev['claims'], ev['deed']) if ev else '-'} | {100*f.get('faded',0)/a:.0f}/{100*f.get('half',0)/a:.0f}/{100*f.get('zero',0)/a:.0f} | "
              f"{s['deeds']}/{s['deed_triples']} | {len(s['reg'])} | {len(j)}, {sum(map(abs,j))/max(1,len(j)):.3f} | {len(t)}, {sum(map(abs,t))/max(1,len(t)):.3f} | "
              f"{max(jt) if jt else 0:.2f} | {len(h)} | {nst}")
    print("watch per season: n | dec draw/pursuit/stance/p+s/other | mean|stance| sampled | mean|pursuit| sampled | top stance>pursuit % | max|st| | max|pu| | cand st nonzero %")
    for i, wv in enumerate(r['watch']):
        n = max(1, wv['n']); dc = Counter(wv['dec'])
        other = sum(v for k, v in dc.items() if k not in ('draw', 'pursuit', 'stance', 'pursuit+stance'))
        print(f"{i:2d} | {wv['n']} | {dc['draw']}/{dc['pursuit']}/{dc['stance']}/{dc['pursuit+stance']}/{other} | {wv['ss']/n:.2f} | {wv['sp']/n:.3f} | "
              f"{100*wv['top_st_gt_pu']/n:.0f} | {wv['max_st']:.1f} | {wv['max_pu']:.2f} | {100*wv['cand_st_nonzero']/max(1,wv['cands']):.0f}")
    print("refusal memory liveness by age (live/gone):")
    for i, s in enumerate(r['snap']):
        rm = s['refm']
        ages = sorted({k[0] for k in rm})
        print(f"  snap {i}: " + ' '.join(f"a{a}:{rm.get((a,'live'),0)}/{rm.get((a,'gone'),0)}" for a in ages))
    print("evicted claim ages per season:", [dict(sorted(e['age'].items())) for e in r['evict']])
    print("event kinds of interest per season:")
    KK = ('stance.moved', 'challenge.issued', 'duel.yielded', 'fight.declared', 'person.died', 'plot.laid', 'plot.joined', 'argument.won', 'pursuit.moved',
          'confidence.broken', 'case.opened', 'covenant.offered', 'arrest.made', 'capture.declared', 'war.declared', 'march.declared', 'record.forged', 'site.damaged', 'rung.seized')
    for i, k in enumerate(r['kinds']):
        print(f"  {i:2d} " + ' '.join(f"{kk.split('.')[0][:6]}.{kk.split('.')[1][:5]}={k.get(kk,0)}" for kk in KK if k.get(kk, 0)))

def dyn(v):
    return v[1] + v[2]          # judged + told: the half that can move in play

def trajectories(r):
    snaps = r['snap']; S = len(snaps)
    print("== regard trajectories (dynamic half = judged + told)")
    up = down = same = flip = 0; down_examples = []
    for i in range(1, S - 1):
        a, b = snaps[i]['reg'], snaps[i + 1]['reg']
        for k in set(a) | set(b):
            x = dyn(a.get(k, (0, 0, 0, 0))); y = dyn(b.get(k, (0, 0, 0, 0)))
            if x == 0 and y == 0: continue
            if abs(y) > abs(x) + 1e-9: up += 1
            elif abs(y) < abs(x) - 1e-9:
                down += 1
                if len(down_examples) < 5: down_examples.append((i, k, x, y))
            else: same += 1
            if x * y < 0: flip += 1
    print(f"consecutive-season moves of |dyn|: grew {up}, shrank {down}, unchanged {same}, sign flips {flip}; shrink examples {down_examples}")
    # distribution of dyn per season
    for i in (1, S // 2, S - 1):
        vals = sorted(dyn(v) for v in snaps[i]['reg'].values() if dyn(v))
        if not vals: continue
        q = lambda f: vals[min(len(vals) - 1, int(f * len(vals)))]
        print(f"  snap {i}: n {len(vals)} min {vals[0]:.3f} p05 {q(.05):.3f} p50 {q(.5):.3f} p95 {q(.95):.3f} max {vals[-1]:.3f}; neg {sum(1 for v in vals if v<0)} pos {sum(1 for v in vals if v>0)}")
    # persistence and mutuality of negative dynamic regard
    for T in (0.0, 0.25, 1.0):
        persist = Counter(); mutual_by = []
        for i in range(1, S):
            reg = snaps[i]['reg']
            neg = {k for k, v in reg.items() if dyn(v) < -T}
            for k in neg: persist[k] += 1
            mutual_by.append(sum(1 for (p, s) in neg if (s, p) in neg) // 2)
        runs = Counter(min(v, 12) for v in persist.values())
        print(f"  dyn < -{T}: pairs ever {len(persist)}; seasons-held histogram {dict(sorted(runs.items()))}; mutual pairs per snap {mutual_by}")
    for T in (0.0, 0.25, 1.0):
        persist = Counter(); mutual_by = []
        for i in range(1, S):
            reg = snaps[i]['reg']
            pos = {k for k, v in reg.items() if dyn(v) > T}
            for k in pos: persist[k] += 1
            mutual_by.append(sum(1 for (p, s) in pos if (s, p) in pos) // 2)
        runs = Counter(min(v, 12) for v in persist.values())
        print(f"  dyn > +{T}: pairs ever {len(persist)}; seasons-held histogram {dict(sorted(runs.items()))}; mutual pairs per snap {mutual_by}")
    # stored and heritage halves: do they change?
    st = [sum(len(v) for v in s['stance'].values()) for s in snaps]
    her = [sum(1 for v in s['reg'].values() if v[3]) for s in snaps]
    chg = 0
    for i in range(1, S):
        if snaps[i]['stance'] != snaps[i - 1]['stance']: chg += 1
    print(f"  stance rows per snap {st}; snaps where any stance row changed {chg}; heritage-nonzero pairs per snap {her}")

def person_target(a):
    _, actor, verb, subj, to = a
    return subj, to

def acts_vs_regard(r, label):
    snaps = r['snap']; persons = set(snaps[0]['persons'])
    tab = defaultdict(Counter); tot = Counter()
    pair_seasons = defaultdict(set); per_actor = defaultdict(Counter)
    for s, acts in enumerate(r['acts']):
        reg = snaps[s]['reg']        # regard held BEFORE season s
        for a in acts:
            _, actor, verb, subj, to = a
            for role, x in (('subject', subj), ('to', to)):
                if x in persons and x != actor:
                    v = reg.get((actor, x), (0, 0, 0, 0)); R = sum(v)
                    b = 'neg' if R < -0.05 else 'pos' if R > 0.05 else 'zero'
                    sign = VERB_TABLE[verb].regard_sign if verb in VERB_TABLE else 0
                    tab[(role, sign)][b] += 1; tot[b] += 1
                    pair_seasons[(actor, x)].add(s); per_actor[actor][x] += 1
    print(f"== acts aimed at a person, by the actor's regard of him BEFORE the season ({label})")
    for k in sorted(tab): print(f"  role {k[0]:7s} row sign {k[1]:+d}: {dict(tab[k])}")
    print(f"  all: {dict(tot)}")
    rep = Counter(min(len(v), 12) for v in pair_seasons.values())
    conc = [max(c.values()) / sum(c.values()) for c in per_actor.values() if sum(c.values()) >= 5]
    print(f"  (actor, person) pairs: {len(pair_seasons)}; seasons-in-which-the-pair-recurs histogram {dict(sorted(rep.items()))}; "
          f"mean top-target share over actors with >=5 person-aimed acts {sum(conc)/max(1,len(conc)):.3f} (n={len(conc)})")
    return pair_seasons

def distinctness(r):
    acts = r['acts']; S = len(acts)
    if S < 2: return
    k = max(1, min(3, S // 2))
    def mixes(rng):
        m = defaultdict(Counter)
        for s in rng:
            for a in acts[s]: m[a[1]][a[2]] += 1
        return m
    def jsd(p, q):
        keys = set(p) | set(q); n1 = sum(p.values()); n2 = sum(q.values())
        out = 0.0
        for k in keys:
            a = p.get(k, 0) / n1; b = q.get(k, 0) / n2; m = (a + b) / 2
            if a: out += 0.5 * a * math.log(a / m)
            if b: out += 0.5 * b * math.log(b / m)
        return out
    def ent(c):
        n = sum(c.values()); return -sum(v / n * math.log(v / n) for v in c.values())
    pur = r['pursuits']
    def cos(a, b):
        ks = set(a) | set(b); num = sum(a.get(k, 0) * b.get(k, 0) for k in ks)
        da = math.sqrt(sum(v * v for v in a.values())); db = math.sqrt(sum(v * v for v in b.values()))
        return num / (da * db) if da and db else None
    def spearman(xs, ys):
        def rk(v):
            o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
            for i, j in enumerate(o): r[j] = i
            return r
        a, b = rk(xs), rk(ys); n = len(a); ma = sum(a) / n; mb = sum(b) / n
        num = sum((x - ma) * (y - mb) for x, y in zip(a, b)); den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
        return num / den if den else 0
    print(f"== distinctness of persons' act mixes (windows of {k} seasons)")
    for name, rng in (('early', range(0, k)), ('late', range(S - k, S))):
        m = mixes(rng); ids = [p for p in m if sum(m[p].values()) >= 3]
        top = Counter(); allv = Counter()
        for p in ids: top[m[p].most_common(1)[0][0]] += 1; allv.update(m[p])
        js = []; cs = []
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                c = cos(pur.get(ids[i], {}), pur.get(ids[j], {}))
                if c is None: continue
                js.append(jsd(m[ids[i]], m[ids[j]])); cs.append(c)
        rho = spearman(cs, [-x for x in js]) if js else 0
        n = sum(allv.values())
        print(f"  {name}: persons {len(ids)}; distinct top verbs {len(top)}; top-verb modal {top.most_common(3)}; oblige share {allv['oblige']/max(1,n):.2f}; "
              f"mean entropy {sum(ent(m[p]) for p in ids)/max(1,len(ids)):.2f} nats; mean pairwise JSD {sum(js)/max(1,len(js)):.3f}; "
              f"Spearman(pursuit cosine, act-mix similarity) {rho:.3f} over {len(js)} pairs")
    # pursuit-vector spread
    vs = list(pur.values()); cs = []
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            c = cos(vs[i], vs[j])
            if c is not None: cs.append(c)
    cs.sort()
    print(f"  pursuit cosine between persons: n {len(cs)} min {cs[0]:.2f} p10 {cs[len(cs)//10]:.2f} median {cs[len(cs)//2]:.2f} p90 {cs[9*len(cs)//10]:.2f}")


def per_verb_and_reciprocity(r, label):
    snaps = r['snap']; persons = set(snaps[0]['persons'])
    pv = defaultdict(Counter)
    first = {}; aimed = defaultdict(set)
    for s, acts in enumerate(r['acts']):
        reg = snaps[s]['reg']
        for a in acts:
            _, actor, verb, subj, to = a
            if subj in persons and subj != actor:
                R = sum(reg.get((actor, subj), (0, 0, 0, 0)))
                pv[verb]['neg' if R < -0.05 else 'pos' if R > 0.05 else 'zero'] += 1
            x = subj if subj in persons and subj != actor else (to if to in persons and to != actor else None)
            if x is None: continue
            aimed[s].add((actor, x))
            first.setdefault((actor, x), s)
    print(f"== per verb, acts whose SUBJECT (what stance_term reads) is a person, by actor's prior regard of the subject ({label})")
    for v, c in sorted(pv.items(), key=lambda kv: -sum(kv[1].values())):
        sg = VERB_TABLE[v].regard_sign if v in VERB_TABLE else 0
        print(f"  {v:14s} sign {sg:+d} {dict(c)}")
    # reciprocity: X aimed at Y first at season s; does Y aim at X at any later season?
    S = len(r['acts']); later = defaultdict(set)
    for s in range(S):
        for t in range(s + 1, S): later[s] |= aimed[t]
    hit = n = 0; base_hit = base_n = 0
    actors_later = {s: {p for (p, _) in later[s]} for s in range(S)}
    for (x, y), s in first.items():
        if s >= S - 1 or y not in actors_later[s]: continue
        n += 1; hit += (y, x) in later[s]
        # baseline: Y aims at a random other person Z he had not been aimed at by
        tg = {b for (a, b) in later[s] if a == y}
        base_n += 1; base_hit += len(tg) / max(1, len(persons) - 1)
    print(f"  reciprocity: of {n} first X->Y aims (Y acts later), Y aims back at X later in {hit} ({hit/max(1,n):.3f}); "
          f"chance baseline (Y's later targets / persons) {base_hit/max(1,base_n):.3f}")


def neg_sources(r):
    snaps = r['snap']; persons = set(snaps[0]['persons'])
    c = Counter(); targets = Counter()
    for s, acts in enumerate(r['acts']):
        reg = snaps[s]['reg']
        for (_, actor, verb, subj, to) in acts:
            if subj in persons and subj != actor:
                v = reg.get((actor, subj), (0, 0, 0, 0)); R = sum(v)
                if R < -0.05:
                    part = max(range(4), key=lambda i: abs(v[i]) if v[i] < 0 else 0)
                    c[(verb, ('stored', 'judged', 'told', 'heritage')[part])] += 1; targets[subj] += 1
    print("== acts on a disliked subject: which regard part carries the dislike (largest negative addend)")
    print("  ", dict(c)); print("   distinct disliked subjects acted on:", len(targets), targets.most_common(5))

if __name__ == '__main__':
    r = load(sys.argv[1])
    per_season(r); trajectories(r); acts_vs_regard(r, r['arm']); per_verb_and_reciprocity(r, r['arm']); distinctness(r); neg_sources(r)
    if len(sys.argv) > 2:
        c = load(sys.argv[2]); print('\n######## CONTROL'); per_season(c); trajectories(c); acts_vs_regard(c, c['arm']); per_verb_and_reciprocity(c, c['arm']); distinctness(c); neg_sources(c)
