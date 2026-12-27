import sys, collections; sys.path.insert(0,'/home/user/ttrpg')
from engine.season.boot import realm as R
from engine.season.boot import army_presets as P
orig=P.install
def spy(w,*a,**k):
    out=orig(w,*a,**k)
    for f,kinds in out.items():
        print(f, dict(collections.Counter(kinds)))
    for f,kinds in out.items():
        rid=__import__('engine.season.queries.world_q',fromlist=['x']).army_of(w,f)
    return out
P.install=spy; R.install=spy
w=R.build_realm(0)
for r in w.records.values():
    if r.kind=='army':
        s=r.subject_matter
        print(s['faction'], 'trained unassigned', sum(n for *_,n in s['trained']), 'units', [(u['name'], sum(n for _,n in u['assigned'])) for u in s['units']])
