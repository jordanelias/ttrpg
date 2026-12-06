import sys; sys.path.insert(0,'.')
import lib,json,ast,collections,yaml,re
i=lib.Idx()
ros=yaml.safe_load(open(lib.R+'/engine/season/rosters.yaml'))
lines=open(lib.R+'/engine/season/rosters.yaml').read().splitlines()
def keyline(sec,k):
    insec=False
    for n,l in enumerate(lines,1):
        if re.match(r'^%s:'%sec,l): insec=True; continue
        if insec and re.match(r'^[a-z]',l) and not l.startswith(' '): break
        if insec and re.match(r'^  %s:'%re.escape(k),l): return n
rk=list(ros['rosters']); tk=list(ros['tables'])
acc={'roster','roster_map','roster_list','table','table_meta','_roster_rows','roster_rows'}
keys=set(rk)|set(tk)
lit=collections.defaultdict(list)    # key -> [(path,line,func)]
bound=collections.defaultdict(set)   # key -> {(path,constname)}
other=collections.defaultdict(collections.Counter)
for p,s in i.src.items():
    c=lib.cat(p)
    if c=='test': continue
    try:t=ast.parse(s)
    except: continue
    # module-level assigns
    for node in t.body:
        if isinstance(node,(ast.Assign,ast.AnnAssign)):
            val=node.value
            names=[x.id for x in (node.targets if isinstance(node,ast.Assign) else [node.target]) if isinstance(x,ast.Name)]
            for sub in ast.walk(val) if val is not None else []:
                if isinstance(sub,ast.Call) and getattr(sub.func,'id',getattr(sub.func,'attr',''))in acc and sub.args and isinstance(sub.args[0],ast.Constant) and sub.args[0].value in keys:
                    for nm in names: bound[sub.args[0].value].add((p,nm))
    for node in ast.walk(t):
        if isinstance(node,ast.Call) and getattr(node.func,'id',getattr(node.func,'attr',''))in acc and node.args and isinstance(node.args[0],ast.Constant) and node.args[0].value in keys:
            lit[node.args[0].value].append((p,node.lineno,c))
        elif isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value in keys:
            other[node.value][c]+=1
recs=[]
n=0
for sec,klist in (('rosters',rk),('tables',tk)):
    for k in klist:
        n+=1
        v=ros[sec][k]
        size=None
        if isinstance(v,dict):
            vv=v.get('values',v.get('cells',v.get('rows')))
            size=len(vv) if hasattr(vv,'__len__') else None
            opn=v.get('open')
        else: opn=None; size=len(v) if hasattr(v,'__len__') else None
        L=[x for x in lit[k]]
        core=[x for x in L if x[2]=='core']; har=[x for x in L if x[2]=='harness']; tl=[x for x in L if x[2]=='tools']
        # bound constant refs
        brefs={}
        for (p,nm) in bound[k]:
            own,ext=lib.fn_refs(i,p,nm)
            brefs[f'{p.split("/")[-1]}:{nm}']={'in-file':own,'ext':dict(ext)}
        fl=[]
        bound_used=any((r['in-file']>0 or r['ext'].get('core',0)>0 or r['ext'].get('harness',0)>0) for r in brefs.values())
        if not core and not har and not tl and not other[k].get('core') :
            fl.append('zero-reader' if not other[k].get('test') else 'test-only-caller')
        elif core and brefs and not bound_used and len(core)==len(bound[k]) : fl.append('zero-reader(bound constant %s never referenced)'%list(brefs))
        elif not core and (har or tl): fl.append('harness/tools-only')
        recs.append(dict(key=k,section=sec,line=keyline(sec,k),size=size,open=opn,lit_core=[f'{p}:{l}' for p,l,c in core][:6],n_lit_core=len(core),n_lit_harness=len(har),n_lit_tools=len(tl),other_str=dict(other[k]),bound=brefs,flags=fl))
json.dump(recs,open('k8_rosters.json','w'),indent=1)
print(len(recs),collections.Counter(tuple(r['flags']) for r in recs).most_common(8))
for r in recs:
    if r['flags']: print(r['section'],r['key'],r['flags'],r['n_lit_core'],r['n_lit_harness'],r['other_str'],r['bound'])
