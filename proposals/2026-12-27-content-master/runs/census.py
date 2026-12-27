import sys,json,time
from collections import Counter
from engine.season.harness import storybar as SB
from engine.season.state.carriers import subject_of
seed=int(sys.argv[1]); t=time.time()
w,d,b=SB.drive(seed,1,"off")
ref=SB.refusal_sets(w,max(w.tick,0))[0]
seen={}; 
for e in w.log:
    a=d.act_of.get(e.id)
    if a and a.id not in seen: seen[a.id]=a
out=[]
for a in seen.values():
    pl=a.payload if isinstance(a.payload,dict) else {}
    out.append(dict(actor=a.actor,verb=a.verb,subject=str(subject_of(a)),said=[str(x) for x in pl['said'][:3]] if pl.get('said') else None,to=str(pl.get('to')),refused=a.id in ref,named=a.actor.startswith('p_npc')))
props={k:(p.mood,p.subject,p.predicate,str(p.value)) for k,p in w.propositions.items()}
json.dump(dict(acts=out,props=props,events=Counter(e.kind for e in w.log),cases=[r.subject_matter for r in w.records.values() if r.kind=='case']),open(f'proposals/2026-12-27-content-master/runs/census{seed}.json','w'),default=str)
print(seed,len(out),time.time()-t)
