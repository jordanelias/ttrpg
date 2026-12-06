
## PER-SWITCH TABLE (verdicts)
Evidence keys: **RR** = Instrument I (re-rank, seeds 0 and 1, 86 deliberations each, `x1/rr_{0,1}.json`); **S1** = Instrument II single flip,
seed 0, one season vs `control 0 1` (`x1/r_<arm>_0_1.json`); **SA0/SA1** = ship-set A, seeds 0/1, two seasons vs control
(`x1/r_shipA_{0,1}_2.json`); **OBS** = obstacle census (`x1/obs_census.json`). All commands `PYTHONHASHSEED=0 python3 x1/<script> ...`.
Owner for every row: the `Fixtures` row in `engine/season/data/fixtures.py` (L2 data) and its one reader named in the file:line column; no
row needs a Layer-1 edit.

| switch | file:line (fixture · reader) | shipped | premise (what the game loses while off) | ON tested | fires? | per premise? | breaks? | emergence Δ | verdict | B98 row · would its rule pick this? | cheapest path |
|---|---|---|---|---|---|---|---|---|---|---|---|
