"""Where a season's processor time goes: per phase, per kind of person, and how many options name somebody who is not there."""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from collections import Counter
from engine.season.loop import driver as D
from engine.season.queries import world_q as Q
from engine.season.data.verbs import VERB_TABLE
seed,n=int(sys.argv[1]),int(sys.argv[2])
pt=time.process_time
r=S.Run(seed); w=r.w; d=r.d
T=Counter(); C=Counter()
def wrap(obj,name,key):
    f=getattr(obj,name)
    def g(*a,**k):
        t=pt()
        try: return f(*a,**k)
        finally: T[key]+=pt()-t
    setattr(obj,name,g)
for nme in ('calendar','matter','resolve','encounter','witness','census','_questions_at_barrier','deliberate'): wrap(d,nme,nme)
qf=D.questions_for
def qw(w_,p,*a):
    t=pt(); x=qf(w_,p,*a); T['questions/'+('crowd' if p.is_cohort else 'named')]+=pt()-t; C['questions asked '+('crowd' if p.is_cohort else 'named')]+=len(x); return x
D.questions_for=qw
base=r.choose
def ch(p,v,s,b):
    t=pt(); x=base(p,v,s,b); k='crowd' if p.is_cohort else 'named'; T['choose/'+k]+=pt()-t; C['asked '+k]+=1; C['returned '+k]+=len(x); return x
r.choose=ch
town={}
def watch(p,q,ranked,terms,sampled):
    k='crowd' if p.is_cohort else 'named'
    C['options '+k]+=len(ranked)
    me=Q.settlement_at(w,Q.place_of(w,p.id))
    pres=[s for s in ranked if VERB_TABLE[s.verb].with_operands()]
    C['options needing presence '+k]+=len(pres)
    for c in pres:
        o=Q.other_party(w,c.verb,{**(c.operands or {}),'subject':c.subject})
        ws=VERB_TABLE[c.verb].with_operands()
        who=[ (c.subject if op=='subject' else (c.operands or {}).get(op)) for op in ws]
        if any(x in w.persons and Q.settlement_at(w,Q.place_of(w,x))!=me for x in who): C['  of them, absent '+k]+=1; C['absent:'+c.verb]+=1
    r.offered.update(c.verb for c in ranked)
from engine.season.boot.chooser import chooser, dispatching_chooser
r.auto=chooser(w,verbs=r.verbs,watch=watch)
base=dispatching_chooser(r.auto,{})
for k in range(n):
    T.clear(); C.clear(); r.offered.clear()
    t=pt(); res=d.season(ch,None,contest_max_depth=w.fixtures.get("contest_max_depth")); tot=pt()-t
    print(f"seed {seed} season {k+1}: total {tot:.0f}s hash {res['hash']}")
    for a,b in sorted(T.items(),key=lambda x:-x[1]): print(f"   {b:6.1f}s {100*b/tot:4.0f}%  {a}")
    print('  ',dict(C)); print('  ',r.offered.most_common(12)); print('   ledger sizes', sorted((len(p.ledger) for p in w.persons.values()),reverse=True)[:5], 'log',len(w.log),'tenures',len(list(w.tenures)),flush=True)
