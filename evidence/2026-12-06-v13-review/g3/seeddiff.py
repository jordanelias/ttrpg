"""G3 P1 link 7: what differs between two worlds at build today (no world cards, tensions off)? build_realm(0) vs build_realm(1); and a control build_realm(0) twice."""
import time
from engine.season.boot.realm import build_realm
t0=time.time()
a=build_realm(0); b=build_realm(1)
print('hash equal?',a.content_hash()==b.content_hash())
print('persons',len(a.persons),len(b.persons),'same ids',set(a.persons)==set(b.persons))
att=sum(1 for k in a.persons if k in b.persons and a.persons[k].attributes!=b.persons[k].attributes)
st=sum(1 for k in a.persons if k in b.persons and sorted(map(tuple,a.persons[k].stance))!=sorted(map(tuple,b.persons[k].stance)))
pur=sum(1 for k in a.persons if k in b.persons and a.persons[k].pursuits!=b.persons[k].pursuits)
conv=sum(1 for k in a.persons if k in b.persons and a.persons[k].conviction!=b.persons[k].conviction)
print('persons differing: attributes',att,'stance',st,'pursuits',pur,'conviction',conv)
print('sites differ',sum(1 for k in a.sites if k in b.sites and a.sites[k]!=b.sites[k]),'sets equal',set(a.sites)==set(b.sites))
print('offices equal',set(a.offices)==set(b.offices),'propositions equal',set(a.propositions)==set(b.propositions),'records',len(a.records),len(b.records))
holders=lambda w: sorted((t.object,t.subject if hasattr(t,'subject') else None) for p in w.persons.values() for t in p.tenures if t.kind=='hold' and t.live)
print('held seats equal?',holders(a)==holders(b))
c=build_realm(0); print('control: seed 0 twice hash equal?',a.content_hash()==c.content_hash(),'wall',round(time.time()-t0,1))
