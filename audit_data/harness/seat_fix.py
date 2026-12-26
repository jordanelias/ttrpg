"""seat_fix.py -- seat files written before play.py skipped the acts written at world build: say which of the listed acts
those were. PYTHONHASHSEED=0 python harness/seat_fix.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S
from engine.season.boot.realm import build_realm

w = build_realm(0)
for who, pid in (("king", "p_npc_020"), ("duke", "p_npc_052"), ("copyist", "p_npc_088")):
    path = os.path.join(HERE, "..", f"seat_{who}.md")
    if not os.path.exists(path) or "## What the world records" not in open(path).read():
        continue
    c = collections.Counter(a.verb for a in w.acts if a.actor == pid)
    note = (f"\n**Correction to the list above:** {sum(c.values())} acts of this person were written into the world when it was built (day 0: "
            + (", ".join(f"{v} ×{n}" for v, n in c.most_common()) or "none") + "); they were not chosen in this run and should be taken off the counts above.\n")
    s = open(path).read()
    if "**Correction to the list above:**" not in s:
        open(path, "w").write(s + note)
    print(who, dict(c))
