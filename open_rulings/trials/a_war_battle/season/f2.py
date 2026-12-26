import sys; exec(open('f1.py').read().split("if __name__")[0])
from collections import Counter
def loss(wa,wb,fort,n=14):
    r=[]
    for i in range(n):
        inp=MassBattleInput(weights=(tuple(wa),tuple(wb)),territory='T1',fort_level=fort,stances=(0,0),walls_dr=None,origin=None,geography=g,condition_scale=1000,
            members=(tuple(f'a{j}' for j in range(len(wa))),tuple(f'b{j}' for j in range(len(wb)))),units='person',max_bouts=T.MAX_BOUTS)
        o=mb.resolve_field(inp,seeded(H2('y',f'{i}|{wa}|{wb}|{fort}')))
        d=field_degree(o)
        if d in('Won','Lost'):
            L=o.defender if d=='Won' else o.attacker; W=o.attacker if d=='Won' else o.defender
            for p in L.parts: r.append((round(1-p.share/1000,2),round(p.fight_loss,2),round(p.pursuit_loss,2),round(p.captured,2),p.routed,p.rallied))
    lost=[x[0] for x in r]; 
    print(wa,wb,'walls' if fort else 'open','loser parts',len(r),'mean lost',round(sum(lost)/max(1,len(lost)),3),'in fight',round(sum(x[1] for x in r)/max(1,len(r)),3),'in chase',round(sum(x[2] for x in r)/max(1,len(r)),3),'of lost taken',round(sum(x[3] for x in r)/max(1,len(r)),3),'routed',sum(x[4] for x in r),'rallied',sum(x[5] for x in r),flush=True)
import sys
A=eval(sys.argv[1]); loss(*A)
