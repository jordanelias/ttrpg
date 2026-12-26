"""Question 7. Deaths, duels, attacks, arrests and bad wounds after three seasons. <world>"""
from common import *
s=int(sys.argv[1]); w=load(s,3)
A=[(a,m,r) for a,m,r in attempts(w,3)]
print('seed',s,'deaths',[(c.subject,e.emitted_at) for e in w.log if e.kind=='person.died' for c in e.changes[:1]],'duels fought',sum(a.verb=='accept' and not r for a,m,r in A),'attacks made',Counter((a.payload or {}).get('context') for a,m,r in A if a.verb=='fight' and not r),'seizures of a person',sum(a.verb=='capture' and not r for a,m,r in A),'arrests',Counter(bool(r) for a,m,r in A if a.verb=='arrest'),'battles',sum('field' in str(e.kind) for e in w.log), Counter(e.kind for e in w.log if e.kind.startswith('field')))
pp=[p for p in w.persons.values() if not p.is_cohort]; print('   named',len(pp),'under a tenth of health',sum(p.body<100 for p in pp),'ceiling lowered for life',sum(p.body_ceiling<1000 for p in pp))
