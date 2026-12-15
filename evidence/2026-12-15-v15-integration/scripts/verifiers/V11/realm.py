import sys, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.harness import populated
from engine.season.harness.populated import build_realm
w = build_realm(0)
out = populated.run(seasons=2, seed=0, w=w)
print("acts", out["acts"], "log kinds fight.refused/kill.refused:", sum(e.kind=="fight.refused" for e in w.log), sum(e.kind=="kill.refused" for e in w.log))
print("content_hash", w.content_hash())
