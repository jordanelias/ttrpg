import sys; S="/tmp/claude-0/s/442496415335/scratchpad"; sys.path.insert(0,S+"/after"); sys.path.append(S+"/pylib"); sys.setrecursionlimit(100000)
import pickle; from collections import Counter
import engine.season.boot.realm
from engine.season.queries import world_q as Q
for s in (0,1,2):
    ws=[pickle.load(open(f"{S}/out/after_s{s}_t{k}.pkl","rb")) for k in (0,1,2)]
    B=[{p.id:p.body for p in w.persons.values() if not p.is_cohort} for w,_,_ in ws]
    w,res,_=ws[2]; low={i:[b.get(i,"dead") for b in B] for i in B[0] if min(b.get(i,0) for b in B)<900}
    print("world",s,"below 900 at build/1/2:",{w.persons[i].name if i in w.persons else i:v for i,v in low.items()})
    acts=Counter((w.persons[a.actor].name,a.verb) for a in res if a.actor in low and a.actor in w.persons and a.verb in("move","march","fight","accept","challenge","train","tend"))
    print("   wounded who travelled, marched, fought:",dict(acts)); print("   ",{k:v for k,v in Counter(e.kind for e in w.log).items() if any(x in k for x in("captur","body","duel","tended","died","field.l","field.w"))})
    for e in w.log:
        if e.kind in("field.won","field.lost"):
            a=Q.causing_act(w,e); print("    field",e.kind,"at",(a.payload or {}).get("subject"),"season",e.emitted_at,"day",a.day,"people of name shown",[w.persons[o.subject].name for o in e.observed if o.subject in w.persons and not w.persons[o.subject].is_cohort][:10])
