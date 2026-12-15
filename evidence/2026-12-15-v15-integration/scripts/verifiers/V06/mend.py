import os, sys, dataclasses
sys.path.insert(0, "/home/user/ttrpg")
from engine.season.tests.test_b11a_duel_reach import _a_duel, A, B
from engine.season.tests.test_in12_step9 import _world
from engine.season.loop.driver import mint_token
from engine.season.data.matrix import WriteClass
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.harness import probes as P
from engine.season.loop.driver import SeasonDriver

def run(mend, i, seasons=4):
    fx = DEFAULT_FIXTURES.sweep("body_mend", mend)
    import engine.season.tests.test_b11a_duel_reach as T
    # monkeypatch _world to use our fixtures
    orig = T._world
    T._world = lambda: _world(fx)
    try:
        w, ending = T._a_duel(i)
    finally:
        T._world = orig
    d = SeasonDriver(w)
    rows = [(w.persons[p].body, w.persons[p].body_ceiling) for p in (A, B)]
    series = [rows]
    for s in range(seasons):
        d.matter(mint_token(w, WriteClass.MATTER), [])
        series.append([(w.persons[p].body, w.persons[p].body_ceiling) for p in (A, B) if p in w.persons])
    return ending, series

for i in range(6):
    for mend in (False, True):
        e, s = run(mend, i)
        print(i, "mend", mend, [(p,l) for p,l in e], s)

# check the flag really reached the world, and that a persons' body is read by matter pass at all
fx = DEFAULT_FIXTURES.sweep("body_mend", True)
import engine.season.tests.test_b11a_duel_reach as T
orig = T._world
T._world = lambda: _world(fx)
w, e = T._a_duel(1)
T._world = orig
print("flag in world:", w.fixtures.get("body_mend"), "is_cohort:", [w.persons[p].is_cohort for p in (A,B)], "weight", [w.persons[p].weight for p in (A,B)])
