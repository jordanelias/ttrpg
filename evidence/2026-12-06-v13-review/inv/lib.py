import ast, os, re, json, collections, yaml, sys
R='/home/user/ttrpg'
SCR='/tmp/claude-0/s/820534643000/scratchpad'
def cat(p):
    if '/tests/' in p or os.path.basename(p).startswith('test_') or p.endswith('conftest.py') or p.startswith('tests/'): return 'test'
    if p.startswith('engine/season/harness/'): return 'harness'
    if p.startswith('tools/'): return 'tools'
    return 'core'
def pyfiles(roots=('engine','modules','systems','tools','tests','godot')):
    out=[]
    for r in roots:
        for dp,dn,fn in os.walk(os.path.join(R,r)):
            dn[:]=[d for d in dn if d not in('__pycache__','.git') and not d.startswith('.')]
            for f in fn:
                if f.endswith('.py'): out.append(os.path.relpath(os.path.join(dp,f),R))
    return sorted(out)
_cache=SCR+'/inv/refidx.json'
class Idx:
    def __init__(self):
        self.names={}   # file -> Counter(name) code refs (Name/Attribute/import alias), excl defs
        self.strs={}    # file -> Counter(string const)
        self.defs={}    # file -> list of (name, lineno, kind, class)
        self.src={}
        for p in pyfiles():
            s=open(os.path.join(R,p),encoding='utf-8',errors='replace').read()
            self.src[p]=s
            try: t=ast.parse(s)
            except Exception as e: continue
            n=collections.Counter(); st=collections.Counter(); d=[]
            for node in ast.walk(t):
                if isinstance(node,ast.Name): n[node.id]+=1
                elif isinstance(node,ast.Attribute): n[node.attr]+=1
                elif isinstance(node,(ast.ImportFrom,)):
                    for a in node.names: n[a.name]+=1
                elif isinstance(node,ast.Import):
                    for a in node.names: n[a.name.split('.')[-1]]+=1
                elif isinstance(node,ast.Constant) and isinstance(node.value,str):
                    v=node.value
                    if len(v)<80: st[v]+=1
                    # dotted-path strings like 'mod:func'
                    if ':' in v and len(v)<120:
                        for part in re.split(r'[:.]',v): 
                            if part: st['~'+part]+=1
            self.names[p]=n; self.strs[p]=st
    def counts(self,name,strs=True):
        c=collections.Counter(); 
        for p,n in self.names.items():
            k=n.get(name,0)
            if strs: k+=self.strs[p].get(name,0)+self.strs[p].get('~'+name,0)
            if k: c[cat(p)]+=k
        return c
    def where(self,name,catg=None,strs=True,limit=6):
        out=[]
        for p,n in self.names.items():
            if catg and cat(p)!=catg: continue
            k=n.get(name,0)+(self.strs[p].get(name,0)+self.strs[p].get('~'+name,0) if strs else 0)
            if k: out.append((p,k))
        return out
def defs_of(path):
    s=open(os.path.join(R,path),encoding='utf-8').read()
    t=ast.parse(s); out=[]
    for node in t.body:
        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)): out.append((node.name,node.lineno,'def',None,node))
        elif isinstance(node,ast.ClassDef):
            out.append((node.name,node.lineno,'class',None,node))
            for b in node.body:
                if isinstance(b,(ast.FunctionDef,)): out.append((node.name+'.'+b.name,b.lineno,'method',node.name,b))
    return out

def fn_refs(idx,path,name,strs=False):
    """refs of simple name; split own-file vs other by category"""
    base=name.split('.')[-1]
    own=idx.names[path].get(base,0)+(idx.strs[path].get(base,0) if strs else 0)
    ext=collections.Counter()
    for p,n in idx.names.items():
        if p==path: continue
        k=n.get(base,0)+(idx.strs[p].get(base,0) if strs else 0)
        if k: ext[cat(p)]+=k
    return own,ext
def fn_flags(path,own,ext,node=None):
    c=cat(path); fl=[]
    core=ext.get('core',0)+(own if c=='core' else 0)
    harn=ext.get('harness',0)+(own if c=='harness' else 0)
    tools=ext.get('tools',0)
    test=ext.get('test',0)
    if core+harn+tools+test==0: fl.append('zero-reader(by name)' + ('; decorator-registered' if node is not None and getattr(node,'decorator_list',None) else ''))
    elif core+harn+tools==0 and test>0: fl.append('test-only-caller')
    elif core==0 and (harn+tools)>0: fl.append('harness/tools-only')
    return fl

