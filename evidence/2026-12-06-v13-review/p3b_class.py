import json,re,collections
from p3b_cite import cites,seg
O=json.load(open('p3b_open.json')); M=json.load(open('p3b_meta.json')); lane=M['lane']
cls=json.load(open('p3b_edgecls.json'))
edges=[tuple(k.split('>')) for k in cls]
E=json.load(open('p3b_edges.json'))
reason={}
for e in E:
    if e['src'] in O and e['dst'] in O: reason[(e['src'],e['dst'])]=e['reason']
# reduction
reach=collections.defaultdict(set)
for a,b in edges: reach[a].add(b)
def clo():
    c={a:set(v) for a,v in reach.items()}
    ch=True
    while ch:
        ch=False
        for a in list(c):
            for b in list(c[a]):
                for d in c.get(b,()):
                    if d not in c[a]: c[a].add(d);ch=True
    return c
C=clo()
red=[(a,b) for a,b in edges if not any(b in C.get(m,()) for m in reach[a] if m!=b)]
sh=lambda h:h.split('-')[0]
def lt(l):
    for k in ('DEPENDS ON','NEEDS','STOPS IF','GATE:','SOURCE','INSTRUCTION','WHERE','TESTS'):
        if k in l[:60] or ('- '+k) in l[:20]: return k
    return 'other'
out=[]
for a,b in sorted(red):
    items,other=cites(b,a)
    kinds=collections.Counter()
    first=None
    for it,ls in items.items():
        for f,i,l in ls:
            kinds[lt(l)]+=1
            if first is None and ('DEPENDS ON' in l or 'NEEDS' in l or 'STOPS IF' in l): first=f'{f}:{i}'
    if first is None and items:
        it=next(iter(items)); f,i,l=items[it][0]; first=f'{f}:{i}'
    same=bool(set(lane[a].split('+'))&set(lane[b].split('+')))
    nf,ns=cls[f'{a}>{b}']
    out.append((sh(a),lane[a],sh(b),lane[b],same,len(items),dict(kinds),nf,ns,first,reason[(a,b)][:90]))
for o in out: print(o)
json.dump(out,open('p3b_red.json','w'))
