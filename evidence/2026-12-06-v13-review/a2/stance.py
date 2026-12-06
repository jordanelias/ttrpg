import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.decision.options import opening_set
from engine.season.state.carriers import Question, View
A,B="p_mid","p_low"
def scores(stance_val):
    w=P.tiny_world(); p=w.persons[A]; fx=w.fixtures
    if stance_val: p.stance.append((B,1 if stance_val>0 else -1,abs(stance_val)))
    q=Question("q:s","need",(B,),B)
    cands=opening_set(p,View(A,[],fx.get("view_k"),q),q,fx)
    memo=CH.deliberation_memo(p,fx)
    out={}
    for c in cands:
        if c.subject!=B: continue
        out.setdefault(c.verb,[]).append(CH.stance_term(p,c,fx,memo,q))
    return out
print(P.tiny_world().fixtures.get('stance_polarity'), P.tiny_world().fixtures.get('stance_gain'))
base=scores(0); neg=scores(-10); pos=scores(10)
print('verbs offered about B:',sorted(base))
for v in sorted(base):
    print(f"{v:14s} grudge(-10): {neg[v][0]:7.2f}   none: {base[v][0]:6.2f}   fond(+10): {pos[v][0]:7.2f}")
