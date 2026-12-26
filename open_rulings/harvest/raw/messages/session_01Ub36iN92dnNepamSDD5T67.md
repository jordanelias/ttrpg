### 2026-12-25T07:10:41.968Z
PR #919, open and not merged: https://github.com/jordanelias/ttrpg/pull/919
    Head sha: 782607d456524bfc5e38f6e04462bdfb35836f30 (branch claude/content-units, base ff0896b6; merges into today's main without conflict, merged tree not tested).
    
    THE UNITS
    - Armoured foot (new): garrison men in bought plate. Beat spears, line foot and archers; hammers and horse beat them. The plate tires and slows them.
    - Hammermen (new): beat plate and mail; spears and pikes cut them down.
    - Pikes with swords (new): men struck at the side fight with swords, not daggers. Slower, and tire faster.
    - Archers with spears (new): when ordered, take up spears against foot that reach them (40 of 40 fields won, against 9 with no order). Slower, and tire faster.
    - Archers with swords (new; Jordan's own example of 12 November): the same, lighter to carry and worse in the fight.
    - Light infantry (existing): can now be sent round an enemy's side.
    The weapon-carry ruling is built as one rule over any kind of troop and any two weapons, and it is on. The world does not move after one played season (seeds 0 and 1).
    
    NOT BUILDABLE YET
    - Ships; rams, ladders and towers; stone-throwers against walls; troops of one people or place; each faction's own army; ground-wise foot; great beasts; fire; field works; supply trains. The note names the one mechanism each lacks.
    - From the ruling itself: swords "when the line closes" (the battle has no distance inside a contact), so only a struck side gives a pikeman's sword its use. There it did a little and never changed who won. Also a player choosing a second weapon for one unit, and slower marching on campaign (no march clock).
    
    FOR JORDAN TO RULE
    - No army the game raises for itself holds or can answer the new kinds.
    - The sword makes pikemen tire 13% faster (45% with it in hand). That is the duels' price; the sources suggest one or two parts in a hundred.
    
    CHANGED ALONG THE WAY
    - Plain pikes struck at the side now fight with a dagger until they turn.
    - `strength` was lowered on ten older rows; nothing read it before.
    
    TESTS
    - Mass-battle lane: 408 passed on ee76866f. On the later 9b742de7, 407 passed and one of my own new tests failed: its control changed two things at once. I corrected it, and the three test files the last commits touch pass. The whole lane was not re-run after that.
    - Season battle tests: 133 of 136 passed, none failed, the last 3 still running as I write.
    - Known red, same on the base: 5 in test_mass_battle_partition.py. Full suites not run, CI not read.
    - mass_battle is 3 more tests over its lane cap (it was already 3 over). That is owed to PINS; I did not edit the cap.
    
    TO KNOW
    - A research helper opened a medical-literature connector to read one study, against the web-only instruction. The figure was then confirmed on public pages.
    - Nobody can raise either kind of archer with a second weapon at the start: no archery range stands.
    - For the movement session: results that rest on pace (pikes with swords against armoured foot, light foot at a pike block's side) swing with tiny changes of step, so its fix will move them. I touch one speed line in hierarchy/units.py, plus the route budget. No ids allocated.

### 2026-12-25T07:10:41.968Z
PR #919: the season battle tests finished, 136 of 136 passed. Nothing else changed; the head is still 782607d456524bfc5e38f6e04462bdfb35836f30.

### 2026-12-25T07:16:04.677Z
PR #919: the top now says NOT MERGED and why, what was run and what was not. The head is unchanged: 782607d456524bfc5e38f6e04462bdfb35836f30.
    
    SPEED: my results were measured with one-weapon foot marching 0.49 cells a tick. I measured it on this tree: pike 0.490, pikes with swords 0.477, armoured foot 0.452, archers 0.490, archers with spears 0.469, archers with swords 0.477. The costs are percentages, so they carry over to 0.7. The field results do not: they need re-reading after the movement branch merges, above all light foot sent round a pike block and armoured foot against pikes. The design note says pace-based figures will move, but the 0.49 itself is only on the PR.
    
    CONFLICT in Unit._node_advance: keep my factor on the whole step, after the stance is added:
    max(0.0, vel + stance_mod) * carry_factors_of(self.troop_type, self.in_hand)[1]
    Applied before the stance, a pressing unit escapes most of the cost.
    
    The app had subscribed this session to the PR by itself; I unsubscribed.