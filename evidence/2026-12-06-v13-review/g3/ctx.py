"""G3 P5: the sitting's era/regime/strife context. sigma.py hard-codes ERA,REGIME,STRIFE; show (a) the constants, (b) the non-control rows change the rite when fed (EXECUTES, hand-called), (c) no reader picks them from world state."""
from engine.season.data.arrangements import ARRANGEMENTS, CONTEXT
from engine.season.data.fixtures import DEFAULT_FIXTURES
from engine.season.seam.wrappers import sigma
print('constants', sigma.ERA, sigma.REGIME, sigma.STRIFE)
fx=DEFAULT_FIXTURES.sweep("sitting_exchanges",1)
for rid in ('inquisition_hearing','legal_trial','parliamentary_debate'):
    if rid not in ARRANGEMENTS: continue
    row=ARRANGEMENTS[rid]; base=None
    for rg in CONTEXT['regimes']:
        for st in CONTEXT['strife']:
            r=sigma._rite_of(fx,'determine',row,1,CONTEXT['regimes'][rg],CONTEXT['strife'][st])
            sig=(r.standard,round(r.reason_lean,3),r.gravity,r.admits,r.turns)
            lawful=sigma._lawful(CONTEXT['regimes'][rg],row)
            if base is None: base=sig
            print(f'{rid:22} regime={rg:10} strife={st:7} lawful={lawful!s:5} standard={r.standard} reason_lean={round(r.reason_lean,3)} gravity={r.gravity} admits={len(r.admits)} differs_from_crown/peace={sig!=base}')
print('eras rows', {k:v for k,v in CONTEXT['eras'].items()})
