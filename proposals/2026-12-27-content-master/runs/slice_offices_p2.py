exec(open('proposals/2026-12-27-content-master/runs/slice_offices_p1.py').read().split("target=")[0])
from engine.season.state.gate import may_revoke

o,via,man='off_royal_marshal','off_duke_valorsmark','p_npc_036'
fx=w.fixtures
base={p:pq.regard(P,king,fx) for p,P in w.persons.items()}
done=None
for k in range(30):
    sc=Scene()
    for p in (man,'p_npc_021','p_npc_002'): sc.meet(p,king)
    r=sc.do(king,'revoke',subject=o,via=via,_id=f'rv{k}')
    if any(e[0]=='tenure.closed' and e[1] in ('Success','Overwhelming') for e in r.get('events',[])): done=sc;show('revoke',r);break
    last=r
if done:
    done.d.witness(mint_token(done.w, WriteClass.INTERIOR), done.last)
    from engine.season.queries.person_q import grievance_against
    P=done.w.persons[man]
    print('dismissed',man,'regard king before %.3f after %.3f'%(base[man],pq.regard(P,king,fx)),'grievance',grievance_against(P,king,fx,done.w.tick))
    print([(c.predicate,c.subject,c.value if isinstance(c.value,(str,bool,int)) else type(c.value).__name__,c.doer) for c in P.ledger if c.subject in (o,man) or c.doer==king][-6:])
    ch={p:round(pq.regard(Q,king,fx)-base[p],3) for p,Q in done.w.persons.items() if abs(pq.regard(Q,king,fx)-base[p])>1e-9}
    print('regard-of-king changes',len(ch),collections if False else sorted(set(ch.values())))
    bans=[t for t in done.w.tenures if t.kind=='ban' and t.subject==man]
    print('ban',bans and bans[0].object,'man knows ban:',any('ban' in str(c.predicate) for c in P.ledger))
else: print('never',last)
