import json,re,subprocess,os
rows=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/p3a1w/rows.json'))
tracked=set(subprocess.check_output(['git','ls-files']).decode().split('\n'))
cache={}
def txt(p):
    if p not in cache:
        cache[p]=open(p,errors='ignore').read() if os.path.exists(p) else None
    return cache[p]
out=[]
for r in rows:
    w=r['where']
    # split on path tokens
    parts=re.split(r'(`[\w./\-]+\.(?:py|yaml|json|md)`)',w)
    # parts: text, path, text, path...
    for i in range(1,len(parts),2):
        p=parts[i].strip('`'); seg=parts[i+1] if i+1<len(parts) else ''
        pre=parts[i-1][-8:]
        isnew='NEW' in pre
        m=re.match(r'\s*\(([^)]*)\)',seg)
        if isnew or not m: continue
        if txt(p) is None: 
            out.append((r['pos'],p,'FILE-MISSING-NOT-NEW',''));continue
        syms=re.findall(r'`([A-Za-z_][\w.]*)`',m.group(1))
        inner=m.group(1)
        for s in syms:
            if 'new' in inner.lower()[:inner.find('`'+s+'`')][-12:]: continue
            base=s.split('.')[-1]
            if len(base)<3: continue
            if base not in txt(p):
                out.append((r['pos'],p,s,inner[:100]))
for o in out: print(' | '.join(o))
print(len(out))
