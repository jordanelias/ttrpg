import sys, collections
sys.path.insert(0,'/home/user/ttrpg')
from f3 import *
from modules.mass_battle import orchestration as orch
# (2) faces: wrap _compute_atom_sides
faces=collections.Counter(); reads=collections.Counter()
orig_sides=orch._compute_atom_sides
def w_sides(pairs):
    out=orig_sides(pairs)
    tag={}
    for p in pairs:
        tag[id(p['atom_a'])]='A'; tag[id(p['atom_b'])]='B'
    for k,s in out.items():
        a=tag.get(k)
        if a: reads[a]+=1; faces[(a,len(s))]+=1
    return out
orch._compute_atom_sides=w_sides
# (3) shock flags
shock=collections.Counter(); ticks=collections.Counter()
for name in ('resolve_engagements','resolve_engagements_cascading'):
    orig=getattr(orch,name)
    def mk(orig):
        def f(*a,**k):
            r=orig(*a,**k)
            if getattr(a[0],'_bout',0)==1:
                if r.get('shocked_a'): shock['A']+=1
                if r.get('shocked_b'): shock['B']+=1
            return r
        return f
    setattr(orch,name,mk(orig))
# (1) arcs
arcs={'A':collections.Counter(),'B':collections.Counter()}
orig_pr=orch._pair_reads
def w_pr(p,ua,ub,t):
    out=orig_pr(p,ua,ub,t)
    if getattr(ua,'_bout',0)==1:
        for r in out: arcs['B' if r[0]=='a' else 'A'][r[5]]+=1
    return out
orch._pair_reads=w_pr
N=int(sys.argv[1])
wa,wb=(12,),(2,)*6
for s in range(N): field(wa,wb,s,max_bouts=1,tag='rd')
print(f'N={N} fields, first bout, A = one person w12 (3 units), B = six w2 (6 units)')
print('(1) arcs struck: A',dict(arcs['A']),' B',dict(arcs['B']))
for a in 'AB':
    tot=reads[a]; multi=sum(v for (x,k),v in faces.items() if x==a and k>=2)
    print(f'(2) atom-face reads {a}: total {tot}, with >=2 faces {multi}')
print('(3) ticks with shock flag: ',dict(shock))
