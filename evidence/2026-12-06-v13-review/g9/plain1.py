import sys, time
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.boot.chooser import chooser
t0=time.time(); w=build_realm(int(sys.argv[1]),None); d=SeasonDriver(w)
ch=chooser(w,verbs=resolvable_verbs())
r=d.season(ch,question=None,contest_max_depth=w.fixtures.get('contest_max_depth'))
print('plain season 0 acts',r['acts'],'events',r['events'],'hash',r['hash'],'resolved',len(d.resolved),'t',round(time.time()-t0,1),flush=True)
