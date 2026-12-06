import re,collections,json
exec(open('/tmp/claude-0/s/820534643000/scratchpad/p3a2_tally2.py').read().split('allrows={}')[0])
groups['B33']=['v12_part38','v12_part38_cont']
# table states from all files
tabstate={}
import glob
for p in glob.glob('valoria_master_workplan_v1[23]*.md'):
    for l in open(p):
        m=re.match(r"\| (B\d+[a-zA-Z]*\.[\dR]+[a-z]?|B44[fw]\.99) \|",l)
        if m:
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            tabstate[m.group(1)]=c[3] if len(c)>3 else ''
tot={}
for b,fs in groups.items():
    cnt=collections.Counter(); detail=collections.defaultdict(list)
    for f in fs:
        txt=read(f)
        blocks=re.split(r"\n(?=### B\d+[a-zA-Z]*\.[\dR]+[a-z]?\b|### B44[fw]\.99)",txt)
        for blk in blocks[1:]:
            h=blk.split('\n',1)[0]
            m=re.match(r"### (B\d+[a-zA-Z]*\.[\dR]+[a-z]?|B44[fw]\.99)",h); pid=m.group(1)
            state=tabstate.get(pid,'')
            c=re.search(r"^- COST and TIER:\s*([^;\n]*)",blk,re.M)
            ct=c.group(1).strip().lower() if c else ''
            k=classify(state,ct,pid)
            if k=='build-unclassed': k='build?'+ct[:25]
            cnt[k]+=1; detail[k].append(pid)
    print(b,sum(cnt.values()),dict(cnt))
    tot[b]=detail
json.dump(tot,open('/tmp/claude-0/s/820534643000/scratchpad/p3a2_tally3.json','w'))
