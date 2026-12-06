"""X1 arms: scratch overrides of REALM_FIXTURES (never a repo edit). name -> {fixture: value}."""
SINGLE = {
    "control": {},
    "aim1": {"aim_gain": 1.0},                       # B98.14 reads its target at 1
    "risk05": {"risk_gain": 0.5},                    # B98.15 smallest of {0.5, 1.0}
    "risk05_nerve": {"risk_gain": 0.5, "nerve_gain": -0.25},   # nerve reads only through a choice_exposure row (none ships)
    "fit05": {"confer_fit_weight": 0.5},             # B98.01 sweep middle
    "rank025": {"rank_step": 0.25},                  # B98.20 row 23
    "cross1": {"cross_chain_step": 1.0},             # B98.20 row 25
    "fpow1": {"faction_power_step": 1.0},            # B98.20 row 26
    "scale08": {"stance_scale": 0.8},                # B98.07 swept {0.2,0.4,0.8}
    "scale04": {"stance_scale": 0.4},
    "duty0": {"duty_weight": 0.0},                   # shipped 1.0: the revert, to see what duty does
    "duty2": {"duty_weight": 2.0},
    "refmem1": {"refusal_memory": 1.0},              # shipped 0.5
    "temp01": {"choice_temperature": 0.1},           # shipped 0.05
    "confl02": {"confliction_weight": 0.2},
    "regard_stance": {"regard_unit": "stance"},      # B98.09
    "comp05": {"competence_gain": 0.5},
    "scarshift05": {"scar_weight_shift": 0.5},
    "sworn05": {"sworn_bond": 0.5},                  # B98.93
    "connect06": {"connection_chance": 0.6},         # B98.06
    "temper05": {"temper_gain": -0.5},               # B98.13 (sign: negative = focus cools the draw)
    "intent05": {"intent_disclosure": 0.5},
    "scruple": {"refusal_axis": "deontological_instrumental", "scruple_temperature": 0.2},   # B98.88
    "rival05": {"rival_gain": 0.5},                  # B98.16
    "scarcap": {"scar_season_cap": "element"},
    "scargroup": {"scar_season_cap": "element", "scar_lean_floor": 0.2, "scar_vindication": "on"},
    "clamp": {"stance_clamp": True},                 # B98.11 (EQUAL expected)
}
