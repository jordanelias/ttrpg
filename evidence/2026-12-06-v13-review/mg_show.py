import sys,json
exec(open('/tmp/claude-0/s/820534643000/scratchpad/mg_load.py').read())
for i in sys.argv[1:]:
    r=byid[i]; e=r['evidence']
    print(f"## {i} {r['kind']} {r['status']} owner={r['owner']} layer={r['layer']} nj={r['needs_jordan']} nv={r.get('needs_verification',False)}")
    print("  T:",r['title'])
    print("  EV:",e['grade'],e.get('seeds'),e.get('seasons'),'ctl' if e.get('control') else '', '|', '; '.join(c[:120] for c in e['cites'][:3]))
    print("  SRC:",', '.join(r['sources'])[:300])
    print("  VB:",r['verified_by'])
    print("  FIX:",r['fix']['form'],r['fix']['est_lines'],r['fix']['grounded'],'|',(r['fix']['text'] or '')[:300])
    print("  CAR:",r['carrier'][:4], " DEP:",r['dependencies'][:6])
    print("  N:",(r.get('notes') or '')[:300])
    if r.get('conflicts'): print("  CONF:",json.dumps(r['conflicts'])[:700])
    if r.get('killed_by'): print("  KB:",r['killed_by'])
