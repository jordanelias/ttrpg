import re,collections
L=open('p_npc_020.txt').read().split('\n')
seen={}
for l in L:
    m=re.match(r'\s+asked (\S+) · (\S+) · about (\S+)(?: · his claim: (.*?))?$',l)
    if m:
        qid,src,about,pred=m.groups()
        p=(pred or '').split(' = ')[0]; k=p.split(':')[0] if p.startswith(('content','stores','card','sitting','present_at','held_by','bond')) else p
        seen.setdefault(qid,(src,k,about,p))
def cls(src,k,about,p):
    if src=='need': return 'own aims (need)'
    if k in ('petition.filed','covenant.offered','war.declared','date.scheduled') : return 'asks him: petitions, offers, sittings, war'
    if k=='content': return 'documents'
    if k in ('dispensation.ignored','dispensation.issued','order.given','compliance.given','compliance.failed','compliance.withheld','compliance.deferred','duty.declined','duty.taken','defiance.failed','plot.declined'): return 'reports on orders and oaths'
    if re.search(r'(refused|failed|fruitless|impossible|unlicensed|unavailable|no_office|deferred|spoiled|unrecognised)$',k): return 'failures/refusals'
    if k in ('stores','stores.changed','condition.band_crossed','rung.razed','rung.founded','work'): return 'land and stores'
    if k in ('exists','bond','bond.formed','held_by'): return 'acquaintance/bond/holder facts'
    if k in ('seen','tenure.closed','tenure.opened','commitment.ended','news.told','news.untold'): return 'observed events and talk'
    return 'other'
C=collections.Counter(cls(*v) for v in seen.values()); print(len(seen),C.most_common())
print(collections.Counter(v[1] for v in seen.values() if cls(*v)=='other'))
d=collections.Counter(v[3] for v in seen.values() if cls(*v)=='documents'); print(d.most_common(6))
