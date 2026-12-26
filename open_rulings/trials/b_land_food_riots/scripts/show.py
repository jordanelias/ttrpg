import os
import json,sys
S=os.environ.get('RUNS','runs')+'/'
at=[int(x) for x in sys.argv[1].split(',')]
for tag in sys.argv[2:]:
    for s in (0,1,2):
        try: rows={r['season']:r for r in map(json.loads,open(f'{S}{tag}_s{s}.jsonl'))}
        except Exception as e: print(tag,s,e); continue
        L=max(rows); fh=next((n for n in sorted(rows) if rows[n]['bands'].get('starving')),None)
        ev={}
        for r in rows.values():
            for k,v in r['ev'].items(): ev[k]=ev.get(k,0)+v
        print(f"{tag:14} s{s} len{L} first hungry {fh} |", ' '.join(f"@{n}:h{rows[n]['heads']}/c{rows[n]['cohorts']},starv{rows[n]['bands'].get('starving',0)},H{rows[n]['cond'].get('harbour')},F{rows[n]['cond'].get('field')},g{rows[n]['grain']},s{rows[n]['salt']}" for n in at if n in rows),'|', {k:ev[k] for k in ev if k.startswith(('riot','petition.','restore','condition.restored','site.','tend.d','work')) or k=='person.died'})
