"""stress_table.py -- the two tables stress.md uses (the run, then seed 0). PYTHONHASHSEED=0 python harness/stress_table.py RUN"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import compare, render as R

name = sys.argv[1]
n = len(R.digests(os.path.join(HERE, "..", "runs", name))) - 1
print(f"\n**{name}:**\n")
print("\n".join(compare.table(name)))
print("\n**seed 0 (control), same seasons:**\n")
print("\n".join(compare.table("seed0", n)))
print()
