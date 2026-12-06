# S5: counterfactual pair. Arm A: shipped realm seed 0. Arm B: same, with a WAR declared by hand (the King, off_king, on fac_hafenmark) before season 0.
# Watch the war-verb candidates for one season; does being at war change what march forms on, how it scores, and whether anyone marches?
import sys, collections, json, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import score_total
from engine.season.queries import world_q, faction_q
from engine.season.state.carriers import Act
from engine.season.tests.test_march import _fold_one
from engine.season.seam.wrappers import sigma
from engine.season.data.rosters import FACTION_BY_PROP
arm=sys.argv[1]
w=build_realm(0)
if arm=="war":
    ev=_fold_one(w, Act(id="o6war", actor="p_npc_020", verb="declare", payload={"subject":"fac_hafenmark"}, via="off_king"))
    for e in ev: w.log.append(e)          # the driver's own S19.5 step, which _fold_one omits
    print("declared:",[e.kind for e in ev if "war" in e.kind or "declare" in e.kind], "at_war", faction_q.at_war(w,"fac_valorsmark","fac_hafenmark"))
    print("war_fields(king)", world_q.war_fields(w,w.persons["p_npc_020"])[:10], "war_fields(marshal)", world_q.war_fields(w,w.persons["p_npc_036"])[:10])
# believed odds for a march the marshal could make (odds_weight's input)
act=Act(id="probe", actor="p_npc_036", verb="march", payload={"subject":"set_s_036"}, via="off_royal_marshal")
print("believed_chance(march, all writing bands) =", sigma.believed_chance(w, w.persons["p_npc_036"], act, ("Won","Lost","Unopposed","Invested","Drawn")))
rec=[]
def watch(p,q,ranked,terms,sampled):
    for i,(c,t) in enumerate(zip(ranked,terms)):
        if c.verb in ("march","declare","seize","raze"):
            rec.append(dict(pid=p.id,verb=c.verb,subj=c.subject,rank=i,of=len(ranked),terms=[round(x,3) for x in t],top=round(score_total(terms[0]),3),topverb=ranked[0].verb,
                            own=world_q.faction_holding(w,p.id), held_by=world_q.holder_faction_of(w,c.subject) if c.subject in w.rungs else None))
d=SeasonDriver(w); ch=chooser(w, verbs=resolvable_verbs(), watch=watch)
t=time.time(); d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth")); print("season done %.0fs"%(time.time()-t))
for v in ("march","declare","seize","raze"):
    rs=[r for r in rec if r["verb"]==v]
    if not rs: print(v,"no candidates"); continue
    enemy=[r for r in rs if r["held_by"] in ("fac_hafenmark",) ]
    print(f"{v}: cands {len(rs)} persons {sorted(set(r['pid'] for r in rs))} best score {max(score_total(r['terms']) for r in rs):.3f} median top {sorted(r['top'] for r in rs)[len(rs)//2]}")
    print("   subjects",collections.Counter(r['subj'] for r in rs).most_common(10))
    print("   on hafenmark-held rungs:",len(enemy), enemy[:2])
    if v=="declare":
        print("   declare subject classes: faction-prop", sum(r['subj'] in FACTION_BY_PROP for r in rs), "of which own faction", sum(r['subj']==r['own'] for r in rs), "| non-faction Proposition", sum(r['subj'] not in FACTION_BY_PROP for r in rs))
print("RESOLVED", collections.Counter(a.verb for a in d.resolved if a.verb in ("march","declare","seize","raze","commit")))
print("events", {k:v for k,v in collections.Counter(e.kind for e in w.log).items() if k.split('.')[0] in ('field','army','march','war','declare','siege','rung','raze','seize')})
json.dump(rec, open(f"/tmp/claude-0/s/820534643000/scratchpad/o6w/s5_{arm}.json","w"))
