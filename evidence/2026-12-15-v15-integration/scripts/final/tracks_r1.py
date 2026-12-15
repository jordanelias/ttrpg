"""r1 draft's handle -> track map (from placed16_raw.json), normalised."""
import json
rows = json.load(open('placed16_raw.json'))
SLT = {('S-R01','readers'):'R01.readers',('S-R01','motion'):'R01.motion',('S-R05','del'):'R05.del',('S-R05','thread'):'R05.thread',
 ('S-R07','ch'):'R07.ch',('S-R07','fi'):'R07.fi',('S-R09','engine'):'R09.engine',('S-R09','mb'):'R09.mb',('S-R09','kernel'):'R09.kernel'}
TRACK = {}
for h, sl, tr, ln, raw in rows:
    if (sl, tr) in SLT: t = SLT[(sl, tr)]
    elif sl == 'S-R04' and tr.startswith('c'): t = 'R04.' + tr
    elif tr == 'closer': t = {'S-R04': 'R04.closer', 'S-R07': 'R07.ch'}[sl]
    else: t = tr
    TRACK[h] = t
for h in ('B44.08', 'B47.01', 'B45.03'): TRACK[h] = 'T0'
TRACK['B44.R2'] = 'R04.c2'
