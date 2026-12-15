"""Edits on the r1 draft text. Each edit names what it lands (a verifier row, a 688/ERS row, a design move) and its anchor must be unique."""
R1 = open('/home/user/ttrpg/evidence/2026-12-15-v15-integration/harmonise/v16_DRAFT_r1_superseded.md').read()
T = {'t': R1}
FAIL = []; LANDED = []   # (source id, where, what)
def rep(src, old, new, where=''):
    t = T['t']; n = t.count(old)
    if n != 1:
        FAIL.append((src, n, old[:70])); return
    T['t'] = t.replace(old, new); LANDED.append((src, where, new[:90] if new else '(removed)'))
def rep_all(src, old, new, where=''):
    t = T['t']; n = t.count(old)
    if n < 1:
        FAIL.append((src, n, old[:70])); return
    T['t'] = t.replace(old, new); LANDED.append((src, where, f'{n} places'))
