### 2026-12-24T08:26:37.423Z
REPORT GOODS GOODS/3 closes with no PR: test_vm_mil_b_train.py::test_a_better_teacher_raises_more_often already passes on main (upper bands over 200 lessons: rank 5 50%, rank 1 28%, none 22%), so per the card no code changes. GOODS/1 is in its close; GOODS/2 is pushed on claude/goods-2.

### 2026-12-24T08:26:37.423Z
STOPPED claude/goods-1: may GOODS/1 also edit engine/season/data/verbs.py? Dropping work's clause removes `condition` from QUANTITY_STEMS (derived from scalar_threshold clauses), so lies and Partial reports of a site's condition break; fix is a few lines in _quantity_stems naming `condition` (and `floor` is now read by no row, REFUSE's file, listed for them). No PR until you answer; everything else is pushed.

### 2026-12-24T08:53:08.356Z
STOPPED claude/goods-1: may GOODS/1 also edit queries/world_q.py::works_sites (keep only sites at the person's place, as fabric_known does)? Without it an absent master is offered `work`, is refused, learns he is not present there and stays locked out after he travels (about 20 seasons). Plus one test for it. Pushed.

### 2026-12-24T09:57:12.930Z
COMPLETE claude/goods-2 https://github.com/jordanelias/ttrpg/pull/810 a654b37086f0f2346d659016cd5e660790a80d1f (go07 seed 1 census moves; 25 other suite reds also fail on main at ec4aa08f)

### 2026-12-24T11:10:09.806Z
COMPLETE claude/goods-1 https://github.com/jordanelias/ttrpg/pull/824 67693cde7e5830ceab413c0f17c44600a3ee30a2 (hash moves; 2 stored build-world fingerprints move; GOODS/2 is #810; GOODS/3 closed, no PR; GOODS/4 waits on GOODS/1 merging and a smithy standing in play)

### 2026-12-24T13:56:56.999Z
COMPLETE claude/goods-1 https://github.com/jordanelias/ttrpg/pull/824 92ea259a18bff2fca32946946a44a4a5834354b0 (main 51b2399f merged, only results.json conflicted, re-derived; touched tests 259 pass, 2 g2_token scan tests red as on main; export_names --check also red on main)

### 2026-12-25T04:30:04.415Z
STOPPED claude/goods-4: need met (7 smithies at 610+ in seeds 0-2, season 4). May GOODS/4 also edit rosters.yaml (a new `Workshop` referent class + occasion_only_classes; a choice_sourced line so craft carries its product, not grain), data/verbs.py (that class + CHOICE_RANGES for the product) and a stamp in world_q.questions_for? The card's write set cannot offer it otherwise. Size L; if you want it for 06:00 UTC, answer by 04:50, else I leave it unbuilt.

### 2026-12-25T04:55:14.931Z
STOPPED claude/goods-4 (narrow): may GOODS/4 also edit data/verbs.py::opportunity_key so craft's key includes its product? Without it a refused `coin` blocks `arms` at that smithy for the season. If no answer by 05:30 UTC I report it as a known limit and do not edit.

### 2026-12-25T05:34:27.013Z
COMPLETE claude/goods-4 https://github.com/jordanelias/ttrpg/pull/909 79a87f5b7049aa5c87ddd463e9c3401a5493cedd (methodology-close run, Opus xhigh reviewers; BUT craft forms 0 in play at seeds 0-2, 2 seasons, and a smithy is also offered coin: your call whether to merge. Hash EQUAL; 562 pass, 2 reds as on main)

### 2026-12-25T05:48:46.041Z
COMPLETE claude/goods-4 https://github.com/jordanelias/ttrpg/pull/909 14e5c34a011823d00a3af93148d978a2050f9fac (opportunity_key now carries craft's product; 637 pass, 2 reds as on main, hash EQUAL; still forms 0 in play and offers coin at a smithy)

### 2026-12-25T05:55:56.369Z
REPORT GOODS #909 stays unmerged, head unchanged 14e5c34a: over 4 seasons at seeds 0-2 no individual ever stands at a workshop and no workshop at floor holds ore and timber, so craft is offered to nobody; the fix is content (homes/stocks) outside GOODS/4's files. Reason is at the top of the PR. Session done.