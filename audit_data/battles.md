# Battles, fights and contests

Regenerate (from /home/user/ttrpg/audit_data): `rm battles.md && PYTHONHASHSEED=0 python harness/battles.py mass fights talk`
(the head below is written by hand; the parts by `harness/battles.py`).
Code: origin/claude/snapshot-sim-1798254000 at 99fcb21e (worktree `tree/`). PYTHONHASHSEED=0.

## What happened, in short

- Equal headcount sides are undecided about half the time (15 of 30 at weight 10); equal sides with an order of battle almost always reach a verdict.
- With headcount sides, big fields end in 2 to 6 ticks with under 2% lost on either side; at 100 v 100 and 10 v 100 the smaller or equal side often "holds". 10 v 100 (the attacker outnumbered ten to one) was won by the attacker 1 time in 4.
- A headcount of weight 1 is fielded as 1,000 troops, weight 100 as 100,000, weight 10,000 as 10,000,000.
- Time per field grows with size: 0.02s to 73s.
- Flank and rear decide the field (20 of 20 broke) where three times the numbers from the front do not (0 of 20); the side that "breaks" has lost a handful of men.
- A side with nobody loses in 2 ticks.
- Fights: the same pair almost always ends the same way; under blood terms nobody dies, under death terms 9 to 31 of 40 die of a mortal wound.
- Social contests: see 3; most hearings on the matter the case was brought on end `dismissed`.
- Not completed: two further hand-built field and squad scenarios ran past 300 seconds on the loaded machine and were stopped.

## 1. Mass battles (modules/mass_battle)

All through `massbattle.resolve_field`, the entry the season calls, on open ground, unless a row says otherwise.
`% left` is the share of a side's starting troops still in it at the end (100 = untouched).

### 1.1 Headcount sides (what the season gives the module when no army has an order of battle)
A side here is a list of person weights; the module sums them and sizes one line from the sum (capped by `under_arms_cap`).

| case | seeds | attacker wins | defender holds | undecided | attacker % left | defender % left | median ticks | per field |
|---|---|---|---|---|---|---|---|---|
| equal, weight 10 v 10 | 30 | 9 | 6 | 15 | 75.0 | 74.8 | 18 | 2.49s |
| two to one, 20 v 10 | 24 | 17 | 7 | 0 | 99.2 | 98.1 | 6 | 3.20s |
| ten to one, 100 v 10 | 3 | 3 | 0 | 0 | 99.7 | 98.0 | 5 | 73.46s |
| equal, weight 1 v 1 | 30 | 8 | 8 | 14 | 76.4 | 75.7 | 25 | 0.15s |
| ten to one, 10 v 1 | 13 | 9 | 4 | 0 | 98.3 | 81.2 | 30 | 5.84s |
| equal, 100 v 100 | 4 | 1 | 3 | 0 | 99.8 | 99.5 | 2 | 27.88s |
| ten to one the other way, 10 v 100 | 4 | 1 | 3 | 0 | 99.2 | 100.0 | 3 | 33.63s |
| defender has nobody, 10 v 0 | 30 | 30 | 0 | 0 | 100.0 | 100.0 | 2 | 0.02s |

What troops each weight actually became:

- weight 1 fields 1000 troops
- weight 10 fields 10000 troops
- weight 100 fields 100000 troops
- weight 1000 fields 1000000 troops
- weight 10000 fields 10000000 troops

### 1.2 Sides with an order of battle (the balanced doctrine's mix of troop types)

| case | seeds | attacker wins | defender holds | undecided | attacker % left | defender % left | median ticks | per field |
|---|---|---|---|---|---|---|---|---|
| equal, 1500 v 1500 | 20 | 10 | 8 | 2 | 91.7 | 90.2 | 36 | 0.56s |
| two to one, 3000 v 1500 | 20 | 16 | 4 | 0 | 96.8 | 85.0 | 29 | 1.13s |
| two to one the other way, 1500 v 3000 | 20 | 6 | 12 | 2 | 86.5 | 97.0 | 24 | 1.04s |
| ten to one, 15000 v 1500 | 5 | 5 | 0 | 0 | 99.2 | 84.2 | 16 | 15.90s |
| ten to one the other way, 1500 v 15000 | 5 | 0 | 5 | 0 | 78.0 | 99.0 | 38 | 17.65s |

### 1.3 Flanked and surrounded

Hand-placed units fought through the module's `run_battle` (the season builds no such placing by itself): a deep holding
defender of 3200 and one attacking body of 400 per named side, three bouts at most. The control has the SAME number of
attackers all on the front.

