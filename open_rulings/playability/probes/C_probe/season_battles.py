import sys, time
sys.path.insert(0, '/home/user/ttrpg')
from modules.mass_battle import massbattle
from engine.season.harness import storybar as S
from engine.season.queries import world_q

calls=[]
orig=massbattle.resolve_field
def timed(inp, rng=None, **kw):
    t=time.perf_counter()
    o=orig(inp, rng, **kw)
    dt=time.perf_counter()-t
    oobs=inp.orders_of_battle or (None,None)
    calls.append((dt, tuple(None if x is None else int(sum(u.troops for u in x.units)) for x in oobs), tuple(sum(s) for s in inp.weights), getattr(o,'bouts',None), getattr(o,'ticks',None), getattr(o,'ended',None)))
    return o
massbattle.resolve_field=timed
import engine.substrate.composition as C
# the composition row resolves by string at driver construction, after this patch
arm=sys.argv[1] if len(sys.argv)>1 else list(S.ARMS)[0]
t0=time.perf_counter()
w=S.build_realm(0)
tb=time.perf_counter()-t0
armies=[r for r in w.records.values() if r.kind=='army']
print('build', round(tb,2),'armies', len(armies))
for r in armies:
    sm=r.subject_matter
    print('  ', sm['faction'], 'units', len(sm['units']), {t:n for t,n in __import__('modules.mass_battle.armyrecord',fromlist=['x']).by_type(sm).items()})
t0=time.perf_counter()
w,d,b=S.drive(0, 2, arm, world=w)
print('arm',arm,'2 seasons', round(time.perf_counter()-t0,1),'s; fields', len(calls), 'battle secs', round(sum(c[0] for c in calls),2))
for c in calls: print(c)
