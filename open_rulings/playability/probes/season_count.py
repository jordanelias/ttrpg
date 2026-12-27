import collections, sys, time
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver
from engine.season.harness.scenarios import chooser, resolvable_verbs
from modules.combat import fight as F
import engine.season.seam.wrappers.combat as C
dealt=[]; est=collections.Counter(); inputs=[]
orig_entry=F.fight_round
orig_res=C._sampled
def sampled(*a,**k):
    est['calls']+=1; return orig_res(*a,**k)
C._sampled=sampled
orig_so=C.combat_input
def ci(w,claimants,verb,record=None,**k):
    inp=orig_so(w,claimants,verb,record,**k)
    if k.get('mortal_keyed',True): inputs.append((verb,inp))
    return inp
C.combat_input=ci
for seed in (0,1,2):
    inputs.clear(); est.clear()
    w=build_realm(seed); d=SeasonDriver(w)
    t=time.time()
    d.season(chooser(w,verbs=resolvable_verbs()),None,contest_max_depth=w.fixtures.get('contest_max_depth'))
    kinds=collections.Counter(e.kind for e in w.log)
    print('seed',seed,'sec',round(time.time()-t,1),'dealt fights',len(inputs),'estimate samples runs',est['calls'])
    print('  verbs',collections.Counter(v for v,_ in inputs),'terms',collections.Counter(i.terms for _,i in inputs))
    print('  kits',collections.Counter((i.kits[0][0],i.kits[0][2],i.kits[1][0],i.kits[1][2]) for _,i in inputs).most_common(8))
    print('  scores',collections.Counter(i.scores for _,i in inputs).most_common(6))
    print('  events',{k:v for k,v in kinds.items() if k.split('.')[0] in ('fight','capture','accept','person','body','duel','challenge','contest','capability')})
