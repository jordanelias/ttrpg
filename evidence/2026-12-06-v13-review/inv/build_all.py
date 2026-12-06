import sys; sys.path.insert(0,'.')
import lib,groups,json,collections,yaml,re,os,glob
i=lib.Idx()
L=lambda f: json.load(open(f))
ALL=[]
def add(r):
    ALL.append(r)
for f in ('rec_k1','rec_k2','rec_k3','rec_k4','rec_k5','rec_k6','rec_k7','rec_k9p'):
    for r in L(f+'.json'):
        r.setdefault('into',''); r.setdefault('out',''); r.setdefault('readers',None); r.setdefault('writers',None); r.setdefault('note','')
        add(r)
# K2e
for r in L('rec_k2e.json'):
    fl=[]
    if 'zero-reader(any code or season yaml roster)' in r['flags']: fl.append('zero-reader')
    if 'test-only-caller' in r['flags']: fl=['test-only-caller']
    if 'zero-reader(code-literal,core)' in r['flags'] and not fl: fl.append('aux:no-core-literal(named in yaml/harness/test only)')
    elif 'zero-reader(code-literal,core)' in r['flags']: fl.append('aux:no-core-literal')
    r['flags']=fl; r['into']='';r['out']='';r['note']='';r['writers']=None
    add(r)
# K2 contest prizes + graded tasks
ros=yaml.safe_load(open(lib.R+'/engine/season/rosters.yaml'))['rosters']
lines=open(lib.R+'/engine/season/rosters.yaml').read().splitlines()
def rl(k): 
    for n,l in enumerate(lines,1):
        if l.startswith('  '+k+':'): return n
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
byprize=collections.defaultdict(list)
for v in vs:
    if v.get('contests'): byprize[v['contests']].append(v['verb'])
n=0
for pz,row in ros['contest_subsystems']['prizes'].items():
    n+=1
    vv=byprize.get(pz,[])
    fl=[] if vv else ['zero-reader(no verb row `contests:` names this prize)']
    add(dict(id=f'K2p.{n}',kind=2,group={'combat':4,'mass_battle':5}.get(row['module'],2),name='prize '+pz,loc=f"engine/season/rosters.yaml:{rl('contest_subsystems')} (prizes.{pz})",
       into=f"verbs contesting: {vv}; person_inputs={row.get('person_inputs')}; heard_by={row.get('heard_by')}",out=f"provider={row.get('provider')} module_entry={row.get('module_entry')} step={row.get('step')} declares={row.get('declares')}",readers={'verbs':len(vv)},writers=None,flags=fl,note=''))
n=0
for v,row in ros['graded_tasks']['values'].items():
    n+=1
    add(dict(id=f'K2g.{n}',kind=2,group=groups.VERB_GROUP.get(v,9),name='graded-task route '+v,loc=f"engine/season/rosters.yaml:{rl('graded_tasks')} (values.{v})",into=f"verb {v}; form={row.get('form')}; armed_by={row.get('armed_by')}",out=f"provider={row.get('provider')} module_entry={row.get('module_entry')}",readers=None,writers=None,flags=[],note=''))

# K2x roster event kinds no verb row emits
import ast as _ast
evk=json.load(open('k2_aux.json'))['evk']
allk=json.load(open('event_kinds.json'))
extra=sorted(set(allk)-set(evk))
lit=collections.defaultdict(list)
for p,src in i.src.items():
    if lib.cat(p)!='core': continue
    t=_ast.parse(src); doc=set()
    for nn in _ast.walk(t):
        if isinstance(nn,(_ast.Module,_ast.FunctionDef,_ast.ClassDef)) and nn.body and isinstance(nn.body[0],_ast.Expr) and isinstance(getattr(nn.body[0],'value',None),_ast.Constant): doc.add(id(nn.body[0].value))
    for nn in _ast.walk(t):
        if isinstance(nn,_ast.Constant) and isinstance(nn.value,str) and nn.value in extra and id(nn) not in doc: lit[nn.value].append(f"{p}:{nn.lineno}")
yt=open(lib.R+'/engine/season/rosters.yaml').read()
gx={'claim':2,'condition':6,'conviction':8,'coherence':8,'date':7,'docket':1,'matter':1,'person':7,'record':1,'scar':4,'site':6,'standing':1,'stores':6,'tenure':1,'term':1,'travel':6,'weight':6,'yield':6,'act':9}
for n,k in enumerate(extra,1):
    sites=lit[k]; py=i.counts(k,strs=True)
    fl=[]
    if not sites: fl.append('zero-writer')
    nonroster=[x for x in sites if not x.startswith('engine/season/data/rosters.py')]
    if not py.get('core') and not py.get('harness'): fl.append('zero-reader')
    add(dict(id=f'K2x.{n}',kind=2,group=gx.get(k.split('.')[0],9),name='event-kind (roster only; no verb row emits) '+k,loc=(sites[0] if sites else 'engine/season/rosters.yaml: fold_kinds/logged_kinds (roster member)'),into='',out='',readers={'py':dict(py)},writers={'core string-literal sites':len(sites),'first':sites[:3]},flags=fl,note=''))

