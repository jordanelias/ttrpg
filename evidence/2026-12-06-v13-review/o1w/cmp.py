import json, sys, os
V18 = ['arrest','confer','convene','dispatch','establish','evade / defy','fight','forgive','found','march','move','requisition','restore','retain','revoke','sabotage','succeed','work']
ANS = ['confer','revoke','comply','evade / defy','accept','arrest','convene','work','restore','march','seize','establish','tend','challenge','conspire','declare','interrogate','migrate','move','requisition','succeed']
arms = sys.argv[1:]
os.chdir('/tmp/claude-0/s/820534643000/scratchpad/o1w')
for arm in arms:
    for s in (0, 1, 2):
        f = f'{arm}_{s}.json'
        if not os.path.exists(f): continue
        r = json.load(open(f)); pv = r['per_verb']
        def stk(v):
            d = pv.get(v)
            if not d: return '-'
            n = sum(c for k, c in d['sig'].items() if len(k) == 7 and k[6] != '.')
            return f"{n}/{d['formed']}"
        att18 = {v: r['attempted'].get(v, 0) for v in V18 if r['attempted'].get(v, 0)}
        attans = {v: r['attempted'].get(v, 0) for v in ANS if r['attempted'].get(v, 0)}
        ref = {k: v for k, v in r['refused_kinds'].items() if k in ('succession','confer','tenure','office','establish','march','requisition','convene','work','restore','revoke','arrest','travel','residence','appointment','declare','seize')}
        turn = {k: v for k, v in r['key_kinds'].items() if v and k not in ('argument.won','covenant.offered','plot.laid','duty.taken')}
        print(f"{arm} s{s}: delibs {r['deliberations']} acts {r['acts']} dec {r['decider']} | oblige {r['attempted'].get('oblige',0)} argue {r['attempted'].get('argue',0)} covenant {r['attempted'].get('covenant',0)}")
        print(f"   18-attempted {att18} | answering-attempted {attans}")
        print(f"   turnover events {turn}")
        print(f"   refused(turnover kinds) {ref}  all refused top: {dict(list(r['refused_kinds'].items())[:8])}")
        print(f"   stake-share confer {stk('confer')} succeed {stk('succeed')} march {stk('march')} establish {stk('establish')} convene {stk('convene')} requisition {stk('requisition')} move {stk('move')} revoke {stk('revoke')} work {stk('work')} restore {stk('restore')} conspire {stk('conspire')} challenge {stk('challenge')} tend {stk('tend')} declare {stk('declare')} accept {stk('accept')}")
