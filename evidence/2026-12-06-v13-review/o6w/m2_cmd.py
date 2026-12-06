# M2: does a commander's record (the season's command skill + seat level) change the field at the shipped settings? Same seeds, A has a strong commander vs none.
import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import MassBattleInput, CommandRecord
from engine.season.data.geography import geography
from engine.dice_engine import draw
from modules.mass_battle.massbattle import resolve_field
geo=geography()
def one(i, cmdA, cmdB, pool_add=0, obey=0.0, stance=(0.0,0.0)):
    inp=MassBattleInput(weights=((1,),(1,)), territory="T1", fort_level=0.0, stances=stance, walls_dr=None, origin=None,
        loyalties=(0.0,0.0), loyalty_gain=0.0, geography=geo, condition_scale=1000, members=(("a0",),("b0",)), units="person", max_bouts=6,
        commanders=(cmdA,cmdB), pool_add=pool_add, obey_task=obey)
    return resolve_field(inp, draw.seeded(draw.H2("o6cmd",i)))
def band(o):
    a=o.attacker.routed or o.attacker.conceded; b=o.defender.routed or o.defender.conceded
    return "Won" if b and not a else "Lost" if a and not b else "Drawn"
strong=CommandRecord(person="a0",score=12,addends=3,levels=2.0,post=None,fed_by=())
weak=CommandRecord(person="b0",score=0,addends=0,levels=-2.0,post=None,fed_by=())
N=int(sys.argv[1])
for label,(ca,cb,st) in {"none/none":(None,None,(0.0,0.0)),"strongA/none":(strong,None,(0.0,0.0)),"strongA/weakB":(strong,weak,(0.0,0.0)),"CONTROL morale A+2 (stance)":(None,None,(2.0,-2.0))}.items():
    c=collections.Counter(); same=0; outs=[]
    for i in range(N):
        o=one(i,ca,cb,stance=st); c[band(o)]+=1; outs.append(o)
    if label=="none/none": base=outs
    else: same=sum(1 for x,y in zip(outs,base) if x==y)
    print(label, dict(c), "identical-to-none/none", same if label!="none/none" else "-"); sys.stdout.flush()
