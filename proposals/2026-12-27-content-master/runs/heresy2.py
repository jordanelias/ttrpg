import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from heresy import *
from engine.season.queries.world_q import court_of
print("=== speech that IS believed (Success band): what lands")
for nm,c in(("HERESY",HERESY),("ORTHODOX",ORTHO)):
    for k in range(40):
        s,r,got,b=speech(c,f"b{k}")
        if any(e=="proposition.believed" for e,_ in r["events"]):
            print(nm,k,r["events"])
            for x in WHO: print("   ",BASE.persons[x].name,[(q.subject,q.predicate,str(q.value)[:50],q.source) for q in got.get(x,[])],"regard",b[x],"->",rg(s,x,YRSA))
            break
print("=== 6 CHANGES: verdict, by judge and by what the matter bears on (case and court fed by hand)")
Orig=SG._Sitting
def run(bears,judge_conv=None,n=30):
    class P:  # replace the empty dict the code passes
        pass
    def mk(*a,**k):
        if 'bears' in k: k['bears']=dict(bears)
        return Orig(*a,**k)
    SG._Sitting=mk
    from collections import Counter
    c=Counter(); last=None
    for k in range(n):
        s=Scene(); [stand(s,x,CHURCH) for x in (YRSA,H_)]
        s.knows(H_,YRSA)
        if judge_conv is not None: s.w.persons[H_].conviction.clear(); s.w.persons[H_].conviction.update(judge_conv)
        if judge_conv is not None: s.w.persons[H_].stance[:]=[] if isinstance(s.w.persons[H_].stance,list) else s.w.persons[H_].stance
        o=s.do(H_,"open_case",YRSA,via="off_confessor",_id=f"o{k}",arrangement="excommunication_deliberation")
        for x in (H_,YRSA): stand(s,x,court_of(s.w,YRSA) or CHURCH)
        r=s.do(H_,"determine",YRSA,via="off_confessor",_id=f"d{k}")
        c[tuple(e for e in r.get("events",[]))[-1] if r.get("events") else r.get("error")]+=1; last=(s,r)
    SG._Sitting=Orig
    return c,last
HER={"solmund_orthodoxy":1.0,"einhir_restoration":-1.0,"doctrine":0.5}
for jn,jc in(("judge as authored",None),("same judge, creed set to Einhir 5 / Solmund 0",{"einhir_restoration":5,"solmund_orthodoxy":0}),):
    for bn,b in(("bears nothing (as shipped)",{}),("bears on the creed",HER)):
        c,last=run(b,jc); print(jn,"|",bn,"|",dict(c))
s,r=last
print("=== 7 RETURNS: what the realm holds after a verdict")
s,r=run({},None,1)[1]
print(r["events"],r["changes"])
got=wit(s,s.last); print("people who hear:",len(got)); 
for p in list(got)[:4]: print("  ",s.w.persons[p].name,[(q.subject,q.predicate,str(q.value)[:80]) for q in got[p]])
