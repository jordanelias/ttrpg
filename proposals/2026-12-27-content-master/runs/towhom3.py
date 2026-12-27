"""Prototype of a widened reader of "to whom": an appointment is weighed by the person who got the post (the claim 'seat held by X' of the same moment), with the factor the game already uses for a person-subject deed. Arms: shipped / widened / shuffled (weighed by a random other person: the control)."""
import sys; sys.path.insert(0,'proposals/2026-12-27-content-master/runs')
import io,contextlib,random
with contextlib.redirect_stdout(io.StringIO()): from probe import *
from engine.season.queries import person_q as pq
seat='off_knight_of_the_peace'; watch=['p_npc_021','p_npc_050','p_npc_052','p_npc_070','p_npc_032']
ORIG=pq._toward_counterparty; ARM='shipped'; KIND=None; R=random.Random(1); PEOPLE=[p for p in BASE.persons if p.startswith('p_npc')]
def patched(p,c,lean,arm,seen_of):
    if ARM!='shipped' and c.predicate==KIND:
        got=[x.value for x in p.ledger if x.subject==seat and x.when==c.when and isinstance(x.value,str) and x.value in BASE.persons]
        if got:
            f=pq._bond(p, R.choice(PEOPLE) if ARM=='shuffled' else got[-1], lean)     # 1 - a*sign(lean): written for a wrong
            return 2.0-f if ARM in ('benefit','shuffled') else f                      # a gift: 1 + a*sign(lean)
    return ORIG(p,c,lean,arm,seen_of)
pq._toward_counterparty=patched
def go(to,k):
    sc=Scene(); w=sc.w
    for p in watch+[to]: sc.meet(p,A)
    for p in watch: sc.knows(p,to)
    b={p:pq.regard(w.persons[p],A,w.fixtures) for p in watch}; n={p:len(w.persons[p].ledger) for p in watch}
    r=sc.do(A,'confer',subject=seat,via='off_king',to=to,_id=f'c{k}')
    if r['ok']: sc.d.witness(mint_token(w,WriteClass.INTERIOR),sc.last)
    return r,w,n,b
KIND='tenure.opened'
# Two watchers who, under draws 0 and 2 (one of them) or 0 and 1 (the other), see who did it. Their feeling for the appointee is planted: foe -4, none 0, friend +4.
FEEL=0.0; ST=pq.stance_toward
pq.stance_toward=lambda p,x: FEEL if (x=='p_npc_003' and p.id in ('p_npc_052','p_npc_032')) else ST(p,x)
print('lean on any appointment:',{BASE.persons[p].name:round(pq._lean(pq.projected_axes(BASE.persons[p]),KIND),3) for p in ('p_npc_052','p_npc_032')})
allst=sorted(abs(ST(BASE.persons[p],q)) for p in PEOPLE for q in PEOPLE if p!=q and ST(BASE.persons[p],q))
print('feelings held at the start: scale to 25;',len(allst),'of',len(PEOPLE)*(len(PEOPLE)-1),'pairs hold one; median',allst[len(allst)//2],'top tenth from',allst[int(len(allst)*.9)],'largest',allst[-1])
for ARM in ('shipped','harm','benefit'):
    for FEEL in (-25.0,-4.0,0.0,4.0,25.0):
        mv={'p_npc_052':[],'p_npc_032':[]}
        for k in (0,2):
            r,w,n,b=go('p_npc_003',k)
            for p in mv:
                if len(list(pq.attributed_deeds(w.persons[p].ledger[n[p]:],A))): mv[p].append(round(pq.regard(w.persons[p],A,w.fixtures)-b[p],3))
        print(f"{ARM:8} appointee is {FEEL:+6.0f} the watcher's view of the King moves by {mv}")
