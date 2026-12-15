import re,sys
L=open('/tmp/claude-0/s/289966943522/scratchpad/baseline/aperture_2seasons_seeds012.txt').read().split('\n')
blocks=[];cur=None
for i,l in enumerate(L):
    m=re.match(r'^(REALM|SPINE) — seed (\d+)',l)
    if m: cur=(m.group(1),int(m.group(2)),{}); blocks.append(cur)
    if cur:
        m=re.match(r'\s{4}(\S[\w /]*?)\s+[R.]\s+elig\s+(\S+)\s+formed\s+(\d+)\s+offered\s+(\d+)\s+att\s+(\d+)\s+ex\s+(\d+)\s+ref\s+(\d+)',l)
        if m: cur[2][m.group(1).strip()]=tuple(int(x) for x in m.groups()[2:])
import json
for k,s,r in blocks: print(k,s,len(r))
real={s:r for k,s,r in blocks if k=='REALM'}
json.dump(real,open('/tmp/claude-0/s/289966943522/scratchpad/scratch/realm_funnel.json','w'))
