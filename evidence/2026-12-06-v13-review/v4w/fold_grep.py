import re,subprocess,os,sys
names=["fold_carried","fold_accord","fold_unmoved","fold_accuser","fold_acquitted","fold_heard","fold_contumacy","fold_pressed","fold_witness","fold_lost","fold_grudge_rig","fold_reception","fold_brute","fold_wrong","fold_legit_ruling","fold_legit_brute","fold_legit_wrong","fold_legit_fall","fold_partial_price","fold_standing","fold_strife_ease","fold_merits_at","fold_fade","fold_rig_price"]
import glob
files=[f for f in glob.glob('/home/user/ttrpg/**/*.py',recursive=True) if '/.designs/' not in f and '/.audit/' not in f]
print(len(files))
for n in names:
    hits=[]
    for f in files:
        if f.endswith('data/fixtures.py'): continue
        s=open(f,errors='ignore').read()
        if n in s:
            hits.append(os.path.relpath(f,'/home/user/ttrpg'))
    print(n,hits[:4])
