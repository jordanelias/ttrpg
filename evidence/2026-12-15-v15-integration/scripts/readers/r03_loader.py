# Does removing `duty.refused` from oblige's emits_on_refusal (S-R03.02, as the card words it) load?
import sys, re
from pathlib import Path
import engine.season.data.verbs as V
src = V.VERB_TABLE_YAML.read_text()
# naive: delete the three keyed lines that name duty.refused in the oblige row only
i = src.index('  - verb:        "oblige"')
j = src.index('  - verb:        "open_case"')
row = src[i:j]
new = row
for k in ("write", "counterparty", "sequence"):
    new = re.sub(rf'(      {k}:\s+)\["duty.refused"\]', rf'\1[]', new)
assert new != row
patched = src[:i] + new + src[j:]
orig = V.load_yaml
def fake(text, *a, **k):
    return orig(patched if text == src else text, *a, **k)
V.load_yaml = fake
try:
    V._load_verb_table()
    print("LOADS with duty.refused removed from write/counterparty/sequence")
except BaseException as e:
    print("REFUSES:", type(e).__name__, str(e)[:600])
