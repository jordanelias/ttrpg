"""Trial only: what each private want is about, read by hand from its own words, for those whose words name somebody or some place."""
from common import *
def seat(o): return lambda w: {o}|{t.subject for t in w.tenures if t.kind=='hold' and t.live and t.object==o}
def person(n): return lambda w: {p.id for p in w.persons.values() if p.name==n}
def place(r): return lambda w: {r}
K,C_,R_='off_king','off_confessor','off_restoration_leader'
M={'Inge Baralta':[(seat(K),-1)],'Magnus Vaynard':[(seat(C_),-1),(seat('off_katepano'),-1)],'Lenneth Almqvist':[(person('Yrsa Vossen'),1)],'Elske Almqvist':[(person('Alexios Laskaris'),1)],
'Alexios Laskaris':[(person('Elske Almqvist'),1)],'Halvar Brandt':[(seat('off_katepano'),-1)],'Theodor Kreutz':[(seat(K),1)],'Wilhelm Voss':[(seat('off_grand_master'),-1)],'Aldric Hann':[(seat(R_),1)],
'Olaf Geirson':[(place('terr_T10'),1),(place('terr_T17'),1)],'Björn Holdar':[(place('terr_T12'),1)],'Vidar Haldorsen':[(seat(K),1),(seat('off_heir'),1),(seat('off_princess'),1),(seat('off_widow_regent'),1)],
'Njal Torberg':[(seat('off_duke_varfell'),1)],'Frieda Kessler':[(seat('off_guild_comptroller'),-1)],'Nessa Grindvold':[(seat('off_guild_leader'),1)],'Zoe Palaiologina':[(seat(K),-1)],'Stephanos Doukas':[(person('Rikard Solberg'),1)],
'Sæmund Haelgrund':[(seat(R_),-1)],'Arnlod Olafsson':[(seat(R_),-1)],'Arne Himlensendt':[(seat(R_),-1)],'Torvi Heljason':[(seat('off_duchess_hafenmark'),1),(seat(K),-1)],'Gustav Linder':[(person('Arne Himlensendt'),1)],
'Kolbrun Thale':[(seat(K),1)],'Maret Uln':[(seat('off_duke_varfell'),1),(seat(R_),1)],'Gerik Strand':[(seat(K),1)],'Torben Almqvist':[(seat(K),-1)],'Uwe Askeland':[(seat('off_senior_inquisitor'),-1)],'Carin Vedel':[(seat('off_senior_inquisitor'),-1)],'Edeyja':[(place('terr_T15'),1)]}
def build(w): return {p.id:M[p.name] for p in w.persons.values() if p.name in M}
