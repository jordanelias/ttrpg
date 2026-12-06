SINGLE_IN_RR = ['aim1', 'risk05', 'risk05_nerve', 'fit05', 'rank025', 'cross1', 'fpow1', 'scale08', 'scale04', 'duty0', 'duty2',
                'refmem1', 'temp01', 'confl02', 'regard_stance', 'scarshift05', 'sworn05', 'temper05', 'scruple', 'rival05', 'clamp']
_B98 = {"aim_gain": 1.0, "risk_gain": 0.5, "confer_fit_weight": 0.5, "regard_unit": "stance", "stance_clamp": True,
        "temper_gain": -0.5, "rival_gain": 0.5, "sworn_bond": 0.5, "rank_step": 0.25, "cross_chain_step": 1.0, "faction_power_step": 1.0,
        "refusal_axis": "deontological_instrumental", "scruple_temperature": 0.2}
EXTRA = {
    'temp0': {"choice_temperature": 0.0},             # the draw removed: what is left tied is broken by (verb, subject)
    'scale02': {"stance_scale": 0.2},
    'b98_flips': dict(_B98),                          # every B98 flip of this group at its planned value, stance_scale at control
    'b98_flips_s08': dict(_B98, stance_scale=0.8),    # + B98.07 at 0.8
    'all_on': dict(_B98, stance_scale=0.8, confliction_weight=0.2, scar_weight_shift=0.5, refusal_memory=1.0, duty_weight=2.0),
    'all_on_t0': dict(_B98, stance_scale=0.8, confliction_weight=0.2, scar_weight_shift=0.5, refusal_memory=1.0, duty_weight=2.0,
                      choice_temperature=0.0),
}
