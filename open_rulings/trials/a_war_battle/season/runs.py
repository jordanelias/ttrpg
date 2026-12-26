import sys,time,cloudpickle as pickle,os
sys.path.insert(0,'@WORK@/main')
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness import probes as P
seed=int(sys.argv[1]); n=int(sys.argv[2])
w=build_realm(seed)
d=SeasonDriver(w)
t0=time.process_time()
def dump(k):
    try:
        with open(f'w_s{seed}_t{k}.pkl','wb') as f: pickle.dump(w,f)
    except Exception as e: print('pickle fail',repr(e)[:300],flush=True)
dump(0)
from engine.season.loop.driver import resolvable_verbs
ch=P.chooser(w,verbs=resolvable_verbs())
for s in range(n):
    d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    print(seed,'season',s+1,'cpu',round(time.process_time()-t0),'events',len(w.log),flush=True)
    dump(s+1)
