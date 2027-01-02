"""argv: world.pkl. (1) how crowded a mind is and what it turned to; (2) what a full memory is made of; (3) how often today's tie lists disagree; (4) speed."""
import sys,pickle,time,statistics as st
from collections import Counter,defaultdict
w,rec,start=pickle.load(open(sys.argv[1],'rb'))
from engine.season.queries import person_q as P, world_q as Q
from engine.season.data.rosters import *
named=[p for p in w.persons.values() if not p.is_cohort]
L=[len(q) for _,_,q in rec if q]; print('deliberations',len(rec),'matters on the mind: median',st.median(L),'max',max(L))
print('source of the first matter',Counter(q[0][0] for _,_,q in rec if q))
C={}
for p in named:
    for c in p.ledger: C[c.id]=c
print('first matter, by kind of news',Counter((C[q[0][1]].predicate if q[0][1] in C else q[0][0]) for _,_,q in rec if q).most_common(15))
mult=Counter()
def kind(p,c):
    pr=c.predicate; v=c.value
    if c.chain: src='told'
    else: src='own'
    if pr==P.SEEN_PREDICATE or pr==P.HAND_PREDICATE or pr=='struck_by': return 'sighting (who was where, whose hand)'
    if pr.startswith('content:'): return 'what a paper says'
    if P.is_deed(c): return 'an event, '+('told' if c.chain else 'seen or public')
    if pr.startswith('bond'): return 'a tie'
    return 'a standing fact'
K=Counter(); dup=Counter(); notie=Counter(); tot=0; full=0
for p in named:
    tied=P.tied_to(p); last={}
    full+=len(p.ledger)>=3100
    for c in p.ledger: last[(c.subject,c.predicate)]=max(last.get((c.subject,c.predicate),(-9,0)),(c.when,c.lap))
    for c in p.ledger:
        k=kind(p,c); K[k]+=1; tot+=1
        if k=='a standing fact' and (c.when,c.lap)<last[(c.subject,c.predicate)]: dup[k]+=1
        if c.subject not in tied and getattr(c,'touched',None) not in tied and getattr(c.value,'who',None) not in tied and c.doer!=p.id: notie[k]+=1
print('memories full',full,'of',len(named),'claims',tot)
for k,n in K.most_common(): print(f'  {k:40}{100*n/tot:5.1f}%  older copy of a fact since changed {100*dup[k]/n:4.0f}%  about nobody and nothing of theirs {100*notie[k]/n:4.0f}%')
# (3) agreement of today's lists on PERSONS
ag=Counter(); ex=defaultdict(list)
for p in named:
    sets={'own_by':{x for x in w.persons if P.own_by(p,x)[1]},'tied_to':P.tied_to(p)&set(w.persons)-{p.id},'private cards':set(Q._ties(w,p)),'question reach':Q.reach(w,p)&set(w.persons)-{p.id}}
    al=set().union(*sets.values())
    for x in al:
        key=' + '.join(n for n,s in sets.items() if x in s); ag[key]+=1
print('people counted as "theirs", by which lists say so',ag.most_common())
t=time.time(); n=0
for p in named[:15]:
    r=P.held_longer(p,frozenset(),w.tick); 
    for c in p.ledger: r(c); n+=1
print('held_longer us/claim',1e6*(time.time()-t)/n)
t=time.time(); n=0
for p in named[:20]:
    k=Q.attention_key(w,p)
    for q in Q.questions_for(w,p)[:0]: pass
print('attention_key build ms/person',1e3*(time.time()-t)/20)
