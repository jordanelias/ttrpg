# M1: equal-force field at the SHIPPED season settings (max_bouts = troops.yaml 6, units person) vs A3's (max_bouts 1, side)
import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import MassBattleInput
from engine.season.data.geography import geography
from engine.dice_engine import draw
from engine.substrate import troops as T
from modules.mass_battle.massbattle import resolve_field
geo=geography()
def one(wa, wb, i, bouts, units, terr="T1", fort=0.0):
    inp=MassBattleInput(weights=(tuple(wa),tuple(wb)), territory=terr, fort_level=fort, stances=(0.0,0.0), walls_dr=None, origin=None,
        loyalties=(0.0,0.0), loyalty_gain=0.0, geography=geo, condition_scale=1000, members=(tuple(f"a{k}" for k in range(len(wa))), tuple(f"b{k}" for k in range(len(wb)))),
        units=units, max_bouts=bouts)
    return resolve_field(inp, draw.seeded(draw.H2("o6mb",i)))
def band(o):
    a=o.attacker.routed or o.attacker.conceded; b=o.defender.routed or o.defender.conceded
    return "Won" if b and not a else "Lost" if a and not b else "Drawn"
N=int(sys.argv[1]); cells=sys.argv[2].split(",")
print("MAX_BOUTS shipped =",T.MAX_BOUTS); sys.stdout.flush()
for cell in cells:
    wa,wb,bouts,units=cell.split(":")
    wa=[int(x) for x in wa.split("+")]; wb=[int(x) for x in wb.split("+")]; bouts=int(bouts)
    c=collections.Counter(); ended=collections.Counter(); bt=[]; t=time.time()
    for i in range(N):
        o=one(wa,wb,i,bouts,units)
        c[band(o)]+=1; ended[o.ended]+=1; bt.append(o.bouts)
    print(cell, "bands",dict(c),"ended",dict(ended),"mean bouts %.2f"%(sum(bt)/N),"%.1fs"%(time.time()-t)); sys.stdout.flush()
