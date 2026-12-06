"""Combined ship-sets for the full-season runner (scratch overrides only)."""
SHIP_A = {  # every flip of this group B98 plans, at B98's value, plus the scar cap (saturates by season 2, O4 M3)
    "aim_gain": 1.0, "risk_gain": 0.5, "confer_fit_weight": 0.5,
    "rank_step": 0.25, "cross_chain_step": 1.0, "faction_power_step": 1.0,
    "regard_unit": "stance", "stance_clamp": True, "temper_gain": -0.5, "rival_gain": 0.5, "sworn_bond": 0.5,
    "connection_chance": 0.6, "refusal_axis": "deontological_instrumental", "scruple_temperature": 0.2,
    "scar_season_cap": "element",
}
SETS = {"shipA": SHIP_A}
SHIP_B = dict(SHIP_A, scar_lean_floor=0.2, scar_vindication="on", scar_weight_shift=0.5, intent_disclosure=0.5, competence_gain=0.5)
SHIP_C = dict(SHIP_B, stance_scale=0.8)
SETS.update(shipB=SHIP_B, shipC=SHIP_C)
# the recommended set: SHIP_B without the two flips whose premise is contradicted today (scruple: BA1's cells strike lie/forge for ~all;
# competence: CR-83's lie/truth separator absent)
SHIP_REC = {k: v for k, v in SHIP_B.items() if k not in ("refusal_axis", "scruple_temperature", "competence_gain")}
SETS.update(shipRec=SHIP_REC)
# REC2: REC without scar_weight_shift (scars still reach 2 for 82/86 by season 2 under cap+floor+vindication, so the shift moves everyone)
SHIP_REC2 = {k: v for k, v in SHIP_REC.items() if k != "scar_weight_shift"}
SETS.update(shipRec2=SHIP_REC2)
