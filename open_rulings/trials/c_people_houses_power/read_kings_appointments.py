"""Question 8. The posts the King gave in a season, to whom, and how many went to someone at war with the King at its end. <world> <tag> <season>"""
from common import *
s,t,n=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); w=load(s,n,t); K=next(x.subject for x in w.tenures if x.kind=='hold' and x.live and x.object=='off_king')
foe=lambda: set(Q.enemies_heard(w,w.persons[K]))
F=foe(); c=Counter(); e=Counter()
for a,m,r in attempts(w,n):
    if a.verb=='confer' and a.actor==K and not r:
        to=a.payload.get('to'); c[nm(w,to)]+=1; e['to someone at war with the giver' if to in F else 'other']+=1
print(s,t,'season',n,'posts the King gave',sum(c.values()),dict(e),dict(c),'| empty posts',sum(1 for o in w.offices if not any(x.kind=='hold' and x.live and x.object==o for x in w.tenures)),'| foes',[nm(w,f) for f in F][:7])
