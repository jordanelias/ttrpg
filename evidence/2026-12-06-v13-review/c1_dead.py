import ast,os,re,collections,subprocess
roots=['engine/season','modules']
files=[]
for r in roots:
    for dp,dn,fn in os.walk(r):
        if '__pycache__' in dp: continue
        for f in fn:
            if f.endswith('.py'): files.append(os.path.join(dp,f))
# corpus: all .py + yaml/json under repo excluding .designs .audit proposals
corp=[]
for dp,dn,fn in os.walk('.'):
    dn[:]=[d for d in dn if d not in ('.git','.designs','.audit','proposals','__pycache__','node_modules','godot')]
    for f in fn:
        if f.endswith(('.py','.yaml','.yml','.json','.gd')): corp.append(os.path.join(dp,f))
cnt=collections.Counter()
word=re.compile(r'[A-Za-z_][A-Za-z_0-9]*')
for p in corp:
    try: t=open(p,errors='ignore').read()
    except: continue
    for w in word.findall(t): cnt[w]+=1
defs=[]
for p in files:
    if '/tests/' in p: continue
    t=ast.parse(open(p).read())
    for n in t.body:
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)): defs.append((n.name,p,n.lineno,n.end_lineno-n.lineno+1))
        elif isinstance(n,ast.Assign):
            for tg in n.targets:
                if isinstance(tg,ast.Name): defs.append((tg.id,p,n.lineno,n.end_lineno-n.lineno+1))
out=[d for d in defs if cnt[d[0]]==1 and not d[0].startswith('__')]
print(len(defs),len(out))
for d in sorted(out,key=lambda x:-x[3]):
    if "probes.py" not in d[1]: print(d)
