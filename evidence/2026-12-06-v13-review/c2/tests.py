import ast,os,re,collections
root='engine/season/tests'
rows=[]
for f in sorted(os.listdir(root)):
    if not f.endswith('.py'): continue
    p=os.path.join(root,f); s=open(p).read(); t=ast.parse(s)
    n=s.count('\n')+1
    tests=sum(1 for x in ast.walk(t) if isinstance(x,ast.FunctionDef) and x.name.startswith('test'))
    srcread = len(re.findall(r'ast\.parse|inspect\.getsource|\.read_text\(|open\(',s))
    # engine use: imports of season state/loop/boot/driver
    runs = len(re.findall(r'build_realm|make_driver|\.run\(|run_season|Driver\(|\.step\(|World\(|headless|\bw\.|advance',s))
    rows.append((f,n,tests,srcread,runs))
import json
json.dump(rows,open('/tmp/claude-0/s/820534643000/scratchpad/c2/tests.json','w'))
tot=sum(r[1] for r in rows); print('files',len(rows),'lines',tot,'tests',sum(r[2] for r in rows))
src=[r for r in rows if r[3]>=3 and r[4]<=10]
print('source-reading, few engine uses:',len(src),sum(r[1] for r in src))
for r in sorted(src,key=lambda r:-r[1])[:25]: print(r)
