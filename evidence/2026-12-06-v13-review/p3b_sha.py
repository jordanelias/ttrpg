import json,subprocess,collections
E=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/p3b_edges.json')); O=json.load(open('/tmp/claude-0/s/820534643000/scratchpad/p3b_open.json'))
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True)
res=collections.OrderedDict()
cache={}
for e in E:
    if e['src'] in O: continue
    s=e['sha']
    if not s: res.setdefault(('NOSHA',e['src']),[]).append(e['dst']); continue
    if s not in cache:
        ex=sh(f'git cat-file -e {s}^{{commit}}').returncode==0
        anc=sh(f'git merge-base --is-ancestor {s} HEAD').returncode==0 if ex else None
        cache[s]=(ex,anc)
    ex,anc=cache[s]
    res.setdefault((ex,anc),[]).append((e['src'],s[:9],e['dst'],e['loc']))
for k,v in res.items():
    print(k,len(v))
    if k[0]!=True or k[1]!=True or k[0]=='NOSHA':
        for x in v: print('   ',x)
