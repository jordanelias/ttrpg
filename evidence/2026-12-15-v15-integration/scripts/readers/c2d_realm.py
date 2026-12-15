import sys
from collections import Counter
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.loop.matter import _die
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.harness import probes as P
from engine.season.harness.populated import resolvable_verbs
seed=int(sys.argv[1]); plant=sys.argv[2]=="plant"
w = build_realm(seed)
def holder(seat):
    h=[t.subject for t in w.tenures if t.kind=="hold" and t.live and t.object==seat]
    return h[0] if h else None
king, heir = holder("off_king"), holder("off_heir")
print("king",king,"heir",heir, "persons", len(w.persons), flush=True)
if plant:
    w.step = Step.MATTER
    _die(w, mint_token(w, WriteClass.MATTER), king)
    print("planted death; throne holder now", holder("off_king"), flush=True)
d = SeasonDriver(w); ch = P.chooser(w, verbs=resolvable_verbs())
for s in range(2):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    k = Counter(e.kind for e in w.log)
    a = Counter(x.verb for x in w.acts)
    print(f"after season {s+1}: died {k['person.died']} tenure.closed {k['tenure.closed']} tenure.opened {k['tenure.opened']} succession.claimed {k['succession.claimed']} succession.contested {k['succession.contested']} succession.refused {k['succession.refused']} | succeed acts {a['succeed']} confer {a['confer']}; throne {holder('off_king')} heir-held-by {holder('off_heir')}", flush=True)
print("content_hash", w.content_hash() if hasattr(w,"content_hash") else "")
