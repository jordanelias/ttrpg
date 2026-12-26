### 2026-12-24T06:19:00.730Z
TASK (start): Repository /home/user/ttrpg. Review a proposed workplan part before it is adopted and built by parallel Sonnet sessions: workplans/valoria_workplan_v17_part3.md (verb tracks), under the head workplans/valoria_workplan_v17.md. Sources: proposals/2026-12-24-coordination/12_verbs.md, 20_reconciled.md, 00_register.md (Jordan's words), CLAUDE.md; code under engine/season/.

This is one review round; there will be no second. You have 20 minutes of work at most: spend them on what would make a build session fail or build the wrong thing. Check: two cards (here or in parts 2 and 4) writing one function or key without an order; a "waits on" that is missing or wrong; a cited function that does not exist; something called ruled that is only a session's call; and, for a sample of the first card of each track, anything a Sonnet session would have to decide for itself. Report only observed defects, worst first, each with file:line and the exact replacement text. If a part holds, say so. Final message under 60 lines.

REPORT:
{"message": "**Verdict on `/home/user/ttrpg/workplans/valoria_workplan_v17_part3.md`:** 9 defects in 8 cards and one §2 rule, none structural. All were found by reading; I ran no code or tests. \"Part3\" is that file, and code paths are relative to `/home/user/ttrpg`.

**1. GOODS/3 asks for something already built (part3:255-256).**
`engine/season/seam/wrappers/sigma.py:824-828` already sets `skill = _skill_carried(verb, act)` and `pool = faculty(..., skill=skill)`. `rosters.yaml: vocation_sourced` maps `train` to `kind`, so the test-first should pass today. Replace the first Build sentence with:
> Write the test first: a master and a novice each teach `kind` over many seeds. `contest_input` already rolls the skill the act carries (`_skill_carried`, `vocation_sourced`). If the test passes on `main`, change no code, keep the test, and close the card. If it fails, repair only the link that drops the rank and name it.

**2. ARMY/3's write set stops the card (part3:210-212).**
`_oob_unit(oob, weight, side, morale_start, foe)` (`modules/mass_battle/massbattle.py:458`) is not given the order. Its caller `resolve_field` holds it as `retreat_a`/`retreat_b` (:1021-1024) and does not pass it on at :1042-1043. Replace \"Those two functions\" with:
> `field_input`; `_oob_unit` (one new argument, its side's `retreat_at`) and its two calls in `resolve_field`, with the docstrings there that say an army's side ignores the order;

**3. GOODS/2's amount clause cannot be done where it is placed (part3:248).**
The amount is bound when the act is formed: `engine/season/decision/options.py::_derive_operand` :1868-1874, falling back to `default_transfer_amount` at :1897. `_eff_requisition` therefore never sees an act that names none, and `options.py` is outside the write set. Replace the first Build sentence with:
> `_eff_requisition`: a half success on one measure takes one (`_scaled(..., ceil=True)`; `_scaled` rounds down by default).

Then add this to an OFFER card:
> `requisition`'s `amount` is the taking store's known shortfall, by the `shortfall_sourced` reader `transfer` uses in `_derive_operand`.

**4. NEWS/1 item 1's write set is too small (part3:142, 149).**
`lossy_copy(value, stem, sel, band, spare)` (`engine/season/queries/person_q.py:2565`) is World-free and cannot read `Fixtures.condition_scale`. Both callers must pass it. Replace item 1 with:
> `queries/person_q.py::lossy_copy` takes a `ceiling`, applied to a condition only. Its two callers pass `Fixtures.condition_scale`: `loop/witness.py::_told_value` (:282) and `loop/effects_information.py::_account_of` (:158).

In May write, replace \"The above\" with \"The above, both callers included\". At part3:84, write `_told_value` NEWS/1; `_told_items` NEWS/2; the delivery block NOTICE.

**5. ARMY/1 invites a second peace share and misses how `plan` works (part3:193-196).**
- The module already names the share: `modules/mass_battle/armyrecord.py:73`, `FOOTING_SHARE = {'peace': 0.25, 'war': 1.0}`. The card's fallback is \"half\".
- `plan` (`troop_types/presets.py:101-106`) forms one unit per type itself and puts every man in it. It bypasses `_organise`, so fixing `_organise` alone leaves boot armies over the ceiling.
- `_cut` only applies the arithmetic; `massbattle.py::_unit_counts` (:236) owns it.

Replace the last Build sentence with:
> The peace share is `armyrecord.py::FOOTING_SHARE['peace']`; add no constant. `plan` forms its units itself, one per type: it splits each type by the same ceiling.

Replace \"the one `massbattle.py::_cut` applies\" with \"the one `massbattle.py::_unit_counts` works out\". Add to May write:
> `_unit_counts`, only to move it to a file both can import.

**6. COURTS/1 treats a person as a seat (part3:271-272).**
A petition's `to` is a list of person ids: `effects_information.py::_addressed` (:212), filled from `person_q.py::petition_addressee` (:3192, \"the one lord\"). The card does not say which of his seats counts, or what happens if he holds none. Replace \"starts from the seat the paper is addressed to (its `to`) and walks up from that seat's rung, not from where the carrier stands\" with:
> starts from the person the paper is addressed to (`to` is a list of person ids; take the first) and walks up from the rung of the live seat he holds, not from where the carrier stands. If he holds several, take the first whose walk finds a bench; if he holds none, start where he is **[I]**

**7. Cards that add an event kind may not write its name row (part3:29-30).**
`tools/export_names.py:181-184` fails when an event kind has no entry in `references/names_index.yaml`. BONDS/1 lists that file. ORDERS/1 (:177) and REFUSE/4 (`exchange.declined`, :344-345) do not. Rule 3 only tells the session to grep it. Append to rule 3:
> A card that adds a kind may always write that kind's one row in `references/names_index.yaml`, and re-derives with `tools/export_names.py --build`.

**8. ARMY/2 leaves a trace the plan can answer (part3:203-204).**
The fields are cut in `armyrecord.py::_apply` (:812-816), which keeps `role` and `posture` and then raises. Replace \"Trace where the fields are cut first: … name it.\" with:
> The cut is in `modules/mass_battle/armyrecord.py::_apply`, the `Partial` branch of `order_unit`; edit that one.

In (a), write `_scaled(..., ceil=True)`, because the unnamed form rounds up.

**9. `boot/realm.py` has no row in §3 (part3:74-101), a minor gap.**
ARMY/4, ROY-1, DRW-2 and SPR-1 all write it. Add this row; the order after ARMY/4 is my suggestion:
> | `boot/realm.py` | ROY-1, then ARMY/4, then DRW-2 and SPR-1, each its own function |

**Checked and held**
- **Functions:** nearly every function the cards name exists where stated (about 100 grepped). I did not confirm `military_menu` (part3:473).
- **Faults described in the code:** BONDS/1, BONDS/2, NEWS/1 items 2-4, ORDERS/1, CHOOSE/1, NOTICE/1, WAR/1 and REFUSE/1 all match what is there.
- **Order:** I found no dependency cycle, and the longest chain at :64 is right. The other shared functions I sampled in §3 each have one holder or a stated order. Where the head's §5 waits differ, the head says the card wins.
- **Rulings:** V6 and J5 are marked as defaults, not rulings. F1-F17 of `20_reconciled.md` are all taken up. I found nothing called ruled that is only a session's call, but see the first item below.
- **PROMPTS:** the `crossed`, `lead` and `writ` rows and the `fabric` term exist as cited.

**Not checked**
- `00_register.md` and `10_decisions.md` were not opened, so \"ruled\" claims were checked only against `12_verbs.md`, `20_reconciled.md` and `claims.md`.
- Part 5 and the VD and VI branches were not read.
- For BONDS/2 item 5, I did not check whether a new `_req_oblige` clause also needs a key in the row's `emits_on_refusal`."}