"""G3 P2 (prologue PROXY: N seasons of the ordinary loop, what B39.10 would call a prologue), P5 (era/strands reading), P6 (story readers observe, not drive).
One realm, seed S, N seasons via storybar.drive (the chronicle's own entry). Readers run AFTER; hash/log checked before and after each."""
import sys, time, os
from collections import Counter
t0=time.time()
from engine.season.boot.realm import build_realm
from engine.season.harness import storybar as SB, arc as ARC, chronicle as CH, strife as ST
from engine.season.queries import world_q
seed=int(sys.argv[1]); n=int(sys.argv[2])
b=build_realm(seed)
stance0={pid:sorted(map(tuple,p.stance)) for pid,p in b.persons.items()}
rec0=len(b.records); prop0=len(b.propositions)
ten0=Counter(t.kind for t in (getattr(b,'_tenures',None) or []))
del b
w,d,bounds=SB.drive(seed,n,'off',None)
print('drive done',round(time.time()-t0,1),'s; persons',len(w.persons),'events',len(w.log),'acts',len(d.resolved))
h0=w.content_hash(); L0=len(w.log)
# --- P6: readers
cons=ARC.consequence_acts(w,d.act_of)
cut=frozenset(a for a in {a.id for a in d.act_of.values()} if a not in cons)
res=SB.read(w.log,d.act_of,bounds,cut); rows=res['executed']
chain=CH.deepest_chain(rows)
txt=CH.render(w.log,d.act_of,rows,w.persons,w.acts)
cc3=CH.consequence_chains(w,d.act_of,bounds,3)
cc3null=CH.consequence_chains(w,d.act_of,bounds,3,log=ARC.shuffled_causes(w.log,seed))
cc2=CH.consequence_chains(w,d.act_of,bounds,2)
h1=w.content_hash(); L1=len(w.log)
fl=world_q.flows_in(w,ST.terminal_for(w)); sb=ST.strands_block(w,seed)
h2=w.content_hash(); L2=len(w.log)
print('P6 hash before readers==after chronicle?',h0==h1,'==after strife?',h0==h2,'log len',L0,L1,L2)
print('P6 consequence acts',len(cons),'of',len(d.act_of and set(a.id for a in d.act_of.values())),'deepest chain depth',len(chain))
print('P6 chain ends depth>=3',cc3,'\n   NULL (shuffled causes)',cc3null,'\n   depth>=2',cc2)
print('P6 deepest chain render:\n'+txt[:3000])
# --- P5: era/strands
print('P5 strands',len(fl.strands),'eras',len(fl.eras),'open era',world_q.open_era(fl) is not None, [ (e.id[:10],len(e.moves),len(e.strands),e.concluded) for e in fl.eras])
print('\n'.join(sb[:14]))
# --- P2: what the N-season 'past' left (B39.10's possibility counts, by proxy)
stance_moved=sum(1 for pid,p in w.persons.items() if sorted(map(tuple,p.stance))!=stance0.get(pid))
tc=CH.tenure_changes_by_cause(w)
kinds=Counter(e.kind for e in w.log)
print('P2 persons stance moved',stance_moved,'of',len(w.persons),'; records',rec0,'->',len(w.records),'; propositions',prop0,'->',len(w.propositions))
print('P2 tenure changes by cause',tc)
print('P2 story-bearing kinds', {k:kinds[k] for k in ('person.died','tenure.opened','tenure.closed','succession.claimed','record.created','field.won','duel.yielded','compliance.defied','petition.filed','claim.deposited') if k in kinds})
print('wall',round(time.time()-t0,1),'s PYTHONHASHSEED',os.environ.get('PYTHONHASHSEED'))
