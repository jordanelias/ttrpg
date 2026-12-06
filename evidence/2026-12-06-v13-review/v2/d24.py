import collections, sys
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
w = build_realm(0, None)
print("records by kind:", collections.Counter(r.kind for r in w.records.values()))
armies = [r for r in w.records.values() if r.kind == "army"]
print("army records at build:", len(armies))
facs = [p for p in w.propositions.values() if getattr(p,'kind',None)]  # just inspect shape
print("n propositions", len(w.propositions))
# which factions have an army Record
import engine.season.seam.wrappers.mass_battle as MB
fac_ids = sorted({MB.seat_faction(w, o.id) for o in w.offices.values() if MB.seat_faction(w, o.id)})
print("factions with seats:", len(fac_ids), "with army_of != None:", sum(1 for f in fac_ids if world_q.army_of(w, f)))
cohorts = [p for p in w.persons.values() if p.is_cohort]
print("cohort persons:", len(cohorts), "sum weight", sum(p.weight for p in cohorts))
