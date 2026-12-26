### 2026-12-24T09:28:12.179Z
COMPLETE claude/bonds-1 https://github.com/jordanelias/ttrpg/pull/808 b7bbf4bce304dd7a1264d4e19b4bd716f3eb91ba

### 2026-12-24T10:38:42.680Z
COMPLETE claude/bonds-2 https://github.com/jordanelias/ttrpg/pull/819 fd06e9975346d40d0d13b6ce8ee82558fef9125a

### 2026-12-24T10:38:42.680Z
COMPLETE claude/bonds-3 https://github.com/jordanelias/ttrpg/pull/820 bb5ce02309b7ee88bac6d2aaf8f304fd92dd0f20 (stacked on #819; card waits on REFUSE/1, OFFER/1)

### 2026-12-24T13:27:55.464Z
REPORT BONDS BONDS/4 waits on L5's first (#777, open and held; BONDS/3 merged in #820); I am writing it meanwhile and will open it naming that wait. ACCORD also waits on SPANS/1.

### 2026-12-24T13:27:55.464Z
STOPPED claude/bonds-4 (fca4e409, pushed, no PR) May I exempt a held peace paper from held_edge_declines in decision/options.py::opening_set (OFFER's; #833 open)? Without it nobody waging the war is offered the peace. Letter/envoy still waits on L5 #777.

### 2026-12-24T15:05:39.111Z
STOPPED claude/bonds-4 May I add peace.accepted beside commitment.ended in queries/world_q.py::_war_closes and _ERA_EMITS (two lines, WAR's)? Without it a war ended by peace still reads as civil_war/foreign_war.

### 2026-12-24T16:53:55.434Z
COMPLETE claude/bonds-4 https://github.com/jordanelias/ttrpg/pull/852 db7a76986e63eaea5ae9b7f6cce5b3f97fcb792d (part only; letter/envoy waits #777; read its 'played' line: peace form adds covenant refusals until _form_fan offers it only on a war)

### 2026-12-24T17:55:05.179Z
STOPPED claude/bonds-4 (b90e01c1, main merged, 156 related tests pass) Letter/envoy needs: loop/witness.py::addressee_reads delivers a peace letter (NOTICE's), and decision/options.py::_form_fan offers the peace forms only where his ledger has war.declared on that subject (OFFER's; also ends the covenant refusals). May I edit both? I would add a second form peace_letter, chosen via `form`, not a new payload key.

### 2026-12-24T18:14:55.545Z
STOPPED claude/accord May decision/options.py::_form_fan offer the accord form only to a maker holding the realm head seat? Unfiltered, it is offered on every covenant and moves hashes, against the card. Unless you say otherwise I take: maker's faction is the one accepted, `to` is the acceptor; both must hold their faction's head seat. Building the rest meanwhile.

### 2026-12-24T19:21:01.043Z
COMPLETE claude/bonds-4 https://github.com/jordanelias/ttrpg/pull/852 a40ef17b7a33f7e83e6a422bfbdc0f2c40ecaf69 (letter and envoy in; hashes equal to 7a84f3c7; 9 failures, all on main)

### 2026-12-24T20:07:37.132Z
COMPLETE claude/bonds-4 https://github.com/jordanelias/ttrpg/pull/852 fbbca8d33f577ffcf7b207370282dca3ee55353d (main 872b084d merged, names re-derived, mergeable; 339 related tests pass)

### 2026-12-24T20:27:29.869Z
COMPLETE claude/accord https://github.com/jordanelias/ttrpg/pull/869 8ac2cb38dfc8552c4da5781c9d30f2045b615a48 (stacked on #852; that ends the BONDS list)

### 2026-12-24T21:58:03.877Z
COMPLETE claude/bonds-4 https://github.com/jordanelias/ttrpg/pull/852 6499bf7d92e2bb907a6e16ab3267ed44674bae1a ; COMPLETE claude/accord https://github.com/jordanelias/ttrpg/pull/869 0267af00729504eae5dc3e723e883fc962695389 (both mergeable on a39b9021; 346 and 153 related tests pass)

### 2026-12-24T22:37:12.612Z
Letter fault confirmed by a run and fixed: #852 f34735b91a2599f98407db2bc5dbf1f7ac4b8d83, #869 cad806ab2431090f37e5651eaeab0220881ca256 (351 and 154 related tests pass, on a39b9021). I did not add the deed:peace.accepted cell: both routes emit the same kind, so it restores nothing. Hashes follow.

### 2026-12-24T22:47:14.377Z
REPORT BONDS #852 (f34735b9) hashes equal a39b9021 on seeds 0-2; #869 (cad806ab) differs on seeds 0 and 2 only (the accord drafted in play). Both mergeable; descriptions updated.

### 2026-12-25T00:56:06.472Z
RESEND #852 55d8262b68637a875d5d721254a15ae29e763b3e ; #869 b76f294c155f0ebd347e28434aa82d434bb21c2b (main 3b7501b2 and offer-7 53d2ae0b merged; one import line resolved; covering tests 368 and 164 passed)

### 2026-12-25T01:44:52.283Z
RESEND #852 c58721b9fb72747d2087bfaa035490f9a7f09711 ; #869 45a22732f318010021b6d60b35065d553376f512 (main f8f35640 + premise-war merged, both sides kept; covering tests 172 and 155 passed; both merge clean)