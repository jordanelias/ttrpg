"""`harness.chronicle` -- one seed's history, read OUTSIDE the simulation: by default each season told in sentences (`story`, v19 WORDS); under `--trace` (and the flags that imply it) the
chain below.

Plan position IN-37 (`STORY-READ`). `harness/storybar.py::read` already classifies every act's
antecedents and computes its cross-person chain depth; this module composes on it and does one more
thing: it picks the deepest chain and prints it as lines a reader can follow. It re-implements none
of the classification, writes nothing to the `World`, grades nothing and is wired into no gate.

THE OBSERVER, NOT A CARRIER. `ED-IN-0225` (2026-09-13) ruled that an arc has no carrier -- no type, no
rung, no tenure kind -- and that the carrier is not to be built. The pick is an observer's reading of
depth over a finished log. Nothing here is stored in the simulation: no arc, story or thread carrier, field, Event kind or
register row exists or is created, and nothing is ranked by salience inside the loop (the loop never
imports this module). `tests/test_in37_chronicle.py` observes this -- the World's content hash, log
length and write list are unchanged by a render, and the module's AST names no write call.

THE PICK (pure over its arguments; B36.06). `--pick close` is the DEFAULT, `--pick depth` the pick before it. THE END of a closing pick
is an act whose own Event writes a closing cell (`corpus_run.closed_by`, over `corpus_run.CLOSE_CELLS`, in the closing direction; `closing_chain` is handed
that map because it needs the `World` the pure function does not hold): when several do, the one whose closing Event kind is RAREST in the
seed's log wins, then the latest season, then log order (first logged). The chain is then walked BACK: from an act of depth d, its
antecedent is the act among its `cross` antecedents whose depth is d - 1 (because depth is `1 + max(depth of cross antecedents)`, one always
exists); ties go to the antecedent whose VERB is rarest among the seed's acts, then to log order -- the act-id order is retired. The chain is
returned root-first. When no act in the rows closed anything, the pick FALLS BACK to `deepest_chain` and the header says so
(`pick=depth(no-act-closed-anything)`). `deepest_chain(rows)` (`--pick depth`) is unchanged: the END is the act of greatest `depth`, ties to
the act logged first, walked back to the smallest act id. A run whose chain is one act long renders that act alone, and says so.
The omniscient render is the end reveal's body (A-49); `--focus` is the one telling that is not.

THE RENDER (`render`, pure over `(log, act_of, rows, persons)`, so a test can plant on it). One line
per act in causal order:
  `<n>. season <s> | <actor> <verb> <about> | emitted <kind, kind> | answers <m>. <actor> <verb>`
where `<actor>` is the Person's `name` when it has one and the id otherwise, `<about>` (B36.06) the act's subject named the same way
(`state/carriers.py::subject_of`; absent where the act has none -- an Event's own subject is `attribution.anchor_of`, which the act lines do not use:
it returns the ACTOR), `<kind>`s are the
distinct Event kinds the act emitted in log order, and the first line reads `opens the chain`. `<m>`
is the line number of the antecedent act, always an earlier line.

THE SELECTION (CR-68, `chronicle.main`, which holds `w`). By default the pick runs over CONSEQUENCE ACTS:
`arc.consequence_acts(w, act_of)` (over `arc.consequence_kinds`, the one owner of the predicate; `arc.py` imports `storybar`, so the predicate cannot
live there) names the acts that caused an Event whose Receipt writes a `(kind, field)` of `arc.py`'s
`ARC_SELF` or `ARC_WORLD`. This module holds no roster of its own. Every other act is cut the way
`storybar._executed_rows` cuts a refused one (`read`'s `refused` argument is handed the acts that are NOT
consequence acts): the act, and every cross edge into it, leave the rows and `depth` is recomputed along
what remains; a cut act is not bridged over. `deepest_chain(rows)` is unchanged and stays pure over the
rows it is handed. A graded loss that writes (a lost duel, a `field.lost`) is a consequence act; a refusal
writes nothing and is not. `--all-acts` restores the pick over every act, today's selection before CR-68;
the retired `--executed-only` cut by the driver's refusal rule, which counts a graded loss as refused.
The header line keeps its fields and gains `consequence_acts=` at its end (`acts=` stays the count of
every act read); `depth=` is the rendered chain's. A log with no consequence act says so and renders nothing.
[ASSUMPTION; medium; Jordan to correct; revert: restore `--executed-only` and the depth-only pick]

LIMIT, STATED. An "answers" edge is any cause edge that resolves through `act_of` to another person's
act (`storybar.read`: an occasion Event is such a cause too), so a chain shows what an act had among its
causes, not that the later actor decided BECAUSE of the earlier one. The render says "answers" and means
"had among its causes". And an act counts as a consequence by what its OWN Events wrote; what other
people's acts or MATTER chained after it does not count for it.

THE STORY READING (CR-69, `consequence_chains`, behind `--chains`). Over the same consequence acts, per seed:
the number of CHAIN ENDS -- consequence acts that no other consequence act answers (along the `cross`
edges of the rows cut to consequence acts, as above; a person's later act answering his own is no `cross`
edge) -- whose cross-person depth, recomputed along those edges only, is at least `--min-depth`; and a
histogram of the Event kinds carried by the Receipts that made each such end a consequence act
(`arc.consequence_kinds`, the one owner of the predicate; kinds are READ OFF the log). NO roster of story
types and NO classification into war / succession / ruin / grudge; no pass bar, no default for `--min-depth`
(`--chains` without it is refused). It does not call `storybar.chains`, does not touch `_executed_rows`
(it reads `read`'s `executed` rows, as the pick does) and changes no existing result. A reading, never a
guard. Kinds are counted here once, raw, over the chain ends only: `harness/strife.py` maps Event kinds to
its move codes over the whole log and owns that tabulation; this block maps nothing to a code.

THE REASON FOR EACH ACT (B09.16, `--chains`). Before the chain-end block, one line per act of the printed chain, `<act id> | for: <occasion.source>
<occasion.about>` (`occasion_line`): the question the act answered, read from the Scene the act store keeps beside the act
(`World.acts.scene_of`), never from the driver. It is the store's first reader. The deciding term (`Act.decided`, B10.05) is
printed on the chain's per-act line (`lines`, `render`), where the caller hands in the act store.
[ASSUMPTION; medium; Jordan to correct; revert: delete the reader]

THE PROPAGATION READING (B02.16, behind `--propagation`; CLAUDE.md §4: the word and its definition). *How
far the played world's state differs from the same built world in which nobody acts.* ONE built world
is deep-copied twice (`storybar.fork`); one copy is played as the chronicle plays it, the other runs the
same seasons with a chooser that returns no act (MATTER and CALENDAR run in both, so the null arm is the
world's own clock and nothing else). Three columns, each a pure function over `World` that reads the
stores the content hash reads and owns no rule:
  (1) `moved_by_persons(w_played, w_null)` -- counts of differing entries, played against null, by
      component (`COMPONENTS`) and, beside them, the tenure Events by cause (`TENURE_CAUSES`);
  (2) `answered_outside_writing(w, verb_table)` -- executed cross-person answers whose verb is not
      deposit-only or emission-only (`corpus_run.emits_and_writes_nothing`'s census, plus the rows whose
      only `writes` are a Record, a Proposition or a Claim);
  (3) `terminals_answered(w)` -- per terminal Event kind (`TERMINALS`), how many were emitted and, of
      those, how many stand among the causes of another person's executed act.
Nothing here reads a status, a threshold or `requirements.yaml`; no `measure:` reads it (C3-K5: the removal
test is R-01's and R-02's instrument, this is a reading beside it). THE CONTROLS, both directions
(once `test_chronicle_propagation.py`, retired; run them by hand): the null arm against itself reads zero in columns 1 and 2 and
answers nothing in column 3; a planted death of one seat-holder is seen in columns 1 and 3. If either
fails the reading is void. LIMITS: `act_of` is rebuilt from the log (`attribution.causing_act`: the first cause that is an act, which
is the driver's own map on a played run) because a World holds no driver; a MATTER Event whose first cause is an act id (a term
closure cites the act that wound the clock) would be read as that act's.

THE FOCALIZED TELLING (B36.06, `--focus <pid>`, no default). The rows are cut to the acts any of whose Events `pid`'s OWN ledger holds a claim of,
read through `queries/person_q.py::account(w.persons[pid], since=(0, 0))` -- never `w.log` -- and each line is tagged by how the claim came to
be held (`Claim.source`, `rosters.yaml: claim_sources`): `saw` (`firsthand`, `firsthand_via_knot`), `inferred` (`inferred`: a finding's two-cause
deposit and an obligee's) or `told` (`told_by`; the plan names two tags and a told claim is neither, so it is not called `saw`). An act held by
several claims takes the first of `saw`, `inferred`, `told`. The header gains `focus=<pid>`. Under `--focus` each season also prints four lines before the chain, read as the season ends (`focus_season_lines`): his marker, his slate's size, his portents and his recap, with `unattributed` printed (B38.75's gate).

THE ERA, THE STORY AND WHAT THE ACT LEFT (B38.76, `tell`; every line of `lines` carries `era`, `story` and `left`, and `render` prints each that holds something, before the answers tail, as
`| era <name> | story <name> | left <kind:subject, ...>`). The names are `engine/season/telling.yaml`'s (`load_telling`, the one loader; authored for play, not canon; a key outside the
rosters, a template naming a field its table lacks, or a roster combination with no template is refused by name; a template names no person, seat or faction, the name is put in at the telling).
The era is the one holding the act's first Event (`world_q.flows_in(w).eras`; under `--focus` the focalizer's own `decision/sheet.py::marker` at that tick, so he names it as he held it); the
story is the strand holding one of the act's Events (`flows_in(w).strands`; under `--focus` his own `flows_known`); `left` is `storybar.durable_writes`, the one definition of a durable write
(`null_scenes`'s), as `kind:subject` pairs, the record kind of the cell written and the Receipt's subject. A line printed without `tell`'s answer (`lines`' default) carries `""`, `""` and `[]`.
[ASSUMPTION; low; Jordan to correct; revert: drop `told` from `lines`]

Entry point: `python -m engine.season.harness.chronicle --seed S --seasons K [--cap C] [--all-acts] [--pick close|depth] [--focus PID]
[--chains --min-depth D] [--propagation]`. `--seed` and
`--seasons` are required and have no default (this file is inside `tools/ci_sim_fabrication_check.py`'s
blocking scope, the reason `harness/storybar.py` and `harness/soak.py` give); `--cap` is optional and
is `build_realm`'s own parameter, defaulting to its own `None`, the full realm. The header line
prints `PYTHONHASHSEED`, as `storybar`'s does.
"""

