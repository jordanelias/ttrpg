import json,ast
out=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/c2/census.json'))
# determine kind
import collections
cand=[]
for p,name,ln,sz,rn,rt,sn in out:
    src=open(p).read().splitlines()
    line=src[ln-1]
    isdef=line.lstrip().startswith(('def ','class ','async def ','@'))
    thr=0 if isdef else 1
    if rn<=thr and sn==0 and not name.startswith('__'):
        cand.append((p,name,ln,sz,rt,'def' if isdef else 'assign'))
print(len(cand))
tot=collections.Counter()
for c in sorted(cand,key=lambda x:-x[3]): 
    print(c)
