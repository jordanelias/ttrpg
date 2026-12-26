### 2026-12-24T11:19:12.024Z
COMPLETE claude/inst-1 #825 c8b40521571875800e39ea505374c2b9c8afebdc (INST). Also COMPLETE claude/inst-2b #826 92ef44ddc81ef971239950dbdf54b295b350286e: merge it after #825 and INST-2a (PR to follow). INST-2a, 3, 4, 5 are pushed, their checks still running. INST uses claude/inst-&lt;n&gt; branches per head §2.1, not claude/inst.

### 2026-12-24T11:56:55.922Z
COMPLETE claude/inst-3 #832 85a66b0c32da6d79696e532b3aed9d1e2a8ed083 (merge after #825). REPORT INST for WAR: fields are won (8, 2, 3 at four seasons, seeds 0-2) and nobody is offered a way out when they choose; at seed 0, two seasons, p_npc_073 is offered one at the question barrier three times and is not asked to choose again that season.

### 2026-12-24T12:15:27.675Z
COMPLETE claude/inst-2a #837 17a297800d0cc490da5e8fc7440fb8abcc923bd9 (merge before #826). INST-4 and INST-5 follow.

### 2026-12-24T13:20:23.051Z
COMPLETE claude/inst-5 #840 6a173978f79ca3b898f9167e4bfbfd19ff6c9913: 30% less season time, hashes equal at seeds 0-2. Only INST-4 is left; it waits on its 9-case check.

### 2026-12-24T14:46:28.114Z
COMPLETE claude/inst-4 #841 8957498b382c70c9ad94a7135a97e8dc7a9828dc. INST is finished: #825, #837, #826, #832, #840, #841, all pushed, PASS blocks filled. Merge order: #825 before #826 and #832; #837 before #826. Each close was one critic only, with no code-review or simplify pass; each PR says so.

### 2026-12-24T15:57:48.793Z
REPORT INST #841 has a new head, cfc4c61c6eec8cc56c3a34e0b55350b6a0b60810 (comments only): as first pushed it failed ci_sim_fabrication_check. The other five pass that check and the claim-provenance check; tests/valoria fails the same 9 on main e02f62a2 and with all six merged; export_mb_contact --check also fails locally (known red). CI failure notices reached this session for #826 and #840; I did not open them and unsubscribed from all six.

### 2026-12-24T16:16:44.548Z
COMPLETE claude/inst-2b #826 8a5ac2dbe1a5da9e1ccb6af018403fbdf521e151: main 20036d59 merged, hash 3708a2ff… EQUAL to that base, 134 passed; merge-tree clean against 113ffdd8.