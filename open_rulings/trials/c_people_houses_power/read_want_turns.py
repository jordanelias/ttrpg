"""Question 6. How many of season 1's stretches went to the person's own want. <world> <tag>"""
from common import *
import pickle
s,t=int(sys.argv[1]),sys.argv[2]
# how often the matter taken up is the person's own want, from the picks file (question ids)
L=pickle.load(open(f'{R}/{t}{s}_picks.pkl','rb')); L=[x for x in L if x[0]==L[0][0]]
print(s,t,'stretches',len(L),'about own want',sum('prop_npc' in str(x[2]) for x in L), 'different acts led', len({x[3] for x in L if 'prop_npc' in str(x[2])}),Counter(x[3] for x in L if 'prop_npc' in str(x[2])).most_common(8))
