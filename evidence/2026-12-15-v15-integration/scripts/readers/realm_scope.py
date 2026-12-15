import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.harness import populated
from engine.season.queries import world_q
seed=int(sys.argv[1]); seasons=int(sys.argv[2])
w = build_realm(seed); populated.run(seasons, seed, w=w)
tot=ok=0; per=[]
seen=set()
for pid,p in sorted(w.persons.items()):
    if p.is_cohort: continue
    seats=[t.object for t in p.tenures if t.kind=='hold' and t.live and t.object in w.offices and 'determine' in t.granted_acts]
    if not seats: continue
    acc=world_q.accusables_held(w,p)
    n=len(acc); good=0
    for r in acc:
        pl=world_q.place_of(w,r)
        if any(world_q.scope_reaches(w,w.offices[s],pl) for s in seats): good+=1
    tot+=n; ok+=good; per.append((pid,len(seats),n,good))
print('persons holding a determine seat',len(per))
print('(opener, seats, accusables held, of them inside some seat scope):',per)
print('total pairs',tot,'inside scope',ok)
