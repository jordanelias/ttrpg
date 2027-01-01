"""Play one world and save it at each season's end, with every weighing of obeying and refusing: python play.py <seed> <seasons>, into WORLDS."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 3)))
import pickle, time
from engine.season.harness import storybar as SB
from engine.season.decision import choose as C
from engine.season.queries import person_q as Q
S=os.environ.get('WORLDS','.'); os.makedirs(S,exist_ok=True)
seed,n=int(sys.argv[1]),int(sys.argv[2])
rec=[]
orig=C.score_terms
ANS=('comply','evade / defy')
def wrapped(p,c,fx,memo,odds=None,q=None):
    t=orig(p,c,fx,memo,odds,q)
    if c.verb in ANS and not memo.get(C._ANSWERING):
        who=C.stance_referent(p,c,fx,memo)
        rec.append((cur[0],p.id,c.verb,c.subject,who,t,tuple(Q.regard_parts(p,who,fx))))
    return t
C.score_terms=wrapped
cur=[0]
def save(w,k):
    d={}
    for name in ('persons','fixtures','acts','propositions'):
        try: d[name]=pickle.dumps(getattr(w,name))
        except Exception as e: print('nopickle',name,repr(e)[:200],flush=True)
    with open(f'{S}/w{seed}_{k}.pkl','wb') as f: pickle.dump(d,f)
t0=time.time()
w=SB.drive(seed,0,'off',None)[0]
save(w,0)
print('build',time.time()-t0,len(w.persons),flush=True)
def on(w,s,_n):
    cur[0]+=1
    save(w,cur[0])
    with open(f'{S}/a{seed}.pkl','wb') as f: pickle.dump(rec,f)
    print('season',cur[0],round(time.time()-t0),len(rec),flush=True)
SB.drive(seed,n,'off',None,world=w,on_season=on)
