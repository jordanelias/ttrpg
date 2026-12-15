import sys, collections
src=open('edges.py').read().split("edges=[]")[0]
exec(src)
import json
edges=[tuple(e) for e in json.load(open('edges.json'))]
BEFORE=collections.defaultdict(set)
def before(x,ys):
    for y in ys: BEFORE[y].add(x)
def run(moves, label):
    T=dict(track)
    for h,t in moves.items(): T[h]=t
    CHO=['R01.motion','R02.ch','R03.in','R04.c2','R04.c3','R04.c4','R04.c4w','R04.c5','R04.c6','R04.c7','R06.ch','R07.ch']
    B=collections.defaultdict(set)
    def bf(x,ys):
        for y in ys: B[y].add(x)
    bf('R08.in',CHO); bf('R01.readers',['R01.motion','R04.c1','R04.c2d','R04.c3']); bf('R01.motion',['R07.ch','R04.c1'])
    bf('R03.in',['R05.del']); bf('R04.c2',['R04.c4w']); bf('R04.c4',['R04.c4w','R07.ch']); bf('R04.c4w',['R07.ch'])
    bf('R09.mb',['R04.c4']); bf('R04.closer',['R07.ch'])
    # PR-added edges: BR-2 (c3.01 before B51.06 motion); SCPC-1/#687 after S-R08 already; #686 R09.mb ahead of c4
    bf('R04.c3',['R01.motion'])
    G=collections.defaultdict(set); why=collections.defaultdict(list)
    for a,d in edges:
        if a in T and d in T and T[a]!=T[d]:
            G[T[d]].add(T[a]); why[(T[d],T[a])].append(f'{a}->{d}')
    for t,xs in B.items():
        for x in xs: G[x].add(t); why[(x,t)].append('plan pair / PR edge')
    # cycles via SCC (Tarjan)
    idx={}; low={}; st=[]; on=set(); sccs=[]; c=[0]
    def sc(v):
        idx[v]=low[v]=c[0]; c[0]+=1; st.append(v); on.add(v)
        for w in G[v]:
            if w not in idx: sc(w); low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            comp=[]
            while True:
                w=st.pop(); on.discard(w); comp.append(w)
                if w==v: break
            if len(comp)>1: sccs.append(comp)
    for v in list(G): 
        if v not in idx: sc(v)
    print(f'--- {label}: strongly connected track groups (merge order impossible within each):', sccs if sccs else 'NONE')
    for comp in sccs:
        for a in comp:
            for b in comp:
                if (a,b) in why and a!=b: print('   ',a,'before',b,':',', '.join(why[(a,b)][:4]))
    return T
base={}
run(base,'v15 as written + BR-2 edge')
moves={'B51.21':'R01.motion','B38.71':'R01.motion','B51.13':'R01.motion','B51.14':'R01.motion','B41.06':'R04.c1','B37p.01':'R04.c2','B28.03':'R04.c3'}
run(moves,'row moves (B28.03 to c3)')
moves2=dict(moves); del moves2['B28.03']; moves2['B28.02']='R04.c2'; moves2['B98.58']='R04.c2'
run(moves2,'row moves (B28.02 to c2 instead)')
