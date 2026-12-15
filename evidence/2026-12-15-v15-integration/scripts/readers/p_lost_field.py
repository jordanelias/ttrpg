import sys
sys.path.insert(0, "/home/user/ttrpg")
from _pytest.monkeypatch import MonkeyPatch
from engine.season.tests import test_march as T
from engine.season.boot.realm import build_realm
from engine.season.state.carriers import Receipt
mp = MonkeyPatch()
T._patch_lost(mp)
w = T._contested(build_realm(0))
before = {pid: list(p.stance or []) for pid, p in w.persons.items()}
act = T._march_act("p_npc_033", "set_s_036", "off_spymaster")
events = T._fold_one(w, act, contest_max_depth=2)
print("EVENT KINDS", [(e.kind, e.degree) for e in events])
for e in events:
    rf = [(c.field, c.subject if hasattr(c,'subject') else None) for c in e.changes if isinstance(c, Receipt)]
    if rf: print(e.kind, "receipts", rf[:8])
for pid, p in w.persons.items():
    new = [r for r in (p.stance or []) if r not in before[pid]]
    if new: print("NEW STANCE ROW", pid, new)
print("stance.moved emitted:", any(e.kind == "stance.moved" for e in events))
