import re, glob, collections, subprocess, json
exec(open('edges.py').read().split("edges=[]")[0])
PLAN=open('/home/user/ttrpg/workplans/valoria_workplan_v15.md').read().split('\n')
# falsifier text = lines in §3-§5 beginning '**Realm falsifiers' / '**Falsifier' / '- **c' bullets / '**R-04.a'
fal=[]
sl=None
for n,l in enumerate(PLAN,1):
    if re.match(r'### S-R0\d',l): sl=re.match(r'### (S-R0\d)',l).group(1)
    if l.startswith('## 3.'): sl='T0'
    if l.startswith('## 5.') : sl='COUNT'
    if l.startswith('## 6.'): sl=None
    if sl and (l.startswith('**Realm falsifiers') or l.startswith('**Falsifier') or re.match(r'- \*\*c\d',l) or l.startswith('**R-04.a')):
        fal.append((sl,n,l))
txt=' '.join(l for _,_,l in fal)
toks=set(re.findall(r'`([a-z_]+\.[a-z_]+)`',txt))
toks={t for t in toks if not re.search(r'\.(py|yaml|json|md)$',t)}
vt=open('/home/user/ttrpg/engine/season/verb_table.yaml').read()
import os
code=''
for root,_,fs in os.walk('/home/user/ttrpg/engine/season'):
    if '/tests' in root or '/__pycache__' in root: continue
    for f in fs:
        if f.endswith(('.py','.yaml')) and f not in ('hole_register.yaml','requirements.yaml'):
            try: code+=open(os.path.join(root,f)).read()+'\n'
            except: pass
# modules too
for root,_,fs in os.walk('/home/user/ttrpg/modules'):
    for f in fs:
        if f.endswith('.py'): code+=open(os.path.join(root,f)).read()+'\n'
bodies={h:' '.join(FILES[h][1]) for h in placed if h in FILES}
res=[]
for t in sorted(toks):
    inver = len(re.findall(r'\b'+re.escape(t)+r'\b',vt))
    incode = len(re.findall(r'["\']'+re.escape(t)+r'["\']',code))
    plan_pos=[h for h,b in bodies.items() if t in b]
    pl=[(s,n) for s,n,l in fal if '`'+t+'`' in l]
    res.append((t,inver,incode,len(plan_pos),sorted(plan_pos)[:6],[f'{s}:{n}' for s,n in pl]))
print(f'{"event/field token":28} verb_table code-literals positions-naming  falsifier')
for t,a,b,c,pp,pl in res:
    flag='  <<< NOT in verb_table nor code literal' if a==0 and b==0 else ''
    print(f'{t:28} {a:4} {b:5} {c:4} {",".join(pl)[:30]:30} {",".join(pp)[:60]}{flag}')
