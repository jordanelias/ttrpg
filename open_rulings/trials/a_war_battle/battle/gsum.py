import json,sys
from collections import defaultdict
d=defaultdict(list)
for l in open(sys.argv[1]):
    if l.startswith('G '): x=json.loads(l[2:]); d[tuple(x[:3])].append(x)
    else: print('??',l[:200])
for k,v in sorted(d.items()):
    r=[sum(x[3][i] for x in v) for i in range(4)]; q=[sum(x[4][i] for x in v) for i in range(4)]; m=len(v)
    print(f"{k[0]:6s} {k[1]} v {k[2]}\n      given first: {r[0]}-{r[1]} both {r[2]} none {r[3]} | given second: {q[1]}-{q[0]} both {q[2]} none {q[3]} | together {r[0]+q[1]}-{r[1]+q[0]} both {r[2]+q[2]} none {r[3]+q[3]} | steps {[x[5] for x in v]+[x[6] for x in v]} | lost {sum(x[7]+x[9] for x in v)/2/m:.1f}% v {sum(x[8]+x[10] for x in v)/2/m:.1f}%")
