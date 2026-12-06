import sys; sys.path.insert(0,'.')
import lib,groups,yaml,ast,json,collections,re
i=lib.Idx()
txt=open(lib.R+'/engine/season/verb_table.yaml').read().splitlines()
vl={}
for n,l in enumerate(txt,1):
    m=re.match(r'  - verb:\s+"?([^"#]+?)"?\s*(#.*)?$',l)
    if m: vl[m.group(1).strip()]=n
vs=yaml.safe_load(open(lib.R+'/engine/season/verb_table.yaml'))['verbs']
ros=yaml.safe_load(open(lib.R+'/engine/season/rosters.yaml'))
cs=ros['rosters']['choice_sourced']
cskeys={k:v for k,v in cs.items() if k not in('source','note')}
# effect binding
eff={}
import glob
for p in sorted(glob.glob(lib.R+'/engine/season/loop/effects_*.py')):
    rel=p.replace(lib.R+'/','')
    t=ast.parse(open(p).read())
    for node in ast.walk(t):
        if isinstance(node,ast.FunctionDef):
            for d in node.decorator_list:
                if isinstance(d,ast.Call) and getattr(d.func,'id','')=='effect_for':
                    eff.setdefault(d.args[0].value,[]).append(f"{rel}:{node.lineno}:{node.name}")
def flat(w):
    if isinstance(w,dict): return sorted({x for v in w.values() for x in v})
    return list(w or [])
def flatemit(e):
    if isinstance(e,dict): return sorted({x for v in e.values() for x in (v if isinstance(v,list) else [v])})
    return list(e or [])
def rtforms(rt):
    out=[]
    def walk(o):
        if isinstance(o,dict):
            if 'form' in o:
                s=o['form']+':'+str(o.get('of',''))
                for k in('relation','kind','key','scalar','basis'):
                    if k in o: s+=f"/{k}={o[k]}"
                out.append(s)
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for e in o: walk(e)
    walk(rt); return out
recs=[];
evk=collections.defaultdict(list)
for n,v in enumerate(vs,1):
    name=v['verb']; g=groups.VERB_GROUP[name]
    reads=rtforms(v.get('requires_typed'))
    extra=[]
    for k in('governing','capability','difficulty','contests','counterparty','opposed_attribute','proceeds','brute','domain','observes','referent_class','referent_named','regard_sign'):
        if v.get(k) not in(None,'','none',[]) : extra.append(f"{k}={json.dumps(v[k],ensure_ascii=False)}")
    if name in cskeys: extra.append(f"choice_sourced={cskeys[name]}")
    w=flat(v['writes']); e=flatemit(v['emits']); er=v['emits_on_refusal']
    erk=sorted({x for vv in (er.values() if isinstance(er,dict) else [er]) for x in (vv if isinstance(vv,list) else [vv])}) if er else []
    for k in e+erk: evk[k].append(name)
    flags=[]
    ef=eff.get(name)
    if w and not ef: flags.append('writes-but-no-@effect_for')
    if not w: flags.append('writes=[]')
    if not ef: flags.append('no-@effect_for')
    wd=isinstance(v['writes'],dict)
    # string refs to verb name in core code (noisy)
    c=i.counts(name.split(' / ')[0],strs=True)
    recs.append(dict(id=f'K2.{n}',kind=2,group=g,name='verb '+name,loc=f"engine/season/verb_table.yaml:{vl.get(name)}",
      into='; '.join(reads)+(' | ' if reads else '')+' ; '.join(extra),
      out=f"writes[{len(w)}{' by-degree' if wd else ''}]={w}; emits[{len(e)}]={e}; emits_on_refusal[{len(erk)}]={erk}; beneficiary={v['beneficiary']}",
      readers={'effect_fn':ef,'name_token_refs':dict(c)},writers=None,flags=flags,
      note=f"stratum={v['stratum']}; eligibility={v['eligibility']}; grade={v['grade']}; public={v['public']}; keys={len(v)}"))
json.dump(recs,open('rec_k2.json','w'),indent=1)
json.dump(dict(evk=evk,eff=eff),open('k2_aux.json','w'),indent=1)
print(len(recs),sum(1 for r in recs if 'no-@effect_for' in r['flags']), [r['name'] for r in recs if 'no-@effect_for' in r['flags']])
print(len(evk))
