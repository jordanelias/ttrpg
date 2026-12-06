import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.data import fixtures as FX
F = FX.DEFAULT_FIXTURES.sweep(*FX.REALM_SWEEP).sweep('age_at_build', 200)
w = build_realm(0, fixtures=F)
print('swept world fixtures age_at_build =', w.fixtures.get('age_at_build'))
print('Person.born values over individuals:', Counter(p.born for p in w.persons.values() if not p.is_cohort))
# the module-patch route: what a reader would have to do
FX.DEFAULT_FIXTURES = FX.DEFAULT_FIXTURES.sweep('age_at_build', 200)
import engine.season.state.carriers as C
w2 = build_realm(0, fixtures=F)
print('after patching FX.DEFAULT_FIXTURES (module attr):', Counter(p.born for p in w2.persons.values() if not p.is_cohort))
