import re,collections
groups={'B23':['v12_part37'],'B30':['v12_part37_cont'],'B33':['v12_part38','v12_part38_cont'],'B36':['v12_part39'],'B31':['v12_part39_cont'],'B38':['v12_part40','v12_part40_cont','v12_part41','v12_part41_cont'],'B39':['v12_part42','v12_part42_cont'],'B40':['v12_part43','v12_part43_cont'],'B98':['v12_part44','v12_part44_cont','v12_part44_cont2'],'B99':['v12_part44_cont3'],'B47':['v13_part1'],'B42':['v13_part2'],'B43':['v13_part3'],'B44':['v13_part4'],'B45':['v13_part5']}
for b,fs in groups.items():
    cnt=collections.Counter(); cost=collections.Counter(); rows=[]
    for f in fs:
        txt=open(f'valoria_master_workplan_{f}.md').read()
        # heading blocks
        blocks=re.split(r"\n(?=### B\d+[a-zA-Z]*\.[\dR]+[a-z]?\b)",txt)
        for blk in blocks[1:]:
            h=blk.split('\n',1)[0]
            m=re.match(r"### (B\d+[a-zA-Z]*\.[\dR]+[a-z]?)",h); pid=m.group(1)
            st=re.search(r"· (BUILD[^·]*|CONTENT[^·]*|POINTER[^·]*|READING[^·]*|DESIGN-FIRST|BLOCKED[^·]*|RETIRED[^·]*|HELD[^·]*|LEDGER[^·]*)·",h)
            state=st.group(1).strip()[:14] if st else '?'
            c=re.search(r"^- COST and TIER:\s*([^;.\n]*)",blk,re.M)
            ct=c.group(1).strip().lower()[:30] if c else '-'
            cnt[state]+=1; cost[ct]+=1; rows.append((pid,state,ct))
    print(b,len(rows),dict(cnt)); print('   cost:',dict(cost.most_common(8)))
