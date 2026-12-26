import sys,time,cloudpickle as pickle,dataclasses
sys.path.insert(0,'@WORK@/main')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
from engine.season.queries import world_q as q
from engine.season.state.gate import seat_faction
from engine.season.data.rosters import DETAIN_KIND
import engine.season.seam.wrappers.mass_battle as M
import engine.season.loop.sides as S
import engine.season.loop.encounter as E
seed=int(sys.argv[1]); n=int(sys.argv[2]); tag=sys.argv[3]
def crowd_at(w,rung):
    sub=q._subtree(w,rung)
    return [p.id for p in w.persons.values() if p.is_cohort and any(t.kind=='contain' and t.live and t.object in sub for t in p.tenures)]
orig=q.mustered
class WQ:
    def __getattr__(s,n): return getattr(q,n)
    def mustered(s,w,rung,fac):
        m=orig(w,rung,fac)
        return m+([c for c in crowd_at(w,rung) if c not in m] if q.holder_faction_of(w,rung)==fac and w.rungs[rung].kind=='settlement' else [])
M.world_q=WQ()
fi=M.field_input
FL=[]
def men(oob): return sum(u.troops for u in oob.units) if oob is not None else 0
def patched(w,claimants,other,rung,**k):
    inp=fi(w,claimants,other,rung,**k)
    if M.squad_field(w,inp): FL.append((w.tick,rung,'people only',len(claimants),len(other))); return inp
    ws,ms=[],[]
    for wt,mem in zip(inp.weights,inp.members):
        keep=[(x,m) for x,m in zip(wt,mem) if w.persons[m].is_cohort] or [(1e-4,m) for m in mem]
        ws.append(tuple(x for x,_ in keep)); ms.append(tuple(m for _,m in keep))
    inp=dataclasses.replace(inp,weights=tuple(ws),members=tuple(ms))
    o=inp.orders_of_battle
    try: a,b=(men(o[0]),men(o[1])) if o else (0,0)
    except Exception as e: a=b=repr(e)[:40]
    if o and o[1] is not None and isinstance(b,(int,float)) and b<1000*sum(ws[1]):
        o2=(o[0],None); inp=dataclasses.replace(inp,orders_of_battle=None if o2==(None,None) else o2); b=0
    FL.append((w.tick,rung,'soldiers',a or round(1000*sum(ws[0])),b or round(1000*sum(ws[1])),'walls' if inp.fort_level else 'open'))
    return inp
M.field_input=patched
def form(w):
    for rid,rec in w.records.items():
        if rec.kind!='army' or not rec.subject_matter.get('trained'): continue
        sm=dict(rec.subject_matter); us=[dict(u) for u in sm['units'] if u['assigned']]; tr={}
        for c,t,k in sm['trained']: tr.setdefault(t,[]).append((c,k))
        for t,l in tr.items():
            cur=[];tot=0
            for c,k in l+[(None,0)]:
                if c is None or tot+k>2500:
                    if cur: us.append({'name':f'{t}-x{len(us)}','troop_type':t,'role':None,'posture':None,'target':None,'standing_orders':(),'assigned':tuple(cur)})
                    cur,tot=[],0
                if c: cur.append((c,k)); tot+=k
        sm['units']=tuple(us); sm['trained']=(); object.__setattr__(rec,'subject_matter',sm)
def soldiers(w,who,via):
    fac=seat_faction(w,via)
    return any(w.persons[p].is_cohort for p in who) or q.army_commander(w,fac,who)[0] is not None
so=S.sides_of
def sides_of(w,a,target,prize):
    c,s,r=so(w,a,target,prize)
    if a.verb=='march' and c and not soldiers(w,c,a.via): return [],None,r
    return c,s,r
for mod in (S,E,M): mod.sides_of=sides_of
import engine.season.loop.resolve as R
if hasattr(R,'sides_of'): R.sides_of=sides_of
import engine.season.seam.wrappers.sigma as G
if hasattr(G,'sides_of'): G.sides_of=sides_of
fr=q.fields_in_reach
def reach(w,p,named=None):
    out=fr(w,p,named)
    if not out: return out
    org=q.march_origin(w,p.id)
    if org is None: return ()
    for o in q._muster_seats(w,p):
        who=q.seat_people_at(w,o,org) if w.rungs[org].kind=='settlement' else q.standing_at(w,org,seat_faction(w,o))
        if soldiers(w,who,o): return out
    return ()
q.fields_in_reach=reach
w=build_realm(seed); form(w); d=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs())
t0=time.process_time()
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    print(seed,'season',s+1,'cpu',round(time.process_time()-t0),FL,flush=True); FL.clear()
    pickle.dump(w,open(f'{tag}_s{seed}_t{s+1}.pkl','wb'))
