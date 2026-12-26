### 2026-12-24T09:57:12.930Z
READ-2 base 806545a9, INTERIM: rows 1, 2 and row 3 seed 0 done; row 3 seeds 1-2 still running (seed 0 took ~75 min, so ~2.5 h more). Python 3.11.18, PYTHONHASHSEED=0. No previous sha.
    
    ROW 1 `python -m engine.season.harness.aperture 2 --seeds 0 1 2` (seeds 0/1/2). CONTROL content_hash EQUAL at every seed (acts 475/499/484).
    - R-04.a via: dispatch 6/6/6, establish 8/7/9, issue 3/3/0, confer 0/2/1, requisition 0/1/0, open_case 0/0/0, determine 0, convene 0, revoke 0. Does not hold.
    - R-04.c5 challenge formed/offered/attempted/executed: 17/17/0/0, 12/12/12/5, 10/10/2/2. (i) does not hold (seed 0 = 0).
    - R-05.b built out 26/26/25 of 75. Does not hold (expected control value: matches).
    - R-05.c NULL SCENES null=56/33/71 of total 836/767/857. Does not hold.
    
    ROW 2 `python -m engine.season.harness.decision_spread --decisions --seed s`
    - R-08.a "ties at the top": NOT PRINTED on this sha. It prints "the draw's tops split: tie 0, outvoted 80/89/79" and "every candidate scores 0: 0 of 276 readings" at each seed. Unread.
    
    ROW 3 `python -m engine.season.harness.corpus_run 0 --seasons 2` (seed 0 only so far; CONTROL planted edge R3 False -&gt; True)
    - R-01.a: NPC check R3 46 of 46; ARC 90 of 97; not True: ARC-26, ARC-27, ARC-43, SCN-03, SCN-10, SCN-13, SCN-14. Does not hold as written. 2-of-3 reading waits on seeds 1-2.
    - HALTS: 9 cases (8 NPC, 1 ARC).
    - R-05.a: "WHERE THE 75 GO: 1 have no predicate/effect · 31 foldable but never even attempted · 4 attempted and always refused · 39 executed". Does not hold.
    - R-06.a: "RANKING DISCRIMINATION 4..12 of 12..12 ... carry a nonzero pursuit score; the rest TIE ... BY THE DRAW"; "RANKING EXCLUDES ['examine']". Does not hold.

### 2026-12-24T11:29:05.805Z
READ-2 base 806545a9 rows 1-3 FINAL (rows 1, 2 as in my interim; no change). Row 3 = `python -m engine.season.harness.corpus_run s --seasons 2`, seeds 0/1/2; planted CONTROL R3 False -&gt; True at all three; all EXIT 0.
    - R-01.a ARC check R3: 90 | 89 | 95 of 97. NPC 46/46 at all three. Seed 0 (as written): does not hold; not True: ARC-26, ARC-27, ARC-43, SCN-03, SCN-10, SCN-13, SCN-14. 2-of-3 reading (J7): 94 of 97 ARC pass; failing in &gt;=2 seeds: ARC-43, SCN-03, SCN-13.
      seed 1 not True: ARC-23, ARC-43, EMG-11, ARC-49, SCN-02, SCN-03, SCN-04, SCN-13. seed 2: ARC-META-COLLISION, EMG-X6.
    - HALTS (cases): 9 | 8 | 9 (NPC 8 at each; ARC 1 | 0 | 1).
    - R-05.a: foldable never attempted 31 | 29 | 31; always refused 4 | 3 | 3; no predicate/effect 1 | 1 | 1; executed 39 | 42 | 40. Does not hold.
    - R-06.a: "4..12 of 12..12 carry a nonzero pursuit score; the rest TIE ... BY THE DRAW", "RANKING EXCLUDES ['examine']" at all three. Does not hold.
    Note for later shas: row 3 is ~75 min a seed, one background job per seed (2 h job limit), so ~3 h 45 for row 3 alone.