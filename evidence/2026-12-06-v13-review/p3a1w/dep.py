import json,re,subprocess,os
rows=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/p3a1w/rows.json'))
tracked=subprocess.check_output(['git','ls-files']).decode().split('\n')
code=[t for t in tracked if t.split('/')[0] in ('engine','modules','tools','systems','tests','references','registers') ]
bybase={}
for t in code: bybase.setdefault(os.path.basename(t),[]).append(t)
cache={}
def txt(p):
    if p not in cache: cache[p]=open(p,errors='ignore').read()
    return cache[p]
out=[]
for r in rows:
    d=r['dep']
    if 'EXISTS-IN-TREE' not in d: continue
    seg=d[d.index('EXISTS-IN-TREE'):]
    seg=re.split(r'(?:V12 |V13 )?Batch B|\bV12 B\d',seg)[0] if False else seg
    ctx=None
    for m in re.finditer(r'`([^`]+)`',seg):
        t=m.group(1)
        if '::' in t:
            f,sym=t.split('::',1); sym=re.split(r'[\s(]',sym)[0].split('.')[-1]
            cand=[x for x in code if x==f or x.endswith('/'+f)]
            if not cand:
                out.append((r['pos'],t,'NOFILE')); continue
            if not any(sym in txt(c) for c in cand if c.endswith(('.py','.yaml','.json'))):
                out.append((r['pos'],t,'NOSYM'))
        elif re.match(r'^[\w./\-]+\.(py|yaml|json)$',t):
            if not any(x==t or x.endswith('/'+t) for x in code): out.append((r['pos'],t,'NOFILE'))
for o in out: print(*o,sep=' | ')
print(len(out))
