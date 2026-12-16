# Handoff — FA (Faction Actions)

**Pointer index.** Every row names where its fact lives — a ledger id (its LAST row governs), a `path` or `path:line`, or a command to run. Restate no count, status or date of state here. Narrative: `registers/handoffs/HANDOFF_FA_history.md`.

## Open
| item | where it lives | next step |
|---|---|---|
| Track R04.c2 — IN FLIGHT | `workplans/valoria_workplan_v16.md` §7.4 card `R04.c2`; id blocks §4.5; open `a17dded94` | built S-R04.c2.04, B32.07, B98.60, B32.14, B37p.01, S-R04.c2.03, B37p.02, B37p.03, B32.33, S-R04.c2.01, S-R04.c2.02, B44.R2, S-R04.c2.06, B43.04 · close final · reviewed none · session session_01Ub36iPxUgrKX8Aw1UtYbDQ · functions and keys edited named in the first commit's body (§1.4.9) |
| Track R04.c4w — IN FLIGHT | `workplans/valoria_workplan_v16.md` §7.4 card `R04.c4w`; id blocks §4.5; open `none yet` | built none · close none · session none: the session writes its own id here in its first commit, stops if another session's is here · its first commit names the functions and keys it edits (§1.4.9) |
| B43's remainder: B43.04 step 2a (the after-reading) | `FORK:81e389745:workplans/valoria_master_workplan_v13_part3.md` B43.04 → v16 S-R04.c2 (v14 head §8.1, §16.4) | taken on Batch B49's closing tree (`b7909a5`); the batch's other positions landed (B43.07 at `91db993`, the rest in `cfa325224..70306c0`) |
| B21 acceptance not met at close | `python -m engine.season.harness.register --requirements` (R-04.a, R-04.c2); `engine/season/hole_register.yaml` H-615; `python tools/m1_acceptance.py --summary` | read H-615; the plan's B23 block → v16 R04.c4w / B21b → v16 S-R04.c2 own the follow-up |
| At B12b.44's x5 `subsistence_weight` arm a short cohort's refused `examine` on its own id stands where `tend` stood at x1 (and B12b.42's `fed` conjunct refuses some) | the comment above the assertion in `engine/season/tests/test_cp_t03_08_tend_on_the_wounded.py::test_rem52s_fall_is_tended_by_31_of_37_while_the_seat_news_floods_oblige`; control: the test's world swept to `SUBSISTENCE_X1` | B12b / B98 owner (B98 → v16 §6, spread by dial): read why a refused `examine` outranks `tend` at the shipped arm; not explained, not a ruling |
| Seat faction heads and let a head act (#445 P-3; FORCE-FOREIGN's cast) | FA-01 (`FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md`); `engine/season/offices.yaml`, `engine/season/harness/populated.py` | Mechanism landed at B-J with no data edit: `engine/season/tests/test_fa01_head_seats.py` (the plan's `aperture 4 0` EXIT was run once: reading in commit `98c7bea2`'s body, taken before the IN-48 revert, which changes no `engine/` byte but the new test) (the six authored heads hold own-faction seats; the Restoration head's seat acts refuse on purview, see its docstring). Content, the plan's recommendation (#457 D4, RS-21 item 4, [medium; Jordan to correct]): one foreign faction, two seats, in `references/npc_registry.yaml`, built at B-V (closed `b1eabf5d`); the Schoenland trade demand's one copy is FA-01's (G-6) and it is UNBUILT: its input never reaches a foreign prefect, `ED-IN-0298` (needs_jordan), H-234 |
| Insurgency and an emerged faction (H-186); vassalage (H-101) | IN-30 (`FORK:1b7c2f87:workplans/valoria_master_workplan_v11_part5.md`) and IN-40 (landed `3f320093`) | IN-30: stopped at B-U; see `engine/season/hole_register.yaml` H-186; IN-40 (landed `3f320093`): H-101 answered [medium; Jordan to correct], `under` is derived (rung containment plus a seat-holder's `oblige`), never a stored parent |

## Standing orders — do not re-raise, do not do
| order | source |
|---|---|
| Do not author faction-roster content assuming the old territory-nesting model — local/provincial/national tiers are independent, people-based | ED-IN-0047 (B12) |
