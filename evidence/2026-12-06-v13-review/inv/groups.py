# Lookup tables: verb -> group, path -> group. Mechanical assignment (see head of io_sites.md).
G={1:'G1 governance & factions',2:'G2 social contest & epistemics',3:'G3 fieldwork/investigation',4:'G4 personal combat',5:'G5 mass battle',6:'G6 settlements & economy',7:'G7 world clock & occasions',8:'G8 characters/threadwork/sigma/dice',9:'G9 cross-cutting chooser & write gate'}
VERB_GROUP={
# G1 offices, decrees, docket, strife
'confer':1,'convene':7,'covenant':1,'determine':1,'dispatch':1,'establish':1,'declare':1,'issue':1,'open_case':1,'pardon':1,'release':1,'retain':1,'conspire':1,'revoke':1,'succeed':1,'surrender':1,'seize':1,'requisition':1,'petition':1,'carry':1,'comply':1,'oblige':1,'challenge':1,'arrest':1,'give':1,'evade / defy':1,'raze':1,'found':1,
# G2 claims, told-by, witnessing
'argue':2,'tell':2,'lie':2,'speak':2,'utter':2,'conceal':2,'construe':2,'forgive':2,'forge':2,'create_record':2,'destroy_record':2,'commit':2,'tie / knot':2,'interview':2,'interrogate':2,
# G3 fieldwork
'examine':3,'research':3,'surveil':3,'thread_read':3,'reconstruct':3,'survey':3,
# G4 personal combat
'fight':4,'accept':4,'capture':4,'tend':4,'train':4,
# G5 mass battle
'march':5,'marshal':5,'recruit':5,'form_unit':5,'assign_troops':5,'disband_unit':5,'discharge_troops':5,'order_unit':5,
# G6 settlements
'build':6,'restore':6,'sabotage':6,'work':6,'exchange':6,'transfer':6,'migrate':6,'move':6,
}
def path_group(p):
    b=p
    t=[
    ('engine/season/decision/',9),('engine/season/state/gate',9),('engine/season/data/matrix',9),('engine/season/write_matrix',9),
    ('engine/season/loop/effects_governance',1),('engine/season/queries/faction_q',1),('engine/season/loop/sides',1),('engine/season/data/arrangements',1),('engine/season/data/goals',1),('engine/season/data/tensions',1),('engine/season/data/affiliations',1),('engine/season/offices.yaml',1),('engine/season/arrangements.yaml',1),('engine/season/goals.yaml',1),('engine/season/tensions.yaml',1),('engine/season/governance_spine.yaml',1),('engine/season/cohorts.yaml',1),
    ('engine/season/loop/effects_information',2),('engine/season/loop/witness',2),('engine/season/epistemic',2),('engine/season/seam/wrappers/sigma',2),('modules/social_contest',2),('systems/social_contest',2),('engine/season/npcs.yaml',2),
    ('engine/season/seam/wrappers/fieldwork',3),('modules/fieldwork',3),('systems/fieldwork',3),
    ('engine/season/loop/effects_combat',4),('engine/season/seam/wrappers/combat',4),('modules/combat',4),('systems/combat',4),('engine/season/loop/encounter',4),
    ('engine/season/loop/effects_army',5),('engine/season/seam/wrappers/mass_battle',5),('modules/mass_battle',5),('systems/mass_battle',5),
    ('engine/season/loop/effects_economy',6),('engine/season/loop/effects_migration',6),('engine/season/loop/effects_founding',6),('modules/settlements',6),('systems/settlements',6),('engine/season/venues.yaml',6),
    ('engine/season/loop/calendar',7),('engine/season/loop/census',7),('engine/season/queries/clock',7),('engine/season/loop/driver',7),('systems/world',7),('systems/overview',7),
    ('engine/season/seam/wrappers/pool',8),('engine/season/seam/wrappers/edge',8),('engine/season/seam/wrappers/_',8),('engine/season/seam/',8),('systems/characters',8),('systems/threadwork',8),('engine/dice_engine',8),('engine/substrate',8),
    ]
    for pre,g in t:
        if p.startswith(pre): return g
    return None

import re as _re
_KW=[
 (2,r'claim|told|tell|witness|ledger|belief|rumou?r|heard|hears|hear\b|epistem|proposition|said|news|notice|memory|remember|confid|secret|evidence|exhibit|sensation|sign\b|slant|regard|stance|lie\b|lies|truth|source'),
 (3,r'find|finding|inquiry|inquir|look|observ|trail|fieldwork|survey|research|surveil|examine|reconstruct|deposit|knot'),
 (5,r'army|armies|march|battle|muster|levy|troop|siege|enemy|enemies|occup|war\b|wars|field\b|fielded|unit|garrison|preset|marshal|retreat'),
 (4,r'fight|combat|body|wound|duel|capab|scar|mortal|health|casualt|detain|detention|arrest|capture|captive|injur|felled|violen|crisis'),
 (6,r'larder|housing|house|expos|weather|season|migrat|settle|site|store|stores|rung|yield|grow|famine|hunger|fabric|fort|provision|wear|work|route|travel|journey|place|home|dwell|terrain|ground|subtree|endow|draw|cohort|weight|grain|treasury|economy|price|stock'),
 (7,r'date|clock|calendar|occasion|tick|due\b|sitting|convene|era|turmoil|ci_|schedule|docket_due'),
 (1,r'office|seat|tenure|faction|decree|strife|goal|tension|arrangement|docket|matter|case|remit|warrant|writ|ruling|title|duty|oblig|succession|conferr|revoc|hold|holder|holds|party|affiliat|church|realm|rule|authority|authoris|legit|petition|court|verdict|proceed|judg'),
 (8,r'sigma|dice|pool|attribute|edge|convict|thread|trait|lifepath|roll|obstacle|degree|leverage|ladder|margin'),
]
def name_group(name,default=9):
    n=name.lower()
    for g,pat in _KW:
        if _re.search(pat,n): return g
    return default