# K4c carriers
cmap={'Candidate':9,'Question':9,'Scene':9,'Act':9,'View':9,'Person':9,'PersonInterior':9,'Claim':2,'Said':2,'Sensation':2,'Proposition':2,'Event':9,'Tenure':1,'Office':1,'Record':1,'Term':1,'Rung':6,'Site':6,'StateChange':9,'Receipt':9}
for r in L('rec_k4c.json'):
    r['group']=cmap[r['cls']]
    fl=[]
    for f in r['flags']:
        if f.startswith('zero-reader'): fl.append('zero-reader'+(' (name shared by %d other carrier fields)'%r['shared'] if r['shared'] else ''))
        elif f.startswith('zero-writer'): fl.append('zero-writer'+(' (name shared by %d other carrier fields)'%r['shared'] if r['shared'] else ''))
        elif f.startswith('harness/tools-only'): fl.append('harness-only')
    r['flags']=fl; r['into']=f"{r['cls']}.{r['field']}: {r['ann']}"+(' (has default)' if r['hasdef'] else ''); r['out']=''; r['note']=''
    add(r)
# K4d operands
n=0
for r in L('k4d.json'):
    n+=1
    fl=[]
    if any(f.startswith('zero-reader') for f in r['flags']): fl.append('zero-reader')
    if any(f.startswith('no-requires') for f in r['flags']): fl.append('aux:no requires_typed cell names it')
    add(dict(id=f'K4d.{n}',kind=4,group=9,name='operand '+r['op'],loc=f"engine/season/rosters.yaml:{rl('requires_operands')} (requires_operands.values)",into=f"bound by cells of {len(r['verbs'])} verbs (forms {r['forms']}); sourced-by {r['sourced']}",out=f"_operand(a,'{r['op']}') read sites: {len(r['effect_reads'])}"+(' '+', '.join(r['effect_reads'][:4]) if r['effect_reads'] else ''),readers={'effect_reads':len(r['effect_reads']),'verbs':len(r['verbs'])},writers=None,flags=fl,note=''))
# choice-sourced + formation rosters
cs=ros['choice_sourced']['values']
n=0
for v,keys in cs.items():
    n+=1
    add(dict(id=f'K4e.{n}',kind=4,group=groups.VERB_GROUP.get(v,9),name=f'choice-sourced {v}',loc=f"engine/season/rosters.yaml:{rl('choice_sourced')}",into=f"payload keys ranged by the chooser: {keys}",out='fan of Candidates per key combination (decision/options.py::operand_bags/_fanned_choices)',readers=None,writers=None,flags=[],note=''))
fx=L('k8_fixtures.json'); fxd={r['key']:r for r in fx}
for k,fxk in (('question_sources','—'),('question_aggregation','question_aggregation_rule'),('referent_classes','—'),('view_builder_rules','view_builder_rule'),('scene_packing_rules','scene_packing_rule'),('odds_weightings','odds_weighting'),('stance_polarities','stance_polarity'),('npc_efforts','npc_effort')):
    n+=1
    v=ros[k].get('values') if isinstance(ros[k],dict) else ros[k]
    v=list(v) if not isinstance(v,list) else v
    sel=fxd.get(fxk)
    add(dict(id=f'K4e.{n}',kind=4,group=9,name=f'chooser-arm roster {k}',loc=f"engine/season/rosters.yaml:{rl(k)}",into=f"values={v}",out=(f"selected by Fixtures.{fxk}={sel['value'] if sel else '?'} (data/fixtures.py:{sel['line'] if sel else '?'})" if sel else 'closed set; no single fixture selector'),readers=None,writers=None,flags=[],note=''))
# K8 fixtures
for n,r in enumerate(fx,1):
    k=r['key']
    # group by reader file
    cnt=collections.Counter()
    for p,s in i.strs.items():
        if lib.cat(p)=='core' and not p.endswith('fixtures.py'):
            c=s.get(k,0)
            if c: cnt[p]+=c
    g=None
    if cnt: g=groups.path_group(cnt.most_common(1)[0][0])
    if g is None: g=groups.name_group(k)
    fl=[]
    for f in r['flags']:
        if f=='ships-0/off': fl.append('ships-0/off')
        elif f=='zero-reader': fl.append('zero-reader')
        elif f=='test-only-caller': fl.append('test-only-caller')
        elif f=='harness/tools-only': fl.append('harness-only')
        else: fl.append('aux:'+f)
    rd=sum(r['reads'].values()) if r['reads'] else 0
    add(dict(id=f'K8f.{n}',kind=8,group=g,name=f'Fixtures.{k}',loc=f"engine/season/data/fixtures.py:{r['line']}",into=f"shipped={r['value']!r}",out='',readers={'fx.get(literal)':r['reads'],'+inside fixtures.py':r['inside_reads'],'str-const elsewhere':r['other_str'],'named in yaml':r['yaml']},writers={'sweep/ctor sets':r['sets']},flags=fl,note=''))
