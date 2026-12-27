import sys; sys.path.insert(0, "/home/user/ttrpg")
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.boot.chooser import chooser
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
w = build_realm(0)
def snap(tag):
    kinds = Counter(r.kind for r in w.rungs.values())
    ind = [p for p in w.persons.values() if p.weight == 1]
    coh = [p for p in w.persons.values() if p.weight > 1]
    where = Counter()
    for t in w.tenures:
        if t.live and t.kind == "reside" and t.subject in w.persons:
            where[(w.rungs[t.object].kind if t.object in w.rungs else "?", "cohort" if w.persons[t.subject].weight>1 else "one")] += 1
    print(tag, "rungs", dict(kinds), "| individuals", len(ind), "crowds", len(coh), "crowd weight", sum(p.weight for p in coh), "| reside", dict(where), "| kin edges", sum(t.live and t.kind=="kin" for t in w.tenures), "knot", sum(t.live and t.kind=="knot" for t in w.tenures))
snap("build")
d = SeasonDriver(w)
c = chooser(w, verbs=resolvable_verbs())
start = set(w.persons)
for s in range(int(sys.argv[1])):
    d.season(c, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    snap(f"after season {s+1}")
new = [w.persons[i] for i in set(w.persons) - start]
print("minted in play", len(new), [(p.id, p.weight) for p in new][:8])
