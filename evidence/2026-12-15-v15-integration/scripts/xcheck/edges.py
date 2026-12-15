import re, json, glob, collections, itertools
rows=json.load(open('placed_raw.json')); H=json.load(open('census.json'))
track={}; slice_of={}
for h,sl,tr,ln,raw in rows:
    track[h]=tr; slice_of[h]=sl
for h in ('B44.08','B47.01','B45.03'): track[h]='T0'; slice_of[h]='T0'
track['B44.R2']='c2'; slice_of['B44.R2']='S-R04'
# normalise track names with slice prefix
SLT={('S-R01','readers'):'R01.readers',('S-R01','motion'):'R01.motion',('S-R05','del'):'R05.del',('S-R05','thread'):'R05.thread',
 ('S-R07','ch'):'R07.ch',('S-R07','fi'):'R07.fi',('S-R09','engine'):'R09.engine',('S-R09','mb'):'R09.mb',('S-R09','kernel'):'R09.kernel'}
for h in list(track):
    t=track[h]; sl=slice_of[h]
    if (sl,t) in SLT: track[h]=SLT[(sl,t)]
    elif sl=='S-R04' and t.startswith('c'): track[h]='R04.'+t
    elif t=='closer': track[h]={'S-R04':'R04.closer','S-R07':'R07.ch'}.get(sl,t)
    elif sl=='S-R08': track[h]='R08.in'
placed={h for h in track if h.startswith('B')}
FILES={}
for f in glob.glob('v14/*.md'):
    L=open(f).read().split('\n')
    idx=[(i,re.match(r'#{3,4} (B\d+[A-Za-z]*\d*[A-Za-z]?\.[0-9A-Za-z]+)\b',l).group(1)) for i,l in enumerate(L) if re.match(r'#{3,4} (B\d+[A-Za-z]*\d*[A-Za-z]?\.[0-9A-Za-z]+)\b',l)]
    for k,(i,h) in enumerate(idx):
        j = idx[k+1][0] if k+1<len(idx) else len(L)
        # stop at next heading of any level >=2
        end=j
        for q in range(i+1,j):
            if re.match(r'#{1,3} ',L[q]): end=q;break
        FILES[h]=(f.split('/')[-1], L[i:end])
HP=r'B\d+[A-Za-z]*\d*[A-Za-z]?'
def handles_in(text):
    out=[]
    for m in re.finditer(r'(%s)\.(\w+)((?:\s*(?:/|,|and|to)\s*\.\w+)*)'%HP, text):
        pre,first,rest=m.group(1),m.group(2),m.group(3)
        seq=[first]
        for t in re.finditer(r'(/|,|and|to)\s*\.(\w+)',rest):
            if t.group(1)=='to' and seq[-1].isdigit() and t.group(2).isdigit():
                a,b=int(seq[-1]),int(t.group(2)); w=len(t.group(2))
                seq += [f'{n:0{w}d}' for n in range(a+1,b+1)]
            else: seq.append(t.group(2))
        out += [f'{pre}.{s}' for s in seq]
    return out
edges=[]
for h in sorted(placed):
    if h not in FILES: continue
    f,body=FILES[h]
    dep=[l for l in body if re.match(r'-\s*DEPENDS ON',l)]
    txt=' '.join(dep)
    # drop "EXISTS-IN-TREE ..." clause
    txt=re.split(r'EXISTS-IN-TREE',txt)[0]
    for d in set(handles_in(txt)):
        if d!=h: edges.append((h,d))
json.dump(edges,open('edges.json','w'))
print(len(edges),'edges from',len({e[0] for e in edges}),'placed positions')
# classification
BEFORE=collections.defaultdict(set)  # BEFORE[a] = tracks that merge before a (direct)
def before(x,ys):
    for y in ys: BEFORE[y].add(x)
CHO=['R01.motion','R02.ch','R03.in','R04.c2','R04.c3','R04.c4','R04.c4w','R04.c5','R04.c6','R04.c7','R06.ch','R07.ch']
before('T0',[t for t in set(track.values()) if t!='T0'])
before('R08.in',CHO)
before('R01.readers',['R01.motion','R04.c1','R04.c2d','R04.c3'])
before('R01.motion',['R07.ch','R04.c1'])
before('R03.in',['R05.del']); before('R04.c2',['R04.c4w']); before('R04.c4',['R04.c4w','R07.ch']); before('R04.c4w',['R07.ch'])
before('R09.mb',['R04.c4']); before('R04.closer',['R07.ch'])
def prior(t,seen=None):
    seen=seen or set(); 
    for x in BEFORE[t]:
        if x not in seen: seen.add(x); prior(x,seen)
    return seen
cls=collections.defaultdict(list)
for a,d in edges:
    ta=track[a]
    if d in placed:
        td=track[d]
        if td==ta: cls['placed same track'].append((a,d,ta,td))
        elif td in prior(ta) or td=='T0': cls['placed, other track, order enforced'].append((a,d,ta,td))
        else: cls['placed, other track, ORDER NOT ENFORCED'].append((a,d,ta,td))
    elif d in H: cls['target is an OPEN v14 row NOT PLACED in v15 (deferred or cut)'].append((a,d,ta,'-'))
    else: cls['target closed/absent from v14 open census'].append((a,d,ta,'-'))
for k,v in cls.items(): print(f'{len(v):4}  {k}')
json.dump({k:v for k,v in cls.items()},open('edge_classes.json','w'),indent=0)

# ---- track-level cycle detection: constraint D-track before A-track from every cross-track edge + enforced pairs
G=collections.defaultdict(set); why=collections.defaultdict(list)
for a,d in edges:
    if a in placed and d in placed and track[a]!=track[d]:
        G[track[d]].add(track[a]); why[(track[d],track[a])].append(f'{a}->{d}')
for t,xs in BEFORE.items():
    for x in xs:
        if x!='T0': G[x].add(t); why[(x,t)].append('plan §1.4.9 pair')
# slice closes: S-R05 closes last, S-R07 closes after S-R04 close; COUNT after all
import sys
sys.setrecursionlimit(10000)
cyc=set()
def dfs(u,path,seen):
    for v in G[u]:
        if v in path:
            c=tuple(path[path.index(v):]+[v]); cyc.add(tuple(sorted(set(c))) ); 
            cycles.append(c); continue
        if v in seen: continue
        seen.add(v); dfs(v,path+[v],seen)
cycles=[]
for s in list(G): dfs(s,[s],{s})
uniq={}
for c in cycles:
    k=frozenset(c); 
    if k not in uniq or len(c)<len(uniq[k]): uniq[k]=c
print('\ntrack-level ordering cycles (merge-order constraints that cannot all hold):')
for k,c in sorted(uniq.items(), key=lambda kv: len(kv[1]))[:15]:
    print('  ',' -> '.join(c))
    for a,b in zip(c,c[1:]): print('       ',a,'before',b,':',', '.join(why[(a,b)][:3]))
