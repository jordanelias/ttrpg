"""X1 full-season arm runner. usage: run_arm.py ARM SEED SEASONS OUT.json [repeat]
Builds build_realm(seed, fixtures=REALM_FIXTURES + ARM overrides), plays SEASONS on the shipped chooser (boot.chooser),
records per-season hash, attempts/made/refused per verb, event kinds, strife codes, deaths, tenure turnover,
invariant violations, and the chooser's deciding-term labels through the watch hook. No repo edit."""
import sys, json, time, traceback
from collections import Counter
sys.path.insert(0, '/home/user/ttrpg'); sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/x1')
from arms import SINGLE
arm, seed, seasons, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
t0 = time.time()
res = dict(arm=arm, seed=seed, seasons=seasons, ok=True)
try:
    from engine.season.data.fixtures import REALM_FIXTURES
    from engine.season.boot.realm import build_realm
    from engine.season.boot.chooser import chooser
    from engine.season.loop.driver import SeasonDriver, resolvable_verbs
    from engine.season.decision.choose import deciding_term, own_temperature, TERM_NAMES
    from engine.season.harness.corpus_run import attempts
    from engine.season.harness import invariants as INV
    from engine.season.harness import strife as ST
    ov = SINGLE.get(arm)
    if ov is None:
        import ship_sets; ov = ship_sets.SETS[arm]
    fx = REALM_FIXTURES
    for k, v in ov.items():
        if k not in fx._v: raise KeyError(f"no fixture {k}")
        fx = fx.sweep(k, v)
    res['overrides'] = {k: repr(v) for k, v in ov.items()}
    w = build_realm(seed, fixtures=fx)
    res['build_hash'] = w.content_hash()
    deciders = Counter(); nz = Counter(); ncand = 0; ndelib = 0; tied = 0
    def watch(p, q, ranked, terms, sampled):
        global ncand, ndelib, tied
        ndelib += 1; ncand += len(ranked)
        for t in terms:
            for i, x in enumerate(t):
                if x: nz[TERM_NAMES[i]] += 1
        if ranked:
            tot = [sum(t) for t in terms]
            if len(tot) > 1 and abs(tot[0] - tot[1]) <= 1e-9: tied += 1
            d = deciding_term(ranked, terms, sampled[0] if sampled else None, own_temperature(p, w.fixtures))
            deciders[d['decider'] if d['decider'] != 'draw' else 'draw:' + str(d['draw_kind'])] += 1
    d = SeasonDriver(w)
    ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
    res['season_hash'] = []; res['season_acts'] = []
    for s in range(seasons):
        r = d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
        res['season_hash'].append(w.content_hash()); res['season_acts'].append(r.get('acts'))
        res.setdefault('endings', []).append(list(map(str, r.get('endings', []))))
    rows = attempts(w, seasons)
    att, made, ref = Counter(), Counter(), Counter()
    for a, m, no in rows:
        att[a.verb] += 1
        if m: made[a.verb] += 1
        if no: ref[a.verb] += 1
    res['attempted'] = dict(att); res['made'] = dict(made); res['refused'] = dict(ref)
    kinds = Counter(e.kind for e in w.log)
    res['kinds'] = dict(kinds); res['n_events'] = len(w.log)
    res['resolved'] = len(d.resolved)
    res['deaths'] = kinds.get('person.died', 0)
    res['turnover'] = {k: v for k, v in kinds.items() if k.startswith(('tenure.', 'succession', 'duty.', 'office.'))}
    res['persons_end'] = sum(1 for p in w.persons.values() if getattr(p, 'exists', True))
    # strife codes
    rd = ST.readers_for(w); seen, act, resid = Counter(), Counter(), Counter()
    for e in w.log: ST.count_event(e, rd, seen, act, resid)
    sig = {g['code'] for g in ST.SIGNATURES}
    codes = {}
    for row in ST.MOVES:
        stt, n = ST.grade(row, seen, act, row['code'] in sig)
        codes[row['code']] = (stt, n)
    res['strife'] = codes
    res['strife_nonzero'] = sorted(c for c, (s_, n) in codes.items() if n)
    res['invariants'] = INV.violations(w)
    res['census'] = INV.carrier_census(w)
    res['deciders'] = dict(deciders); res['term_nonzero'] = dict(nz); res['n_delib'] = ndelib; res['n_cand'] = ncand; res['tied_top'] = tied
    import os
    if os.environ.get('X1_REGARD'):
        # B98.09's reading + O4's ratio: over (holder, person he holds a claim about) pairs, the addends of regard under THIS arm's fx
        from engine.season.queries.person_q import regard_parts
        import statistics as stt
        comp, st_, jd, tl = [], [], [], []
        for p in w.persons.values():
            subs = {c.subject for c in p.ledger if c.subject in w.persons and c.subject != p.id}
            for s in subs:
                rp = regard_parts(p, s, w.fixtures)
                if rp.judged or rp.told: comp.append(abs(rp.judged + rp.told))
                if rp.stored: st_.append(abs(rp.stored))
                if rp.judged: jd.append(abs(rp.judged))
                if rp.told: tl.append(abs(rp.told))
        f = lambda xs: dict(n=len(xs), mean=round(sum(xs) / len(xs), 4) if xs else 0, median=round(stt.median(xs), 4) if xs else 0, max=round(max(xs), 3) if xs else 0)
        res['regard_reading'] = dict(computed=f(comp), stored=f(st_), judged=f(jd), told=f(tl))
    if os.environ.get('X1_SCARS'):
        sc = Counter()
        for p in w.persons.values():
            m = max((v for v in (getattr(p, 'scar', {}) or {}).values()), default=0)
            sc['>=3' if m >= 3 else str(m)] += 1
        res['scar_max_dist'] = dict(sc)
except Exception as e:
    res['ok'] = False; res['error'] = repr(e); res['tb'] = traceback.format_exc()[-3000:]
res['secs'] = round(time.time() - t0, 1)
json.dump(res, open(out, 'w'), indent=0, default=str)
print(arm, seed, seasons, 'ok' if res['ok'] else res.get('error'), res.get('season_hash'), res['secs'], flush=True)