# K8 rosters
for n,r in enumerate(L('k8_rosters.json'),1):
    files=[x.split(':')[0] for x in r['lit_core']]
    g=None
    if files: g=groups.path_group(collections.Counter(files).most_common(1)[0][0])
    if g is None: g=groups.name_group(r['key'])
    fl=['zero-reader'] if 'zero-reader' in r['flags'] else []
    if any(x.startswith('zero-reader(bound') for x in r['flags']): fl.append('zero-reader')
    if 'test-only-caller' in r['flags']: fl.append('test-only-caller')
    if 'harness/tools-only' in r['flags']: fl.append('harness-only')
    if r['open']: pass
    bd='; bound:'+','.join(f"{k}(in-file {v['in-file']}, ext {v['ext']})" for k,v in list(r['bound'].items())[:2]) if r['bound'] else ''
    add(dict(id=f'K8r.{n}',kind=8,group=g,name=f"{r['section']}.{r['key']}",loc=f"engine/season/rosters.yaml:{r['line']}",into=f"size={r['size']} open={r['open']}",out='',readers={'accessor-literal sites core/harness/tools':[r['n_lit_core'],r['n_lit_harness'],r['n_lit_tools']],'other str-const':r['other_str'],'first sites':r['lit_core'][:3]},writers=None,flags=fl,note=bd))
# K8 yaml sections
n=0
yamlpath={'offices':1,'arrangements':1,'goals':1,'tensions':1,'cohorts':1,'npcs':2,'venues':6,'governance_spine':1,'ENDINGS_CLASSIFIED':7}
for r in L('k8_yaml.json'):
    n+=1
    zf=[k for k,v in r['fields'].items() if not any(x.endswith('core') for x in v['readers'])]
    fl=[]
    sr=r['sec_reads']; coreish=sum(v for k,v in sr.items() if k.endswith('core'))
    if r['file']=='ENDINGS_CLASSIFIED': fl.append('zero-reader')
    elif r['section']!='meta' and coreish==0 and not any(k.endswith(('harness','tools')) for k in sr): fl.append('zero-reader')
    elif r['section']!='meta' and coreish==0: fl.append('harness-only')
    add(dict(id=f'K8y.{n}',kind=8,group=yamlpath.get(r['file'],9),name=f"{r['file']}.yaml:{r['section']}",loc=f"engine/season/{r['file']}.yaml",into=f"rows={r['n']}; loader files={[x.split('/')[-1] for x in r['loaders']][:4]}; fields={len(r['fields'])}",out=('fields with no core string/attr ref: '+', '.join(zf[:10]) if zf else ''),readers=sr,writers=None,flags=fl,note=''))
# K8 file path constants
fp=open(lib.R+'/engine/season/data/files.py').read().splitlines()
n=0
import ast
for ln,l in enumerate(fp,1):
    m=re.match(r'^([A-Z_]+_YAML)\s*=',l)
    if m:
        n+=1; nm=m.group(1)
        c=i.counts(nm,strs=False)
        fl=[]
        if not c.get('core',0)-1>0 and not c.get('harness') and not c.get('tools') and nm not in('ROSTERS_YAML',): pass
        ext_core=sum(1 for p,nn in i.names.items() if p!='engine/season/data/files.py' and nn.get(nm,0) and lib.cat(p)=='core')
        ext_h=sum(1 for p,nn in i.names.items() if p!='engine/season/data/files.py' and nn.get(nm,0) and lib.cat(p) in('harness','tools'))
        ext_t=sum(1 for p,nn in i.names.items() if p!='engine/season/data/files.py' and nn.get(nm,0) and lib.cat(p)=='test')
        if ext_core+ext_h+ext_t==0 and c.get('core',0)<=1: fl.append('zero-reader')
        elif ext_core+ext_h==0 and ext_t: fl.append('test-only-caller')
        elif ext_core==0 and ext_h: fl.append('harness-only')
        add(dict(id=f'K8p.{n}',kind=8,group=9,name='yaml path constant '+nm,loc=f'engine/season/data/files.py:{ln}',into=l.split('=',1)[1].strip()[:90],out='',readers={'core files':ext_core,'harness/tools files':ext_h,'test files':ext_t},writers=None,flags=fl,note=''))
