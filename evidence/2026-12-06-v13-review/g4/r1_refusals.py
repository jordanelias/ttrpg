"""G4 R1: realm seed S, N seasons; for every attempted act of the economy verbs, record the operands,
the admission result (clause / kinds) and the effect's result; classify each refusal by its cause."""
import sys, time, json, pickle
sys.path.insert(0, '/home/user/ttrpg')
from collections import Counter, defaultdict
t0 = time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.loop import effects_shared as ES
from engine.season.state.gate import NO_CHANGE
from engine.season.harness import probes as P
from engine.season.queries import world_q
seed, n = int(sys.argv[1]), int(sys.argv[2])
ECON = {'tend', 'transfer', 'exchange', 'give', 'requisition', 'build', 'work', 'restore', 'sabotage', 'seize', 'found'}
w = build_realm(seed, None)
print('built', round(time.time() - t0, 1), 's', flush=True)
adm = {}          # act id -> (ok, kinds, verdict observed)
eff = {}          # act id -> 'NO_CHANGE' | 'change'
orig_admits = SeasonDriver._admits
def wrapped_admits(self, w_, a, row):
    r = orig_admits(self, w_, a, row)
    if a.verb in ECON:
        try:
            obs = [(str(o)[:120]) for o in (r[2].observed or ())]
        except Exception:
            obs = []
        extra = ''
        if a.verb == 'tend' and isinstance(a.payload, dict):
            sj = a.payload.get('subject')
            try:
                extra = f"actor@{world_q.place_of(w_, a.actor)} subj@{world_q.place_of(w_, sj) if sj in w_.persons else 'NOT-PERSON'} subj_body={getattr(w_.persons.get(sj),'body',None)} subj_cohort={getattr(w_.persons.get(sj),'is_cohort',None)} season={w_.tick}"
            except Exception as ex:
                extra = 'ERR ' + str(ex)[:60]
        adm[a.id] = (bool(r[0]), tuple(r[1]) if r[1] else (), obs, extra)
    return r
SeasonDriver._admits = wrapped_admits
for v in list(ECON):
    f = ES.EFFECTS.get(v)
    if f is None: continue
    def mk(f, v):
        def g(w_, a, res=None):
            c = f(w_, a, res)
            eff[a.id] = 'NO_CHANGE' if c is NO_CHANGE else 'change'
            return c
        return g
    ES.EFFECTS[v] = mk(f, v)
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())
snap = {}
for i in range(n):
    k0 = len(d.resolved)
    # snapshot of stores before the season, for the 'short' test (admission reads the world the predecessors left; approximate)
    stores0 = {r: dict(w.rungs[r].stores or {}) for r in w.rungs}
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    for a in list(w.acts._acts):
        if a.verb in ECON and a.id not in snap:
            snap[a.id] = (i, stores0)
    print('season', i, 'done', round(time.time() - t0, 1), 's', flush=True)
# classify
kinds_of = defaultdict(list)
for eid, act in d.act_of.items():
    pass
ev_by_id = {e.id: e for e in w.log}
for eid, act in d.act_of.items():
    e = ev_by_id.get(eid)
    if e is not None: kinds_of[act.id].append(e.kind)
