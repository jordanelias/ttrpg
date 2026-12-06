"""Formation check (no season): with the CI bands planted at/below the start and the theocratic switch on, does the Church head's
first question carry the sovereign's creed and is it mandatory? Does a `declare` candidate form on it? Same for every head."""
import sys; sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.data import fixtures as FX
from engine.season.data.rosters import church_faction
from engine.season.queries import world_q
from engine.season.loop.driver import SeasonDriver
F = FX.DEFAULT_FIXTURES.sweep(*FX.REALM_SWEEP)
for k, v in [('ci_theocratic_occasion_on', True), ('ci_pursuit_gain_on', True), ('ci_assertive', 20), ('ci_reach', 22), ('ci_mass_seizure', 24), ('ci_dominant', 26), ('ci_ascendant', 28)]:
    F = F.sweep(k, v)
w = build_realm(0, fixtures=F)
print('church faction', church_faction())
for f in sorted(world_q.faction_props(w)):
    h = world_q.head(w, f)
    if h is None: continue
    p = w.persons[h]
    occ = world_q.declare_occasion(w, p)
    try:
        qs = world_q.questions_for(w, p)
    except Exception as ex:
        qs = []; print('questions_for ERR', type(ex).__name__, ex)
    q0 = qs[0] if qs else None
    print(f, h, 'declare_occasion', occ, '| n questions', len(qs), '| q0 mandatory', getattr(q0, 'mandatory', None),
          '| q0 bands', getattr(q0, 'bands', None), '| q0 referents', str(getattr(q0, 'referents', getattr(q0, 'classes', '')))[:160])
