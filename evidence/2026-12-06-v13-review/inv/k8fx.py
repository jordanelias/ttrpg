import sys; sys.path.insert(0,'.')
import lib,json,ast,collections
i=lib.Idx()
p='engine/season/data/fixtures.py'
src=i.src[p]; t=ast.parse(src)
call=None
for node in t.body:
    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','')=='DEFAULT_FIXTURES': call=node.value
kws=call.keywords
print(len(kws))
# value eval
def ev(n):
    try: return ast.literal_eval(n)
    except Exception: return '<expr> '+ast.unparse(n)[:70]
vals={k.arg:(ev(k.value),k.value.lineno) for k in kws}
# usage classification across non-fixtures files
reads=collections.defaultdict(collections.Counter); sets=collections.defaultdict(collections.Counter); other=collections.defaultdict(collections.Counter)
keys=set(vals)
for q,s in i.src.items():
    if q==p: continue
    try: tt=ast.parse(s)
    except: continue
    c=lib.cat(q)
    for node in ast.walk(tt):
        if isinstance(node,ast.Call):
            f=node.func
            nm=getattr(f,'attr',getattr(f,'id',''))
            if nm in('get',) and node.args and isinstance(node.args[0],ast.Constant) and node.args[0].value in keys:
                reads[node.args[0].value][c]+=1
            elif nm in('sweep',) and node.args and isinstance(node.args[0],ast.Constant) and node.args[0].value in keys:
                sets[node.args[0].value][c]+=1
            for k in node.keywords:
                if k.arg in keys and nm in ('Fixtures','sweep_many','with_','replace'): sets[k.arg][c]+=1
        elif isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value in keys:
            other[node.value][c]+=1
# also accessor methods in fixtures.py itself: self.get("x") inside class
inside=collections.Counter()
for node in ast.walk(t):
    if isinstance(node,ast.Call) and getattr(node.func,'attr','')=='get' and node.args and isinstance(node.args[0],ast.Constant) and node.args[0].value in keys:
        inside[node.args[0].value]+=1
rows=[]
for k,(v,ln) in vals.items():
    rows.append(dict(key=k,value=v if not isinstance(v,(dict,list,tuple,set,frozenset)) or len(str(v))<60 else str(v)[:60]+'..',line=ln,reads=dict(reads[k]),sets=dict(sets[k]),other_str=dict(other[k]),inside_reads=inside[k]))
json.dump(rows,open('k8_fixtures.json','w'),indent=1,default=str)
z=[r for r in rows if not r['reads'].get('core') and not r['inside_reads']]
print('zero core get() readers:',len(z))
for r in z: print(r['key'],r['value'],r['reads'],r['other_str'])
