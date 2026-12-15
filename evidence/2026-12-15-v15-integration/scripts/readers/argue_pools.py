import sys, collections
sys.path.insert(0,"/home/user/ttrpg")
from engine.season.boot.realm import build_realm
from engine.season.seam.wrappers import pool
w = build_realm(0)
for verb in ("argue","oblige","tell","lie"):
    try:
        c = collections.Counter(pool.faculty(w, p, verb) for p in w.persons.values())
        print(verb, dict(sorted(c.items())))
    except Exception as e:
        print(verb, "ERR", type(e).__name__, str(e)[:120])
print("capability held:", collections.Counter(tuple(sorted(p.capability.items())) for p in w.persons.values()).most_common(4))