place = lambda pid: world_q.place_of(w, pid)
rows = []
cls = defaultdict(Counter)
ALL = list(w.acts._acts) if hasattr(w.acts, '_acts') else list(d.resolved)
print('act store', len(ALL), 'd.resolved', len(d.resolved))
for a in ALL:
    if a.verb not in ECON: continue
    pl = a.payload if isinstance(a.payload, dict) else {}
    ok, rk, obs, extra = adm.get(a.id, (None, (), [], ''))
    ef = eff.get(a.id)
    ks = kinds_of.get(a.id, [])
    refused = any(k.endswith(('.refused', '.unauthorized', '.unavailable')) for k in ks)
    made = any(k in ('transfer.made', 'exchange.made', 'body.tended', 'record.given', 'rung.ceded', 'requisition.taken', 'site.built',
                     'site.worked', 'site.restored', 'site.damaged', 'record.seized', 'rung.seized', 'rung.founded') for k in ks)
    frm, to = pl.get('from'), pl.get('to')
    if a.verb in ('transfer', 'exchange', 'requisition'):
        if ok is False:
            c = 'ADMISSION:' + ','.join(rk)
            st = (snap.get(a.id, (0, {}))[1]).get(frm if a.verb != 'requisition' else pl.get('subject'), None)
            c += f" [from={'rung' if (frm in w.rungs) else 'NOT-RUNG'} kind={pl.get('kind')} stock={None if st is None else st.get(pl.get('kind'),0)} rk={pl.get('return_kind')} to_stock={(snap.get(a.id,(0,{}))[1].get(to) or {}).get(pl.get('return_kind'),0) if to in w.rungs else 'NOT-RUNG'}]"
        elif ef == 'NO_CHANGE':
            c = 'EFFECT-DECLINE:' + ('to-not-rung' if to not in w.rungs else 'from-not-rung' if frm not in w.rungs else 'kind==return' if pl.get('kind') == pl.get('return_kind') else 'amount')
        elif refused:
            c = 'GATE/NOOP:' + ('self(from==to)' if frm == to else f'other via={a.via}')
        elif made:
            c = 'MADE'
        else:
            c = 'OTHER:' + ','.join(ks)
        tok = f"to={'rung:'+w.rungs[to].kind if to in w.rungs else ('site' if to in w.sites else 'record' if to in w.records else 'person' if to in w.persons else 'prop' if to in getattr(w,'propositions',{}) else 'other')}"
        fromk = f"from={'rung:'+w.rungs[frm].kind if frm in w.rungs else str(frm)}"
        cls[a.verb][c] += 1
        cls[a.verb + '#shape'][f"{fromk} {tok} self={frm==to} via={'Y' if a.via else 'N'}"] += 1
    elif a.verb == 'tend':
        subj = pl.get('subject')
        same = (place(subj) == place(a.actor)) if subj in w.persons else None
        if ok is False:
            c = 'ADMISSION:' + ','.join(rk)
        elif refused:
            c = 'POST:' + ','.join(ks)
        elif made:
            c = 'MADE'
        else:
            c = 'OTHER:' + ','.join(ks)
        cls['tend'][c] += 1
        cls['tend#where'][('ADM-OK ' if ok else 'ADM-NO ') + ' '.join(x.split('=')[0] + '=' + ('same' if False else x.split('=')[1][:14]) for x in extra.split()[2:4]) + (' SAMEPLACE' if extra and extra.split()[0][6:]==extra.split()[1][5:] else ' ELSEWHERE')] += 1
        cls['tend#shape'][f"self={subj==a.actor} subj_is_person={subj in w.persons} same_place_at_end={same} actor_cohort={w.persons[a.actor].is_cohort if a.actor in w.persons else '?'}"] += 1
    else:
        if ok is False: c = 'ADMISSION:' + ','.join(rk)
        elif ef == 'NO_CHANGE': c = 'EFFECT-DECLINE'
        elif refused: c = 'POST:' + ','.join(ks)
        elif made: c = 'MADE'
        else: c = 'OTHER:' + ','.join(ks)
        cls[a.verb][c] += 1
    rows.append((a.id, a.actor, a.verb, a.via, {k: pl.get(k) for k in ('subject', 'from', 'to', 'kind', 'amount', 'return_kind', 'return_amount')}, ok, rk, ef, ks, obs[:4], extra))
print('ATTEMPTED per verb', dict(Counter(r[2] for r in rows)))
for v in sorted(cls):
    print(v, dict(cls[v].most_common()))
# tend repetition
rep = Counter((r[1], r[4].get('subject')) for r in rows if r[2] == 'tend')
print('tend distinct (actor,subject) pairs', len(rep), 'max repeats', max(rep.values()) if rep else 0, 'pairs repeated>=2:', sum(1 for v in rep.values() if v >= 2))
json.dump([list(map(str, r)) for r in rows], open(f'/tmp/claude-0/s/820534643000/scratchpad/g4/r1_rows_{seed}_{n}.json', 'w'))
print('hash', w.content_hash()[:16], 'events', len(w.log), 'acts', len(d.resolved), 'wall', round(time.time() - t0, 1))
