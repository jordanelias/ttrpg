import sys, collections, importlib
sys.path.insert(0,"/home/user/ttrpg")
from engine.dice_engine import draw
from engine.season.queries.inputs import PersonalCombatInput
fight = importlib.import_module("modules.combat.fight").fight
for carried in [(0,0),(-1.0,0),(0,-1.0),(-3.0,0)]:
    w=collections.Counter()
    for s in range(200):
        inp = PersonalCombatInput(claimants=("a","b"), ends=(5,5), wound_quantities=(), scores=(3,3), carried=carried)
        o = fight(inp, draw.seeded(draw.H2("r09c", s)))
        r=[e for e in o.trace if e.get("kind")=="fight_result"]
        w[r[0]["winner"] if r else None]+=1
    print(carried, dict(w))
# within-fight chain: the roll's net_sigma by round, A's wounds so far
import statistics
byw=collections.defaultdict(list)
for s in range(300):
    inp = PersonalCombatInput(claimants=("a","b"), ends=(5,5), wound_quantities=(), scores=(3,3))
    o = fight(inp, draw.seeded(draw.H2("r09d", s)))
    wa=0; wb=0
    for e in o.trace:
        if e["kind"]=="wound":
            if e["victim"]=="a": wa=e["wounds"]
            else: wb=e["wounds"]
        if e["kind"]=="roll":
            mine = wa if e["aggressor"]=="a" else wb
            byw[(mine)].append(e["pool"])
print({k:(len(v), round(statistics.mean(v),2)) for k,v in sorted(byw.items())})
