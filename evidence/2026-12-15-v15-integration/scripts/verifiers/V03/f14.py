import sys; sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.harness import governance_spine as G
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.state.carriers import Act

def run(actor, via, seat, conferee, vacate, n=100, verb="confer"):
    c = Counter(); kinds = Counter()
    for seed in range(n):
        w = G.build(seed)
        if vacate:
            for t in w.tenures:
                if t.kind == "hold" and t.live and t.object == seat: t.until = w.tick
        d = SeasonDriver(w)
        w.step = Step.RESOLVE
        act = Act(id=f"x{seed}", actor=actor, verb=verb, via=via, payload={"subject": seat, "to": conferee} if verb=="confer" else {"subject": seat})
        w.acts.append(act)
        out = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
        c[out[0].degree] += 1; kinds[out[0].kind] += 1
    return c, kinds

if __name__ == "__main__":
    for label, args in [
        ("confer duchy_a>province_a HELD", ("lp_duchy_a","lo_duchy_a","lo_province_a","lp_territory_a",False)),
        ("confer duchy_a>province_a VACANT", ("lp_duchy_a","lo_duchy_a","lo_province_a","lp_territory_a",True)),
        ("confer realm>province_a VACANT", ("lp_realm","lo_realm","lo_province_a","lp_territory_a",True)),
    ]:
        c,k = run(*args)
        print(label, dict(c), dict(k), flush=True)
    c,k = run("lp_duchy_a","lo_duchy_a","lo_province_a",None,False,verb="revoke")
    print("revoke duchy>province", dict(c), dict(k))
    c,k = run("lp_realm","lo_realm","lo_duchy_a",None,False,verb="revoke")
    print("revoke realm>duchy", dict(c), dict(k))
