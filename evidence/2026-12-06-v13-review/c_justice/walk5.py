"""C-JUSTICE walk part 5: PLANT PAST the evidence link -- a witness `speak`s on the docketed forger CITING his own
firsthand claim of the forgery (hand-built; PROXY for a heard, citing speech), then determine DRAWN 60x: does filed
evidence move the verdict? Arms: cite / no-speak, on the forger (crime world) and on the innocent copyist. Read-only."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W, walk2 as W2
import a_custody as A
from collections import Counter
from engine.season.state.carriers import Act
from engine.season.queries.person_q import held_cites

def world_with_case(accused):
    w, d, _ = W.base(True)
    W2.open_case(w, d, W.DUKE, "off_duke", accused)
    return w, d

if __name__ == "__main__":
    w, d = world_with_case(W.CLERK)
    for pid in (W.COPYIST, W.WATCH, W.DUKE):
        p = w.persons[pid]
        hc = [(c.subject, c.predicate) for c in held_cites(p.ledger, W.CLERK)]
        print(f"  {pid} held_cites on the clerk: {hc}")
    print("=== S1 one citing speech, PINNED Success, by the copyist (witness) on the docketed forger")
    p = w.persons[W.COPYIST]
    cid = [c.id for c in p.ledger if c.predicate == "record.forged" and c.subject == W.CLERK]
    print("  cites:", cid)
    k = W.fold_at(w, d, "Success", Act(id="sp", actor=W.COPYIST, verb="speak", payload={"subject": W.CLERK, "cites": cid}))
    case = w.docket[0]["case"] if w.docket else None
    print("  speak ->", k, "| case stages now:", w.records[case].stages if case else None)
    print("\n=== S2 determine DRAWN x60 after the citing speech vs none (same act ids)")
    for label, accused, speak in (("forger, cited", W.CLERK, True), ("forger, no speech", W.CLERK, False),
                                  ("innocent copyist, no speech", W.COPYIST, False)):
        c = Counter(); rec0 = None
        for i in range(60):
            W2.RECS.clear()
            w, d = world_with_case(accused)
            if speak:
                cid = [c_.id for c_ in w.persons[W.COPYIST].ledger if c_.predicate == "record.forged" and c_.subject == W.CLERK]
                W.fold_at(w, d, "Success", Act(id=f"sp{i}", actor=W.COPYIST, verb="speak", payload={"subject": accused, "cites": cid}))
            A.PIN["on"] = False
            k = W2.fold(w, d, Act(id=f"dt{i}", actor=W.DUKE, verb="determine", via="off_duke", payload={"subject": accused}))
            A.PIN["on"] = True
            c[tuple(x for x in k if x.startswith("matter.") or x == "determine.refused")] += 1
            if rec0 is None and W2.RECS:
                r = W2.RECS[0][2] if isinstance(W2.RECS[0][2], dict) else {}
                rec0 = {kk: r.get(kk) for kk in ("pool", "ob", "leverage", "levels", "net") if kk in r}
        print(f"  {label}: {dict(c)} | first record {rec0}")