| where the attackers stand | attackers | seeds | defender broke | attackers broke | mean defenders left | mean attackers left |
|---|---|---|---|---|---|---|
| front only | 1×400 | 20 | 0 | 0 | 3193 of 3200 | 374 of 400 |
| control: two on the front | 2×400 | 20 | 0 | 0 | 3192 of 3200 | 765 of 800 |
| front and rear (flanked) | 2×400 | 20 | 20 | 0 | 3198 of 3200 | 797 of 800 |
| control: three on the front | 3×400 | 20 | 0 | 0 | 3191 of 3200 | 1157 of 1200 |
| front, left, right | 3×400 | 20 | 19 | 12 | 3199 of 3200 | 1199 of 1200 |
| control: four on the front | 4×400 | 20 | 0 | 0 | 3188 of 3200 | 1541 of 1600 |
| all four sides (surrounded) | 4×400 | 20 | 20 | 0 | 3196 of 3200 | 1595 of 1600 |

### 1.4 The engine's own hand-run probes for one blow from front, flank or rear, and for an envelopment

`systems/mass_battle/sim/movement_probe.py arc` and `envelop`, printed as they print them:

```
ARC front defender stand draws 0 failed 0 ; attacker stand draws 0 failed 0 ; A wins 0 B wins 0 ; damage multiplier on defender 1.0
ARC flank defender stand draws 20 failed 13 ; attacker stand draws 20 failed 14 ; A wins 2 B wins 3 ; damage multiplier on defender 1.703
ARC rear defender stand draws 20 failed 12 ; attacker stand draws 0 failed 0 ; A wins 12 B wins 0 ; damage multiplier on defender 2.0
ENVELOP cavalry wings released to envelop {"n": 10, "defender_routed": 10, "attacker_routed": 0, "fields_a_wing_got_behind": 10, "mean_defender_loss": 0.0003, "mean_attacker_loss": 0.0002, "mean_pursuit_loss_men": 0.0}
ENVELOP cavalry wings FROZEN (control) {"n": 10, "defender_routed": 0, "attacker_routed": 0, "fields_a_wing_got_behind": 0, "mean_defender_loss": 0.012, "mean_attacker_loss": 0.0096, "mean_pursuit_loss_men": 0.0}
ENVELOP heavy_infantry wings released to envelop {"n": 10, "defender_routed": 10, "attacker_routed": 0, "fields_a_wing_got_behind": 0, "mean_defender_loss": 0.0008, "mean_attacker_loss": 0.0004, "mean_pursuit_loss_men": 0.0}
ENVELOP heavy_infantry wings FROZEN (control) {"n": 10, "defender_routed": 0, "attacker_routed": 0, "fields_a_wing_got_behind": 0, "mean_defender_loss": 0.012, "mean_attacker_loss": 0.0096, "mean_pursuit_loss_men": 0.0}
```

### 1.5 One field, blow by blow

Doctrine armies 2000 (attacker) v 1500, `resolve_field`, draw key H2('battles', 3). Phases are six ticks; the figures
are shares of the side's troops lost in that phase (of 100) and units broken; `flanked` = struck on flank or rear on the whole.

