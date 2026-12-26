"""Kill named seat-holders at the opening of season 1 and see who takes their seats and lands."""
from common import *
from engine.season.loop.matter import *
import engine.season.loop.matter as M
from engine.season.loop.driver import SeasonDriver, mint_token, resolvable_verbs
from engine.season.state.world import encode
from engine.season.harness import probes as P
import inspect, time
seed=int(sys.argv[1]); seats=sys.argv[2].split(','); N=int(sys.argv[3]); tag=sys.argv[4]
w=SB.build_realm(seed,None)
dead=[Q.seat_holder(w,s) if hasattr(Q,'seat_holder') else next(t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object==s) for s in seats]
names={d:w.persons[d].name for d in dead}
lands={d:[t.object for t in w.tenures if t.kind=='hold' and t.live and t.subject==d] for d in dead}
print(names,lands,flush=True)
KILL=list(dead)
_orig=SeasonDriver.matter
def matter(self, token, actorless=None):
    global KILL
    out=list(_orig(self, token, actorless)); m=len(self.w.log)
    for d in KILL: M._die(self.w, token, d)      # through the one owner of a death outside a fight, at the opening of season 1
    KILL=[]
    return out+[e for e in list(self.w.log)[m:]]
SeasonDriver.matter=matter
dr=SeasonDriver(w); ch=P.chooser(w,verbs=resolvable_verbs())
for n in range(N):
    t=time.process_time(); dr.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    open(f'{R}/{tag}{seed}_{w.tick}.bin','wb').write(encode(w))
    print('season',w.tick,round(time.process_time()-t),'dead gone',[d not in w.persons for d in dead],'vacancy events',Counter(e.kind for e in w.log if e.kind in('person.died','tenure.closed')) ,flush=True)
    for d in dead:
        for o in lands[d]:
            h=[(nm(w,x.subject),x.since) for x in w.tenures if x.kind=='hold' and x.live and x.object==o]
            print('   ',names[d],o,'->',h,'| seat known vacant by',sum(PQ.vacant_named(p.ledger,o) for p in w.persons.values()) if o in w.offices else '')
        kn=[nm(w,p.id) for p in w.persons.values() if any(c.subject==d and c.predicate=='person.died' and c.value is True for c in p.ledger)]
        print('    know of the death of',names[d],len(kn),kn[:12])
    for a,m,r in attempts(w,w.tick):
        if a.verb in('succeed','confer','establish') and subject_of(a) in sum(lands.values(),[]): print('   try',a.verb,nm(w,a.actor),subject_of(a),nm(w,(a.payload or {}).get('to','')),'made' if not r else r,'day',a.day)
