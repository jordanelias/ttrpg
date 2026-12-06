"""C-SUCC run 1: cast, planted death (the real _die owner), vacancy knowledge, who forms/ranks succeed, resignation/deposal FORMS, one season.
usage: cs1.py SEED ARM   (ARM: control | death | release)"""
import sys, json, time, collections
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs, mint_token
from engine.season.boot.chooser import chooser
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
from engine.season.queries import world_q, person_q
from engine.season.queries.person_q import vacant_named, ledger_names
from engine.season.loop import matter as M
from engine.season.state import gate as G
seed=int(sys.argv[1]); arm=sys.argv[2]
w=build_realm(seed,None); d=SeasonDriver(w)
T=['off_heir','off_widow_regent','off_princess','off_duchess_hafenmark','off_duke_varfell']
king=holder(w,'off_king'); cl={s:holder(w,s) for s in T}
sworn=[t.subject for t in G.sworn_to(w,'off_king')]
out={'seed':seed,'arm':arm,'king':king,'claimants':cl,'duke_valorsmark':holder(w,'off_duke_valorsmark'),'n_sworn_to_king':len(sworn),
     'n_persons':len(w.persons),'seated':len({t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices})}
# regard of sworn vassals toward heir vs each rival (loyalty input), at build
def reg(a,b):
    try: return round(person_q.regard(w.persons[a],b,w.fixtures),3)
    except Exception as e: return None
out['sworn_regard']={s: {k:reg(s,v) for k,v in cl.items() if v} for s in sworn[:12]}
nlog0=len(w.log)
if arm=='death':
    w.step=Step.MATTER; w.frozen=False
    M._die(w, mint_token(w,WriteClass.MATTER), king)
    ev=list(w.log[nlog0:])
    out['plant_events']=[(e.kind, getattr(e,'subject',None)) for e in ev]
    w.step=Step.RESOLVE
    d.witness(mint_token(w,WriteClass.INTERIOR),ev)
elif arm=='release':
    w.step=Step.RESOLVE; w.frozen=False
    ev=d.resolve(mint_token(w,WriteClass.ACTS),[Act(id='cs_rel',actor=king,verb='release',payload={'subject':'off_king'})],contest_max_depth=w.fixtures.get('contest_max_depth'))
    w.log.extend(ev); out['plant_events']=[(e.kind, getattr(e,'subject',None)) for e in ev]
    d.witness(mint_token(w,WriteClass.INTERIOR),list(ev))
out['throne_holder_after_plant']=holder(w,'off_king')
def know():
    alive=[p for p in w.persons.values()]
    vac=[p.id for p in alive if vacant_named(p.ledger,'off_king')]
    return {'n_believe_throne_vacant':len(vac),'claimants_believe':{k:(v in vac) for k,v in cl.items() if v},
            'sworn_believe':sum(1 for s in sworn if s in vac),
            'vacancies_view_nonempty':[p.id for p in alive if world_q.vacancies(w,p)][:10],
            'throne_in_any_vacancies_view':[p.id for p in alive if 'off_king' in world_q.vacancies(w,p)]}
out['know_after_plant']=know()
# watch: every deliberation of every person; record succeed/release/revoke/confer/seize candidates on seats
rows=collections.defaultdict(list); top=collections.Counter()
SEATV={'succeed','release','revoke','confer','seize','establish','convene','determine','open_case','petition'}
def watch(p,q,ranked,terms,sampled):
    n=len(ranked)
    for i,c in enumerate(ranked):
        if c.verb in SEATV and isinstance(c.subject,str) and (c.subject in w.offices or c.verb in ('convene','determine','open_case')):
            if c.verb=='petition': continue
            held = any(t.kind=='hold' and t.live and t.object==c.subject and t.subject==p.id for t in w.tenures)
            rows[c.verb].append({'p':p.id,'subj':c.subject,'rank':i,'n':n,'held_by_self':held,
                                 'seat_held':holder(w,c.subject) is not None if c.subject in w.offices else None,'tick':w.tick,
                                 'top':ranked[0].verb})
ch=chooser(w,verbs=resolvable_verbs(),watch=watch)
d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
out['know_end']=know()
out['throne_holder_end']=holder(w,'off_king')
summ={}
for v,rs in rows.items():
    s={'formed':len(rs),'on_vacant_seat':sum(1 for r in rs if r['seat_held'] is False),'on_own_held_seat':sum(1 for r in rs if r['held_by_self'])}
    rr=sorted(r['rank']/max(1,r['n']) for r in rs); s['rank_frac_med']=round(rr[len(rr)//2],3) if rr else None
    summ[v]=s
out['formed']=summ
out['succeed_rows']=[r for r in rows.get('succeed',[]) if r['subj']=='off_king'][:40]
out['release_own_seat_rows']=[r for r in rows.get('release',[]) if r['held_by_self']][:10]
res=collections.Counter(a.verb for a in d.resolved)
out['resolved_seat_verbs']={v:res.get(v,0) for v in sorted(SEATV)}
kinds=collections.Counter(e.kind for e in w.log)
out['kinds']={k:kinds.get(k,0) for k in ['person.died','tenure.closed','tenure.opened','succession.claimed','succession.contested','succession.refused','confer.refused','revocation.resisted','release.refused','date.scheduled','matter.determined']}
out['n_resolved']=len(d.resolved); out['n_log']=len(w.log); out['hash']=w.content_hash(); out['secs']=round(time.time()-t0)
print(json.dumps(out,indent=1,default=str))
