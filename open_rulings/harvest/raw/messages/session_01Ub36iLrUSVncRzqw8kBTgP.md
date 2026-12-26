### 2026-12-25T00:17:35.421Z
COMPLETE claude/premise-hardship 43404c15fe007bb77c1fb2a19a504755a78f6583
    
    PR #879 is open into main, not merged.
    
    VERDICTS
    - HARDSHIP/1 (798): starts work in play. Ends work in hand-built worlds; none seen in 4 seasons at seeds 0-2. An emptied or razed starving town stayed hungry for ever: fixed.
    - DTH-1 (780): does what it says when called, but nothing calls it yet (waits on OCC-1).
    - GOODS/1 (824): holds. Works are rarely done in play (1 per 4 seasons).
    - GOODS/2 (810): holds for requisition and tend. transfer and craft still round a half success on one unit to nothing.
    - L4 (793): a hungry cohort that knows a settlement is offered the move (one miss at seed 2, cause not traced). After a razing, neither the cohort nor named residents know any settlement, so none is offered; a cohort told of one is.
    - S3d (823): broken for razed and taken towns, where the occupation vanished from the record instead of ending (the taken case was on main): fixed.
    - S4 (855): holds, except that between seasons it calls peace one season before an ending could be counted.
    - S5/S8 (865, 867, still open when checked): their ending and strife tests pass with my fix applied (160 passed). I wrote no separate probe for S5.
    - SLICE: breaks at food.
    
    YOUR LEAD: confirmed in part. Seed 0: 25 of 33 peopled settlements starving after season 4, not all. I ran no cards-off comparison. Grain made is under need from season 0 (985 of 1100). Salt capacity is 392-420 against need of 550-575. Short at season 4: salt only 10, grain only 4, both 11. Surplus sits in other towns' larders, which nobody can draw from. The realm dearth was not seen to end; while it stands no peace can return and no ending can be counted. So the hunger events fire correctly, but the economy under them is not sound.
    
    WHAT THE FIX CHANGES: eras, peace and ending counts now include seized and razed occupations as resolved troubles; emptied or razed towns get a hunger.ended (assumption: nobody left ends it, though the card said only "fed"). No stored hash or pin moved by my change: 2-season realm hashes at seeds 0-2 and the pin tests' values are identical to main's. season_loop lane: 16 failed, 4336 passed; all 16 also fail on main a39b9021.
    
    NOT FIXED (listed in the PR): the food shortfall; razed people are placeless and never eat or starve (H-228); an occupation or war still drops off the record if its only commander or committers die.
    
    LIMITS: I wrote the predictions myself, with no separate blind predictor or critic.
    
    QUESTIONS FOR JORDAN
    1. The realm cannot feed itself. Raise grain and salt output (or lower need), let food move between towns, or stop a dearth holding off peace and endings?
    2. Should a town with grain but no salt count as starving?
    3. Which places does a person know of after their town is razed, so they can set out?
    4. Does a quiet season count when it begins or when it ends?