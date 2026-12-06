import re,os,sys,collections
root='/home/user/ttrpg'
files=open('/tmp/claude-0/s/820534643000/scratchpad/p3a2_files.txt').read().split()
ids=set(); 
for d in ['engine','modules','tools','references','systems','registers','tests','architecture','canon','skills','.claude']:
    for dp,dn,fn in os.walk(os.path.join(root,d)):
        if 'archive' in dp or '__pycache__' in dp: continue
        for f in fn:
            if f.endswith(('.py','.yaml','.yml','.json','.jsonl','.md','.sh')):
                try: t=open(os.path.join(dp,f),errors='ignore').read()
                except: continue
                ids.update(re.findall(r"[A-Za-z_][A-Za-z_0-9]*",t))
print('ids',len(ids),file=sys.stderr)
# plan-created: any token that appears in text right after NEW or in "NEW <x>" within the whole scope or v12 earlier parts
allplan=''
for p in sorted(os.listdir(root+'/workplans')):
    if p.startswith('valoria_master_workplan'):
        allplan+=open(root+'/workplans/'+p).read()
newtok=set(re.findall(r"NEW[^`\n]{0,40}`([A-Za-z_][\w.:/]*)`",allplan))|set(re.findall(r"`([A-Za-z_][\w.:/]*)`\s*\((?:NEW|new)",allplan))
newsym={t.split('::')[-1].split('.')[0].split('(')[0] for t in newtok}
res=collections.defaultdict(list)
for f in files:
    t=open(root+'/workplans/'+f).read()
    for blk in re.split(r"\n(?=### B\d)",t)[1:]:
        m=re.match(r"### (B\d+[a-zA-Z]*\.[\dR]+)",blk)
        if not m: continue
        pid=m.group(1)
        for w in re.findall(r"^- (?:WHERE|DEPENDS ON|SETTING):(.*)$",blk,re.M):
            for tok in re.findall(r"`([^`]+)`",w):
                if '::' in tok or re.match(r"^[a-z_][a-z_0-9]*\([^)]*\)$",tok) or re.match(r"^[A-Za-z_][A-Za-z_0-9]*$",tok):
                    for part in re.split(r"::",tok):
                        s=re.match(r"[A-Za-z_][A-Za-z_0-9]*",part)
                        if not s: continue
                        s=s.group(0)
                        if len(s)<5 or s in ids or s in newsym or s.lower() in ('none','true','false','import'): continue
                        res[pid].append(s)
for pid,l in res.items(): print(pid,sorted(set(l)))
