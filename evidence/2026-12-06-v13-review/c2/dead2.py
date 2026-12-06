import json,ast
out=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/c2/census.json'))
cache={}
def tree(p):
    if p not in cache: cache[p]=ast.parse(open(p).read())
    return cache[p]
res=[]
for p,name,ln,sz,rn,rt,sn in out:
    if name.startswith('__'): continue
    t=tree(p)
    node=None
    for n in t.body:
        if getattr(n,'lineno',None)==ln or (hasattr(n,'decorator_list') and n.decorator_list and n.decorator_list[0].lineno==ln): node=n
    if node is None: continue
    if isinstance(node,(ast.FunctionDef,ast.ClassDef)):
        if node.decorator_list: continue
        if rn==0 and sn==0: res.append((p,name,node.lineno,sz,rt))
    elif isinstance(node,ast.Assign):
        if rn<=1 and sn==0: res.append((p,name,ln,sz,rt))
print(len(res))
for r in sorted(res): print(r)
