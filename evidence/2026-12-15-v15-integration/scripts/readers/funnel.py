import re,sys
L=open('/tmp/claude-0/s/289966943522/scratchpad/baseline/aperture_2seasons_seeds012.txt').read().split('\n')
rows={}
for i,l in enumerate(L[:480]):
    m=re.match(r'\s{4}(\S[\w /]*?)\s+[R.]\s+elig\s+(\S+)\s+formed\s+(\d+)\s+offered\s+(\d+)\s+att\s+(\d+)\s+ex\s+(\d+)\s+ref\s+(\d+)',l)
    if m: rows[m.group(1).strip()]=tuple(int(x) for x in m.groups()[2:])
print(len(rows))
import yaml
for k,v in rows.items(): print(k,v)
import re
txt=open('/home/user/ttrpg/workplans/valoria_workplan_v15.md').read().split('\n')
sec=txt[191:246]
live_line=[l for l in sec if l.startswith('**LIVE')][0]
live=set(re.findall(r'`([a-z_ /]+)`',live_line.split(':**',1)[1]))-{'accept','carry'}
table={}
for l in sec:
    m=re.match(r'^\| `([a-z_ /]+)` \| ([^|]*)\|',l)
    if m: table[m.group(1)]=m.group(2).strip()
print('---- LIVE with ex==0 at seed0:',[v for v in live if rows[v][3]==0])
print('---- table rows with ex>0 at seed0:',[(v,rows[v]) for v in table if rows[v][3]>0])
print('---- table rows today-text vs seed0 (formed,offered,att,ex,ref)')
for v,t in table.items(): print(f'{v:18} {t:42} {rows[v]}')
