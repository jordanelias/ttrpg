import re,sys
files=sys.argv[1:]
for f in files:
    L=open(f).read().split('\n')
    cur=None
    def flush():
        if cur: print(' | '.join(cur))
    for l in L:
        m=re.match(r'### (B\d+\.\d+) — (.*?) · (.*)$',l)
        if m:
            flush()
            hd=m.group(3).split(' · ')
            cur=[m.group(1),m.group(2)[:90],' · '.join(hd[-3:])[:80]]
            continue
        if cur is None: continue
        if l.startswith('- ADVANCES'): cur.append('ADV:'+l[11:200])
        elif l.startswith('- WHERE'):
            cur.append('WHERE:'+l[8:230])
        elif l.startswith('- LEAST'): cur.append('LEAST:'+l[:120])
    flush()
