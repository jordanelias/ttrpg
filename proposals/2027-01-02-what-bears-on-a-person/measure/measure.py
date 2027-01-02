"""For one saved world: who each notable happening truly touched (world side, by nearest tie), who came to know, who was ever asked about it,
for whom it was the first matter, who acted on it. argv: world.pkl out.json"""
import sys,pickle,json,random
from collections import Counter,defaultdict
from engine.season.state.attribution import causing_act
from engine.season.data.rosters import *
from engine.season.queries import person_q as P, world_q as Q
w,rec,start=pickle.load(open(sys.argv[1],'rb'))
WORDS={'kin':.8,'friend':.6,'post':.9,'holding':.9,'paper':.7,'home':.8,'town':.6,'charge':.6,'lord':.5,'sworn':.5,'house':.3,'aim':.6,'liked':.4,'hated':.4,'member':.2}
named=[p for p in w.persons.values() if not p.is_cohort]
holder={}
for p in w.persons.values():
    for t in p.tenures:
        if t.live and t.kind=='hold': holder[t.object]=p.id
# who held/was tied at the time: use tenures whose span covers the season
def ties(p,when):
    out=defaultdict(float); why={}
    def add(x,tie,v):
        if x and x!=p.id and v>out[x]: out[x]=v; why[x]=tie
    for t in p.tenures:
        if t.since>when or (t.until is not None and t.until<when): continue
        k,o=t.kind,t.object
        if k=='kin': add(o,'kin',.8)
        elif k in('tie','knot'): add(o,'friend',.6)
        elif k=='hold':
            c=w.class_of(o); add(o,{'Office':'post','Record':'paper'}.get(c,'holding'),.9 if c!='Record' else .7)
            off=w.offices.get(o)
            if off is not None and off.rung:
                add(off.rung,'charge',.6)
                for s in sworn_to.get(o,()): add(s,'sworn',.5)
            for x in t.places: add(x,'charge',.6)
        elif k=='reside':
            add(o,'home',.8)
            for i,x in enumerate(t.places): add(x,'home' if i==0 else 'town',.6)
        elif k=='oblige' and o in w.offices: add(o,'lord',.5); add(holder.get(o),'lord',.5)
        elif k=='commit':
            if o.startswith('fac_'): add(o,'house',.3); add(head.get(o),'house',.3)
            else:
                pr=w.propositions.get(o)
                if pr is not None: add(pr.subject,'aim',.6); add(pr.value if isinstance(pr.value,str) else None,'aim',.6)
    for r in p.stance:
        if r[0] in w.persons and len(r)>=3 and abs(r[1]*r[2])>=6: add(r[0],'liked' if r[1]>0 else 'hated',.4)
    return out,why
sworn_to=defaultdict(list)
for p in w.persons.values():
    for t in p.tenures:
        if t.kind=='oblige' and t.live: sworn_to[t.object].append(p.id)
head={}
for prop,f in FACTION_BY_PROP.items():
    s=Q.HEAD_SEAT.get(f) if hasattr(Q,'HEAD_SEAT') else None
    if s: head[prop]=holder.get(s)
deps={}   # event -> {(holder)}: claims deposited, from the log itself, forgetting aside
claim_ev={}; holder_of={}
for e in w.log:
    if e.kind=='claim.deposited':
        for c in e.changes:
            for k in e.causes: claim_ev.setdefault(c.subject,k)
led={p.id:{c.id for c in p.ledger} for p in named}
knows=defaultdict(set)
for p in named:
    for c in p.ledger:
        ev=claim_ev.get(c.id)
        if ev: knows[ev].add(p.id)
asked=defaultdict(set); first=defaultdict(set)
for tick,pid,qs in rec:
    for i,(src,about,refs,occ) in enumerate(qs):
        ev=claim_ev.get(about)
        if ev: asked[ev].add(pid); (first[ev].add(pid) if i==0 else None)
acted=defaultdict(set)
acts=list(w.acts.values()) if hasattr(w.acts,'values') else list(w.acts)
for a in acts:
    if a.prompt: acted[a.prompt].add(a.actor)
