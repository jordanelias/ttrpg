import os, sys
from collections import Counter
from engine.season.harness import decision_spread as DS
seed = int(sys.argv[1]); taus = [float(x) for x in sys.argv[2:]]
w = DS._build(seed, False)
refs = DS.common_referents(w)
print("referents", len(refs))
vc = Counter(); occ = 0
for label, ref in refs[:3]:
    handed, keyed, order = DS.common_set(w, ref)
    print(label, "handed", handed, "forming", len(keyed), "common", len(order), "verbs", sorted({k[0] for k in order}))
    vc.update(k[0] for k in order)
    q = DS.decision_question(ref); print("   question.occasions:", getattr(q, "occasions", None))
print("oblige in common set:", vc.get("oblige", 0))
for tau in taus:
    w2 = DS._build(seed, False)
    w2.fixtures = w2.fixtures.sweep("choice_temperature", tau)
    sp = DS.read_decisions(w2)["split"]
    print("tau", tau, "read", sp["read"], "tie", sp["tie"], "outvoted", sp["outvoted"], "field_zero", sp["field_zero"], "strict-top-decided", sp["read"]-sp["tie"]-sp["outvoted"], "of", sp["read"]-sp["field_zero"])
