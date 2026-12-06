import re,sys
pre=sys.argv[1]; files=sys.argv[2:]
keys=('- SOURCE','- ADVANCES','- STOPS IF','- CONTROL','- FALSIFIER','- WHERE','- GATE','- COST')
for f in files:
    cur=None
    for i,l in enumerate(open(f).read().split('\n')):
        m=re.match(r'### ('+pre+r'\.\d+)\b',l)
        if m: cur=m.group(1); print("\n"+l[:230]); continue
        if l.startswith('## ') or l.startswith('| STOP'): cur=None
        if cur and l.startswith(keys): print("  "+l[:430])