- phase 1: attacker lost 3, 0 unit(s) broke; defender lost 3, 4 broke; flanked(a,d)=(False, True)
- phase 2: attacker lost 5, 0 unit(s) broke; defender lost 9, 0 broke; flanked(a,d)=(False, True)
- phase 3: attacker lost 0, 0 unit(s) broke; defender lost 0, 0 broke; flanked(a,d)=(False, False)
- standing orders fired (tick, unit, trigger): []
- named draws (bout, tick, side, unit, kind, band), 38 in all:
    - (1, 5, 'B', 'cavalry', 'stand', 'Failure')
    - (1, 5, 'A', 'cavalry', 'stand', 'Partial')
    - (1, 6, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 7, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 8, 'A', 'cavalry', 'pursuit', 'Partial')
    - (1, 9, 'A', 'cavalry', 'pursuit', 'Partial')
    - (1, 10, 'A', 'cavalry', 'pursuit', 'Success')
    - (1, 11, 'A', 'cavalry', 'pursuit', 'Partial')
    - (1, 12, 'A', 'cavalry', 'pursuit', 'Partial')
    - (1, 13, 'A', 'cavalry', 'pursuit', 'Partial')
    - (1, 14, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 15, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 16, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 17, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 18, 'A', 'cavalry', 'pursuit', 'Failure')
    - (1, 18, 'A', 'cavalry', 'captured', 'Success')
    - (2, 1, 'A', 'cavalry', 'stand', 'Success')
    - (2, 3, 'B', 'levy', 'stand', 'Failure')
    - (2, 3, 'A', 'levy', 'stand', 'Partial')
    - (2, 4, 'B', 'side_b', 'shock', 'Failure')
    - (2, 5, 'B', 'side_b', 'shock', 'Failure')
    - (2, 6, 'B', 'crossbow', 'stand', 'Failure')
    - (2, 6, 'A', 'heavy_infantry', 'stand', 'Partial')
    - (2, 6, 'B', 'side_b', 'shock', 'Failure')
    - (2, 7, 'A', 'side_a', 'shock', 'Success')
    - (2, 7, 'B', 'side_b', 'shock', 'Failure')
    - (2, 8, 'A', 'side_a', 'shock', 'Overwhelming')
    - (2, 8, 'B', 'side_b', 'shock', 'Partial')
    - (2, 9, 'A', 'side_a', 'shock', 'Failure')
    - (2, 9, 'B', 'side_b', 'shock', 'Success')
    - (2, 10, 'A', 'side_a', 'shock', 'Success')
    - (2, 10, 'B', 'side_b', 'shock', 'Partial')
    - (2, 11, 'A', 'side_a', 'shock', 'Failure')
    - (2, 11, 'B', 'side_b', 'shock', 'Partial')
    - (2, 12, 'A', 'side_a', 'shock', 'Success')
    - (2, 12, 'B', 'side_b', 'shock', 'Failure')
    - (2, 13, 'B', 'side_b', 'rally', 'Failure')
    - (2, 13, 'A', 'cavalry', 'pursuit', 'Failure')
- end: rout, 31 ticks, 2 bouts, 60 minutes; attacker still standing with 92% (first to break: None); defender routed with 88% (first: None). Verdict read: attacker wins.

## 2. Personal fights (modules/combat)

Each pair is two people of the realm as built (seed 0), their record made by the season's own builder
`seam/wrappers/combat.py::combat_input` (their own arms, attributes and wounds), fought by `modules/combat/fight.py::fight`
with automated choices, 40 draws each. `felled` = one party's wounds reached the limit; `yield` = one gave up.

| pair | terms (verb) | first wins | second wins | yields | felled | unresolved | mean rounds | died of a mortal wound |
|---|---|---|---|---|---|---|---|---|
| the King (also Duke of Valorsmark) v the Duke of Varfell | blood (accept) | 40 | 0 | 40 | 0 | 0 | 2.3 | 0 |
| the King (also Duke of Valorsmark) v the Duke of Varfell | death (fight in war) | 39 | 1 | 14 | 26 | 0 | 3.0 | 9 |
| the Duchess of Hafenmark v the Confessor | blood (accept) | 5 | 35 | 12 | 28 | 0 | 3.1 | 0 |
| the Duchess of Hafenmark v the Confessor | death (fight in war) | 0 | 40 | 0 | 40 | 0 | 2.8 | 31 |
| the guard captain Theodor Kreutz v the copyist Carin Vedel | blood (accept) | 40 | 0 | 33 | 7 | 0 | 1.7 | 0 |
| the guard captain Theodor Kreutz v the copyist Carin Vedel | death (fight in war) | 40 | 0 | 2 | 38 | 0 | 2.0 | 27 |
| the copyist Carin Vedel v the guard captain (order reversed) | blood (accept) | 0 | 40 | 28 | 12 | 0 | 1.8 | 0 |
| the copyist Carin Vedel v the guard captain (order reversed) | death (fight in war) | 0 | 40 | 3 | 37 | 0 | 1.9 | 22 |
| the King v the copyist | blood (accept) | 40 | 0 | 24 | 16 | 0 | 1.5 | 0 |
| the King v the copyist | death (fight in war) | 40 | 0 | 2 | 38 | 0 | 1.3 | 29 |

Arms and combat scores of each pair (first, second):
- the King (also Duke of Valorsmark) v the Duke of Varfell: kits: (('arming', 'dagger', 'medium'), ('arming', 'dagger', 'medium')); scores: (2, 2)
- the Duchess of Hafenmark v the Confessor: kits: (('arming', 'dagger', 'medium'), ('arming', 'dagger', 'medium')); scores: (2, 2)
- the guard captain Theodor Kreutz v the copyist Carin Vedel: kits: (('dagger', None, 'light'), ('dagger', None, 'light')); scores: (5, 2)
- the copyist Carin Vedel v the guard captain (order reversed): kits: (('dagger', None, 'light'), ('dagger', None, 'light')); scores: (2, 5)
- the King v the copyist: kits: (('arming', 'dagger', 'medium'), ('dagger', None, 'light')); scores: (2, 2)

