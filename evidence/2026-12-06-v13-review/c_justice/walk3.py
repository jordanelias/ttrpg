"""C-JUSTICE walk part 3: (a) the 5th arm of the guilt test; (b) sentence -> pardon / release; (c) arrest + interrogation
on a case-opened accused; (d) memory of the outcome (accused, accuser, community); (e) the record. Read-only scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W, walk2 as W2
import a_custody as A
from collections import Counter
from engine.season.state.carriers import Act

def trial(crime=True, band="Success", accused=W.CLERK):
    w, d, _ = W.base(crime)
    W2.open_case(w, d, W.DUKE, "off_duke", accused)
    k = W.fold_at(w, d, band, Act(id="dt", actor=W.DUKE, verb="determine", via="off_duke", payload={"subject": accused})) if band else []
    return w, d, k

if __name__ == "__main__":
    print("=== (a) I-innocent arm: no crime; accused = copyist; judge = Duke; 60 drawn, same act ids as walk2")
    c = Counter()
    for i in range(60):
        w, d, _ = W.base(False)
        W2.open_case(w, d, W.DUKE, "off_duke", W.COPYIST, key=f"oc{i}")
        A.PIN["on"] = False
        k = W2.fold(w, d, Act(id=f"dt{i}", actor=W.DUKE, verb="determine", via="off_duke", payload={"subject": W.COPYIST}))
        A.PIN["on"] = True
        c[tuple(x for x in k if x.startswith("matter."))] += 1
    print("  ", dict(c))

    print("\n=== (b) SENTENCE -> PARDON / RELEASE (verdict PINNED Success on the forger)")
    w, d, k = trial()
    print("  verdict:", k, "| clerk edges:", W.edges(w, W.CLERK))
    t = next(t for t in w.tenures if t.subject == W.CLERK and t.kind == "oblige" and t.live)
    print("  the sentence edge: kind", t.kind, "object", t.object, "imposed", t.imposed, "term", getattr(t, "term", None))
    for label, a in (("Duke pardons the convict (his own bench seat)", Act(id="pd1", actor=W.DUKE, verb="pardon", via="off_duke", payload={"subject": W.CLERK})),
                     ("King pardons the convict", Act(id="pd2", actor=W.KING, verb="pardon", via="off_king", payload={"subject": W.CLERK})),
                     ("convict releases his own sentence", Act(id="rl1", actor=W.CLERK, verb="release", via=None, payload={"subject": "off_duke"}))):
        w2, d2, _ = trial()
        kk = W2.fold(w2, d2, a)
        print(f"  {label}: {kk} | clerk edges after {W.edges(w2, W.CLERK)}")

    print("\n=== (c) ARREST + INTERROGATION of a man a CASE (open_case) names: King's warrant, watch arrests (PINNED), Duke interrogates")
    w, d, _ = W.base(True)
    W2.open_case(w, d, W.DUKE, "off_duke", W.CLERK)
    A.PIN["on"] = True
    kw, rid = A.warrant(w, d, W.CLERK)
    print("  warrant:", kw, "| arrest:", W2.fold(w, d, Act(id="ar", actor=W.WATCH, verb="arrest", via="off_watch", payload={"subject": W.CLERK})),
          "| detain:", [(t.object) for t in w.tenures if t.kind == 'detain' and t.subject == W.CLERK and t.live])
    for band in ("Success",):
        print("  interrogate by the Duke (case on docket, no petition) ->",
              W.fold_at(w, d, band, Act(id="iq", actor=W.DUKE, verb="interrogate", via="off_duke", payload={"subject": W.CLERK})))
        print("  interrogate by the King (custodian) ->",
              W.fold_at(w, d, band, Act(id="iq2", actor=W.KING, verb="interrogate", via="off_king", payload={"subject": W.CLERK})))
    ref = [e for e in w.log if e.kind == "interrogation.refused"]
    for e in ref[:2]:
        print("   refusal observed:", getattr(e, "observed", None) or [c for c in e.changes][:2])
    print("  FORMS: after the case is docketed, is a warrant (`issue` naming the clerk) or `arrest` offered to the Duke / King?")
    w, d, _ = W.base(True)
    W2.open_case(w, d, W.DUKE, "off_duke", W.CLERK)
    for pid in (W.DUKE, W.KING):
        nq, nc, rows = W.offers_on(w, pid, W.CLERK)
        vs = sorted({r[2] for r in rows})
        print(f"   {pid}: verbs offered on the clerk {vs}")

    print("\n=== (d) MEMORY of the outcome: regard rows after the verdict vs controls (crime world throughout)")
    pairs = [(W.CLERK, W.DUKE, "accused -> judge"), (W.CLERK, W.COPYIST, "accused -> witness"), (W.COPYIST, W.CLERK, "witness -> accused"),
             (W.WATCH, W.CLERK, "bystander -> accused"), (W.KING, W.CLERK, "absent King -> accused"), (W.DUKE, W.CLERK, "judge -> accused"),
             (W.COPYIST, W.DUKE, "witness -> judge")]
    for label, band in (("no case", None), ("case, undetermined (Failure)", "Failure"), ("convicted (Success)", "Success")):
        if band is None:
            w, d, _ = W.base(True)
        else:
            w, d, _ = trial(True, band)
        rows = {lab: W.regard_row(w, h, t) for h, t, lab in pairs}
        stance = {pid: list(p.stance) for pid, p in w.persons.items() if p.stance}
        print(f"  {label}:")
        for lab, r in rows.items():
            print(f"      {lab:24} {r}")
        print(f"      stored stance rows anywhere: {stance}")
        md = W.deed_claims(w, "matter.determined")
        print(f"      matter.determined claims: holders {sorted(md)}; subjects {sorted({c[0] for v in md.values() for c in v})}")

    print("\n=== (e) THE RECORD: matter.determined's causes chain (PINNED Success)")
    w, d, _ = trial()
    ev = next(e for e in w.log if e.kind == "matter.determined")
    print("  ", W2.chain_back(w, ev))
    crime_ev = next(e for e in w.log if e.kind == "record.forged")
    cites = [e.kind for e in w.log if crime_ev.id in (e.causes or ()) or "crime" in (e.causes or ())]
    print("  events citing the forgery (or its act) anywhere:", cites)
