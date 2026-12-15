import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
seed = int(sys.argv[1]); seasons = int(sys.argv[2])
w = build_realm(seed)
print("persons", len(w.persons), "records", collections.Counter(r.kind for r in w.records.values()))
print("withheld", w.fixtures.get("withheld_verbs"))
for k in ("armies_at_build","field_aftermath","field_provisioning","field_casualty_model","field_winner_casualties"):
    try: print(k, w.fixtures.get(k))
    except Exception as ex: print(k, "NOT REGISTERED:", type(ex).__name__)
d = SeasonDriver(w)
ch = P.chooser(w, verbs=resolvable_verbs())
seen = 0
KEEP = ("war.","field.","march.","army.","siege.","order.","place.","person.died","rung.","record.seized","declare.","requisition","tenure.opened","tenure.closed","residence","travel.moved")
for s in range(seasons):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    c = collections.Counter(e.kind for e in w.log[seen:])
    print(f"--- season {s+1}: events {len(w.log)-seen}")
    for k in sorted(c):
        if k.startswith(KEEP): print("   ", k, c[k])
    for e in w.log[seen:]:
        if e.kind.startswith(("war.","field.","march.","siege.","place.","rung.","order.","army.","declare.","requisition")):
            print("  EV", e.id, e.kind, e.degree, "causes", e.causes[:2], "changes", [(getattr(x,'subject',None), getattr(x,'field',None)) for x in e.changes][:6])
    seen = len(w.log)
print("final records", collections.Counter(r.kind for r in w.records.values()))
print("hash", w.content_hash())
