"""G1 probe A -- arrest -> detain -> what the held man can still do -> pardon; interrogate on the held man.
Hand-built world (probes.tiny_world + a King's seat + a watch seat). TEST FIXTURE, not canon. Read-only scratch.
Contested acts are folded at a PINNED Success where marked (the question is the custody gate, not the draw)."""
import sys
sys.path.insert(0, "/home/user/ttrpg")
from engine.dice_engine.dice_engine import DEGREE_LABEL, Degree
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.data.matrix import WriteClass
from engine.season.harness import probes as P
from engine.season.loop import resolve as R
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.seam import Resolution
from engine.season.state.carriers import Act, Claim, Office, Tenure, Record

PIN = {"on": True}
_drawn = SeasonDriver._contest
def _pinned(self, w, token, a, contests, contest_max_depth, host=None):
    if PIN["on"]:
        return self._fold(w, token, a, Resolution(DEGREE_LABEL[Degree.SUCCESS], {}))
    return _drawn(self, w, token, a, contests, contest_max_depth, host)
SeasonDriver._contest = _pinned

DUKE, KING, WATCHMAN, CLERK = "p_high", "p_king", "p_other", "p_mid"

def world():
    w = P.tiny_world(DEFAULT_FIXTURES)
    w.offices["off_watch"] = Office("off_watch", "Watch", "S", ["dispatch"], faction="Valorsmark")
    w.add_tenure(Tenure("t_watch", WATCHMAN, "off_watch", "hold", since=0))
    w.offices["off_king"] = Office("off_king", "King", "R", ["issue", "determine", "dispatch", "confer", "convene"],
                                   faction="Valorsmark")
    w.add_tenure(Tenure("t_king", KING, "off_king", "hold", since=0))
    for holder in (KING, DUKE, WATCHMAN):
        for i, who in enumerate((DUKE, CLERK, KING, WATCHMAN, "p_low")):
            if who != holder:
                w.persons[holder].ledger.append(Claim(f"k_{holder}_{i}", holder, who, "exists:Person", 1, 0,
                                                      "firsthand", 100, "own"))
    d = SeasonDriver(w)
    d.matter(mint_token(w, WriteClass.MATTER), [])
    return w, d

