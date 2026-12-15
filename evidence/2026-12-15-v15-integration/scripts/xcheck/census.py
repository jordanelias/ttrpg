import re, json, glob, collections
H={}  # handle -> (file, line)
for f in sorted(glob.glob('v14/*.md')):
    for i,l in enumerate(open(f), start=1):
        m=re.match(r'#{3,4} (B\d+[A-Za-z]*\d*[A-Za-z]?\.[0-9A-Za-z]+)\b', l)
        if m: H[m.group(1)]=(f.split('/')[-1], i)
rows=json.load(open('placed_raw.json'))
placed={r[0] for r in rows}
print('census headings', len(H))
inter=placed & set(H)
print('placed ∩ census', len(inter), '(plan says 329)')
print('placed but no heading (new/closed/parse):', sorted(h for h in placed if h.startswith('B') and h not in H))
print('census not placed:', len(set(H)-placed))
json.dump({k:v for k,v in H.items()}, open('census.json','w'))
# B22 row sanity
print(sorted(r[0] for r in rows if r[0].startswith('B22.'))[:60])
