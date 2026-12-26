"""Questions 2 and 9. Who joined or left a faction; forms of agreement, challenge and decree made. <tag> <season> <world>"""
from common import *
tag=sys.argv[1]; n=int(sys.argv[2]); s=int(sys.argv[3]); w=load(s,n,tag)
from common import _w0 as W0
base=W0[s]
mem=lambda ww: {Q.FACTION_BY_PROP[p]:{t.subject for t in ww.tenures if t.kind=='commit' and t.live and t.object==p} for p in Q.FACTION_BY_PROP}
a0,a1=mem(base),mem(w)
print(tag,'seed',s,'season',n,'joined',[(f,nm(w,x),'was',[g for g in a0 if x in a0[g]]) for f in a1 for x in a1[f]-a0[f]],'left',[(f,nm(w,x)) for f in a0 for x in a0[f]-a1[f]])
c=Counter(); 
for a,m,r in attempts(w,n):
    if a.verb=='commit' and subject_of(a) in Q.FACTION_BY_PROP: c['refused' if r else 'made']+=1
print('   tries to pledge to a faction',dict(c),'| agreements',dict(Counter((a.payload or {}).get('form') for a,m,r in attempts(w,n) if a.verb=='covenant' and not r)),'| challenges',dict(Counter((a.payload or {}).get('stakes') for a,m,r in attempts(w,n) if a.verb=='challenge')))
print('   decrees',dict(Counter(str((a.payload or {}).get('form')) for a,m,r in attempts(w,n) if a.verb=='issue')),'| marches',dict(Counter(str((a.payload or {}).get('purpose')) for a,m,r in attempts(w,n) if a.verb=='march')),'| acts',sum(1 for _ in attempts(w,n)))
at=[p for p in w.propositions.values() if p.mood==Q.WAR_MOOD]
print('   peace papers',sum(1 for a,m,r in attempts(w,n) if a.verb=='covenant' and not r and 'peace' in str((a.payload or {}).get('form'))),'given',sum(1 for a,m,r in attempts(w,n) if a.verb=='give' and not r))
