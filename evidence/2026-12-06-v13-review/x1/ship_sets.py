"""Combined ship-sets for the full-season runner (scratch overrides only)."""
SHIP_A = {  # every flip of this group B98 plans, at B98's value, plus the scar cap (saturates by season 2, O4 M3)
    "aim_gain": 1.0, "risk_gain": 0.5, "confer_fit_weight": 0.5,
    "rank_step": 0.25, "cross_chain_step": 1.0, "faction_power_step": 1.0,
    "regard_unit": "stance", "stance_clamp": True, "temper_gain": -0.5, "rival_gain": 0.5, "sworn_bond": 0.5,
    "connection_chance": 0.6, "refusal_axis": "deontological_instrumental", "scruple_temperature": 0.2,
    "scar_season_cap": "element",
}
SETS = {"shipA": SHIP_A}
