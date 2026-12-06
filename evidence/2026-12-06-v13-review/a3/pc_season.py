import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.substrate.descriptors import attribute_key
END=attribute_key("Endurance"); STR=attribute_key("Strength")
def fight_once(i, attrs_a, attrs_b, verb="fight"):
    w=P.tiny_world()
    w.persons["p_low"].attributes=dict(attrs_a); w.persons["p_mid"].attributes=dict(attrs_b)
    d=SeasonDriver(w)
    w.step,w.frozen=Step.RESOLVE,False
    depth=w.fixtures.get("contest_max_depth")
    act=Act(id=f"x{i}",actor="p_low",verb=verb,payload={"subject":"p_mid"})
    out=d.resolve(mint_token(w,WriteClass.ACTS),[act],depth)
    out=out+d.encounter(mint_token(w,WriteClass.ACTS),out,depth)
    kinds=sorted(set(e.kind for e in out))
    return w,out,kinds
def summarize(label,n,aa,ab):
    c=collections.Counter(); bodies=collections.Counter(); k=collections.Counter(); degs=collections.Counter()
    for i in range(n):
        w,out,kinds=fight_once(i,aa,ab)
        a_alive="p_low" in w.persons; b_alive="p_mid" in w.persons
        c[("A_dead" if not a_alive else "A_ok")+"/"+("B_dead" if not b_alive else "B_ok")]+=1
        for kd in kinds: k[kd]+=1
        degs[tuple(sorted(set(str(e.degree) for e in out if e.degree)))]+=1
    print(label, dict(c)); print("   kinds",dict(k)); print("   degrees",dict(degs))
N=int(sys.argv[1])
summarize("equal attrs (end4 str4)",N,{END:4,STR:4},{END:4,STR:4})
summarize("A end 6 vs B end 2",N,{END:6,STR:4},{END:2,STR:4})
summarize("A end 2 vs B end 6",N,{END:2,STR:4},{END:6,STR:4})
