import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from heresy import *
from collections import Counter
b,hearer,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
B={'none':{},'her':{"solmund_orthodoxy":-1.0,"einhir_restoration":1.0},'orth':{"solmund_orthodoxy":1.0,"einhir_restoration":-1.0}}[b]
O=SG._Sitting; rooms=[]
def mk(*a,**k): k['bears']=dict(B); return O(*a,**k)
SG._Sitting=mk
if len(sys.argv)>4:
    BB=SG.bearing
    SG.bearing=lambda p,b,**k: BB(p,b,**{**k,'party':False})
P=SG._present
def pr(*a,**k):
    x=P(*a,**k); rooms.append(x); return x
SG._present=pr
c=Counter(); mv=[]
for k in range(n):
    s=Scene(); [stand(s,x,CHURCH) for x in (YRSA,hearer)]; s.knows(YRSA,YRSA); s.knows(YRSA,hearer)
    s.w.persons[hearer].stance=type(s.w.persons[hearer].stance)()
    s.do(YRSA,"utter",YRSA,_id=f"u{k}",**HERESY); pid=[p for p in s.w.propositions if p not in BASE.propositions][0]
    before=dict(s.w.persons[hearer].pursuits); cb=dict(s.w.persons[hearer].conviction); rooms.clear()
    r=s.do(YRSA,"argue",pid,to=hearer,_id=f"a{k}")
    e=[x for x in r.get('events',[]) if x[0].startswith('argument')]; c[e[0][0] if e else str(r)[:200]]+=1
    if e and e[0][0]=='argument.won': mv.append((s.w.persons[hearer].conviction!=cb,{t:round(v-before.get(t,0),3) for t,v in s.w.persons[hearer].pursuits.items() if abs(v-before.get(t,0))>1e-3}))
print(BASE.persons[hearer].name,b,dict(c),"stake",[round(v,2) for v in rooms[-1].stake]); print("   what moved when won:",mv[:1])
