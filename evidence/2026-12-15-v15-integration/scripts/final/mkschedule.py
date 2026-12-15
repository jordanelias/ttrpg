"""Second Fable: SCHEDULE.md, cut verbatim from the built plan's section 3."""
import os, re
OUT = os.environ.get('V16OUT', '/tmp/claude-0/s/289966943522/scratchpad/fable2/out/')
FIN = os.environ.get('V16FIN', '/tmp/claude-0/s/289966943522/scratchpad/fable2/outfin/')
t = open(OUT + '2026-12-15-workplan-v16-definitive.md').read()
def cut(a, b):
    i = t.index(a); j = t.index(b, i)
    return t[i:j].rstrip() + '\n'
L = ['# SCHEDULE for workplan v16 (the final assignment)', '',
     'Reference only (CLAUDE.md §0.05); feeds no tool; deleted with this folder. Cut verbatim from §3 of `proposals/2026-12-15-workplan-v16-definitive.md` as rebuilt on 2026-12-15, so that the schedule can be read on one page. The plan governs; if the two differ, this file is stale. Recomputed by script on the final track map (CHECKS 2 and 3).', '',
     '## In five lines', '',
     re.search(r'\*\*In one paragraph\.\*\*.*', t).group(0).replace('**In one paragraph.** ', ''), '']
L.append(cut('**Layers** (a PR sits', '### 3.2 The graph between rows'))
L.append(cut('### 3.3 The critical path, before and after', '### 3.5 The bottlenecks'))
L.append(cut('### 3.7 Serial constraints kept, each with its evidence', '### 3.10 The long sessions'))
m = re.search(r'\*\*The \d+ arrows that no other path implies:\*\*', t).group(0)
L.append('### Every arrow\n\n' + cut(m, '**Layers** (a PR sits'))
open(FIN + 'SCHEDULE.md', 'w').write('\n'.join(L).rstrip('\n') + '\n')
print('SCHEDULE', sum(x.count('\n') + 1 for x in L))
