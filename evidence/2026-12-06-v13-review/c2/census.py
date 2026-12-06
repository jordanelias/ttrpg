import ast, sys, os, re, collections, json
roots=['engine/season','engine/substrate','modules']
files=[]
for r in roots:
    for d,_,fs in os.walk(r):
        if '__pycache__' in d: continue
        for f in fs:
            if f.endswith('.py'): files.append(os.path.join(d,f))
def istest(p): return '/tests/' in p or os.path.basename(p).startswith('test_')
# all py in repo for reference counting
allpy=[]
for d,_,fs in os.walk('.'):
    if any(x in d for x in ('.git','__pycache__','.designs','.audit','node_modules')): continue
    for f in fs:
        if f.endswith('.py'): allpy.append(os.path.join(d,f)[2:])
defs=[]  # (file, name, line, kind, nlines)
refs_nontest=collections.Counter(); refs_test=collections.Counter()
strs_nontest=collections.Counter()
for p in allpy:
    try: src=open(p).read(); t=ast.parse(src)
    except Exception as e: continue
    test=istest(p)
    c=refs_test if test else refs_nontest
    for n in ast.walk(t):
        if isinstance(n,ast.Name): c[n.id]+=1
        elif isinstance(n,ast.Attribute): c[n.attr]+=1
        elif isinstance(n,(ast.ImportFrom,ast.Import)):
            for a in n.names: c[a.name.split('.')[-1]]+=1
        elif isinstance(n,ast.Constant) and isinstance(n.value,str) and not test:
            if re.fullmatch(r'[A-Za-z_][A-Za-z_0-9.]*',n.value): strs_nontest[n.value.split('.')[-1]]+=1
for p in files:
    if istest(p): continue
    t=ast.parse(open(p).read())
    for n in t.body:
        if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)):
            defs.append((p,n.name,n.lineno,(n.end_lineno-n.lineno+1)))
        elif isinstance(n,ast.Assign):
            for tg in n.targets:
                if isinstance(tg,ast.Name): defs.append((p,tg.id,n.lineno,(n.end_lineno-n.lineno+1)))
out=[]
for p,name,ln,sz in defs:
    # refs include the def itself? defs are not Name nodes (FunctionDef name is str) but Assign targets are Name (Store). subtract assign
    rn=refs_nontest[name]; rt=refs_test[name]; sn=strs_nontest[name]
    out.append((p,name,ln,sz,rn,rt,sn))
json.dump(out,open('/tmp/claude-0/s/820534643000/scratchpad/c2/census.json','w'))
print(len(out))
