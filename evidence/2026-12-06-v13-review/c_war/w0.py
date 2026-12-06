# W0: shipped realm seed 0 -- who may wage, on whom (war_targets / grievance_creeds), opinions, residence; time one season with a watch on war verbs.
import sys, time, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import score_total
from engine.season.queries import world_q, faction_q
from engine.season.state.gate import seat_faction, may_wage, _seat_grants, MUSTER_ACT
from engine.season.data.rosters import FACTION_BY_PROP
t=time.time(); w=build_realm(0); print("built %.0fs"%(time.time()-t), "hash", w.content_hash(), flush=True)
print("FACTION_BY_PROP", dict(FACTION_BY_PROP))
rows=[]
for pid,p in w.persons.items():
    for tn in p.tenures:
        if tn.kind=="hold" and tn.live and tn.object in w.offices and _seat_grants(w,pid,tn.object,MUSTER_ACT):
            own=seat_faction(w,tn.object); heard=world_q.propositions_heard(w,p)
            print(pid, tn.object, "own", own, "may_wage", may_wage(w,pid,own) if own else None, "war_targets", world_q.war_targets(w,p,heard),
                  "heard_props", len(heard), "origin", world_q.march_origin(w,pid), "home", world_q.place_of(w,pid),
                  "opinion", {f:round(world_q.opinion_of(w,p,f),3) for f in FACTION_BY_PROP if f!=own}, flush=True)
print("members per faction", {f:len(faction_q.members(w,f)) for f in FACTION_BY_PROP})
WAR=("declare","march","seize","raze","surrender","covenant","commit","release","requisition","dispatch","convene","retain","recruit","form_unit","assign_troops","marshal","capture","oblige","forgive")
rec=collections.defaultdict(list)
def watch(p,q,ranked,terms,sampled):
    for i,(c,tm) in enumerate(zip(ranked,terms)):
        if c.verb in WAR: rec[c.verb].append((p.id,c.subject,i,round(score_total(tm),3),round(score_total(terms[0]),3)))
d=SeasonDriver(w); ch=chooser(w, verbs=resolvable_verbs(), watch=watch)
print("resolvable has", [v for v in WAR if v in resolvable_verbs()], "withheld", [v for v in WAR if v not in resolvable_verbs()], flush=True)
t=time.time(); d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth")); print("season %.0fs"%(time.time()-t), flush=True)
for v in WAR:
    rs=rec.get(v,[])
    if not rs: print(v, "FORMS 0"); continue
    print(v, "FORMS", len(rs), "persons", len(set(r[0] for r in rs)), "best", max(r[3] for r in rs), "rank0", sum(r[2]==0 for r in rs), "median top", sorted(r[4] for r in rs)[len(rs)//2])
print("RESOLVED", collections.Counter(a.verb for a in d.resolved if a.verb in WAR))
print("events", {k:v for k,v in collections.Counter(e.kind for e in w.log).items() if k.split('.')[0] in ('field','army','march','war','declare','siege','rung','raze','seize','covenant','place','order','retain','surrender')})
