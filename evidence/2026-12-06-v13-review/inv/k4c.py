import sys; sys.path.insert(0,'.')
import lib,groups,json,ast,collections
i=lib.Idx()
P='engine/season/state/carriers.py'
t=ast.parse(i.src[P])
classes={}
for node in t.body:
    if isinstance(node,ast.ClassDef):
        fs=[]
        for b in node.body:
            if isinstance(b,ast.AnnAssign) and isinstance(b.target,ast.Name):
                fs.append((b.target.id,b.lineno,b.value is not None or False,ast.unparse(b.annotation)[:40]))
        if fs: classes[node.name]=(node.lineno,fs)
# global tallies
loads=collections.defaultdict(collections.Counter); stores=collections.defaultdict(collections.Counter)
kwargs=collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); posctor=collections.defaultdict(collections.Counter); posn=collections.defaultdict(list)
getattr_s=collections.defaultdict(collections.Counter)
for q,s in i.src.items():
    c=lib.cat(q)
    if c=='test': continue
    try: tt=ast.parse(s)
    except: continue
    for node in ast.walk(tt):
        if isinstance(node,ast.Attribute):
            if isinstance(node.ctx,ast.Load): loads[node.attr][c]+=1
            else: stores[node.attr][c]+=1
        elif isinstance(node,ast.AugAssign) and isinstance(node.target,ast.Attribute): stores[node.target.attr][c]+=1
        elif isinstance(node,ast.Call):
            f=node.func; nm=getattr(f,'id',getattr(f,'attr',''))
            if nm in classes:
                for k in node.keywords:
                    if k.arg: kwargs[nm][k.arg][c]+=1
                if node.args:
                    posctor[nm][c]+=len(node.args)
                    posn[nm].append((c,len(node.args)))
            if nm in('replace','_replace','evolve'):
                for k in node.keywords:
                    if k.arg: 
                        for cl in classes: kwargs['<replace>'][k.arg][c]+=1; break
            if nm in('getattr','setattr','hasattr') and len(node.args)>=2 and isinstance(node.args[1],ast.Constant):
                (getattr_s if nm!='setattr' else stores)[node.args[1].value][c]+=1
            if nm=='__setattr__' and len(node.args)>=2 and isinstance(node.args[1],ast.Constant): stores[node.args[1].value][c]+=1
share=collections.Counter(f[0] for cn,(l,fs) in classes.items() for f in fs)
recs=[];n=0
wanted=None
for cn,(cl,fs) in classes.items():
    for idx,(fn,ln,hasdef,ann) in enumerate(fs):
        n+=1
        poswr=sum(1 for c0,k in posn[cn] if k>idx and c0=='core')
        poswrh=sum(1 for c0,k in posn[cn] if k>idx and c0!='core')
        ld=loads[fn]; gt=getattr_s[fn]; st=stores[fn]; kw=kwargs[cn][fn]; kwr=kwargs['<replace>'][fn]
        fl=[]
        rcore=ld.get('core',0)+gt.get('core',0)
        wcore=st.get('core',0)+kw.get('core',0)+kwr.get('core',0)+poswr
        amb=share[fn]-1
        if rcore==0 and ld.get('harness',0)+ld.get('tools',0)+gt.get('harness',0)==0: fl.append('zero-reader'+(f' (name shared by {amb} other carrier fields)' if amb else ''))
        elif rcore==0: fl.append('harness/tools-only reader')
        if wcore==0 and kw.get('harness',0)+st.get('harness',0)+poswrh==0:
            fl.append('zero-writer(no attr-store/kwarg-ctor/replace/setattr in core'+''+')')
        g={'Person':None}.get(cn)
        recs.append(dict(id=f'K4c.{n}',kind=4,group=None,cls=cn,field=fn,name=f'carrier {cn}.{fn}',loc=f'{P}:{ln}',ann=ann,hasdef=hasdef,
           readers={'attr-load(core)':ld.get('core',0),'getattr(core)':gt.get('core',0),'harness':ld.get('harness',0),'tools':ld.get('tools',0)},
           writers={'attr-store(core)':st.get('core',0),'ctor-kwarg(core)':kw.get('core',0),'replace-kw(core)':kwr.get('core',0),'positional-ctor(core)':poswr,'harness':st.get('harness',0)+kw.get('harness',0)+poswrh},flags=fl,shared=amb))
json.dump(recs,open('rec_k4c.json','w'),indent=1)
print(len(recs),collections.Counter(c for c in (r['cls'] for r in recs)))
print(sum(1 for r in recs if any(f.startswith('zero-reader') for f in r['flags'])),sum(1 for r in recs if any(f.startswith('zero-writer') for f in r['flags'])))
for r in recs:
    if r['flags'] and r['cls'] in('Candidate','Claim','Question','Person','Scene','Act','View','Sensation'): print(r['name'],r['flags'])
