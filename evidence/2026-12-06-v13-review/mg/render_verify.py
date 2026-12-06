import json,re
S='/tmp/claude-0/s/820534643000/scratchpad'
rows=[json.loads(l) for l in open(S+'/digest/MERGED.jsonl')]
def l1(o): return bool(re.search(r'(^|[^0-9])1(-amend)?\b',str(o['layer']).split(';')[0])) or '1-amend' in str(o['layer'])
def score(o):
    el=abs(o['fix'].get('est_lines') or 0)
    pos=len(o['carrier'])
    s=el+15*pos+(60 if l1(o) else 0)+(30 if o['needs_jordan'] else 0)+(25 if o['kind'] in ('DEFECT','PLAN-DEFECT','GAP','MISOWNED') else 0)
    return s
cand=[]
for o in rows:
    g=o['evidence']['grade']
    decision = o['kind']!='HOLDS' and o['status'] in ('OPEN','NARROWED') and (o['fix']['form']!='NONE' or o['carrier'] or o['needs_jordan'])
    if o.get('needs_verification') or (g=='PARTIAL' and decision):
        cand.append(o)
cand.sort(key=lambda o:-score(o))
out=["# VERIFY — rows to read in full before they may drive a plan edit (merge agent)","",
"Selection: every merged row with needs_verification (best grade GREP or CLAIM), plus every decision-bearing row (not HOLDS; OPEN or NARROWED; a fix form other than NONE, a carrier, or needs_jordan) whose best grade is PARTIAL.",
"Rank: consequence score = |est_lines| + 15 x carrier positions + 60 if Layer 1 (or 1-amend) + 30 if needs_jordan + 25 if DEFECT/PLAN-DEFECT/GAP/MISOWNED. The score orders the reading; it is not a priority for the plan.",
"Each entry: rank. id [grade, kind, status] title — owner; est lines (grounded?); carriers; layer — OPEN: the files/lines to read (the row's own cites, then the owner).",""]
for n,o in enumerate(cand,1):
    cites=[c for c in o['evidence']['cites']][:5]
    car=", ".join(c.split(' (')[0] for c in o['carrier'][:4])+(f" (+{len(o['carrier'])-4})" if len(o['carrier'])>4 else "")
    fl=[f for f in o['flags'] if f.startswith(('HOLDS','CONTRA','SEE_CON','CARRIER','VERDICT'))]
    out.append(f"{n}. **{o['id']}** [{o['evidence']['grade']}, {o['kind']}, {o['status']}] {o['title']} — owner `{o['owner']}`; est {o['fix'].get('est_lines')} ({'grounded' if o['fix'].get('grounded') else 'ungrounded'}); carriers: {car or 'none'}; layer {o['layer']}" + (f"; flags {fl}" if fl else "") + (f"; merged_from {o['merged_from']}" if len(o['merged_from'])>1 else ""))
    out.append("   - OPEN: " + " | ".join(cites) + (f" | then the owner `{o['owner']}`" if o['owner'] else ""))
import collections
c=collections.Counter(o['evidence']['grade'] for o in cand)
out+=["",f"Totals: {len(cand)} rows ({dict(c)}); needs_verification {sum(1 for o in cand if o.get('needs_verification'))}; PARTIAL decision-bearing {sum(1 for o in cand if not o.get('needs_verification'))}."]
open(S+'/digest/VERIFY.md','w').write("\n".join(out)+"\n")
print(len(cand),dict(c))
