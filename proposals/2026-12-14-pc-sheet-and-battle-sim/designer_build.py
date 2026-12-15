"""designer_build.py — builds the interactive designer page from the repository's own code, into a directory you name.

    python -I designer_build.py OUT_DIR

writes OUT_DIR/index.html (`designer.html.tmpl`, unchanged), OUT_DIR/tree.json (the Python source and data files the designers import, found by importing
`designer_api` and recording what it loads, so the list cannot drift from the code) and OUT_DIR/roster_scores.json (every roster weapon fought against the reference
weapons, the rank table the page places a design in; about a minute). The page runs those files in a Python interpreter in the browser (Pyodide): the engine the
page fights with is the repository's, not a copy written for the page. Nothing here is committed: the outputs are derived, so they are rebuilt, not kept.
PROPOSED, NOT WIRED.
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)

opened = set()


def _hook(event, args):
    if event == 'open' and isinstance(args[0], str) and args[0].startswith(ROOT) and (args[1] in (None, 'r', 'rb', 'rt')):
        opened.add(args[0])


sys.addaudithook(_hook)
import designer_api as A  # noqa: E402  (imported after the hook so its data reads are seen)
import designs as D  # noqa: E402


def build(out):
    os.makedirs(out, exist_ok=True)
    # what was imported (`sys.modules`) and everything else the code opened: the suite and its kit draft are loaded by path, so only the open hook sees them
    # (a module loaded by path may be read from its cached bytecode, so a `.pyc` that was opened stands for its source)
    src = lambda p: os.path.normpath(os.path.join(os.path.dirname(p), '..', os.path.basename(p).split('.')[0] + '.py')) if p.endswith('.pyc') else os.path.normpath(p)
    seen = {src(p) for p in ({m.__file__ for m in sys.modules.values() if getattr(m, '__file__', None) and m.__file__.startswith(ROOT)} | opened)}
    keep = sorted(p for p in seen if os.path.isfile(p) and p != os.path.abspath(__file__))
    files = {os.path.relpath(p, ROOT): open(p, encoding='utf-8').read() for p in keep}
    try:
        sha = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        sha = None
    n = D.DESIGNS['_measure']['weapon_seeds']
    json.dump(dict(files=files, apidir=os.path.relpath(HERE, ROOT), built_from=sha), open(os.path.join(out, 'tree.json'), 'w'), sort_keys=True)
    json.dump(dict(n=n, weapons={k: round(v, 4) for k, v in D.roster_scores(n).items()}), open(os.path.join(out, 'roster_scores.json'), 'w'), sort_keys=True)
    shutil.copyfile(os.path.join(HERE, 'designer.html.tmpl'), os.path.join(out, 'index.html'))
    return len(files)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(f"{build(sys.argv[1])} files into {sys.argv[1]}")
