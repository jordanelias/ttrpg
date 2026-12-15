"""Time each distinct conjunct argv of requirements.yaml once (wall seconds), 3 at a time, on the working tree."""
import yaml, collections, subprocess, time, json, os, sys
from concurrent.futures import ThreadPoolExecutor
REPO = '/home/user/ttrpg'
d = yaml.safe_load(open(REPO + '/engine/season/requirements.yaml'))
argvs = collections.OrderedDict()
def walk(o):
    if isinstance(o, dict):
        if 'argv' in o:
            a = o['argv']; a = tuple(a) if isinstance(a, list) else tuple(str(a).split())
            argvs.setdefault(a, []).append(o.get('id'))
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(d)
env = dict(os.environ, PYTHONHASHSEED='0')
def run(item):
    a, ids = item
    t = time.time()
    try:
        r = subprocess.run(list(a), cwd=REPO, env=env, capture_output=True, text=True, timeout=2400)
        rc = r.returncode; tail = (r.stdout + r.stderr)[-300:]
    except subprocess.TimeoutExpired:
        rc = 'TIMEOUT(2400s)'; tail = ''
    dt = round(time.time() - t, 1)
    rec = dict(ids=ids, argv=' '.join(a), seconds=dt, rc=rc, tail=tail)
    open('price.jsonl', 'a').write(json.dumps(rec) + '\n')
    return rec
t0 = time.time()
with ThreadPoolExecutor(3) as ex: res = list(ex.map(run, argvs.items()))
open('price_done.txt', 'w').write(f'wall {round(time.time()-t0,1)} s, 3 at a time; sum of singles {round(sum(r["seconds"] for r in res),1)} s\n')
