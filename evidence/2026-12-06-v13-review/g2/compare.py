"""Equal-horizon comparison of runs (scratch). usage: compare.py K run1.pkl run2.pkl ...  (truncates every run to its first K seasons)"""
import sys, pickle, io, contextlib
sys.path.insert(0, '/tmp/claude-0/s/820534643000/scratchpad/g2')
import analyze as A
K = int(sys.argv[1])
for path in sys.argv[2:]:
    r = pickle.load(open(path, 'rb'))
    r = dict(r); r['snap'] = r['snap'][:K + 1]; r['acts'] = r['acts'][:K]; r['watch'] = r['watch'][:K]; r['kinds'] = r['kinds'][:K]; r['evict'] = r['evict'][:K]
    print(f"######## {path} truncated to {K} seasons (has {len(pickle.load(open(path,'rb'))['acts'])})")
    A.acts_vs_regard(r, r['arm']); A.per_verb_and_reciprocity(r, r['arm']); A.distinctness(r); A.neg_sources(r)
    tot = sum(len(a) for a in r['acts']); from collections import Counter
    vc = Counter(a[2] for acts in r['acts'] for a in acts)
    print("  verbs (all acts):", vc.most_common(14), "total", tot)
