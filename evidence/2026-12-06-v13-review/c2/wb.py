import ast,os,collections,re
def refs(files):
    c=collections.Counter()
    for p in files:
        try:t=ast.parse(open(p).read())
        except: continue
        for n in ast.walk(t):
            if isinstance(n,ast.Name): c[n.id]+=1
            elif isinstance(n,ast.Attribute): c[n.attr]+=1
            elif isinstance(n,(ast.ImportFrom,ast.Import)):
                for a in n.names: c[a.name.split('.')[-1]]+=1
            elif isinstance(n,ast.Constant) and isinstance(n.value,str) and re.fullmatch(r'[A-Za-z_]\w*(\.\w+)*',n.value): c[n.value.split('.')[-1]]+=1
    return c
def walk(roots,excl_tests=True):
    out=[]
    for r in roots:
        for d,_,fs in os.walk(r):
            if '__pycache__' in d or '.git' in d: continue
            if excl_tests and '/tests' in d: continue
            for f in fs:
                if f.endswith('.py') and not (excl_tests and f.startswith('test_')): out.append(os.path.join(d,f))
    return out
game=walk(['engine/season','engine/substrate','engine/dice_engine','modules'])
other=walk(['systems','tools','engine/tests','tests','engine/reference'],excl_tests=False)
cg=refs(game); co=refs(other)
# defs in modules, count in-def self-calls not subtracted: use refs excluding own file approx: compute per-file refs
perfile={p:refs([p]) for p in game}
res=[]
for p in game:
    if not p.startswith('modules'): continue
    t=ast.parse(open(p).read())
    for n in t.body:
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and not n.decorator_list and not n.name.startswith('__'):
            outside=cg[n.name]-perfile[p][n.name]  # refs from other game files
            inside=perfile[p][n.name]
            if outside==0 and inside<=0 and co[n.name]>0:
                res.append((p,n.name,n.lineno,n.end_lineno-n.lineno+1,co[n.name]))
res.sort(key=lambda x:-x[3])
print(len(res),sum(r[3] for r in res))
for r in res[:60]: print(r)
