import re, subprocess, sys
path = sys.argv[1]
t = open(path).read()
refs = []
for line in t.split('\n'):
    last = None
    for m in re.finditer(r'workplans/([\w.\-]+\.md)(#[\w.]+)?|`(_part[\w]+\.md)#([\w.]+)`|`#([\w.]+)`', line):
        if m.group(1):
            last = m.group(1)
            if m.group(2): refs.append((last, m.group(2)[1:]))
        elif m.group(3):
            if last:
                last = re.sub(r'_part.*$', '', last) + m.group(3)
                refs.append((last, m.group(4)))
        elif m.group(5) and last:
            refs.append((last, m.group(5)))
cache = {}
bad = []
for f, h in sorted(set(refs)):
    if f not in cache:
        r = subprocess.run(['git', '-C', '/home/user/ttrpg', 'show', f'81e389745:workplans/{f}'], capture_output=True, text=True)
        cache[f] = r.stdout if r.returncode == 0 else None
    body = cache[f]
    if body is None: bad.append((f, h, 'no file'))
    elif not re.search(re.escape(h) + r'(?![\d])', body): bad.append((f, h, 'no handle'))
print(len(set(refs)), 'FORK refs;', len(bad), 'unresolved'); [print(' ', b) for b in bad]
