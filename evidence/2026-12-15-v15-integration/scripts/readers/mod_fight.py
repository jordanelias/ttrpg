import sys, collections, importlib
sys.path.insert(0,"/home/user/ttrpg")
from engine.dice_engine import draw
from engine.season.queries.inputs import PersonalCombatInput
fight = importlib.import_module("modules.combat.fight").fight
def run(scores, n=200, ends=(5,5), tag="x"):
    w=collections.Counter(); rounds=[]
    for s in range(n):
        inp = PersonalCombatInput(claimants=("a","b"), ends=ends, wound_quantities=(), scores=scores)
        o = fight(inp, draw.seeded(draw.H2("r09_"+tag, s)))
        res=[e for e in o.trace if e.get("kind")=="fight_result"]
        w[res[0]["winner"] if res else None]+=1
        rounds.append(o.rounds)
    return w, sum(rounds)/n, min(rounds), max(rounds)
if __name__=="__main__":
    for sc in [(3,3),(2,4),(4,2),(1,5),(5,1),(0,0),(8,8),(1,1)]:
        print(sc, run(sc, 200, tag=str(sc)))
    inp = PersonalCombatInput(claimants=("a","b"), ends=(5,5), wound_quantities=(), scores=(3,3))
    o = fight(inp, draw.seeded(draw.H2("r09_trace", 1)))
    kinds=collections.Counter(e.get("kind") for e in o.trace); print(kinds)
    for e in o.trace[:8]: print({k:v for k,v in e.items()})
