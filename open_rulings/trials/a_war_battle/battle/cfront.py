import sys,os; R=os.environ['ROOT']; sys.path.insert(0,R); sys.path.append(R+'/systems/mass_battle/sim')
import cannae_probe as C
from collections import Counter
from modules.mass_battle.resolution import tracing
from modules.mass_battle import massbattle
from engine.dice_engine import draw
s0,s1=int(sys.argv[1]),int(sys.argv[2])
for s in range(s0,s1):
    inp=C.record('plan',4,False)
    with tracing(spatial=True) as rec: out=massbattle.resolve_field(inp,draw.seeded(draw.H2('barcannae',s)))
    an,bn=([u.name for u in o.units] for o in inp.orders_of_battle)
    snaps=[e for e in rec if e['cat']=='positions']; e=snaps[-1]
    # closest distance of each Carthaginian horse unit to Roman foot, and whether from behind
    best={}
    for k,e in enumerate(snaps):
        A=dict(zip(an,e['a']['subunits'])); B=dict(zip(bn,e['b']['subunits']))
        rf=[c for n,x in A.items() if 'horse' not in n.lower() and 'cav' not in n.lower() for c in C._cells(x)]
        if not rf: continue
        for n,x in B.items():
            if any(w in n.lower() for w in('horse','cav','numid','gaul_h','hasdr','mahar')):
                cs=C._cells(x)
                if not cs: continue
                d=min(max(abs(a[0]-b[0]),abs(a[1]-b[1])) for a in cs for b in rf)
                if n not in best or d<best[n][0]: best[n]=(round(d,1),k+1)
    st=[d for d in out.report.draws if d[4]=='stand']
    print(s,'end',out.ended,out.ticks,'rome',out.attacker.share,[(p.id[:12],p.share,'R' if p.routed else '') for p in out.attacker.parts],'carth',out.defender.share,[(p.id[:12],p.share,'R' if p.routed else '') for p in out.defender.parts],'| nearest horse to roman foot',best,flush=True)
if s0==0: print(an,bn, [d for d in out.report.draws][:3])
