import subprocess, re, sys
def show(f, h, n=14, width=420):
    t = subprocess.run(["git","show",f"81e389745:workplans/{f}"],capture_output=True,text=True,cwd="/home/user/ttrpg").stdout
    if not t: print(f"!! {f} MISSING"); return
    lines = t.splitlines()
    idx = [i for i,l in enumerate(lines) if re.match(rf"^#+ {re.escape(h)}\b", l)]
    if not idx: print(f"!! {h} header absent in {f}"); return
    i = idx[0]
    out=[lines[i][:width]]
    for l in lines[i+1:i+n]:
        if l.startswith("### ") or l.startswith("## "): break
        if re.match(r"^- (GATE|DEPENDS ON|INSTRUCTION|SETTING|SETTINGS|OWNER|LANDS IT|FALSIFIER|HASH)", l) or "ABSENT" in l[:20]:
            out.append("   "+l[:width])
    print("\n".join(out)); print()
for f,h in [(a.split(":")[0], a.split(":")[1]) for a in sys.argv[1:]]:
    show(f,h)
