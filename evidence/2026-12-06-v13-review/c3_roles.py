import yaml,re,importlib,subprocess,sys,os
sys.path.insert(0,'.')
d=yaml.safe_load(open('references/module_contracts.yaml'))
cr=d['composition_roles']
for role,row in cr.items():
    t=row['target']; m,_,c=t.partition(':')
    try:
        mod=importlib.import_module(m); ok=hasattr(mod,c)
    except Exception as e: ok='ERR '+repr(e)[:60]
    nb=row.get('needed_by','')
    paths=set(re.findall(r'((?:engine|modules|tools|tests)/[\w/]+\.py)',nb))
    miss=[p for p in paths if not os.path.exists(p)]
    # call-sites: grep role string in non-yaml py outside tests
    r=subprocess.run(['grep','-rIl','--include=*.py','--exclude-dir=.designs','--exclude-dir=tests',f'"{role}"','engine','modules','tools'],capture_output=True,text=True).stdout.split()
    rt=subprocess.run(['grep','-rIl','--include=*.py',f'{role}','engine/season/tests','engine/tests','tests'],capture_output=True,text=True).stdout.split()
    print(role,'|resolve',ok,'|entry',row.get('entry'),row.get('verb'),row.get('kind'),'|missingpaths',miss,'|code',[x.split('/')[-1] for x in r][:4],'|tests',len(rt))
