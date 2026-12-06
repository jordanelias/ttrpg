import sys
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from e1 import mk, run, F
from engine.season.queries import world_q
h=[]
for k in range(2):
    w=mk({'grain':300,'salt':150},sites=('harbour',),seed=5); o,w=run(w,9); h.append(w.content_hash())
print('same seed twice, 9 seasons:',h[0]==h[1], h[0][:12])
w=mk({'grain':300,'salt':150},sites=('harbour',),seed=6); o,w=run(w,9); print('different seed differs:',w.content_hash()!=h[0])
print('season trail',[r[1] for r in o], 'ticks',[r[0] for r in o], 'year at tick 8 =',8//4)
