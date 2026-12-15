import sys, csv, lib
for m in ['edits_a.py','edits_b.py','edits_c.py','edits_d.py']:
    exec(compile(open(m).read(), m, 'exec'), {'__name__': m})
rows=list(csv.DictReader(open('../HARMONISED.tsv'),delimiter='\t'))
print(rows[0].keys())
for r in rows:
    if r['cluster_id'] not in lib.LAND:
        print(r['cluster_id'], '|', r['disposition'], '|', r['v16 track'], '|', r['v16 handle'], '|', r['ladder step'], '|', r['summary (<=30 words)'][:170], '|', r['contradiction'][:20])
