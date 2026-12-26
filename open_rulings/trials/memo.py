"""Trial for the wait: while the world is frozen (everyone is being asked and is choosing) remember the answer to a question about the world instead of working it out again. Same game if the hash is the same."""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import simlib as S
from engine.season.loop import driver as D
from engine.season.state import world as W
seed,n=int(sys.argv[1]),int(sys.argv[2])
NAMES="hold_force occupying_faction place_seizable_by may_ruin governing_hold holder_faction_of members mustered purview_reaches road_days petition_venue waits_at seats_over place_of settlement_at faction_of ancestry occupies seat_people_at court_of called_to judging_set sits_over commands under in_custody_of army_days restrained".split()
ON=[None]; hits=[0,0]
def wrap(f):
    name=f.__module__+'.'+f.__name__
    def g(*a,**k):
        c=ON[0]
        if c is None: return f(*a,**k)
        try: key=(name,a[1:],tuple(sorted(k.items()))); v=c.get(key,c)
        except TypeError: return f(*a,**k)
        if v is c:
            hits[1]+=1; v=f(*a,**k); c[key]=v.copy() if isinstance(v,(list,dict,set)) else v
            return v
        else: hits[0]+=1
        return v.copy() if isinstance(v,(list,dict,set)) else v
    g.__wrapped__=f; return g
done={}
for m in list(sys.modules.values()):
    if not getattr(m,'__name__','').startswith('engine.season'): continue
    for nm in NAMES:
        f=m.__dict__.get(nm)
        if callable(f) and getattr(f,'__module__','').startswith('engine.season'):
            m.__dict__[nm]=done.setdefault(f,wrap(f)) if not hasattr(f,'__wrapped__') else f
get=W.World.tenures.fget
def tenures(self):
    c=ON[0]
    if c is None: return get(self)
    v=c.get('tenures')
    if v is None: v=c['tenures']=get(self)
    return v
W.World.tenures=property(tenures)
q=D.SeasonDriver._questions_at_barrier; de=D.SeasonDriver.deliberate; T={}
def timed(k,f):
    def g(*a,**kw):
        t=time.process_time()
        try: return f(*a,**kw)
        finally: T[k]=T.get(k,0)+time.process_time()-t
    return g
def questions(self): ON[0]={}; return tq(self)
tq=timed('questions',q)
def deliberate(self,*a,**k):
    try: return td(self,*a,**k)
    finally: ON[0]=None
td=timed('choosing',de)
D.SeasonDriver._questions_at_barrier=questions; D.SeasonDriver.deliberate=deliberate
r=S.Run(seed)
for k in range(n):
    T.clear(); hits[:]=[0,0]; t=time.process_time(); dg=r.season(); tot=time.process_time()-t
    print('seed',seed,'season',k+1,'total',round(tot),'questions',round(T['questions'],1),'choosing',round(T['choosing'],1),'the rest',round(tot-sum(T.values()),1),'remembered',hits,'hash',dg['hash'],flush=True)
