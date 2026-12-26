# The trials behind `decisions_b.md`

Measurement only. Nothing here is meant to ship: the patch is switched by an environment variable and is written to be read once.

## To run one again

1. Export the version measured: `git archive 303638db5 | tar -x -C <tree>`.
2. In `<tree>`: `patch -p1 < rules_switched.patch`.
3. In a folder that holds a `runs/` folder: `TREE=<tree> OUT=. PYTHONHASHSEED=0 VAR=<options> python3 <scripts>/land.py <name> <world> <seasons> <none|crowd|all>`.
4. `RUNS=runs python3 <scripts>/fin.py <name>` prints the summary, for worlds 0, 1 and 2 (`show.py` prints chosen seasons and takes `RUNS=runs/`).

Three stored runs were repeated from a clean export this way (six, eight and twelve seasons) and matched the stored readings exactly.

## The options (`VAR`, separated by commas)

| option | what it does |
|---|---|
| `worked` | a producing place wears by the share of its hands that is missing |
| `mend` | crowds may mend |
| `storm=200` | a storm takes a flat 200 (the decision says a fifth of what stands) |
| `nostorm` | no storms |
| `riot=once` | a crowd must be hungry now, and rises once for each hunger |
| `riot=asked` | the same, and only after it petitioned about its town in an earlier season. It does not check for a refusal, which the decision does ask |
| `riotfail=none` | a failed riot injures nobody |
| `armsfrac` | soldiers are taken off the fields by their true share, not a whole head |
| `growstore=N` | crowds grow only while the whole realm's store holds N seasons' food (the decision asks it of the stores a town can draw on) |
| `yield=X`, `grain=N` | both foods times X; or grain set to N |

## Which run stands behind which table

`readings/<name>_s<world>.jsonl`, one line a season.

| table in `decisions_b.md` | runs |
|---|---|
| 1, nobody acting | `n_base` (none); `n_frac` is the same with `armsfrac` and is not in the tables |
| 1, tried together | `l_100`: `worked,mend,storm=200,riot=asked` |
| 3, heads and riots | `n_base`; `c_base` (no options); `r_once`: `riot=once`; `r_asked`: `riot=asked` |
| 3, people who had eaten; no price for failure | `k_now` (no options); `k_nofail`: `riotfail=none` |
| 5, whole runs | all have `worked,mend,storm=200,riot=asked,armsfrac`, then: `z_n` `grain=44`; `y_48` `grain=48,growstore=2`; `v_40`, `v_44`, `v_46`, `v_48` that grain with `growstore=4` |
| not in the tables | `f_100`, `f_110` (`growstore=2`, `yield=1` and `1.1`), `z_g` (`grain=44,growstore=2`), `y_46` (`grain=46,growstore=2`) |
| everyone acting (hunger by war, razing, mending, riots) | `A_s0` (two seasons), `A_s1` (three); made by `allrun.py` on the unpatched version |
| where the grain goes | `flow_<grain>_<world>.txt`; `x` marks no limit on growth |

Single checks, which print and keep nothing: `food.py` (harvest against need), `balance.py` (the sum over the realm; `ARMS=1` counts soldiers as today), `arms2.py` (soldiers against farmers lost), `storm.py`, `odds2.py` (riot odds), `riotsite.py` (what a won riot changes),
`petans.py` (what the King may do about a petition), `raze.py` (razing and the fifteen provinces).

## Cautions

- Many runs were stopped early to free the machine, so lengths differ. Read the last line's `season`.
- **Do not use the `hands` field.** It averages over every place with a building, houses included, so it reads 0.975 when a third of the working towns are at half crew. It hid the soldier fault from me at first; `arms2.py` is the honest reading.
- `riot_fed` counts riots by crowds that had eaten that season. It is missing from the runs made before `k_now`.
- `sec` was measured with several runs sharing four processors and is no guide to speed.
