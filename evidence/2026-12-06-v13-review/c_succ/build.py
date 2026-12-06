import sys, pickle, time
t=time.time()
from engine.season.boot.realm import build_realm
seed=int(sys.argv[1])
w=build_realm(seed,None)
print('built',time.time()-t, flush=True)
sys.setrecursionlimit(100000)
pickle.dump(w,open(f'/tmp/claude-0/s/820534643000/scratchpad/c_succ/w_{seed}.pkl','wb'))
print('pickled',time.time()-t, w.content_hash() if hasattr(w,'content_hash') else '')
