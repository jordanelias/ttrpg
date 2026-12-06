import re,sys,glob
files="""v12_part37 v12_part37_cont v12_part38 v12_part39 v12_part39_cont v12_part40 v12_part41 v12_part42 v12_part43 v12_part44 v12_part44_cont v12_part44_cont2 v12_part44_cont3 v13_part1 v13_part2 v13_part3 v13_part4 v13_part5""".split()
for f in files:
    p=f"valoria_master_workplan_{f}.md"
    print("=====",p)
    for i,l in enumerate(open(p),1):
        m=re.match(r"\| (B\d+[a-zA-Z]*\.[\dR]+[a-z]?) \|",l)
        if m:
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            print(i,c[0],'|',c[1][:110],'|',c[3][:50] if len(c)>3 else '', '|',(c[-1][:90]) )
