"""Smallest feed set for S12 once a court is named: drop each feed in turn (10 draws)."""
exec(open('/tmp/claude-0/s/555736865382/scratchpad/narr/arcs.py').read().split('def attempt')[0])
def rate(feeds, tag):
    hit = 0
    for k in range(10):
        s = Scene(); ctx = {}
        for lab, fn in feeds: fn(s, ctx)
        r = s.do(A, "determine", B, via="off_king", _id=f"S12_{tag}_{k}")
        hit += any(e == "matter.determined" for e, _ in r.get("events", []))
    return hit
case = F_act("case opened first AND the court named (legal_trial)", actor=A, verb="open_case", subject=B, via="off_king", arrangement="legal_trial")
kept = [F_know(A, B), case, F_court(A, B), F_court(B, B)]
for f in list(kept):
    trial = [g for g in kept if g is not f]
    n = rate(trial, "t")
    print("without", f[0], "->", n)
    if n: kept = trial
print("needed:", [l for l, _ in kept], rate(kept, "final"), "/10")
