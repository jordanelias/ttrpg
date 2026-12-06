import sys, pickle, time
sys.path.insert(0,'/home/user/ttrpg')
sys.setrecursionlimit(100000)
from engine.season.boot.realm import build_realm
t=time.time(); w=build_realm(0); print("built %.0fs"%(time.time()-t), flush=True)
print("hash", w.content_hash(), flush=True)
pickle.dump(w, open('/tmp/claude-0/s/820534643000/scratchpad/c_war/realm0.pkl','wb'))
w2=pickle.load(open('/tmp/claude-0/s/820534643000/scratchpad/c_war/realm0.pkl','rb'))
print("reloaded hash equal", w2.content_hash()==w.content_hash(), "%.0fs"%(time.time()-t), flush=True)
