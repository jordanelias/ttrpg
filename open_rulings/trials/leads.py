"""For people with no office: how many of the things they have heard touch what they want (their own aims). First opening after season 1. Args: seed"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S, statistics as st
r=S.Run(int(sys.argv[1])); w=r.w
hold={t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object in w.offices}
from collections import Counter
for p in list(w.persons.values()):
    if p.is_cohort or p.id in hold: continue
    aims=[t.object for t in p.tenures if t.live and str(t.object).startswith(('goal_','prop_'))]
    print(r.names.n(p.id),'aims',len(aims),aims[:3],'has heard',len(p.ledger),'ties',Counter(t.kind for t in p.tenures if t.live).most_common(4))
