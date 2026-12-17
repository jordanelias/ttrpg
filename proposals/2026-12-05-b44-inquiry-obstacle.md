# What an unopposed inquiry's obstacle reads (B44.06, H-429)

## Status: PROPOSED

Reference only (CLAUDE.md §0.05): it resolves nothing at runtime and queues no build. It answers H-429's open
question, "what would vary an inquiry's obstacle", against the code as it stands.

## Conclusion

**No further fact is owed, and no member is added.** Both facts the card names are already read at HEAD, each by an
existing member or operand, so H-429's premise ("an unopposed inquiry's obstacle never varies") was true of the tree
it measured (B05.23) and is false for this one. No build item is owed.

**The reading (R04.c7 close, 2026-12-17, tree `75598e558` plus the close's fixes).** The obstacle `modules/social_contest/roll.py::obstacle`
composes for every `surveil` and `research` record the roll reads (`seam/wrappers/sigma.py::_read_social_roll`, tapped in a scratch script
not kept; dealt and estimated reads alike), seeds 0, 1, 2, two seasons, `PYTHONHASHSEED=0`, `build_realm(seed)` then
`engine.season.harness.populated.run(2, seed, None, w)`:

| seed | `surveil` reads / obstacle values | `research` reads / obstacle values |
|---|---|---|
| 0 | 11 / {4.25, 4.75} (`rank_gap` 0.25 or 0.75) | 9 / {4.0, 5.0} (`forgery` 1.0 or absent) |
| 1 | 3 / {4.25} (`rank_gap` 0.25) | 9 / {4.0, 5.0} (`forgery` 1.0 or absent) |
| 2 | 2 / {4.25} (`rank_gap` 0.25) | 12 / {4.0} |

Both members the conclusion names move the dealt obstacle in the realm: `rank_gap` for a Rung subject, `forgery` for an
examined Record. The 4.0 H-429 measured is the floor of `research`'s set, not its only value.

## What the live code reads

- `research` asks of a Record and `surveil` of a Rung (`rosters.yaml`, the `lead` row: "`research` a Record,
  `surveil` a Rung"). Neither subject is a person, so `_opposition_of` returns `None` and `opposition` reads
  `opposed_ob(pool_default)` (`modules/social_contest/roll.py::obstacle`). That constant is the 4.0 H-429 measured.
- Both rows are `form: inquiry`, so `_read_social_roll` (`seam/wrappers/sigma.py`) adds `max(record's forgery_quality,
  epistemic.trail_concealment(...))` to the obstacle as the one `forgery_quality` operand. `trail_concealment` is B11.68:
  the strongest live cover (`conceal`'s Record) among the doers of the trail the inquiry could uncover.
- `rank_gap` is `_rank_gap_of(w, via, opposite)`. For a non-person subject `_opposite_of` returns the subject, and
  `_rank_gap_of` reads a Rung's own `rung_kinds` rank above the rank of the seat `Act.via` names. `rank_step` ships
  `0.25` (`data/fixtures.py`, B49.07), so `rank_gap` is listed wherever the rung stands above the actor's seat.

## (1) Which member carries "what is examined"

`rank_gap` carries the subject's standing (the rung); `forgery_quality` carries the examined Record's quality and the
trail's cover. `gravity` is module-bound to the abridged proceeding (`proceeding.py::_gravity_term`) and an inquiry
never proceeds. `stakes` is `stakes_ob` of the Tenure kind the act opens, and an inquiry opens none. `standard` needs a
docketed matter heard by a bench, and an inquiry has neither. B22.01 rule 3 ("one term, one member") therefore sends
the question to `rank_gap` and the forgery operand, which already exist. No new member.
**Falsifier:** a `research` or `surveil` reading in which the examined fact holds (a forged Record, a covered doer, a rung
above the actor's seat) and the composed `terms` carry no `forgery_quality` or `rank_gap` entry.

## (2) The candidate facts, each from its owner

| fact | owner | status |
|---|---|---|
| the record's own forgery quality | `Record.forgery_quality`, read in `_read_social_roll` | read |
| a cover the subject holds | `epistemic.trail_concealment` over `live_cover` (the Record `_eff_conceal` writes) | read (B11.68) |
| the subject's rung or seat | `rank_gap` against `_rank_gap_of` | read where `rank_step` > 0 (shipped 0.25) |

The card's "a cover the subject holds (`cover.assumed`)" is the third owner it did not find: the cover is read through
the Record's `forgery_quality`, so a `cover.assumed` reader would count one cover twice.
**Falsifier per fact:** hold the fact and read the obstacle with it, then without it (the same world, the cover or
forgery made `Failure`, or the rung put at the actor's own seat). If the two obstacles are equal, the fact is not
read, and that member has a defect, not a missing design.

## (3) What ships until values are set

`opposition` at `pool_default` and `difficulty` stay as today. `rank_step` stays at its shipped 0.25 (H-610, swept 0 / 0.25 /
0.5 by B49.07). The forgery operand's step is the roll's own. Every other member stays absent (0), so today's obstacle is
the control. This design sets no value.

## (4) Falsifier of the conclusion

"No further fact" fails if a fact that makes an inquiry harder in the world's own terms (what an examined site's
condition conceals, a witness's reluctance) is held and no existing member reads it. That reading would be a new
design choice, put to Jordan with a named reader by symbol. None is proposed here, because none of the three owners above
is found silent.

## Row ownership

H-429 is a measured gap whose cause (an unvarying obstacle) does not hold at this tree: the reading above shows each
inquiry's obstacle taking more than one value in the realm, through the existing members. No row is owed.
