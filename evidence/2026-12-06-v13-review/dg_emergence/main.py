import sys
sys.path.insert(0,'/tmp/claude-0/s/820534643000/scratchpad/dg_emergence')
import lib
for n in range(1,13):
    exec(open(f'/tmp/claude-0/s/820534643000/scratchpad/dg_emergence/gen{n}.py').read())
from titles import T
for i,o in enumerate(lib.ROWS,1):
    if i in T: o['title']=T[i]
lib.BAD=[b for b in lib.BAD if not (b[1]=='title')]
lib.dump('/tmp/claude-0/s/820534643000/scratchpad/digest/EMERGENCE.jsonl')
print(len(lib.ROWS))
for b in lib.BAD: print(b[:3],b[3][:140])
