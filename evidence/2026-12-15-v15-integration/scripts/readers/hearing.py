import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import scenarios as S
c=collections.Counter(); ev=collections.Counter(); n=0
for s in range(10):
    r = S.run('hearing', s, 2); n+=1
    c[(r['ending'], r['kind'], r['seasons'])]+=1
    for e in r['world'].log:
        if e.kind.startswith(('matter.','case.','argument.','sentence','determine','speak','oblige')) : ev[e.kind]+=1
    # disposal edges on the accused
    w=r['world']
    live=[(t.kind,t.subject,t.degree) for t in w.tenures if t.live and t.kind in ('oblige','detain','ban') and t.imposed]
    if s<3: print('seed',s,'ending',r['ending'],'live imposed disposals',live)
print('n',n,dict(c)); print(dict(ev))
