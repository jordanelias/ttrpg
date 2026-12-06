import re,collections,json
L=open('x_plan.md').read().split('\n')
# open batches from §1
op=[]
for l in L[62:100]:
    c=[x.strip() for x in l.split('|')]
    if len(c)>3 and c[1].startswith('B') and c[1] not in ('handle',):
        op.append((c[1],c[2]))
open_b={h:ln for h,ln in op}
print(len(open_b),'open batches')
edges=[]
for i,l in enumerate(L[103:500],start=104):
    if not l.startswith('| ') or '->' not in l.split('|')[1]: continue
    c=[x.strip() for x in l.split('|')]
    src,dst=[x.strip() for x in c[1].split('->')]
    m=re.match(r'@([0-9a-f]{7,40})',c[2])
    edges.append(dict(src=src,dst=dst,sha=m.group(1) if m else None,reason=c[2],loc=c[3].strip('`'),level=c[4],xline=i))
print(len(edges),'edges')
json.dump(edges,open('p3b_edges.json','w'),indent=0)
json.dump(open_b,open('p3b_open.json','w'))
srcs=collections.Counter(e['src'] for e in edges)
closed=[s for s in srcs if s not in open_b]
print('sources not open:',len(closed))
print('open-open edges:')
seen=set()
for e in edges:
    if e['src'] in open_b and e['dst'] in open_b:
        k=(e['src'],e['dst'])
        if k in seen: continue
        seen.add(k); print(' ',e['src'],'->',e['dst'],'|',e['sha'],'|',e['loc'],e['level'])
print('dst not open:', sorted(set(e['dst'] for e in edges if e['dst'] not in open_b)))
