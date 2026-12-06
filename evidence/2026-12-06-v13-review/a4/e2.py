import sys
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from collections import defaultdict, Counter
from e1 import mk, run, F
from engine.season.queries import world_q
# (a) the draw's season factor per season-of-year, 200 seeds x 4 seasons, shipped fixtures
by=defaultdict(list)
for seed in range(200):
    w=mk({'grain':100000},sites=('field',),seed=seed)
    for t in range(8):
        w.tick=t
        by[t%4].append(world_q.season_factor_of(w,'t'))
for s in range(4):
    v=by[s]; print(world_q.SEASONS_OF_YEAR[s],'n',len(v),'mean %.3f'%(sum(v)/len(v)),'dist',dict(sorted(Counter(round(x,2) for x in v).items())))
# (b) end to end: a field's yield event over 8 seasons in one world, grain accounting
w=mk({'grain':1000,'salt':500},sites=('field',),seed=3)
o,w=run(w,8)
y=[ (e.emitted_at, e.spec if hasattr(e,'spec') else None) for e in w.log if e.kind=='yield.taken']
print('yield events',[(t,s) for t,s in y])
print('stores trail',[ (r[0],r[1],r[2].get('grain')) for r in o])
# (c) control: draw off
w=mk({'grain':1000,'salt':500},F.sweep('season_factor_draw',()),sites=('field',),seed=3)
o,w=run(w,8)
print('CONTROL (draw off) stores trail',[ (r[0],r[1],r[2].get('grain')) for r in o])
# (d) site wear: field condition over 8 seasons
w=mk({'grain':1000,'salt':500},sites=('field','harbour'),seed=3)
o,w=run(w,8)
print('site condition after 8 seasons',{k:s.condition for k,s in w.sites.items()})
