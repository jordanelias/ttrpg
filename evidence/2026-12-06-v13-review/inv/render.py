import sys; sys.path.insert(0,'.')
import json,collections,groups
ALL=json.load(open('ALL.json'))
def canon(fl):
    pri=[];aux=[]
    for f in fl:
        if f.startswith('zero-reader'): pri.append('zero-reader'); 
        elif f.startswith('zero-writer'): pri.append('zero-writer')
        elif f.startswith('ships-0/off'): pri.append('ships-0/off')
        elif f.startswith('test-only-caller'): pri.append('test-only-caller')
        elif f.startswith('harness'): pri.append('harness-only')
        else: aux.append(f.replace('aux:',''))
    return sorted(set(pri)),aux
def T(s,n=170):
    s=str(s) if s is not None else ''
    s=s.replace('\n',' ').replace('|','/')
    return s if len(s)<=n else s[:n-1]+'…'
def cc(d):
    if not isinstance(d,dict): return str(d)
    return '/'.join(f"{k[:4] if k!='core' else 'core'}{v}" for k,v in d.items()) or '0'
def rdr(r):
    x=r.get('readers'); nm=r['name']; i=r['id']
    if x is None: return ''
    if i.startswith('K5.'): return f"core-files {x['core_files_outside']} core-refs {x['core_refs_ext']} infile {x['in_file_refs']} harn/tools-files {x['harness+tools_files']} test-refs {x['test_refs']}"
    if i.startswith('K2e.'): return 'py['+cc(x['py'])+'] yaml['+cc(x['yaml'])+']'
    if i.startswith('K8f.'): return 'get['+cc(x['fx.get(literal)'])+'+in-file '+str(x['+inside fixtures.py'])+'] str['+cc(x['str-const elsewhere'])+'] yaml['+cc(x['named in yaml'])+']'
    if i.startswith('K8r.'):
        a=x['accessor-literal sites core/harness/tools']; return f"accessor-literals core/harn/tools {a[0]}/{a[1]}/{a[2]}; other-str[{cc(x['other str-const'])}]; at {', '.join(x['first sites'][:2])}"
    if i.startswith(('K6.','K7.','K4.')) and 'in_file' in x: return f"infile {x['in_file']} ext[{cc(x['ext'])}]"
    if 'in-file refs' in x: return f"infile {x['in-file refs']} ext[{cc(x['external'])}]"
    return rd(x)
def rdw(r):
    x=r.get('writers')
    if x is None: return ''
    if r['id'].startswith('K8f.'): return 'sets['+cc(x['sweep/ctor sets'])+']' if x['sweep/ctor sets'] else ''
    return rd(x)
def rd(x):
    if x is None: return ''
    return T(json.dumps(x,separators=(',',':'),default=str,ensure_ascii=False),150)
for r in ALL:
    r['pri'],r['aux']=canon(r.get('flags') or [])
    r['kk']=str(r['kind'])
    if r['kk']=='2e': r['kk']='2'
# ids unique check
ids=collections.Counter(r['id'] for r in ALL); assert all(v==1 for v in ids.values()),[k for k,v in ids.items() if v>1][:5]
KN={'1':'contract rows','2':'verb table','3':'write gate','4':'decision inputs','5':'query reads','6':'loop effects','7':'seam wrappers','8':'registry loads','9':'module entry points'}
G=groups.G
out=[]
P=out.append
tot=len(ALL)
# ---- Part A totals
P('\n## PART A -- TOTALS\n')
P(f'**Overall total sites: {tot}** (kind 1: {sum(r["kk"]=="1" for r in ALL)}; 2: {sum(r["kk"]=="2" for r in ALL)} (incl. 217 event-kind rows `K2e`, 8 prize rows `K2p`, 23 graded-task route rows `K2g`); 3: {sum(r["kk"]=="3" for r in ALL)}; 4: {sum(r["kk"]=="4" for r in ALL)}; 5: {sum(r["kk"]=="5" for r in ALL)}; 6: {sum(r["kk"]=="6" for r in ALL)}; 7: {sum(r["kk"]=="7" for r in ALL)}; 8: {sum(r["kk"]=="8" for r in ALL)}; 9: {sum(r["kk"]=="9" for r in ALL)}).\n')
P('Sites per group x kind (a site is one row in Part C):\n')
P('| group | '+' | '.join(f'K{k}' for k in KN)+' | total | zero-reader | zero-writer | ships-0/off | test-only-caller | harness-only |')
P('|---|'+'---|'*(len(KN)+6))
for g in G:
    rs=[r for r in ALL if r['group']==g]
    row=[str(sum(r['kk']==k for r in rs)) for k in KN]
    fc=collections.Counter(f for r in rs for f in r['pri'])
    P(f'| {G[g]} | '+' | '.join(row)+f' | **{len(rs)}** | {fc["zero-reader"]} | {fc["zero-writer"]} | {fc["ships-0/off"]} | {fc["test-only-caller"]} | {fc["harness-only"]} |')
