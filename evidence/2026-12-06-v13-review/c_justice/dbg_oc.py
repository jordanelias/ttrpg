import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W
from engine.season.queries import world_q
from engine.season.decision import assemble, opening_set
for crime in (True, False):
    w, d, _ = W.base(crime)
    p = w.persons[W.DUKE]
    print("=== crime", crime)
    for q in world_q.questions_for(w, p):
        cands = opening_set(p, assemble(p, q, w.fixtures.get("view_k")), q, w.fixtures)
        oc = [(c.subject) for c in cands if c.verb == "open_case"]
        dt = [(c.subject) for c in cands if c.verb == "determine"]
        cl = [x for x in (q.classes or ())]
        about = q.about
        pred = None
        for c in p.ledger:
            if c.id == about:
                pred = (c.subject, c.predicate)
        print(f"  q {q.source:14} about={str(about)[:18]} claim={pred} referents={q.referents[:6]} classes={cl[:6]} open_case on {oc} determine on {dt}")
