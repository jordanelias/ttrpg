### 2026-12-25T04:45:59.201Z
PR 898 (NOTICE/4, head dfb9d355): FIX. One blocker; I have not touched the branch, so its owner or you should apply it.
    
    Blocker: the new fixture `intercept_chance` was not exported. `python tools/export_sim_params.py --check` is clean on main f025f3f1 and fails on dfb9d355 ("DRIFT: committed sim_params.json != fresh extract"), and so does `tests/valoria/test_export_sim_params.py::test_sim_params_current`. Fix: `python tools/export_sim_params.py --build` and commit `engine/engine_params/sim_params.json`. I ran that in a scratch copy and the check then passed; `export_game_constants.py --check` was also OK.
    
    With that done I would pass it. By running it: test_instruments, test_peace and test_export_sim_params gave 23 passed and that 1 failure. On the seed-0 realm with the chance set to 1, 28 of 99 addressees' letters were taken, all by one enemy land-holder; the 15 addressees with no road between them and the writer all received theirs. An Opus xhigh critic, by reading, found nobody blamed for an order they never read, and the taker offered none of the addressee's acts.
    
    Worth adding in the same commit (not blockers):
    - test_peace.py's two delivery tests now rest on a 25% draw at seed 0; set `intercept_chance` to 0.0 in them.
    - A chance outside 0 to 1 is not refused, as its sibling chances are.
    - Stale notes: `world_q.route` ("nothing in the loop calls it"), and the notes in `rosters.yaml: read_to_addressee` and `instruments.yaml` that say the text always arrives.
    
    For the owner of `loop/matter.py::dock_petitions` (outside this group): a petition taken on the road is still docketed before the judge it was addressed to, because that function reads the paper and not the judge's memory. The PR body already says so.
    
    Not run by me: the fa and fi lanes on 898. The merged-group close is under way; one defect is confirmed so far (a wish passed on twice is stored as `ought:ought:...`).

### 2026-12-25T08:56:56.387Z
Close-news: I missed your 06:35 and 06:54 deadlines. My code-review step ran from 05:31 to 08:54 UTC and I could not see your messages until it ended. The fixes are on claude/close-news at 69ba0150, merged with main 25ad388a (one conflict, in notice.py, resolved by keeping both sides). No PR is open yet: the terminal critique and the fi, in, sc and fa suites are running on that commit now. I will open the PR for the record, marked not merged, when they finish, and send you its number and the results. Nothing is needed from you.

### 2026-12-25T09:10:24.655Z
Close-news: PR 922 is open for the record, NOT merged and in no combined run, head ef13c116, on main 25ad388a. It says so and why at the top. All review steps are done; the fi, in, sc and fa suites are running on that head and I will send their result and the hash before I end.
    
    The close found real faults, so it is not a "no fix needed". Main ones: a wish passed on twice became "ought:ought"; a culprit named at a need was heard as what ought to be; "it exists" could still be said ahead of real news; a war argued and won left an empty claim; a man fought or tended could fail to notice it; a vacancy was laid to an old death and not to the dismissal that made it.
    
    It edits two functions outside my group, because fixing mine without them made things worse: `decision/options.py::_told_first` (OFFER) and the line there that sets the mood of an utterance.
    
    Your three findings:
    (A) A town not told that an army has entered it: not fixed here. I did not trace it; what you describe (the arrival is witnessed where the commander ends the lap) is the witness fan, not anything this group changed.
    (B) 188 remembered claims never said: not in what this group picks to say. On the seed-0 realm, 111 of the 188 would be said if their holder spoke of the realm, but 36 of the 46 holders have no question that carries it. The gap is in what people are prompted to talk about (PROMPTS/OFFER). The other 77 lose to other news about the same subject.
    (C) Every lie is "X does not exist": that is card NEWS/6, not built.

### 2026-12-25T10:03:59.976Z
Close-news is finished. PR 922, head ef13c116, on main 25ad388a: ready to go into a combined run; NOT merged.
    
    Lanes on that head (fi, in, sc, fa): 2846 passed, 1 xfailed, 10 failed. The same ten fail on unchanged main 25ad388a; all compare against stored hashes, counts or seeded readings. Not run: the full suite, and the ch, mb, pc, se and wr suites on this commit.
    
    Results move: the seed-0 two-season hash goes from 9a975c0d to 82bf1b6a, so PINS has to re-record after a merge. I edited no pin.
    
    The last commit fixes the terminal critique's findings, and no reviewer has read it (one-round rule); the lane run covers it. The PR body lists what is left open and three assumptions for Jordan.
    
    For other groups:
    - `loop/matter.py::dock_petitions`: a petition taken on the road is still docketed before the judge it was sent to, because it reads the paper and not the judge's memory (from #898).
    - PROMPTS/OFFER: nobody is prompted to talk about the realm, so most remembered claims are never said.
    - NEWS/6 is still unbuilt, so every lie is "X does not exist".
    
    I am ending my turn; nothing is needed from you.