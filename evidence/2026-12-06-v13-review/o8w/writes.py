import ast, os, sys, collections, json
root='engine/season'
res=collections.defaultdict(list)
dyn=[]
for dp,dn,fn in os.walk(root):
    if '__pycache__' in dp or '/tests' in dp: continue
    for f in fn:
        if not f.endswith('.py'): continue
        p=os.path.join(dp,f)
        t=ast.parse(open(p).read())
        for n in ast.walk(t):
            if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='write':
                args=n.args
                kw={k.arg:k.value for k in n.keywords}
                kind=args[3] if len(args)>3 else kw.get('record_kind')
                fld=args[4] if len(args)>4 else kw.get('fieldname')
                def lit(x):
                    if isinstance(x,ast.Constant): return x.value
                    return None
                if kind is None and fld is None: continue
                k,fv=lit(kind),lit(fld)
                if k is None or fv is None:
                    dyn.append(f"{p}:{n.lineno} kind={ast.unparse(kind) if kind else None} field={ast.unparse(fld) if fld else None}")
                else:
                    res[(k,fv)].append(f"{p}:{n.lineno}")
for k,v in sorted(res.items()):
    print(k, len(v), v[:4])
print('DYNAMIC:')
for d in dyn: print(' ',d)
