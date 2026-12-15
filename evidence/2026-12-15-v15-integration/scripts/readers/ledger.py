import yaml,re
vt=yaml.safe_load(open('engine/season/verb_table.yaml'))['verbs']
names=[r['verb'] for r in vt]
print(len(names))
txt=open('workplans/valoria_workplan_v15.md').read().split('\n')
sec='\n'.join(txt[191:246])
live_line=[l for l in txt[191:246] if l.startswith('**LIVE')][0]
live=set(re.findall(r'`([a-z_ /]+)`',live_line.split(':**',1)[1]))
# split 'evade / defy'
live2=set()
for x in live:
    live2.add(x.strip())
table=set(re.findall(r'^\| `([a-z_ /]+)` \|',sec,re.M))
print('live parsed',len(live2),sorted(live2))
print('table rows',len(table))
nm=set(names)
print('in vt not in ledger:',sorted(nm-live2-table))
print('in ledger not in vt:',sorted((live2|table)-nm))
print('live n',len(live2&nm),'table n',len(table&nm))
print('overlap',sorted(live2&table))
live29=live2-{'accept','carry'}
print(len(live29), len(live29|table), len(live29&table))
print([n for n in names if '/' in n or ' ' in n])
