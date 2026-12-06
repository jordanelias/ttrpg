import sys; sys.path.insert(0,'.')
import lib,json,yaml,collections,re,glob
i=lib.Idx()
files=['offices','arrangements','goals','tensions','cohorts','npcs','venues','governance_spine']
# file -> loader constant names in data/files.py
ftxt=open(lib.R+'/engine/season/data/files.py').read()
recs=[]
def strreads(name):
    c=collections.Counter()
    for p,s in i.strs.items():
        k=s.get(name,0)
        if k: c[lib.cat(p)]+=k
    for p,n in i.names.items():  # attribute access .name
        k=n.get(name,0)
        if k: c['attr_'+lib.cat(p)]+=k
    return c
for f in files+['ENDINGS_CLASSIFIED']:
    path=f'{lib.R}/engine/season/{f}.yaml'
    d=yaml.safe_load(open(path))
    loaders=[p for p,s in i.src.items() if lib.cat(p) in('core','harness','tools') and (f.lower()+'.yaml' in s or f.upper()+'.yaml' in s or (f in('offices','tensions','cohorts','goals','npcs','venues') and f.upper()+'_YAML' in s))]
    if isinstance(d,list): secs={'(list)':d}
    else: secs=d
    for sec,v in secs.items():
        rows=v if isinstance(v,list) else (list(v.values()) if isinstance(v,dict) else [])
        rows=[r for r in rows if isinstance(r,dict)]
        fields=collections.Counter()
        for r in rows: fields.update(r.keys())
        sread=strreads(sec)
        recs.append(dict(file=f,section=sec,n=(len(v) if hasattr(v,'__len__') else 1),loaders=loaders,fields={k:dict(n=c,readers=dict(strreads(k))) for k,c in fields.items()},sec_reads=dict(sread)))
json.dump(recs,open('k8_yaml.json','w'),indent=1,default=str)
for r in recs:
    zf=[k for k,v in r['fields'].items() if not any(x.endswith('core') for x in v['readers'])]
    print(r['file'],r['section'],r['n'],'loaders',[x.split('/')[-1] for x in r['loaders']][:4],'| sec readers',r['sec_reads'],'| fields',len(r['fields']),'zero-core-reader fields',zf)
