import sys; sys.path.insert(0,'.')
import lib,json,glob,collections,re,os
i=lib.Idx()
recs=[]
for f in sorted(glob.glob(lib.R+'/engine/engine_params/*.json')):
    rel=f.replace(lib.R+'/','')
    d=json.load(open(f)); base=os.path.basename(f)
    stem=base[:-5]
    # references by filename string or stem-based constant
    refs=collections.defaultdict(list)
    for p,s in i.src.items():
        if base in s or ('engine_params' in s and re.search(r'["\']'+re.escape(stem)+r'(\.json)?["\']',s)):
            refs[lib.cat(p)].append(p)
    # also non-py: godot gd / tools
    gd=[]
    for dp,dn,fn in os.walk(lib.R+'/godot'):
        for x in fn:
            if x.endswith(('.gd','.tres','.json','.cfg','.md')) and not x.endswith('.md'):
                try:
                    if base in open(os.path.join(dp,x),errors='ignore').read(): gd.append(os.path.relpath(os.path.join(dp,x),lib.R))
                except: pass
    keys=list(d.keys()) if isinstance(d,dict) else []
    rec=dict(file=rel,lines=len(open(f).read().splitlines()),top_keys=keys[:14],readers={c:sorted(v)[:5] for c,v in refs.items()},n_readers={c:len(v) for c,v in refs.items()},godot_refs=gd[:3])
    if base=='sim_params.json':
        rec['count']=d.get('count'); rec['by_module']=d.get('by_module')
    if base=='season_registries.json':
        rec['files']=list(d['files'].keys()) if isinstance(d['files'],dict) else d['files']
    if base=='composition.json': rec['roles']=len(d['roles'])
    recs.append(rec)
json.dump(recs,open('k8_json.json','w'),indent=1)
for r in recs: print(r['file'],r['lines'],r['n_readers'],r['godot_refs'][:1],r.get('count'),str(r.get('by_module'))[:200] if r.get('by_module') else '',r.get('files'))
