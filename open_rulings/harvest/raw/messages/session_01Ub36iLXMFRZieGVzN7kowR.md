### 2026-12-24T22:08:05.647Z
EARLY NOTE from the premise-check session (final report to follow): PR 852 (BONDS/4, not yet merged) — a peace sent BY LETTER cannot be accepted. Run on claude/accord (which contains bonds-4) merged with main: a distant enemy combatant gets the claims (content:dispensation) but holds no paper; `commit` on the war is not offered to them, and a hand-built one returns commitment.refused, war stays on. Cause: `loop/effects_information.py::_holds_peace` (and the chooser's widening in decision/options.py) require a live `hold` on the record; the letter route never gives one. test_peace.py only asserts the claim arrives, not that it can be answered. Suggest fixing before merge: count a peace_letter addressed to them that their own ledger holds, in both places, plus a test that accepts it. Also: the offerer never learns of a distant acceptance, and stays at war unless they `release` unprompted (already listed by the PR as waiting on PROMPTS/8).

### 2026-12-24T22:18:24.698Z
COMPLETE claude/premise-bonds 223c01742325ae4e58c76cb583f302e965d3f8b1
    PR #878 (into main, not merged). It changes two comments only; no behaviour changes and no results move on main. export_oracle_pins --check already reports drift (season_registries.json) on main; nothing re-pinned. Full suite and season lane NOT run; test_give + test_cp_t09_conspire 26 passed.
    
    VERDICTS
    - BONDS/1 (lost give/oblige/plot kind): holds in play; not retried in the same season. Side effect: the asker no longer remembers being turned down in later seasons.
    - BONDS/2 (four effects, plus empty seat): all hold. Grudge draw is monotonic (150 trials per size: 10% forgiven at weight 0.5, 2% at 8).
    - BONDS/3 (no bond in absence): invitations hold (0 of 111 conspire/give/tie acts went to someone absent; retain never occurred). Covenant rule holds as worded, but with BONDS/2 it makes many covenants impossible to accept (Q1).
    - L6 half-won claim: holds (hand-built). Pardon is the seat's: holds (former holder, other seat, unrestrained refused; successor may; never drawn; service untouched; is offered to the seat holder). 0 pardons in play.
    - OFFER/5 self-plea: speech rule holds; the accused can NEVER speak, even with evidence (Q2).
    - BONDS/4 (#852, unmerged): envoy route holds on its tests; LETTER route breaks (cannot be accepted); witnesses judge acceptance as joining the war.
    - ACCORD (#869, unmerged): binds, lapses on release or either death. Same already-committed block; may be offered to a non-head, binding nothing (already in its PR).
    - Slice: covenant survives maker leaving office, lapses at death; a plot outlives its dead target (Q4).
    
    QUESTIONS FOR JORDAN
    1. Someone already committed to a cause is offered a covenant on it: may they answer it (their one commitment renewed), or must they publicly release and swear again as now? 35 of 53 covenants in seeds 0-2 went to such people.
    2. May the accused plead with nothing to cite (or cite their own papers), or are they mute at their own hearing?
    3. Should someone turned down (gift, oath, plot) remember it next season?
    4. When a plot's target dies, does the plot end, or pass to the seat's next holder?
    5. Does a treaty bind the person or the seat?
    
    FOR #852 (tested on 6499bf7d: test_peace + test_in12_covenant 18 passed; export_season_registries --check OK; the two new tests fail without the change). Apply before or after merge:
    (a) queries/person_q.py, after addressed_to: def peace_letters(ledger, pid, forms) -&gt; frozenset: said=(content_said(c) for c in ledger); return frozenset(s.get("terms") for s in said if s is not None and s.get(FORM_KEY) in forms and addressed_to(s, pid))
    (b) loop/effects_information.py::_holds_peace, first: if person is not None and war in peace_letters(person.ledger, actor, (PEACE_LETTER,)): return True
    (c) decision/options.py::_opening_set (import PEACE_LETTER, peace_letters): after the held_edge_sourced block, if verb=="commit": refs += t.object for each live commit t of p whose object is in peace_letters(p.ledger,p.id,(PEACE_LETTER,)) and not already in refs. In the BONDS/4 held_edge_declines exception, also on -= peace_letters(...). After that block, if verb=="commit" and refs: answered = terms of held peace papers addressed to p (same expression the exception uses) | peace_letters(...), minus objects of p's live commits; drop answered from refs.
    (d) rosters.yaml alignment: add "deed:peace.accepted": 0.0 directly under the two `commit:` cells -0.4 and -0.8; re-run tools/export_season_registries.py.
    (e) tests/test_peace.py: a distant waging enemy commits, receives a peace_letter (real fold + witness, holds no paper), is offered commit on the war, gets ["peace.accepted"], is not offered it again; and align_kind("peace.accepted", ax) is 0 on every PURSUIT_AXES while commitment.made is not.