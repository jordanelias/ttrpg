"""What a realm book and town books would let people know at the opening, against what they hold. argv: seed"""
import sys; from engine.season.harness import populated as H; from engine.season.queries import person_q as P, world_q as Q
from engine.season.data.rosters import FACTION_BY_PROP
from collections import Counter
w=H.build_realm(int(sys.argv[1])); N=[p for p in w.persons.values() if not p.is_cohort]; town={p.id:Q.home_town(w,p.id) for p in N}
SECRET={'fac_restoration_movement'}
great={p.id for p in N for t in p.tenures if t.kind=='hold' and t.live and (o:=w.offices.get(t.object)) and o.rung and w.rungs[o.rung].kind in('realm','duchy') and 'covert' not in o.id}
kin={(p.id,t.object) for p in N for t in p.tenures if t.kind=='kin' and t.live}
house={p.id:{t.object for t in p.tenures if t.kind=='commit' and t.live and t.object in FACTION_BY_PROP}-SECRET for p in N}
S=Counter(); S['great']=len(great); S['facts']=len(kin)+sum(map(len,house.values()))+len(N)
for p in N:
    sees=lambda x: x in great or (town[x] is not None and town[x]==town[p.id])
    for a,b in kin:
        if p.id in(a,b): continue
        S['kin all']+=1; S['kin by book']+=sees(a) or sees(b)
        if sees(a): S['kin of the near or great']+=1
    for x in N:
        if x is p or len(house[x.id])!=1: continue
        k=P.house_named(p.ledger,x.id) in house[x.id]; S['open houses']+=1; S['house now']+=k; S['house with book']+=k or sees(x.id)
        if sees(x.id): S['near or great']+=1; S['near or great, house now']+=k
op=Counter(c.predicate for p in N for c in p.ledger); S['seat claims']=op['tenure.opened']+op['held_by']; S['all claims']=sum(op.values())
print(dict(S))
