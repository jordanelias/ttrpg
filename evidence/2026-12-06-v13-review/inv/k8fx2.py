import sys; sys.path.insert(0,'.')
import lib,json,re,glob,collections,ast
rows=json.load(open('k8_fixtures.json'))
yf=[f for f in glob.glob(lib.R+'/engine/season/*.yaml') if not f.endswith(('hole_register.yaml','requirements.yaml'))]
ytxt={f.split('/')[-1]:[l for l in open(f).read().splitlines() if not l.lstrip().startswith('#')] for f in yf}
extra=[lib.R+'/engine/engine_params/season_registries.json']
for r in rows:
    k=r['key']; pat=re.compile(r'(?<![\w])'+re.escape(k)+r'(?![\w])')
    y={}
    for f,ls in ytxt.items():
        n=sum(1 for l in ls if pat.search(l))
        if n: y[f]=n
    r['yaml']=y
    v=r['value']
    off=False
    if v in(0,0.0,False,None,'',{},[],()) or (isinstance(v,str) and v.lower() in('off','none')): off=True
    if isinstance(v,str) and v.startswith('<expr>'): off=False
    r['ships_off']=off
    core_get=r['reads'].get('core',0)+r['inside_reads']
    core_named=r['other_str'].get('core',0)
    fl=[]
    if off: fl.append('ships-0/off')
    if not core_get and not core_named and not y:
        if r['reads'].get('harness') or r['other_str'].get('harness') or r['other_str'].get('tools'): fl.append('harness/tools-only')
        elif r['reads'].get('test') or r['other_str'].get('test') or r['sets'].get('test'): fl.append('test-only-caller')
        else: fl.append('zero-reader')
    elif not core_get: 
        fl.append('no-literal-fx.get(core);named-in:'+('+'.join(sorted(set((['code'] if core_named else [])+(['yaml'] if y else []))))))
    r['flags']=fl
json.dump(rows,open('k8_fixtures.json','w'),indent=1,default=str)
c=collections.Counter(tuple(r['flags']) for r in rows); print(c)
for r in rows:
    if any(f in ('zero-reader','harness/tools-only','test-only-caller') for f in r['flags']): print(r['key'],r['value'],r['flags'],r['reads'],r['other_str'],r['sets'])
