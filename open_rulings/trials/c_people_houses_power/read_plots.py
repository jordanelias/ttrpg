"""Question 3. Posts nobody can take away; plots aimed at them; charges for plotting. <world>"""
from common import *
from engine.season.state import gate as G
s=int(sys.argv[1]); w=load(s,2); H=lambda o: next((t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object==o),None)
c=Counter(); n=0
strippers={}
for o in w.offices.values():
    strippers[o.id]=[x.id for x in w.offices.values() if H(x.id) and x.id!=o.id and G.may_revoke(w,H(x.id),x.id,o)]
print(s,'seats nobody can take away',[o for o,v in strippers.items() if not v and H(o)])
for pid,q in w.propositions.items():
    if str(q.predicate).startswith('plot:'):
        seat=str(q.predicate)[5:]; c['someone could be asked' if strippers.get(seat) else 'nobody can take this seat away']+=1
print(s,'plots',dict(c))
print(s,'conspire acts',Counter((bool(r),str(sorted(set(m)|set(r)))[:60]) for a,m,r in attempts(w,2) if a.verb=='conspire').most_common(6))
print(s,'charges for plotting',sum(1 for a,m,r in attempts(w,2) if a.verb in('open_case','warrant') and 'plot' in str(a.payload)))
