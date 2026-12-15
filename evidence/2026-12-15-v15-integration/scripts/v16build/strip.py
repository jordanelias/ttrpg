"""Strip 'v15 said X' notes from the draft (CLAUDE brief (i)); each becomes a CHANGES removed-text line."""
import re
REMOVED = []   # (v16 location, what v15 said, why)
S = [
 (" (the tip reads 1 to 2 at 8 seasons, so v15's '0 today' is re-read at 4;", " (the tip reads 1 to 2 at 8 seasons;",
  "S-R01 falsifier (2)", "control '0 today' for strand conclusions", "reads 1 to 2 at 8 seasons (H010)"),
 (" (it already reads above 0 today, so v15's 'hostility removed, 0 wars' control was false;", " (it already reads above 0 today;",
  "S-R04 c4 falsifier", "control 'the hostility rows removed, 0 wars, as today'", "war.declared already above 0 (H135)"),
 (" (v15's B98.32, `management_orders`, left this row: it is Jordan's blocked content, and v15 reversed its v14 meaning; §7 C10)", " (B98.32 `management_orders` is Jordan's content: §7 C10)",
  "R04.c1 row B98.32, B22.13", "B98.32 `management_orders` drafted and on", "Jordan's blocked content; v15 reversed v14's meaning (H074; ruling 5)"),
 ("(v15's first clause, 'no man opens a case on himself', already holds: `options.py:547-549`, `resolve.py:544`; struck) ", "",
  "S-R04.c3.03", "clause 'no man opens a case on himself'", "already holds at options.py:547-549, resolve.py:544 (H114)"),
 (" v15's 'the retreat built in B22.29' was false (B22.29 builds none): the retreat is S-R04.c4.05 [H140]", " The retreat is S-R04.c4.05 [H140]",
  "R04.c4 B22 row", "'the retreat built in B22.29' (R3)", "B22.29 builds no retreat (H140)"),
 ("; v15's hostility half is cut (`war.declared` already reads above 0, so it had no reader)", "",
  "S-R04.c4.01", "drafted hostility of one faction to a neighbour", "war.declared already above 0; the half had no reader (H135)"),
 (" (v15's 'threadwork reaches a season' is struck: threadwork is left dead for now, Jordan; its rows are HELD, §7 C1 [from H179].)", " Threadwork's rows are HELD (§7 C1) [from H179].",
  "S-R05 outcome", "'threadwork reaches a season'", "Jordan: threadwork is left dead for now"),
 (" (v15's thread falsifier and `coherence.changed` are struck: `coherence.changed` has no emitter, and threadwork is HELD [from H179].)", "",
  "S-R05 falsifiers", "the thread falsifier (`thread_read` 2 of 3) and `coherence.changed` above 0", "threadwork HELD; `coherence.changed` has no emitter (H179)"),
 ("; it holds at most nine, since the freshness, naming, design-prose-quarantine and ED-citation gates (which stay) were counted in v15's 13", "; it holds at most nine (the freshness, naming, design-prose-quarantine and ED-citation gates stay)",
  "S-R05.04", "'the 13 process-only blocking validators'", "four of the 13 are gates that stay (H183)"),
 (" (v15 wrote `scruple_temper`, which does not exist; `fixtures.py:1040`, H-475, ships 0.0)", " (`fixtures.py:1040`, H-475, ships 0.0)",
  "S-R06 hot keys", "`scruple_temper`", "no such field; the field is `scruple_temperature` (H199)"),
 (" (regard is computed when read, and 769 of 7,310 pairs already move; v15's 'fixed at build' was false [from H200])", " (regard is computed when read, and 769 of 7,310 pairs already move, seed 0, two seasons [from H200])",
  "S-R07 outcome", "'`stance.moved` is 0 today, so the regard that leads four picks in five is fixed at build'", "regard is computed when read; 769 of 7,310 pairs move (H200)"),
 (" (v15's 24% bar was one seed's pre-B48 reading, `evidence/2026-12-14-state-of-the-union/survey_gameplay.md:45`; 48% today)", " (48% today)",
  "S-R08 falsifier 1", "`oblige` at or below 24% of acts", "the 24% bar was one seed's pre-B48 reading (H213)"),
 ("; `tend` and `retain`, which v15 listed as rows, are cells (`analysis_fable.md:149`) and are drafted as cells in `tables.alignment`", "; `tend` and `retain` are drafted as cells in `tables.alignment` (`analysis_fable.md:149`)",
  "S-R08.03", "`tend` and `retain` as occasion rows", "they are cells, not rows (H225)"),
 (" (v15's 75.8% and 76% readings merged them)", "",
  "S-R08.04", "the 75.8% / 76% tie readings", "they merged ties and outvotes (H026)"),
 (" (control: the deleted draw; v15's 'multiplier arm kept' was not real, since `unit._friction` is written at `orchestration.py:835,837` and read nowhere)", " (control: the deleted draw; `unit._friction` is written at `orchestration.py:835,837` and read nowhere)",
  "S-R09 falsifier (B19.68)", "control 'the multiplier arm kept'", "the multiplier is read nowhere (H230)"),
 ("| HELD (threadwork; §7 item C1): its v15 write set stands at `FORK:` of v15 and is not claimed while held |", "| HELD (threadwork; §7 item C1): its write set is not claimed while held |",
  "§1.4.11 R05.thread", "R05.thread's write set", "track HELD"),
 ("| S-R05.04 | the 13 process-only blocking validators read once", "| S-R05.04 | the process-only blocking validators read once", None, None, None),
 (" [from H183] the list is named in the PR body; it holds at most nine (the freshness, naming, design-prose-quarantine and ED-citation gates stay)", "; the list, at most nine, is named in the PR body [from H183]", None, None, None),
 ("`_bond` (HELD: R05.thread's coherence)", "`_bond`; R05.thread's coherence (HELD)", None, None, None),
]
def strip(t):
    for old, new, loc, said, why in S:
        n = t.count(old)
        assert n == 1, (n, old[:70])
        t = t.replace(old, new)
        if loc: REMOVED.append((loc, said, why))
    return t
