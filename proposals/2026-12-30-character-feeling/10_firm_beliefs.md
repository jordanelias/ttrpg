# Firm beliefs: what is left of a build that was lost

## Status: RECORD ONLY. Nothing here is in the game, and merging this page ratifies nothing. Rulings: `ED-IN-0615`, `ED-IN-0618`, `ED-IN-0619` (Jordan, 2026-12-30). Every number is an assumption, for Jordan to correct.

**The build was lost with the container it was made in, never having been pushed; this was found on 2027-01-01. This page is what it is to be rebuilt from.** It is written from the session's own notes. The crisis function below is copied from a printout of the code; everything else is from summaries, and there is no diff.

## What it was for

*Rigid or flexible in beliefs* says how firmly a person holds what they believe, and not which acts they like (`ED-IN-0619`). Nothing about it is a single roll (`ED-IN-0615`).
Why, and what the change was to do to each kind of act, is in `08_to_obey.md`; this page adds only what the build settled.

## The firmness rule

- **Where a person stands.** `person_q.stand(p, axis)` is their place on a scale, from -1 to 1, read from their pursuits. On `rigid_flexible`, -1 is rigid and 1 is flexible.
- **How far they give way.** `person_q.gives_way(p, swing) = 1 + swing * stand(p, "rigid_flexible")`. `swing` is the setting `belief_give`, 0.5 (its hole-register row was to be `H-2422`). So a person gives way half as much at the rigid end, and half as much again at the flexible end.
- **The scale's places on kinds of act were removed**, since the scale no longer says which acts are liked.

Its three uses:

1. **Argument** (`_argued`): how far an argument moves someone is multiplied by how far they give way.
2. **A crisis of faith** (`conviction_after_crisis`): they break when the wounds to a creed they hold, times how far they give way, reach 3. This replaced a die.
3. **A person's own line** (`line_holds(p, fx)`): it holds with a chance of 1 - 0.1 x how far they give way, so 95 in 100 at the rigid end, 90 in the middle and 85 at the flexible end. It started from the fixed 90 now in the game.

The crisis function, as printed from the lost build:

```python
def conviction_after_crisis(p: Person, among: frozenset | None = None, swing: float = 0.0, reading: str = "any") -> dict:
    """`p.conviction` as a crisis of faith leaves it (IN-08 `12e` H13; ED-IN-0615, ED-IN-0619): WHERE HE STANDS DECIDES, AND NOTHING IS ROLLED. A reader: it returns
    a new vector and writes nothing; the write is `loop/resolve.py::_conviction_crisis`'s.

    HE BREAKS where the strain on a held creed, its scar count times how far he gives way (`gives_way(p, swing)`), reaches `SCAR_CRISIS_AT`: at the middle of the
    scale on the third wound, sooner the more flexible he is in his beliefs, later the more rigid. Short of that he holds, and the count stays for the next wound.
    [ASSUMPTION; Jordan to correct: the count is the strain and the stand turns it.] `among` is the creeds the calling act has just scarred him on, so a crisis
    follows THAT creed's count moving; `None` considers every held one.

    ONE CREED AT A TIME: where several break, the highest-held, ties to the first by name. For that one, `x`, the first branch that applies:
      * FOLD -- co-held with a creed it is `incompatible` with (`data/affiliations.py::INCOMPATIBLE`): `x`'s intensity goes to the highest-held such creed, clamped to the ceiling.
      * RESTABILISE -- something else, compatible, is held: NOT BUILT, the vector is left as it is.
      * DESTROYED -- nothing else is held: `x` drops, leaving the zero vector.
    "Held" is what `stands_for(p, reading)` says; a stored 0 is a rejection, which nothing can break and nothing folds into (IN-63).

    ⚠ Under the shared column of `affiliation_engagement` co-held creeds are wounded alike, so the higher-held folds into the lower. CREEDS ONLY: `Person.pursuits`
    has no `incompatible` relation to fold along. Person-side, no World (AX-2)."""
    stood = frozenset(stands_for(p, reading))
    held, scar, give = dict(p.conviction or {}), p.scar or {}, gives_way(p, swing)
    broken = [x for x in sorted(stood) if scar.get(x, 0) * give >= SCAR_CRISIS_AT and (among is None or x in among)]
    if not broken or not _fold_or_destroy(held, max(broken, key=held.__getitem__), stood):      # name order and `max`: a tie goes to the first name
        return p.conviction
    return conviction_map(held, where=f"{p.id}: conviction after crisis")
```

## Four tests that had to change

Recorded as one line each; the edits themselves are lost.

| test | what was done |
|---|---|
| `test_season_shape.py`, w9 check 5 | It failed through its own set-up, not the scale: the file switches some news off for every test. It was made to run the season as shipped, by undoing that switch |
| `test_temper.py` | It was made to go over only the scales that have places on acts (`_AXES`), since this one no longer has any |
| `test_cp_t03_02_band_ending_and_body.py` | It was given 30 duels to read. Why that many is not in the notes |
| `test_in62_decision_spread.py` | The stand-in it uses to watch the code was changed to fit. How is not in the notes |

## The eighth scale: dutiful or autonomous

Asked for by Jordan (`ED-IN-0618`): whether what one owes comes before one's own judgement (-1) or after it (1). It was to wait for the obeying rule (`08_to_obey.md`). The place chosen for each pursuit:

| pursuit | place | pursuit | place | pursuit | place |
|---|---|---|---|---|---|
| honour | -0.7 | reputation | -0.2 | wealth | 0.3 |
| stability | -0.5 | virtue | -0.1 | happiness | 0.3 |
| community | -0.4 | doctrine | 0 | scholastics | 0.4 |
| family | -0.4 | justice | 0.1 | liberty | 0.7 |
| stewardship | -0.4 | love | 0.2 | individuality | 0.7 |

**Its place for each kind of act is lost** and would have to be chosen again. `08_to_obey.md` does not give them.

## Measurements, all older than main

Summaries only: the run files are lost, and these were taken before the lines people will not cross, the houses' ambitions and everything since. **Take them again before relying on any.**

Worlds 0 to 4, before and after *both* scales together:

| | before | after |
|---|---|---|
| all acts | 28,639 | 26,854 |
| wars | 31 | 44 |
| orders and requests obeyed | 585 | 469 |
| papers sent | 3,224 | 2,468 |

- **The wars:** with `belief_give` at 0 they were 45, so the rise did not come from the firmness rule. I put it down to removing the scale's places on acts.
- **When a crisis breaks:** at the second wound at the flexible end, the third in the middle, the sixth at the rigid end. Of 46 named people, 40 would break on the fourth, 5 on the third and 1 on the fifth.
- **Who gets that far** (with both scales in, two worlds, eight seasons): nobody has four wounds on one creed they hold through the third season. By the eighth, 7 people do in world 0 and 9 in world 1.
- **Changes of faith** in those eight seasons: 13 in world 0, of which forging set off 11, and 16 in world 1, of which forging set off 14.
- **Wounds to a pursuit,** such as justice or liberty, pile up on nearly everyone. Counting creeds and pursuits together, by the eighth season 40 people have four or more on some one of them in world 0, and 38 in world 1. In world 0 about 50 acts a season left a wound and about 26 healed one.

## Two questions still open

Asked by the coordinating session, to be answered before the firmness scale goes in:

1. **Why does a forged paper wound a creed, and should it?** Nearly every change of faith came from forging. The count should first be taken again with people's own lines in the game.
2. **What do wounds to a pursuit do today?** They cause no crisis. If they do nothing, stop recording them. If they do something, they should heal about as fast as they come, or everybody ends up the same.
