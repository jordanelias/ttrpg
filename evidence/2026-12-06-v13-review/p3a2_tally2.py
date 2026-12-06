import re,collections
groups={'B23':['v12_part37'],'B30':['v12_part37_cont'],'B33':['v12_part38','v12_part38_cont'],'B36':['v12_part39'],'B31':['v12_part39_cont'],'B38':['v12_part40','v12_part40_cont','v12_part41','v12_part41_cont'],'B39':['v12_part42','v12_part42_cont'],'B40':['v12_part43','v12_part43_cont'],'B98':['v12_part44','v12_part44_cont','v12_part44_cont2'],'B99':['v12_part44_cont3'],'B47':['v13_part1'],'B42':['v13_part2'],'B43':['v13_part3'],'B44f':['v13_part4a'],'B44w':['v13_part4b'],'B45':['v13_part5']}
def classify(state,ct,pid):
    s=state.upper()
    if pid.endswith('.99'): return 'close(.99)'
    if s.startswith('POINTER'): return 'pointer'
    if s.startswith('READING'): return 'reading'
    if s.startswith('DESIGN'): return 'design'
    if s.startswith('BLOCKED') or s.startswith('RETIRED'): return 'blocked/retired'
    if s.startswith('LEDGER'): return 'ledger'
    if s.startswith('HELD'): return 'held'
    if 'FLIP' in s: return 'flip(dial)'
    if s.startswith('CONTENT'): return 'content(data)'
    c=ct
    if c.startswith('small build') or c.startswith('build') or c.startswith('content and a small') or 'small build' in c: return 'new-code build'
    if c.startswith('edit') or c.startswith('small edit') or c.startswith('small') or c.startswith('trivial'): return 'edit'
    if c.startswith('content'): return 'content(data)'
    if c.startswith('calibration'): return 'flip(dial)'
    return 'build-unclassed'
def read(f):
    if f=='v13_part4a': 
        t=open('valoria_master_workplan_v13_part4.md').read(); i=t.index('## Batch B44w'); return t[:i]
    if f=='v13_part4b':
        t=open('valoria_master_workplan_v13_part4.md').read(); i=t.index('## Batch B44w'); return t[i:]
    return open(f'valoria_master_workplan_{f}.md').read()
allrows={}
for b,fs in groups.items():
    cnt=collections.Counter(); rows=[]
    for f in fs:
        txt=read(f)
        blocks=re.split(r"\n(?=### B\d+[a-zA-Z]*\.[\dR]+[a-z]?\b|### B44[fw]\.99)",txt)
        for blk in blocks[1:]:
            h=blk.split('\n',1)[0]
            m=re.match(r"### (B\d+[a-zA-Z]*\.[\dR]+[a-z]?)",h)
            if not m: m=re.match(r"### (B44[fw]\.99)",h)
            pid=m.group(1)
            st=re.search(r"· (BUILD[^·]*|CONTENT[^·]*|POINTER[^·]*|READING[^·]*|DESIGN-FIRST|BLOCKED[^·]*|RETIRED[^·]*|HELD[^·]*|LEDGER[^·]*)·",h)
            state=st.group(1).strip() if st else ''
            c=re.search(r"^- COST and TIER:\s*([^;\n]*)",blk,re.M)
            ct=c.group(1).strip().lower() if c else ''
            k=classify(state,ct,pid); cnt[k]+=1; rows.append((pid,k,state[:30],ct[:40]))
    allrows[b]=rows
    print(b,len(rows),dict(cnt))
import json; json.dump(allrows,open('/tmp/claude-0/s/820534643000/scratchpad/p3a2_rows.json','w'))
