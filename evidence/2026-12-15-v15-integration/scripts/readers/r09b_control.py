import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.harness import aperture
from engine.season.boot.realm import build_realm

def build_default(seed):
    w = build_realm(seed, cast_attributes=False)
    n = 0
    for p in w.persons.values():
        if p.capability:
            n += 1
        p.capability = {}
    sys.stderr.write(f"stripped capability on {n} of {len(w.persons)} persons\n")
    return w

seasons = int(sys.argv[1]); seed = int(sys.argv[2]); arm = sys.argv[3]
b = build_default if arm == "control" else build_realm
m = aperture.measure_world(b, seed, seasons)
print("ARM", arm, "seed", seed, "seasons", seasons)
for l in aperture.pools_lines(m):
    print(l)