### 2.1 One fight blow by blow: the King (also Duke of Valorsmark) v the Duke of Varfell, `accept`, draw 4

- kind=fight_start, A=Almud Almqvist, B=Magnus Vaynard, weapon_A=arming, weapon_B=arming, armor_A=medium, armor_B=medium, tradition_A=none, tradition_B=none
- kind=round_start, round=1, first=Almud Almqvist
- kind=engagement_start, aggressor=Almud Almqvist, defender=Magnus Vaynard, longer=Almud Almqvist, shorter=Magnus Vaynard, weapon_A=arming, weapon_B=arming, reach_A=5.42, reach_B=5.42, measure_gap=0.00, closed=True
- kind=commit, aggressor=Magnus Vaynard, defender=Almud Almqvist, commit=3.14, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Almud Almqvist, read_d=5.15, read_a=3.26, p_read_win=0.87, read_win=True
- kind=mode, defender=Almud Almqvist, mode=wind, msig={'parry': 0.165, 'dodge': 0.183, 'wind': 0.259}, chosen_by=read
- kind=roll, aggressor=Magnus Vaynard, pool=8, net_sigma=-0.69, ob=0.80, net=0.40, degree=fail, mode=wind
- kind=contact, aggressor=Magnus Vaynard, defender=Almud Almqvist, actor=Magnus Vaynard, opponent=Almud Almqvist, outcome=control, gsig=-0.25
- kind=outcome, aggressor=Magnus Vaynard, defender=Almud Almqvist, mode=wind, degree=fail, hit=0, bind=False, riposte=False, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=separation, reason=clean_defence
- kind=round_end, round=1, felled=None, ended_by=clean_defence
- kind=round_start, round=2, first=Magnus Vaynard
- kind=engagement_start, aggressor=Magnus Vaynard, defender=Almud Almqvist, longer=Magnus Vaynard, shorter=Almud Almqvist, weapon_A=arming, weapon_B=arming, reach_A=5.42, reach_B=5.42, measure_gap=0.00, closed=True
- kind=commit, aggressor=Almud Almqvist, defender=Magnus Vaynard, commit=3.10, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Magnus Vaynard, read_d=2.51, read_a=6.10, p_read_win=0.03, read_win=False
- kind=mode, defender=Magnus Vaynard, mode=wind, msig={'parry': 0.101, 'dodge': 0.007, 'wind': -0.299}, chosen_by=random
- kind=roll, aggressor=Almud Almqvist, pool=8, net_sigma=0.81, ob=0.80, net=3.58, degree=success, mode=wind
- kind=outcome, aggressor=Almud Almqvist, defender=Magnus Vaynard, mode=wind, degree=success, hit=0, bind=False, riposte=False, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=separation, reason=clean_defence
- kind=round_end, round=2, felled=None, ended_by=clean_defence
- kind=round_start, round=3, first=Almud Almqvist
- kind=engagement_start, aggressor=Almud Almqvist, defender=Magnus Vaynard, longer=Magnus Vaynard, shorter=Almud Almqvist, weapon_A=arming, weapon_B=arming, reach_A=5.42, reach_B=5.42, measure_gap=0.00, closed=True
- kind=commit, aggressor=Almud Almqvist, defender=Magnus Vaynard, commit=3.52, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Magnus Vaynard, read_d=2.69, read_a=6.06, p_read_win=0.03, read_win=False
- kind=mode, defender=Magnus Vaynard, mode=parry, msig={'parry': 0.041, 'dodge': 0.039, 'wind': -0.3}, chosen_by=random
- kind=roll, aggressor=Almud Almqvist, pool=8, net_sigma=0.50, ob=0.80, net=2.02, degree=success, mode=parry
- kind=contact, aggressor=Almud Almqvist, defender=Magnus Vaynard, actor=Magnus Vaynard, opponent=Almud Almqvist, outcome=escape, gsig=-0.25
- kind=outcome, aggressor=Almud Almqvist, defender=Magnus Vaynard, mode=parry, degree=success, hit=0, bind=False, riposte=True, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=commit, aggressor=Magnus Vaynard, defender=Almud Almqvist, commit=2.97, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Almud Almqvist, read_d=4.91, read_a=3.12, p_read_win=0.86, read_win=True
- kind=mode, defender=Almud Almqvist, mode=wind, msig={'parry': 0.181, 'dodge': 0.151, 'wind': 0.256}, chosen_by=read
- kind=roll, aggressor=Magnus Vaynard, pool=8, net_sigma=-0.81, ob=0.80, net=0.16, degree=fail, mode=wind
- kind=outcome, aggressor=Magnus Vaynard, defender=Almud Almqvist, mode=wind, degree=fail, hit=0, bind=False, riposte=True, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=commit, aggressor=Almud Almqvist, defender=Magnus Vaynard, commit=3.92, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Magnus Vaynard, read_d=2.70, read_a=6.02, p_read_win=0.04, read_win=False
- kind=mode, defender=Magnus Vaynard, mode=parry, msig={'parry': -0.016, 'dodge': 0.047, 'wind': -0.301}, chosen_by=random
- kind=roll, aggressor=Almud Almqvist, pool=8, net_sigma=0.61, ob=0.80, net=2.34, degree=success, mode=parry
- kind=contact, aggressor=Almud Almqvist, defender=Magnus Vaynard, actor=Almud Almqvist, opponent=Magnus Vaynard, outcome=control, gsig=0.11
- kind=outcome, aggressor=Almud Almqvist, defender=Magnus Vaynard, mode=parry, degree=success, hit=0, bind=False, riposte=False, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=separation, reason=clean_defence
- kind=round_end, round=3, felled=None, ended_by=clean_defence
- kind=round_start, round=4, first=Almud Almqvist
- kind=engagement_start, aggressor=Almud Almqvist, defender=Magnus Vaynard, longer=Magnus Vaynard, shorter=Almud Almqvist, weapon_A=arming, weapon_B=arming, reach_A=5.42, reach_B=5.42, measure_gap=0.00, closed=True
- kind=commit, aggressor=Magnus Vaynard, defender=Almud Almqvist, commit=2.35, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Almud Almqvist, read_d=4.96, read_a=3.12, p_read_win=0.86, read_win=False
- kind=mode, defender=Almud Almqvist, mode=parry, msig={'parry': 0.155, 'dodge': 0.082, 'wind': 0.229}, chosen_by=random
- kind=roll, aggressor=Magnus Vaynard, pool=8, net_sigma=-0.86, ob=0.80, net=-0.50, degree=fail, mode=parry
- kind=outcome, aggressor=Magnus Vaynard, defender=Almud Almqvist, mode=parry, degree=fail, hit=0, bind=False, riposte=False, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=separation, reason=clean_defence
- kind=round_end, round=4, felled=None, ended_by=clean_defence
- kind=round_start, round=5, first=Magnus Vaynard
- kind=engagement_start, aggressor=Magnus Vaynard, defender=Almud Almqvist, longer=Almud Almqvist, shorter=Magnus Vaynard, weapon_A=arming, weapon_B=arming, reach_A=5.42, reach_B=5.42, measure_gap=0.00, closed=True
- kind=commit, aggressor=Magnus Vaynard, defender=Almud Almqvist, commit=2.98, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Almud Almqvist, read_d=5.02, read_a=3.12, p_read_win=0.87, read_win=True
- kind=mode, defender=Almud Almqvist, mode=wind, msig={'parry': 0.18, 'dodge': 0.162, 'wind': 0.255}, chosen_by=read
- kind=roll, aggressor=Magnus Vaynard, pool=8, net_sigma=-0.87, ob=0.80, net=2.67, degree=success, mode=wind
- kind=contact, aggressor=Magnus Vaynard, defender=Almud Almqvist, actor=Almud Almqvist, opponent=Magnus Vaynard, outcome=control, gsig=0.11
- kind=outcome, aggressor=Magnus Vaynard, defender=Almud Almqvist, mode=wind, degree=success, hit=0, bind=True, riposte=True, A_wounds=0, B_wounds=0, A_felled=False, B_felled=False
- kind=commit, aggressor=Almud Almqvist, defender=Magnus Vaynard, commit=3.91, deep=3.35, beta_a=1.20, beta_b=1.20, stance_lean=0.00
- kind=read, defender=Magnus Vaynard, read_d=2.60, read_a=5.97, p_read_win=0.03, read_win=True
- kind=mode, defender=Magnus Vaynard, mode=dodge, msig={'parry': -0.039, 'dodge': -0.0, 'wind': -0.327}, chosen_by=read
- kind=roll, aggressor=Almud Almqvist, pool=8, net_sigma=0.67, ob=0.80, net=5.50, degree=overwhelming, mode=dodge
- kind=wound, by=Almud Almqvist, victim=Magnus Vaynard, damage=11, source=exchange, wounds=1, cumulative=11, felled=False, bare=False
- kind=outcome, aggressor=Almud Almqvist, defender=Magnus Vaynard, mode=dodge, degree=overwhelming, hit=11, bind=False, riposte=False, A_wounds=0, B_wounds=1, A_felled=False, B_felled=False
- kind=separation, reason=terms
- kind=round_end, round=5, felled=None, ended_by=terms
- kind=yield, round=5, by=Magnus Vaynard, accepted=True, refused=None, terms=blood, degree=fail
- kind=fight_result, result=1, winner=Almud Almqvist
- outcome: rounds 5; wounds {'Almud Almqvist': PartyWounds(felled=False, wounds=0, max_wounds=3, health_remaining=49, health_full=49), 'Magnus Vaynard': PartyWounds(felled=False, wounds=1, max_wounds=3, health_remaining=31, health_full=42)}; surrender Surrender(by='Magnus Vaynard', round=5, accepted=True); decisive beat None; mortal {}

