"""chron_head.py -- puts a one-table season summary near the head of each chronicle. PYTHONHASHSEED=0 python harness/chron_head.py"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import compare

for f, run, lo, hi in (("chronicle_seed0.md", "seed0", 1, 8), ("chronicle_seed0_part2.md", "seed0", 9, 16), ("chronicle_seed1.md", "seed1", 1, 8),
                       ("chronicle_seed2.md", "seed2", 1, 8), ("chronicle_seed3.md", "seed3", 1, 8)):
    p = os.path.join(HERE, "..", f)
    if not os.path.exists(p):
        continue
    s = open(p).read()
    if "## The seasons at a glance" in s:
        continue
    t = compare.table(run, hi)
    t = t[:2] + [l for l in t[2:] if lo <= int(l.split("|")[1]) <= hi]
    block = "## The seasons at a glance\n\n" + "\n".join(t) + "\n\n"
    i = s.index("## At ")
    open(p, "w").write(s[:i] + block + s[i:])
    print(f, len(t) - 2)
