"""Retest two 'never' results with the feeds the first test did not try: a named court (S12) and a prior successful retain (S18)."""
from collections import Counter
exec(open('/tmp/claude-0/s/555736865382/scratchpad/narr/arcs.py').read().split('def attempt')[0])
def kinds(r): return tuple(e for e, _ in r.get("events", []) if e != "claim.deposited")
# S12: the King's court, with the court named on the case
for arr in ("legal_trial", "tribunal"):
    c = Counter(); hit = 0
    for k in range(10):
        s = Scene(); ctx = {}
        for lab, fn in [F_know(A, B), F_act("case", actor=A, verb="open_case", subject=B, via="off_king", arrangement=arr), F_court(A, B), F_court(B, B)]:
            fn(s, ctx)
        r = s.do(A, "determine", B, via="off_king", _id=f"S12_{arr}_{k}")
        hit += "matter.determined" in kinds(r); c[kinds(r)[:3]] += 1
    print("S12 court", arr, "determined", hit, "/10", dict(c))
# S18: Vaynard takes Maret into service first, then releases her/him
c = Counter(); got = 0; tried = 0
for k in range(60):
    s = Scene(); s.meet(V, MARET); s.knows(V, MARET)
    r = s.do(V, "retain", via="off_duke_varfell", to=MARET, _id=f"ret{k}")
    if "retain.accepted" not in kinds(r): continue
    got += 1
    edges = [(t.kind, t.subject, t.object) for t in s.w.tenures if t.live and {t.subject, t.object} & {MARET} and t.kind not in ("contain", "reside")]
    for subj in (MARET, None):
        r2 = s.do(V, "release", MARET, _id=f"rel{k}_{subj}")
        c[kinds(r2)[:3]] += 1
        break
    if got == 1: print("edges after retain:", edges)
    if got >= 10: break
print("S18 retained", got, "times; then release:", dict(c))
