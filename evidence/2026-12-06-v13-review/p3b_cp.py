import json,re,collections
E=json.load(open('p3b_edges.json')); O=json.load(open('p3b_open.json'))
L=open('x_plan.md').read().split('\n')[62:100]
est={};lane={};npos={}
for l in L:
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[1] in O:
        m=re.search(r'EST: ([\d.]+) h',c[5]); est[c[1]]=float(m.group(1)) if m else None
        lane[c[1]]=c[2]; npos[c[1]]=c[4].split(' ')[0]
for h in O:
    if est.get(h) is None:
        print('no EST',h)
        
pred=collections.defaultdict(set); succ=collections.defaultdict(set)
for e in E:
    if e['src'] in O and e['dst'] in O:
        pred[e['dst']].add(e['src']); succ[e['src']].add(e['dst'])
print('open-open unique edges',sum(len(v) for v in pred.values()))
# longest path (hours) 
order=[];seen=set()
def visit(n):
    if n in seen:return
    seen.add(n)
    for p in pred[n]: visit(p)
    order.append(n)
for n in O: visit(n)
best={};bp={}
for n in order:
    b=0;p=None
    for q in pred[n]:
        if best[q]>b: b=best[q];p=q
    best[n]=b+(est.get(n) or 0); bp[n]=p
end=max(best,key=best.get)
path=[];n=end
while n: path.append(n);n=bp[n]
print('critical path h',best[end]);print(' -> '.join(f"{x.split('-')[0]}({est.get(x)})" for x in reversed(path)))
lvl={}
for n in order: lvl[n]=1+max([lvl[q] for q in pred[n]],default=-1)
bylvl=collections.defaultdict(list)
for n,v in lvl.items(): bylvl[v].append(n)
for v in sorted(bylvl): print('level',v,[ (x.split('-')[0],lane[x]) for x in bylvl[v]])
print('total hours',sum(v or 0 for v in est.values()))
# descendants count
def desc(n,acc):
    for s in succ[n]:
        if s not in acc: acc.add(s); desc(s,acc)
    return acc
dc={n:len(desc(n,set())) for n in O}
print('descendants:',sorted(dc.items(),key=lambda kv:-kv[1])[:15])
json.dump(dict(est=est,lane=lane,npos=npos,lvl=lvl),open('p3b_meta.json','w'))
