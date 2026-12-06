import json,sys
p='/tmp/claude-0/s/820534643000/scratchpad/digest/verified_2.jsonl'
d=json.load(sys.stdin)
for k,m in (('claim_as_stated',200),('corrected_claim',300),('notes',300)):
    if d.get(k) and len(d[k])>m: print('TOO LONG',k,len(d[k])); sys.exit(1)
open(p,'a').write(json.dumps(d,ensure_ascii=False)+'\n'); print('ok')
