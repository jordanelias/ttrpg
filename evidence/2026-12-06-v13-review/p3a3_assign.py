import json,re,yaml,collections
S='/tmp/claude-0/s/820534643000/scratchpad/'
sig=json.load(open(S+'p3a3_sig.json')); fx=json.load(open(S+'p3a3_fx.json')); kw=json.load(open(S+'p3a3_keywhere.json'))
rows={r['id']:r for r in yaml.safe_load(open('engine/season/hole_register.yaml'))['rows']}
CL=('CLOSED','DISCHARGED','SUPERSEDED','RETIRED','EXECUTED BY','WRITTEN BY','BUILT','LANDED','DONE IN CODE','FILLED AT','RESTORED')
out={}
for g,o in sig.items():
    r=rows[g]; cite=str(r['cite']).strip(); head=cite[:120].upper()
    if o['blk']: c='i-block'
    elif any(t!='prose-only' for k,t in kw.get(g,[])): c='i-key'
    elif o['g']=='ruled': c='iv-ruled'
    elif o['g']=='absent': c='absent'
    elif any(head.startswith(k) for k in CL) or re.match(r'(FOUND BY EXECUTION AND )?CLOSED',head): c='ii-closed'
    elif o['k']=='NUMBER' and g in fx and all(r_>0 or True for *_,r_ in fx[g]): c='iv-number-shipped'
    elif o['g']=='measured': c='M-measured'
    else: c='X-other'
    out[g]=c
json.dump(out,open(S+'p3a3_assign.json','w'))
C=collections.Counter(out.values()); print(C)
