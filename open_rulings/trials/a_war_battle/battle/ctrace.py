import sys; sys.path.insert(0,'@WORK@/main'); sys.path.insert(0,'@WORK@/main/systems/mass_battle/sim')
import cannae_probe as C
from modules.mass_battle.resolution import tracing
from modules.mass_battle import massbattle
from engine.dice_engine import draw
seed=int(sys.argv[1])
inp=C.record('plan',4,False)
with tracing(spatial=True) as rec: out=massbattle.resolve_field(inp,draw.seeded(draw.H2('cannae',seed)))
an,bn=([u.name for u in o.units] for o in inp.orders_of_battle)
snaps=[e for e in rec if e['cat']=='positions']
def cen(s):
    ps=C._cells(s); return tuple(round(x,1) for x in C._centroid(ps)) if ps else None
print('ended',out.ended,'ticks',out.ticks,'bouts',out.bouts,'rome',out.attacker.share,out.attacker.routed,'carth',out.defender.share,out.defender.routed)
for k,e in enumerate(snaps):
    row={n:(cen(s),'R' if s['routed'] else '',round(sum(c['troops'] for c in s['cells']))) for n,s in list(zip(an,e['a']['subunits']))+list(zip(bn,e['b']['subunits']))}
    if k%2==0 or k==len(snaps)-1: print(k+1,' '.join(f"{n[:9]}:{v[0]}{v[1]}" for n,v in row.items()))
print([ (p.id,p.share,p.routed) for p in out.attacker.parts],[ (p.id,p.share,p.routed) for p in out.defender.parts])
print('draws',[d for d in out.report.draws if d[4] in('stand','chase','rally')][:40])
