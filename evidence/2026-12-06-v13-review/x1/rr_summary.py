import json, sys
from collections import Counter
D = '/tmp/claude-0/s/820534643000/scratchpad/x1'
for s in sys.argv[1:]:
    d = json.load(open(f'{D}/rr_{s}.json'))
    S = d['summary']; print(f'== seed {s}: n={S["base"]["n"]} secs={d["secs"]}')
    print(f'{"arm":16} top_d first_d fverb_d draw  tie  tied2 b_draw->scored b_tie_first_chg  nonzero-term delibs  | deciders')
    for n, x in S.items():
        print(f'{n:16} {x["top_diff"]:5} {x["first_diff"]:7} {x["first_verb_diff"]:7} {x["draw_decided"]:4} {x["draw_tie"]:4} {x["tied_top"]:5} {x["base_draw_now_scored"]:14} {x["base_drawtie_first_changed"]:15}  {x["delibs_with_term_nonzero"]} | {x["deciders"]}')
