import sys
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from e1 import mk, run, F
from engine.season.queries import world_q
for cond in (0,1000):
    w=mk({'grain':1000,'salt':500},sites=('dwelling','dwelling','dwelling'),weight=2)
    for s in w.sites.values(): s.condition=cond
    print('dwelling cond',cond,'capacity(s)=',world_q.capacity(w,'s'),'population=',world_q.population(w,'s'))
# overcrowd: cohort weight 9 vs capacity 3, fed: any consequence in 6 seasons?
w=mk({'grain':100000,'salt':50000},sites=('dwelling','dwelling','dwelling'),weight=9)
o,w=run(w,6)
print('overcrowded (pop 9 > cap 3) fed 6 seasons: body/weight',[(r[3],r[4]) for r in o], 'capacity',world_q.capacity(w,'s'),'pop',world_q.population(w,'s'))
# dwelling wear
print('dwelling cond after 6 seasons',[s.condition for s in w.sites.values()])
# regrow arm
w=mk({'grain':100000,'salt':50000},F.sweep('regrow_seasons',1),sites=('dwelling',)*6,weight=2)
o,w=run(w,8); print('regrow_seasons=1 (non-shipped arm), cap 6: weight trail',[r[4] for r in o])
w=mk({'grain':100000,'salt':50000},sites=('dwelling',)*6,weight=2)
o,w=run(w,8); print('shipped (regrow 0): weight trail',[r[4] for r in o])
# age arm
w=mk({'grain':100000,'salt':50000},F.sweep('age_step',0.02),weight=2)
o,w=run(w,30); print('age_step .02 (non-shipped) alive after 30:',o[-1][3])
w=mk({'grain':100000,'salt':50000},weight=2)
o,w=run(w,40); print('shipped 40 seasons fed: body',o[-1][3],'weight',o[-1][4])
