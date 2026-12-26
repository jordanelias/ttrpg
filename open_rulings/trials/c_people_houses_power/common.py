"""Shared by every script here: finds the repository, the folder for saved worlds, and loads one."""
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from collections import Counter,defaultdict
import engine.season.epistemic, engine.season.harness.storybar as SB
from engine.season.state.world import decode
from engine.season.queries import world_q as Q, person_q as PQ, faction_q as FQ
from engine.season.data.verbs import VERB_TABLE
from engine.season.harness.corpus_run import attempts
R=os.environ.get('TRIAL_RUNS') or os.path.join(tempfile.gettempdir(),'rulings_c_runs')   # saved worlds, about 50 to 120 MB each; never committed
os.makedirs(R,exist_ok=True)
_w0={}
def load(s,n,pre='s'):
    if s not in _w0: _w0[s]=SB.build_realm(s,None)
    d=decode(open(f'{R}/{pre}{s}_{n}.bin','rb').read(),_w0[s].fixtures)
    if not hasattr(d,'world'): raise SystemExit(d)
    return d.world
def nm(w,i): return (w.persons[i].name or i) if i in w.persons else i
from engine.season.state.carriers import *
