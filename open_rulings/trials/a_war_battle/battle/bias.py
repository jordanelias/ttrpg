import sys,os,json
ROOT=os.environ['ROOT']; sys.path.insert(0,ROOT); sys.path.append(ROOT+'/systems/mass_battle/sim')
exec(open('grp.py').read().split('A,B,n=')[0].split("sys.path.append(ROOT+'/systems/mass_battle/sim')")[1])
from modules.mass_battle.resolution import tracing
from collections import Counter
M="heavy_infantry*1*2400,spearmen*1*1200,archers*1*1000*VolleyLine,light_cavalry*1*600*Flanker"; names=['heavy','spear','arch','horse']
c=Counter(); 
for s in range(int(sys.argv[1]),int(sys.argv[1])+int(sys.argv[2])):
    with tracing(spatial=True) as rec: o=mb.resolve_field(inp(side(M),side(M)),draw.seeded(draw.H2('ord',s)))
    sn=[e for e in rec if e['cat']=='positions']; bt={}
    for k,e in enumerate(sn):
        for sd in 'ab':
            for n,u in zip(names,e[sd]['subunits']):
                if u['routed'] and (sd,n) not in bt: bt[(sd,n)]=k+1
    w='a' if o.defender.routed and not o.attacker.routed else 'b' if o.attacker.routed and not o.defender.routed else '-'
    c[f'win {w}']+=1
    for n in names:
        x,y=bt.get(('a',n),999),bt.get(('b',n),999)
        c[f'first broken {n}: '+('a' if x<y else 'b' if y<x else 'same')]+=1
    hs='a' if bt.get(('a','horse'),999)<bt.get(('b','horse'),999) else 'b' if bt.get(('b','horse'),999)<bt.get(('a','horse'),999) else 'same'
    c[f'horse lost {hs} -> win {w}']+=1
    for d in o.report.draws: c[f'draw {d[4]} {d[2]} {d[5]}']+=1
print('J',json.dumps(c))
