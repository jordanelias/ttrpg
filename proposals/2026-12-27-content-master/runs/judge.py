import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from heresy import *
from collections import Counter
from engine.season.queries.world_q import court_of
from engine.season.decision.options import exercisable_seats
arm=sys.argv[1]
JUDGE="p_npc_034" if False else None
O=Orig=SG._Sitting
HER={"solmund_orthodoxy":1.0,"einhir_restoration":-1.0,"doctrine":0.5}
bears=HER if 'bears' in arm else {}
rooms=[]
def mk(*a,**k):
    k['bears']=dict(bears); return O(*a,**k)
SG._Sitting=mk
P=SG._present
def pr(*a,**k):
    x=P(*a,**k); rooms.append(x); return x
SG._present=pr
# judges other than the accuser who hold `determine` for the Church
js=[(p,s.id) for p in BASE.persons for s in [BASE.offices[o] for o in exercisable_seats(BASE,p)] if 'determine' in s.remit_acts and p.startswith('p_npc')] if False else None
ARN="p_npc_034"
import engine.season.data.rosters as RR
off=[(o.id,o.post,[t.subject for t in BASE.tenures if t.object==o.id and t.live and t.kind=='hold']) for o in BASE.offices.values() if 'determine' in o.remit_acts and o.scope_rung is not None or 'ardinal' in str(o.post) or 'onfessor' in str(o.post)]
if arm=='who': 
    for x in off: print(x[0],x[1],[BASE.persons[p].name for p in x[2] if p in BASE.persons]); 
    sys.exit()
seat=sys.argv[2]; judge=next(t.subject for t in BASE.tenures if t.object==seat and t.live and t.kind=='hold')
conv={"solmund_orthodoxy":5,"einhir_restoration":0} if 'dev' in arm else {"einhir_restoration":5,"solmund_orthodoxy":0}
c=Counter()
for k in range(24):
    s=Scene(); s.knows(H_,YRSA); s.knows(judge,YRSA)
    [stand(s,x,CHURCH) for x in (YRSA,H_,judge)]
    p=s.w.persons[judge]; p.conviction={**p.conviction,**conv}; p.stance=type(p.stance)()
    o=s.do(H_,"open_case",YRSA,via="off_confessor",_id=f"o{k}",arrangement="excommunication_deliberation")
    for x in (H_,YRSA,judge): stand(s,x,court_of(s.w,YRSA) or CHURCH)
    rooms.clear()
    r=s.do(judge,"determine",YRSA,via=seat,_id=f"d{k}")
    e=[x for x in r.get("events",[]) if x[0].startswith('matter') or 'refused' in x[0]]; c[(e[-1] if e else (r.get('error') or str(r.get('events')),))]+=1
print(arm,BASE.persons[judge].name,o['ok'],dict(c)); 
print("   room:",[(x.id,x.side,x.decides,[round(v,2) for v in x.stake]) for x in rooms])
if not r['ok']: print(r['observed'])