# K8 json exports
n=0
jg={'battle_orders':5,'combat_engine_v1':4,'composition':9,'descriptors':8,'game_constants':8,'mass_battle_v1':5,'mb_contact':5,'names':8,'season_registries':9,'sim_params':8,'threadwork_params':8,'troops':5}
for r in L('k8_json.json'):
    n+=1; stem=os.path.basename(r['file'])[:-5]
    nr=r['n_readers']; fl=[]
    if not nr.get('core') and not nr.get('harness'):
        fl.append('harness-only' if nr.get('tools') and False else ('zero-reader(core)'))
    add(dict(id=f'K8j.{n}',kind=8,group=jg[stem],name='engine_params export '+os.path.basename(r['file']),loc=f"{r['file']}",into=f"lines={r['lines']}; top keys={r['top_keys'][:8]}"+(f"; rows={r.get('count')}" if r.get('count') else ''),out=(f"cooked files={[x.split('/')[-1] for x in r.get('files',[])]}" if r.get('files') else ''),readers={'files referencing by name (core/harness/tools/test)':[nr.get('core',0),nr.get('harness',0),nr.get('tools',0),nr.get('test',0)],'godot refs':len(r['godot_refs'])},writers=None,flags=[x.replace('zero-reader(core)','zero-reader (0 core+harness python refs; tools/test only)') for x in fl],note=''))
# K9 modules/systems files
pf=L('k9_files.json')
n=0
for f in pf:
    if f['file'].startswith('systems/'): continue
    n+=1
    rows=f['rows']
    z=[r[0] for r in rows if 'zero-reader' in r[6]]; t=[r[0] for r in rows if 'test-only-caller' in r[6]]
    noe=[r[0] for r in rows if 'no-engine_season-ref(by name)' in r[6]]
    roles=[r[0] for r in rows if r[5]]
    fl=[]
    if z: fl.append(f'zero-reader x{len(z)}: '+', '.join(z[:12]))
    if t: fl.append(f'test-only-caller x{len(t)}: '+', '.join(t[:12]))
    g=groups.path_group(f['file']) or 9
    add(dict(id=f'K9m.{n}',kind=9,group=g,name='module file '+f['file'],loc=f['file'],into=f"public defs={f['n_public']}; role targets={roles}",out=f"reachable from engine/season via static imports+composition targets={f['reachable_via_season']}; public defs with no engine/season ref by name={len(noe)}",readers=None,writers=None,flags=fl,note=''))
sysf=L('k9_systems.json')
n=0
for o in sysf:
    n+=1
    fl=[]
    if not o['import_engine_season'] and not o['import_core_outside_subsystem']: fl.append('zero-reader(no core importer outside own file/subsystem)' if not o['import_same_subsystem'] else 'aux:imported only within own subsystem')
    if o['import_tests'] and not (o['import_harness'] or o['import_tools']) and not o['import_core_outside_subsystem']: fl.append('test-only-caller')
    elif (o['import_harness'] or o['import_tools']) and not o['import_core_outside_subsystem']: fl.append('harness-only')
    fl=[x if not x.startswith('zero-reader') else 'zero-reader' for x in fl]
    if o['n_public']==0 and o['file'].endswith('__init__.py'): continue
    add(dict(id=f'K9s.{n}',kind=9,group=groups.path_group(o['file']) or 8,name='oracle file '+o['file'],loc=o['file'],into=f"public defs={o['n_public']}",out='season-loop path reaches it: NO (0 imports from engine/season; 0 composition targets)',readers={'core importers outside subsystem':o['import_core_outside_subsystem'],'harness':o['import_harness'],'tools':o['import_tools'],'test files':o['import_tests']},writers=None,flags=fl,note=''))
# K9 role-target / individual public functions flagged (modules)
n=0
for f in pf:
    if not f['file'].startswith('modules/'): continue
    for (name,line,kd,own,sub,isrole,fl0) in f['rows']:
        fl=[]
        if 'zero-reader' in fl0: fl=['zero-reader']
        elif 'test-only-caller' in fl0: fl=['test-only-caller']
        if isrole or fl:
            n+=1
            add(dict(id=f'K9f.{n}',kind=9,group=groups.path_group(f['file']) or 9,name=('ROLE-TARGET ' if isrole else '')+'fn '+f['file']+'::'+name,loc=f"{f['file']}:{line}",into='',out='',readers={'in_file':own,'by-category':sub},writers=None,flags=fl,note=''))
json.dump(ALL,open('ALL.json','w'),default=str)
print(len(ALL),collections.Counter(r['kind'] for r in ALL))
