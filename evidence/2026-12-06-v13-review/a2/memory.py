import sys, json
from collections import Counter
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.harness import probes as P
from engine.season.harness.populated import build_realm
from engine.season.loop.driver import SeasonDriver, resolvable_verbs
from engine.season.queries.person_q import regard_parts
seed=int(sys.argv[1]); out=sys.argv[2]
w=build_realm(seed)
def snapshot():
    c=Counter(); mags=[]
    for p in w.persons.values():
        subs={x.subject for x in p.ledger if x.subject in w.persons and x.subject!=p.id}
        for s in subs:
            rp=regard_parts(p,s,w.fixtures)
            c['pairs']+=1
            if rp.stored: c['stored_nonzero']+=1
            if rp.judged: c['judged_nonzero']+=1
            if rp.told: c['told_nonzero']+=1
            if rp.heritage: c['heritage_nonzero']+=1
            tot=rp.stored+rp.judged+rp.told+rp.heritage
            if tot: mags.append(round(tot,2))
    return dict(c), sorted(mags)[:5], sorted(mags)[-5:]
res={'before':snapshot()}
d=SeasonDriver(w); ch=P.chooser(w, verbs=resolvable_verbs())
for s in range(2):
    d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
res['after']=snapshot()
# victims of forge/conceal/raze/seize/arrest/fight acts: regard of actor
bad=Counter()
for a in d.resolved:
    if a.verb in ('forge','sabotage','raze','seize','arrest','fight','capture','conceal','lie'):
        subj=(a.payload or {}).get('subject')
        tgt=None
        if subj in w.persons: tgt=subj
        elif subj in w.records: tgt=getattr(w.records[subj],'subject',None)
        if tgt in w.persons and tgt!=a.actor:
            rp=regard_parts(w.persons[tgt],a.actor,w.fixtures)
            tot=rp.stored+rp.judged+rp.told+rp.heritage
            bad[(a.verb, 'neg' if tot<0 else 'zero' if tot==0 else 'pos')]+=1
res['hostile_act_victim_regard_of_actor']={str(k):v for k,v in bad.items()}
res['hostile_acts']=dict(Counter(a.verb for a in d.resolved if a.verb in ('forge','sabotage','raze','seize','arrest','fight','capture','conceal','lie')))
json.dump(res,open(out,'w'),indent=1)
print('done')
