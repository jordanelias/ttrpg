"""Seizure and march news, with a control that WITNESS deposited at all."""
from probe import *
def deposits(sc, evs):
    w = sc.w
    before = {p: {c.id for c in q.ledger} for p, q in w.persons.items()}
    sc.d.witness(mint_token(w, WriteClass.INTERIOR), evs)
    return {p: [c for c in q.ledger if c.id not in before[p]] for p, q in w.persons.items() if any(c.id not in before[p] for c in q.ledger)}
def report(label, got, watched):
    w_names = lambda p: BASE.persons[p].name
    print(label, "| people who heard anything:", len(got), "|", {w_names(p): len(got.get(p, [])) for p in watched})
for k in range(8):
    sc = Scene(); r = sc.do(V, "seize_place", "set_s_002", _id=f"sz{k}")
    ev = [e for e, _ in r.get("events", [])]
    if "rung.seized" in ev:
        report("Duke seizes a town in the King's province:", deposits(sc, list(sc.last)), [V, A]); break
else: print("V seize never succeeded", ev)
for k in range(12):
    sc = Scene(); w = sc.w
    r = sc.do(B, "march", "set_s_032", via="off_duchess_hafenmark", _id=f"mm{k}")
    if k == 0: report("Duchess declares a march on the Duke's town:", deposits(sc, list(sc.last)), [B, V])
    u = w.persons[B].under_way
    if u is None: continue
    w.tick, sc.d.day = u.until
    out = sc.d.encounter(mint_token(w, WriteClass.ACTS), [], w.fixtures.get("contest_max_depth")); w.log.extend(out)
    kinds = [e.kind for e in out]
    if "army.arrived" in kinds:
        report("Her army arrives unopposed:", deposits(sc, out), [B, V])
        r = sc.do(B, "seize_place", "set_s_032", via="off_duchess_hafenmark", _id=f"ss{k}")
        print("  seize:", [e for e, _ in r.get("events", [])])
        report("She seizes the Duke's town:", deposits(sc, list(sc.last)), [B, V]); break