## 3. Social contests (modules/social_contest, the proceeding)

The engine's own `hearing` scenario (`harness/scenarios.py`; also `python -m engine.season.harness.headless --world hearing --auto`),
seeds 0 to 7, every decider automatic. Every call of `modules/social_contest/proceeding.py::proceed` is captured. A `rite` is the
kind of sitting: `conversation` (one speech or a short exchange, judged by those addressed), `default` (a charged matter before a bench).

- seed 0: ending `dismissed` (lost), 60 sittings
- seed 1: ending `dismissed` (lost), 63 sittings
- seed 2: ending `dismissed` (lost), 51 sittings
- seed 3: ending `dismissed` (lost), 52 sittings
- seed 4: ending `dismissed` (lost), 62 sittings
- seed 5: ending `dismissed` (lost), 49 sittings
- seed 6: ending `dismissed` (lost), 53 sittings
- seed 7: ending `carried_in_part` (won), 49 sittings

| rite | sittings | beats per sitting | how it ended | listeners' verdicts that met the obstacle |
|---|---|---|---|---|
| conversation | 431 | {1: 192, 2: 239} | {'budget': 382, 'yielded': 48, 'rested': 1} | 174 of 431 |
| default | 8 | {2: 1, 4: 7} | {'budget': 7, 'rested': 1} | 1 of 8 |

