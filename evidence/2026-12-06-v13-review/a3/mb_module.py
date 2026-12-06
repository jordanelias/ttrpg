import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import MassBattleInput
from engine.season.data.geography import geography
from engine.dice_engine import draw
from modules.mass_battle.massbattle import resolve_field
geo=geography()
def one(wa, wb, i, fort=0.0, terr=None, stances=(0.0,0.0), **kw):
    inp=MassBattleInput(weights=(tuple(wa),tuple(wb)), territory=terr, fort_level=fort, stances=stances, walls_dr=None, origin=None,
        loyalties=(0.0,0.0), loyalty_gain=0.0, geography=geo, condition_scale=1000, **kw)
    return resolve_field(inp, draw.seeded(draw.H2("mb",i)))
t=time.time()
o=one([1]*10,[1]*10,0)
print(type(o).__name__, o, time.time()-t)

import sys as _s, ast, os
def rep(label, n, wa, wb, **kw):
    c=collections.Counter(); sa=[];sb=[]; ticks=[]
    for i in range(n):
        o=one(wa,wb,i,**kw)
        a,b=o.attacker,o.defender
        r = "A_win" if (b.routed or b.conceded) and not (a.routed or a.conceded) else "B_win" if (a.routed or a.conceded) and not (b.routed or b.conceded) else "draw/both" 
        c[(r,o.ended)]+=1; sa.append(a.share); sb.append(b.share); ticks.append(o.ticks)
    print(label, dict(c), "meanshare A %.0f B %.0f ticks %.1f"%(sum(sa)/n,sum(sb)/n,sum(ticks)/n)); _s.stdout.flush()
N=int(sys.argv[1])
rep("1v1 open T1",N,[1],[1],terr="T1")
rep("1v1 uphill T4",N,[1],[1],terr="T4")
rep("1v1 forest T6",N,[1],[1],terr="T6")
rep("1v1 walls T2 fort .5",N,[1],[1],terr="T2",fort=0.5)
rep("2v1 walls T2 fort .5 (attacker 2x)",N,[2],[1],terr="T2",fort=0.5)
rep("1v1 walls_dr=0 T2 fort .5",N,[1],[1],terr="T2",fort=0.5,)
