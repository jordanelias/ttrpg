# S4: FORMS for the war verbs in the shipped realm (seed, seasons from argv). Watch every deliberation; for each war-verb candidate
# record its six score terms, its rank, the top candidate's verb/score/terms; then the war acts the season resolved and what they emitted.
import sys, collections, json, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.decision.choose import score_total
from engine.season.data.rosters import FACTION_BY_PROP
WAR=("march","declare","raze","seize","retain","capture","recruit","form_unit","surrender","dispatch")
seed=int(sys.argv[1]); n=int(sys.argv[2])
w=build_realm(seed)
rec=[]
def watch(p,q,ranked,terms,sampled):
    if not ranked: return
    top=ranked[0]; ts=score_total(terms[0])
    first=sampled[0] if sampled else None
    for i,(c,t) in enumerate(zip(ranked,terms)):
        if c.verb in WAR:
            rec.append(dict(tick=w.tick,pid=p.id,verb=c.verb,subj=c.subject,rank=i,of=len(ranked),terms=[round(x,3) for x in t],score=round(score_total(t),3),
                            top=(top.verb,top.subject,round(ts,3),[round(x,3) for x in terms[0]]), sampled_first=(first.verb if first else None, first.subject if first else None),
                            sampled_pos=next((j for j,s in enumerate(sampled) if s is c),None)))
d=SeasonDriver(w)
ch=chooser(w, verbs=resolvable_verbs(), watch=watch)
t=time.time()
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    print("season",i,"done %.0fs"%(time.time()-t)); sys.stdout.flush()
by=collections.defaultdict(list)
for r in rec: by[r["verb"]].append(r)
for v,rs in by.items():
    print(f"== {v}: candidates {len(rs)} (deliberations), persons {len(set(r['pid'] for r in rs))}, rank0 {sum(r['rank']==0 for r in rs)}, sampled_pos0 {sum(r['sampled_pos']==0 for r in rs)}")
    sc=sorted(r["score"] for r in rs); tops=sorted(r["top"][2] for r in rs)
    print(f"   score min/med/max {sc[0]}/{sc[len(sc)//2]}/{sc[-1]}  top-score min/med/max {tops[0]}/{tops[len(tops)//2]}/{tops[-1]}  top verbs {collections.Counter(r['top'][0] for r in rs).most_common(5)}")
    for k,name in enumerate(("pursuit","stance","fit","aim","risk","duty")):
        vals=[r["terms"][k] for r in rs]; print(f"   term {name}: min {min(vals)} max {max(vals)} nonzero {sum(1 for x in vals if x!=0)}")
    subj=collections.Counter(r["subj"] for r in rs); print("   subjects",subj.most_common(8), "faction-props among subjects", sum(c for s,c in subj.items() if s in FACTION_BY_PROP))
    for r in rs[:3]: print("   e.g.",json.dumps(r)[:400])
acts=[a for a in d.resolved if a.verb in WAR]
print("RESOLVED war acts", collections.Counter(a.verb for a in acts))
ids={a.id:a for a in acts}
for e in w.log:
    if any(c in ids for c in (e.causes or ())) and (e.kind.split(".")[0] in ("declare","march","war","field","army","raze","seize","rung","siege","retain","record")):
        a=next(ids[c] for c in e.causes if c in ids)
        print("  ",a.verb,a.actor,a.via,(a.payload or {}).get("subject") if isinstance(a.payload,dict) else a.payload,"->",e.kind, "subj_is_faction_prop", (a.payload or {}).get("subject") in FACTION_BY_PROP if isinstance(a.payload,dict) else None)
