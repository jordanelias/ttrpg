import re,sys,json
S='/tmp/claude-0/s/442496415335/scratchpad'
def rows(f):
    out=[]; hdr=True
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if not l.startswith('|'): continue
        if re.match(r'^\|[\s:\-|]+\|\s*$',l): continue
        if i+1<len(L) and re.match(r'^\|[\s:\-|]+\|\s*$',L[i+1]): continue
        out.append(l)
    return out
import os
R={}
for f in os.listdir(S+'/harvest'):
    if re.match(r'^[A-Z]\d\.md$',f): R[f[:-3]]=rows(S+'/harvest/'+f)
t=open('workplans/valoria_workplan_v19_part7.md').read()
c=open('evidence/2026-12-27-v19-basis/state/issues/carried.md').read()
items=[]
for sec in ('recorded as fixed (148)','overtaken (72)'):
    b=t.split('### Dropped: '+sec)[1].split('\n### ')[0].split('\n## ')[0]
    for l in b.split('\n'):
        if l.startswith('| ') and not l.startswith('| item'):
            x=[y.strip() for y in l.strip('|').split('|')]
            items.append((sec.split(' (')[0],x[0],'|'.join(x[1:])))
print(len(items)); n=0; out=[]
from collections import defaultdict
by=defaultdict(list)
for sec,k,v in items:
    m=re.match(r'^([A-Z]\d)r?-(\d+)',k)
    if m: by[m.group(1)].append(int(m.group(2)))
OFF={}
for f,ns in by.items():
    sc={o:sum(1 for x in ns if 0<x+o<=len(R[f]) and re.search('FIXED|OVERTAKEN|SUPERSEDED|DONE|CLOSED',R[f][x+o-1])) for o in range(-4,5)}
    OFF[f]=max(sc,key=lambda o:(sc[o],-abs(o))); print(f,len(ns),sc,OFF[f])
for sec,k,v in items:
    m=re.match(r'^([A-Z]\d)r?-(\d+)',k); h=''
    if m and m.group(1) in R and 0<int(m.group(2))+OFF[m.group(1)]<=len(R[m.group(1)]):
        h=R[m.group(1)][int(m.group(2))+OFF[m.group(1)]-1]; n+=1
    lab=k.split(':')[0]
    full=[l for l in c.split('\n') if re.match(r'^[-|]\s*'+re.escape(lab)+r'\b',l)]
    out.append(f"### {k}\nrecorded ({sec}): {v}\nfull note: {' // '.join(full)[:900]}\noriginal row: {h[:1100]}\n")
print('joined',n)
for i in range(0,5): open(f'{S}/carried_{i+1}.md','w').write('\n'.join(out[i*44:(i+1)*44]))
