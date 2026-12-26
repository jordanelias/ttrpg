"""Upper bound: how long do seasons take when nobody weighs an agreement or a forgery at all? (Not a proposal: it shows what those two lists cost.)"""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from engine.season.boot.chooser import chooser,dispatching_chooser
from engine.season.loop import driver as D
r=S.Run(int(sys.argv[1])); r.verbs=r.verbs-{'covenant','forge'}; r.auto=chooser(r.w,verbs=r.verbs,watch=r._watch); r.choose=dispatching_chooser(r.auto,{})
T={}
for n in ('_questions_at_barrier','deliberate','resolve','witness'):
    f=getattr(r.d,n)
    def g(*a,f=f,n=n,**k):
        t=time.process_time()
        try: return f(*a,**k)
        finally: T[n]=T.get(n,0)+time.process_time()-t
    setattr(r.d,n,g)
for k in range(int(sys.argv[2])):
    T.clear(); t=time.process_time(); dg=r.season(); print('season',k+1,'total',round(time.process_time()-t),{a:round(b) for a,b in T.items()},'options',sum(dg['offered'].values()),'acts',dg['res']['acts'],flush=True)
