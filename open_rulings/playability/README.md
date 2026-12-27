# Working files behind `proposals/2026-12-26-detail-and-playability.md`

Reference only. Nothing here is canon, decides anything or feeds a tool. Where these disagree with the report, the
report is later; where either disagrees with the code, the code wins.

## Documents
| file | what it is |
|---|---|
| `BRIEF.md`, `FABLE_BRIEF.md` | instructions to the collating agents and to the adjudicator |
| `slice_A` to `slice_F` | code collations: economy; personal combat; mass battle; character; verbs and politics; information and courts |
| `slice_G`, `slice_H` | precedents; playability practice (web research; several items are search excerpts) |
| `ADJUDICATION.md` | Fable's verdicts, **before** correction |
| `CRITIQUE.md` | Opus's attack on them; its corrections are in the report |

## Which script gave which figure
Scripts are as run: they hard-code `/home/user/ttrpg`, and some read files beside themselves that are not included.
They ran at trees `303638db` to `25686532` (same code; only ledger rows differ). The mapping is from each script's head
and output; only `crit/food.py` was run a second time.

| figure in the report | script |
|---|---|
| famine from season 5 or 6 (seeds 0, 2), none without the labour table; winter setting starves 27 towns | `probes/crit/food.py <arm> <seed> <seasons>` (arms `base`, `nocrew`, `year`, `yearmean`); `food2.py` is a variant |
| top two pursuits change about 4% of first choices (regard counted) | `probes/crit/purs.py` |
| removing personality about 12%, regard about half; the agent's own swaps | `probes/probeD/probe.py`, `probe2.py`, `probe3.py` |
| one roll breaks a body of men (18 of 20 lost against 20 of 20 won) | `probes/adj/stand_check.py`; also `probes/C_probe/stand.py` |
| unassigned men at world start; battle timing; troop-type match-ups | `probes/C_probe/inst.py`, `time_battle.py`, `ttypes.py`, `rev.py`, `multi.py` |
| empty smithies, no coin, mine yields | `probes/probe/smith.py`, `econ.py`, `build.py` |
| towns short of salt only | `probes/probe/salt.py`, `salt3.py` |
| hearth occupancy (21 of 263) | `probes/probeD/hearth.py`, `homes.py` |
| seats by rung, the King's household | `probes/E/rungs.py`, `king_in.py`, `prel.py` |
| offer-list sizes, what reaches the King | `probes/E/an.py`, `cls.py` |
| people without offices, settlements without crowds; which seats can judge | `probes/crit/w2.py`, `pet.py` |
| 20 of 21 fights dagger against dagger | `probes/season_count.py` |

**No script was saved** for the weapon and armour swap figures, the swords that never cut, or the news-feed counts;
see slices B and F for how they were run.