from __future__ import annotations

import argparse
import copy
import os
import string
import sys
from collections import Counter
from functools import lru_cache
from typing import NamedTuple, Optional

from ..data.instruments import PROMISES
from ..data.files import TELLING_YAML
from ..data.matrix import MATRIX
from engine.substrate.descriptors import PURSUITS

from ..data.rosters import FEAR_PROOFS, HARM_ASKS, OCCASION_ANSWERS, OWED_FOR, OWN_WORTH
from ..data.rosters import ERA_CONDITIONS, ERA_RULE_STANDINGS, ERA_UNKNOWN, HEAD_SEATS, SEASONS_OF_YEAR, STRIFE_KINDS, load_yaml
from ..data.rosters import PERSON_DIED
from ..data.geography import capitals
from ..data.verbs import EVENT_KINDS, VERB_TABLE
from ..loop.matter import TERM_CLOSE_KINDS, TERM_LAPSED
from ..queries.cache import deposit_index
from ..queries.inputs import (DISMISSED_STAGE, EXCHANGE_CELLS, FAILED_STAGE, VOIDED_KIND, is_adjourned, is_answered, is_dismissed, is_failed,
                              is_filed, is_first, is_voided)
from ..decision import choose as CHOOSE
from ..decision import sheet as SHEET
from ..gaps import Unspecified
from ..queries import world_q
from ..queries.person_q import SOURCE_TAG, _seen_index, account, deed_doer, regard_parts
from ..queries.trouble_q import STRIFE_CONFIDED, STRIFE_TOLD
from ..queries.world_q import LAPSED_KIND
from ..state.attribution import causing_act, event_by_id
from ..state.carriers import View, interior_of, is_clock_stage, subject_of
from ..data import tensions as tensions_data
from . import arc as ARC
from . import storybar as SB
from .corpus_run import act_first_tick, closed_by, death_key, emits_and_writes_nothing
from .act_render import Words, _kinds, _name, _shapes, deepest_chain, lines, render, rolled_text   # noqa: F401  (moved; re-bound for their readers)
from ..boot.realm import build_realm


# ---------------------------------------------------------------------------------------------
# THE PICK. Pure: `storybar.read`'s rows.
# ---------------------------------------------------------------------------------------------

def closing_ends(rows: dict, log, act_of: dict, closed: dict) -> dict:
    """`{act id: rarity}` for each act in `rows` whose OWN Event is one `closed` names as made by an act (`corpus_run.closed_by`'s `"act"`), in row order;
    `rarity` is the least count, over the log, of the Event kind of those closing Events (the rarest one an act wrote). Pure."""
    kinds = Counter(e.kind for e in log)
    out: dict = {}
    for e in log:
        a = act_of.get(e.id)
        if a is not None and a.id in rows and closed.get(e.id) == "act":
            out[a.id] = min(kinds[e.kind], out.get(a.id, kinds[e.kind]))
    return {aid: out[aid] for aid in rows if aid in out}


def closing_chain(rows: dict, log, act_of: dict, closed: dict, ends: dict = None) -> list:
    """B36.06 -- the chain that ENDS ON A CLOSE, root first (`--pick close`). `closed` is `corpus_run.closed_by(w)`: handed in, because which
    Events close something reads the World's records and tenures. The end is the act of `closing_ends` whose closing Event kind is rarest in the
    log, then the one of the latest season, then the first logged. Walking back, an act's antecedent is the act among its `cross` antecedents at
    depth - 1 whose verb is rarest among the acts of `act_of`, then the first logged. `deepest_chain(rows)` where no act closed anything. `ends` is `closing_ends`' result
    where the caller already holds it (read here when not given). Pure."""
    ends = closing_ends(rows, log, act_of, closed) if ends is None else ends
    if not ends:
        return deepest_chain(rows)
    order = {aid: i for i, aid in enumerate(rows)}
    end = min(ends, key=lambda a: (ends[a], -rows[a]["season"], order[a]))
    verb = {a.id: a.verb for a in act_of.values()}
    verb_seen = Counter(verb.values())
    chain, cur = [end], end
    while rows[cur]["depth"] > 1:
        want = rows[cur]["depth"] - 1
        cur = min((b for b in rows[cur]["cross"] if b in rows and rows[b]["depth"] == want),
                  key=lambda b: (verb_seen[verb[b]], order[b]))
        chain.append(cur)
    chain.reverse()
    return chain


# ---------------------------------------------------------------------------------------------
# THE FOCALIZED TELLING (B36.06). Pure over the log, `act_of` and one person's `account` rows.
# ---------------------------------------------------------------------------------------------

_TAG_RANK = {"saw": 0, "inferred": 1, "told": 2}


def _deposited_from(log, act_of: dict, claim_ids) -> list:
    """`[(claim id, act)]` for each claim of `claim_ids` a `claim.deposited` Event carried, once per act whose Event it was deposited from: the Event a claim is of is read off
    that Event (`witness._deposit`: its one receipt's subject is the claim, its `causes[0]` the witnessed Event, and a finding's deposit adds the trail Event after it, so the claim
    is of THAT Event, `causes[1:]`). The one reading of which act a held claim is of, `focus_tags`' and the focalized story's."""
    out = []
    for e in log:
        if e.kind != "claim.deposited" or not e.changes or e.changes[0].subject not in claim_ids:
            continue
        for ev_id in (e.causes[1:] or e.causes[:1]):
            a = act_of.get(ev_id)
            if a is not None:
                out.append((e.changes[0].subject, a))
    return out


def focus_tags(log, act_of: dict, account_rows) -> dict:
    """`{act id: "saw" | "inferred" | "told"}` for each act any of whose Events a claim in `account_rows` (`queries/person_q.py::account`, ONE
    person's own ledger) was deposited from (`_deposited_from`). The tag is the claim's `source`; the best tag of an act's claims wins (`_TAG_RANK`). Pure."""
    source = {r.claim.id: r.claim.source for r in account_rows}
    out: dict = {}
    for cid, a in _deposited_from(log, act_of, source):
        tag = SOURCE_TAG[source[cid]]
        if _TAG_RANK[tag] < _TAG_RANK.get(out.get(a.id), len(_TAG_RANK)):
            out[a.id] = tag
    return out


# ---------------------------------------------------------------------------------------------
# THE ERA, THE STORY AND WHAT THE ACT LEFT (B38.76). `telling.yaml` names them; the sheet's marker reads the focalizer's era; `storybar.durable_writes` says what was left.
# ---------------------------------------------------------------------------------------------

#: The fields a template of each table may name: what `tell` has to put in.
ERA_FIELDS = ("holder", "year")
SENTENCE_FIELDS = ("who", "whom", "to")
STORY_FIELDS = ("subject", "place")
#: A key member that stands for any, and the two members that stand for none (an era under no condition; a subject the world holds no class of).
ANY, NO_CONDITION, NO_CLASS = "*", "none", "none"


class Telling(NamedTuple):
    """`telling.yaml` as loaded: `era` is `{(standing, condition, regard): template}`, `named` is `{era name: template}` (`world_q.ERA_NAMES`), `story` is
    `{(opened_on, class): template}`."""
    era: dict
    story: dict
    named: dict
    sentences: dict            # v19 WORDS: the sentence tables `act_render.Words` reads, each as the file holds it
    unattributed: dict
    stems: dict
    forms: dict
    papers: dict               # what a paper of each form is called
    stakes: dict
    reasons: dict
    feelings: dict
    fears: dict
    owings: dict
    respects: dict
    occasions: dict
    pursuits: dict
    demands: dict              # v19 WAR AND PEACE: what a power asked of another, by its reason
    quarrels: dict             # ED-SE-0128: the quarrel a march is made in, by the reason of the demand before its war; `over` where none was made, `war` for a war for nothing named, `theirs` and `theirs_over` for the side it was declared on
    promises: dict             # ED-FA-0144: what an answer to an offer may ask for besides
    choices: dict              # the player's page: a phrase a verb (`play_surface.Pages`)
    page: dict
    sitting: dict
    matters: dict              # the Chronicle: a count, a case or an appointment told with its names (`harness/matters.py`)
    endings: dict
    weights: dict
    with_the: dict
    per_season: int


#: The sections of `telling.yaml` beyond `meta`, `era_names` and `story_names`, each a mapping, and the keys each must hold.
SENTENCE_SECTIONS = ("sentences", "unattributed", "stems", "forms", "papers", "stakes", "reasons", "feelings", "fears", "owings", "respects", "occasions", "pursuits", "demands", "quarrels", "promises", "choices", "page", "sitting", "matters", "endings", "weights", "with_the")


def era_template(t: Telling, standing: str, condition: str, regard: str) -> Optional[str]:
    """The template of an era, found by the first of `(s, c, r)`, `(s, c, *)`, `(*, c, r)`, `(*, c, *)` that `t` holds; `None` where none."""
    return next((t.era[k] for k in ((standing, condition, regard), (standing, condition, ANY), (ANY, condition, regard), (ANY, condition, ANY)) if k in t.era), None)


