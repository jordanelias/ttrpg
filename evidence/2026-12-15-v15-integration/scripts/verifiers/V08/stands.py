import sys
sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.queries import person_q
w = build_realm(0)
cast = [p for p in w.persons.values() if not p.is_cohort]
sf = {p.id: person_q.stands_for(p, "stands") for p in cast}
print("stand-for counts", sorted(Counter(len(v) for v in sf.values()).items()), "distinct sets", len(set(sf.values())))
import yaml
d = yaml.safe_load(open("/home/user/ttrpg/references/npc_registry.yaml"))
ch = d["characters"]
rows = ch if isinstance(ch, list) else list(ch.values())
print("rows", len(rows), "with goals key", sum(1 for r in rows if isinstance(r, dict) and r.get("goals")))
print("goals_key sample", [r.get("goals") for r in rows[:2]])
