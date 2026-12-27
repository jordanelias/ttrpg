import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
from probe import *
from engine.season.queries.world_q import home_of
def diff(actor,verb,subj,**kw):
    sc=Scene(); b={p.id:{(c.subject,c.predicate,str(c.value)) for c in p.ledger} for p in sc.w.persons.values()}
    r=sc.do(actor,verb,subj,**kw)
    sc.d.witness(mint_token(sc.w,WriteClass.INTERIOR), sc.last)
    d={p.id:{(c.subject,c.predicate,str(c.value)) for c in p.ledger}-b[p.id] for p in sc.w.persons.values()}
    g={i:x for i,x in d.items() if x and i!=actor}
    here=home_of(sc.w)[actor]; co=sum(1 for p,h in home_of(sc.w).items() if h==here and p!=actor)
    print(actor,verb,subj,'ok',r.get('ok'),[e[0] for e in r.get('events',[])],'colocated',co,'others gaining',len(g),list(g.values())[:1],'own',list(d[actor])[:3])
diff('p_npc_005','release','fac_löwenritter')
diff('p_npc_086','release','fac_guilds')
diff('p_npc_002','release','fac_varfell')
diff('p_npc_005','utter','fac_löwenritter',predicate='x')
diff('p_npc_005','move','set_s_002')
print('--- who is named')
for k,f in (('p_npc_002','fac_varfell'),('p_npc_005','fac_löwenritter'),('p_npc_086','fac_guilds')):
    sc=Scene(); sc.do(k,'release',f); sc.d.witness(mint_token(sc.w,WriteClass.INTERIOR), sc.last)
    others=[p for p in sc.w.persons.values() if p.id!=k]
    named=[p for p in others if any(c.subject==k and c.predicate=='commitment.ended' and c.when>=0 for c in p.ledger)]
    house=[p for p in others if any(c.when>=0 and (c.subject==f or str(c.value)==f) for c in p.ledger)]
    tid=[p for p in others if any(c.when>=0 and c.subject==f't_{k}_member' for c in p.ledger)]
    print(k,'hold a claim on the tie',len(tid),'| name the leaver',len(named),'| name the house',len(house))
