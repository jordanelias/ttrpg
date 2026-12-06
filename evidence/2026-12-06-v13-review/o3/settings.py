import re,sys
sys.path.insert(0,'.')
from engine.season.seam.wrappers import sigma
from engine.season.data.fixtures import REALM_FIXTURES
import engine.season.data.fixtures as F
src=open('modules/social_contest/proceeding.py').read()
ev=open('modules/social_contest/evidence.py').read()
names=sigma.PROCEEDING_SETTINGS+sigma.HEARING_SETTINGS
print(len(sigma.PROCEEDING_SETTINGS), len(sigma.HEARING_SETTINGS))
fx=REALM_FIXTURES
for n in names:
    c=len(re.findall(r'["\']%s["\']'%n, src))+len(re.findall(r'["\']%s["\']'%n, ev))
    a=len(re.findall(r'\.%s\b'%n, src))
    try: v=fx.get(n)
    except Exception as e: v=repr(e)
    print(f"{n:16s} str={c} attr={a} realm={v}")