Moves made (rite, side, move): {'conversation for argue': 379, 'conversation against argue': 161, 'conversation against press': 39, 'conversation for rest': 27, 'conversation for concede': 25, 'conversation against concede': 23, 'conversation against rest': 16, 'default against argue': 10, 'default for press': 8, 'default for argue': 6, 'default against present': 3, 'default for rest': 1, 'default against rest': 1, 'default against press': 1}
Grounds argued on: {'evidence': 280, 'solidarity': 116, 'authority': 105, 'consequence': 103}

### 3.1 One sitting blow by blow (seed 0, the longest `default` sitting)

Matter: lp_accused. Rite: live `charge`, close by `bench`, turns 2, difficulty 0.8. Person ids are the scenario's own (`lp_accuser`, `lp_accused`, ...).

- beat 1: the accuser (for) **argue** on consequence; margin +2.70; moved the accused +1.49, Duke of duchy_a +2.70; frame justice
- beat 2: the accused (against) **argue** on evidence citing the text paper (); margin -2.24; moved the accuser -1.23, Duke of duchy_a +1.12, the accuser +1.00, Duke of duchy_a +2.50
- beat 3: the accuser (for) **press** on evidence citing the text paper (); margin -0.30; moved the accused -1.00, Duke of duchy_a -1.00, the accused -1.00, Duke of duchy_a -2.50
- beat 4: the accused (against) **argue** on solidarity; margin -3.97; moved the accuser +0.50, Duke of duchy_a +1.98, the accuser +1.00, Duke of duchy_a +2.50
- ended: budget (by nobody); ruled: (); faults: ()
- Duke of duchy_a's judgement: net 4.34 against obstacle 4.80 -> not met (obstacle terms {'even': 2.4000000000000004, 'difficulty': 0.8, 'opposition': 1.6, 'gravity': 0.0})

