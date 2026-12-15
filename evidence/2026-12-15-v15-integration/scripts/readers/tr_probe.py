import sys
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.tests import test_k3_thread_sensitivity as K
for ts in (None,29,30,60):
    w=K._world(ts)
    f=K._formed(w)
    try:
        kinds=K._fold_kinds(w)
    except AssertionError as e:
        kinds='REFUSED-before-RESOLVE: '+str(e)[:60]
    print('TS',ts,'formed',f,'fold kinds',kinds)
w=K._world(30)
print('Person has coherence attr:',hasattr(w.persons[K.ACTOR],'coherence'))
import hashlib
h0=w.content_hash(); K._fold_kinds(w); print('hash moved by a thread_read execution:',h0!=w.content_hash())