def fold(w, d, *acts):
    out = d.resolve(mint_token(w, WriteClass.ACTS), list(acts), contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    return [e.kind for e in out]

def act(key, verb, actor, via, **pl):
    return Act(id=key, actor=actor, verb=verb, via=via, payload=pl)

def warrant(w, d, names, issuer=KING, seat="off_king", key="w1", holder=WATCHMAN):
    k = fold(w, d, act(key, "issue", issuer, seat, subject=names, to="p_low"))
    rid = f"rec:{key}"
    for t in w.tenures:
        if t.kind == "hold" and t.object == rid and t.live:
            t.until = w.tick
    w.add_tenure(Tenure(f"t_{key}_h", holder, rid, "hold", since=w.tick))
    return k, rid

def detains(w, who):
    return [(t.object, t.since, t.until) for t in w.tenures if t.kind == "detain" and t.subject == who]

# The held man's acts, each folded ALONE in a fresh copy of the world (so one act's write cannot mask another's).
def duke_acts():
    return [
        ("issue via own seat", act("x_issue", "issue", DUKE, "off_duke", subject=CLERK, to=CLERK)),
        ("convene via own seat", act("x_conv", "convene", DUKE, "off_duke", subject="S")),
        ("open_case via own seat", act("x_case", "open_case", DUKE, "off_duke", subject=CLERK)),
        ("dispatch-arrest via own seat (no warrant)", act("x_arr", "arrest", DUKE, "off_duke", subject=CLERK)),
        ("speak", act("x_speak", "speak", DUKE, None, subject=CLERK)),
        ("petition the King", act("x_pet", "petition", DUKE, None, subject=KING, to=KING)),
        ("tell the clerk", act("x_tell", "tell", DUKE, None, subject=KING, to=CLERK)),
        ("move to Hh", act("x_move", "move", DUKE, None, to="Hh")),
        ("covenant with the King", act("x_cov", "covenant", DUKE, None, subject=KING, to=KING)),
        ("create_record", act("x_rec", "create_record", DUKE, None, subject=KING)),
        ("transfer grain to Hh", act("x_tr", "transfer", DUKE, None, subject="Hh", to="Hh", kind="grain", amount=1)),
    ]

import copy
def held_world():
    w, d = world()
    warrant(w, d, DUKE)
    assert fold(w, d, act("a1", "arrest", WATCHMAN, "off_watch", subject=DUKE)) == ["arrest.made"]
    return w, d

def free_world():
    w, d = world()
    warrant(w, d, DUKE)
    return w, d

def run_acts(mk, label):
    res = {}
    for name, a in duke_acts():
        w, d = mk()
        try:
            res[name] = fold(w, d, a)
        except Exception as ex:
            res[name] = [f"RAISE {type(ex).__name__}: {str(ex)[:120]}"]
    return res

if __name__ == "__main__":
    print("=== A1 EXECUTES: King's warrant naming the Duke, handed to the watchman; watchman arrests (PINNED Success)")
    w, d = world()
    k, rid = warrant(w, d, DUKE)
    print("issue ->", k, "| warrant", rid, w.records[rid].kind, w.records[rid].subject_matter)
    ka = fold(w, d, act("a1", "arrest", WATCHMAN, "off_watch", subject=DUKE))
    print("arrest ->", ka, "| detain edges on Duke:", detains(w, DUKE))
    print("Duke's seat hold still live:", [t.live for t in w.tenures if t.kind == "hold" and t.subject == DUKE and t.object == "off_duke"])
    w_held, d_held = w, d
    print("\n=== N controls (one condition broken each)")
    for label, setup, a in [
        ("no warrant held", None, act("n1", "arrest", WATCHMAN, "off_watch", subject=CLERK)),
        ("arrester holds no dispatch seat (clerk, no via)", "w", act("n2", "arrest", CLERK, None, subject=DUKE)),
        ("self-arrest", "w", act("n3", "arrest", WATCHMAN, "off_watch", subject=WATCHMAN)),
    ]:
        w2, d2 = world()
        if setup:
            warrant(w2, d2, DUKE, holder=CLERK if "clerk" in label else WATCHMAN)
        print(f"  {label}: ->", fold(w2, d2, a), "detains:", detains(w2, a.payload.get("subject")))
    w3, d3 = held_world()
    warrant(w3, d3, DUKE, key="w2")
    print("  already detained, second warrant:", fold(w3, d3, act("n4", "arrest", WATCHMAN, "off_watch", subject=DUKE)),
          "detains:", detains(w3, DUKE))

    print("\n=== A2 SCOPE: the held Duke's acts vs the same acts by a free Duke (control). PINNED Success.")
    free = run_acts(free_world, "free")   # control: the warrant exists, no arrest
    held = run_acts(held_world, "held")
    for name in free:
        same = "SAME" if free[name] == held[name] else "DIFF"
        print(f"  {same:4} {name:42} free={free[name]}  held={held[name]}")

    print("\n=== A3 TIME: three empty seasons after the arrest -- does custody end by itself?")
    w4, d4 = held_world()
    for _ in range(3):
        d4.season(P.NOCHOOSE, question=None, contest_max_depth=w4.fixtures.get("contest_max_depth"))
    print("  tick", w4.tick, "detain edges:", detains(w4, DUKE))

    print("\n=== A4 PARDON (E11): the King pardons through the issuing seat; then the Duke's issue again")
    w5, d5 = held_world()
    print("  pardon ->", fold(w5, d5, act("p1", "pardon", KING, "off_king", subject=DUKE)), "detains:", detains(w5, DUKE))
    print("  Duke issue after pardon ->", fold(w5, d5, act("p2", "issue", DUKE, "off_duke", subject=CLERK, to=CLERK)))
    w6, d6 = held_world()
    print("  N: pardon by the Duke's own seat (not the edge's object) ->", fold(w6, d6, act("p3", "pardon", DUKE, "off_duke", subject=DUKE)))
    print("  N: pardon by the watchman (no determine) ->", fold(w6, d6, act("p4", "pardon", WATCHMAN, "off_watch", subject=DUKE)))
    w7, d7 = world()
    print("  N: pardon of a man held in nothing ->", fold(w7, d7, act("p5", "pardon", KING, "off_king", subject=CLERK)))
    print("  release by the King (own) on the Duke's detain ->", fold(w6, d6, act("p6", "release", KING, None, subject=DUKE)))
    print("  release by the Duke himself ->", fold(w6, d6, act("p7", "release", DUKE, None, subject="off_king")),
          "detains:", detains(w6, DUKE))
