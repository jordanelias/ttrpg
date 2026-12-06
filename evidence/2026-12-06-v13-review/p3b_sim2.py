import json,collections
exec(open('p3b_sim.py').read().split("pred=build()")[0])
red=json.load(open('p3b_red.json'))
full={h:h for h in O}; byshort={h.split('-')[0]:h for h in O}
def pr(edges):
    p=collections.defaultdict(set)
    for a,b in edges: p[b].add(a)
    return p
alle=[(a,b) for a,b in [(e['src'],e['dst']) for e in E] if a in O and b in O]
last={'B98-dials','B99-nine-retake'}
# 1 no edges at all except B98,B99 last
e0=[(a,b) for a in O for b in last if a not in last and a!=b]+[('B98-dials','B99-nine-retake')]
for name,ed in [('all gates',alle),('lane rule only (+B98/B99 last)',e0)]:
    for lr in (True,False):
        t,w,st=sim(pr(ed),lane_rule=lr); print(name,'lane_rule',lr,'makespan %.1f maxwidth %d'%(t,w))
# remove edges per class
def keep(edge_filter):
    return [(a,b) for a,b in alle if edge_filter(a,b)]
sameLane=lambda a,b: bool(lanes(a)&lanes(b))
# drop cross-lane edges with no citing item (NO-CITE)
nocite={(byshort[o[0]],byshort[o[2]]) for o in red if o[5]==0 and o[2] not in ('B98','B99')}
narrow={(byshort[o[0]],byshort[o[2]]) for o in red if 0<o[5]<=2 and o[2] not in ('B98','B99')}
print('nocite',[(a[:4],b[:4]) for a,b in nocite]); print('narrow',[(a[:4],b[:4]) for a,b in narrow])
for name,drop in [('drop NO-CITE reduced edges',nocite),('drop NO-CITE + narrow(<=2 items) reduced edges',nocite|narrow)]:
    ed=[e for e in alle if e not in drop]
    for lr in (True,False):
        t,w,st=sim(pr(ed),lane_rule=lr); print(name,'lane_rule',lr,'makespan %.1f maxwidth %d'%(t,w))
print('--- targeted drops')
S=lambda x:[h for h in O if h.startswith(x)][0]
def trial(name,drops):
    ed=[e for e in alle if e not in {(S(a),S(b)) for a,b in drops}]
    out=[]
    for lr in (True,False):
        t,w,st=sim(pr(ed),lane_rule=lr); out.append('lane=%s makespan %.1f w%d'%(lr,t,w))
    print(name,'|',' | '.join(out))
trial('drop B12c->B25',[('B12c','B25')])
trial('drop B20->B32',[('B20','B32')])
trial('drop B12c->B25 + B20->B32',[('B12c','B25'),('B20','B32')])
trial('drop B12c->B25 + B20->B32 + B25->B32',[('B12c','B25'),('B20','B32'),('B25','B32')])
trial('drop B12c->B25,B20->B32,B25->B32,B24a->B32 (all 4 non-true into B32)',[('B12c','B25'),('B20','B32'),('B25','B32'),('B24a','B32')])
trial('drop 3 merge-order edges v13 names (B43->B28,B43->B35,B42->B31 keep)',[('B43','B28'),('B43','B35')])
# what limits B32 start: print preds
print('--- sensitivity: tail entry edges')
trial('drop B32->B35 (bound for a B35 split: 6 of 31 items cite B32)',[('B32','B35')])
trial('drop B32->B35 + B12c->B25 + B20->B32',[('B32','B35'),('B12c','B25'),('B20','B32')])
trial('drop B32->B35 only, then what binds? also drop B25->B28 B27->B28 (n/a)',[('B32','B35'),('B36','B38')])
