import sys
from engine.season.data import affiliations as A
from engine.season.data.verbs import VERB_TABLE
for a in A.AFFILIATIONS:
    print(a,'engaged by:',{v:A.engagement(v,a) for v in VERB_TABLE if A.engagement(v,a)})
