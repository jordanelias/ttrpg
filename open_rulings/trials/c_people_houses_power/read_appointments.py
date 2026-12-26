"""Question 8. Every appointment and declaration of war in a season. <season> <world>"""
from common import *
n=int(sys.argv[1]); s=int(sys.argv[2]); w=load(s,n)
fac=lambda pid: [Q.FACTION_BY_PROP[t.object] for t in w.persons[pid].tenures if t.kind=='commit' and t.live and t.object in Q.FACTION_BY_PROP] if pid in w.persons else []
for a,m,r in attempts(w,n):
    if a.verb=='confer':
        to=(a.payload or {}).get('to'); o=w.offices.get(subject_of(a))
        print(s,'d',a.day,'t',getattr(a,'tick',''),nm(w,a.actor),fac(a.actor),'->',nm(w,to),fac(to),subject_of(a),o.faction if o else '', 'OK' if not r else r)
    if a.verb=='declare': print(s,'   DECLARE d',a.day,nm(w,a.actor),fac(a.actor),{k:str(v)[:40] for k,v in (a.payload or {}).items()},'OK' if not r else r)
