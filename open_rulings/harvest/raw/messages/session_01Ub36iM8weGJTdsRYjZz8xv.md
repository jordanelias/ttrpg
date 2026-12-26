### 2026-12-24T05:45:34.528Z
L2 (running, not stopped): `tools/export_mb_contact.py` writes TWO artifacts, engine/engine_params/mb_contact.json AND modules/mass_battle/core/contact_table_data.py (the same data as a Python literal; --check refuses if it differs). Your write list names only the first. Unless you say otherwise, I will commit the generated contact_table_data.py too (exporter output, no hand edit), since --check cannot pass without it. Base 806545a9, engine fingerprint a42db1e31d15.

### 2026-12-24T17:34:30.207Z
COMPLETE L2 https://github.com/jordanelias/ttrpg/pull/858 0dd269d3d70d528e6b526a445996245bba17dd61
    --check OK (a42db1e31d15, 3600 pairs); test_export_mb_contact 4 passed. One other red among the mass-battle contact tests (test_a_field_shifted_by_a_fraction_of_a_pitch_fights_the_same) fails identically on main b2678989; export_oracle_pins --check drift (season_registries) is also on main. Neither fixed.

### 2026-12-24T17:34:30.207Z
L2 addendum, PR #858 at 0dd269d3: GitHub auto-subscribed this session and reported two failed checks, "Validators (blocking)" and "Validator Unit Tests". Per your rules I did not open their logs; I unsubscribed and posted nothing on the PR. Causes are unconfirmed. Seen locally: test_mass_battle_contact_draw fraction-of-a-pitch red and an export_oracle_pins drift, both also on main b2678989; freshness_gate passes. The full suite was not run.