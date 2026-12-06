# G7 OUT + SI: what a field's result writes back to the strategic layer (world diff), and a siege by proxy (roster patched).
import sys, copy, collections
sys.path.insert(0, '/home/user/ttrpg')
from engine.season.boot.realm import build_realm
from engine.season.queries import world_q
from engine.season.tests.test_march import _fold_one, _march_act, _weigh
from engine.season.tests import test_cr_24_winner_casualties as T
from engine.season.data import rosters
import engine.season.seam.wrappers.mass_battle as W
TGT = "set_s_036"; CH = "fac_church_of_solmund"

def snap(w):
    return dict(
        persons={pid: (p.body, p.weight, len(p.stance or []), len(p.ledger or [])) for pid, p in w.persons.items()},
        tenures=collections.Counter((t.kind, t.object) for t in w.tenures if t.live),
        tenure_subj={(t.kind, t.subject, t.object) for t in w.tenures if t.live},
        stores={rid: dict(r.stores) for rid, r in w.rungs.items() if r.stores},
        sites={sid: s.condition for sid, s in w.sites.items()},
        holder=world_q.holder_faction_of(w, TGT), records=len(w.records), events=len(w.events) if hasattr(w, 'events') else None,
        occupies={f: world_q.occupies(w, f, TGT) if hasattr(world_q, 'occupies') else None for f in ("fac_valorsmark", CH)})

def diff(a, b):
    out = []
    pb = [(pid, a["persons"][pid], b["persons"].get(pid)) for pid in a["persons"] if a["persons"][pid] != b["persons"].get(pid)]
    out.append(f"persons changed {len(pb)}: " + "; ".join(f"{pid} {x}->{y}" for pid, x, y in pb[:12]))
    gone = set(a["persons"]) - set(b["persons"]); out.append(f"persons removed {sorted(gone)}")
    tn = b["tenure_subj"] - a["tenure_subj"]; to = a["tenure_subj"] - b["tenure_subj"]
    out.append(f"tenures +{len(tn)} {sorted(tn)[:10]} | -{len(to)} {sorted(to)[:10]}")
    sd = {r: (a['stores'].get(r), b['stores'].get(r)) for r in set(a['stores']) | set(b['stores']) if a['stores'].get(r) != b['stores'].get(r)}
    out.append(f"stores changed {sd}")
    st = {s: (a['sites'][s], b['sites'].get(s)) for s in a['sites'] if a['sites'][s] != b['sites'].get(s)}
    out.append(f"sites changed {st}")
    out.append(f"target holder faction {a['holder']} -> {b['holder']}; occupies {a['occupies']} -> {b['occupies']}; records {a['records']}->{b['records']}")
    return "\n   ".join(out)

def fold(label, wa, wd, prov=False, posture=None, act_id="m1", w=None):
    if w is None:
        w = build_realm(0)
        _weigh(w, T.MARCHERS, wa); _weigh(w, world_q.mustered(w, TGT, CH), wd)
        if not prov: w.fixtures = w.fixtures.sweep("field_provisioning", False)
    a = _march_act(T.ACTOR, TGT, T.SEAT, act_id=act_id)
    if posture: a.payload["posture"] = posture
    s0 = snap(w)
    ev = _fold_one(w, a, contest_max_depth=2)
    s1 = snap(w)
    print(f"== {label}: events {[e.kind for e in ev if not e.kind.startswith(('scar', 'witness'))]}")
    print("   " + diff(s0, s1)); sys.stdout.flush()
    return w

fold("WON (prov off, 6v2)", 6, 2)
fold("LOST (prov off, 2v6)", 2, 6)
# SI by PROXY: the shipped roster is [storm]; patch it to admit besiege (labelled proxy) and besiege three times, then storm
print("shipped march_postures:", rosters.MARCH_POSTURES)
try:
    fold("BESIEGE on shipped roster (expect refusal)", 2, 2, posture="besiege", act_id="b0")
except Exception as e:
    print("   besiege on shipped roster raised:", type(e).__name__, str(e)[:200])
rosters.MARCH_POSTURES = ("storm", "besiege")
w = None
w = build_realm(0); _weigh(w, T.MARCHERS, 2); _weigh(w, world_q.mustered(w, TGT, CH), 2)
w.fixtures = w.fixtures.sweep("field_provisioning", False)
print("fortification_of before", world_q.fortification_of(w, TGT))
for i in range(4):
    fold(f"PROXY besiege #{i+1}", 2, 2, posture="besiege", act_id=f"b{i}", w=w)
    print("   fortification_of now", world_q.fortification_of(w, TGT), "| target settlement stores", w.rungs[TGT].stores)
fold("PROXY storm after siege", 2, 2, act_id="s9", w=w)
