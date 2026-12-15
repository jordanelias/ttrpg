import json, re, collections
rows=json.load(open('placed_raw.json')); H=json.load(open('census.json'))
plan_total={'B19':4,'B12c':1,'B41':13,'B11F1':9,'B27':9,'B37':18,'B11F2':9,'B22':36,'B26':9,'B32':12,'B37p':5,'B28':15,'B21s':4,'B35':29,'B23':10,'B33':1,'B36':15,'B38':25,'B39':7,'B98':58,'B99':1,'B47':3,'B43':1,'B44':7,'B45':5,'B50':3,'B51':20}
placed={r[0] for r in rows}
mine=collections.Counter(h.split('.')[0] for h in placed if h in H)
cen=collections.Counter(h.split('.')[0] for h in H)
print('batch census mine plan  diff')
for b in sorted(plan_total, key=lambda x:(len(x),x)):
    d=mine[b]-plan_total[b]
    print(f'{b:6} {cen[b]:4} {mine[b]:4} {plan_total[b]:4} {"<<<" if d else ""} {d if d else ""}')
