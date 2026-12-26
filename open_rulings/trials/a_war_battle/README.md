# Trials behind `decisions_a.md`: war, armies and battle

Scratch work of 26 December 2026, kept so that whoever builds step 1 of question 9 need not write it again. **It is evidence and a starting sketch. It is not code to merge**, and nothing in the game reads it.

## Run it

```sh
bash open_rulings/trials/a_war_battle/setup.sh /some/new/folder     # about five seconds; needs git access to claude/mb-standing
cd /some/new/folder && . ./env2.sh
env PYTHONHASHSEED=0 TAG=r5 $R5 python3 grp.py "heavy_infantry*6*500" "heavy_infantry*3*1000" 6 0     # one line of q7.log
```

`setup.sh` makes four copies outside the repository.

| folder | what it is |
|---|---|
| `main/` | the game at `303638db` |
| `held/` | `claude/mb-standing` at `2ae70355e5360aef0e1812ccef165d57ec0d6b20`, with three settings readable from the environment |
| `rule/` | the same commit with `patches/rule_on_mb-standing_2ae70355.patch`: question 8's rule |
| `order/` | `main` with `patches/army_order_on_main_303638db.patch`: the search for the order fault |

I rebuilt all four from here, found them identical to the copies I had used, and ran two lines of `q7.log`, `eqs.sh`, `atk.py`, `exp.sh` and Cannae on `main` again: the figures came out the same to the last digit. Always set `PYTHONHASHSEED=0`.

## The switches in the rule patch

With no switch set the patched copy gave the same figures as the held branch in the ten battles I compared. `$R5` in `env2.sh` is the whole recommended rule.

| switch | what it does | in the rule |
|---|---|---|
| `X_SPENT=1` | a column with no strength left is asked, once a clash, to stand | yes |
| `X_LINE=1` | men count as gone when their column has no steady cell left; an army breaks past half, unless a unit has not fought | yes |
| `X_GONE=0.99` | a unit is gone only when all its columns are | yes |
| `X_ARMYCELL=1` | the army's share is counted by men in columns and not by whole units | yes |
| `X_BAND=1`, `X_COLBAND=1` | Jordan's 15 to 30 per cent, for each unit and for each column | yes |
| `X_LULL=1` | an unused reserve holds the army only to the next lull | yes |
| `X_FLOOR=1` | in place of the fixed floor of 80 men | yes |
| `X_CELLARC=1`, `X_CPOS=1`, `X_POS=1` | sides judged by each cell's own facing, and by place | yes |
| `X_QMEN=1` | the strain of two sides weighed by the men struck | yes |
| `X_GAP=0` | no gap between units in a line | yes |
| `X_SYM=1` | men pushed apart in both orders and averaged | yes |
| `X_A6=1` | a broken unit raises no shock | yes |
| `X_UNIT`, `X_ARMY`, `X_ROWS`, `X_EXP` | breaking shares, opening distance in cells, killing figure | for trials only |
| `X_LINE=2`, `X_NOSTRAIN=1`, `X_AHEAD=1` or `2` | ideas tried and dropped | no |

`$R2` is the rule before Jordan's band, the lull and the floor. The first form of the rule is `X_SPENT=1 X_LINE=1`, with or without `X_CELLARC=1`.

## Which script gave which table

| in `decisions_a.md` | script | results |
|---|---|---|
| 8, "Today", the first table, and choice 1 | `one.sh` with `bars.py` | `b_main.log`, `b_held*.log` |
| 8, "Today", equal lines of other foot | `eqs.sh` | `equal_lines_eqs.log` |
| 8, attackers against defenders | `atk.py` | `attackers_atk.log` |
| 8, the first form of the rule | `one.sh`, `deep.sh`, `arcs_run.sh` | `b_spent.log`, `b_line.log`, `b_L30*.log`, `ca_*.log` |
| 8, the causes of the grouping fault | `gexp.sh`, `gexp2.sh`, `cellstat.py`, `cellstat2.py`, `why.py`, `q3.sh` to `q5.sh` | `printed_only.md`, `cs_*.log`, `ks_*.log`, `q3.log` to `q5.log` |
| 8, the order of the armies | `ord.sh`, `abl.sh`, `bias.sh`, `mir.py`, `q.sh` | `printed_only.md`, `q_sym.log` |
| 8, **the corrected rule** | `q7.sh`; read with `python3 gsum.py q7.log` | `q7.log`, `q7can.log`, `q7part.log` |
| 8, `main` beside it | `grp.py`, `can2.py` | `q2.log`, `r6.log`, `small.log`, `cannae_main_both_orders.log` |
| 8, the killing figure | `exp.sh` | `killing_figure_exp.log` |
| 8, one block or two | `split.py`, `split2.py`, `part.py`, `part2.py` | `sp_*.log`, `split_held.log`, `part*.log`, `p2_*.log` |
| 1, marches by hand | `runs.py`, then `exp2.py`, `f1.py`, `f2.py` | `e2*.log` |
| 1, whole seasons with the rule | `trial.py`, then `tsum.py`, `chk.py`, `chk2.py` | `trial_*.log` |
| 1 to 6 and 11, seasons as they are | `runs.py`, then `ana.py`, `wars.py`, `count.py`, `wounds.py`, `lords.py`, `decl.py` | `run_*.log`, `seasons_seed*.txt` |
| 4, two armies on a road; 10, the marshal's march | `meet.py`; `carry.py` | printed only; the figures are in the entries |

`runs.py` and `trial.py` need `cloudpickle`. They write the worlds the other season scripts read, and take ten to fourteen minutes of computing a world for three seasons. The saved worlds are not kept.

## What not to trust

1. **The rule fails its own bar.** Grouping still tilts a battle by up to two to one, a reserve loses three times in four, two to one is certain, and Cannae does not come out.
2. **`q2.log` to `q6.log` were fought with a flaw:** a second check, every six steps, still broke whole units at half. It was mended in the patch before `q7.log`, so running those scripts now will not give the same figures. Only `q7*.log` measures the recommended rule.
3. **Every battle run with `bars.py` and every Cannae except in `can2.py` was fought one way round,** the first army always first. Mixed armies on `main` and the held branch carry the order fault.
4. **Small numbers.** Most cases are 12 to 60 battles. A difference under about ten in a hundred means nothing.
5. **In `gsum.py`, "together" is meaningless for an army against itself:** the two orders are then the same battles read twice. Read "given first".
6. **`X_SYM` doubles the time of pushing men apart.** It shows the property wanted and not how to get it.
7. **A small lean to the army named first may remain:** 277 to 240 over all of `q7.log`.
8. **Not run:** the test suite, a fallen general, a feint, a siege, more than eleven units a side, or `run_cases.py` with its nine cases, which was not finished.
9. The patch adds about 165 lines, trial switches included. The switches read the environment inside inner loops; they are not a pattern to copy.
10. The figures in `trial_*.log` come from `main`'s battle engine, order fault and all.