fc=collections.Counter(f for r in ALL for f in r['pri'])
P(f'| **ALL** | '+' | '.join(str(sum(r["kk"]==k for r in ALL)) for k in KN)+f' | **{tot}** | {fc["zero-reader"]} | {fc["zero-writer"]} | {fc["ships-0/off"]} | {fc["test-only-caller"]} | {fc["harness-only"]} |')
P('\nFlag counts per kind (rows carrying the flag):\n')
P('| kind | zero-reader | zero-writer | ships-0/off | test-only-caller | harness-only |'); P('|---|---|---|---|---|---|')
for k in KN:
    c=collections.Counter(f for r in ALL if r['kk']==k for f in r['pri'])
    P(f'| K{k} {KN[k]} | {c["zero-reader"]} | {c["zero-writer"]} | {c["ships-0/off"]} | {c["test-only-caller"]} | {c["harness-only"]} |')
# ---- Part B exhaustive flags
P('\n## PART B -- EXHAUSTIVE FLAG LISTS (every site carrying a flag; by flag, then group)\n')
P('Row format: `id | site | file:line | detail`. Detail is the evidence the flag rests on (reference counts, or the sub-case). "aux" flags are listed in Part C only.\n')
def detail(r):
    return T('; '.join([x for x in [('R '+rdr(r)) if r.get('readers') else '', ('W '+rdw(r)) if rdw(r) else '', r['into'] if r['name'].startswith('Fixtures.') else ''] if x]),260)
for flag in ('zero-reader','zero-writer','ships-0/off','test-only-caller','harness-only'):
    rs=[r for r in ALL if flag in r['pri']]
    P(f'\n### B.{flag}  ({len(rs)} sites)\n')
    for g in G:
        gr=[r for r in rs if r['group']==g]
        if not gr: continue
        P(f'\n**{G[g]}** ({len(gr)})\n')
        for r in sorted(gr,key=lambda r:(r['kk'],r['id'])):
            fx=[f for f in r.get('flags') or [] if f.startswith(flag.split('/')[0]) or f.startswith('ships')]
            extra=('; flag-text: '+T('; '.join(f for f in fx),110)) if fx and fx!=[flag] else ''
            P(f'- `{r["id"]}` {T(r["name"],110)} | {r["loc"]} | {detail(r)}{extra}')
open('partAB.md','w').write('\n'.join(out))
# ---- Part C per group
out2=[]
P=out2.append
P('\n## PART C -- SITES BY GROUP\n')
P('Row format: `id | site | file:line | IN (what goes in) | OUT (what comes out) | readers | writers | flags`. `readers`/`writers` JSON are reference counts as defined in the head. `flags` = primary flags then `aux:` flags. IN/OUT strings are cut at 170 chars with `…` (TRUNCATION: full text is at the file:line).\n')
for g in G:
    rs=[r for r in ALL if r['group']==g]
    P(f'\n### {G[g]} -- {len(rs)} sites\n')
    for k in KN:
        ks=[r for r in rs if r['kk']==k]
        if not ks: continue
        P(f'\n#### {G[g].split()[0]} / K{k} {KN[k]} ({len(ks)})\n')
        for r in sorted(ks,key=lambda r:(r['id'].split('.')[0],int(r['id'].split('.')[1]))):
            fl=', '.join(r['pri']+['aux:'+a for a in r['aux']])
            P(f'- `{r["id"]}` {T(r["name"],100)} | {r["loc"]} | IN {T(r.get("into"),170)} | OUT {T(r.get("out"),170)} | R {T(rdr(r),150)} | W {T(rdw(r),120)} | {T(fl,200)}'+(f' | {T(r["note"],120)}' if r.get('note') else ''))
open('partC.md','w').write('\n'.join(out2))
print(len(open('partAB.md').read()),len(open('partC.md').read()))
