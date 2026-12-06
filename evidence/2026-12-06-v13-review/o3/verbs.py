import sys; sys.path.insert(0,'.')
import yaml
d=yaml.safe_load(open('engine/season/verb_table.yaml'))
rows=d['verbs'] if isinstance(d,dict) and 'verbs' in d else d
if isinstance(rows,dict): rows=list(rows.values())
want=sys.argv[1].split(',')
for r in rows:
    if not isinstance(r,dict): continue
    if r.get('verb') in want or (want==['PROCEEDS'] and r.get('proceeds')) or (want==['CONTESTS'] and r.get('contests')):
        print('=====',r.get('verb'))
        for k,v in r.items():
            if k.endswith('_note'): continue
            print(f'  {k}: {v}')
