import sys, itertools, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.queries.inputs import PersonalCombatInput
from engine.dice_engine import draw
from modules.combat.fight import fight
qs=("felled","wounds","max_wounds","health_remaining","health_full")
def winrate(kA,kB,n=60,ends=(4,4)):
    w=0;l=0;u=0
    for i in range(n):
        inp=PersonalCombatInput(claimants=("A","B"),ends=ends,wound_quantities=qs,kits=(kA,kB))
        o=fight(inp, draw.seeded(draw.H2("rr",i)))
        wa,wb=o.wounds["A"],o.wounds["B"]
        a_lost = wa.felled or (o.surrender and o.surrender.by=="A")
        b_lost = wb.felled or (o.surrender and o.surrender.by=="B")
        if a_lost and not b_lost: l+=1
        elif b_lost and not a_lost: w+=1
        else: u+=1
    return w,l,u
print("ARMOUR tiers (arming sword both), row=A wins vs col=B (n=100)")
tiers=["none","light","medium","heavy"]
for a in tiers:
    print(a, [winrate(("arming",None,a),("arming",None,b),100)[0] for b in tiers])
ws=['rapier','arming','longsword','greatsword','sabre','dagger','spear','staff','mace','poleaxe','katana','unarmed','falchion','glaive']
print("WEAPONS (light both) mean winrate vs field n=40 each:")
res={}
for a in ws:
    tot=0;cnt=0
    for b in ws:
        if a==b: continue
        w,l,u=winrate((a,None,"light"),(b,None,"light"),40)
        tot+=w+0.5*u; cnt+=w+l+u
    res[a]=tot/cnt
for k,v in sorted(res.items(), key=lambda x:-x[1]): print(f"{k:12s} {v:.2f}")
