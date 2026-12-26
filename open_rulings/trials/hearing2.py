"""The hearing world with its court set for day 19 of the season played, the matter set down for it, both sides told. Counts who speaks before the ruling."""
import sys,os; sys.path.insert(0,os.environ.get("VTREE","."))
from collections import Counter
from engine.season.harness import probes as P
from engine.season.harness.governance_spine import build_hearing, ACCUSED, ACCUSER, HEARING_VENUE
from engine.season.harness.scenarios import HEARING_VERBS
from engine.season.loop.driver import SeasonDriver
from engine.season.queries import world_q as Q
from engine.season.state.carriers import Claim
a,b,own=int(sys.argv[1]),int(sys.argv[2]),len(sys.argv)>3
C=Counter()
for seed in range(a,b):
    w=build_hearing(seed); pre={x.id for x in w.acts}
    did,d=next(iter(w.dates.items())); d['due_at']=w.tick; d['due_day']=19
    d.pop('fired',None); d.pop('fired_at',None)
    d['called']=tuple(dict.fromkeys((*d['called'],ACCUSED)))
    w.docket[0]['date']=did
    for pid in d['called']:
        p=w.persons[pid]
        if not any(Q._tells_of_sitting(c,did) for c in p.ledger): p.ledger.append(Claim(f"told:{pid}",pid,did,Q.SCHEDULED_KIND,True,0,"firsthand",100,"own"))
    ch=P.chooser(w,verbs=HEARING_VERBS); SeasonDriver(w).season(ch,question=None,contest_max_depth=w.fixtures.get("contest_max_depth"))
    acts=[x for x in w.acts if x.id not in pre and x.verb in('speak','determine')]
    seq=[(x.day,x.actor[3:],x.verb,x.form) for x in acts]
    ends=[(e.day,e.kind) for e in w.log if e.kind in('matter.determined','matter.dismissed','matter.undetermined')]
    said={x.actor for x in acts if x.verb=='speak' and x.form}
    C['mayor (who brought it) speaks']+=('lp_settlement_a' in said); C['magistrate speaks']+=(ACCUSER in said); C['accused speaks']+=(ACCUSED in said); C['ruled']+=bool(ends)
    first=next((x.actor for x in acts if x.verb=='determine' and x.form),None); C['ruled by who brought it']+=(first=='lp_settlement_a')
    if seed-a<8: print(seed,seq[:7],ends)
print(dict(C),'of',b-a)
