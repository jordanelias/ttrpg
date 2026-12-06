import re,glob,json,collections,os
W='/home/user/ttrpg/workplans/'
open_b=json.load(open('p3b_open.json'))
init={}
for l in open('x_plan.md').read().split('\n')[62:100]:
    c=[x.strip() for x in l.split('|')]
    if len(c)>3 and c[1] in open_b:
        for fn in re.findall(r'valoria_master_workplan_\w+\.md',c[3].split('(heading')[0]):
            hd=re.findall(r'heading `workplans/(valoria_master_workplan_\w+\.md)',c[3])
            if fn not in hd and fn not in init: init[fn]=c[1]

files=sorted(glob.glob(W+'valoria_master_workplan_v12_part*.md')+glob.glob(W+'valoria_master_workplan_v13_part*.md'))
cur=None
rows=[]  # (batch,file,symbols,loc)
FEXT=r'(?:py|yaml|yml|json|md|jsonl|gd|txt)'
tokre=re.compile(r'`([^`]+)`')
for f in files:
    cur=init.get(os.path.basename(f))
    for i,l in enumerate(open(f).read().split('\n'),1):
        m=re.match(r'^## Batch (\S+)',l)
        if m: cur=m.group(1); continue
        if re.match(r'^## ',l) and not l.startswith('## Batch'): 
            m2=re.match(r'^## (B98)\b',l)
            if m2: cur='B98-dials'
            continue
        if cur in open_b and re.match(r'^- (WHERE|SETTING)\b',l.lstrip()):
            # split into clauses by ';' at top level
            txt=re.split(r'WHERE|SETTING',l,1)[1]
            depth=0;clauses=[];buf=''
            for ch in txt:
                if ch=='(':depth+=1
                if ch==')':depth-=1
                if ch==';' and depth==0: clauses.append(buf);buf=''
                else: buf+=ch
            clauses.append(buf)
            for c in clauses:
                toks=tokre.findall(c)
                fl=[t for t in toks if re.search(r'\.'+FEXT+r'$',t.split('::')[0]) and ' ' not in t]
                if not fl: continue
                # symbols = backticked tokens that are not files
                syms=[t for t in toks if t not in fl]
                for fn in fl[:1]:
                    fname=fn.split('::')[0]
                    if '::' in fn: syms=[fn.split('::')[1]]+syms
                    rows.append((cur,fname.replace('engine/season/',''),syms,f'{os.path.basename(f)}:{i}'))
json.dump(rows,open('p3b_where.json','w'))
bf=collections.defaultdict(set)
for b,fn,s,loc in rows: bf[fn].add(b)
print(len(rows),'where-clauses',len(bf),'files')
cnt=collections.Counter(b for b,*_ in rows)
print(cnt)
hot=sorted(bf.items(),key=lambda kv:-len(kv[1]))
for fn,bs in hot[:30]: print(len(bs),fn)
