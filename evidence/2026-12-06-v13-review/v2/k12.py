import hashlib, random, collections
from engine.season.decision import choose as C
from engine.season.data.fixtures import REALM_FIXTURES as FX, DEFAULT_FIXTURES
from engine.season.state.carriers import Candidate

class P:  # minimal stub person
    id = "p1"
def draw(pid, purpose):
    return random.Random(int(hashlib.sha256(f"{pid}|{purpose}|{draw.seed}".encode()).hexdigest(),16))
tau = FX.get("choice_temperature")
print("tau", tau)
try:
    print("own_temperature", C.own_temperature(P(), FX))
except Exception as e:
    print("own_temperature failed with stub:", type(e).__name__, e)

def run(label, spec, N=4000):
    """spec: list of (verb, subject, score)."""
    cands = [Candidate(v, s) for v, s, _ in spec]
    sc = {id(c): x[2] for c, x in zip(cands, spec)}
    cnt = collections.Counter()
    for seed in range(N):
        draw.seed = seed
        order = C._sample_order(list(cands), lambda c: sc[id(c)], P(), FX, draw)
        cnt[order[0].verb] += 1
    nver = collections.Counter(v for v,_,_ in spec)
    print(label, {v: (nver[v], round(cnt[v]/N,3)) for v in sorted(nver)})
t = lambda v, n, s=0.0: [(v, f"t{i}", s) for i in range(n)]
run("exact tie, 1/3/6 candidates       ", t("a",1)+t("b",3)+t("c",6))
run("exact tie, 1/1/1 candidates       ", t("a",1)+t("b",1)+t("c",1))
run("c 6 cands at 0.00 vs a 1 cand at +0.05", t("a",1,0.05)+t("c",6,0.0))
run("c 6 cands at 0.00 vs a 1 cand at +0.20", t("a",1,0.20)+t("c",6,0.0))
run("c 6 cands at 0.00 vs a 1 cand at +0.50", t("a",1,0.50)+t("c",6,0.0))
# reference: share of the 1-cand verb under pure score (tau->0) -> 1.0
# the real chooser's tie-break when tau = 0
FX0 = FX.sweep(choice_temperature=0.0) if hasattr(FX,'sweep') else None
if FX0 is not None:
    cands=[Candidate(v,s) for v,s,_ in t("b",3)+t("a",1)+t("c",6)]
    sc={id(c):0.0 for c in cands}
    o=C._sample_order(list(C.score_order(cands, sc)), lambda c: 0.0, P(), FX0, draw)
    print("tau=0 exact tie top (sorted by verb,subject):", o[0].verb, o[0].subject)
