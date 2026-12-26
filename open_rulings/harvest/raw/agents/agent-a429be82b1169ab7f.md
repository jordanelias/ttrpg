### 2026-12-24T06:22:21.644Z
TASK (start): Repository /home/user/ttrpg. Apply these review fixes to workplans/valoria_workplan_v17_part3.md exactly, then stop. No second review, no commit, no other file. Line numbers are approximate; match on the quoted text. Verify a code claim only if a replacement cannot be placed.

1 GOODS/3: replace the first Build sentence with: "Write the test first: a master and a novice each teach `kind` over many seeds. `contest_input` already rolls the skill the act carries (`_skill_carried`, `vocation_sourced`). If the test passes on `main`, change no code, keep the test, and close the card. If it fails, repair only the link that drops the rank and name it."
2 ARMY/3 write set: replace "Those two functions" with "`field_input`; `_oob_unit` (one new argument, its side's `retreat_at`) and its two calls in `resolve_field`, with the docstrings there that say an army's side ignores the order;"
3 GOODS/2: replace the first Build sentence with "`_eff_requisition`: a half success on one measure takes one (`_scaled(..., ceil=True)`; `_scaled` rounds down by default)." and add to the OFFER/1 card's Build: "`requisition`'s `amount` is the taking store's known shortfall, by the `shortfall_sourced` reader `transfer` uses in `_derive_operand`."
4 NEWS/1 item 1: replace it with "`queries/person_q.py::lossy_copy` takes a `ceiling`, applied to a condition only. Its two callers pass `Fixtures.condition_scale`: `loop/witness.py::_told_value` and `loop/effects_information.py::_account_of`." In its May write, 

REPORT:
{"message": "All nine fixes are applied to /home/user/ttrpg/workplans/valoria_workplan_v17_part3.md. Nothing committed, no tests run, no agents spawned, code claims not verified.
- Fix 5: after the swap I also changed \"to unorganised sides\" to \"for unorganised sides\" so it reads.
- Fix 3: OFFER/1's \"May write\" still says \"one line of `_opening_set`\" and names no `requisition` amount site; widening it is your call.
- Fix 3: the replaced sentence no longer gives the file path `loop/effects_governance.py`; the card's \"May write\" does not give it either."}