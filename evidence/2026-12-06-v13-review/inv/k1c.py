import sys; sys.path.insert(0,'.')
import lib,groups,yaml,json,subprocess
i=lib.Idx()
roles=json.load(open('k1_roles.json'))
d=yaml.safe_load(open(lib.R+'/references/module_contracts.yaml'))
recs=[]
for r in roles:
    flags=list(r['flags'])
    if r['name']=='combat.duel_terms': r['const_refs']={}
    in_=f"{r['entry']}"+(f" (verb {r['verb']})" if r['verb'] else '')
    rd={'role-literal-const':r['const_names'] and {c:r['const_refs'].get(c) for c in r['const_names']}, 'yaml_rows':len(r['yaml_rows']),'json_module_entry_rows':r['json_module_entry_rows'],'target_fn_refs':r['target_fn_refs']}
    if r['name']=='combat.round': flags=['zero-reader(role string; `fight_round` has core refs=%d)'%r['target_fn_refs'].get('core',0)]
    recs.append(dict(id=r['id'],kind=1,group=r['group'],name='role '+r['name'],loc=r['file'],
        into=f"target {r['target']}; entry={r['entry']}"+(f" verb={r['verb']}" if r['verb'] else '')+(f"; kind={r['kind_v']}" if r['kind_v']!='callable' else ''),
        out='callable result per needed_by (see module_contracts.yaml row)',
        readers=rd,writers=None,flags=flags,
        note='role-literal sites: '+', '.join(r['role_literal_sites'][:4])+('; needed_by files: '+', '.join(r['needed_by_files']) if r['needed_by_files'] else '')))
mg={'faction_state':1,'npc_behavior':1,'npc_memory':2,'piety_track':8,'territorial_piety':8,'threadwork':8,'fieldwork':3,'scene_slate':7,'game_director':7,'scene_timer':7,'audit':9,'social_contest':2,'mass_battle':5,'peninsular_strain':7,'settlement_layer':6,'ci_political':1,'victory':7,'engine_clock':7,'faction_politics':1,'miraculous_event':7,'scenario_authoring':7,'clock_registry':7,'combat':4}
lines=open(lib.R+'/references/module_contracts.yaml').read().splitlines()
mrows=[]
n=len(recs)
for m in d['modules']:
    name=m['module']
    ln=next((k for k,l in enumerate(lines,1) if l.strip()=='- module: '+name or l.strip()=='- module: "%s"'%name),None)
    comp=[r for r in d['composition_roles'] if r.split('.')[0]==name]
    sm=m.get('sim_module','none')
    simrefs=None
    if sm and sm!='none':
        mod=sm.rstrip('/').replace('/','.')
        c=i.counts(mod.split('.')[-1] if not sm.endswith('.py') else mod.split('.')[-2],strs=False)
        simrefs=dict(c)
    subs={k:len(m[k]) for k in('state','transitions','loops','gates','derivations','entries','modules','unplugged') if k in m and m[k]}
    ins=[];outs=[]
    for k in('entries','modules'):
        for e in m.get(k,[]) or []:
            ins.append(str(e.get('in'))); outs.append(str(e.get('out')))
    flags=[]
    if not comp and m['wiring'].get('build') in('live','gated'): flags.append('wiring.build=%s but no composition row prefixed %s.'%(m['wiring']['build'],name))
    n+=1
    st=[e.get('status') for e in m.get('modules',[])] 
    recs.append(dict(id=f'K1.{n}',kind=1,group=mg[name],name='module '+name+f" [{m.get('resolver')}]",loc=f"references/module_contracts.yaml:{ln}",
        into=f"IN: {'; '.join(ins) if ins else '(none declared)'}; state rows={len(m.get('state',[]) or [])}",
        out=f"OUT: {'; '.join(outs) if outs else '(none declared)'}",
        readers={'composition_rows_prefixed':comp,'sim_module':sm,'sim_module_name_refs':simrefs},writers=None,flags=flags,
        note=f"wiring.build={m['wiring'].get('build')}; wiring.godot={m['wiring'].get('godot')}; sub-lists {subs}"+(f"; sub-entry statuses {st}" if st else '')))
json.dump(recs,open('rec_k1.json','w'),indent=1)
print(len(recs))
for r in recs[26:]: print(r['id'],r['name'],r['loc'],r['flags'],r['readers']['composition_rows_prefixed'][:2],r['readers']['sim_module_name_refs'])
