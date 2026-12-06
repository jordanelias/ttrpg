import sys; sys.path.insert(0,'.')
import lib,groups,yaml,ast,os,json,re
i=lib.Idx()
d=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))
# literal role constants (non-docstring) in code
lit={}
for p,s in i.src.items():
    if lib.cat(p) in('test',):continue
    try:t=ast.parse(s)
    except: continue
    docs=set()
    for n in ast.walk(t):
        if isinstance(n,(ast.Module,ast.FunctionDef,ast.ClassDef)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant): docs.add(id(n.body[0].value))
    for n in ast.walk(t):
        if isinstance(n,ast.Constant) and isinstance(n.value,str) and id(n) not in docs:
            lit.setdefault(n.value,[]).append((p,n.lineno))
rows=[]
rg={'social_contest':2,'combat':4,'mass_battle':5,'settlements':6,'fieldwork':3}
for role,row in d['composition_roles'].items():
    mod,fn=row['target'].split(':')
    path=mod.replace('.','/')+'.py'
    line=None
    for n,l,k,c,node in lib.defs_of(path):
        if n==fn: line=l
    if line is None:
        t=ast.parse(open(lib.R+'/'+path).read())
        for node in t.body:
            if isinstance(node,ast.Assign) and any(getattr(x,'id',None)==fn for x in node.targets): line=node.lineno
    # contract row line
    cl=None
    for k,ln in enumerate(open(lib.R+'/references/module_contracts.yaml'),1):
        if ln.startswith('  '+role+':'): cl=k
    sites=[f"{p}:{l}" for p,l in lit.get(role,[]) if lib.cat(p) in('core','harness','tools')]
    # needed_by files
    nb=re.findall(r'`?((?:engine|modules)/[\w/\.]+\.py)',row.get('needed_by',''))
    fnc=i.counts(fn.split('.')[-1],strs=False)
    rows.append(dict(id='',kind=1,group=rg[role.split('.')[0]],name=role,file=f"references/module_contracts.yaml:{cl}",target=f"{path}:{line}",
      entry=row.get('entry','(none)'),verb=row.get('verb',''),kind_v=row.get('kind','callable'),needed_by_files=sorted(set(nb)),
      role_literal_sites=sites,target_fn_refs=dict(fnc),
      ))
json.dump(rows,open('k1_roles.json','w'),indent=1)
for r in rows: print(r['name'],r['entry'],r['verb'],'|lit',len(r['role_literal_sites']),r['role_literal_sites'][:2],'| fnrefs',r['target_fn_refs'])
