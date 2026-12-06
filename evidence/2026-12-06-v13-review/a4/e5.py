import sys
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from e1 import mk, run, F
from engine.season.queries import world_q
w=mk({'grain':30,'salt':15})
# add a governor-less witness: a steward person at settlement (weight1) to see who learns
from engine.season.boot.realm import place_person
place_person(w,'steward','steward','s',weight=1)
o,w=run(w,6)
for e in w.log:
    if e.kind in ('claim.deposited',): 
        continue
    print(e.emitted_at, e.kind, [ (c.subject,c.field) for c in e.changes][:3], 'causes',e.causes[:2], 'obs',[(x.subject,x.predicate,x.value) for x in getattr(e,'observed',())][:3])
cl=[(e.emitted_at, getattr(e,'subject',None)) for e in w.log if e.kind=='claim.deposited']
st=w.persons['steward']
print('steward ledger:',[(c.subject,c.predicate,c.value,c.source) for c in st.ledger][:10])
print('hunger band per tick by settlement', )
