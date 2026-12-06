import re,glob,json,subprocess,os,sys
W='workplans/'
order=['26','26_cont','27','27_cont','28','28_cont','29','29_cont','30','30_cont','31','31_cont','32','32_cont','33','33_cont','34','34_cont','35','35_cont','36','36_cont']
files=[W+f'valoria_master_workplan_v12_part{o}.md' for o in order]
tracked=set(subprocess.check_output(['git','ls-files']).decode().split('\n'))
cur=None; secs=[]
for f in files:
    lines=open(f).read().split('\n')
    for i,l in enumerate(lines):
        m=re.match(r'## Batch (B[0-9A-Za-z]+(?:-[a-z0-9-]+)?)',l)
        if m: cur=m.group(1)
        if l.startswith('### '):
            h=re.match(r'### (B[0-9A-Za-z]+\.[0-9a-zA-Z]+)\b(.*)',l)
            secs.append({'batch':cur,'file':f,'line':i+1,'head':l,'pos':h.group(1) if h else None,'body':[]})
        elif secs and secs[-1]['file']==f and not l.startswith('## '):
            secs[-1]['body'].append(l)
        elif l.startswith('## ') and secs and secs[-1]['file']==f:
            secs[-1]['body'].append('')  # end handled lazily
json.dump(secs,open('/tmp/claude-0/s/820534643000/scratchpad/p3a1w/secs.json','w'))
from collections import Counter
c=Counter((s['batch'],s['pos'] is not None) for s in secs)
for k,v in sorted(c.items(),key=lambda x:str(x)):print(k,v)
