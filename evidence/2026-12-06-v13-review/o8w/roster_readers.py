import yaml, subprocess, re, collections, os
d=yaml.safe_load(open('engine/season/rosters.yaml'))
names=list(d['rosters'].keys()); tables=list(d['tables'].keys())
# gather all .py/.yaml/.json text outside rosters.yaml, tests separately
src={}
for base in ['engine','modules','tools']:
    for dp,dn,fn in os.walk(base):
        if '__pycache__' in dp: continue
        for f in fn:
            if f.endswith(('.py','.yaml','.json','.gd')):
                p=os.path.join(dp,f)
                if p.endswith('engine/season/rosters.yaml'): continue
                try: src[p]=open(p).read()
                except: pass
def hits(name):
    pat=re.compile(r'(?<![A-Za-z0-9_])'+re.escape(name)+r'(?![A-Za-z0-9_])')
    code=[p for p,t in src.items() if pat.search(t) and '/tests/' not in p and p.endswith('.py')]
    test=[p for p,t in src.items() if pat.search(t) and '/tests/' in p]
    data=[p for p,t in src.items() if pat.search(t) and not p.endswith('.py') and '/tests/' not in p]
    return code,test,data
# also check intra-rosters references (from_roster etc.)
rtext=open('engine/season/rosters.yaml').read()
out=[]
for kind,lst in (('roster',names),('table',tables)):
    for n in lst:
        c,t,dd=hits(n)
        intra=len(re.findall(r'(?<![A-Za-z0-9_])'+re.escape(n)+r'(?![A-Za-z0-9_])',rtext))-1
        out.append((kind,n,len(c),len(t),len(dd),intra,c[:3]))
for o in out:
    if o[2]==0: print('NOCODE',o)
print('total rosters',len(names),'tables',len(tables))
print('nocode count', sum(1 for o in out if o[2]==0))
import json; json.dump(out,open('/tmp/claude-0/s/820534643000/scratchpad/o8w/roster_readers.json','w'))
