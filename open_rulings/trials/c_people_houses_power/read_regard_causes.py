"""Question 8. What moved a faction head's regard for whoever declared war on them, season 1."""
from common import *
from common import _w0
from functools import partial
def parts(w,a,b):
    p=w.persons[a]; fx=w.fixtures; out=Counter(); 
    unit=fx.get('regard_unit'); worth=PQ.deed_steps if unit=='stance' else PQ.deed_term
    ax=PQ.projected_axes(p,fx.get('scar_weight_shift'),hold=fx.get('scar_hold'),mass=fx.get('scar_primary_mass'))
    idx=PQ._seen_index(p.ledger)
    for c,f in PQ.attributed_deeds(p.ledger,b,PQ.forgiven_since(p,b)):
        v=worth(p,ax,c,fx.get('sworn_bond'),fx.get('deed_counterparty'),lambda: idx,kin_bond=fx.get('kin_bond'),impeach_gain=fx.get('impeachment_gain'))*f
        out[(c.predicate,'saw' if not c.chain else 'told')]+=round(v*(fx.get('judged_gain')),3)
    return unit,{k:round(v,2) for k,v in out.most_common() if abs(v)>0.005}
if __name__=='__main__':
  for s in (0,1,2):
    w=load(s,1); P={p.name:p.id for p in w.persons.values()}
    # every declarer and the head of the faction declared on
    for a,m,r in attempts(w,1):
        if a.verb=='declare' and not r:
            t=subject_of(a); fac=Q.FACTION_BY_PROP.get(t); 
            head=Q.HEAD_SEAT.get(fac) if hasattr(Q,'HEAD_SEAT') else PQ.HEAD_SEAT.get(fac)
            h=next((x.subject for x in w.tenures if x.kind=='hold' and x.live and x.object==head),None)
            if h: 
                b=PQ.regard(_w0[s].persons[h],a.actor,w.fixtures); e=PQ.regard(w.persons[h],a.actor,w.fixtures)
                print('seed',s,nm(w,a.actor),'declared on',fac,'day',a.day,'| regard of its head',nm(w,h),round(b,2),'->',round(e,2),parts(w,h,a.actor)[1])