def story_template(t: Telling, opened_on: str, cls: str) -> Optional[str]:
    """The template of a story, found by the first of `(k, c)`, `(k, *)`, `(*, c)`, `(*, *)` that `t` holds; `None` where none."""
    return next((t.story[k] for k in ((opened_on, cls), (opened_on, ANY), (ANY, cls), (ANY, ANY)) if k in t.story), None)


def _refuse_telling(message: str, section: str, needs: str):
    raise Unspecified(message, f"engine/season/telling.yaml -- {section}", needs=needs,
                      law="B38.76 -- a template is keyed on the rosters and names only its table's fields; the loader refuses what it does not read")


def _field_names(text: str):
    """Every replacement-field name of the format string `text`, those nested in a format spec (`{holder:{x}}`) included."""
    for _lit, name, spec, _conv in string.Formatter().parse(text):
        if name is not None:
            yield name
            yield from _field_names(spec or "")


def _table(rows, section: str, keys: tuple, members: dict, fields: tuple) -> dict:
    """One table of `telling.yaml`, schema-checked: a non-empty list of mappings with exactly `keys` and a `template`; each key a member of its roster (`members`) or `*`; each
    template a string over `fields` only; no key twice. Returns `{key tuple: template}`."""
    if not isinstance(rows, list) or not rows:
        _refuse_telling(f"`{section}` is {rows!r}", section, "a non-empty list of rows")
    out: dict = {}
    for n, row in enumerate(rows):
        at = f"{section} row {n}"
        if not isinstance(row, dict) or set(row) != {*keys, "template"}:
            _refuse_telling(f"`{at}` is {row!r}", section, f"a mapping of exactly {[*keys, 'template']}")
        for k in keys:
            if row[k] != ANY and row[k] not in members[k]:
                _refuse_telling(f"`{at}` has {k} {row[k]!r}, which is outside {sorted(members[k])} and `*`", section, f"a {k} from {sorted(members[k])}, or `*`")
        text = row["template"]
        if not isinstance(text, str) or not text:
            _refuse_telling(f"`{at}` has template {text!r}", section, "a non-empty string")
        stray = sorted({f for f in _field_names(text) if f not in fields})          # a field name with `.` or `[` is never one of `fields`: no attribute or index access
        if stray:
            _refuse_telling(f"`{at}`'s template {text!r} names {stray}, which the table's tuple lacks", section, f"only the fields {list(fields)}")
        key = tuple(row[k] for k in keys)
        if key in out:
            _refuse_telling(f"`{section}` holds the key {key!r} twice", section, "each key once")
        out[key] = text
    return out


def load_telling(text: Optional[str] = None) -> Telling:
    """`telling.yaml`, loaded and refused by name (`text` is the file's contents for a caller that plants rows; `None` reads `TELLING_YAML`). Refused: a section other than `meta`, `era_names`,
    `story_names`, `per_season` and `SENTENCE_SECTIONS`; an Event kind with no sentence of its own; a `meta` with no `authority`; a key outside its roster (`rosters.yaml: era_rule_standings`, `era_conditions`, `decision/sheet.py::REGARD_BANDS`, the `strife_kinds`
    `opens` and `joins` kinds, the `write_matrix.yaml` record kinds); a template naming a field its table lacks; a row with a key it does not hold; a key twice; and a table in which some
    combination of roster members finds no template (a line would be nameless). The one loader: nothing else reads the file."""
    doc = load_yaml(TELLING_YAML.read_text(encoding="utf-8") if text is None else text) or {}
    sections = {"meta", "era_names", "story_names", "per_season", *SENTENCE_SECTIONS}
    if set(doc) != sections:
        _refuse_telling(f"`telling.yaml` holds the sections {sorted(doc)}", "top level", f"exactly {sorted(sections)}")
    for name in SENTENCE_SECTIONS:
        if not isinstance(doc[name], dict) or not doc[name]:
            _refuse_telling(f"`{name}` is not a non-empty mapping", name, "a mapping")
    if not isinstance(doc["per_season"], int) or isinstance(doc["per_season"], bool) or doc["per_season"] < 1:
        _refuse_telling(f"`per_season` is {doc['per_season']!r}", "per_season", "a whole number above 0")
    told = doc["sentences"]
    if set(told) != set(EVENT_KINDS):
        _refuse_telling(f"`sentences` lacks {sorted(set(EVENT_KINDS) - set(told))} and holds unknown {sorted(set(told) - set(EVENT_KINDS))}",
                        "sentences", "one sentence for each Event kind (`data/verbs.py::EVENT_KINDS`)")
    if len(set(told.values())) != len(told):
        _refuse_telling("two Event kinds share a sentence", "sentences", "a sentence of its own for each kind")
    for name, fields in (("sentences", SENTENCE_FIELDS), ("unattributed", SENTENCE_FIELDS), ("stems", ("whom", "value")), ("forms", ("to", "about")), ("papers", ("about",)), ("demands", ("whom", "what")), ("quarrels", ("whom", "what")),
                         ("choices", ("whom", "to", "said", "how")), ("page", ("what", "who", "whom", "met", "talk", "wrote")), ("sitting", ("ground", "item", "frame", "who", "what")), ("promises", ()), ("endings", ())):
        for key, text in doc[name].items():
            if not isinstance(text, str) or not text or set(_field_names(text)) - set(fields):
                _refuse_telling(f"`{name}` row {key!r} is {text!r}", name, f"a sentence over {list(fields)}")
    strays = sorted({*(k.partition("@")[0] for k in doc["unattributed"]), *(k for k in doc["weights"] if k != "capital")} - set(EVENT_KINDS))
    strays += sorted(set(doc["feelings"]) ^ (set(OWN_WORTH) - {"self"} | {"harmed", "faith", "deeds", "house", "whom", "trouble"})) + sorted(set(doc["owings"]) ^ {"oath", *OWED_FOR}) + sorted(set(doc["respects"]) ^ {"place", "deeds", "manners"}) + sorted(set(doc["fears"]) ^ set(FEAR_PROOFS))
    strays += sorted(set(doc["reasons"]) ^ {"house", *CHOOSE.TERM_NAMES} - {"occasion"}) + sorted(set(doc["occasions"]) ^ set(OCCASION_ANSWERS)) + sorted(set(doc["pursuits"]) ^ set(PURSUITS)) + sorted({d for d in doc["demands"] if d.partition(":")[2] not in HARM_ASKS} - {*world_q.DEMAND_REASONS} | {*world_q.DEMAND_REASONS} - {*doc["demands"]}) + sorted(set(doc["quarrels"]) ^ {*world_q.DEMAND_REASONS, "war", "over", "theirs", "theirs_over"}) + sorted(set(doc["promises"]) ^ PROMISES)
    strays += sorted({k.partition("@")[0] for k in doc["choices"]} - set(VERB_TABLE)) + sorted(set(VERB_TABLE) - set(doc["choices"]))
    if strays:
        _refuse_telling(f"`unattributed`, `weights`, `reasons`, `occasions`, `pursuits`, `demands`, `quarrels`, `promises` or `choices` miss or hold {strays}", "tables", "an Event kind, a term of the score, an occasion, a pursuit or a verb")
    for name in ("stems", "forms", "stakes"):
        if "*" not in doc[name]:
            _refuse_telling(f"`{name}` has no `*` row", name, "a row for what no other row names")
    if not isinstance(doc["meta"], dict) or not isinstance(doc["meta"].get("authority"), str) or not doc["meta"]["authority"]:
        _refuse_telling("`meta.authority` is absent", "meta", "an `authority` string saying what the file is")
    standings, conditions = (*ERA_RULE_STANDINGS, ERA_UNKNOWN), (*ERA_CONDITIONS, NO_CONDITION)
    if not isinstance(doc["era_names"], list):
        _refuse_telling(f"`era_names` is {doc['era_names']!r}", "era_names", "a non-empty list of rows")
    keyed = [r for r in doc["era_names"] if not (isinstance(r, dict) and "name" in r)]
    named = _table([r for r in doc["era_names"] if isinstance(r, dict) and "name" in r], "era_names (named)", ("name",),
                   {"name": world_q.ERA_NAMES}, ERA_FIELDS)
    named = {k[0]: v for k, v in named.items()}
    for n in world_q.ERA_NAMES:
        if n not in named:
            _refuse_telling(f"no era template for the name {n!r}", "era_names", "a row `{name, template}` for each of `world_q.ERA_NAMES`")
    classes = (*sorted({kind for kind, _field in MATRIX}), NO_CLASS)
    kinds = sorted(STRIFE_KINDS["opens"] | STRIFE_KINDS["joins"])
    t = Telling(_table(keyed, "era_names", ("standing", "condition", "regard"),
                       {"standing": standings, "condition": conditions, "regard": SHEET.REGARD_BANDS}, ERA_FIELDS),
                _table(doc["story_names"], "story_names", ("opened_on", "class"), {"opened_on": kinds, "class": classes}, STORY_FIELDS), named,
                **{name: doc[name] for name in SENTENCE_SECTIONS}, per_season=doc["per_season"])
    for s in standings:
        for c in conditions:
            for r in SHEET.REGARD_BANDS:
                if era_template(t, s, c, r) is None:
                    _refuse_telling(f"no era template for ({s}, {c}, {r})", "era_names", "a row that finds it, by exact key or a `*`")
    for k in kinds:
        for c in classes:
            if story_template(t, k, c) is None:
                _refuse_telling(f"no story template for ({k}, {c})", "story_names", "a row that finds it, by exact key or a `*`")
    return t


@lru_cache(maxsize=None)
def telling() -> Telling:
    """`load_telling()` of the shipped file, read once."""
    return load_telling()


