"""G2 multi-season memory/relationship instrument (scratch; edits no repo file).
usage: python long.py ARM SEED SEASONS OUT.pkl
ARM: ship | s0 (stance_scale 0: regard computed, weightless in choice) | rm0 (refusal_memory 0) ; join with '+'
Per season (end): ledger sizes, evictions (patched counter), present-confidence fade, deed multiplicity,
regard_parts for every (holder, person) pair with a nonzero part, stance rows, refusal-memory liveness by age,
acts (actor, verb, subject, to), event kinds, and the chooser's term magnitudes via the watch hook.
"""
import sys, time, pickle, math
from collections import Counter, defaultdict
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
from engine.season.decision import choose as CH
from engine.season.state import ledgers as LG
from engine.season.state.ledgers import present_confidence
from engine.season.queries.person_q import regard_parts, is_deed, refusal_memory_claim
from engine.season.data.verbs import VERB_TABLE

arm, seed, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
arms = set(arm.split('+'))

# --- eviction counter (wraps the module attribute witness calls as `ledgers.evict_over_cap`)
EVICT = Counter(); EVICT_AGE = Counter(); EVICT_DEED = Counter(); CUR = {'tick': 0}
_orig_evict = LG.evict_over_cap
def _counting_evict(ledger, cap, tick=0, decay=0):
    ev = _orig_evict(ledger, cap, tick, decay)
    if ev:
        EVICT['calls'] += 1; EVICT['claims'] += len(ev)
        for c in ev:
            EVICT_AGE[max(0, tick - c.when)] += 1
            if is_deed(c): EVICT_DEED['deed'] += 1
    return ev
LG.evict_over_cap = _counting_evict

REFUSAL_KINDS = set()
for r in VERB_TABLE.values():
    e = r.emits_on_refusal
    if isinstance(e, dict):
        for v in e.values(): REFUSAL_KINDS.update(v if isinstance(v, (tuple, list)) else (v,))
    else:
        REFUSAL_KINDS.update(e or ())
    m = getattr(r, 'emits_on_refusal_by_clause', None)
    if isinstance(m, dict):
        for v in m.values(): REFUSAL_KINDS.update(v if isinstance(v, (tuple, list)) else (v,))

t_build = time.time()
w = build_realm(seed, None)
fx = w.fixtures
if 's0' in arms: fx = fx.sweep('stance_scale', 0)
if 'rm0' in arms: fx = fx.sweep('refusal_memory', 0.0)
w.fixtures = fx
t_build = time.time() - t_build

W = {'dec': Counter(), 'n': 0, 'sp': 0.0, 'ss': 0.0, 'top_st_gt_pu': 0, 'st_hist': Counter(), 'pu_hist': Counter(),
     'max_st': 0.0, 'max_pu': 0.0, 'cand_st_nonzero': 0, 'cands': 0}
def _bin(x):
    a = abs(x)
    for b in (0, 0.1, 0.5, 1, 2, 5, 10, 20, 50, 100):
        if a <= b: return b
    return 999
def watch(p, q, ranked, terms, sampled):
    if not ranked: return
    W['n'] += 1
    try:
        r = CH.deciding_term(ranked, terms, sampled[0], CH.own_temperature(p, w.fixtures))
        W['dec'][r['decider']] += 1
    except Exception as e:
        W['dec']['ERR'] += 1
    i = next((j for j, c in enumerate(ranked) if c is sampled[0]), 0)
    t = terms[i]
    W['sp'] += abs(t[0]); W['ss'] += abs(t[1])
    W['st_hist'][_bin(t[1])] += 1; W['pu_hist'][_bin(t[0])] += 1
    top = terms[0]
    if abs(top[1]) > abs(top[0]): W['top_st_gt_pu'] += 1
    for tt in terms:
        W['cands'] += 1
        if tt[1]: W['cand_st_nonzero'] += 1
        W['max_st'] = max(W['max_st'], abs(tt[1])); W['max_pu'] = max(W['max_pu'], abs(tt[0]))

