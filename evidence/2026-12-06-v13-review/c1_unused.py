import ast,os,sys
res=[]
for r in ['engine/season','modules']:
  for dp,dn,fn in os.walk(r):
    if '__pycache__' in dp or '/tests' in dp: continue
    for f in fn:
        if not f.endswith('.py') or f=='__init__.py': continue
        p=os.path.join(dp,f); src=open(p).read(); t=ast.parse(src)
        if any(isinstance(n,ast.ImportFrom) and any(a.name=='*' for a in n.names) for n in ast.walk(t)): continue
        imported={}
        for n in t.body:
            if isinstance(n,ast.Import):
                for a in n.names: imported[(a.asname or a.name).split('.')[0]]=n.lineno
            elif isinstance(n,ast.ImportFrom):
                for a in n.names: imported[a.asname or a.name]=n.lineno
        names={n.id for n in ast.walk(t) if isinstance(n,ast.Name)}|{n.value.id for n in ast.walk(t) if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name)}
        # names in __all__ / strings (annotations as strings)
        strs=' '.join(n.value for n in ast.walk(t) if isinstance(n,ast.Constant) and isinstance(n.value,str))
        for k,l in imported.items():
            if k=='annotations': continue
            if k not in names and k not in strs:
                res.append((p,l,k))
print(len(res))
for r in res: print(r)
