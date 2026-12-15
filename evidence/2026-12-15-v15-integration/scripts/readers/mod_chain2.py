import sys, collections, importlib, statistics
sys.path.insert(0,"/home/user/ttrpg")
from engine.dice_engine import draw
from engine.season.queries.inputs import PersonalCombatInput
fight = importlib.import_module("modules.combat.fight").fight
by=collections.defaultdict(list); dm=collections.defaultdict(list)
for s in range(300):
    inp = PersonalCombatInput(claimants=("a","b"), ends=(5,5), wound_quantities=(), scores=(3,3))
    o = fight(inp, draw.seeded(draw.H2("r09d", s)))
    wnd={"a":0,"b":0}
    for e in o.trace:
        if e["kind"]=="wound": wnd[e["victim"]]=e["wounds"]
        if e["kind"]=="roll":
            by[wnd[e["aggressor"]]].append(e["net_sigma"]); dm[wnd[e["aggressor"]]].append(e["net"])
print("roller's own wounds -> n, mean net_sigma, mean net")
for k in sorted(by): print(k, len(by[k]), round(statistics.mean(by[k]),3), round(statistics.mean(dm[k]),2))
