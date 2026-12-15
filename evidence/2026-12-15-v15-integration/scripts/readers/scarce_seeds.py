import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import scarce as S
from engine.season.data.fixtures import DEFAULT_FIXTURES as B
X1 = B.sweep("larder_walk","first").sweep("hunger_severity_draw", False)
def scan(builder, fx, named, n=17, seasons=3):
    made=0; died=0; moved=[]; sends=0
    for s in range(n):
        w = builder(s, fx)
        r = S.run(seasons, w=w, name_the_question=named)
        k = r["kinds"]
        m = k.get("transfer.made",0); made += m>0; died += k.get("person.died",0)>0
        moved.append(m)
    return made, died, moved
for name, builder, fx in (("build X1 (test's arm)", S.build, X1), ("build shipped", S.build, B), ("governed shipped(=first arm inside)", S.governed, B)):
    for named in (True, False):
        made, died, moved = scan(builder, fx, named)
        print(f"{name:38s} named={named!s:5s} seeds with transfer.made: {made}/17  seeds where cohort died: {died}/17  per-seed {moved}")
