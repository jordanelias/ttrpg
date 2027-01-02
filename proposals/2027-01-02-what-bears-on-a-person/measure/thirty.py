import json,random
from collections import Counter
CL=('self','kin','friend','lord','sworn','post','paper','holding','home','town','charge'); T=Counter()
for s in (1,2,3):
    d=json.load(open(f'w{s}.json')); random.seed(7); R=d['rows']; random.shuffle(R); got=[]
    for g,n in (('harm',5),('demand or duty',4),('place and world',2),('house',3)):
        used=set()
        for r in R:
            if len(used)==n or len(got)==10: break
            if r['group']!=g or r['kind'] in used or (r['tick'],r['day'])>(1,60): continue
            hit={p for p,v in r['hit'].items() if v[1].split(" 's")[0] in CL}
            if hit: used.add(r['kind']); got.append((r,hit))
    for r,h in got:
        T['n']+=1; self={p for p in h if r['hit'][p][1]=='self'}; o=h-self
        for nm,S in(('self',self),('others',o)): T[nm,'tied']+=len(S); T[nm,'knew']+=len(S&set(r['knew'])); T[nm,'first']+=len(S&set(r['first'])); T[nm,'acted']+=len(S&set(r['acted'])); T[nm,'neither']+=len((S&set(r['knew']))-set(r['first'])-set(r['acted']))
        T['strangers knew']+=len(set(r['knew'])-h)
    print(s,[(r['kind'],r['tick'],r['day']) for r,_ in got])
print(T)
