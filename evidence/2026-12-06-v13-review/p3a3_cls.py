import re,glob,yaml,json,collections
S='/tmp/claude-0/s/820534643000/scratchpad/'
files=sorted(glob.glob('workplans/*.md'))
txt={f:open(f).read() for f in files}
allt='\n'.join(txt.values())
rows={r['id']:r for r in yaml.safe_load(open('engine/season/hole_register.yaml'))['rows']}
gaps=[l.split('|')[0] for l in open(S+'x_gaps.md') if l.startswith('H-')]
def toks(r):
    t=' '.join(str(r.get(k,'')) for k in ('hole','site','owner','default'))
    out=set()
    for m in re.findall(r'`([^`]{3,60})`',t):
        for w in re.findall(r'[A-Za-z_][A-Za-z0-9_]{4,}',m):
            if '_' in w or w.islower() and len(w)>7: out.add(w)
    for w in re.findall(r'\b[a-z]+(?:_[a-z0-9]+)+\b',t): out.add(w)
    return out
WC=collections.Counter(re.findall(r'[A-Za-z_][A-Za-z0-9_]*',allt))
res={}
for g in gaps:
    r=rows[g]; ts=toks(r)
    hit={}
    for w in ts:
        n=WC.get(w,0)
        if n: hit[w]=n
    res[g]=dict(ntok=len(ts),hit=hit)
json.dump(res,open(S+'p3a3_tok.json','w'))
print(collections.Counter(bool(v['hit']) for v in res.values()))
print(collections.Counter(bool(v['ntok']) for v in res.values()))
