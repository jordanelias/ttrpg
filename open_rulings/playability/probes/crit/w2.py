import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter,defaultdict
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q as Q
w=build_realm(0)
def anc(r,k):
    return next((x for x in Q.ancestry(w,r) if w.rungs[x].kind==k),None)
ten=list(w.tenures)
coh=[p for p in w.persons.values() if p.is_cohort]
res={}
for t in ten:
    if t.live and t.kind in('reside','contain') and t.subject in w.persons: res.setdefault(t.subject,{})[t.kind]=t.object
where=Counter(); terr=Counter()
for p in coh:
    r=res.get(p.id,{}).get('reside'); 
    s=anc(r,'settlement') if r else None; where[s]+=1; terr[anc(r,'territory') if r else None]+=1
sets=[r for r in w.rungs.values() if r.kind=='settlement']; ts=[r for r in w.rungs.values() if r.kind=='territory']
print('cohorts',len(coh),'settlements with 0 crowd',[s.id for s in sets if not where[s.id]],'dist',Counter(where[s.id] for s in sets), 'None', where[None])
print('territories w/ crowds',terr)
comm=[r for r in w.rungs.values() if r.kind=='community']; print('communities',len(comm),'per settlement',Counter(Counter(anc(c.id,'settlement') for c in comm).values()))
sworn=Counter(t.subject for t in ten if t.live and t.kind=='oblige' and t.subject in w.persons)
print('cohorts sworn',[ (c.id,[t.object for t in ten if t.live and t.kind=='oblige' and t.subject==c.id]) for c in coh if sworn[c.id]])
hold=defaultdict(list)
for t in ten:
    if t.live and t.kind=='hold': hold[t.subject].append(t.object)
seatless=[p for p in w.persons.values() if not p.is_cohort and not any(o in w.offices for o in hold[p.id])]
print('named without seat',len(seatless))
for p in seatless:
    r=res.get(p.id,{}).get('reside'); print('  ',p.id,p.name,'born',p.born,'holds',hold[p.id],'terr',anc(r,'territory') if r else None, [t.object for t in ten if t.live and t.subject==p.id and t.kind in('commit','oblige')][:4])
occ=Counter(w.offices[o].rung for o in w.offices)
seatterr=[t.id for t in ts if occ[t.id]]; print('territories w seat',seatterr); print('without',[t.id for t in ts if not occ[t.id]])
print('persons weights',Counter(p.weight for p in coh))
iron=defaultdict(Counter)
for s in w.sites.values(): iron[anc(s.rung,'territory')][s.kind]+=1
for t in ts: print(t.id,{k:v for k,v in iron[t.id].items() if k in('seam','field','harbour','smithy','barracks','garrison')})
bench=[ (t.subject,t.object,w.offices[t.object].scope_rung) for t in ten if t.live and t.kind=='hold' and t.object in w.offices and Q.BENCH_BASIS in t.granted_acts]
print('benches',len(bench)); [print('  ',b) for b in bench]
