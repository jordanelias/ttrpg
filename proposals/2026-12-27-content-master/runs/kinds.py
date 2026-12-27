"""For every kind of thing people remember at the start of world 0: how many hold it, does anybody's creed or want lean on it, do two people
lean differently, can it be cited as proof, charged, told as news? Control row: a wounding."""
from collections import defaultdict
from engine.season.boot.realm import build_realm
from engine.season.queries import person_q as PQ
from engine.season.state.carriers import Claim
w=build_realm(0); P=[p for i,p in w.persons.items() if i.startswith('p_npc')]
ax={p.id:PQ.projected_axes(p) for p in P}
kinds=defaultdict(list)
for p in P:
    for c in p.ledger: kinds[c.predicate.split(':')[0]+(':'+c.predicate.split(':')[1] if c.predicate.startswith('content') else '')].append((p,c))
ctl=Claim('x',P[0].id,'p_npc_003','arrest.resisted',True,0,'firsthand',100,'own'); kinds['(control) arrest.resisted'].append((P[0],ctl))
ctl2=Claim('x',P[0].id,'p_npc_003','record.forged',True,0,'firsthand',100,'own'); kinds['(control) record.forged'].append((P[0],ctl2))
print(f"{'remembered':34}{'holders':>8}{'lean +':>8}{'lean -':>8}{'none':>6}{'proof':>7}{'news':>6}{'charge':>8}")
for k,v in sorted(kinds.items(),key=lambda x:-len(x[1])):
    c=v[0][1]; L=[round(PQ.deed_valence(ax[p.id],c),4) for p in P]
    ch=PQ.charge_offence([c],c.subject,PQ.cited_said(c))
    print(f"{k[:33]:34}{len({p.id for p,_ in v}):8}{sum(x>0 for x in L):8}{sum(x<0 for x in L):8}{sum(x==0 for x in L):6}{str(PQ.proof_kind(c))[:6]:>7}{str(PQ.is_news(c)):>6}{str(ch[1])[:12] if ch[0] else 'refused':>13}")
