import ast,os,collections,hashlib
bodies=collections.defaultdict(list)
for r in ['engine/season','engine/substrate','modules','engine/dice_engine']:
    for d,_,fs in os.walk(r):
        if '/tests' in d or '__pycache__' in d: continue
        for f in fs:
            if not f.endswith('.py'): continue
            p=os.path.join(d,f); t=ast.parse(open(p).read())
            for n in ast.walk(t):
                if isinstance(n,ast.FunctionDef):
                    b=n.body
                    if b and isinstance(b[0],ast.Expr) and isinstance(getattr(b[0],'value',None),ast.Constant): b=b[1:]
                    if not b: continue
                    L=b[-1].end_lineno-b[0].lineno+1
                    if L<5: continue
                    dump=''.join(ast.dump(x,annotate_fields=False) for x in b)
                    # normalise names? keep exact
                    bodies[hashlib.md5(dump.encode()).hexdigest()].append((p,n.name,n.lineno,L))
for h,v in bodies.items():
    if len(v)>1: print(v)
