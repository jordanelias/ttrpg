cd @WORK@; for i in 0 1 2 3; do env PYTHONHASHSEED=0 "$@" timeout 110 python3 bias.py $((i*12)) 12 2>&1 | tail -1 & done | python3 -c "
import sys,json
from collections import Counter
c=Counter()
for l in sys.stdin:
    if l.startswith('J '): c.update(json.loads(l[2:]))
    else: print(l.strip()[:300])
for k in sorted(c): print(f'{k}: {c[k]}',end=' ; ')
print()"
