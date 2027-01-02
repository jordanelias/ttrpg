"""Read the worlds `play.py` saved in the folder WORLDS names (default: the working directory)."""
import pickle
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 3)))
from types import SimpleNamespace
AT = os.environ.get('WORLDS', '.')
def load(seed, k):
    """.persons, .fixtures, .acts, .propositions of world `seed` after `k` seasons (0 = first day)."""
    with open(f'{AT}/w{seed}_{k}.pkl', 'rb') as f:
        return SimpleNamespace(**{n: pickle.loads(b) for n, b in pickle.load(f).items()})
def answers(seed):
    with open(f'{AT}/a{seed}.pkl', 'rb') as f:
        return pickle.load(f)
