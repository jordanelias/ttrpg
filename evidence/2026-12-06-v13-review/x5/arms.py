"""X5 arms: scratch overrides of REALM_FIXTURES (never a repo edit). name -> {fixture: value}."""
ARMS = {
    "control": {},
    # B98.89 pair, singly and together
    "tell_seen": {"telling_hearers": "seen_since_move"},
    "slant_uf": {"said_slant": "unshared_first"},
    "b9889": {"telling_hearers": "seen_since_move", "said_slant": "unshared_first"},
    # B98.18 / B98.19
    "notice_on": {"notice_arm": "on"},
    "notice_plain": {"notice_arm": "on", "notice_ob": "plain"},
    "rec_conc": {"record_concluders": 1},
    # predicted realm-inert (hash-equality test): hearing-half settings + self_told_floor (B98.94 probe said inert)
    "inert_bundle": {"fault_step": "minor", "sitting_exchanges": 0, "self_told_floor": 0.5},
    "privacy05": {"telling_privacy": 0.5},
    "npc_dec": {"npc_decider_roles": ("social_contest.proceeding",)},
    # conviction crisis: the told arm (emits conviction.moved, resets the count)
    "crisis_drawn_r": {"crisis_arm": "drawn", "crisis_obstacle": "routine"},
    "crisis_drawn_d": {"crisis_arm": "drawn", "crisis_obstacle": "demanding"},
    "crisis_drawn_p": {"crisis_arm": "drawn", "crisis_obstacle": "plain"},
    "scarcap_person": {"scar_season_cap": "person"},
    "said3": {"said_choices": 3},
    # PROCEEDING_SETTINGS liveness: the 15 B24p.04 left at control, set back to it (are V2's shipped values live in realm sittings?)
    "proc15_ctrl": {"fit_level": None, "answer_level": None, "repeat_step": 0.0, "esteem_step": 0.0, "off_step": 0.0, "ploy_step": 0.0,
                    "grain_strain": 0.0, "start_step": 0.0, "crowd_lean": 0.0, "heckle": 0.0, "room_level": 0.0, "heard_step": 0.0,
                    "gap_step": 0.0, "weary_step": 0.0, "awe_step": 0.0},
    # memory: does forgetting fire/break anything when the cap binds inside one season (shipped 3200 never binds in 2 seasons)
    "ledgercap100": {"ledger_cap": 100},
    "shipA": {"telling_hearers": "seen_since_move", "notice_arm": "on", "notice_ob": "plain", "crisis_arm": "drawn", "crisis_obstacle": "routine"},
    "shipB": {"telling_hearers": "seen_since_move", "crisis_arm": "drawn", "crisis_obstacle": "routine"},
    "bears_synth": {},
    "bears_synth_max": {},   # upper bound: all interests bear +1 for the matter   # consumer-liveness probe of the bears hook (patched in run.py), no fixture change
}
