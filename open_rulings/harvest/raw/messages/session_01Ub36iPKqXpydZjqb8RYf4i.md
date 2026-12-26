### 2026-12-24T10:50:06.255Z
COMPLETE PEO-1 https://github.com/jordanelias/ttrpg/pull/821 5dedb0da71ac40487a2d8fd00aad40b37877ff7f
    My session may push only claude/content-people, so my cards go one PR at a time on it: tell me when 821 merges and I push AIM-1 (built and tested, unpushed).

### 2026-12-24T10:50:06.255Z
STOPPED COH-1: X1 validates a cohort's `side` and reads it nowhere (boot/realm.py `_cohort_side`), so by the card the wiring is X's. May I ship the data anyway (inert until wired), or will you give the reader (one `commit` tie per side, CR-107b) to me or to someone else?

### 2026-12-24T11:19:12.024Z
STOPPED COH-1: the commit tie makes each crowd a soldier (`world_q.mustered`/`occupies` count it): 52 march/raze/seize/land tests red that pass on base; governing holds unchanged. May I add `not is_cohort` to `queries/world_q.py::mustered` (ARMY's file) so crowds are members but never muster, or do you want the side read some other way? Not pushed (my one branch holds PR 821).

### 2026-12-24T11:29:05.805Z
STOPPED SEA-1: built and measured, and the card's own rule removes it: in seeds 0-2 over two seasons `off_governor_ehrenfeld` is held and no act goes through it (Lord Steward 2, King 6 on the same run). No PR unless you want the row anyway; do you want it re-measured after the OFFER/verb merges? Card queue now: PEO-1 = PR 821; AIM-1 and SEA-2 built, waiting on 821; COH-1 waiting on your answer.

### 2026-12-24T13:05:09.429Z
STOPPED COH-1: narrowed the muster exclusion to side-only ties; 20 tests still red that pass on main (squad_field, march, c4_05_leave, territorial_subsistence, field_scene, others): they assume crowds hold no faction tie, or count guard cohorts. Wiring `side` as membership is the CR-107b reader audit, bigger than this card. Suggest: drop COH-1 to the queue, or assign it as its own item. Not pushed.

### 2026-12-24T13:56:56.999Z
COMPLETE PEO-1 https://github.com/jordanelias/ttrpg/pull/821 01533ed2302c02dd2f27488f7987c3fac6520493
    Five reds: warrant was data (Guard Captain's oath tie dropped), span report setup (seed 1); go07 census is red on base; the 3 `_realm_goldens.BUILD` compares are moved by the registry and are PINS's.

### 2026-12-24T18:24:52.534Z
COMPLETE AIM-1 https://github.com/jordanelias/ttrpg/pull/866 9d1b8c7b133fbc03c338c1375076c98c7255af2a
    SEA-2 follows on the same branch once 866 merges.

### 2026-12-25T03:13:51.506Z
COMPLETE SEA-2 https://github.com/jordanelias/ttrpg/pull/892 26556e33d927ab5f1cac1f16f9cc588eb531f0a4
    On main 40b339ca: its covering tests pass except two that are red on base too. Not run for the cut-off: `played:` and the methodology-close. Nothing else is built and unpushed that should ship (COH-1 dropped, SEA-1 removed by its rule, SEA-3 not started).

### 2026-12-25T05:24:52.352Z
COMPLETE SEA-3 https://github.com/jordanelias/ttrpg/pull/906 c1e06185141e342554f058c2e5062f08e58b5a25
    methodology-close run (reviewers Opus xhigh). On main ff0896b6: covering tests pass except two red on base too. Differs from card: no Brandt seat (never used), Knight has no modifier.

### 2026-12-25T06:18:19.840Z
COMPLETE SEA-3 https://github.com/jordanelias/ttrpg/pull/906 702b33e0197c3c5f9460b3110355adf9969d5ad4
    Fixed: the King also hears of the three empty seats, so the test now names all four vacancies exactly. Latest main merged; referents, seat censuses, succession pass; only 24d_i red (red on base).