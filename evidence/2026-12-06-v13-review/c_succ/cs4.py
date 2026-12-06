import sys, json, copy, collections
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, mint_token
from engine.season.data.matrix import Step, WriteClass
from engine.season.state.carriers import Act
from engine.season.harness.heir_hears import holder
from engine.season.state import gate as G
base=build_realm(0,None)
def cp(x):
    y=copy.deepcopy(x); y.log._act_ids=(lambda y=y: y.acts.ids()); return y
def resolve(w,acts):
    d=SeasonDriver(w); w.step=Step.RESOLVE; w.frozen=False
    ev=d.resolve(mint_token(w,WriteClass.ACTS),acts,contest_max_depth=w.fixtures.get('contest_max_depth')); w.log.extend(ev); return ev
out={}
for s in ('off_widow_regent','off_confessor','off_king'):
    t=[t for t in base.tenures if t.kind=='hold' and t.live and t.object==s]
    out[s]={'holder':t[0].subject if t else None,'grant':sorted(t[0].granted_acts) if t else None,'conferral':base.offices[s].conferral,
            'revocation':getattr(base.offices[s],'revocation',None),'rung':base.offices[s].rung,'faction':getattr(base.offices[s],'faction',None)}
c=collections.Counter(); ex=None
for i in range(20):
    w=cp(base); ev=resolve(w,[Act(id=f'cs4_rv{i}',actor='p_npc_021',verb='revoke',via='off_confessor',payload={'subject':'off_king'})])
    k=tuple(sorted(set(e.kind for e in ev))); c[k]+=1
    if 'tenure.closed' in k and ex is None: ex={'throne_holder':holder(w,'off_king'),'king_banned':[ (t.kind,t.object) for t in w.tenures if t.subject=='p_npc_020' and t.live and t.kind not in ('hold','commit','oblige')][:5]}
out['confessor_revokes_throne']={str(k):v for k,v in c.items()}; out['example_after']=ex
out['may_revoke_regent_throne']=G.may_revoke(base,'p_npc_032','off_widow_regent',base.offices['off_king'])
print(json.dumps(out,indent=1,default=str))
