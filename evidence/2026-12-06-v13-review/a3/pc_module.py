import sys, collections, time
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import PersonalCombatInput
from engine.dice_engine import draw
from modules.combat.fight import fight
qs=("felled","wounds","max_wounds","health_remaining","health_full")
def run(n=300, **kw):
    c=collections.Counter(); rounds=0; yields=0
    for i in range(n):
        inp=PersonalCombatInput(claimants=("A","B"),wound_quantities=qs,**kw)
        o=fight(inp, draw.seeded(draw.H2("a3",i)))
        wa,wb=o.wounds["A"],o.wounds["B"]
        if wa.felled and not wb.felled: r="A_fell"
        elif wb.felled and not wa.felled: r="B_fell"
        elif wa.felled and wb.felled: r="both"
        elif o.surrender: r="yield_by_"+("A" if o.surrender.by=="A" else "B")
        else:
            r="undecided"
        c[r]+=1; rounds+=o.rounds
    return dict(c), rounds/n
t=time.time()
print("mirror default", run(300, ends=(4,4)))
print("end 4 vs 2   ", run(300, ends=(4,2)))
print("end 2 vs 4   ", run(300, ends=(2,4)))
print("score 3 vs 3 ", run(300, ends=(4,4), scores=(3,3)))
print("score 5 vs 2 ", run(300, ends=(4,4), scores=(5,2)))
print("score 2 vs 5 ", run(300, ends=(4,4), scores=(2,5)))
print("score 0 vs 0 ", run(300, ends=(4,4), scores=(0,0)))
print("kit sword/light vs arming/light",run(300, ends=(4,4), kits=(("longsword",None,"light"),("arming",None,"light"))))
print("armor heavy vs none",run(300, ends=(4,4), kits=(("arming",None,"heavy"),("arming",None,"none"))))
print("time",time.time()-t)
