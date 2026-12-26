# Movement, formation and frontage in mass battles: who rolls, and what development left behind

## Status: PROPOSED (2026-12-26, lane MB; `ED-MB-0167`). Part 5. A history read from the full (unshallowed) repository. The ruling in section 0 is Jordan's and binds; the rest is reference. Nothing is built.

## 0. The ruling

Jordan, 2026-12-26, on reading the audit's finding that one roll decides a fight:

> One roll DOES NOT DECIDE. each cell in contact rolls individually

[ASSUMPTION: it governs both draws, the casualties a cell inflicts and whether men stand. Basis: it answers a
finding about the stand draw, and "each cell in contact rolls" names no exception.]

## 1. The verdict

**`main` does not do this, and no committed engine has ever rolled once for each contact cell.** The finest rolling
ever committed was one roll per column (11 May; again in a prototype on 31 May that was never wired in). Since the
afternoon of 11 May every committed engine has rolled once per pair of bodies. Much other per-cell work was built
and then left behind, listed in section 3.

Measured on `main`'s code, one field of equal sides over 17 ticks of melee: **6 casualty draws a tick (one per side
per pair of bodies), with 7 cells a side in contact in each pair.** A rout on a flank or rear arc is one draw for the
whole body (`orchestration.stand_draw`), and its failure sets every cell's morale to zero (`Unit.set_morale`).

## 2. The line of development

| date (2026) | what the engine did | commit |
|---|---|---|
| 11 May | SIM-MB-05: a unit is three columns by two rows of cells; **each column rolls its own engagement** against the column opposite | `15d5475a5` |
| 11 May | SIM-MB-06 v5: cells move at their own speeds; **one pool and one roll per pair of bodies**, the pool scaled by troops and engaged width. The file's header records this as "Jordan choices Aii/Bii/Ciii/Eiii" (Bii is the pooled roll). No ledger row for it was found | `0121e84af` |
| 12 May | a facing for each cell; two cells contesting a place settled by speed, then size, then lot (a rule the file gives as Jordan's) | `82184cf04`, `c33aa93ae` |
| 14 to 15 May | v24 and v25: a position and heading for each cell, wings that path round the enemy's ends cell by cell, a ripple of displacement, a sightline that limits what a cell turns to | `4b957cb96`, `f8f2390b8` |
| 17 and 30 May | the engine is ported, and then rebuilt as the ratified engine, **from v22**. v24 and v25 were not carried over. No reason was found | `c6ecb5b91`, `0dea67d12` |
| 31 May | a prototype **rolls for each contacted pair of front cells** (column by column), steps the rear cell forward to refill its own column, and rotates a rested cell in | `75908b9e5` |
| 31 May, same day | the agent's own diagnosis says not to roll per cell: cells then held about 16 men, a pool of 4 dice, too noisy. The plan aggregates into blocks. **What was built kept one roll per pair**, with column bookkeeping for casualties and fatigue. The refill and the rotation were not ported | `0ec965917`, `b31fcc9db`, `75e74d110` to `48ae2d6ec` |
| 31 May | overlapping cells wheel to the enemy's flank, cell by cell; a movement and perception model from five of Jordan's directives | `e822c1d92`, `5418940e5` |
| 2 July | block ("field") movement switched on by default. **The routine that moves cells one by one returns at once and has not run since** | `ED-1089` |
| 4 July | each cell's men are summed into the unit pair's pool; still one roll (`ED-MB-0006`: "subunit power is the aggregate or derivation of cell power") | `2f7e5f878` |
| 23 July | close ranks: men are poured forward by rank order. It never read which cells were in contact | `1e229d61e` |
| 24 July | Jordan: "each cell has its own capacity to receive and issue damage". Casualties are allocated to the struck cells; the roll stays one per pair. The overlap wheel is restored **for a whole body only**, with the note "a per-cell goal is neither needed nor coherent here" | `ED-MB-0040`, `fbc93b05a` |
| 25 July | morale for each cell: **each cell draws its own break-point, and a broken cell stops fighting.** This is live today | `ED-MB-0042` |
| 20 to 30 November | the dice pools are deleted; one bell-curve draw per side per pair replaces them; a stand draw for a whole body is added at the first flank or rear contact | `2846ea9dc` |

## 3. What was built and is now missing or idle

| what | state today | bears on statement |
|---|---|---|
| a roll for each column (SIM-MB-05; the 31 May prototype) | absent | the ruling |
| the rear cell stepping forward into its own column | never ported; the pour comes from the last file of the last rank | 2 |
| rotating a rested cell to the front | never ported; depth is a divisor on fatigue | 2 |
| overlapping cells wheeling in one by one | replaced by a wheel of the whole body, only when all of it lies beyond the enemy | 11 |
| each cell walking to its own goal | dormant code | 3, 11 |
| v24 and v25: wings pathing round cell by cell, and the displacement ripple | not carried over; `main` records displacement as not implemented (`core/contact.py`) | 10, 11 |
| a sightline that limits turning | carried in another form (the field-of-view gate) | 9 |
| a morale break for each cell | **live**, checked every six ticks, but overridden by any whole-body draw | the ruling |
| a facing for each cell, struck-from arc for each cell, casualties placed on cells | **live** | 1 |

## 4. What this does to the audit

- **Part 1.** Finding 1 ("one roll at first contact decides") is a true account of `main` and, by the ruling, a
  defect to remove. The verdicts stand. The audit did not say that the melee casualties are also one draw per pair;
  they are.
- **Part 4, C5 is overruled.** It kept one stand draw for a whole body, moved it to the sixth tick and called the
  site Jordan's (`A-61`). His ruling is later. What survives of `A-61` is that a shock can break men below the band.
- **Part 4, C4 is overruled as to its use.** Strain summed over a unit's faces cannot be the obstacle of one draw.
  Each cell's own lack (its exposure against how full and fresh it is) can be the obstacle of its own.
- **Part 4, section 7, question 3** (first touch or six ticks) falls away. Question 1 (may tiredness break a unit)
  is now asked of a cell, and is not re-asked here.

## 5. What restoring it takes

All on owners that exist. None is built.

1. **Casualties per contact cell:** one draw for each contact cell where `core/contact_draw.py::resolve_melee_pair`
   draws one for the pair, each on its own key, each with that cell's arc, fullness and fatigue. With the present
   per-man table the spread of a whole body's total is unchanged when the cells are alike; what changes is that each
   cell's own state sets its own result. The 31 May objection does not apply: it was to dice pools on 16-man cells.
2. **Standing, per contact cell:** the per-cell break-point already draws cell by cell. A shock becomes a draw by
   each struck cell; a body breaks when its broken cells hold half its men (`CELL_BREAK_ROUT_FRAC`, live). The
   whole-body write of morale goes.
3. **Refill and rotation in the cell's own column**, from the 31 May prototype.

## 6. How this was checked, and what was not

- Every version of every mass-battle Python file on every branch was parsed (1,316 files parsed for dice calls made,
  directly or through a helper, inside a loop over cells or columns; 1,583 for names that no longer exist). Unmerged
  branches hold no per-cell rolling.
- The 6-draws figure is one hooked run of one field.
- A file whose path names neither battle, cell, formation nor envelopment would have been missed.
- Commit messages and code headers are the source for who decided what. Where one says a choice was Jordan's, that
  is the file's claim unless a ledger row holds the words.
- The design documents (`.designs/`) were not traced for features that were written down and never built.
