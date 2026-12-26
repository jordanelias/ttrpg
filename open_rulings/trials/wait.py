"""What a player waits for after Continue if everyone else chooses while they think: carrying out and telling, then their own question and list.
Times every person's own question and own choosing. Args: seed seasons"""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S, statistics as st
import engine.season.loop.driver as D
from collections import defaultdict
r=S.Run(int(sys.argv[1])); w=r.w; d=r.d; now=time.process_time
own=defaultdict(float); rows={}; mark=[]; qf=D.questions_for
def timed(w_,p,*a,**k):
    t=now(); q=qf(w_,p,*a,**k); own[(p.id,'question')]+=now()-t; return q
D.questions_for=timed
ch=r.choose
def choose(p,v,s,b):
    t=now(); o=ch(p,v,s,b); own[(p.id,'list')]+=now()-t; return o
r.choose=choose
watch=r._watch
qb=d._questions_at_barrier; dl=d.deliberate; T=defaultdict(float)
def qb2(): 
    t=now(); q=qb(); T['questions']+=now()-t; return q
def dl2(*a,**k):
    t=now(); x=dl(*a,**k); T['choosing']+=now()-t; return x
d._questions_at_barrier=qb2; d.deliberate=dl2
for k in range(int(sys.argv[2])):
    own.clear(); T.clear(); t=now(); dg=r.season(); tot=now()-t; rest=tot-T['questions']-T['choosing']
    per=defaultdict(float)
    for (p,_),x in own.items(): per[p]+=x
    named=sorted((x,p) for p,x in per.items() if not w.persons[p].is_cohort)[::-1] if True else 0
    print('season',k+1,dg['hash'][:8],'whole',round(tot),'questions',round(T['questions']),'choosing',round(T['choosing']),'carrying out, telling and the rest',round(rest),flush=True)
    print('  a press: carrying out etc',round(rest/5,1),'| own page, dearest five',[(r.names.n(p),round(x/5,2)) for x,p in named[:5]],'middle',round(st.median(x for x,_ in named)/5,2),
          '| King',round(per['p_npc_020']/5,2),'(question',round(own[('p_npc_020','question')]/5,2),'list',round(own[('p_npc_020','list')]/5,2),')',flush=True)
