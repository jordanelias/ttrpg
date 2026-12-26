### 2026-12-24T08:53:08.356Z
COMPLETE claude/courts 805 a34b5b366a94c0823353e1bf1c3db2c81a91bbfd (COURTS/1; merge after REA-1. COURTS/2 waits on REFUSE/1, COURTS/1, OFFER/1. https://github.com/jordanelias/ttrpg/pull/805)

### 2026-12-24T10:50:29.109Z
COMPLETE claude/courts 805 e6fbf0db31a2c18c74d67ea670af5b11f80fff0e (COURTS/1; main df6dcab0 merged, results.json re-derived, card tests + test_rea1_church_reach 64 passed. https://github.com/jordanelias/ttrpg/pull/805). COURTS/2 waits on REFUSE/1, COURTS/1, OFFER/1: send it, or another card, when ready.

### 2026-12-24T13:05:09.429Z
COMPLETE claude/courts 839 ecec8b5c1fcaed1c797add0dd74d9bd3487a9549 (CRT-1, stand-alone part: offence read off the charge; sentence waits on COURTS/4, most row conditions unbuilt; no hole ids used. https://github.com/jordanelias/ttrpg/pull/839). OFFER: open_case still offered where the fold refuses; person_q::charge_offence / listed_wrong are World-free for it.

### 2026-12-24T15:48:27.769Z
COMPLETE claude/courts 839 cfa014dd0e7253db0ec02c2c89aa3fe679a9802f (CRT-1 part; main 20036d59 merged. The L6 pardon test passes unchanged: case `offence` is now an optional record key. https://github.com/jordanelias/ttrpg/pull/839)

### 2026-12-24T17:55:05.179Z
COMPLETE claude/courts 839 6453aa02d3555693e131736e36d4d7bb68ea4a8f (CRT-1 part; main 7a84f3c7 merged, record_kinds.optional conflict kept both, 175 case/venue/decree tests passed. https://github.com/jordanelias/ttrpg/pull/839)

### 2026-12-25T05:26:32.817Z
COMPLETE claude/courts 908 356e5d5432fe15b7260bb64c3a799c75836dbf89 (COURTS/2 part: arrest, interrogate, warrant. https://github.com/jordanelias/ttrpg/pull/908). UNBUILT: seize/speak/carry need new WorldReader stems (REFUSE's file); COURTS/3 waits on #908 merging (I stay on claude/courts, so I cannot stack a second PR); CRT-2 waits on PROMPTS/3 (VD 8 matter/council/party rows, not on main) and COURTS/4 (VD 23).