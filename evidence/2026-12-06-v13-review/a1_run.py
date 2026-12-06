import sys, pickle
from collections import Counter
from engine.season.boot.realm import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.harness import probes as P
seed=int(sys.argv[1]); n=int(sys.argv[2])
w=build_realm(seed, None)
d=SeasonDriver(w)
ch=P.chooser(w, verbs=resolvable_verbs())
per=[]
for i in range(n):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    per.append(Counter(e.kind for e in w.log))
print('seed',seed,'seasons',n,'events',len(w.log),'acts',len(d.resolved))
verbs=Counter(a.verb for a in d.resolved); print('RESOLVED VERBS',dict(verbs.most_common()))
kinds=Counter(e.kind for e in w.log)
import re
gov=re.compile(r'dispens|compli|tenure|succes|office|remit|appoint|revok|resist|duty|covenant|war|petition|goal|pursuit|strife|tension|refus|confer|establish|usurp|claim|revol|insurg|faction|legit|ignored|withheld|scruple|vacan',re.I)
print('GOV KINDS',{k:v for k,v in sorted(kinds.items()) if gov.search(k)})
print('ALL KIND COUNT',len(kinds))
pickle.dump((w,d),open(f'{sys.argv[3]}','wb')) if len(sys.argv)>3 else None
