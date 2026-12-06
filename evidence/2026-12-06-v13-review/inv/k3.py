import sys; sys.path.insert(0,'.')
import lib,groups,yaml,ast,json,collections,re
i=lib.Idx()
w=yaml.safe_load(open(lib.R+'/engine/season/write_matrix.yaml'))
rows=w['rows']
lines=open(lib.R+'/engine/season/write_matrix.yaml').read().splitlines()
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
vw=collections.defaultdict(list)
for v in vs:
    ws=v['writes'] if isinstance(v['writes'],list) else sorted({x for l in v['writes'].values() for x in l})
    for x in ws: vw[x].append(v['verb'])
# direct write sites
sites=[]
for p,s in i.src.items():
    if lib.cat(p) in('test',) : continue
    try:t=ast.parse(s)
    except: continue
    # enclosing function map
    parents={}
    for node in ast.walk(t):
        for ch in ast.iter_child_nodes(node): parents[ch]=node
    def encl(n):
        while n in parents:
            n=parents[n]
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)): return n.name
        return '<module>'
    for node in ast.walk(t):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='write' and any(k.arg in('record_kind','fieldname') for k in node.keywords):
            kw={k.arg:k.value for k in node.keywords}
            def val(x):
                if x is None: return None
                if isinstance(x,ast.Constant): return x.value
                return '<'+ast.unparse(x)[:30]+'>'
            sites.append(dict(file=p,line=node.lineno,fn=encl(node),thing=val(node.args[0]) if node.args else None,record_kind=val(kw.get('record_kind')),fieldname=val(kw.get('fieldname')),driver=val(kw.get('driver')),emits=val(kw.get('emits')),cat=lib.cat(p)))
json.dump(sites,open('k3_sites.json','w'),indent=1)
print(len(sites))
for s in sites: print(s['cat'],s['file'],s['line'],s['fn'],s['record_kind'],s['fieldname'],s['driver'],s['emits'])
