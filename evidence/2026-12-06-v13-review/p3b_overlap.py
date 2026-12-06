import json,collections,itertools
E=json.load(open('p3b_edges.json')); O=json.load(open('p3b_open.json'))
R=json.load(open('p3b_where.json'))
short=lambda h:h.split('-')[0]
F=collections.defaultdict(set); S=collections.defaultdict(set)
for b,fn,syms,loc in R:
    if b not in O: continue
    F[b].add(fn)
    for s in syms:
        s=s.strip()
        if s and len(s)<60 and ' ' not in s: S[b].add((fn,s))
# pairs
edges=set((e['src'],e['dst']) for e in E if e['src'] in O and e['dst'] in O)
reach=collections.defaultdict(set)
for a,b in edges: reach[a].add(b)
def closure():
    c={a:set(v) for a,v in reach.items()}
    ch=True
    while ch:
        ch=False
        for a in list(c):
            for b in list(c[a]):
                for d in c.get(b,()):
                    if d not in c[a]: c[a].add(d);ch=True
    return c
C=closure()
bs=sorted(O)
print('PAIRS (edge) file overlap / symbol overlap')
cls={}
for a,b in sorted(edges):
    fo=F[a]&F[b]; so=S[a]&S[b]
    cls[(a,b)]=(len(fo),len(so))
print('edge pairs',len(edges))
no=[k for k,v in cls.items() if v[0]==0]
fonly=[k for k,v in cls.items() if v[0]>0 and v[1]==0]
sy=[k for k,v in cls.items() if v[1]>0]
print('edges with NO shared WHERE file:',len(no)); 
for a,b in no: print('   ',short(a),'->',short(b))
print('edges with shared file but no shared symbol:',len(fonly))
print('edges with shared file+symbol:',len(sy))
json.dump({f'{a}>{b}':v for (a,b),v in cls.items()},open('p3b_edgecls.json','w'))
# unordered pairs: no path either way
print('\nINDEPENDENT pairs (no path) and their file overlap:')
ind=[]
for a,b in itertools.combinations(bs,2):
    if b in C.get(a,()) or a in C.get(b,()): continue
    fo=F[a]&F[b]; so=S[a]&S[b]
    ind.append((a,b,len(fo),len(so),sorted(fo)))
print('independent pairs',len(ind),'of',len(bs)*(len(bs)-1)//2)
json.dump(ind,open('p3b_ind.json','w'))

print('\nTRANSITIVE REDUCTION')
red=[]
for a,b in edges:
    # redundant if another path a->..->b of length>=2
    implied=any(b in C.get(m,()) for m in reach[a] if m!=b)
    if not implied: red.append((a,b))
print('edges',len(edges),'after reduction',len(red))
for a,b in sorted(red): print('  ',short(a),'->',short(b),cls[(a,b)])
