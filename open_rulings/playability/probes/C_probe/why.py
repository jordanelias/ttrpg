import sys; sys.path.insert(0,'/tmp/claude-0/s/236039572914/scratchpad/C_probe')
from paired import *
import collections
for name,a,b in [('heavy1500 v levy3000',[('heavy_infantry',1500)],[('levy',3000)]),('pike v cav',[('pike',2000)],[('cavalry',2000)])]:
    for s in range(3):
        o=field(oob(a),oob(b),s)
        kinds=collections.Counter((d[4],d[2],d[5]) for d in o.report.draws)
        print(name,s,o.ended,o.ticks,o.bouts,'A',o.attacker.share,o.attacker.routed,'B',o.defender.share,o.defender.routed)
        print('  phases',[(p.phase,p.attacker,p.defender,p.flanked) for p in o.report.phases])
        print('  draws',dict(kinds))
