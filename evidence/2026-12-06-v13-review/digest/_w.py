import json,sys
def w(**k):
    open('/tmp/claude-0/s/820534643000/scratchpad/digest/verified_1.jsonl','a').write(json.dumps(k,ensure_ascii=False)+"\n")
