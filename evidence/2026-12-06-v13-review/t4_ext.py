import sys,re
f=sys.argv[1]; lo=int(sys.argv[2]) if len(sys.argv)>2 else 0; hi=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
n=int(sys.argv[4]) if len(sys.argv)>4 else 500
lines=open(f).read().split('\n')
for i,l in enumerate(lines,1):
    if i<lo or i>hi: continue
    if l.startswith('### ') or l.startswith('## Batch') or l.startswith('- ADVANCES') or l.startswith('- WHERE') or l.startswith('- COST'):
        print(f"{i}: {l[:n]}")
