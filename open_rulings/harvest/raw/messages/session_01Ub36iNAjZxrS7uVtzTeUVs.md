### 2026-12-24T22:37:12.612Z
COMPLETE claude/premise-world d9acf873c086574ac625bcbf94d293ca1b90ef7f — PR #881 (not merged).
    
    VERDICTS (runs on a scratch merge of main + #872, #862 grievance deck, #851, #849, #843, #848, #859; main unchanged since):
    - DRW-1/2 card draw: holds.
    - DEC-2 weather: rot and storm hold; drought also cuts the sea catch (harbour grain), not only fields.
    - Old grievance: inert. Holder gets claim, aim and stance, then acts the same with or without it (4 seasons, seeds 0 and 3).
    - MAP-1 ruins: holds (they still hold the standard settlement arms).
    - SIT-1: holds; a second ground shares the same hands (Himmelenger ore/timber halve, Brynjard salt -25%).
    - PEO-1 ties: friendly ties change behaviour; no act named a rival either way.
    - ROY-1 aims: the words of an aim have no effect (all 45 rewritten, identical acts). Claims/vacant seats not checked: no rows in the merged data.
    - AIM-1 Praefectures: holds in a hand-seated world; nobody is seated in the built realm.
    - PLC-1..4: built as written; 52 of 53 new buildings are empty.
    - DRW-3: NOT CHECKED, no PR existed.
    Slice: holds up to "people there hear of it". Response weak (some extra riot/migrate at 2 struck towns), no act cites the card, no storm-damaged harbour repaired in 3 seasons (seed 0).
    
    FIXED: yield.taken on droughted ground now names the card.spell Event in causes[] (world_q.drought_on). No stored hash or pin moves on main; after #872, runs that draw a drought log different causes[]. season_loop lane +1. 279 targeted tests passed; whole lane not run.
    
    NOT FIXED: harbour repair never happens; an earlier question starves the grievance aim; aim/belief text read by no decision; arms in ruins; every settlement starves by season 4 with or without cards (seed 0, not investigated).
    
    QUESTIONS FOR JORDAN: (1) Should a drought cut the sea catch? (2) Should an authored aim say whom or what it is about? (3) Should an old grievance outrank standing aims for attention? (4) Should added ground need added hands, or keep the old mine/harbour output whole?