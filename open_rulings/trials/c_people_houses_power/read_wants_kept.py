"""Question 6. Who still holds their own opening want after season 1, and in which stretch the rest gave it up. <tag> <world>"""
from common import *
t,s=sys.argv[1],int(sys.argv[2]); w=load(s,1,t); named=[p.id for p in w.persons.values() if not p.is_cohort]
own=lambda i:'prop_'+i[2:]
rel=[a.day for a,m,r in attempts(w,1) if a.verb=='release' and not r and subject_of(a)==own(a.actor)]
d=sorted(rel); print('trial',t,'world',s,'still held',sum(any(x.kind=='commit' and x.live and x.subject==i and x.object==own(i) for x in w.tenures) for i in named),'given up',len(rel),'by stretch',dict(sorted(Counter((x-1)//18+1 for x in d).items())))
