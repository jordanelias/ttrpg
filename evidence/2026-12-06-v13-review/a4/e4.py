import sys
sys.path.insert(0,'/home/user/ttrpg'); sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/a4')
from e1 import mk, run, F
from engine.season.queries import world_q
fx=F.sweep('regrow_seasons',1)
w=mk({'grain':100000,'salt':50000},fx,sites=('dwelling',)*6,weight=2)
print('fixture regrow',w.fixtures.get('regrow_seasons'))
o,w=run(w,3)
p=w.persons['pop']; homes=world_q.residence_of(w)
print('home',homes.get('pop'),'body',p.body,'scale',w.fixtures.get('condition_scale'),'quiet',world_q.quiet_since(w,'pop',("body.changed","weight.changed")),'pop',world_q.population(w,homes['pop']) if False else world_q.population(w,homes.get('pop'),homes),'cap',world_q.capacity(w,homes.get('pop')))
fx=F.sweep('age_step',0.5)
w=mk({'grain':100000,'salt':50000},fx,weight=2)
print('age_at_build',w.fixtures.get('age_at_build'),'born',w.persons['pop'].born)
w.tick=10
print('hazard',world_q.body_hazard(w,'pop'))
