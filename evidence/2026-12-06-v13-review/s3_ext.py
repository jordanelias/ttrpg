import re,sys
files=sys.argv[2:]
pre=sys.argv[1]
for f in files:
    lines=open(f).read().split('\n')
    cur=None
    for i,l in enumerate(lines):
        m=re.match(r'### ('+pre+r'\.\d+)\b(.*)',l)
        if m:
            cur=m.group(1); print(f"\n[{f.split('part')[-1]}:{i+1}] {l[:260]}"); continue
        if cur and (l.startswith('- ADVANCES') or l.startswith('- SERVES') or l.startswith('- REQUIREMENT') ):
            print("  "+l[:700])
