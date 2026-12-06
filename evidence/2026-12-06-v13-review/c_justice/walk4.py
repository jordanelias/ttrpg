"""C-JUSTICE walk part 4: other crimes (killing, breach) -- what each writes and who sees it; what the community's
matter.determined claim names; the judge's regard after convicting the innocent. Read-only scratch."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W, walk2 as W2, walk3 as W3
import a_custody as A
from engine.season.state.carriers import Act
from engine.season.harness.scenarios import step

if __name__ == "__main__":
    print("=== K1 KILLING: the clerk fights the copyist at Hh (PINNED Felled); witnesses p_other and the Duke stand there")
    w, d, _ = W.base(False)
    k = None
    for i in range(40):
        w, d, _ = W.base(False)
        A.PIN["on"] = False
        k = W2.fold(w, d, Act(id=f"kill{i}", actor=W.CLERK, verb="fight", payload={"subject": W.COPYIST}))
        A.PIN["on"] = True
        if "person.died" in k:
            print("  drawn fight, act id", f"kill{i}", "after", i + 1, "tries"); break
    print("  events:", k, "| copyist alive:", W.COPYIST in w.persons)
    for kind in ("person.died", "seen"):
        dc = W.deed_claims(w, kind) if kind != "seen" else {}
        if dc: print(f"  {kind} claims:", dc)
    print("  regard of the killer:", {h: W.regard_row(w, h, W.CLERK) for h in (W.DUKE, W.WATCH, W.KING)})
    print("  open_case on the killer by the Duke (hand-built):", W2.open_case(w, d, W.DUKE, "off_duke", W.CLERK, key="ock"))
    print("\n=== B1 BREACH: the King issues a decree to the clerk; the clerk defies it (evade / defy)")
    w, d, _ = W.base(False)
    kw = W2.fold(w, d, Act(id="dec", actor=W.KING, verb="issue", via="off_king", payload={"subject": W.CLERK, "to": W.CLERK}))
    rid = "rec:dec"
    print("  issue:", kw, "| clerk holds the writ:", any(t.subject == W.CLERK and t.object == rid and t.live for t in w.tenures))
    kd = W2.fold(w, d, Act(id="defy", actor=W.CLERK, verb="evade / defy", payload={"subject": rid}))
    print("  defy:", kd)
    print("  compliance.withheld claims:", W.deed_claims(w, "compliance.withheld"))
    print("\n=== M1 what the community's matter.determined claim is ABOUT (PINNED Success conviction of the forger)")
    w, d, k = W3.trial()
    ids = {}
    for pid, p in w.persons.items():
        for c in p.ledger:
            if c.predicate == "matter.determined":
                ids.setdefault(c.subject, set()).add(pid)
    for s, hs in ids.items():
        what = ("record " + w.records[s].kind) if s in w.records else ("person" if s in w.persons else ("tenure" if any(t.id == s for t in w.tenures) else "?"))
        print(f"  subject {s} ({what}): held by {sorted(hs)}")
    print("  does any ledger hold a claim whose SUBJECT is the convict and whose predicate names the verdict/sentence?",
          sorted({(pid, c.predicate) for pid, p in w.persons.items() for c in p.ledger if c.subject == W.CLERK and c.when >= 1 and c.predicate not in ("seen",)}))
    print("\n=== M2 the judge's standing after convicting the INNOCENT copyist (crime world): witness p_other -> judge")
    for acc in (W.CLERK, W.COPYIST):
        for band in ("Failure", "Success"):
            w, d, k = W3.trial(True, band, accused=acc)
            print(f"  accused {acc} band {band}: p_other->Duke {W.regard_row(w, W.WATCH, W.DUKE)} | accused->Duke {W.regard_row(w, acc, W.DUKE)}")