EVK=set(json.load(open(SCR+'/inv/event_kinds.json')))
def analyze(node, fixnames=None):
    """mechanical read/write extraction for one function node"""
    fx=set(); ros=set(); caps=set(); calls=set(); attr_st=set(); kinds=set(); wcalls=set(); meth=set(); writes_kw=set(); strs=set()
    a0=[a.arg for a in node.args.args]
    for n in ast.walk(node):
        if isinstance(n,ast.Call):
            f=n.func
            nm=getattr(f,'attr',getattr(f,'id',None))
            if nm=='get' and n.args and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,str):
                recv=ast.unparse(f.value) if isinstance(f,ast.Attribute) else ''
                if recv in('fx','fixtures','self.fixtures','w.fixtures','world.fixtures','host.fixtures','self._fx','_fx','f') or recv.endswith('fixtures') or recv.endswith('.fx'):
                    fx.add(n.args[0].value)
            if nm in('roster','roster_list','roster_map','table','table_meta') and n.args and isinstance(n.args[0],ast.Constant): ros.add(f"{nm}({n.args[0].value})")
            if nm in('write','add_tenure','remove_person','stage','_grant_remit','Change','Subject','mint'): wcalls.add(nm)
            if nm in('append','add','update','pop','remove','setdefault','__setitem__','clear','extend'): meth.add(nm)
            if nm: calls.add(nm)
            if nm in('Event','Claim','Candidate','Question','Act','Change','Subject','Record','Tenure','Proposition','Scene'): calls.add('<'+nm+'>')
        elif isinstance(n,(ast.Assign,ast.AugAssign,ast.AnnAssign)):
            tg=n.targets if isinstance(n,ast.Assign) else [n.target]
            for t in tg:
                for tt in ast.walk(t):
                    if isinstance(tt,ast.Attribute) and isinstance(tt.ctx,ast.Store): attr_st.add(tt.attr)
        elif isinstance(n,ast.Constant) and isinstance(n.value,str):
            if n.value in EVK: kinds.add(n.value)
        elif isinstance(n,ast.Name) and n.id.isupper() and len(n.id)>2: caps.add(n.id)
    return dict(args=a0,fx=sorted(fx),rosters=sorted(ros),consts=sorted(caps)[:12],calls=sorted(calls),attr_stores=sorted(attr_st),event_kinds=sorted(kinds),wcalls=sorted(wcalls),meth=sorted(meth))

class Graph:
    def __init__(self,idx):
        self.defs=collections.defaultdict(list)   # simple name -> [(path,line,node)]
        self.info={}
        for p in idx.src:
            if cat(p)!='core' or not p.startswith('engine/season/'): continue
            try: t=ast.parse(idx.src[p])
            except: continue
            for node in ast.walk(t):
                if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
                    self.defs[node.name].append((p,node.lineno,node))
    def resolve(self,name,frm):
        c=self.defs.get(name,[])
        same=[d for d in c if d[0]==frm]
        if same: return same[0]
        if len(c)==1: return c[0]
        return None
    def closure(self,path,node,depth=3):
        seen={}; stack=[(path,node,0)]; fx=set(); ros=set(); kinds=set(); qcalls=set(); stores=set(); w=set()
        visited=set()
        while stack:
            p,n,d=stack.pop()
            if id(n) in visited: continue
            visited.add(id(n))
            a=analyze(n)
            fx|=set(a['fx']); ros|=set(a['rosters']); kinds|=set(a['event_kinds']); stores|=set(a['attr_stores']); w|=set(a['wcalls'])
            for cn in a['calls']:
                r=self.resolve(cn,p)
                if r is None: continue
                if '/queries/' in r[0] or '/state/' in r[0]: qcalls.add(f"{r[0].split('/')[-1][:-3]}.{cn}")
                if d<depth and r[2] is not n and ('/decision/' in r[0] or '/queries/' in r[0] or '/data/' in r[0] or '/loop/' in r[0] or '/state/' in r[0] or '/seam/' in r[0]): stack.append((r[0],r[2],d+1))
        return dict(fx=sorted(fx),rosters=sorted(ros),kinds=sorted(kinds),queries=sorted(qcalls),stores=sorted(stores),w=sorted(w))

def analyze_eff(node):
    a=analyze(node)
    wattrs=set(); subj=set(); opers=set()
    for n in ast.walk(node):
        if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id in('w','world','self') and isinstance(n.ctx,ast.Load): wattrs.add(n.attr)
        if isinstance(n,ast.Call):
            f=n.func
            if isinstance(f,ast.Attribute) and isinstance(f.value,ast.Name) and f.value.id=='Subject':
                strs=[x.value for x in n.args if isinstance(x,ast.Constant) and isinstance(x.value,str)]
                subj.add(f"{f.attr}({','.join(strs)})")
            if getattr(f,'id','')=='_operand' and len(n.args)>=2 and isinstance(n.args[1],ast.Constant): opers.add(n.args[1].value)
    a['world_attrs']=sorted(wattrs); a['subjects']=sorted(subj); a['operands']=sorted(opers)
    return a
