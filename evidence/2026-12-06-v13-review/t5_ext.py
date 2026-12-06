import re,sys,glob
batch=sys.argv[1]; files=sys.argv[2:]
for f in files:
    txt=open(f).read().split('\n')
    cur=None;buf=[]
    out=[]
    for i,l in enumerate(txt,1):
        if l.startswith('### B'):
            if cur: out.append((cur,buf))
            cur=(f.split('workplan_v12_')[1],i,l);buf=[]
        elif cur: buf.append(l)
    if cur: out.append((cur,buf))
    for (c,buf) in out:
        print('=====',c[0],c[1],c[2][:160])
        for l in buf:
            if l.startswith('- ADVANCES') or l.startswith('- SOURCE'):
                print(l[:420])
        # instruction first lines
        j=[k for k,l in enumerate(buf) if l.startswith('- INSTRUCTION')]
        if j:
            seg=buf[j[0]:j[0]+7]
            for l in seg: print('   ',l[:330])
