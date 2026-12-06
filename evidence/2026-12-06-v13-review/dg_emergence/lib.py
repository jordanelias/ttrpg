import json
ROWS=[]
BAD=[]
def row(title,kind,sub,scale,premise,ners,grade,cites,sources,owner,layer,fixform,fixtext,deps,sal,
        carrier=None,status='OPEN',vb=None,seeds=None,seasons=None,control=False,nj=False,notes=None,est=None,grounded=True,conflicts=None):
    i=len(ROWS)+1
    if len(title)>120: BAD.append((i,'title',len(title),title))
    if notes is not None and len(notes)>300: BAD.append((i,'notes',len(notes),notes))
    if len(fixtext)>400: BAD.append((i,'fix',len(fixtext),fixtext))
    o=dict(id=f"EMERGENCE-{i:03d}",cat="EMERGENCE",title=title,kind=kind,subsystem=sub,scale=scale,premise=premise,ners=ners,
           evidence=dict(grade=grade,cites=cites,seeds=seeds,seasons=seasons,control=control),
           sources=sources,verified_by=vb or [],status=status,owner=owner,layer=layer,
           fix=dict(form=fixform,text=fixtext,est_lines=est,grounded=grounded),carrier=carrier or [],dependencies=deps,
           saliency=sal,needs_jordan=nj,notes=notes)
    if grade in('GREP','CLAIM'): o['needs_verification']=True
    if conflicts is not None: o['conflicts']=conflicts; o['adjudicated']=None
    ROWS.append(o); return o['id']
def dump(path):
    with open(path,'w',encoding='utf-8') as f:
        for o in ROWS: f.write(json.dumps(o,ensure_ascii=False)+"\n")
CH="engine/season/decision/choose.py"
