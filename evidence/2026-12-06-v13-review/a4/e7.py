import sys,time
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from collections import Counter
from e1 import mk, run, F
t0=time.time()
for label,fx in (('shipped (drawn weather)',F),('CONTROL draw off',F.sweep('season_factor_draw',()))):
  for weight in (2,3):
    dead=0; shortseasons=0; minstock=[]
    for seed in range(12):
        w=mk({'grain':0,'salt':0},fx,sites=('harbour',),weight=weight,seed=seed)
        o,w=run(w,24)
        dead+= (o[-1][3]=='DEAD')
        shortseasons+=sum(1 for e in w.log if e.kind=='stores.changed' and any(x.predicate.startswith('shortfall') for x in getattr(e,'observed',())))
    print(label,'cohort weight',weight,'(want grain',10*weight,'/ salt',5*weight,'; harbour yields 40/30)','12 seeds x 24 seasons: dead',dead,'/12; shortfall-reports',shortseasons, 'elapsed %.0fs'%(time.time()-t0))