GROUPS={'harm':['person.died','body.changed','arrest.made','rung.seized','site.damaged','requisition.taken','tenure.revoked','person.captured','record.forged','record.seized','fight.declared','site.ravaged','person.taken'],
'demand or duty':['order.given','demand.made','petition.filed','case.opened','warrant.issued','motion.moved','compliance.withheld','commitment.ended','petition.ignored','levy.raised','term.lapsed'],
'house':['war.declared','motion.carried','motion.failed','tenure.opened','matter.determined','succession.claimed','march.declared','peace.accepted','covenant.offered'],
'place and world':['hunger.began','dearth.began','card.drawn','riot.made','town.kept_badly','army.passed','weather.turned','hunger.ended','sickness.began','calamity']}
grp={k:g for g,ks in GROUPS.items() for k in ks}
rows=[]; kinds=Counter(e.kind for e in w.log)
memo={}
for e in w.log:
    if e.kind not in grp: continue
    a=causing_act(w,e); pl=a.payload if a is not None and isinstance(a.payload,dict) else {}
    T={c.subject for c in e.changes}|{c.value for c in e.changes if isinstance(getattr(c,'value',None),str)}|{pl.get('subject'),pl.get('to'),pl.get('terms') if isinstance(pl.get('terms'),str) else None}
    T={x for x in T if x and w.class_of(x) and not str(x).startswith('fac_')} | {x for x in T if x and str(x).startswith('fac_')}
    doer=a.actor if a is not None else None
    hit={}
    for p in named:
        if p.id==doer: continue
        if p.id in T: hit[p.id]=(1.0,'self'); continue
        key=(p.id,e.emitted_at)
        if key not in memo: memo[key]=ties(p,e.emitted_at)
        d,why=memo[key]
        best=max(((d[x],why[x],x) for x in T if x in d),default=None)
        # two steps: what belongs to, or is, somebody of theirs
        for x in T:
            h=holder.get(x)
            if h and h in d and (best is None or d[h]*.7>best[0]) : best=(d[h]*.7,why[h]+" 's holding",x)
        if best: hit[p.id]=best[:2]
    rows.append(dict(id=e.id,kind=e.kind,group=grp[e.kind],tick=e.emitted_at,day=e.day,doer=doer,verb=a.verb if a else None,touched=sorted(map(str,T)),
        hit=hit,knew=sorted(knows[e.id]-{doer}),asked=sorted(asked[e.id]-{doer}),first=sorted(first[e.id]-{doer}),acted=sorted(acted[e.id]-{doer})))
json.dump(dict(rows=rows,names={p.id:p.name for p in w.persons.values()},kinds=kinds,n_named=len(named),
   ledger=sorted(len(p.ledger) for p in named),
   qlen=Counter(min(len(q),60) for _,_,q in rec), src=Counter(q[0][0] if q else 'none' for _,_,q in rec)),open(sys.argv[2],'w'),default=str)
S=defaultdict(lambda:[0]*6)
for r in rows:
    for pid,(v,t) in r['hit'].items():
        for key in(t,r['group']+' | close' if v>=.5 else r['group']+' | far'):
            s=S[key]; s[0]+=1; k=pid in r['knew']; s[1]+=k; s[2]+=k and pid in r['asked']; s[3]+=k and pid in r['first']; s[4]+=pid in r['acted']
    for pid in r['knew']:
        if pid not in r['hit']:
            s=S['NO TIE']; s[0]+=1; s[1]+=1; s[2]+=pid in r['asked']; s[3]+=pid in r['first']; s[4]+=pid in r['acted']
print(sys.argv[1],len(rows),'tie: touched knew asked first acted')
for k,v in sorted(S.items(),key=lambda x:-x[1][0]): print(f'{k:32}',v[:5])
print(Counter(r['kind'] for r in rows).most_common())
print('kinds not grouped', [(k,n) for k,n in kinds.most_common(70) if k not in grp])
