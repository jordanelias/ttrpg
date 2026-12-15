import re,yaml,sys,json
t=open('workplans/valoria_workplan_v15.md').read().split('\n')
sec=t[191:250]
live_line=[l for l in sec if l.startswith('**LIVE (')][0]
live_raw=re.findall(r'`([a-z_]+(?: / [a-z_]+)?)`',live_line)
live=[]
for x in live_raw:
    live+= [y.strip() for y in x.split('/')]
# remove names appearing only inside parentheses
paren=re.findall(r'\(([^)]*)\)',live_line)
inparen=set()
for p in paren:
    inparen|=set(re.findall(r'`([a-z_]+)`',p))
live_clean=[v for v in live if v not in inparen]
rows=[]
for l in sec:
    m=re.match(r'\| `([a-z_]+)` \| (.*?) \| (.*?) \| (.*?) \|$',l)
    if m: rows.append((m.group(1),m.group(2),m.group(3)))
d=yaml.safe_load(open('engine/season/verb_table.yaml'))
names=[v['verb'] for v in d['verbs']]
print('table rows',len(names),len(set(names)))
print('LIVE raw',len(live), live)
print('LIVE clean',len(live_clean), 'inparen live',[v for v in live if v in inparen])
print('ledger rows',len(rows))
S=set(names); L=set(live_clean); R=set(r[0] for r in rows)
print('live not in table',L-S,'ledger not in table',R-S,'table not in live or ledger',S-L-R,'overlap',L&R)
print('union',len(L|R))
json.dump({'names':names,'live':sorted(L),'rows':rows},open('/tmp/claude-0/s/289966943522/scratchpad/verify/scratch/V07/ledger.json','w'))
