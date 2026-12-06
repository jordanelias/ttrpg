import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.harness import probes as P
from engine.season.decision import choose as CH
from engine.season.decision.options import opening_set
from engine.season.state.carriers import Question, View
from engine.season.data.rosters import PURSUITS
A="p_mid"
def ranking(pursuits, subject="Hh"):
    w=P.tiny_world(); p=w.persons[A]; fx=w.fixtures
    p.pursuits=dict(pursuits)
    q=Question("q:s","need",(subject,),subject)
    cands=opening_set(p,View(A,[],fx.get("view_k"),q),q,fx)
    memo=CH.deliberation_memo(p,fx)
    scores={id(c):CH.score_total(CH.score_terms(p,c,fx,memo,None)) for c in cands}
    ranked=CH.score_order(cands,scores)
    return [(c.verb,round(scores[id(c)],2)) for c in ranked]
print('PURSUITS',sorted(PURSUITS))
base=ranking({})
print('no pursuits top5',base[:5])
tops=Counter()
for k in sorted(PURSUITS):
    for sgn in (+3,-3):
        r=ranking({k:sgn})
        tops[r[0][0]]+=1
        print(f"{k:22s}{sgn:+d} top3: {r[:3]}")
print(dict(tops))
print('---- does an argued shift change what he does?')
for pv in ({'community':.1,'doctrine':.9},{'community':.18,'doctrine':.82},{'community':.26,'doctrine':.74},{'community':.9,'doctrine':.1}):
    r=ranking(pv); print(pv,r[:4])
print('---- successive Success-band wins (community +0.08, doctrine -0.08 each)')
top0=None
for n in range(0,11):
    c=min(1.0,.1+.08*n); dct=max(0.0,.9-.08*n)
    r=ranking({'community':c,'doctrine':dct}); 
    print(n,round(c,2),round(dct,2),r[0], r[1])
