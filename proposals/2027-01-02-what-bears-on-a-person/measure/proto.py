"""The reading proposed, tried on a saved world. concern(p, id) -> (steps, path) from p's own edges and beliefs."""
import sys,pickle,time,statistics as st,json,random
from collections import Counter,defaultdict
from engine.season.queries import person_q as P, world_q as Q
from engine.season.data.rosters import *
T={'self':5,'kin':5,'home':3,'charge':2,'friend':2,'post':4,'mine':4,'lord':2,'sworn':2,'house':1,'aim':3,'owed':3}
def first(p,w_goal,at):
    out={p.id:(5,('self',))}
    def add(x,tie,v):
        if x and isinstance(x,str) and v>out.get(x,(0,))[0]: out[x]=(v,((tie,x),))
    for t in p.tenures:
        if t.since>at or (t.until is not None and t.until<at): continue
        k,o=t.kind,t.object
        if k=='kin': add(o,'kin',5)
        elif k in('tie','knot'): add(o,'friend',2)
        elif k=='hold':
            add(o,'post' if o in SEATS else 'mine',4)
            for x in t.places: add(x,'charge',2)
        elif k=='reside':
            add(o,'home',3)
            for x in t.places: add(x,'home',3)
        elif k=='oblige':
            add(o,'lord',2); add(P.thought_to_hold(p,o) if o in SEATS else None,'lord',2)
        elif k=='commit':
            if o in FACTION_BY_PROP: add(o,'house',1); add(P.thought_to_hold(p,HEAD_SEAT[FACTION_BY_PROP[o]]) if HEAD_SEAT.get(FACTION_BY_PROP[o]) else None,'house',1)
            else:
                add(o,'aim',3)
                for x in w_goal(p,o): add(x,'aim',3)
    for x in P._filed(p.ledger).kin_and_sworn[0]: add(x,'kin',5)
    for x in P._filed(p.ledger).kin_and_sworn[1]: add(x,'sworn',2)
    for r in p.stance:
        if len(r)>=3 and not P._is_mark(r): v=r[1]*r[2]; add(r[0],'liked' if v>0 else 'hated',min(5,abs(v)))
    return out
def concern(p,near,x):
    if x in near: return near[x]
    h=P.believed_holder(p,x)
    if h in near and h!=p.id: return (near[h][0]/2,near[h][1]+(('holds',x),))
    return (0,())
if __name__=='__main__':
    w,rec,start=pickle.load(open(sys.argv[1],'rb')); SEATS=set(w.offices)
    def wg(p,o):
        pr=w.propositions.get(o)
        if pr is None: return ()
        return [x for x in Q.goal_referents(w,p,pr) if x not in w.rungs or w.rungs[x].kind not in('realm','world')]
    N={i:(x.name or i) for i,x in w.persons.items()}
    by={p.id:{c.id:c for c in p.ledger} for p in w.persons.values()}
    named=[p for p in w.persons.values() if not p.is_cohort]
    t=time.time(); near={}
    for p in named: near[p.id]=first(p,wg,w.tick)
    build=(time.time()-t)/len(named)*1e3
    t=time.time(); n=0; dist=Counter(); ties=Counter()
    memo={}
    for p in named:
        seen={}
        for c in p.ledger:
            n+=1; best=(0,())
            for x in (c.subject,c.touched,c.doer,getattr(c.value,'who',None),c.value if isinstance(c.value,str) else None):
                if x is None or x==p.id and x is c.doer: continue
                if x not in seen: seen[x]=concern(p,near[p.id],x)
                if seen[x][0]>best[0]: best=seen[x]
            dist[round(best[0])]+=1; ties[best[1][0] if best[1] and isinstance(best[1][0],str) else best[1][0][0]+(' +1' if len(best[1])>1 else '') if best[1] else 'nobody']+=1
    print('SPEED build %.2f ms a person, %.2f us a claim over %d claims'%(build,1e6*(time.time()-t)/n,n))
    print('whole memories by tie',[(k,f'{100*v/n:.1f}%') for k,v in ties.most_common()])
    print('ids near one person: median',st.median(len(v) for v in near.values()))
    # what was taken up against what was there
    def m(p,about,refs):
        c=by[p].get(about); nn=near[p]; P_=w.persons[p]
        ids=set(refs)|({c.subject,c.touched,getattr(c.value,'who',None)} if c else set()); ids.discard(None)
        if c is not None and c.doer==p: return (0,())
        g=HARM_GRADES.get(c.predicate,0) if c else 0
        b=max((concern(P_,nn,x) for x in ids),key=lambda z:z[0],default=(0,()))
        return b
    tot=less=0; passed=Counter(); ex=[]; firstc=Counter(); harmseen=harmfirst=0; flat=Counter(); flatn=0
    for tick,pid,qs in rec:
        if pid not in near or not qs: continue
        vals=[(m(pid,q[1],q[2]),q) for q in qs if q[0]=='claim_landed']
        for oid,name in qs[0][3]:
            flatn+=1; flat[round(concern(w.persons[pid],near[pid],oid)[0]) if oid!=pid else 5]+=1
        harm=[(v,q) for v,q in vals if (c:=by[pid].get(q[1])) is not None and c.predicate in HARM_GRADES and v[0]>=2 and c.touched is not None and c.touched in near[pid] and near[pid][c.touched][0]>=2]
        if harm:
            harmseen+=1; f=qs[0][1]; harmfirst+=any(q[1]==f for _,q in harm)
            if not any(q[1]==f for _,q in harm): ex.append((tick,N[pid],[( by[pid][q[1]].predicate,N.get(by[pid][q[1]].touched,by[pid][q[1]].touched),v[1][0]) for v,q in harm][:3], qs[0][0],by[pid][f].predicate if f in by[pid] else f, N.get(by[pid][f].subject,by[pid][f].subject) if f in by[pid] else ''))
        if qs[0][0]=='claim_landed':
            tot+=1; a=vals[0][0][0]; firstc[round(a)]+=1; less+=max(v[0][0] for v in vals)>a
    print('decisions opened by news',tot,'where something nearer lay on the mind',less); print('nearness of what was taken up',sorted(firstc.items()))
    print('decisions with a harm to themself or theirs on the mind',harmseen,'taken up first',harmfirst)
    print('occasions offered',flatn,'by nearness of what they are about',sorted(flat.items()))
    random.seed(1); random.shuffle(ex)
    for e in ex[:14]: print('  PASSED',e)
