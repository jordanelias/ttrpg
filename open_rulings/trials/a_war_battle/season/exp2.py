import sys; sys.path.insert(0,'@WORK@/main')
import pickle,dataclasses,time
from collections import Counter
from engine.season.queries import world_q as q
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.tests._march_road import comes_up
import engine.season.seam.wrappers.mass_battle as M
arm=sys.argv[1]; seed=sys.argv[2]; N=int(sys.argv[3])
base=open(f'w_s{seed}_t0.pkl','rb').read()
orig=q.mustered
def crowd_at(w,rung):
    sub=q._subtree(w,rung)
    return [p.id for p in w.persons.values() if p.is_cohort and any(t.kind=='contain' and t.live and t.object in sub for t in p.tenures)]
if arm!='today':
    class WQ:                                    # the provider's own read of who defends, and nothing else's
        def __getattr__(s,n): return getattr(q,n)
        def mustered(s,w,rung,fac):
            return orig(w,rung,fac)+(crowd_at(w,rung) if q.holder_faction_of(w,rung)==fac and w.rungs[rung].kind=='settlement' else [])
    M.world_q=WQ()
if arm in('one','full'):
    fi=M.field_input
    def patched(w,claimants,other,rung,**k):
        inp=fi(w,claimants,other,rung,**k)
        if M.squad_field(w,inp): return inp
        ws,ms=[],[]
        for wt,mem in zip(inp.weights,inp.members):
            keep=[(x,m) for x,m in zip(wt,mem) if w.persons[m].is_cohort]
            if not keep: keep=[(1e-4,m) for m in mem]          # nobody but people of name: each is one fighter
            ws.append(tuple(x for x,_ in keep)); ms.append(tuple(m for _,m in keep))
        return dataclasses.replace(inp,weights=tuple(ws),members=tuple(ms))
    M.field_input=patched
if arm=='full':                                  # every man the paper lists stands in a unit
    ob=M._order_of_battle
    def form(w,fac):
        rid=q.army_of(w,fac) if fac else None
        if rid is None: return
        rec=w.records[rid]; sm=dict(rec.subject_matter); us=[dict(u) for u in sm['units'] if u['assigned']]; tr=dict()
        for c,t,n in sm['trained']: tr.setdefault(t,[]).append((c,n))
        for t,l in tr.items():
            cur=[];tot=0;i=len(us)
            for c,n in l+[(None,0)]:
                if c is None or tot+n>2500:
                    if cur: us.append({'name':f'{t}-x{len(us)}','troop_type':t,'role':None,'posture':None,'target':None,'standing_orders':(),'assigned':tuple(cur)})
                    cur,tot=[],0
                if c: cur.append((c,n)); tot+=n
        sm['units']=tuple(us); sm['trained']=(); object.__setattr__(rec,'subject_matter',sm)
W={'0':[('p_npc_089','off_katepano','set_s_033'),('p_npc_089','off_katepano','set_s_009'),('p_npc_089','off_katepano','set_s_014'),('p_npc_020','off_king','set_s_035'),('p_npc_020','off_king','set_s_026'),('p_npc_050','off_duchess_hafenmark','set_s_002'),('p_npc_050','off_duchess_hafenmark','set_s_009'),('p_npc_052','off_duke_varfell','set_s_002'),('p_npc_052','off_duke_varfell','set_s_009'),('p_npc_070','off_grand_master','set_s_002'),('p_npc_035','off_guard_captain','set_s_034')]}
for who,via,tgt in W['0']:
    c=Counter(); t0=time.time(); lost=[]; al=[]; info=None
    for i in range(N):
        w=pickle.loads(base)
        if who not in w.persons or via not in w.offices or q.holder_faction_of(w,tgt)is None: break
        if arm=='full':
            from engine.season.state.gate import seat_faction
            form(w,seat_faction(w,via)); form(w,q.holder_faction_of(w,tgt))
        d=SeasonDriver(w); w.step=Step.RESOLVE; w.frozen=False
        a=Act(id=f'm{i}',actor=who,verb='march',payload={'subject':tgt},via=via)
        seen=[]
        r0=M.resolve
        ev=d.resolve(mint_token(w,WriteClass.ACTS),[a],2); ev=ev+d.encounter(mint_token(w,WriteClass.ACTS),ev,2)+comes_up(w,d,2)
        k=[e.kind for e in ev if e.kind.startswith('field') or e.kind=='march.refused']
        c[k[0] if k else 'none']+=1
        al.append(min([w.persons[p].body for p in w.persons if not w.persons[p].is_cohort]))
    if sum(c.values()): print(arm,'seed',seed,w.persons[who].id,via,'->',tgt,q.holder_faction_of(w,tgt),'crowd',sum(w.persons[p].weight for p in crowd_at(w,tgt)),dict(c),'worst-hurt named',sorted(al)[len(al)//2],round(time.time()-t0),'s',flush=True)
