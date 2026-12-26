"""Question 5. 200 rolls each of the motion against the King and of the Confessor's act after it."""
from common import *
from collections import Counter
import engine.season.tests.test_cr37_deposition as T
for fx in ({}, {'cross_chain_step':0.0}):
    key=T._opening(**fx); c=Counter(); m=Counter()
    for s in range(200):
        w,d,rid=T._carried(key=key,**fx); T._give_by_hand(w,rid,T.HOLY)
        out=T._fold(w,d,T._revoke(f"rv{s}")); c[out[0].degree]+=1
    for s in range(200):
        w,d=T._court(**fx); m[T._fold(w,d,T._determine(f"mm{s}"))[0].degree]+=1
    print(fx,'Confessor strips the throne:',dict(c),'| the motion itself:',dict(m))
