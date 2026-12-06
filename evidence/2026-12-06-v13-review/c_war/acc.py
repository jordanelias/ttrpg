# ACC: does the motive+knowledge gate open by itself as seasons pass? seed 0, 3 seasons, no hand. Per boundary: each muster-seat holder's
# heard faction creeds, rivals read below indifference, war_targets; declares resolved and on what; war.declared count.
import sys, time, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries import world_q, faction_q
from engine.season.state.gate import seat_faction, _seat_grants, MUSTER_ACT
from engine.season.data.rosters import FACTION_BY_PROP
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0; N=int(sys.argv[2]) if len(sys.argv)>2 else 3
w=build_realm(seed); d=SeasonDriver(w); ch=chooser(w, verbs=resolvable_verbs())
def census(tag):
    rows=[]
    for pid,p in w.persons.items():
        for tn in p.tenures:
            if tn.kind=="hold" and tn.live and tn.object in w.offices and _seat_grants(w,pid,tn.object,MUSTER_ACT):
                own=seat_faction(w,tn.object); h=world_q.propositions_heard(w,p)
                below=[f for f in FACTION_BY_PROP if f!=own and world_q.opinion_of(w,p,f)<0]
                rows.append((pid,tn.object,[x for x in h if x in FACTION_BY_PROP],below,world_q.war_targets(w,p,h)))
    print(tag, "holders", len(rows), "with a heard rival creed", sum(1 for r in rows if [x for x in r[2] if x!=seat_faction(w,r[1])]), "with a rival below indifference", sum(1 for r in rows if r[3]), "with war_targets", sum(1 for r in rows if r[4]), [ (r[0],r[4]) for r in rows if r[4]], flush=True)
    print("   heard rival creeds:", [(r[0], r[2]) for r in rows if r[2]][:15], flush=True)
census("tick0")
for i in range(N):
    t=time.time(); d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    census(f"after season {i+1} ({time.time()-t:.0f}s)")
    print("   declares resolved so far", [(a.actor,a.payload.get("subject")) for a in d.resolved if a.verb=="declare"][-10:], "war.declared", sum(e.kind=="war.declared" for e in w.log), "declare.refused", sum(e.kind=="declare.refused" for e in w.log), "march resolved", sum(a.verb=="march" for a in d.resolved), "field.*", sum(e.kind.startswith("field.") for e in w.log), flush=True)
