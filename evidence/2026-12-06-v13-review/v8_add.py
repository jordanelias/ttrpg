import json,sys
p='/tmp/claude-0/s/820534643000/scratchpad/digest/verified_4.jsonl'
def add(**k):
    with open(p,'a') as f: f.write(json.dumps(k)+"\n")
