import yaml,glob,os,sys
R='/home/user/ttrpg/'
S={ # slice: (session, verbs, code files or folders)
'Food and goods':('A','requisition transfer exchange give work craft',['modules/settlements/larder.py','modules/settlements/produce.py','modules/settlements/subsist.py','modules/settlements/provision.py','engine/season/loop/effects_economy.py','engine/season/loop/matter.py']),
'Places, buildings, health, migration':('A','found build restore raze sabotage migrate tend',['modules/settlements/housing.py','modules/settlements/fabric.py','modules/settlements/fortification.py','modules/settlements/exposure.py','modules/bodies/spell.py','engine/season/loop/effects_founding.py','engine/season/loop/effects_migration.py','engine/season/deck/weather.yaml','engine/season/deck/sickness.yaml']),
'Offices, seats, succession':('B','confer revoke establish release oblige succeed',['engine/season/loop/effects_governance.py','engine/season/offices.yaml','engine/season/offices/orders.yaml','engine/season/state/gate.py','engine/season/state/containment.py']),
'Petitions, councils, law and courts':('B','petition carry convene open_case determine examine arrest pardon construe warrant',['engine/season/venues','engine/season/venues.yaml','engine/season/offences.yaml','engine/season/arrangements.yaml','engine/season/data/arrangements.py']),
'Orders, obedience, loyalty, unrest':('C','dispatch issue comply|evade_/_defy riot conspire',['engine/season/order_kinds.yaml','engine/season/queries/faction_q.py','engine/season/tensions.yaml','engine/season/data/tensions.py','engine/season/deck/grievance.yaml']),
'Bonds, pledges, peace and factions':('C','tie knot covenant commit forgive retain utter',['engine/season/instruments.yaml','engine/season/data/instruments.py','engine/season/data/affiliations.py','engine/season/goals.yaml','engine/season/data/goals.py','engine/season/data/pursuits.py']),
'Knowledge, rumour, records, secrets':('D','tell lie conceal surveil research interview interrogate survey reconstruct thread_read create_record destroy_record forge',['engine/season/loop/witness.py','engine/season/loop/effects_information.py','engine/season/epistemic.py','engine/season/notice.py','engine/season/telling.yaml','engine/season/state/ledgers.py','engine/season/claims','modules/fieldwork/find.py','engine/season/seam/wrappers/fieldwork.py']),
'Argument and social contest':('D','argue speak move',['modules/social_contest','engine/season/seam/contest.py','engine/season/seam/ladder.py','engine/season/seam/wrappers/sigma.py','engine/season/seam/wrappers/edge.py','engine/season/seam/wrappers/pool.py','engine/season/loop/sides.py','engine/season/loop/encounter.py']),
'War and armies across a season':('E','declare march recruit train form_unit assign_troops disband_unit discharge_troops order_unit surrender capture seize seize_place marshal',['engine/season/loop/effects_army.py','modules/mass_battle/armyrecord.py','modules/mass_battle/armies.py','engine/season/boot/army_presets.py']),
'Mass battle':('E','',['modules/mass_battle','engine/season/seam/wrappers/mass_battle.py','engine/season/seam/wrappers/_estimate.py','engine/season/seam/wrappers/_entry.py','engine/substrate/battle_orders.py','engine/substrate/troops.py']),
'Personal combat and duels':('F','fight challenge accept',['modules/combat','engine/season/loop/effects_combat.py','engine/season/seam/wrappers/combat.py','engine/substrate/combat_kit.py']),
'Dice, odds and shared foundations':('F','',['engine/dice_engine','engine/substrate/composition.py','engine/substrate/descriptors.py','engine/substrate/names.py']),
'How characters choose':('G','',['engine/season/decision','engine/season/loop/deliberate.py','engine/season/loop/predicates.py','engine/season/queries/person_q.py','engine/season/queries/inputs.py','engine/season/data/verbs.py','engine/season/data/requires.py']),
'Time, turn order, world setup, ending':('G','',['engine/season/loop/calendar.py','engine/season/loop/census.py','engine/season/loop/driver.py','engine/season/loop/effects.py','engine/season/loop/effects_shared.py','engine/season/loop/resolve.py','engine/season/boot/realm.py','engine/season/boot/chooser.py','engine/season/queries/clock.py','engine/season/queries/world_q.py','engine/season/queries/cache.py','engine/season/state/acts.py','engine/season/state/attribution.py','engine/season/state/carriers.py','engine/season/state/ids.py','engine/season/state/log.py','engine/season/state/world.py','engine/season/data/cast.py','engine/season/data/claims_seed.py','engine/season/data/content.py','engine/season/data/files.py','engine/season/data/fixtures.py','engine/season/data/geography.py','engine/season/data/matrix.py','engine/season/data/rosters.py','engine/season/manifest','engine/season/cohorts.yaml','engine/season/npcs.yaml','engine/season/rosters.yaml','engine/season/write_matrix.yaml','engine/season/valley.yaml','engine/season/governance_spine.yaml','engine/season/verb_table.yaml','engine/season/trace_log.py','engine/season/gaps.py']),
'The player seat':('Gameplay critic','',['engine/season/harness/play_surface.py']),
}
tree=sys.argv[1] if len(sys.argv)>1 else R
vt=yaml.safe_load(open(tree+'engine/season/verb_table.yaml'))
rows=vt['verbs'] if isinstance(vt,dict) and 'verbs' in vt else vt
verbs={r.get('verb') or r.get('name') for r in rows}
seen={}
for n,(s,v,f) in S.items():
    for x in v.replace('|',' ').split():
        seen.setdefault(x.replace('_/_',' / ') if '_/_' in x else x,[]).append(n)
files=[]
for pat in ['engine/season/**/*.py','engine/season/**/*.yaml','modules/**/*.py','engine/substrate/*.py','engine/dice_engine/*.py']:
    files+=[os.path.relpath(p,tree) for p in glob.glob(tree+pat,recursive=True)]
skip=('/tests/','/harness/','/cases/','/runs/','__init__','__pycache__')
excluded={'engine/season/requirements.yaml','engine/season/hole_register.yaml'}  # registers, not game behaviour
claimed={}
for p in files:
    if p!='engine/season/harness/play_surface.py' and (any(k in p for k in skip) or p in excluded): continue
    exact=[n for n,(s,v,f) in S.items() if p in f]
    owners=exact or [n for n,(s,v,f) in S.items() if any(p.startswith(x+'/') for x in f)]
    claimed[p]=owners
print('verbs',len(verbs),'| unassigned:',sorted(verbs-set(seen)),'| assigned twice:',sorted(k for k,v in seen.items() if len(v)>1),'| named but not a verb:',sorted(set(seen)-verbs))
print('files',len(claimed),'| unassigned:',sorted(p for p,o in claimed.items() if not o),'| twice:',sorted(p for p,o in claimed.items() if len(o)>1))
if len(sys.argv)>2:
    for n,(s,v,f) in S.items(): print(f'| {s} | {n} | {len(v.replace("|"," ").split())} | {sum(1 for o in claimed.values() if n in o)} |')
