import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
exec(open('grp.py').read().split('A,B,n=')[0].split("sys.path.append(ROOT+'/systems/mass_battle/sim')")[1])
from modules.mass_battle.resolution import tracing
import cannae_probe as C
M="heavy_infantry*1*2400,spearmen*1*1200,archers*1*1000*VolleyLine,light_cavalry*1*600*Flanker"
seed=int(sys.argv[1])
with tracing(spatial=True) as rec: o=mb.resolve_field(inp(side(M),side(M)),draw.seeded(draw.H2('ord',seed)))
sn=[e for e in rec if e['cat']=='positions']; names=['heavy','spear','arch','horse']
def cen(u):
    ps=C._cells(u); return (sum(p[0] for p in ps)/len(ps),sum(p[1] for p in ps)/len(ps)) if ps else None
for k,e in enumerate(sn[:int(sys.argv[2])]):
    a=[cen(u) for u in e['a']['subunits']]; b=[cen(u) for u in e['b']['subunits']]
    print(k+1,' | '.join(f"{n} A({x[0]:.2f},{x[1]:.2f}){'R' if ua['routed'] else ''} B({y[0]:.2f},{y[1]:.2f}){'R' if ub['routed'] else ''}" for n,x,y,ua,ub in zip(names,a,b,e['a']['subunits'],e['b']['subunits']) if x and y))
print([d for d in o.report.draws if d[4] in('stand','close','shock','chase')][:14], 'end A routed',o.attacker.routed)
