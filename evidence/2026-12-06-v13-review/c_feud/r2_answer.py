"""R2 (L4): the choice to answer. PLANTED PAST L2's break (labelled PROXY): B holds a correctly attributed firsthand deed claim of A
((A, fight.declared, True), the shape the tests plant: test_b11a_duel_reach._grievance), pursuits {justice: 3}.
Arms: (0) control: no deed; (1) deed only (learned grievance); (2) deed + stored stance row (A, -4, 1) (a born/stored grudge);
(3) arm 2 with B much weaker (Endurance 1 vs A 6) -- does relative strength enter the choice?
Read: every Candidate B forms over every question, its six score terms, rank of each answer verb (words/challenge/plot/violence)."""
import sys; sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/c_feud')
from lib import *
ANS = ('challenge', 'conspire', 'fight', 'speak', 'argue', 'tell', 'lie', 'forgive', 'utter', 'petition', 'open_case', 'capture')
def arm(label, deed, stance, weak):
    w, d = world()
    p = w.persons[B]; p.pursuits = {'justice': 3.0}
    if deed: p.ledger.append(Claim("c_feud_deed", B, A, "fight.declared", True, w.tick, "firsthand", 100, "own"))
    if stance is not None: p.stance = list(p.stance) + [(A, stance, 1.0)]
    if weak:
        w.persons[B].attributes = {END: 1, STR: 1}; w.persons[A].attributes = {END: 6, STR: 6}
    f = formed(w, B)
    allv = sorted(f, key=lambda r: -r[4])
    print(f"== {label}: dispute {disp(w,B,A)} grievance {griev(w,B,A)} regard {reg(w,B,A)} | disputes_held {WQ.disputes_held(w, w.persons[B])}")
    print(f"   {len(f)} candidates over {len({r[5] for r in f})} questions; top 5:", [(r[0], r[1], r[4]) for r in allv[:5]])
    for r in allv:
        if r[0] in ANS and r[1] == A or r[0] in ('challenge', 'conspire', 'fight'):
            rank = 1 + sum(1 for x in allv if x[4] > r[4])
            print(f"   ANSWER {r[0]:9s} on {r[1]} terms(pursuit,stance,fit,aim,risk,duty)={r[3]} total={r[4]} rank {rank}/{len(allv)} q={r[5]}")
    on_a = sorted({r[0] for r in f if r[1] == A})
    print("   verbs formed with A as subject:", on_a)
arm("0 control (no wrong)", False, None, False)
arm("1 learned grievance only", True, None, False)
arm("2 learned + stored grudge -4", True, -4.0, False)
arm("3 arm 2, B weak (End1/Str1) vs A strong (End6/Str6)", True, -4.0, True)
