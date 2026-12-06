import json,collections,heapq
E=json.load(open('p3b_edges.json')); O=json.load(open('p3b_open.json')); M=json.load(open('p3b_meta.json'))
est=M['est']; lane=M['lane']
fill={'B19-mb-field-calibration':13.3,'B47-plan-repair':5.7,'B43-fa-governance-residue':5.3,'B44f-fi-reach':4.9,'B44w-wr-motive':4.1}
for k,v in fill.items(): est[k]=v
def build(drop=()):
    pred=collections.defaultdict(set)
    for e in E:
        if e['src'] in O and e['dst'] in O and (e['src'],e['dst']) not in drop: pred[e['dst']].add(e['src'])
    return pred
def lanes(h): return set(lane[h].split('+'))
def sim(pred,lane_rule=True,cap=None):
    succ=collections.defaultdict(set)
    for d,ps in pred.items():
        for p in ps: succ[p].add(d)
    memo={}
    def rem(n):
        if n in memo: return memo[n]
        memo[n]=est[n]+max([rem(s) for s in succ[n]],default=0); return memo[n]
    done={};start={};t=0;running={}
    busy=collections.defaultdict(lambda:None)
    pending=set(O); maxw=0; widths=[]
    while pending or running:
        ready=[h for h in pending if all(p in done and done[p]<=t for p in pred[h])]
        ready.sort(key=lambda h:-rem(h))
        for h in ready:
            if lane_rule and any(busy[l] for l in lanes(h)): continue
            if cap and len(running)>=cap: continue
            start[h]=t; running[h]=t+est[h]; pending.discard(h)
            if lane_rule:
                for l in lanes(h): busy[l]=h
        widths.append((t,len(running)))
        maxw=max(maxw,len(running))
        if not running: break
        t=min(running.values())
        for h in [h for h,e in running.items() if e<=t]:
            done[h]=t; del running[h]
            if lane_rule:
                for l in lanes(h): busy[l]=None
    return t,maxw,start
pred=build()
for name,kw in [('deps only, no lane rule',dict(lane_rule=False)),('lane rule',dict(lane_rule=True)),('lane rule cap6',dict(lane_rule=True,cap=6))]:
    t,w,st=sim(pred,**kw); print(name,'makespan %.1f h'%t,'max concurrent',w)
print('serial total',sum(est[h] for h in O))
# lane sums
ls=collections.defaultdict(float)
for h in O:
    for l in lanes(h): ls[l]+=est[h]
print('lane serial hours',dict(ls))
t,w,st=sim(pred,lane_rule=True)
print('start times (lane rule):')
for h,s in sorted(st.items(),key=lambda kv:kv[1]): print('  %6.1f %-34s %s %.1f'%(s,h,lane[h],est[h]))
# drop B12c->B25 edge only
for drop in [{('B12c-material-verbs-and-valley','B25-fi-questioning')},
             {('B12c-material-verbs-and-valley','B25-fi-questioning'),('B12c-material-verbs-and-valley','B26-fi-inquiry')},
             {(a,b) for (a,b) in [(e['src'],e['dst']) for e in E] if a=='B12c-material-verbs-and-valley' and b in O and b not in ('B11F1-flow-se','B37-happenings','B37p-wr-kin-and-life')}]:
    p2=build(drop)
    print('drop',[(a[:4],b[:4]) for a,b in drop])
    for kw in (dict(lane_rule=False),dict(lane_rule=True)):
        t,w,_=sim(p2,**kw); print('  ',kw,'makespan %.1f maxw %d'%(t,w))
