import ast, sys, pathlib, collections
root = pathlib.Path('/home/user/ttrpg/engine/season')
pq = ast.parse((root/'queries/person_q.py').read_text())
pq_funcs = {n.name for n in pq.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
# which person_q functions read `.ledger` (directly) 
ledger_readers = set()
for n in pq.body:
    if isinstance(n, ast.FunctionDef):
        src = ast.unparse(n)
        if '.ledger' in src or 'ledger' in [a.arg for a in n.args.args] or 'claims' in [a.arg for a in n.args.args]:
            ledger_readers.add(n.name)
files = sorted(root.glob('decision/*.py')) + [root/'loop/deliberate.py']
uses = collections.defaultdict(list)
for f in files:
    t = ast.parse(f.read_text())
    imported = set()
    for n in ast.walk(t):
        if isinstance(n, ast.ImportFrom) and n.module and 'person_q' in n.module:
            for a in n.names: imported.add(a.asname or a.name)
    for n in ast.walk(t):
        if isinstance(n, ast.Call):
            fn = n.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else None)
            if name in imported:
                uses[name].append(f"{f.relative_to(root)}:{n.lineno}")
for k in sorted(uses):
    print(('L ' if k in ledger_readers else '  ') + k, len(uses[k]), uses[k][:4])
print('imported-but-not-called:')
for f in files:
    t = ast.parse(f.read_text())
    for n in ast.walk(t):
        if isinstance(n, ast.ImportFrom) and n.module and 'person_q' in n.module:
            for a in n.names:
                nm = a.asname or a.name
                if nm not in uses and not nm.isupper(): print('  ', f.name, nm)