def snapshot():
    tick = w.tick; decay = w.fixtures.claim_decay(); cap = w.fixtures.get('ledger_cap')
    persons = w.persons
    lens = sorted(len(p.ledger) for p in persons.values())
    fade = Counter(); deedn = 0; deed_trip = 0
    reg = {}; refm = Counter()
    for pid, p in persons.items():
        cands = set()
        trips = set()
        for c in p.ledger:
            pc = present_confidence(c.confidence, c.when, tick, decay)
            fade['all'] += 1
            if pc < c.confidence: fade['faded'] += 1
            if pc <= c.confidence // 2: fade['half'] += 1
            if pc == 0: fade['zero'] += 1
            if c.subject in persons: cands.add(c.subject)
            who = getattr(c.value, 'who', None)
            if who in persons: cands.add(who)
            if is_deed(c):
                deedn += 1; trips.add((c.subject, c.predicate, str(c.value)))
            if c.predicate in REFUSAL_KINDS and c.doer == pid and c.firsthand:
                age = max(0, tick - c.when)
                live = refusal_memory_claim(p, (c.predicate,), c.subject, tick, decay) is c
                refm[(min(age, 12), 'live' if live else 'gone')] += 1
        deed_trip += len(trips)
        for row in p.stance:
            if len(row) >= 3 and row[0] in persons: cands.add(row[0])
        cands.discard(pid)
        for s in cands:
            rp = regard_parts(p, s, w.fixtures)
            if rp.stored or rp.judged or rp.told or rp.heritage:
                reg[(pid, s)] = tuple(round(x, 4) for x in rp)
    stance = {pid: [tuple(r) for r in p.stance] for pid, p in persons.items() if p.stance}
    return dict(tick=tick, lens=(lens[0], lens[len(lens)//2], lens[int(len(lens)*.9)], lens[-1], sum(lens)/len(lens)),
                at_cap=sum(1 for x in lens if x >= cap), cap=cap, fade=dict(fade), deeds=deedn, deed_triples=deed_trip,
                reg=reg, stance=stance, refm=dict(refm), persons=sorted(persons), alive=sorted(pid for pid, p in persons.items() if getattr(p, 'alive', True)))

d = SeasonDriver(w); ch = chooser(w, verbs=resolvable_verbs(), watch=watch)
res = {'arm': arm, 'seed': seed, 'seasons': n, 'build_secs': round(t_build), 'pursuits': {pid: dict(p.pursuits) for pid, p in w.persons.items()},
       'snap': [], 'acts': [], 'kinds': [], 'watch': [], 'evict': [], 'secs': []}
t0 = time.time(); s0 = time.time()
res['snap'].append(snapshot()); res['snap_secs0'] = round(time.time() - s0)
nres = 0; nlog = 0
for s in range(n):
    ts = time.time()
    for k in list(W): W[k] = Counter() if isinstance(W[k], Counter) else 0 if isinstance(W[k], int) else 0.0
    EVICT.clear(); EVICT_AGE.clear(); EVICT_DEED.clear()
    d.season(ch, question=None, contest_max_depth=w.fixtures.get('contest_max_depth'))
    acts = []
    for a in d.resolved[nres:]:
        pl = a.payload if isinstance(a.payload, dict) else {}
        acts.append((s, a.actor, a.verb, str(pl.get('subject')), str(pl.get('to')) if pl.get('to') is not None else None))
    nres = len(d.resolved)
    res['acts'].append(acts)
    evs = w.log[nlog:]; nlog = len(w.log)
    res['kinds'].append(dict(Counter(e.kind for e in evs)))
    res['watch'].append({k: (dict(v) if isinstance(v, Counter) else v) for k, v in W.items()})
    res['evict'].append(dict(calls=EVICT['calls'], claims=EVICT['claims'], age=dict(EVICT_AGE), deed=EVICT_DEED['deed']))
    t_season = time.time() - ts
    ts2 = time.time()
    res['snap'].append(snapshot())
    res['secs'].append((round(t_season), round(time.time() - ts2)))
    pickle.dump(res, open(out, 'wb'))
    print(f"season {s} done: season {t_season:.0f}s snap {time.time()-ts2:.0f}s acts {len(acts)} events {len(evs)} lens {res['snap'][-1]['lens']} evicted {EVICT['claims']} reg {len(res['snap'][-1]['reg'])}", flush=True)
res['hash'] = w.content_hash()
res['total_secs'] = round(time.time() - t0)
pickle.dump(res, open(out, 'wb'))
print('done', res['total_secs'], res['hash'])
