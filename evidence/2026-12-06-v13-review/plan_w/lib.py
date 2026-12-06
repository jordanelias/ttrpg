import json
W='workplans/'
V13=W+'valoria_master_workplan_v13.md'
def v13(n): return W+f'valoria_master_workplan_v13_part{n}.md'
def v12(n): return W+f'valoria_master_workplan_v12_part{n}.md'
RQ='engine/season/requirements.yaml'
ROWS=[]
def R(title,kind,status,owner,cites,sources,grade='FULL',verified_by=None,premise=None,ners=None,sub='plan',scale=None,
      fix=('NONE','',None,True),carrier=None,deps=None,sal='n/a',nj=False,notes=None,layer='0 (plan text; CLAUDE.md §2)',
      seeds=None,seasons=None,control=False,conflicts=None,nv=None,kb=None):
    o={'id':'PLAN-%03d'%(len(ROWS)+1),'cat':'PLAN','title':title[:120],'kind':kind,'subsystem':sub,
       'scale':scale or ['cross'],'premise':premise or [],'ners':ners,
       'evidence':{'grade':grade,'cites':cites,'seeds':seeds,'seasons':seasons,'control':control},
       'sources':sources,'verified_by':verified_by or [],'status':status,'owner':owner,'layer':layer,
       'fix':{'form':fix[0],'text':fix[1][:400],'est_lines':fix[2],'grounded':fix[3]},
       'carrier':carrier or [],'dependencies':deps or [],'saliency':sal,'needs_jordan':nj}
    if notes: o['notes']=notes[:300]
    if kind=='CONFLICT':
        o['conflicts']=conflicts; o['adjudicated']=None
    if kb: o['killed_by']=kb
    if nv is None: nv = grade in ('GREP','CLAIM')
    if nv: o['needs_verification']=True
    ROWS.append(o); return o['id']
def dump(path):
    with open(path,'w',encoding='utf-8') as f:
        for o in ROWS: f.write(json.dumps(o,ensure_ascii=False)+'\n')
