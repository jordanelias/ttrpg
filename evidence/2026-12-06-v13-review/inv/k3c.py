import sys; sys.path.insert(0,'.')
import lib,json,ast
i=lib.Idx()
recs=json.load(open('rec_k3.json'))
n=len(recs)
p='engine/season/state/gate.py'
for name,line,kd,cls,node in lib.defs_of(p):
    if kd=='method' and not name.split('.')[1].startswith(('mint','opening','close','issued','entity','edge','seat','staged','kinds')) : continue
    base=name.split('.')[-1]
    own,ext=lib.fn_refs(i,p,name)
    fl=lib.fn_flags(p,own,ext)
    # what it reads: world accessors; args
    args=[a.arg for a in node.args.args] if hasattr(node,'args') else []
    n+=1
    recs.append(dict(id=f'K3.{n}',kind=3,group=9,name=('gate-fn ' if kd!='class' else 'gate-class ')+name,loc=f'{p}:{line}',into='args: '+', '.join(args) if args else '',out='',readers={'in-file refs':own,'external':dict(ext)},writers=None,flags=fl))
json.dump(recs,open('rec_k3.json','w'),indent=1)
print(len(recs)); 
for r in recs[50:]:
    if r['flags']: print(r['name'],r['flags'],r['readers'])
