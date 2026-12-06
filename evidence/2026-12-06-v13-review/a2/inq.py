import sys
sys.path.insert(0,'/home/user/ttrpg')
from collections import Counter
from engine.season.tests.test_fi03_trail import trail_world, chooser_research, research, forged_claims, found_seen, INVESTIGATOR, FORGER, ABOUT, SWEEP
from engine.season.data.matrix import Step, WriteClass
from engine.season.loop.driver import mint_token
from engine.season.data.rosters import FINDING_TERMS
print('finding_terms', {k:v for k,v in FINDING_TERMS.items()})
res=Counter(); landed=Counter(); evs=Counter()
play=None
for n in range(SWEEP):
    w,d,rid=trail_world()
    cand=chooser_research(w,rid)
    w.step=Step.RESOLVE
    before=len(w.persons[INVESTIGATOR].ledger)
    out=d.resolve(mint_token(w,WriteClass.ACTS),[research(n,cand)],contest_max_depth=w.fixtures.get("contest_max_depth"))
    w.log.extend(out)
    deg=out[0].degree if out else None
    res[(out[0].kind if out else None,deg)]+=1
    # witness
    try:
        w.step=Step.WITNESS
        d.witness(mint_token(w,WriteClass.WITNESS),out)
    except Exception as e:
        evs['witness-exc '+type(e).__name__+str(e)[:80]]+=1
    fc=forged_claims(w,INVESTIGATOR); fs=found_seen(w,INVESTIGATOR,rid)
    landed[(deg, bool(fc), bool(fs), len(w.persons[INVESTIGATOR].ledger)-before)]+=1
    if deg=='Overwhelming' and play is None:
        play=[(e.kind,e.degree,e.causes) for e in w.log]
for k,v in sorted(res.items(),key=str): print(k,v)
print('--- (degree, holds forged-claim, holds seen-claim, new ledger entries): n')
for k,v in sorted(landed.items(),key=str): print(k,v)
print(evs)
print('play-back events (Overwhelming run):',play)
