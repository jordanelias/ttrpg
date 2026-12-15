import sys, collections, dataclasses
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import scenarios as S
seasons=int(sys.argv[1]); n=int(sys.argv[2]); addv=sys.argv[3:]
row=S.SCENARIOS['inquiry']
if addv:
    S.SCENARIOS['inquiry']=dataclasses.replace(row, verbs=frozenset(row.verbs)|frozenset(addv))
acts=collections.Counter(); ev=collections.Counter(); ends=collections.Counter()
for s in range(n):
    r=S.run('inquiry', s, seasons); w=r['world']
    ends[r['ending']]+=1
    prem=r['premise']
    for a in w.acts:
        if a.id not in prem: acts[a.verb]+=1
    for e in w.log:
        if e.kind.split('.')[0] in ('case','matter','petition','conclusion','determine','carry','accus','arrest'): ev[e.kind]+=1
print('added',addv,'seasons',seasons,'n',n,'endings',dict(ends))
print('acts',{k:v for k,v in acts.items() if k in ('open_case','determine','petition','carry','reconstruct','research','surveil','examine','tell','utter','interview','arrest','determine','speak','convene')})
print('events',dict(ev))