def era_name(t: Telling, standing: str, conditions: tuple, regard: str, holder: str, year: int, name: Optional[str] = None) -> str:
    """An era's name over `holder` (a name; `no one` where none) and `year`. A world era carries its `name` (`Era.name`, v17 S4) and takes that
    row's template first; a person's marker carries none and takes the template of `(standing, the first of conditions or none, regard)`."""
    template = t.named[name] if name is not None else era_template(t, standing, conditions[0] if conditions else NO_CONDITION, regard)
    return template.format(holder=holder or "no one", year=year)


def story_name(t: Telling, opened_on: str, cls: str, subject: str, place: str) -> str:
    """A story's name: the template of `(opened_on, class of the first subject)` over `subject` and `place` (a rung id; empty where the strand sits at none)."""
    return story_template(t, opened_on, cls).format(subject=subject, place=place)


def _strand_name(w, t: Telling, strand) -> str:
    """The name of one strand (`world_q.Strand`, the world's or one person's): its opened-on kind (`sheet.opened_on`), the class of its first subject (`World.class_of`, `none` for no subject
    or none the world holds), the subject named as an actor is and the rung it sits at."""
    first = min(strand.subject) if strand.subject else None
    return story_name(t, SHEET.opened_on(strand), (w.class_of(first) if first is not None else None) or NO_CLASS,
                      _name(w.persons, first) if first is not None else "", strand.rung or "")


