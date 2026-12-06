import json,sys
def add(**r):
    with open('/tmp/claude-0/s/820534643000/scratchpad/digest/verified_5.jsonl','a') as f: f.write(json.dumps(r)+"\n")
