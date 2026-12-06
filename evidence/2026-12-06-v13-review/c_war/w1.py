# W1/W2 season-scale: arm "plant" = King given a grievance (-10 on the Church head) + the Church creed heard; arm "war" = same + a hand-built declare.
# One season, shipped chooser, watch on war/answer verbs: what FORMS for whom, rank, terms; what is RESOLVED.
import sys, time, collections, json
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import score_total
from engine.season.queries import world_q, faction_q
from engine.season.state.carriers import Act, Claim
from engine.season.tests.test_march import _fold_one
arm=sys.argv[1]; TF="fac_church_of_solmund"; OWN="fac_valorsmark"; KING="p_npc_020"
w=build_realm(0)
if arm in ("plant","war","warw"):
    head=faction_q.head(w,TF)
    w.persons[KING].stance=list(w.persons[KING].stance or [])+[(head,-10.0,1.0)]
    w.persons[KING].ledger.append(Claim("cw_k1",KING,TF,"creed",TF,0,"told",100,"own",doer="p_npc_004"))
    print("planted: opinion_of", round(world_q.opinion_of(w,w.persons[KING],TF),3), "war_targets", world_q.war_targets(w,w.persons[KING],world_q.propositions_heard(w,w.persons[KING])), flush=True)
WARID=None
if arm in ("war","warw"):
    ev=_fold_one(w, Act(id="cw_decl", actor=KING, verb="declare", payload={"subject":TF}, via="off_king"))
    for e in ev: w.log.append(e)
    if arm=="warw":
        from engine.season.data.matrix import WriteClass
        from engine.season.loop.driver import mint_token
        SeasonDriver(w).witness(mint_token(w, WriteClass.INTERIOR), ev)
        print("witnessed: persons holding a claim on the WAR prop", sum(1 for P in w.persons.values() if any(c.subject=="prop:cw_decl" for c in P.ledger)), flush=True)
    WARID="prop:cw_decl"; print("declared", [e.kind for e in ev], "at_war", faction_q.at_war(w,OWN,TF), flush=True)
V=set(faction_q.members(w,OWN)); C=set(faction_q.members(w,TF))
WATCH=("declare","march","seize","raze","surrender","covenant","commit","release","requisition","dispatch","convene","retain","recruit","form_unit","assign_troops","marshal","oblige","forgive","argue","issue")
rec=[]
def watch(p,q,ranked,terms,sampled):
    for i,(c,tm) in enumerate(zip(ranked,terms)):
        if c.verb in WATCH:
            rec.append(dict(pid=p.id, side="V" if p.id in V else ("C" if p.id in C else "-"), verb=c.verb, subj=c.subject, rank=i, of=len(ranked),
                            terms=[round(x,3) for x in tm], score=round(score_total(tm),3), top=round(score_total(terms[0]),3), topverb=ranked[0].verb, topsubj=ranked[0].subject))
d=SeasonDriver(w); ch=chooser(w, verbs=resolvable_verbs(), watch=watch)
t=time.time(); d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth")); print("season %.0fs"%(time.time()-t), flush=True)
def show(sel, label):
    rs=[r for r in rec if sel(r)]
    if not rs: print(f"  {label}: FORMS 0"); return
    best=max(rs,key=lambda r:r["score"])
    print(f"  {label}: FORMS {len(rs)} persons {sorted(set(r['pid'] for r in rs))[:8]} best {best['score']} terms {best['terms']} rank {best['rank']}/{best['of']} top {best['top']} ({best['topverb']} {best['topsubj']}) rank0 {sum(r['rank']==0 for r in rs)}")
show(lambda r:r["pid"]==KING and r["verb"]=="declare" and r["subj"]==TF, "KING declare on the Church creed")
show(lambda r:r["pid"]==KING and r["verb"]=="declare", "KING declare (any subject)")
show(lambda r:r["verb"]=="declare" and r["subj"] in ("fac_church_of_solmund","fac_hafenmark","fac_valorsmark","fac_varfell","fac_altonia","fac_guilds","fac_restoration_movement","fac_löwenritter"), "anyone declare on a faction creed")
show(lambda r:r["pid"]==KING and r["verb"]=="march" and r["subj"]=="set_s_036", "KING march on set_s_036 (the war's target)")
show(lambda r:r["side"]=="C" and r["verb"]=="declare" and r["subj"]==OWN, "Church declare back on Valorsmark")
show(lambda r:r["side"]=="C" and r["verb"]=="march", "Church march (any)")
if WARID:
    show(lambda r:r["verb"]=="commit" and r["subj"]==WARID, "commit to the WAR (answer the call)")
    show(lambda r:r["verb"]=="covenant" and r["subj"]==WARID, "covenant on the WAR (invite an ally)")
    show(lambda r:r["verb"]=="release" and r["subj"]==WARID, "release the WAR commit (peace)")
    show(lambda r:r["verb"]=="argue" and r["subj"]==WARID, "argue the WAR")
for v in ("requisition","dispatch","convene","retain","recruit","form_unit","assign_troops","marshal","seize","raze","surrender","forgive"):
    show(lambda r,v=v:r["side"] in ("V",) and r["verb"]==v, f"Valorsmark {v}")
print("RESOLVED", dict(collections.Counter(a.verb for a in d.resolved if a.verb in WATCH)))
print("RESOLVED on war/target", [(a.actor,a.verb,a.payload.get("subject")) for a in d.resolved if a.payload.get("subject") in (WARID, TF, OWN, "set_s_036")])
print("events", {k:v for k,v in collections.Counter(e.kind for e in w.log).items() if k.split('.')[0] in ('field','army','march','war','declare','siege','rung','raze','seize','covenant','place','order','retain','surrender','commitment')})
print("at_war end of season", faction_q.at_war(w,OWN,TF), "commits to war", [t.subject for t in w.tenures if t.kind=="commit" and t.live and t.object==WARID] if WARID else None)
print("hash", w.content_hash())
json.dump(rec, open(f"/tmp/claude-0/s/820534643000/scratchpad/c_war/w1_{arm}.json","w"))
