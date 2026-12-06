import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import defaultdict
from engine.season.data.verbs import VERB_TABLE
from engine.season.decision.options import subject_is_opponent
from engine.season.data import verbs as V
viol = getattr(V,'VIOLENT_VERBS',set()); vopp = getattr(V,'VIOLENT_OPPONENT_VERBS',None)
from engine.season.decision import choose as CH
vopp = CH.VIOLENT_OPPONENT_VERBS
by=defaultdict(list)
for k,r in sorted(VERB_TABLE.items()):
    by[r.regard_sign].append(k)
for s in sorted(by): print('regard_sign',s,len(by[s]),' '.join(by[s]))
print('VIOLENT_OPPONENT_VERBS', sorted(vopp))
print('VIOLENT_VERBS', sorted(viol))
