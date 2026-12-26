import sys,os
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
sys.argv=['x',*sys.argv[1:]]
from collections import Counter,defaultdict
exec(open('grp.py').read().split('A,B,n=')[0].split("from engine.season.queries.inputs")[0])
from engine.season.queries.inputs import MassBattleInput
exec("from engine.season.queries.inputs"+open('grp.py').read().split('A,B,n=')[0].split("from engine.season.queries.inputs")[1])
from modules.mass_battle.resolution import tracing
import cannae_probe as C
A,B,seed=sys.argv[1],sys.argv[2],int(sys.argv[3])
with tracing(spatial=True) as rec: o=mb.resolve_field(inp(side(A),side(B)),draw.seeded(draw.H2('grp',seed)))
sn=[e for e in rec if e['cat']=='positions']
def ext(side):
    xs=[]
    for u in side['subunits']:
        ps=C._cells(u)
        if ps: xs.append((round(min(p[1] for p in ps),1),round(max(p[1] for p in ps),1),round(min(p[0] for p in ps),1),round(max(p[0] for p in ps),1),len(ps),'R' if u['routed'] else ''))
    return xs
for k in (0,1,2,4,8,12,16,20):
    if k<len(sn): print('t',k+1,'\n   A',ext(sn[k]['a']),'\n   B',ext(sn[k]['b']))
print('end',o.ended,o.ticks,'A',o.attacker.share,o.attacker.routed,'B',o.defender.share,o.defender.routed)
c=Counter((d[2],d[4],d[5]) for d in o.report.draws); print(dict(c))
print([e for e in rec if e['cat']=='draw'][:3])
cc=Counter((e.get('side'),e.get('kind'),e.get('arc')) for e in rec if e['cat']=='draw'); print(cc)
