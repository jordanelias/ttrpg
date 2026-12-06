import sys,os,ast,collections
sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/c2')
def prof(p):
    src=open(p).read(); lines=src.splitlines(); t=ast.parse(src)
    doc=set()
    for n in ast.walk(t):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.Module,ast.AsyncFunctionDef)):
            b=n.body
            if b and isinstance(b[0],ast.Expr) and isinstance(getattr(b[0],'value',None),ast.Constant) and isinstance(b[0].value.value,str):
                for i in range(b[0].lineno,b[0].end_lineno+1): doc.add(i)
    com=sum(1 for i,l in enumerate(lines,1) if l.strip().startswith('#') and i not in doc)
    bl=sum(1 for l in lines if not l.strip())
    return len(lines),len(doc),com,bl
agg=collections.defaultdict(lambda:[0,0,0,0])
for r in ['engine/season','engine/substrate','modules']:
    for d,_,fs in os.walk(r):
        for f in fs:
            if not f.endswith('.py'): continue
            p=os.path.join(d,f)
            if '__pycache__' in p: continue
            parts=p.split('/')
            key=('tests' if '/tests/' in p else (parts[0]+'/'+parts[1]+('/'+parts[2] if len(parts)>3 and parts[0]=='engine' and parts[1]=='season' else '')))
            a=agg[key]; x=prof(p)
            for i in range(4): a[i]+=x[i]
tot=[0]*4
for k,v in sorted(agg.items()):
    print(k,v,'prose%%=%.0f'%(100*(v[1]+v[2])/v[0]))
    for i in range(4): tot[i]+=v[i]
print('TOTAL',tot,'prose%%=%.0f'%(100*(tot[1]+tot[2])/tot[0]))