def _person_as_of(w, p, tick: int, keep=None, questions: tuple = ()):
    """THE PERSON AS OF A POINT: `(person, interior, View)` for `p` at `tick`, over his ledger cut to the claims `keep` admits (a copy; the whole ledger where `keep` is `None`), with
    the strands he holds there (`flows_known`), their facts (`strand_facts_known`, one `_StrifeReading` for both), the calendar and the head seats. `decision/sheet.py` reads the pair."""
    n = len(SEASONS_OF_YEAR)
    if keep is not None:
        p = copy.copy(p)
        p.ledger = [c for c in p.ledger if keep(c)]
    rd = world_q._StrifeReading(w)
    strands = world_q.flows_known(w, p, rd)
    v = View(p.id, [], 0, None, questions, None, strands, (tick // n, tick % n), HEAD_SEATS, world_q.strand_facts_known(w, p, strands, rd))
    return p, interior_of(p, tick, w.fixtures.claim_decay()), v


def era_finder(flows, log):
    """`event id -> Era` over `flows.eras`: the era whose moves hold the Event, else the last era opened at or before its place in `log` (`Era.opened_by`; `None` opens before the log)."""
    place = {e.id: i for i, e in enumerate(log)}
    starts = [(era.begins, era) for era in flows.eras]
    moved = {m.event: era for era in flows.eras for m in era.moves}
    return lambda event_id: moved.get(event_id) or [era for s, era in starts if s <= place[event_id]][-1]


def tell(w, act_of: dict, chain, focus: Optional[str] = None, t: Optional[Telling] = None) -> dict:
    """B38.76 -- `{act id: {"era", "story", "left"}}` for each act of `chain`, read off the finished world and writing nothing:

      * ERA: the era holding the act's FIRST Event, named by `telling.yaml`. The world's (`world_q.flows_in(w).eras`): the Event is in the era whose moves hold it, else in the last era
        opened at or before its place in the log (`Era.opened_by`; `None` opens before the log); the standing and holder are the era's `rule`, the condition its first of `conditions`, the regard
        `indifferent` (nobody regards the holder here); the year is the year of the act's tick. Under `focus`: the focalizer's own marker at that tick (`decision/sheet.py::marker`, which reads
        `person_q.era_known`), over his ledger as it stood then (claims up to the `(when, lap)` of his last claim of the act's Events at that tick) and the strands it holds, so he names the era as he held it (the person's stance, and so the regard band, is the run's end: a limit), a head seat he has heard of none
        reading `unknown`;
      * STORY: the world's strand (`flows_in(w).strands`) holding one of the act's Events, named by `telling.yaml`; `""` where none does. Under `focus`: his own (`world_q.flows_known`) holding a
        claim of one of them (`_deposited_from`);
      * LEFT: `storybar.durable_writes`, the one definition of a durable write, as `kind:subject` pairs; `[]` for a null scene.
    `t` is the table (the shipped one when not handed). A chain of no acts reads nothing."""
    t = telling() if t is None else t
    if not chain:
        return {}
    by_id = {a.id: a for a in act_of.values()}
    in_chain = frozenset(chain)
    events: dict = {}                                  # act id -> its Events' ids, log order
    first: dict = {}                                   # act id -> (position in the log, tick) of its first Event
    for i, e in enumerate(w.log):
        a = act_of.get(e.id)
        if a is not None and a.id in in_chain:
            events.setdefault(a.id, []).append(e.id)
            first.setdefault(a.id, (i, e.emitted_at))
    left = SB.durable_writes(w, [by_id[a] for a in chain if a in by_id])
    n = len(SEASONS_OF_YEAR)
    out: dict = {}

    def put(aid, era: str, strand) -> None:
        out[aid] = {"era": era, "story": "" if strand is None else _strand_name(w, t, strand), "left": list(left.get(aid, ()))}

    if focus is None:
        flows = world_q.flows_in(w)
        era_at = era_finder(flows, w.log)
        for aid in chain:
            if aid not in first:
                continue
            tick = first[aid][1]
            era = era_at(events[aid][0])
            standing, holder = era.rule if era.rule else (ERA_UNKNOWN, None)
            strand = next((s for s in flows.strands if {m.event for m in s.moves} & set(events[aid])), None)
            put(aid, era_name(t, standing, era.conditions, SHEET.REGARD_BANDS[1], _name(w.persons, holder) if holder else "", tick // n, era.name), strand)
        return out
    p = w.persons[focus]
    fx = getattr(w, "fixtures", None)
    held = {r.id: r for r in p.ledger}
    deposited: dict = {}                               # act id -> the ids of his claims of its Events
    for cid, a in _deposited_from(w.log, act_of, held):
        deposited.setdefault(a.id, set()).add(cid)
    for aid in chain:
        if aid not in first:
            continue
        tick = first[aid][1]
        # his ledger as it stood when the act reached him: the claims up to the `(when, lap)` of his last claim of the act's Events at that tick (`Claim.lap` holds the Event's day),
        # so a claim of a later day of the same tick (told later) is not yet held; the tick's end where he holds none then
        at = (tick, max((held[c].lap for c in deposited.get(aid, ()) if held[c].when == tick), default=float("inf")))
        then, me, v = _person_as_of(w, p, tick, lambda c: (c.when, c.lap) <= at)
        mk = SHEET.marker(me, v, fx)
        mine = deposited.get(aid, set()) & {c.id for c in then.ledger}
        strand = next((s for s in v.strands if {m.event for m in s.moves} & mine), None)
        put(aid, era_name(t, mk.standing, mk.conditions, mk.regard, _name(w.persons, mk.holder) if mk.holder else "", mk.year), strand)
    return out


def focus_season_lines(w, pid: str, at: int) -> list:
    """B38.75's gate, one season of a `--focus` run: `pid`'s marker, the size of his slate, his portents and his recap, as printed lines, read from `w` as the season ending at `at` left it (`w.tick`:
    his ledger as he then holds it, the questions `world_q.questions_for` asks of him next). The recap is against the marker over his ledger as it stood before the season (claims before `(at - 1, 0)`)
    and prints `unattributed`, the changes he learned of with no author. A person gone from the world prints one line saying so. Reads only; `decision/sheet.py` is the one owner of every reading."""
    p = w.persons.get(pid)
    if p is None:
        return [f"  season {at - 1}: {pid} is gone from the world"]
    since, fx = (at - 1, 0), w.fixtures

    _, me0, v0 = _person_as_of(w, p, at, lambda c: (c.when, c.lap) < since)
    before = SHEET.marker(me0, v0, fx)
    _, me, v = _person_as_of(w, p, at, None, tuple(world_q.questions_for(w, p)))
    mk, rc = SHEET.marker(me, v, fx), SHEET.recap(me, v, since, before, fx)
    slate = SHEET.situation(me, v, lambda: 0).asked
    t = telling()
    return [f"  season {at - 1} marker: {era_name(t, mk.standing, mk.conditions, mk.regard, _name(w.persons, mk.holder) if mk.holder else '', mk.year)} "
            f"(holder {mk.holder}, {mk.standing}, as of {mk.as_of or 'nothing'}, regard {mk.regard}"
            + (f", to him {SHEET.standing_to(me, mk.holder)}" if mk.holder and mk.holder != me.id else "") + ")",
            f"    slate: {len(slate)} question(s), {sum(a.mandatory for a in slate)} he may not pass over",
            "    portents: " + (", ".join(f"{r.kind}:{r.subject} ({r.firmness})" for r in SHEET.portents(me, v, fx)) or "none"),
            f"    recap: opened {len(rc.opened)} turned {len(rc.turned)} closed {len(rc.closed)} deaths {len(rc.deaths)} seats {len(rc.seats)} waits {len(rc.waits)} unattributed {rc.unattributed}"]


# ---------------------------------------------------------------------------------------------
# THE CASE THREAD (B36.07, R-19-09). A reading of ONE case file, composed on `lines`/`render` and `focus_tags`; writes nothing.
# ---------------------------------------------------------------------------------------------

def _stage_act(st):
    """The id of the act a case-file stage names, by its shape (`queries/inputs.py`'s one owner of each), else `None` (a rite's declared stage, an exchange, an adjournment)."""
    if is_filed(st):
        return st[7]
    if is_answered(st):
        return st[5]
    if is_failed(st) or is_dismissed(st):
        return st[2]
    return st[3] if is_voided(st) else None


def _said_text(persons, said) -> str:
    """A `Said` (or a case file's `charge`, which is its `_asdict`) as a deed claim reads: `<subject> <predicate>=<value>`."""
    d = said._asdict() if hasattr(said, "_asdict") else said
    return f"{_name(persons, d['subject'])} {d['predicate']}={d['value']!r}"


def _stage_text(w, st, idx: int) -> str:
    """One case-file stage as a line's head, by its shape. A stage of no shape this module knows prints as the tuple (nothing is dropped for being unknown)."""
    P = w.persons
    if is_filed(st):
        what = _said_text(P, st[4]) if hasattr(st[4], "_asdict") else (f"record {st[4]} ({w.records[st[4]].kind})" if st[4] in w.records else f"{st[4]}")
        return f"{idx}. filed on the {st[2]} side, {what} (weight {st[5]:.3g}, rung {st[3]}{', first heard' if is_first(st) else ''})"
    if is_answered(st):
        return f"{idx}. answered stage {st[2]} at {st[3]}{', calling it forged' if st[4] else ''}"
    if is_failed(st):
        return f"{idx}. the bench heard {_name(P, st[3])}'s matter and did not carry it ({FAILED_STAGE})"
    if is_dismissed(st):
        return f"{idx}. the matter of {_name(P, st[3])} was dismissed ({DISMISSED_STAGE})"
    if is_voided(st):
        return f"{idx}. the sitting could not decide: voided ({st[2]})"
    if is_adjourned(st):
        return f"{idx}. adjourned by {_name(P, st[1])}"
    if isinstance(st, tuple) and len(st) == 2 and st[0] in EXCHANGE_CELLS:
        return f"{idx}. the sitting {st[0]} {st[1]}"
    if is_clock_stage(st):
        return f"{idx}. rite stage {st[1]} (due {st[0]})"
    return f"{idx}. {st!r}"


def case_thread(w, case_file_id: str, focus=None) -> list:
    """B36.07 -- HOW THE REALM RETELLS A CASE: the lines of `case_file_id`, from how the matter ended back through the case file's stages to the first deed claim
    each filed item cites; who did it, who said so, on what, what the bench held. A list of text lines (an act's line is `render`'s, minus its chain framing); reads only.

      * the HELD lines: the Events that ended the matter (`determine`'s `matter.*` kinds -- determined, undetermined, dismissed, voided -- and `matter.lapsed`), newest first,
        from the window that opens at the file's first Event and closes at the next case of the same party; each as the act that caused it, said as `render` says an act;
      * the STAGES, last first, one line each by its shape (`_stage_text`; a stage of no known shape prints raw), so a filed item the file holds is a line here. A stage that
        names an act gives the act's line beneath it; a FILED item that is a claim gives the claim, then walks it back: where the holder's own ledger holds it and a
        `claim.deposited` Event carried it, the Event it was deposited from -- the deed itself when the holder saw it, the telling when he was told, and then the teller's own
        claim (`chain[-1]`), until the chain's root. Where no Event deposited a claim (a planted one) or a ledger no longer holds it, the line says so and the walk stops;
      * the OPENING: the act that opened the file, and the charge it carries.
    `focus` (a person id; the B36.06 `--focus` selection, `focus_tags` over `account`) keeps only the lines that name an act the focalizer's own ledger holds a claim of,
    tagged as a chain line is, and the last line counts those not told. Stages that do not exist in this tree and so are not threaded: `reversed`, `remitted`, `affirmed`
    (R-19-08, no `reverse` row). [ASSUMPTION; medium; Jordan to correct; revert: delete the function]"""
    rec = w.records.get(case_file_id)
    if rec is None:
        return [f"case thread {case_file_id}: the world holds no such case file"]
    P = w.persons
    log, act_of = list(w.log), _act_of(w)
    by_id = {e.id: e for e in log}
    acts = {a.id: a for a in act_of.values()}
    on = lambda e: any(c.subject == case_file_id for c in e.changes)
    subj = lambda e: subject_of(act_of[e.id]) if e.id in act_of else ""
    party = rec.subject_matter.get("terms") if isinstance(rec.subject_matter, dict) else None
    first = next((i for i, e in enumerate(log) if on(e)), None)
    opening = None if first is None else log[first]
    end = len(log) if opening is None else next((i for i in range(first + 1, len(log)) if log[i].kind == opening.kind and not on(log[i]) and subj(log[i]) == party), len(log))
    closing = {k for ks in VERB_TABLE["determine"].emits_by_degree.values() for k in ks if k.startswith("matter.")} | {VOIDED_KIND, LAPSED_KIND}
    ended = [e for e in log[first:end] if e.kind in closing and (on(e) or (opening.id in e.causes if e.kind == LAPSED_KIND else
                                                                           getattr(act_of.get(e.id), "verb", None) == "determine" and subj(e) == party))] if opening is not None else []
    deposits: dict = {}
    for e in log:
        if e.kind == "claim.deposited" and e.changes:
            deposits.setdefault(e.changes[0].subject, e)
    tags = None if focus is None else focus_tags(log, act_of, account(P[focus], since=(0, 0)))
    first_at: dict = {}
    for e in log:
        if e.id in act_of:
            first_at.setdefault(act_of[e.id].id, e.emitted_at)
    told: dict = {}                                                       # act id -> its line, said once

    def act_line(aid) -> str:
        if aid not in told:
            if aid not in acts:
                told[aid] = f"act {aid} (no Event of it is in the log)"
            else:
                rows = {aid: {"season": first_at[aid], "actor": acts[aid].actor}}
                text = render(log, act_of, rows, P, w.acts, getattr(w, "propositions", None), [aid], tags).splitlines()[-1]
                told[aid] = text.split(". ", 1)[1].rsplit(" | opens the chain", 1)[0]
        return told[aid]

    out, held, withheld = [], [], 0

    def put(indent: int, head: str, aid=None, tail: str = "", gate=None) -> None:
        nonlocal withheld
        gate = aid if gate is None else gate              # under a viewpoint a line is told when the act it names (or the act of the stage it sits under) is held
        if tags is not None and (gate is None or gate not in tags):
            withheld += 1
            return
        out.append("  " * indent + head + (f" <- {act_line(aid)}" if aid is not None else "") + tail)

    def walk(holder: str, said, indent: int, gate) -> None:
        """The claim `said` as `holder` holds it, back through each telling to the deed: one line per hop."""
        cell, chain = (said.subject, said.predicate, said.value), tuple(said.chain)
        for _hop in range(len(chain) + 1):
            c = next((c for c in getattr(P.get(holder), "ledger", ()) if (c.subject, c.predicate, c.value) == cell and tuple(c.chain) == chain), None)
            if c is None:
                put(indent, f"{_name(P, holder)} no longer holds the claim", gate=gate)
                return
            dep = deposits.get(c.id)
            src = by_id.get(dep.causes[0]) if dep is not None and dep.causes else None
            if src is None:
                put(indent, f"{_name(P, holder)} holds it {c.source}; no Event deposited it", gate=gate)
                return
            a = act_of.get(src.id)
            if not chain:
                put(indent, f"first deed, held by {_name(P, holder)} ({c.source}): {src.kind}", a.id if a is not None else None,
                    "" if a is not None else f" (season {src.emitted_at}; no act caused it)", gate if a is None else None)
                return
            put(indent, f"told to {_name(P, holder)} by {_name(P, chain[-1])}: {src.kind}", a.id if a is not None else None, gate=gate if a is None else None)
            holder, chain = chain[-1], chain[:-1]

    for e in reversed(ended):
        a = act_of.get(e.id)
        if a is None:
            put(0, f"held: {e.kind} (season {e.emitted_at}; no act caused it)")
        elif a.id not in held:
            held.append(a.id)
            put(0, "held", a.id)
    for i in reversed(range(len(rec.stages))):
        st = rec.stages[i]
        aid = _stage_act(st)
        put(1, _stage_text(w, st, i), aid)
        if is_filed(st) and hasattr(st[4], "_asdict"):
            put(2, f"item: {_said_text(P, st[4])}, from {_name(P, st[6])}", gate=aid)
            if aid in acts:
                walk(acts[aid].actor, st[4], 3, aid)
            else:
                put(3, "the speech that filed it has no Event in the log: nobody to walk the claim back from", gate=aid)
        elif is_filed(st):
            maker = next((e for e in log if st[4] in [c.subject for c in e.changes]), None)
            if maker is not None and maker.id in act_of:
                put(2, "made by", act_of[maker.id].id, gate=aid)
    if opening is not None:
        charge = rec.subject_matter.get("charge") if isinstance(rec.subject_matter, dict) else None
        put(0, "opened" + (f", charging {_said_text(P, charge)}" if charge else ""), getattr(act_of.get(opening.id), "id", None))
    head = f"case thread {case_file_id}: {_name(P, party) if party else '(no party)'}, {len(rec.stages)} stages" + ("" if focus is None else f", focus={focus}")
    return [head] + out + ([f"({withheld} lines not held by {focus})"] if tags is not None else [])


# ---------------------------------------------------------------------------------------------
# THE STORY READING (CR-69). Over `(w, act_of, bounds, min_depth)`; `log` lets a control hand in
# `arc.shuffled_causes(...)`.
# ---------------------------------------------------------------------------------------------

#: The seeds of the edge null `--chains` prints beside the real count.
EDGE_NULL_SEEDS = tuple(range(5))


chain_ends = SB.chain_ends          # moved to `storybar` (it and `arc` must not import this module)


def consequence_chains(w, act_of: dict, bounds: list, min_depth: int, log=None, null_seeds: tuple = ()) -> dict:
    """CR-69 -- `{"consequence_acts": n, "chain_ends": m, "kinds": {Event kind: ends carrying it}}`.

    The ends are `chain_ends` over the rows `storybar.read` gives with every NON-consequence act cut (and
    the edges into it, depth recomputed, as the pick does); `kinds` counts, per kind, the ends whose
    consequence-making Events (`arc.consequence_kinds`) include it, sorted by kind. `log` defaults to
    `w.log`. `null_seeds` (B36.01), empty by default and then the return is exactly the one above, adds
    `"null_chain_ends": [m_s, ...]`, one per seed: the same rows with their cross antecedents re-drawn by
    `storybar.edge_null` (the control: the same number of edges, other acts). Reads only."""
    log = list(w.log if log is None else log)
    made = ARC.consequence_kinds(w, act_of, log)
    cut = frozenset(a.id for a in act_of.values() if a.id not in made)
    rows = SB.read(log, act_of, bounds, cut)["executed"]
    ends = chain_ends(rows, min_depth)
    hist = Counter(k for aid in ends for k in made[aid])
    out = {"consequence_acts": len(made), "chain_ends": len(ends), "kinds": dict(sorted(hist.items()))}
    if null_seeds:
        out["null_chain_ends"] = [len(chain_ends(SB.edge_null(rows, s), min_depth)) for s in null_seeds]
    return out


def occasion_line(w, act_id: str) -> str:
    """`for: <occasion.source> <occasion.about>` -- the question the act answered, read from the Scene the act store
    keeps beside the act (`World.acts.scene_of`, B09.16), so a second driver on the same world, or a world with no
    driver, prints the same line. `for: (no scene)` for an act the store does not hold, or one released in no Scene
    (a hand-built act); `for: (no occasion)` for a Scene that carried no question. Reads only.

    NOT PRINTED HERE: the deciding term. It is `Act.decided` (B10.05), stamped by `decision/` where the Scene is
    packed and printed on the chain's per-act line (`lines`); this line stays the question alone."""
    sc = w.acts.scene_of(act_id)
    if sc is None:
        return "for: (no scene)"
    q = getattr(sc, "occasion", None)
    if q is None:
        return "for: (no occasion)"
    return f"for: {q.source} {q.about}".rstrip()


def render_for(w, act_ids) -> str:
    """One `occasion_line` per act, `<act id> | for: <source> <about>`, in the order given."""
    return "\n".join(f"{aid} | {occasion_line(w, aid)}" for aid in act_ids)


def render_chains(seed, min_depth: int, res: dict) -> str:
    """The reading as a two-line block."""
    kinds = ", ".join(f"{k}={n}" for k, n in res["kinds"].items()) or "(none)"
    nulls = res.get("null_chain_ends")
    null = (f" (edge null: mean {sum(nulls) / len(nulls):.1f}, range {min(nulls)}..{max(nulls)})") if nulls else ""
    return (f"chains seed={seed} min_depth={min_depth} consequence_acts={res['consequence_acts']} "
            f"chain_ends={res['chain_ends']}{null}\nkinds on the ends' consequence Events: {kinds}")


# ---------------------------------------------------------------------------------------------
# THE PROPAGATION READING (B02.16). Pure over `World`s; the module docstring defines it.
# ---------------------------------------------------------------------------------------------

#: Column 1's components, in print order: what is compared between the played and the null arm.
COMPONENTS = ("persons", "seat holds", "site conditions", "rungs", "stores", "stance rows",
              "pursuits", "convictions")

#: Column 1's tenure-change causes, in print order. `other` holds what none of the five names, so the
#: causes add to the tenure Events read.
TENURE_CAUSES = ("death", "term", "revocation", "claim", "conquest", "other")

#: The Event kinds that change who holds what. A reading of Events, so a change a verb makes without
#: one of these kinds is not here.
TENURE_EVENT_KINDS = ("tenure.opened", "tenure.closed", TERM_LAPSED, "succession.claimed")      # S-R01.motion.04: a matured duty term closes as `duty.lapsed`

#: The acts whose Events name their own cause, by verb row (`verb_table.yaml`). An act with another
#: verb is read `term` when its `tenure.closed` came later than the act (MATTER's maturing of a term it declared),
#: else `other`; an act-less `tenure.closed` is `term` too.
TENURE_CAUSE_OF_VERB = {"revoke": "revocation", "succeed": "claim", "seize": "conquest", "seize_place": "conquest"}

#: Column 3's terminal Event kinds: what happened to a person, a seat, a field, a matter, a telling or a body.
TERMINALS = (PERSON_DIED, *TERM_CLOSE_KINDS, "field.won", "field.lost", "matter.determined",
             "news.told", "body.changed")

#: The kinds a row may write and still be deposit-only (column 2): a document, a proposition, a claim.
DEPOSIT_KINDS = ("Record", "Proposition", "Claim")


def _act_of(w) -> dict:
    """`{Event id: Act}` rebuilt from the log through `attribution.causing_act`, the one owner of which act
    caused an Event; equals `SeasonDriver.act_of` on a played run (seed 0, two seasons: 1809 of 1809
    Events). A World holds no driver."""
    out = {}
    for e in w.log:
        a = causing_act(w, e)
        if a is not None:
            out[e.id] = a
    return out


def _executed(w, act_of: dict) -> dict:
    """`storybar.read`'s executed rows over `w`: every act not refused (`corpus_run.attempts`' rule, read
    over the ticks the world has run), with its `cross` antecedents cut the same way. One season bound
    stands for the whole run: no column here reads a season."""
    refused = SB.refusal_sets(w, max(w.tick, 0))[0]
    return SB.read(w.log, act_of, [0], refused)["executed"]


def _differing(a: dict, b: dict) -> int:
    """How many keys of the union of `a` and `b` read differently (absent counts as a value)."""
    gone = object()
    return sum(1 for k in a.keys() | b.keys() if a.get(k, gone) != b.get(k, gone))


def _projection(w) -> dict:
    """`{component: {key: value}}` for `COMPONENTS`: the state a person's choice can move. A reading of
    the stores the content hash folds; no rule. A stance row is keyed by its text and counted, so two
    equal rows are two entries."""
    stance, pursuits, convictions = Counter(), {}, {}
    for pid, p in w.persons.items():
        for row in p.stance:
            stance[(pid, repr(row))] += 1
        pursuits.update({(pid, k): v for k, v in p.pursuits.items()})
        convictions.update({(pid, k): v for k, v in p.conviction.items()})
    return {
        "persons": {pid: p.weight for pid, p in w.persons.items()},
        "seat holds": {(t.subject, t.object): True for t in w.tenures
                       if t.kind == "hold" and t.live and t.object in w.offices},
        "site conditions": {sid: s.condition for sid, s in w.sites.items()},
        "rungs": {rid: r.kind for rid, r in w.rungs.items()},
        "stores": {(rid, matter): n for rid, r in w.rungs.items() for matter, n in r.stores.items()},
        "stance rows": dict(stance),
        "pursuits": pursuits,
        "convictions": convictions,
    }


def tenure_changes_by_cause(w) -> dict:
    """`{cause: count}` over `TENURE_CAUSES`: the tenure Events (`TENURE_EVENT_KINDS`) in `w.log`, each read
    once. DEATH: a `tenure.closed` whose Events were written with a `person.died` (same `causes`, same
    tick, `corpus_run.death_key`: the gate's one write for a death, `loop/matter.py::_die` and the fold's kill). Else the act that
    caused it, by verb (`TENURE_CAUSE_OF_VERB`); else a `tenure.closed` is TERM when it came LATER than
    the act it names (MATTER's maturing of a declared term closes with `causes=[term.declared_by]`, the
    declaring act's id, so `_act_of` ties it to that act and only its tick tells it from a close the act
    made itself; with no act at all a `tenure.closed` is `term` too); else `other`."""
    died = {death_key(e) for e in w.log if e.kind == PERSON_DIED}
    act_of = _act_of(w)
    first_at = act_first_tick(w, w.log)
    out = {c: 0 for c in TENURE_CAUSES}
    for e in w.log:
        if e.kind not in TENURE_EVENT_KINDS:
            continue
        a = act_of.get(e.id)
        if e.kind == "tenure.closed" and death_key(e) in died:
            cause = "death"
        elif a is not None:
            cause = TENURE_CAUSE_OF_VERB.get(a.verb) or (
                "term" if e.kind in TERM_CLOSE_KINDS and e.emitted_at > first_at[a.id] else "other")
        else:
            cause = "term" if e.kind in TERM_CLOSE_KINDS else "other"
        out[cause] += 1
    return out


def moved_by_persons(w_played, w_null) -> dict:
    """COLUMN 1. `{name: count}`: for each of `COMPONENTS`, how many entries of the played world's
    state differ from the null world's (an entry in one and not the other differs), then
    `tenure.<cause>` for each of `TENURE_CAUSES`, the difference in tenure Events of that cause. Zero
    everywhere exactly when nothing a person did reached the state."""
    pa, pn = _projection(w_played), _projection(w_null)
    out = {c: _differing(pa[c], pn[c]) for c in COMPONENTS}
    ta, tn = tenure_changes_by_cause(w_played), tenure_changes_by_cause(w_null)
    out.update({f"tenure.{c}": abs(ta[c] - tn[c]) for c in TENURE_CAUSES})
    return out


def _is_deposit_only(row) -> bool:
    """A row whose `writes` are all documents, propositions or claims (never empty)."""
    return bool(row.writes) and all(x.split(".")[0] in DEPOSIT_KINDS for x in row.writes)


def answered_outside_writing(w, verb_table) -> int:
    """COLUMN 2. How many executed acts answered another person's act (a `cross` antecedent) by a verb that
    is not deposit-only or emission-only: not in `corpus_run.emits_and_writes_nothing(verb_table)`'s census
    and not a row whose only `writes` are a Record, a Proposition or a Claim (`DEPOSIT_KINDS`). An act
    whose verb has no row in `verb_table` counts: nothing says it only deposits."""
    silent = set(emits_and_writes_nothing(verb_table)) | {v for v, r in verb_table.items()
                                                          if _is_deposit_only(r)}
    rows = _executed(w, _act_of(w))
    return sum(1 for aid, r in rows.items() if r["cross"] and w.acts.get(aid).verb not in silent)


def terminals_answered(w) -> dict:
    """COLUMN 3. `{kind: (emitted, answered)}` for each of `TERMINALS`: the Events of that kind in the log
    and, of those, how many stand among the `causes` of an executed act by a person other than the one who
    caused the terminal (a terminal no act caused, as MATTER's, is another person's to every actor). Each
    terminal counts once however many acts cite it."""
    act_of = _act_of(w)
    executed = _executed(w, act_of)
    kind = {e.id: e.kind for e in w.log if e.kind in TERMINALS}
    cited = set()
    for e in w.log:
        a = act_of.get(e.id)
        if a is None or a.id not in executed:
            continue
        for c in e.causes:
            if c in kind and getattr(act_of.get(c), "actor", None) != a.actor:
                cited.add(c)
    emitted = Counter(kind.values())
    answered = Counter(kind[c] for c in cited)
    return {k: (emitted[k], answered[k]) for k in TERMINALS}


def nobody_acts(chooser):
    """`drive`'s `wrap_chooser` for the null arm: every person's scene is empty, whatever the chooser would
    have chosen. The season's MATTER and CALENDAR still run."""
    return lambda p, v, s, ask_budget: []


def propagation(base, seasons: int) -> dict:
    """THE READING over ONE built world `base`, never run itself: a played copy and a null copy
    (`nobody_acts`), each `seasons` seasons. Returns `{"moved", "outside_writing", "terminals",
    "null_terminals"}`: columns 1 to 3 of the played arm, and column 3 of the null arm beside it so a
    terminal MATTER emits in both reads against its own denominator."""
    arms = {}
    for name, wrap in (("played", None), ("null", nobody_acts)):
        w = SB.fork(base)
        arms[name] = SB.drive(w.world_seed, seasons, "off", world=w, wrap_chooser=wrap)[0]
    return {"moved": moved_by_persons(arms["played"], arms["null"]),
            "outside_writing": answered_outside_writing(arms["played"], VERB_TABLE),
            "terminals": terminals_answered(arms["played"]),
            "null_terminals": terminals_answered(arms["null"])}


def render_propagation(seed, seasons: int, cap, res: dict) -> str:
    """The three columns as text, one line per entry."""
    out = [f"propagation seed={seed} seasons={seasons} cap={cap} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}",
           "(1) moved by persons: entries of the played state that differ from the null arm's"]
    out += [f"    {k:<22} {n:>6}" for k, n in res["moved"].items()]
    out.append(f"(2) answered outside writing: {res['outside_writing']} executed cross-person answers "
               "by a verb that is not deposit-only or emission-only")
    out.append("(3) terminals answered: emitted / answered by another person's executed act   "
               "[null arm: emitted / answered]")
    for k, (n, a) in res["terminals"].items():
        nn, na = res["null_terminals"][k]
        out.append(f"    {k:<18} {n:>6} / {a:<6}   [{nn} / {na}]")
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# THE SEASON TELLING (v19 WORDS; WLD-007, WLD-013, WLD-034, SEAT-004, SEAT-009). Every season in turn, its largest events first, each in a sentence with what led to it
# and why its doer chose it. Reads the finished world and writes nothing.
# ---------------------------------------------------------------------------------------------

#: The kinds whose weight `telling.yaml`'s `capital` adds to where they fall on the seat of a land.
PROMPT_STEMS = ("ought", "stores", "held_by")
FALLS = ("rung.seized", "rung.razed", "place.surrendered", "field.won", "field.unopposed", "siege.pressed")
#: Of those, the ones by which the seat of a land changes hands or is destroyed: only these are said to be its fall.
TAKES = ("rung.seized", "rung.razed", "place.surrendered")


def _about_of(e) -> Optional[str]:
    """What an act-less Event concerns: the first thing it wrote, else the first it read."""
    if e.changes:
        return e.changes[0].subject
    return e.observed[0].subject if e.observed else None


def _seen_by(seen_index: dict, pid: str, ledger) -> tuple:
    """`pid`'s own sightings (`_seen_index`), built once a telling."""
    seen = seen_index.get(pid)
    if seen is None:
        seen = seen_index[pid] = _seen_index(ledger)
    return seen


def _claim_told(words, c, seen) -> str:
    """A held claim in words, with the hand its holder saw or was told of."""
    return words.claim(c.subject, c.predicate, c.value, deed_doer(c, seen) or "", c.touched)


def straw_lines(words, w, p, q, decided: list, ids: tuple, seen_index: Optional[dict] = None, verb: str = "") -> list:
    """v19 STRAWS: what an act decided by a last straw is told with -- the last thing heard and what it was piled on, from `Question.straws` and the actor's own ledger. `[]` where no straw decided it, or a claim is no longer held."""
    hit = next((s for s in q.straws if s[0] in ids), None)
    if p is None or hit is None or not ({"occasion:last_straw", "occasion:petition_refused"} & set(decided) or verb == "declare"):      # a war is told with its straw whatever else spoke for it
        return []
    seen = _seen_by({} if seen_index is None else seen_index, p.id, p.ledger)

    def told(claim_id):
        c = next((c for c in p.ledger if c.id == claim_id), None)
        return None if c is None else _claim_told(words, c, seen)
    last = told(hit[1])
    before = "a plea of theirs that was not granted" if hit[2] in w.records else told(hit[2])
    return [] if last is None or before is None else [f"after hearing that {last}", f"on top of {before}"]


def story(w, act_of: dict, names: Optional[dict] = None, t: Optional[Telling] = None, cards: Optional[dict] = None, unspoken: Optional[list] = None) -> list:
    """THE CHRONICLE: the lines of every season `w` has run. An ITEM is one act with its Events, or one Event no act caused. A season's items with a weight are told largest
    first (a fall at the seat of a land first of all), `per_season` of them; an item many others answered weighs more. Under each, what led to it (its prompt, two steps back,
    else what its doer had just learned or was after) and the term that decided the choice. `names` is `{person id: name}` of the dead; `unspoken` (a one-item list) counts the acts told that nothing spoke for."""
    t = telling() if t is None else t
    words = Words(w, t, names or {})
    cards = {c.id: c.text for c in tensions_data.deck()} if cards is None else cards
    seats = capitals()
    log = [e for e in w.log if e.kind != "claim.deposited"]
    order = {e.id: i for i, e in enumerate(log)}
    items, key_of = {}, {}
    for e in log:
        a = act_of.get(e.id)
        key = a.id if a is not None else e.id
        items.setdefault(key, (a, []))[1].append(e)
        key_of[e.id] = key

    def fall_at(e) -> Optional[str]:
        a = act_of.get(e.id)                        # an act's own subject: a seizure writes the holding, not the town
        where = subject_of(a) if a is not None else _about_of(e)
        return where if e.kind in FALLS and where in seats else None

    def weight(e) -> int:
        return t.weights.get(e.kind, 0) + (t.weights["capital"] if fall_at(e) else 0)

    head = {k: max(evs, key=weight) for k, (_a, evs) in items.items()}

    by_id = {e.id: e for e in log}

    def prompt_of(k) -> tuple:
        """`(item key, the prompting Event or None)`: an act's prompt is an Event's id or an act's; an Event no act caused cites its first cause, but a card none (the draw chains
        one card to the last at its place, which did not cause it)."""
        a, evs = items[k]
        p = a.prompt if a is not None else None if evs[0].kind == "card.drawn" else next((c for c in evs[0].causes if c in key_of), None)
        return key_of.get(p, p), by_id.get(p)

    def prompt_of_item(k) -> Optional[str]:
        p = prompt_of(k)[0]
        return p if p in items and p != k else None

    answered = Counter(p for p in map(prompt_of_item, items) if p is not None)
    seen_index: dict = {}

    def sentence(k, e=None) -> str:
        a, _evs = items[k]
        e = e or head[k]                    # a cause is told by the Event that prompted, not by the largest thing its act did
        if a is not None:
            where = words.where(a.actor, e.emitted_at)
        else:
            about = _about_of(e)
            where = words.place(about) if about in w.rungs else words.where(about, e.emitted_at) if about else ""
        if e.kind == "card.drawn" and e.observed:
            card = str(e.observed[0].predicate).partition(":")[2]
            return f"At {words.name(e.observed[0].subject)}, {cards.get(card) or 'something befell the place'}"
        if e.kind in (STRIFE_TOLD, STRIFE_CONFIDED):
            return words.card(e)
        if a is not None:
            text = words.act(a, e.kind, e.changes[0].subject if e.changes else None, tuple(c.subject for c in e.changes))
            if e.kind in ("field.won", "field.lost") and (foe := words.foe(a, e)):
                text += f" against {foe}"
        else:
            text = words.fact(e.kind, "", words.name(_about_of(e)) if _about_of(e) else "", "")
            store = next((o for o in e.observed if str(o.predicate).startswith("stores:")), None)
            if e.kind == "stores.changed" and store is not None:
                text = f"{words.name(store.subject)} had {store.value} measures of {str(store.predicate)[7:].replace('_', ' ')} in store"
        there = a is not None and subject_of(a) in w.rungs and e.kind not in ("march.declared", "travel.set_out")      # what was done was done to a place
        if where and where not in text and not there:
            text += f", {'from' if e.kind in ('march.declared', 'travel.set_out') else 'at'} {where}"
        fallen = fall_at(e)
        if fallen and e.kind in TAKES:
            text += f" ({seats[fallen]}: a capital has fallen)"
        return text[:1].upper() + text[1:]

    def cause(k, p, e) -> str:
        """The Event that prompted `k`, as its cause. A change in a store is told only as the want it answered; the figure in store says nothing of why."""
        a = items[k][0]
        if (e or head[p]).kind != "stores.changed":
            return sentence(p, e)
        place = words.name(_about_of(e or head[p]))
        if a is None:
            return ""
        if a.verb == "riot":
            return f"the people of {place} were hungry"
        return f"{place} was in want" if a.verb == "petition" else ""

    def led_by(k) -> list:
        a = items[k][0]
        q = None if a is None or not a.decided else getattr(w.acts.scene_of(a.id), "occasion", None)
        if q is not None and (straw := straw_lines(words, w, w.persons.get(a.actor), q, a.decided.split("+"), (subject_of(a), (a.payload or {}).get("rise")), seen_index, a.verb)):
            return straw
        out, seen, at = [], {k}, k
        while len(out) < 2:
            p, e = prompt_of(at)
            if p is None or p not in items or p in seen:
                break
            if (e or head[p]).kind == head[k].kind and _about_of(e or head[p]) == _about_of(head[k]) and getattr(items[p][0], "actor", None) == getattr(items[k][0], "actor", None):     # a thing is not its own cause
                seen.add(p)
                at = p
                continue
            said = cause(at, p, e)
            if not said:
                break
            out.append(said)
            seen.add(p)
            at = p
        if out:
            return [("what led to it: " if i == 0 else "and before that: ") + s for i, s in enumerate(dict.fromkeys(out))]
        a = items[k][0]
        sc = None if a is None else w.acts.scene_of(a.id)
        q = getattr(sc, "occasion", None)
        if q is None or subject_of(a) not in q.asked_about():     # formed on a standing matter stamped on the question, which the question did not cause
            return []
        if q.source == "claim_landed":
            ledger = getattr(w.persons.get(a.actor), "ledger", ())
            c = next((c for c in ledger if c.id == q.about), None)
            if c is None or (str(c.predicate) not in t.sentences and str(c.predicate).partition(":")[0] not in PROMPT_STEMS):
                return []       # a claim that only says a thing exists, or was seen, prompts nothing a reader can follow
            return [f"after hearing that {_claim_told(words, c, _seen_by(seen_index, a.actor, ledger))}"]
        if q.source == "need" and q.about in w.propositions:
            return [f"in pursuit of {words.proposition(q.about)}"]
        return []

    def why(k, led: list) -> str:
        a = items[k][0]
        if head[k].kind.startswith("field."):       # why he marched is no reason why he won or lost
            return ""
        said = []
        for label in (a.decided.split("+") if a is not None and a.decided else []):
            term, _, name = label.partition(":")
            if term == "occasion":
                if not led:                         # said only where no line above has said what led to it
                    said.append(t.occasions[name] + (words.quarrel(a, head[k].emitted_at) if name == "field" else ""))
            elif term == "pursuit" and name:
                said.append(t.pursuits[name])
            elif term == "stance" and name:
                said.append(t.feelings[name])
            elif name and (by_what := {"fear": t.fears, "duty": t.owings, "respect": t.respects}.get(term)) is not None:
                said.append(by_what[name])
            elif term in t.reasons:
                said.append(t.reasons[term])
        return ("because " + ", and because ".join(said)) if said else ""

    n = len(SEASONS_OF_YEAR)
    out: list = []
    unspoken = [0] if unspoken is None else unspoken
    for season in sorted({e.emitted_at for e in head.values()}):
        here = [k for k in items if head[k].emitted_at == season and weight(head[k]) > 0]
        rank = {k: (not fall_at(head[k]), -(weight(head[k]) + 5 * min(answered[k], 5)), order[items[k][1][0].id]) for k in here}
        chosen = sorted(here, key=rank.get)[:t.per_season]
        chosen.sort(key=lambda k: (not fall_at(head[k]), order[items[k][1][0].id]))
        out.append(f"{str(SEASONS_OF_YEAR[season % n]).title()} of year {season // n}")
        told: dict = {}
        for k in chosen:
            text = sentence(k)
            if text in told:
                told[text][1] += 1
                continue
            led = led_by(k)
            reason = why(k, led)
            if items[k][0] is not None and not items[k][0].decided:
                unspoken[0] += 1
            told[text] = [[*led, *([reason] if reason else [])], 1]
        for text, (under, times) in told.items():
            out.append(f"  {text}{'' if times == 1 else f' ({times} times)'}.")
            out += [f"      {line}." for line in under]
        if not told:
            out.append("  Nothing of note happened.")
    return out


# ---------------------------------------------------------------------------------------------
# CLI.
# ---------------------------------------------------------------------------------------------

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--arm", choices=SB.ARMS, default="off",
                    help=f"forcing arm; built: {', '.join(SB.ARMS)}")
    ap.add_argument("--cap", type=int, default=None,
                    help="build_realm's cast cap; omitted = build_realm's own None, the full realm")
    ap.add_argument("--all-acts", action="store_true",
                    help="pick the deepest chain over EVERY act, as before CR-68; without it the pick "
                         "runs over consequence acts only (arc.consequence_acts: an Event the act "
                         "caused carries a Receipt writing a (kind, field) of ARC_SELF or ARC_WORLD; "
                         "the other acts and every edge into one are cut, depth recomputed)")
    ap.add_argument("--chains", action="store_true",
                    help="after the render, print the story reading (CR-69): the count of consequence chain "
                         "ends of cross-person depth at least --min-depth and a histogram of the Event kinds "
                         "that made them consequence acts; a reading, no bar")
    ap.add_argument("--min-depth", type=int, default=None,
                    help="REQUIRED with --chains, no default: the least cross-person depth of a chain end counted")
    ap.add_argument("--propagation", action="store_true",
                    help="print the propagation reading INSTEAD of the chain: how far the played world's state "
                         "differs from the same built world where nobody acts (three columns: entries moved by "
                         "persons, executed answers outside writing, terminal Events answered); a reading, no bar")
    ap.add_argument("--pick", choices=("close", "depth"), default=None,
                    help="the chain's END: `close` (default) an act whose own Event writes a closing cell, the rarest kind first (the depth rule "
                         "where none did, and the header says so); `depth` the act of greatest cross-person depth, as before B36.06")
    ap.add_argument("--focus", metavar="PID", default=None,
                    help="no default: tell only the acts PID's own ledger holds a claim of (queries/person_q.py::account), each line tagged "
                         "saw / inferred / told by how the claim came to be held")
    ap.add_argument("--trace", action="store_true",
                    help="print one chain of acts as a trace (kinds, rolls, ids) instead of the telling; --pick, --all-acts, --chains and --focus each imply it")
    args = ap.parse_args(argv)
    if args.chains and args.min_depth is None:
        ap.error("--chains requires --min-depth (no default)")
    if args.propagation and (args.chains or args.all_acts):
        ap.error("--propagation prints its own reading; it takes neither --chains nor --all-acts")
    if args.propagation:
        base = build_realm(args.seed, args.cap)
        print(render_propagation(args.seed, args.seasons, args.cap, propagation(base, args.seasons)))
        return 0

    trace = args.trace or args.pick is not None or args.all_acts or args.chains or args.focus is not None
    args.pick = args.pick or "close"
    season_lines: list = []                      # `--focus`: one reading per season, taken as each ends in the one run (`focus_season_lines`)
    names: dict = {}                             # everyone the run saw, the dead with them: the cast as built, then each season's
    if not trace:
        names.update({pid: p.name for pid, p in build_realm(args.seed, args.cap).persons.items() if p.name})

    def season_end(w_, _summary, _n) -> None:
        names.update({pid: p.name for pid, p in w_.persons.items() if p.name})
        if args.focus is not None:
            season_lines.extend(focus_season_lines(w_, args.focus, w_.tick))

    w, d, bounds = SB.drive(args.seed, args.seasons, args.arm, args.cap, on_season=season_end)
    if not trace:
        print(f"chronicle seed={args.seed} seasons={args.seasons} arm={args.arm} cap={args.cap} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')}")
        print("\n".join(story(w, d.act_of, names)))
        return 0
    consequence = ARC.consequence_acts(w, d.act_of)
    cut = None
    if not args.all_acts:
        cut = frozenset(a for a in {a.id for a in d.act_of.values()} if a not in consequence)
    tags = None
    if args.focus is not None:
        if args.focus not in w.persons:
            ap.error(f"--focus {args.focus!r} is no person of this world")
        tags = focus_tags(w.log, d.act_of, account(w.persons[args.focus], since=(0, 0)))
        unheld = frozenset({a.id for a in d.act_of.values()} - set(tags))
        cut = unheld if cut is None else cut | unheld
    res = SB.read(w.log, d.act_of, bounds, cut)
    rows = res["acts"] if args.all_acts and args.focus is None else res["executed"]
    picked = "depth"
    if args.pick == "close":
        closed = closed_by(w)
        ends = closing_ends(rows, w.log, d.act_of, closed)
        picked = "close" if ends else "depth(no-act-closed-anything)"
        chain = closing_chain(rows, w.log, d.act_of, closed, ends)
    else:
        chain = deepest_chain(rows)
    head = (f"chronicle seed={args.seed} seasons={args.seasons} arm={args.arm} cap={args.cap} "
            f"acts={len(res['acts'])} depth={len(chain)} PYTHONHASHSEED={os.environ.get('PYTHONHASHSEED')} "
            f"pick={picked} consequence_acts={len(consequence)}" + ("" if args.focus is None else f" focus={args.focus}"))
    print(head)
    print("\n".join(season_lines), end="\n" if season_lines else "")
    if not rows and res["acts"] and args.focus is not None:
        print(f"no act of the chosen set is one {args.focus} holds a claim of")
    elif not rows and res["acts"]:
        print("no consequence act in the log; --all-acts renders over every act")
    else:
        print(render(w.log, d.act_of, rows, w.persons, w.acts, getattr(w, "propositions", None), chain, tags, tell(w, d.act_of, chain, args.focus)))
    if args.chains:
        if chain:                       # B09.16: what each act of the printed chain was for, read off the act store
            print(render_for(w, chain))
        print(render_chains(args.seed, args.min_depth,
                            consequence_chains(w, d.act_of, bounds, args.min_depth, null_seeds=EDGE_NULL_SEEDS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
