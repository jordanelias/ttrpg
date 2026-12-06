import sys; sys.path.insert(0,'.')
import lib,groups,yaml,ast,os,json,re,subprocess
i=lib.Idx()
rows=json.load(open('k1_roles.json'))
d=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))
def ymlcount(role):
    out=subprocess.run(['grep','-rnF',role,'engine/season/rosters.yaml','engine/season/verb_table.yaml','engine/season/offices.yaml','engine/season/arrangements.yaml','engine/season/goals.yaml','engine/season/tensions.yaml','engine/season/cohorts.yaml','engine/season/npcs.yaml','engine/season/venues.yaml'],cwd=lib.R,capture_output=True,text=True).stdout.splitlines()
    return [l.split(':')[0]+':'+l.split(':')[1] for l in out if 'module_entry' in l or 'composition' in l]
for n,r in enumerate(rows,1):
    r['id']=f'K1.{n}'
    cn=[];
    for s in r['role_literal_sites']:
        p,l=s.rsplit(':',1)
        if lib.cat(p)!='core': continue
        t=ast.parse(i.src[p])
        for node in ast.walk(t):
            if isinstance(node,ast.Assign) and node.lineno==int(l) and isinstance(node.targets[0],ast.Name): cn.append(node.targets[0].id)
    r['const_names']=cn
    r['const_refs']={c:dict(i.counts(c,strs=False)) for c in cn}
    r['yaml_rows']=ymlcount(r['name'])
    # json registry
    js=open(lib.R+'/engine/engine_params/season_registries.json').read()
    r['json_module_entry_rows']=js.count('"module_entry": "%s"'%r['name'])
    fl=[]
    tf=r['target_fn_refs']
    core_use=bool(r['role_literal_sites'] and any(lib.cat(s.rsplit(':',1)[0])=='core' for s in r['role_literal_sites'])) or r['json_module_entry_rows']>0 or bool(r['yaml_rows']) or r['entry']=='verb_call'
    if not core_use: fl.append('zero-reader(role string)')
    if r['entry']=='(none)' and r['kind_v']!='value': fl.append('no-entry:')
    r['flags']=fl
json.dump(rows,open('k1_roles.json','w'),indent=1)
for r in rows: print(r['id'],r['name'],r['const_names'],r['const_refs'],r['yaml_rows'][:2],r['json_module_entry_rows'],r['flags'])
