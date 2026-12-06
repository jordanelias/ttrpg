"""C-JUSTICE walk part 6: the DATA rung for 'proved or disproved' -- `evidence_from: ledger` (H-667's other arm, a fixture
sweep in-memory) on the same guilt test: forger-accused (crime world) vs clerk-accused (no crime) vs innocent copyist. Read-only."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/c_justice"); sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0, "/home/user/ttrpg")
import walk as W, walk2 as W2
import a_custody as A
from collections import Counter
from engine.season.state.carriers import Act

for arm in ("case_file", "ledger"):
    for label, crime, accused in (("G-forger", True, W.CLERK), ("I-control", False, W.CLERK), ("G-innocent", True, W.COPYIST)):
        c = Counter(); rec0 = None
        for i in range(60):
            W2.RECS.clear()
            w, d, _ = W.base(crime)
            w.fixtures = w.fixtures.sweep("evidence_from", arm)
            W2.open_case(w, d, W.DUKE, "off_duke", accused, key=f"oc{i}")
            A.PIN["on"] = False
            k = W2.fold(w, d, Act(id=f"dt{i}", actor=W.DUKE, verb="determine", via="off_duke", payload={"subject": accused}))
            A.PIN["on"] = True
            c[tuple(x for x in k if x.startswith("matter.") or x == "determine.refused")] += 1
            if rec0 is None and W2.RECS:
                r = W2.RECS[0][2] if isinstance(W2.RECS[0][2], dict) else {}
                rec0 = {kk: (round(r[kk], 3) if isinstance(r.get(kk), float) else r.get(kk)) for kk in ("leverage", "levels", "net") if kk in r}
        print(f"  evidence_from={arm:9} {label:10}: {dict(c)} | first record {rec0}")
