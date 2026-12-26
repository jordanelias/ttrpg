import os
O = dict(o.split('=') if '=' in o else (o, '1') for o in os.environ.get('VAR', '').split(',') if o)
def apply(o):
    if 'mend' in O:
        import sys, importlib
        for m in ('engine.season.data.rosters','engine.season.decision.options','engine.season.data.verbs'):
            mod = importlib.import_module(m)
            if hasattr(mod,'COHORT_MOVES'): mod.COHORT_MOVES = type(mod.COHORT_MOVES)([*mod.COHORT_MOVES, 'restore'])
    if 'yield' in O:
        from engine.season.data.fixtures import SITE_YIELD
        for k, row in SITE_YIELD.items():
            for g in list(row):
                if g in ('grain','salt'): row[g] = int(round(row[g]*float(O['yield'])))
    if 'grain' in O:
        from engine.season.data.fixtures import SITE_YIELD
        for k, row in SITE_YIELD.items():
            if row.get('grain'): row['grain'] = int(O['grain'])
def world(w, o): pass
