"""Parse an aperture baseline file: per realm seed, PER VERB funnel and event counts."""
import re, sys, json
def parse(path):
    out = {}; seed = None; kind = None
    for l in open(path):
        m = re.match(r'(REALM|SPINE) — seed (\d+), (\d+) season', l)
        if m:
            kind = m.group(1); seed = int(m.group(2)); 
            if kind == 'REALM': out[seed] = {'verbs': {}, 'events': {}, 'via': {}, 'misc': {}}
            continue
        if l.startswith('POOLED'): kind = None
        if kind != 'REALM': continue
        m = re.match(r'\s+(\S+(?: / \S+)?)\s+R?\s*elig\s+\S+\s+formed\s+(\d+)\s+offered\s+(\d+)\s+att\s+(\d+)\s+ex\s+(\d+)\s+ref\s+(\d+)', l)
        if m: out[seed]['verbs'][m.group(1)] = tuple(int(x) for x in m.groups()[1:]); continue
        m = re.match(r'\s+(\S+(?: / \S+)?)\s+clean\s+(\d+)\s+kinds \S+\s+wrote \S+\s+one \S+\s+via\s+(\d+)\s+(\S.*)?$', l)
        if m: out[seed]['via'][m.group(1)] = (int(m.group(3)), (m.group(4) or '').strip()); continue
        m = re.match(r'\s+([a-z_]+\.[a-z_]+)\s+events\s+(\d+)\s+acts\s+(\d+)\s+no-act\s+(\d+)', l)
        if m: out[seed]['events'][m.group(1)] = int(m.group(2)); continue
        m = re.match(r'\s+FOUGHT FIELDS\s+won\+lost\+drawn (\d+)\s+unopposed (\d+)\s+stance receipts on the losing side (\d+)', l)
        if m: out[seed]['misc']['fields'] = tuple(int(x) for x in m.groups()); continue
        m = re.match(r'\s+runs \d+ · deaths (\d+)', l)
        if m: out[seed]['misc']['deaths'] = int(m.group(1)); continue
        m = re.match(r'\s+CONTROL  populated.run acts (\d+)', l)
        if m: out[seed]['misc']['acts'] = int(m.group(1))
    return out
if __name__ == '__main__':
    B = '/home/user/ttrpg/evidence/2026-12-15-v15-integration/baseline_main_e041d6b/'
    for k in (2, 4):
        d = parse(B + f'aperture_{k}seasons_seeds012.txt')
        json.dump({str(s): {a: ({x: list(y) if isinstance(y, tuple) else y for x, y in b.items()}) for a, b in v.items()} for s, v in d.items()}, open(f'base{k}.json', 'w'))
        print(f'== {k} seasons: seeds', sorted(d), 'verbs per seed', [len(d[s]['verbs']) for s in sorted(d)], 'acts', [d[s]['misc'].get('acts') for s in sorted(d)])
        print('fields (won+lost+drawn, unopposed, loser stance receipts):', [d[s]['misc'].get('fields') for s in sorted(d)], 'deaths', [d[s]['misc'].get('deaths') for s in sorted(d)])
        ev = ['war.declared','field.won','field.lost','field.unopposed','person.died','transfer.made','case.opened','matter.determined','petition.carried','record.given','covenant.offered','date.fired','army.recruited','conviction.moved','stance.moved','succession.claimed','scar.taken','scar.healed','duty.refused','compliance.withheld','march.declared','conclusion.reached','plot.laid','commitment.made','tenure.closed','accept.declared','duel.yielded','finding.made']
        for e in ev: print(f'  {e:22}', [d[s]['events'].get(e, 0) for s in sorted(d)])
        vs = sorted(d[0]['verbs'])
        ex = {v: [d[s]['verbs'].get(v, (0,0,0,0,0))[3] for s in sorted(d)] for v in vs}
        print('executed-verb count per seed:', [sum(1 for v in vs if ex[v][i] > 0) for i in range(len(d))], 'of', len(vs))
        for v in ['accept','fight','challenge','capture','oblige','move','migrate','transfer','requisition','open_case','determine','dispatch','revoke','convene','confer','establish','issue','research','surveil','thread_read','tie','tend','raze','train','march','commit','petition','give','restore','carry','pardon','forgive','exchange','found','build','work','destroy_record','interrogate','speak','succeed','knot','construe','conspire','declare','arrest','seize','sabotage']:
            print(f'  {v:14} f/o/a/e/r by seed:', [d[s]['verbs'].get(v) for s in sorted(d)], 'via', [d[s]['via'].get(v, ('-',))[0] for s in sorted(d)])
