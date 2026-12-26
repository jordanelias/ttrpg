"""EVERY CASE, EXECUTED — not graded, and not merely attempted.

`run_cases.py` GRADES the corpus: it reads each case's prose `need` rows, looks up the authored
declaration naming which verb / hole / probe answers each one, and reports DECLARED-PRESENT / DEGRADED /
BLOCKED / NOT-ASSESSED. That is a judgement about whether the engine COULD support a character.

This RUNS them. Jordan asked for it, 2026-09-02: *"shouldn't we consider running all NPCs and all
arcs in our test runs? a larger surface introduces more complexity, but given our goals, what
solves one may solve another while providing more pushback as to whether something is the RIGHT
solve."* It is `CLAUDE.md` §0.1's *"targeted-green is not validation"* at corpus scale.

⚠ REV 2. THE FIRST VERSION MEASURED A QUANTITY ITS OWN FIXTURE HAD ALREADY FIXED, and its
adversarial pass overturned the headline. Three defects, all of them the same shape — an instrument
that could only return the answer it returned:

  1. **IT COUNTED ATTEMPTS AND CALLED THEM EXECUTIONS.** It read `driver.resolved`, and
     `self.resolved.append(a)` is the FIRST statement of `_fold` — before `_eligible`, before the
     `requires` predicate, before the wrote-nothing refusal. `shape.py` says so in terms: *"record
     which acts REACHED RESOLVE"*. Every "verb that executed" was a verb that was tried. Execution
     is now read from the EVENT LOG through Part E's own `emits:` / `emits_on_refusal:` columns,
     which is the design's own statement of what success looks like.
  2. **EVERY WORLD WAS THE SAME WORLD PERSON-SIDE.** It hung persons, the Proposition, the
     convictions and the sites all on `chain[0]`, so `scale` varied only the count of rungs ABOVE
     the actors — and `View.__slots__` is `(holder, claim_ids, question)` with `__getattr__`
     raising, so L2 closes the only channel by which a rung could reach a verb choice. *"One verb
     set across three worlds"* was therefore entailed by a ruled refusal plus an identical fixture,
     before anything ran. That is not a finding about the ladder.
  3. **A PERSON IS ALSO A RUNG AND THIS FIXTURE FORGOT IT.** `tiny_world` gives every person a
     `person`-kind Rung under the same id; `build_at` did not, so `_req_move`'s `w.rungs.get(
     a.actor)` was `None` and `move` was refused in every world in the corpus — while being
     reported as one of the seven verbs that "executed".

⚠ AND `scale` IS NOT THE CORPUS'S ONLY STRUCTURED FIELD, WHICH IS WHAT MADE REV 1's CEILING
ARGUMENT WRONG IN THE REVERSE DIRECTION. `temporal` is a mapping with declared sub-keys and **57 of
143 cases carry an integer `temporal.span_seasons`** (1..16), which rev 1 ignored while hardcoding
2, and which is read here. So the number of distinct worlds is a property of what the BUILDER reads, never a ceiling the corpus imposes.

⚠ AN UNREPRESENTABLE SCALE STILL REFUSES rather than being folded onto the nearest rung: §42.2's
polarity rule sends zero evidence to the verdict AGAINST the thing measured, and mapping `faction`
onto `settlement` would manufacture a pass for the largest single block of the corpus.
"""
from __future__ import annotations
import argparse
import copy
import dataclasses
import random
import re
import string
import sys
import time
from collections import Counter, defaultdict
from typing import Optional

from .. import decision
from ..data import cast as cast_data
from ..data.fixtures import DEFAULT_FIXTURES, SITE_ENDOWMENT
from ..data.matrix import MATRIX, Step, WriteClass
# `CONVICTIONS` dropped 2026-09-16: `seed_pursuits` moved to `run_cases.py`, which is its
# single owner, and nothing here reads the roster any more.
from ..data.rosters import APPROACH_KINDS, GRADED_TASKS, PURSUIT_AXES, RUNG_KINDS, SITE_KINDS, refuse_a_titled_post_off_its_rung, roster
from ..data.pursuits import pursuit as _pursuit
from ..data.verbs import EVENT_KINDS, REFUSAL_KINDS, VERB_TABLE, align, celled_verbs
from ..decision import make_chooser
from ..decision.sheet import take_ranked
from ..gaps import Forbidden, InstrumentDefect, NoProducer, ShapeGap, Unowned, Unspecified
from ..loop.driver import SeasonDriver, mint_token, resolvable_verbs
from ..loop.effects import EFFECTS
from ..queries.world_q import RESIDE_KIND, questions_for
from ..queries.person_q import COMPLIANCE_DEFERRED
from ..state.carriers import (Act, Event, Office, Person, Proposition, Receipt, Record, Rung, Site, Tenure,
                              generated_attributes)
from ..state.attribution import actor_of, causing_act
from ..loop.matter import TERM_CLOSE_KINDS
from ..state.gate import PERSON_DIED, TENURE_CLOSED
from ..state.ids import H, ROOT, draw_factory
from ..state.world import World
from . import probes as P
from ..boot.chooser import dispatching_chooser, seat_space, take_reversed
from . import run_cases as R
from ..boot.realm import _check_office, _exercise_docs, _rescales_once, build_realm, seat_cohorts, seed_pursuits, wants_of  # moved to `boot/` (B03c.01): the builder reads them too
RESCALES = _rescales_once()   # the one dict the builder reads, read here at import as before the move

# `CLAUDE.md` §0.1 pt 5 / `G1`: declared here with its reason, not a bare literal in a body.
# [JUSTIFIED: an INSTRUMENT BUDGET, not a rule of the game -- no design document names a season cap. `W6`'s flood is the measurement it is fitted to: the corpus's longest `span_seasons` is 16, and running those costs more than the grading they buy. Lowering it truncates long cases; raising it changes no verdict this instrument reports]
MAX_SEASONS = 6          # the corpus asks for up to 16; the flood (`W6`) makes that unaffordable
DEFAULT_SEASONS = 2      # for the 86 cases whose `span_seasons` is prose ("ongoing")


def apply_rescale(case: dict) -> dict:
    """The case as the overlay re-authors it. Returns a copy; the corpus object is untouched."""
    sc = RESCALES.get(str(case.get("id")))
    if not sc:
        return case
    c = dict(case)
    c["scale"] = sc.get("is", case.get("scale"))
    if sc.get("office"):
        c["office"] = sc["office"]
    return c


# `17`: THE ONE `role` VALUE THE READER BRANCHES ON. `PLAN.md` §W28: *"~44 of 97 ARC cases name a
# player, a PC or the party in `who_acts`, and those become `WAITS-ON-PLAYER` rather than a
# failure"* -- an entry the engine does not supply and does not seat. Every other `role` is free
# text the author writes and nothing reads, so this is a TERM, not a closed set: a typo of it
# (`waits on player`) seats a person, which is why the comparison folds case and why an author
# reads `seating`'s output before trusting a cast.
WAITS_ON_PLAYER = "WAITS-ON-PLAYER"

# The three people every world has when a case's `cast:` names fewer. `build_at` seated exactly
# these before `17`, and a cast that names one protagonist has not said the world holds ONE person
# -- so the floor stays anonymous until an author names more (`seat_ids`).
ANONYMOUS_SEATS = ("p_a", "p_b", "p_c")


def _waits_on_player(entry: dict) -> bool:
    return str(entry.get("role") or "").strip().upper() == WAITS_ON_PLAYER


def _partition_cast(entries: list) -> tuple:
    """`(seated, waiting)` over one `cast:` list: the ONE place that says which entries become people.
    `seating` reads a case's overlay through it and `_check_cast` validates a file's list through it,
    so load and build cannot disagree about who is seated."""
    return ([e for e in entries if not _waits_on_player(e)],
            [e for e in entries if _waits_on_player(e)])


def cast_overlay() -> dict:
    """`W28-cast`. The corpus's per-case `cast:` authoring, `{case_id: [entry, ...]}` — an OVERLAY,
    read the SAME way `rescales()` reads `scale:`/`office:` and for the identical reason: 27 of the
    46 NPC-lane cases are CHAIN-sourced (`cases/chain/NPC1..3.yaml`), a predecessor proposal's
    committed evidence this repo reads and does not own, so a `cast:` block is never written into
    those files in place. `cases/exercises/*.yaml` is the established overlay directory (its own
    header: *"ONE OVERLAY MECHANISM, NOT TWO"*) — this reads a THIRD top-level key from the SAME
    per-case files `rescales()` already reads `scale:`/`office:` from, rather than inventing a
    second directory or a second per-case file convention.

    ⚠ EACH ENTRY IS `{who, role, capability?, office?, ought?}` (`TEMPLATE_CAST_KEYS`, the closed set).
    `who` names a cast member — the case's own PROTAGONIST is its `name:` field, never retyped
    independently (a second copy of a fact the case already owns is the hazard `CLAUDE.md` §0.05
    cl.3 names); another entry is a person the case's own `who_acts`/`one_line` names. `role`
    is free text with ONE term the code branches on, `WAITS_ON_PLAYER`: an entry carrying it names
    a player the engine does not supply and is NOT seated as an actor (`seating`). `capability` is
    present only where the case's OWN text grounds a number — absent is the honest reading
    (§42.2's polarity rule), never a placeholder zero standing in for one.

    ⚠ `office:` AND `ought:` ARE AUTHOR-WRITTEN STRUCTURED FIELDS (position `17-cast`), EACH ROUTED
    THROUGH AN OWNER THAT ALREADY EXISTS, NEITHER READ OFF PROSE (the W10 router's failure):
      * `office: {post, why, body | faction, remit?}` is the SAME block a `scale:` overlay's
        `office:` carries and is checked by the SAME `_check_office`; `build_at` seats it through
        `_seat_office`, the one constructor of an overlay's office. Its `why:` is the derivation,
        which is what makes it authoring rather than invention.
      * `ought: {about, predicate}` is ONE OUGHT Proposition for that entry. `about` is the exact
        `who` of ANOTHER SEATED entry (a person, so Q4's referent is a person), `predicate` the
        author's words. It replaces, for that entry only, the rotation default `build_at` writes
        for every seat — same Proposition id, same `commit` edge — so `world_q.ambitions(w, p)`
        finds it with no new reader.
    ⚠ `knows:` IS REFUSED BY NAME, NOT SEATED (B39.11 struck it from `CORE_case`: what a person knows at the start is a `setup: prehistory:` act,
    folded through the real RESOLVE and WITNESS, `fold_prehistory`). An initial Claim is a `Claim(...)` construction and
    no world builder here has one: the only sites are `loop/witness.py`'s five event-driven deposits
    and `probes.py`'s hand-built fixtures. Adding a sixth in `build_at` is a Layer-1 question
    (`AX-7` limits the sites, and a seeded belief is a deposit nobody witnessed), which this
    position stopped on rather than answering. A field that parses and then reads nothing would be
    the silent no-op that makes an author believe a belief was seated.

    ⚠ A MALFORMED ENTRY REFUSES AT LOAD (a world is never built from it), by `_check_cast`: not a
    mapping, no `who`, a key outside `TEMPLATE_CAST_KEYS`, a bad `office:` (`_check_office`'s own errors), an
    `ought:` that is not exactly `{about, predicate}` or whose `about` names no OTHER seated entry
    (or names two), a `capability:` that is not a mapping, names a key no skill row defines
    (`cast.capabilities_of`), or carries a magnitude that is not a whole number, a WAITS-ON-PLAYER entry carrying
    an `office:`/`ought:` or the KEY `capability:` at all, even empty (never seated, so the field
    would read nothing), or more seated entries than `string.ascii_lowercase` can name (`seat_ids`).
    A FILE refuses at load too: a `cast:` with no non-empty string `case:` (blank, missing or
    misspelled), and a `case:` that another file's `cast:` already claimed.

    ⚠ COUNT THIS WITH THIS FUNCTION, NEVER WITH A GREP OVER THE CASE FILES. The historical GAP this
    position's own plan entry names in terms: an antagonist once re-derived a corpus count by
    grepping raw YAML and got it wrong, because `run_cases.load_cases` is what actually parses
    the chain's files and a grep sees none of that parsing. `len(cast_overlay())` (or `len(CAST)`) is the harness's own count; a
    `grep -c 'who:' cases/**/*.yaml` is not, and will over- or under-count the moment a comment or
    an unrelated `who:`-shaped string appears in a file this function does not read as one."""
    out: dict = {}
    files_of: dict = {}                   # case id -> the file that authored its cast
    for f, doc in _exercise_docs():
        if "cast" not in doc:
            continue
        # REFUSED, NOT SKIPPED (the two ways an overlay used to vanish): a file carrying `cast:`
        # whose `case:` is blank, missing or misspelled was dropped without a sound, so the case it
        # was written for seated the three anonymous people; and two files naming one `case:` let
        # the LAST silently replace the first. `rescales()` keeps its own `case:` filter -- its
        # files are `scale:` files, and a file with no `cast:` has no cast to lose.
        case = doc.get("case")
        if not isinstance(case, str) or not case.strip():
            raise SystemExit(f"{f.name}: carries a `cast:` but no non-empty string `case:` "
                             f"(found {case!r}) -- the cast would be dropped without a sound")
        if case in files_of:
            raise SystemExit(f"{f.name}: `case: {case}` is already the case of "
                             f"{files_of[case]}'s `cast:` -- the later file would silently "
                             "replace the earlier one")
        files_of[case] = f.name
        entries = doc["cast"]
        # REFUSED, NOT SKIPPED: a `cast:` that is a mapping (or a block missing its `- `, or empty)
        # used to fall through the `isinstance(list)` filter and be dropped without a sound, so the
        # case seated the three anonymous people its author had written a cast to replace.
        if not isinstance(entries, list):
            raise SystemExit(f"{f.name}: `cast:` is a {type(entries).__name__}, not a list of "
                             "entries -- a mapping, or a block missing its `- `, would be dropped "
                             "without a sound")
        _check_cast(f.name, entries)
        out[case] = entries
    return out


# `17-cast`: THE KEYS A `cast:` ENTRY MAY CARRY. Closed on purpose: an entry key nothing reads is an
# author's belief that something was seated, so an unknown key refuses (`_check_cast`).
# B39.11: the closed set is ONE tuple and each of the two places a cast is written reads the part of it its builder reads. The top-level
# `cast:` seats the template's people (`build_at`, which reads `role` and `ought`); a `setup: cast:` entry is a DELTA on a person a world
# already holds (`apply_setup`, which reads `pursuits` and `holds`). A key outside the scope's own part refuses at load: a field that
# parses and reads nothing is an author believing something was seated.
TEMPLATE_CAST_KEYS = ("who", "role", "capability", "office", "ought")
SETUP_CAST_KEYS = ("who", "capability", "pursuits", "office", "holds")
OUGHT_KEYS = ("about", "predicate")


def _referent(seated: list, entry: dict) -> int:
    """The index in `seated` of the OTHER entry `entry["ought"]["about"]` names -- by exact `who`,
    never by token. `seated`, not the whole cast: a WAITS-ON-PLAYER entry is nobody the engine
    seats, so an OUGHT about one would be about nobody. Raises `LookupError` unless exactly one
    OTHER seated entry carries that name (`e is not entry` is what makes an OUGHT about oneself
    refuse, as the rotation default has always guaranteed -- `build_at`'s own comment).

    [ASSUMPTION: an `ought:` names ANOTHER PERSON by the exact `who` the author typed, never a
    rung, a faction or oneself -- basis: Q4's referent is `(prop.subject,)`, and a PERSON subject is
    the half `build_at`'s 2026-09-13 measurement found load-bearing (443 -> 638 acts, 168 naming
    another person); a rung subject is the old control, and no id exists for an authored person
    until it is seated, so the name is the only key]"""
    who = str(entry["ought"]["about"]).strip()
    hits = [n for n, e in enumerate(seated) if e is not entry and str(e["who"]).strip() == who]
    if len(hits) != 1:
        raise LookupError(f"names {len(hits)} other seated entries ({who!r})")
    return hits[0]


def _check_capability(where: str, who: str, e: dict) -> None:
    """A SEATED entry's `capability:`, validated AT LOAD. `build_at` copies it onto the person, and
    its one reader, `seam/wrappers/sigma.py::_capability`, asks `Person.capability[<the verb's skill>]`
    and nothing else -- `int()`-ed into a dice pool, halved into an opposed obstacle. So a key no
    definition row carries is NEVER READ, and a magnitude that is not a whole number is truncated
    (`2.5` -> 2) or raises at the first roll; both used to land silently, because `build_at` only
    tests `isinstance(cap, dict) and cap`. `data/cast.py::capabilities_of` is the owner of which keys
    and values a cast row's skill scores may be (a key must be a skill `descriptors.CAPABILITIES`
    defines, a value a whole number on that row's scale) -- so this asks it and keeps no list of its
    own. `{}` is the person's own default and is allowed: it seats
    nothing and does not claim to. (A WAITS-ON-PLAYER entry is refused for carrying the KEY at all,
    by `_check_cast`, before this runs.)"""
    if "capability" not in e:
        return
    cap = e["capability"]
    if not isinstance(cap, dict):
        raise SystemExit(f"{where}: cast entry {who!r}: `capability:` is a {type(cap).__name__}, "
                         f"not a mapping of capability key -> whole number -- {cap!r}")
    # B04.09: the keys and the magnitudes are checked by `cast.capabilities_of`, the one reader of a cast row's authored
    # skill scores (a key must be a DEFINED skill, `descriptors.CAPABILITIES`; a value a whole number on that row's scale).
    try:
        cast_data.capabilities_of({"id": who, "capabilities": cap})
    except ShapeGap as gap:
        raise SystemExit(f"{where}: cast entry {who!r}: `capability:` {gap.what}") from None


def _check_pursuits(where: str, who: str, e: dict) -> None:
    """A `setup: cast:` entry's `pursuits:`, validated AT LOAD: a non-empty mapping of pursuit name -> weight above 0 and at most 1. A name is
    checked by `data/pursuits.py::pursuit`, the one owner of what a pursuit is (the roster `Person.pursuits` is keyed on), so an off-roster key
    refuses by name here and never reaches `apply_setup`. Absent is no delta; an empty mapping refuses (it would read nothing)."""
    if "pursuits" not in e:
        return
    ps = e["pursuits"]
    if not isinstance(ps, dict) or not ps:
        raise SystemExit(f"{where}: cast entry {who!r}: `pursuits:` is a non-empty mapping of pursuit name -> weight -- {ps!r}")
    for name, weight in ps.items():
        try:
            _pursuit(str(name))
        except Unspecified as gap:
            raise SystemExit(f"{where}: cast entry {who!r}: `pursuits:` names {name!r}, which is not a pursuit -- {gap.what}") from None
        if isinstance(weight, bool) or not isinstance(weight, (int, float)) or not 0 < weight <= 1:
            raise SystemExit(f"{where}: cast entry {who!r}: `pursuits:` weights {name!r} at {weight!r}, not a number above 0 and at most 1")


def _check_cast(where: str, entries: list, setup: bool = False) -> None:
    """A case's `cast:` list, validated AT LOAD, so a malformed entry never reaches a world.
    `setup=True` is a `setup: cast:` delta (B39.11): the keys are `SETUP_CAST_KEYS`, an entry names ONE person once, and `ought:`/`role:`
    are refused (they are the template's: nothing a delta applies reads them); the top-level `cast:` is `TEMPLATE_CAST_KEYS`, which refuses
    `pursuits:` and `holds:` for the same reason.
    `office:` goes through `_check_office` -- the validator IS the constructor's own rules (that
    function's comment), not a second copy -- and `ought:` through `_referent`, the resolver
    `build_at` seats from, so load and build cannot disagree about whom an OUGHT is about.
    `capability:` goes through `_check_capability`, which asks `cast.capabilities_of` what a key may be.
    An `ought.predicate` is a LABEL: nothing reads it (`H-185`), and it is validated only as
    non-empty text."""
    for e in entries:
        if not isinstance(e, dict) or not str(e.get("who") or "").strip():
            raise SystemExit(f"{where}: a `cast:` entry with no `who:` -- {e!r}")
    seated, _waiting = _partition_cast(entries)
    if setup:
        names = [str(e["who"]).strip() for e in entries]
        if len(set(names)) != len(names):
            raise SystemExit(f"{where}: a `setup: cast:` names {sorted(n for n in set(names) if names.count(n) > 1)} twice -- one delta a person")
    elif len(seated) > len(string.ascii_lowercase):
        raise SystemExit(f"{where}: more seated `cast:` entries than the "
                         f"{len(string.ascii_lowercase)} seat ids `seat_ids` can name")
    for e in entries:
        who = str(e["who"]).strip()
        if "knows" in e:
            raise SystemExit(f"{where}: cast entry {who!r} carries `knows:`, which no builder seats "
                             "-- an initial Claim is a new `Claim` construction site (AX-7), a "
                             "Layer-1 question position `17-cast` stopped on; what a person knows at the start is a "
                             "`setup: prehistory:` act, folded through RESOLVE and WITNESS (B39.11, struck from `CORE_case`)")
        allowed = SETUP_CAST_KEYS if setup else TEMPLATE_CAST_KEYS
        extra = sorted(set(e) - set(allowed))
        if extra:
            raise SystemExit(f"{where}: cast entry {who!r} has keys nothing reads: {extra} "
                             f"(the closed set is {list(allowed)})")
        # `capability` by KEY PRESENCE, not truthiness: an empty one (`{}`) on an entry nobody seats
        # is still an author believing something was seated, and `{}` passed the old test
        if _waits_on_player(e) and (e.get("office") or e.get("ought") or "capability" in e):
            raise SystemExit(f"{where}: cast entry {who!r} is WAITS-ON-PLAYER, so it is never "
                             "seated, and an `office:`/`ought:`/`capability:` on it would read "
                             "nothing")
        _check_capability(where, who, e)
        _check_pursuits(where, who, e)
        _check_office(f"{where}, cast entry {who!r}", e.get("office"))
        holds = e.get("holds")
        if "holds" in e and (not isinstance(holds, list) or not holds or not all(isinstance(h, str) and h.strip() for h in holds)):
            raise SystemExit(f"{where}: cast entry {who!r}: `holds:` is a non-empty list of record ids declared under `records:` -- {holds!r}")
        ought = e.get("ought")
        if ought is None:
            continue
        if (not isinstance(ought, dict) or set(ought) != set(OUGHT_KEYS)
                or not all(str(ought[k] or "").strip() for k in OUGHT_KEYS)):
            raise SystemExit(f"{where}: cast entry {who!r}: an `ought:` is exactly "
                             f"{{{', '.join(OUGHT_KEYS)}}}, both non-empty -- {ought!r}")
        try:
            _referent(seated, e)
        except LookupError as err:
            raise SystemExit(f"{where}: cast entry {who!r}: `ought.about` {err}; it must be the "
                             "exact `who` of exactly one OTHER seated entry") from None


CAST = cast_overlay()

# B12b.21 (`07_SE_arc_needs` (a)): THE KEYS A CASE FILE'S `world:` BLOCK MAY CARRY. Closed, like `TEMPLATE_CAST_KEYS`.
WORLD_KEYS = ("cohort", "stores", "sites")
COHORT_KEYS = ("weight",)
COUNTED_SITE_KEYS = ("kind", "count")


def _check_world(where: str, block) -> None:
    """A case's `world:` block, validated AT LOAD. See `world_overlay` for what each key means; this refuses, by name, an unknown key, a
    `cohort:` that is not exactly `{weight}` with an int weight above 1 (S9: a cohort is more than one head), a `sites:` entry that is
    not a `site_kinds` member (bare) or exactly `{kind, count}` with a positive int count, a kind named twice (one id each), and a
    `stores:` that is not a mapping of `matter_kinds` member -> positive int. A block that names nothing refuses too: an author who wrote
    it believes something was seated."""
    if not isinstance(block, dict) or not block:
        raise SystemExit(f"{where}: `world:` is {block!r}, not a non-empty mapping of {list(WORLD_KEYS)}")
    extra = sorted(set(block) - set(WORLD_KEYS))
    if extra:
        raise SystemExit(f"{where}: `world:` has keys nothing reads: {extra} (the closed set is {list(WORLD_KEYS)})")
    if "cohort" in block:
        cohort = block["cohort"]
        wt = cohort.get("weight") if isinstance(cohort, dict) else None
        if not isinstance(cohort, dict) or set(cohort) != set(COHORT_KEYS) or isinstance(wt, bool) or not isinstance(wt, int) or wt <= 1:
            raise SystemExit(f"{where}: `world: cohort:` is exactly {{weight}}, an int above 1 (a cohort is more than one head) -- {cohort!r}")
    if "stores" in block:
        stores = block["stores"]
        if not isinstance(stores, dict) or not stores:
            raise SystemExit(f"{where}: `world: stores:` is a non-empty mapping of matter kind -> amount -- {stores!r}")
        for k, n in stores.items():
            if not isinstance(k, str) or k not in roster("matter_kinds"):
                raise SystemExit(f"{where}: `world: stores:` names {k!r}, which is not a matter_kinds member")
            if isinstance(n, bool) or not isinstance(n, int) or n < 1:
                raise SystemExit(f"{where}: `world: stores:` holds {n!r} of {k!r}, not a positive int (stores: omit a kind it does not hold)")
    if "sites" in block:
        if not isinstance(block["sites"], list):
            raise SystemExit(f"{where}: `world: sites:` is a list of kinds or `{{kind, count}}` entries -- {block['sites']!r}")
        seen: set = set()
        for kind, count in _site_plan(block):
            if not isinstance(kind, str) or kind not in SITE_KINDS:
                raise SystemExit(f"{where}: `world: sites:` names {kind!r}, which is not a site_kinds member")
            if isinstance(count, bool) or not isinstance(count, int) or count < 1:
                raise SystemExit(f"{where}: `world: sites:` gives {kind!r} a count of {count!r}, not a positive int")
            if kind in seen:
                raise SystemExit(f"{where}: `world: sites:` names {kind!r} twice (one entry a kind: `{{kind: {kind}, count: n}}` says how many)")
            seen.add(kind)


def _site_plan(block: dict) -> list:
    """`[(kind, count), ...]` a `world:` block's `sites:` mints, in authored order; the endowment's own kinds, one each, where it has no
    `sites:`. An entry is a kind name (one Site) or `{kind, count}` (`count` Sites); the one place an entry's two halves are split, read by
    `_check_world` at load and by `build_at`."""
    if "sites" not in block:
        return [(k, 1) for k in SITE_ENDOWMENT["uniform"]]
    out = []
    for e in block["sites"]:
        if isinstance(e, dict):
            if set(e) != set(COUNTED_SITE_KEYS):
                raise SystemExit(f"`world: sites:` entry {e!r} is exactly {{kind, count}}")
            out.append((e["kind"], e["count"]))
        else:
            out.append((e, 1))
    return out


def world_overlay() -> dict:
    """B12b.21. The corpus's per-case `world:` authoring, `{case_id: block}` -- an OVERLAY read off the same `cases/exercises/*.yaml`
    `cast_overlay` reads, for the same reason (the chain's case files are evidence this repo does not own).

    ⚠ THE BLOCK IS `{cohort?, stores?, sites?}` (`WORLD_KEYS`), AND EACH KEY IS A BUILDER'S WRITE AT THE CASE'S OWN RUNG (the deepest non-person
    rung, `build_at`'s `chain[0]`); a case with no block is built as before.
      * `cohort: {weight: n}` seats one cohort there THROUGH `boot/realm.py::seat_cohorts`, the one owner of what a cohort is, so its
        ceiling stands: a weight above the rung's `capacity` (the dwelling Sites it holds, floor 1) refuses `Forbidden`. A cohort of
        weight 6 therefore needs six dwellings, which is what `sites:` is for.
      * `stores: {kind: amount}` is that rung's larder at build (`Rung.stores`), each kind a `matter_kinds` member, each amount a positive int.
      * `sites: [kind | {kind: <kind>, count: <n>}, ...]` REPLACES the uniform endowment (`harbour`, `seam`): the Sites the place has, `[]` a
        place that makes no food. A bare name mints one Site (id `s_<kind>`, as the endowment does); `{kind, count}` mints `count`
        (`s_<kind>_1` .. `s_<kind>_<count>`). A kind is named once.
    ⚠ A MALFORMED BLOCK REFUSES AT LOAD (`_check_world`), as does a file carrying `world:` with no non-empty string `case:` and a `case:`
    another file's `world:` already claimed. A `world:` on a `person`-scale case refuses at BUILD (`build_at`), the first place the case's
    scale is known: the corpus's person-scale worlds stay rooms."""
    out: dict = {}
    files_of: dict = {}
    for f, doc in _exercise_docs():
        if "world" not in doc:
            continue
        case = doc.get("case")
        if not isinstance(case, str) or not case.strip():
            raise SystemExit(f"{f.name}: carries a `world:` but no non-empty string `case:` (found {case!r}) -- the block would be dropped without a sound")
        if case in files_of:
            raise SystemExit(f"{f.name}: `case: {case}` is already the case of {files_of[case]}'s `world:` -- the later file would silently replace the earlier one")
        files_of[case] = f.name
        _check_world(f.name, doc["world"])
        out[case] = doc["world"]
    return out


WORLD = world_overlay()


def seating(case: dict) -> tuple:
    """`(seated, waiting)` -- THE ONE RESOLVER OF A CASE'S `cast:` (plan position `17`), `build_at`'s
    and `run_case`'s alike. `seated` is the entries that become people, in authored order; `waiting`
    is the entries carrying `WAITS_ON_PLAYER`, which are reported and never seated. A case with no
    overlay is `([], [])`, which `build_at` reads as *the anonymous floor and nothing else*."""
    return _partition_cast(CAST.get(str(case.get("id"))) or [])


def seat_ids(n: int) -> tuple:
    """The person ids for `n` seated cast entries: `p_a`, `p_b`, `p_c` first (the ids every probe,
    docket and `main()`'s own `p_a` read already key on), then `p_d`... in alphabet order. Never
    fewer than the anonymous floor. `cast_overlay` refuses a cast that would need more than the
    alphabet has."""
    return ANONYMOUS_SEATS + tuple(f"p_{c}" for c in
                                   string.ascii_lowercase[len(ANONYMOUS_SEATS):n])


def _seat_office(w: World, oid: str, pid: str, scope: str, off: dict) -> None:
    """ONE CONSTRUCTOR OF AN OVERLAY'S OFFICE: `off` is the `{post, remit, body | faction, why}`
    block `_check_office` validated, `pid` the person who holds it at `scope` (the deepest
    non-person rung). Both callers -- the case-level `office:` held by `p_a`, and a cast entry's
    own (`17-cast`) -- build it here, so the two cannot drift.

    ⚠ NO SILENT FILTER. Rev 1 wrote `[a for a in ... if a in S.REMIT_ACTS]`, dropping an
    unrecognised remit act on the floor -- a quiet default sitting underneath
    `Office.__post_init__`'s loud one, which could then never fire. Pass them through and let the
    constructor refuse.

    [ASSUMPTION: a cast entry's office sits at `scope`, the deepest non-person rung -- the same
    scope the case-level office has, because the overlay carries no per-entry rung key -- basis:
    `build_at`'s case-level `office:` seating, which this function now serves]

    ⚠ A TITLED POST MUST STAND AT THE RUNG KIND ITS TITLE GOVERNS, and only here is that kind known:
    `_check_office` validates the block at LOAD, before any world, and the rung is the case's own
    scale. The rule is `rosters.refuse_a_titled_post_off_its_rung`, the one `populated.seat_anchor`
    applies to an `offices.yaml` row; without it `{post: Duke, faction: Crown}` seated a Duke at a
    hearth. A post that is not a title (an organ, a Dicastery) stands at any rung, as before."""
    refuse_a_titled_post_off_its_rung(oid, off["post"], w.rungs[scope].kind, scope)
    w.offices[oid] = Office(oid, str(off["post"]), scope, list(off.get("remit") or []),
                            body=off.get("body"), faction=off.get("faction"))
    w.add_tenure(Tenure(f"t_{oid}", pid, oid, "hold", 0))


def seasons_for(case: dict, cap: int | None = None) -> int:
    """The case's own `temporal.span_seasons` where it is an integer, clamped to `MAX_SEASONS` (B39.11: an authored case's `setup: span_seasons:`
    where it has a `setup:`); with `cap`, clamped to `cap` too (a gate's two-season horizon, D-17). With no cap, the shipped clamp."""
    t = case.get("temporal")
    a = AUTHORED.get(str(case.get("id")))
    n = a.setup["span_seasons"] if a is not None else t.get("span_seasons") if isinstance(t, dict) else None   # B39.11: an authored case's span is its `setup:`'s
    n = min(int(n), MAX_SEASONS) if isinstance(n, int) and n > 0 else DEFAULT_SEASONS
    return n if cap is None else min(n, cap)


def build_at(case: dict, seed: int = 0) -> World:
    """A world for THIS case: the containment chain down to its `scale`, people who are themselves
    `person` rungs, a site per producing kind, a motive, and — where the corpus says the ending is
    forced by a threshold — a Date coming due, which is `questions_for`'s Q1.

    ⚠ WHO THE PEOPLE ARE (plan position `17`). A case with no `cast:` overlay seats the three
    anonymous people it always did (`ANONYMOUS_SEATS`). A case WITH one seats its entries -- the
    ones not `WAITS_ON_PLAYER`, which `seating` splits off and nobody seats -- as `p_a`, `p_b`, ...
    in authored order, each named for its `who` and carrying its own `capability`, and pads with
    anonymous people only up to the floor of three. An 11-entry cast seats eleven.

    ⚠ THE PURSUITS ARE SEEDED FROM THE CASE ID, over the pursuit roster -- not over the axes.
    The draw itself lives in `run_cases.seed_pursuits`, its
    single owner; this module only calls it. Rev 1 wrote
    three axis names and the weight `0.9` as literals, which is a fill off the register (`G1`) and,
    worse, was the ENTIRE ranking function — `stance` is empty in these worlds, so the conviction axis
    alone orders every candidate. Identical
    convictions therefore forced identical rankings in every world. Seeding from the id makes them
    differ per case, reproducibly, and takes the axis names from the roster rather than a body."""
    scale = str(case.get("scale"))
    w = World(seed, DEFAULT_FIXTURES)
    order = list(RUNG_KINDS)
    chain = order[order.index(scale):] if scale in order else []
    # ⚠ NO SYNTHETIC `person`-KIND RUNG. Rev 1 minted `r_person` for a `scale: person` case AND
    # made each of the three people a `person` rung contained in it — a person inside a person.
    # Nothing refused it, because `add_tenure` validated no direction; `W28`'s ladder check found
    # it on the first build. `H-95` counts 37 person-scale cases, so 37 worlds had that shape.
    # The people ARE the bottom rung (`tiny_world` models it that way), so the synthetic one is
    # not a missing parent, it is a duplicate of the persons themselves.
    chain = [k for k in chain if k != "person"]
    ids = {k: f"r_{k}" for k in chain}
    for k in chain:
        w.rungs[ids[k]] = Rung(ids[k], k)
    for lower, upper in zip(chain, chain[1:]):
        w.add_tenure(Tenure(f"t_{lower}_in_{upper}", ids[lower], ids[upper], "contain", 0))
    # B12a.51: a case world is the `uniform` endowment (`harbour`, `seam`), the control; looping every producing kind would mint a `field` here
    # the day `site_yield` holds the row, which is a Site no case ever carried.
    # B12b.21: a case's `world: sites:` replaces that endowment (`world_overlay`); a case with no block mints it as before, one id a kind.
    block = WORLD.get(str(case.get("id"))) or {}
    if block and (scale == "person" or not chain):
        raise SystemExit(f"case {case.get('id')!r}: a `world:` block on a `scale: {scale}` case -- the corpus's person-scale worlds stay rooms")
    for kind, count in _site_plan(block):
        for n in range(1, count + 1):
            sid = f"s_{kind}" if count == 1 else f"s_{kind}_{n}"
            w.sites[sid] = Site(sid, ids[chain[0]], kind, condition=w.fixtures.get("condition_scale"))
    seated, _waiting = seating(case)
    pids = seat_ids(len(seated))
    by_pid = dict(zip(pids, seated))      # the entry each seated person stands for; the floor has none
    for pid in pids:
        entry = by_pid.get(pid)
        # B01a.03: A SEATED PERSON HOLDS A DRAWN SHEET (`state/carriers.py::generated_attributes`, one keyed draw per
        # person and attribute, the same owner `build_realm` seats). KEYED ON THE CASE AND THE PERSON, as `seed_pursuits`
        # below is: every case runs at one seed and seat ids repeat (`p_a`, `p_b`, `p_c`), so a key on the seat id alone
        # gave every case's first seat one sheet (B01a terminal critique, finding 1); a named seat keys on who it is, so
        # reordering a cast does not move a sheet. No cast entry authors `stats:` (`TEMPLATE_CAST_KEYS` refuses it), so there is
        # nothing to lay over the draw.
        w.persons[pid] = Person(pid, str(entry["who"]) if entry else pid,
                                attributes=generated_attributes(
                                    w.world_seed, f"{case.get('id')}:{entry['who'] if entry else pid}",
                                    w.fixtures.get("generated_attribute_range")))
        # ⚠ A PERSON IS THE BOTTOM RUNG OF THE LADDER, and `tiny_world` models it that way. Without
        # this, `move` is refused everywhere. ⚠ THE STATED REASON IS NOW STALE AND THE FIXTURE
        # IS NOT: `_req_move` was retired by `W-A` and the typed cell short-circuits on an
        # unbound `to` BEFORE it reads `w.rungs` at all, so the mechanism named here no longer
        # runs. The seat is still required — `Query.presence` and the contain-path read both need
        # it — but a reader should not be told a retired predicate is why.
        w.rungs[pid] = Rung(pid, "person")
        # The parent is the deepest NON-person rung, which after the filter above is `chain[0]`.
        # A case scaled at `person` therefore seats its people in the `hearth` -- the next rung up
        # -- rather than in a person-kind rung, which is what the ladder actually says.
        if chain:
            w.add_tenure(Tenure(f"t_{pid}_in", pid, ids[chain[0]], "contain", 0))
            # Plan position `19c`: and they live there (`populated.build_realm`'s rule).
            w.add_tenure(Tenure(f"t_{pid}_home", pid, ids[chain[0]], RESIDE_KIND, 0))
        w.persons[pid].pursuits = seed_pursuits(seed, str(case.get("id")), pid)
    # ⚠ `W28-cast`: THE CAST'S AUTHORED `capability`, WRITTEN ONCE, AT WORLD-GEN, AND NOWHERE ELSE.
    # `04_CODE_ARCHITECTURE.md` F.6 (`:1087`): *"capability's season writer ... world-gen writes it
    # once; nothing else does."* Until this, the one writer in the tree ZEROED the dict --
    # `probes.py::p11`'s own comment: *"`capability` at zero ... for EVERY corpus person"* -- which
    # is why R-09's roll varies by SEED and FIXTURE and never by PERSON (`hole_register.yaml`
    # H-126; the former H-127 stand-in is `opposed_ob(pool_default)`, B05.14). Each seated entry writes ITS OWN `capability` onto ITS OWN person (position `17`
    # widened this from "the primary entry's onto `p_a`", which is the same rule when the cast has
    # one entry). A case with no overlay, an anonymous seat, or an entry with no `capability`
    # leaves the person exactly as before: `Person`'s own empty-dict default, never a fabricated
    # non-zero fill.
    for pid, entry in by_pid.items():
        cap = entry.get("capability")
        if isinstance(cap, dict) and cap:
            w.persons[pid].capability = dict(cap)
    # ⚠ `W28`: THE CASE MAY SEAT ITS OWN ACTOR ON AN OFFICE. A re-scaled case carries
    # `office: {post, remit, why}` — `post` names the office the prose names, `remit` the acts it
    # carries, and `why` records the DERIVATION, because that is what makes this authoring rather
    # than invention. A case without an `office:` block is unchanged.
    #
    # ⚠ AND THERE IS NO CLASSIFIER HERE, DELIBERATELY. 23 of the 47 faction cases match none of the
    # institution words the other 24 do, so a keyword rule would cover half the corpus and quietly
    # mis-scale the rest — which is the ROUTER `W10` deleted, returning as a corpus tool. Every
    # re-scale is authored against the case's own text and carries its `why:`; where the text does
    # not say, the case stays unrepresentable and that is the honest answer (§42.2).
    off = case.get("office")
    case_level = isinstance(off, dict) and bool(off.get("post"))
    if case_level:
        _seat_office(w, f"off_{case.get('id', 'x')}", "p_a", ids[chain[0]], off)
    # `17-cast`: AND EACH CAST ENTRY MAY SEAT ITS OWN. The same block, the same constructor
    # (`_seat_office`), held by THAT entry's person rather than `p_a`; the id carries the person so
    # it cannot collide with the case-level office above. An entry with no `office:` seats nothing.
    #
    # ⚠ THE CASE-LEVEL OFFICE IS `p_a`'S, SO THE FIRST SEATED ENTRY (`p_a`) MAY NOT CARRY ONE TOO:
    # it would seat `p_a` twice -- the case-level office IS `p_a`'s seat, so an entry office on `p_a`
    # is either that seat authored twice or a second seat no case sentence tells apart from it (since
    # `H-134` a second seat forms its own Candidate, so it is no longer inert; the overlay still
    # cannot say which was meant). REFUSED, not skipped -- the author put the entry's own office
    # there to be held (`NPC-038.yaml` leaves it off its first entry for this reason, in a comment
    # nothing read).
    for pid, entry in by_pid.items():
        entry_office = entry.get("office")
        if not isinstance(entry_office, dict):
            continue
        if case_level and pid == "p_a":
            raise Forbidden(
                f"case {case.get('id')!r}: the cast entry {entry['who']!r} is seated as `p_a`, "
                "who already holds the case-level `scale: office:`, and carries an `office:` of "
                "its own", "harness/corpus_run.py -- overlay offices",
                needs="the entry's office on a different entry, or the case-level office dropped",
                law="the case-level `scale: office:` IS `p_a`'s seat, so an `office:` on `p_a`'s cast "
                    "entry is that seat authored twice, or a second seat no case sentence tells "
                    "apart from it")
        _seat_office(w, f"off_{case.get('id', 'x')}_{pid}", pid, ids[chain[0]], entry_office)
    # ⚠⚠ **THE OUGHT NAMES A PERSON, AND THE WANT IS THE CASE'S OWN.** Until 2026-09-13 this was
    # ONE Proposition for all three people -- `Proposition("prop_x", "OUGHT", ids[chain[0]],
    # "a standing ambition", ...)` -- whose subject was a **rung** and whose predicate was a single
    # authored string repeated across all 143 worlds. Both halves were load-bearing and both were
    # wrong:
    #
    #   * `world_q`'s Q4 emits `(prop.subject,)` as the referent, so a RUNG subject means every
    #     question a committed person raises is about a place. MEASURED through the season driver
    #     over the 27 NPC cases that build, with the old world as the control:
    #         control (rung subject)    443 acts,   0 naming another person
    #         arm     (person subject)  638 acts, 168 naming another person
    #     Acts rise 44% because person-subject questions open verbs that were unreachable at all.
    #     Traces to `ED-IN-0210` Ruling 1 (Jordan, 2026-09-10): *"verbs invoke mechanisms or
    #     interactions between a character and another entity/character. they are not fiats."*
    #   * one shared predicate gave all 143 cases the same ambition, which is `build_at`'s
    #     three-identical-people defect in the motive rather than in the cast. `wants_of` reads the
    #     case's own first `core` row of `season_requires`; the corpus declares 427 of them.
    #     ⚠⚠ **AND THIS HALF IS BEHAVIOURALLY INERT TODAY — SAID HERE BECAUSE THE FIRST DRAFT OF
    #     THIS COMMENT CLAIMED BOTH HALVES WERE LOAD-BEARING AND AN ADVERSARIAL PASS REFUTED IT.**
    #     Q4 reads `prop.mood` and `prop.subject` ONLY (`queries/world_q.py:246-248`), and sets
    #     `q.about` to the proposition ID, not its predicate. No live path reads
    #     `Proposition.predicate` at all, so the 443 -> 692 acts and the 0 -> 256 person-naming
    #     acts are attributable to the SUBJECT, not to `wants_of`. What the predicate reaches is
    #     `World.content_hash` (`propositions` is in `_STATE_COLLECTIONS`) and a human reading a
    #     world. It is kept because "a standing ambition" 143 times is a lie about the corpus and
    #     this is not; it is NOT claimed as a cause of any number above.
    #
    # ⚠⚠ **THE ROTATION IS A DEFAULT, NOT A REFUSAL, AND THAT IS A KNOWN DIVERGENCE FROM THE
    # SINGLE OWNER OF THIS DECISION.** With three ANONYMOUS people nothing in the case says which
    # of them a want is about -- `concerns_of` resolves `who_acts` to a CASE id, and no case id
    # maps to `p_a`/`p_b`/`p_c`. So each person's OUGHT names the next, which guarantees only that
    # nobody's ambition is about themselves.
    #
    # `harness/populated.py` ALREADY OWNS THIS and does it properly: a four-tier priority chain
    # (named in `who_acts` -> same institution -> same roof -> next building) with the rule
    # recorded per person, and it REFUSES BY NAME to do what this loop does --
    # *"Nobody is tied to a stranger by a draw. A draw here would read as a relationship and be one
    # only by accident"* (`populated.py`), and *"a person with no tie at all is the one case that
    # writes nothing: an OUGHT about nobody is not a motive"*. Under §42.2's polarity rule the
    # conformant answer here is that same `continue`.
    #
    # ⚠ **IT IS NOT TAKEN, AND THE REASON IS THE ONE JORDAN GAVE: *"Always improve game."*** A
    # `continue` in a three-anonymous-person world writes no Proposition, so nobody holds a `commit`,
    # so Q4 raises nothing and the corpus grader measures a world where NOBODY ACTS. The rotation is
    # the lesser of two wrongs and is labelled as a wrong rather than dressed as a rule.
    #
    # ⚠ **AND "W27 WILL REPLACE IT" WOULD BE FALSE, SO IT IS NOT SAID.** `populated.py` IS `W27`,
    # landed 2026-09-13, and it declares itself *"a second instrument beside [`corpus_run`], not a
    # replacement"*. Nothing currently schedules this loop's removal. Removing it means porting
    # `populated`'s per-case cast INTO `build_at` -- item 2 of `workplans/2026-09-13-work-order.md` -- and
    # until somebody does that, this default is load-bearing on every number the grader reports.
    #
    # ⚠ `17`: THE ROTATION NOW RUNS OVER EVERY SEATED PERSON (`pids`), a cast's eleven as readily as
    # the floor's three, AND IT IS THE DEFAULT, NOT AN AUTHORED OUGHT: the case's own `wants_of` and
    # the next person in the rotation stand in for every entry that wrote none.
    # ⚠ `17-cast`: AN ENTRY'S `ought: {about, predicate}` REPLACES THE DEFAULT FOR THAT ENTRY ONLY -- the
    # same Proposition id (`prop_<pid>`), the same `commit` edge below, so `ambitions` and Q4 find
    # it with no new reader. `about` resolves through `_referent`, the resolver `_check_cast`
    # validated with. Reading `one_line` for either half would be the token-match this file refuses.
    want = wants_of(case)
    for i, pid in enumerate(pids):
        entry = by_pid.get(pid)
        if entry is not None and entry.get("ought"):
            about, predicate = pids[_referent(seated, entry)], str(entry["ought"]["predicate"])
        else:
            about, predicate = pids[(i + 1) % len(pids)], want
        prop = Proposition(f"prop_{pid}", "OUGHT", about, predicate, True, 0)
        w.propositions[prop.id] = prop
        w.add_tenure(Tenure(f"t_{pid}_commits", pid, prop.id, "commit", 0))
    # B12b.21: THE CASE'S OWN `world:` LARDER AND COHORT, after the cast, at the rung the cast lives at. The cohort goes through
    # `seat_cohorts` (its ceiling stands); it is no cast member, so the rotation above never named it.
    if "stores" in block:
        w.rungs[ids[chain[0]]].stores = dict(block["stores"])
    if "cohort" in block:
        seat_cohorts(w, [{"rung": ids[chain[0]], "weight": block["cohort"]["weight"]}])
    return w


# ===========================================================================
# B39.11 -- A CASE BUILDS ITS OWN WORLD AND STATES ITS BEATS (`CORE_case`, edits 1-4)
#
# A case's overlay file (`cases/exercises/<CASE>.yaml`, the file that already carries `cast:`, `scale:`, `office:` and `world:`) gains three
# typed top-level blocks: `setup:` (what the case needs that its base world lacks), `beats:` (the happenings the case expects, each an Event
# the log must hold) and `off_arm:` (the setup element whose removal must remove them). A case with none of them is built by `build_at`
# exactly as before; `build_case` is the one dispatch. READ-ONLY OF THE GAME: no Event kind, no Claim construction site, no write the
# fold does not make; the beats are read off the log by `match_beats` after the run.
# ===========================================================================

# `setup.base`: which builder a case's delta is applied to -- `realm` (`boot/realm.py::build_realm`, the world the game builds, for a case whose people
# are cast members) or `template` (`build_at`, the anonymous three). ONE BUILDER PER BASE, NO THIRD. NO DEFAULT: a span-only row (B39.14's
# integer spans for the prose cases) names `template` and must not move to another world by an omission.
BASES = ("realm", "template")
SETUP_KEYS = ("span_seasons", "ongoing", "base", "cast", "prehistory", "records", "dates", "player")
PREHISTORY_KEYS = ("actor", "verb", "subject", "payload")
RECORD_KEYS = ("id", "kind", "subject_matter", "rung")
DATE_KEYS = ("id", "venue", "due_at", "holder")
PLAYER_KEYS = ("who", "policy")
BEAT_KEYS = ("id", "kind", "any_of", "actor", "subject", "after", "caused_by", "terminal", "needs", "absent", "window")
ALTERNATIVE_KEYS = ("kind", "actor", "subject")
WINDOW_KEYS = ("from", "to")
OFF_ARM_KEYS = ("withhold",)
# What an `off_arm: withhold:` path may start at: the setup's own elements. `base` and `span_seasons` are the arm's frame, not an element.
WITHHOLDABLE = ("cast", "prehistory", "records", "dates", "player")
# The permutations of creeds the cast-shuffle control (b) runs per authored case. [JUSTIFIED: an INSTRUMENT BUDGET, not a rule of the game -- the control
# asks whether an actor-keyed beat fails in the MAJORITY of permutations, so the count is odd (no tie), and each permutation is a full run of the case's
# world (about a minute a season on the realm); five is the fewest that tells a majority from one lucky draw]
NULL_DRAWS = 5      # [GROUNDED: an instrument budget, odd so that no draw count ties; a null is one more shuffle of the same log, in-process and cheap]
SHUFFLES = 5


def _first_offered(sheet) -> list:
    """The player policy that takes the first candidate the engine offered, and nothing else. It reads the sheet only and names no Act."""
    return [0] if sheet.candidates else []


# `setup.player.policy`: the closed set of NAMED picks over a `DevelopmentSheet` (`decision/sheet.py::development_space`'s `pick`). A pick chooses
# AMONG the candidates the engine formed; an index outside them is refused by the space, so no policy can name an Act the engine did not form.
# `echo` is the CONTROL: the shipped ranking taken whole, so the run is the automated run (same scenes, same hash).
PLAYER_POLICIES = {"echo": take_ranked, "first_offered": _first_offered, "reversed": take_reversed}


@dataclasses.dataclass(frozen=True)
class Authored:
    """One case's three blocks, as `authored_overlay` validated them. `beats` is `()` for a case whose setup states none (a span-only row)."""
    setup: dict
    beats: tuple
    off_arm: dict | None


def _is_int(n) -> bool:
    return isinstance(n, int) and not isinstance(n, bool)


def _whos(setup: dict) -> set:
    return {str(e["who"]).strip() for e in setup.get("cast", [])}


def _check_setup(where: str, setup) -> None:
    """A case's `setup:` block, validated AT LOAD (as `_check_cast` validates a cast): the closed key set, `base`, an integer `span_seasons`,
    a `cast:` delta (`_check_cast(setup=True)`), `records:` (each constructed once as a throwaway `Record`, so `Record.__post_init__`'s own
    refusals apply), `dates:` and `player:`. A `who` in `dates:`/`player:` must be a `cast:` entry of this setup. Ids a world resolves
    (a person, a rung) are checked at build, where the world is."""
    if not isinstance(setup, dict) or not setup:
        raise SystemExit(f"{where}: `setup:` is {setup!r}, not a non-empty mapping of {list(SETUP_KEYS)}")
    extra = sorted(set(setup) - set(SETUP_KEYS))
    if extra:
        raise SystemExit(f"{where}: `setup:` has keys nothing reads: {extra} (the closed set is {list(SETUP_KEYS)})")
    if setup.get("base") not in BASES:
        raise SystemExit(f"{where}: `setup: base:` is {setup.get('base')!r}, one of {list(BASES)} (no default: an omission must not move a case to another world)")
    if not _is_int(setup.get("span_seasons")) or setup["span_seasons"] < 1:
        raise SystemExit(f"{where}: `setup: span_seasons:` is {setup.get('span_seasons')!r}, not a whole number of seasons above 0")
    if "ongoing" in setup and not isinstance(setup["ongoing"], bool):
        raise SystemExit(f"{where}: `setup: ongoing:` is {setup['ongoing']!r}, not true or false")
    cast = setup.get("cast", [])
    if not isinstance(cast, list):
        raise SystemExit(f"{where}: `setup: cast:` is a {type(cast).__name__}, not a list of entries")
    _check_cast(where, cast, setup=True)
    whos = _whos(setup)
    prehistory = setup.get("prehistory", [])
    if not isinstance(prehistory, list):
        raise SystemExit(f"{where}: `setup: prehistory:` is a {type(prehistory).__name__}, not an ordered list of acts")
    for i, act in enumerate(prehistory):
        if not isinstance(act, dict) or set(act) - set(PREHISTORY_KEYS) or not {"actor", "verb", "subject"} <= set(act):
            raise SystemExit(f"{where}: `setup: prehistory:` act {i} is {{actor, verb, subject, payload?}}, nothing else (no `knows:`: what a person knows is what these acts leave) -- {act!r}")
        if act["verb"] not in VERB_TABLE:
            raise SystemExit(f"{where}: `setup: prehistory:` act {i}: `verb:` {act['verb']!r} is no row of the verb table")
        for key in ("actor", "subject"):
            if not isinstance(act[key], str) or not act[key].strip():
                raise SystemExit(f"{where}: `setup: prehistory:` act {i}: `{key}:` is {act[key]!r}, not an id")
        if "payload" in act and not isinstance(act["payload"], dict):
            raise SystemExit(f"{where}: `setup: prehistory:` act {i}: `payload:` is {act['payload']!r}, not a mapping of the verb's operands")
    records = setup.get("records", [])
    if not isinstance(records, list):
        raise SystemExit(f"{where}: `setup: records:` is a {type(records).__name__}, not a list")
    ids: list = []
    for r in records:
        if not isinstance(r, dict) or set(r) - set(RECORD_KEYS) or not {"id", "kind"} <= set(r):
            raise SystemExit(f"{where}: a `setup: records:` entry is {{id, kind, subject_matter?, rung?}}, nothing else -- {r!r}")
        if not isinstance(r["id"], str) or not r["id"].strip() or r["id"] in ids:
            raise SystemExit(f"{where}: `setup: records:` id {r['id']!r} is blank or declared twice")
        ids.append(r["id"])
        try:
            Record(r["id"], "probe:" + where, r["kind"], subject_matter=r.get("subject_matter"))
        except (Unspecified, Forbidden, Unowned) as e:
            raise SystemExit(f"{where}: `setup: records:` {r['id']!r}: {e}") from None
    held = {rid for e in cast for rid in e.get("holds", [])}
    if held - set(ids):
        raise SystemExit(f"{where}: `holds:` names {sorted(held - set(ids))}, which no `setup: records:` entry declares")
    for r in records:
        if r["id"] not in held and not r.get("rung"):
            raise SystemExit(f"{where}: `setup: records:` {r['id']!r} is held by nobody and names no `rung:`, so it has nowhere to be drawn up")
    dates = setup.get("dates", [])
    if not isinstance(dates, list):
        raise SystemExit(f"{where}: `setup: dates:` is a {type(dates).__name__}, not a list")
    seen: list = []
    for d in dates:
        if not isinstance(d, dict) or set(d) != set(DATE_KEYS):
            raise SystemExit(f"{where}: a `setup: dates:` entry is exactly {{{', '.join(DATE_KEYS)}}} -- {d!r}")
        if not isinstance(d["id"], str) or not d["id"].strip() or d["id"] in seen:
            raise SystemExit(f"{where}: `setup: dates:` id {d['id']!r} is blank or declared twice")
        seen.append(d["id"])
        if not isinstance(d["venue"], str) or not d["venue"].strip():
            raise SystemExit(f"{where}: `setup: dates:` {d['id']!r}: `venue:` is a rung id")
        if not _is_int(d["due_at"]) or d["due_at"] < 0:
            raise SystemExit(f"{where}: `setup: dates:` {d['id']!r}: `due_at:` is a season index, a whole number from 0")
        if d["holder"] not in whos:
            raise SystemExit(f"{where}: `setup: dates:` {d['id']!r}: `holder:` {d['holder']!r} is no `who` of this setup's `cast:` ({sorted(whos)})")
    player = setup.get("player")
    if player is not None:
        if not isinstance(player, dict) or set(player) != set(PLAYER_KEYS):
            raise SystemExit(f"{where}: `setup: player:` is exactly {{{', '.join(PLAYER_KEYS)}}} -- {player!r}")
        if player["who"] not in whos:
            raise SystemExit(f"{where}: `setup: player:` `who:` {player['who']!r} is no `who` of this setup's `cast:` ({sorted(whos)})")
        if player["policy"] not in PLAYER_POLICIES:
            raise SystemExit(f"{where}: `setup: player:` `policy:` {player['policy']!r} is not a named policy ({sorted(PLAYER_POLICIES)})")


def _alternatives(b: dict) -> tuple:
    """The `{kind, actor?, subject?}` specs a beat is satisfied by: its `any_of:` list, or the beat's own three keys as the one alternative."""
    return tuple(b["any_of"]) if "any_of" in b else (b,)


def _check_beats(where: str, beats, setup: dict) -> None:
    """A case's `beats:` list, validated AT LOAD: each a mapping over `BEAT_KEYS`, a unique non-blank `id`, a `kind` on the derived Event-kind roster
    (`data/verbs.py::EVENT_KINDS`) or an `any_of:` of two or more `{kind, actor?, subject?}` alternatives (never both: one of several person-chosen
    branches), an optional `actor`/`subject` (non-blank text), `after`/`caused_by` naming an EARLIER beat that is not an `absent` one, `terminal`/
    `absent` booleans, `needs:` a list, and `window: {from, to}` whole seasons with `from` not past `to`. An `absent` beat is what must NOT occur, so
    it names no `after`/`caused_by` (there is no Event of it to follow). An actor is a person id; whether the built world holds it is checked at
    build (`_check_actors`)."""
    if not isinstance(beats, list) or not beats:
        raise SystemExit(f"{where}: `beats:` is {beats!r}, not a non-empty list of beats")
    seen: list = []
    absent: set = set()
    for b in beats:
        if not isinstance(b, dict) or set(b) - set(BEAT_KEYS):
            raise SystemExit(f"{where}: a beat has keys nothing reads: {sorted(set(b) - set(BEAT_KEYS)) if isinstance(b, dict) else b!r} (the closed set is {list(BEAT_KEYS)})")
        bid = b.get("id")
        if not isinstance(bid, str) or not bid.strip() or bid in seen:
            raise SystemExit(f"{where}: a beat's `id:` {bid!r} is blank or used twice")
        if "any_of" in b:
            alts = b["any_of"]
            if {"kind", "actor", "subject"} & set(b):
                raise SystemExit(f"{where}: beat {bid!r} carries `any_of:` and `kind`/`actor`/`subject` of its own: the alternatives say what the beat is")
            if not isinstance(alts, list) or len(alts) < 2:
                raise SystemExit(f"{where}: beat {bid!r}: `any_of:` is a list of two or more alternatives -- {alts!r}")
            for alt in alts:
                if not isinstance(alt, dict) or set(alt) - set(ALTERNATIVE_KEYS):
                    raise SystemExit(f"{where}: beat {bid!r}: an `any_of:` alternative is {{{', '.join(ALTERNATIVE_KEYS)}}} over those keys only -- {alt!r}")
        for alt in _alternatives(b):
            if alt.get("kind") not in EVENT_KINDS:
                raise SystemExit(f"{where}: beat {bid!r}: `kind:` {alt.get('kind')!r} is not an Event kind the engine derives (`data/verbs.py::EVENT_KINDS`)")
            for key in ("actor", "subject"):
                if key in alt and (not isinstance(alt[key], str) or not alt[key].strip()):
                    raise SystemExit(f"{where}: beat {bid!r}: `{key}:` is {alt[key]!r}, not an id")
        for key in ("after", "caused_by"):
            if b.get(key) is not None and (b[key] not in seen or b[key] in absent):
                raise SystemExit(f"{where}: beat {bid!r}: `{key}:` {b[key]!r} names no EARLIER beat that happens ({[x for x in seen if x not in absent]})")
        for key in ("terminal", "absent"):
            if key in b and not isinstance(b[key], bool):
                raise SystemExit(f"{where}: beat {bid!r}: `{key}:` is {b[key]!r}, not true or false")
        if b.get("absent") and (b.get("after") is not None or b.get("caused_by") is not None):
            raise SystemExit(f"{where}: beat {bid!r} is `absent` and names `after:`/`caused_by:`: an Event that must not occur has nothing to follow")
        if "needs" in b and (not isinstance(b["needs"], list) or not all(isinstance(n, str) and n.strip() for n in b["needs"])):
            raise SystemExit(f"{where}: beat {bid!r}: `needs:` is a list of need ids -- {b['needs']!r}")
        if "window" in b:
            win = b["window"]
            if (not isinstance(win, dict) or set(win) != set(WINDOW_KEYS) or not all(_is_int(win[k]) and win[k] >= 0 for k in WINDOW_KEYS)
                    or win["from"] > win["to"]):
                raise SystemExit(f"{where}: beat {bid!r}: `window:` is {{from, to}}, whole seasons from 0, `from` not past `to` -- {win!r}")
        if b.get("absent"):
            absent.add(bid)
        seen.append(bid)


def _check_terminal(where: str, setup: dict, beats) -> None:
    """THE FALSIFIER OF `ARCS_case`: *a case may not pre-write its own ending.* A beat marked `terminal` names an Event kind (or alternatives); the
    cells whose write emits that kind are the matrix rows it names (`data/matrix.py::MATRIX`, each row's `emits`); a prehistory act whose verb's row
    WRITES one of those cells would put the ending in the opening state. Refused at load, naming the act, the verb, the cell and the beat."""
    for b in beats or ():
        if not b.get("terminal"):
            continue
        kinds = {alt["kind"] for alt in _alternatives(b)}
        cells = {pair for pair, row in MATRIX.items() if kinds & set(row.emits)}
        for i, act in enumerate(setup.get("prehistory", [])):
            hit = sorted({tuple(x.split(".", 1)) for x in VERB_TABLE[act["verb"]].writes} & cells)
            if hit:
                raise SystemExit(f"{where}: `setup: prehistory:` act {i} ({act['verb']}) writes {['.'.join(h) for h in hit]}, the cell terminal beat {b['id']!r} "
                                 f"({sorted(kinds)}) reads: a case may not pre-write its own ending")


_GONE = object()
_SEGMENT = re.compile(r"^([a-z_]+)(?:\[(\d+)\])?$")


def _walk(root: dict, path: str) -> tuple:
    """`(container, key)` for the element a withhold path names: dot-separated segments, each `name` or `name[i]` (`cast[0].holds`).
    `LookupError` when a segment is malformed or names nothing."""
    node, container, key = root, None, None
    for seg in path.split("."):
        m = _SEGMENT.match(seg)
        if m is None or not isinstance(node, dict) or m.group(1) not in node:
            raise LookupError(f"{seg!r} of {path!r} names nothing")
        container, key = node, m.group(1)
        node = node[key]
        if m.group(2) is not None:
            if not isinstance(node, list) or int(m.group(2)) >= len(node):
                raise LookupError(f"{seg!r} of {path!r} names nothing")
            container, key = node, int(m.group(2))
            node = node[key]
    return container, key


def _prune(x):
    """`x` without the elements marked `_GONE`; a mapping value a prune emptied is dropped with its key (a `holds: []` reads nothing)."""
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            if v is _GONE:
                continue
            kept = _prune(v)
            if isinstance(v, (dict, list)) and v and not kept:
                continue
            out[k] = kept
        return out
    if isinstance(x, list):
        return [_prune(v) for v in x if v is not _GONE]
    return x


def withheld(setup: dict, paths) -> dict:
    """`setup` as the off-arm builds it: a deep copy without the elements `paths` name (`off_arm: withhold:`), every path read against the
    ORIGINAL indices. `LookupError` for a path that names nothing, `ValueError` for one that starts outside `WITHHOLDABLE`."""
    out = copy.deepcopy(setup)
    for path in paths:
        if path.split(".")[0].split("[")[0] not in WITHHOLDABLE:
            raise ValueError(f"{path!r} does not start at one of {list(WITHHOLDABLE)}: `base` and `span_seasons` are the arm's frame, not an element")
        container, key = _walk(out, path)
        container[key] = _GONE
    return _prune(out)


def _withhold_paths(off_arm: dict) -> tuple:
    w = off_arm["withhold"]
    return (w,) if isinstance(w, str) else tuple(w)


def _check_off_arm(where: str, off, setup: dict, beats) -> None:
    """A case's `off_arm:` block: exactly `{withhold}`, a path or a list of paths into the `setup:`, each naming an element it holds. The
    off-arm is built (as data) at load and must itself be a valid `setup:`, so a withhold that leaves a dangling `holds:` refuses here and not
    at the first run. An `off_arm:` with no `beats:` controls nothing."""
    if not beats:
        raise SystemExit(f"{where}: `off_arm:` with no `beats:` controls nothing")
    if not isinstance(off, dict) or set(off) != set(OFF_ARM_KEYS):
        raise SystemExit(f"{where}: `off_arm:` is exactly {{{', '.join(OFF_ARM_KEYS)}}} -- {off!r}")
    w = off["withhold"]
    paths = (w,) if isinstance(w, str) else tuple(w) if isinstance(w, list) else ()
    if not paths or not all(isinstance(p, str) and p.strip() for p in paths):
        raise SystemExit(f"{where}: `off_arm: withhold:` is a path or a non-empty list of paths into `setup:` -- {w!r}")
    try:
        arm = withheld(setup, paths)
    except (LookupError, ValueError) as e:
        raise SystemExit(f"{where}: `off_arm: withhold:` {e}") from None
    _check_setup(f"{where} (the off-arm's setup)", arm)


def authored_overlay() -> dict:
    """B39.11. The corpus's per-case `setup:`/`beats:`/`off_arm:` authoring, `{case_id: Authored}` -- read off the same `cases/exercises/*.yaml`
    `cast_overlay` and `world_overlay` read, for the same reason. A file naming any of the three refuses at load for: no non-empty string `case:`,
    a `case:` another file's blocks already claimed, `beats:` or `off_arm:` with no `setup:`, and whatever `_check_setup`, `_check_beats` and
    `_check_off_arm` refuse."""
    out: dict = {}
    files_of: dict = {}
    for f, doc in _exercise_docs():
        if not any(k in doc for k in ("setup", "beats", "off_arm")):
            continue
        case = doc.get("case")
        if not isinstance(case, str) or not case.strip():
            raise SystemExit(f"{f.name}: carries `setup:`, `beats:` or `off_arm:` but no non-empty string `case:` (found {case!r}) -- the blocks would be dropped without a sound")
        if case in files_of:
            raise SystemExit(f"{f.name}: `case: {case}` is already the case of {files_of[case]}'s blocks -- the later file would silently replace the earlier one")
        files_of[case] = f.name
        if "setup" not in doc:
            raise SystemExit(f"{f.name}: carries `beats:` or `off_arm:` with no `setup:` -- a beat is read off the world the setup builds")
        _check_setup(f.name, doc["setup"])
        beats = doc.get("beats")
        if beats is not None:
            _check_beats(f.name, beats, doc["setup"])
            _check_terminal(f.name, doc["setup"], beats)
        if "off_arm" in doc:
            _check_off_arm(f.name, doc["off_arm"], doc["setup"], beats)
        out[case] = Authored(doc["setup"], tuple(beats or ()), doc.get("off_arm"))
    return out


AUTHORED = authored_overlay()


def _person(w: World, case_id, who: str) -> str:
    """THE ONE RESOLVER OF A `who:`: a person id the built world holds, and nothing else (`CORE_case`'s `Reconciled:` line: by registry case id,
    never by name match). On the shipped realm that id is `p_<case id>` (`boot/realm.py::_slug`'s); on a template world `p_a`, `p_b`, ... A name
    that is some person's NAME is refused naming whom it names, so the author reads the id off the roster and not off the prose."""
    if who in w.persons:
        return who
    named = sorted(p.id for p in w.persons.values() if p.name == who)
    raise Forbidden(f"case {case_id!r}: `who: {who}` is no person id of this world"
                    + (f" ({who!r} is the NAME of {named}; a case names a person by id)" if named else ""),
                    "harness/corpus_run.py -- build_case",
                    needs="the id of a person the base world holds (`p_<registry case id>` on the realm, `p_a`... on a template)",
                    law="`CORE_case` Reconciled: `who:` resolves by registry case id, never by name match")


def _home_rung(w: World, pid: str) -> str:
    """The rung `pid` is contained in, where a delta's `office:` is seated (`build_at` seats an entry's office at the deepest non-person rung, which is this)."""
    for t in w.persons[pid].tenures:
        if t.kind == "contain" and t.live:
            return t.object
    raise Forbidden(f"{pid!r} is contained in no rung", "harness/corpus_run.py -- apply_setup",
                    needs="a person placed at a rung", law="an office stands at a rung (`Office.rung`)")


def apply_setup(w: World, case_id, setup: dict) -> None:
    """The `setup:` DELTA, applied to a world its base has built (`build_case`): the records, then each cast entry's skills, pursuits, office and
    holds, then the dates. Every constructor is one the tree already has (`Record`, `_seat_office`, `add_tenure`, `w.dates`'s own shape), so a
    case's opening state is one the engine's own carriers can hold. It writes what the setup states and no outcome: a Record is drawn up
    unminted by any act (it has no maker's event), and no Event is logged.

    A `capability:` and a `pursuits:` entry SET the keys it names and leave the person's others (a delta, not a replacement)."""
    cast = setup.get("cast", [])
    pid_of = {str(e["who"]).strip(): _person(w, case_id, str(e["who"]).strip()) for e in cast}
    holders: dict = defaultdict(list)
    for e in cast:
        for rid in e.get("holds", []):
            holders[rid].append(pid_of[str(e["who"]).strip()])
    for r in setup.get("records", []):
        rid = r["id"]
        rung = r.get("rung") or holders[rid][0]
        if rid in w.records or rung not in w.rungs:
            raise Forbidden(f"case {case_id!r}: `setup: records:` {rid!r} " + ("is already a Record of this world" if rid in w.records else f"is drawn up at {rung!r}, no rung of this world"),
                            "harness/corpus_run.py -- apply_setup", needs="a new id, at a rung the base holds", law="a Record is a carrier with one id and one rung (`state/carriers.py::Record`)")
        w.records[rid] = Record(rid, rung, r["kind"], subject_matter=copy.deepcopy(r.get("subject_matter")))
    for e in cast:
        who = str(e["who"]).strip()
        pid = pid_of[who]
        p = w.persons[pid]
        if e.get("capability"):
            p.capability.update(e["capability"])
        if e.get("pursuits"):
            p.pursuits.update(e["pursuits"])
        if e.get("office"):
            oid = f"off_{case_id}_{pid}"
            if oid in w.offices:
                raise Forbidden(f"case {case_id!r}: the office {oid!r} is already a seat of this world", "harness/corpus_run.py -- apply_setup",
                                needs="one `office:` a person", law="an Office id is unique")
            _seat_office(w, oid, pid, _home_rung(w, pid), e["office"])
        for rid in e.get("holds", []):
            w.add_tenure(Tenure(f"t_{pid}_holds_{rid}", pid, rid, "hold", w.tick))
    for d in setup.get("dates", []):
        if d["venue"] not in w.rungs or d["id"] in w.dates:
            raise Forbidden(f"case {case_id!r}: `setup: dates:` {d['id']!r} " + ("is already a Date of this world" if d["id"] in w.dates else f"names the venue {d['venue']!r}, no rung of this world"),
                            "harness/corpus_run.py -- apply_setup", needs="a new id at a rung the base holds", law="a Date is held at a venue rung (`loop/calendar.py`)")
        w.dates[d["id"]] = dict(due_at=d["due_at"], holder=pid_of[d["holder"]], fired=False, venue=d["venue"])


# The refusal kinds the FOLD itself emits when a verb row declares none (`loop/resolve.py`: an ineligible act, a refused act, a refused attempt): a
# prehistory act that ends in one of these is refused as surely as one that ends in a row-declared refusal kind (`REFUSAL_KINDS`).
FOLD_REFUSAL_KINDS = frozenset({"act.ineligible", "act.refused", "attempt.refused"})


def fold_prehistory(w: World, case_id, acts) -> list:
    """THE ONE FOLD OF A CASE'S PREHISTORY (B39.12; the further callers, B39.31 and B39.32, call this and keep no second one): each act of `acts`, in
    order, `{actor, verb, subject, payload?}`, goes through the REAL RESOLVE and WITNESS at the world's own tick and seed -- one pass an act, its
    Events logged between the two as `SeasonDriver.season` logs them -- so the claims that result are deposited by the engine and what a person
    knows at the start is something play could have given him. NO `knows:` KEY EXISTS; there is no Claim construction site here.

    The act's id is `H(seed, tick, actor, "prehistory:<i>:<verb>")`, so a case with the same seed folds the same acts. A refusal (an Event of a
    kind some row emits on refusal) or an act the fold answered with nothing FAILS THE BUILD, naming it: a prehistory the engine will not form is
    a case whose opening state is not reachable by play. A graded failure is no refusal (D-08): it is what the dice gave. Returns the Events."""
    d = SeasonDriver(w)
    out: list = []
    for i, a in enumerate(acts):
        pid = _person(w, case_id, a["actor"])
        act = Act(id=H(w.world_seed, w.tick, pid, f"prehistory:{i}:{a['verb']}"), actor=pid, verb=a["verb"],
                  payload={"subject": a["subject"], **(a.get("payload") or {})})
        w.step, w.frozen = Step.RESOLVE, False
        events = d.resolve(mint_token(w, WriteClass.ACTS), [act], contest_max_depth=w.fixtures.get("contest_max_depth"))
        refusals = [e for e in events if e.kind in REFUSAL_KINDS or e.kind in FOLD_REFUSAL_KINDS]
        if refusals or not events:
            named = ", ".join(e.kind for e in refusals) or "no Event at all"
            raise Forbidden(f"case {case_id!r}: the fold refused prehistory act {i} ({a['verb']} by {pid} on {a['subject']!r}): {named}",
                            "harness/corpus_run.py -- fold_prehistory", needs="an act the fold admits, at the world the setup built",
                            law="`ARCS_case` 3: a prehistory act the fold refuses fails the build, naming the refusal")
        w.log.extend(events)
        w.step = Step.WITNESS
        d.witness(mint_token(w, WriteClass.INTERIOR), events)
        out.extend(events)
    return out


def permute_pursuits(w: World, actors, seed: int, k: int) -> None:
    """THE CAST-SHUFFLE CONTROL's one write (`ARCS_case` 5 (b)): the pursuits of the world's persons PERMUTED among them, permutation `k` of `seed`
    (a keyed shuffle, so `k` and `seed` give the same one every time). Every person who holds pursuits takes another's creed whole; a person in
    `actors` (the ones a beat is keyed to) is guaranteed to end with a creed that is NOT his own, by swapping with the next person whose creed
    differs (an actor who holds no pursuits is not moved: only persons holding pursuits are permuted) -- so the control cannot read as a shuffle that moved nobody. `InstrumentDefect` where no other creed differs from an actor's (every
    person holds his): the control is then undefined, which is said and not run."""
    ids = sorted(pid for pid, p in w.persons.items() if p.pursuits)
    before = {pid: dict(w.persons[pid].pursuits) for pid in ids}
    order = list(ids)
    random.Random(H(seed, k, "creeds", "shuffle")).shuffle(order)
    new = {pid: before[src] for pid, src in zip(ids, order)}
    for a in sorted(set(actors) & set(ids)):
        if new[a] == before[a]:
            swap = next((q for q in ids[ids.index(a) + 1:] + ids[:ids.index(a)] if before[q] != before[a] and new[q] != before[a]), None)
            if swap is None:
                raise InstrumentDefect(f"permute_pursuits: permutation {k} of seed {seed}: no person holds a creed unlike {a}'s, so a shuffle cannot move it")
            new[a], new[swap] = new[swap], new[a]
    for pid in ids:
        w.persons[pid].pursuits = dict(new[pid])


def build_case(case: dict, seed: int = 0, authored=None, withhold=(), shuffle=None) -> World:
    """THE ONE DISPATCH on a case's `setup: base:`. A case with no `setup:` is `build_at`'s world, untouched (so every unauthored case hashes as
    before). A `template` base is `build_at`'s world and a `realm` base is `build_realm(seed)`'s -- THE SHIPPED REALM, at `prologue=0` (the shipped
    realm has no prologue; B39.10 re-reads this when it lands) -- each with the delta applied (`apply_setup`) and then the prehistory folded
    (`fold_prehistory`). ONE BUILDER PER BASE; this adds none.

    `withhold` is the off-arm's paths (`withheld`): the same builder over the setup minus those elements, so the two arms differ in nothing else.
    `shuffle` is `(k, actors)` for the cast-shuffle control (`permute_pursuits`), applied last. `authored` is the case's `Authored` where the
    caller hands one (a test's), else the overlay's."""
    a = AUTHORED.get(str(case.get("id"))) if authored is None else authored
    if a is None:
        return build_at(case, seed)
    setup = withheld(a.setup, withhold) if withhold else a.setup
    w = build_realm(seed) if setup["base"] == "realm" else build_at(case, seed)
    apply_setup(w, case.get("id"), setup)
    if setup.get("prehistory"):
        fold_prehistory(w, case.get("id"), setup["prehistory"])
    if shuffle is not None:
        permute_pursuits(w, shuffle[1], seed, shuffle[0])
    return w


def case_chooser(w: World, setup: dict | None):
    """The chooser a case's world is run with: the automated one, behind `dispatching_chooser` for the one person `setup: player:` names (his
    pick is a NAMED policy over the sheet the engine offered him, `PLAYER_POLICIES`). With no `player:` it is the automated chooser itself,
    so an unauthored case is run exactly as before."""
    auto = P.chooser(w, verbs=resolvable_verbs())
    player = (setup or {}).get("player")
    if not player:
        return auto
    return dispatching_chooser(auto, {_person(w, "player", player["who"]): seat_space(w, PLAYER_POLICIES[player["policy"]])})


def play(w: World, ch, n: int) -> SeasonDriver:
    """`n` seasons of `w` under `ch`, as `run_case`'s arms play them (the same depth cap on every call site); returns the driver."""
    d = SeasonDriver(w)
    for _ in range(n):
        d.season(ch, question=None, contest_max_depth=w.fixtures.get("contest_max_depth"))
    return d


def shuffled_causes(log, seed: int) -> list:
    """THE SHUFFLED-`causes` NULL: a copy of `log` whose `causes` lists are permuted among its Events
    (`random.Random(seed)`), every Receipt, id and kind kept. The roster and the writes are as they were;
    only the links are broken."""
    events = list(log)
    lists = [list(e.causes) for e in events]
    random.Random(seed).shuffle(lists)
    return [dataclasses.replace(e, causes=c) for e, c in zip(events, lists)]


def _reach(log, cand: dict) -> dict:
    """`{event id: frozenset of the candidate act ids in causes*(event)}`, an iterative memoised walk
    (cycle-safe: an Event on the current path contributes nothing through itself, which only a
    `shuffled_causes` log can produce -- the real log's causes all point backward)."""
    by_id = {e.id: e for e in log}
    memo: dict = {}
    for root in by_id:
        if root in memo:
            continue
        stack, on = [root], {root}
        while stack:
            top = stack[-1]
            pending = [c for c in by_id[top].causes
                       if c in by_id and c not in memo and c not in on]
            if pending:
                stack.append(pending[0])
                on.add(pending[0])
                continue
            acc = set()
            for c in by_id[top].causes:
                if c == ROOT:
                    continue
                if c in cand:
                    acc.add(c)
                acc.update(memo.get(c, ()))
            memo[top] = frozenset(acc)
            stack.pop()
            on.discard(top)
    return memo


# ---------------------------------------------------------------------------------------------
# THE BEAT MATCHER (B39.11, `CORE_case` edit 2): what a case expects, read off the log of a run. A pure read.
# ---------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class BeatResult:
    """One beat's reading. `held`: the beat's expectation holds -- the log holds an Event that fits it, or, for an `absent` beat, holds none.
    `event`: the id of the Event that fits (the FIRST in log order that fits every clause), `None` where none does and always for an `absent` beat;
    `index`: its place in the log the beat was read over."""
    id: str
    held: bool
    event: Optional[str]
    index: Optional[int]


def match_beats(w, driver, beats, log=None) -> list:
    """`[BeatResult]`, one per beat of `beats` in order, over the Events of `log` (default `w.log`). NO WRITE AND NO NEW EVENT KIND: it reads
    `w.log`, the act store (`w.acts`, through `state/attribution.py`) and `driver.act_of`, and returns values.

    A beat holds at the first Event, in log order, that fits all of: its `kind` (equality), or -- `any_of:` -- the `{kind, actor?, subject?}` of
    any ONE of its alternatives (one of several person-chosen branches); its `actor` (`state/attribution.py::actor_of`, the act the Event's
    `causes` name); its `subject` (some Receipt of the Event's `changes` is on that id); `window` (the Event's `emitted_at`, a season, within
    `{from, to}`); `after` (a later place in the log than the Event the earlier beat held at; the earlier beat must hold); `caused_by` (the
    Event's `causes*`, `_reach`'s walk, includes the act that emitted the earlier beat's Event or that Event itself; never that Event as its own
    cause). An `absent` beat holds when NO Event fits its kind, actor, subject and window (a secret kept, a hold maintained).

    ⚠ `actor_of` IS A RESOLVER-SIDE READ -- it walks `causes` into the act store, which no person-side Query may reach (`04` §B.9) -- AND IT IS
    LAWFUL HERE: a harness is an observer outside the simulation, not a person's reading of it, and this reads after the run and feeds nothing back
    (`CORE_case`'s `Reconciled:` line, `12_ARCS_case_on_the_realm`'s edits). `driver.act_of` names the act an Event of THIS driver's run emitted;
    an Event it does not hold (one the case's setup folded before the run) is attributed through the act store, which holds every act that
    entered RESOLVE.

    [ASSUMPTION; medium; Jordan to correct: the FIRST Event that fits, not the best; a beat `after` another is read after the earlier beat's first
    fit, so a later fit of the earlier beat that would let this one hold is not tried]"""
    log = list(w.log if log is None else log)
    found: dict = {}
    out: list = []

    def act_of(ev):
        return driver.act_of.get(ev.id) or causing_act(w, ev)

    for b in beats:
        floor, reach, cause_at = -1, None, None
        for key in ("after", "caused_by"):
            ref = b.get(key)
            if ref is None:
                continue
            prior = found.get(ref)
            if prior is None or not prior.held:
                floor, reach = None, None
                break
            if key == "after":
                floor = max(floor, prior.index)
            else:
                act = act_of(log[prior.index])
                reach, cause_at = _reach(log, {prior.event: None, **({act.id: None} if act is not None else {})}), prior.index
        hit = None
        win = b.get("window")
        if floor is not None:
            for i in range(floor + 1, len(log)):
                ev = log[i]
                if ((win is None or win["from"] <= ev.emitted_at <= win["to"])
                        and any(ev.kind == alt["kind"]
                                and ("actor" not in alt or actor_of(w, ev) == alt["actor"])
                                and ("subject" not in alt or any(c.subject == alt["subject"] for c in ev.changes))
                                for alt in ((b,) if "any_of" not in b else b["any_of"]))
                        and (reach is None or (i != cause_at and reach.get(ev.id)))):
                    hit = i
                    break
        if b.get("absent"):
            res = BeatResult(b["id"], hit is None, None, None)
        else:
            res = BeatResult(b["id"], hit is not None, None if hit is None else log[hit].id, hit)
        found[b["id"]] = res
        out.append(res)
    return out


def _check_actors(w: World, case_id, beats) -> None:
    """A beat's `actor` must be a person the built world holds, by id (`_person`'s rule): a beat naming nobody would never match, silently. The world is read after it was
    played, so one who acted in it and then died was held by it too."""
    acted = {a.actor for a in w.acts}
    for b in beats:
        for alt in _alternatives(b):
            if "actor" in alt and alt["actor"] not in acted:
                _person(w, case_id, alt["actor"])


def _actors_of(beats) -> tuple:
    """The person ids the beats are keyed to (an `absent` beat is keyed to nobody: nothing of it occurs), sorted, once each."""
    return tuple(sorted({alt["actor"] for b in beats if not b.get("absent") for alt in _alternatives(b) if "actor" in alt}))


def _read_beats(case: dict, seed: int, n: int, a: Authored, w: World, d: SeasonDriver, permutations: int = SHUFFLES) -> dict:
    """The beat reading of an authored case, and the THREE CONTROLS (`ARCS_case` 5) that make it evidence of the setup. `on`: the beats over the run
    `(w, d)`. Then, each naming the beats it flags in `uncontrolled` (`BEATS-UNCONTROLLED`, never a pass):
      (a) OFF-ARM, where `off_arm:` is stated: the same builder over the setup minus the withheld elements, played the same `n` seasons; a beat
          that still holds there is no evidence of the setup (`off`);
      (b) CAST SHUFFLE, where a beat is keyed to an actor: `permutations` runs of the case with every person's creed permuted among them
          (`permute_pursuits`, the actors' own guaranteed moved); an actor-keyed beat that held on-arm must FAIL in the majority of them, i.e. hold in
          fewer than half; a beat that holds regardless of the actor's creed was never about him (`shuffled`: `{beat id: permutations it held in}`);
      (c) NULL: the matcher over `shuffled_causes(w.log, seed)` -- the links broken, every Receipt kept -- must find no `caused_by` beat (`null`)."""
    cid = case.get("id")
    _check_actors(w, cid, a.beats)
    on = match_beats(w, d, a.beats)
    flagged: list = []
    off = None
    if a.off_arm is not None:
        paths = _withhold_paths(a.off_arm)
        w_off = build_case(case, seed, a, withhold=paths)
        d_off = play(w_off, case_chooser(w_off, withheld(a.setup, paths)), n)
        off = match_beats(w_off, d_off, a.beats)
        flagged += [b["id"] for b, r in zip(a.beats, off) if r.held and not b.get("absent")]
    caused = sum(1 for b in a.beats if b.get("caused_by"))
    null: list = []
    if caused:                      # the null reads only `caused_by` beats: no pass over a shuffled log without one
        # NULL_DRAWS draws of the shuffle, not one: a single draw can keep a link by chance (about a quarter of them keep a short chain), which would flag a
        # beat that does depend on its cause; a `caused_by` beat is flagged only where it holds under at least half of the draws, as the cast shuffle is judged.
        held_null = Counter()
        for k in range(NULL_DRAWS):
            held_null.update(b["id"] for b, r in zip(a.beats, match_beats(w, d, a.beats, log=shuffled_causes(w.log, seed + k))) if r.held and b.get("caused_by"))
        null = [b["id"] for b in a.beats if b.get("caused_by") and 2 * held_null[b["id"]] >= NULL_DRAWS]
    flagged += null
    shuffled: dict = {}
    keyed = [b for b, r in zip(a.beats, on) if r.held and not b.get("absent") and any("actor" in alt for alt in _alternatives(b))]
    if keyed and permutations:
        held = Counter()
        for k in range(permutations):
            w_k = build_case(case, seed, a, shuffle=(k, _actors_of(keyed)))
            d_k = play(w_k, case_chooser(w_k, a.setup), n)
            held.update(b["id"] for b, r in zip(a.beats, match_beats(w_k, d_k, a.beats)) if r.held and b in keyed)
        shuffled = {b["id"]: held[b["id"]] for b in keyed}
        flagged += [bid for bid, k in shuffled.items() if 2 * k >= permutations]
    return dict(on=on, off=off, null=null, shuffled=shuffled, permutations=permutations if shuffled else 0, caused=caused,
                uncontrolled=sorted(set(flagged), key=[b["id"] for b in a.beats].index))


# ===========================================================================
# `W18` -- THE RUN DEFINITION, AS AN INSTRUMENT (`PLAN.md` §6.1, §6.2)
#
# `run_cases.py` GRADES; this RUNS. The difference is the whole of `PLAN.md` Part 4B: the first
# item set optimised for a grading count that rose while zero cases ran.
#
# ⚠ A CHECK THIS CANNOT COMPUTE REPORTS `NOT-COMPUTABLE` AND NAMES THE ITEM THAT CLOSES IT. It
# does NOT score. `R2` needs authored `exercises:` rows and a real cast (`W27`); `A2`'s DECIDER and
# ROLL predicates need mechanisms `W26` and `W23` build; `A3` needs the case's own cast (`W27`).
# A number that cannot fail is not a measurement (§0.1 pt 2), and it flatters toward progress every
# time -- which this chain has now found in its own work six times.
# ===========================================================================

NOT_COMPUTABLE = {
    "R2": "W10-core (author the rows) + W27 (a real cast)",
    "A2": "W23 (contest results) + W26 (binding decisions) + W30 (the predicates)",
    "A3": "W27 (the cast comes from the case)",
}


def _register_sites() -> str:
    """Every `site:` on the register, as one string -- `R5`'s haystack.

    ⚠ THE SAME READING `W9` CHECK 3 USES, not a second one (§8). That check asserts the milestone
    run's fixture reads all resolve; this asks the same question per case."""
    from . import register as REG
    return " ".join(str(r.get("site") or "") for r in REG.load()["rows"])


def _r3_propagates(w, driver) -> bool:
    """`R3`: is there an **Act by another person** whose `causes[]` walks back to an act of a
    different person?

    ⚠ THE FIRST WORDING OF THIS CHECK SAID *AN EVENT* AND WAS SATISFIABLE 711 TIMES OVER ON DAY
    ONE. Every `claim.deposited` Event has a cause whose `subject` differs from its own -- that is
    what a witness deposit IS -- so an Event-level test scores every completing case immediately,
    and the instrument built to say zero would have opened by saying twenty-seven. Measured: 711 of
    711 deposits pass the loose reading; 0 Events have a cause that is an ACT by a different person.

    ⚠ AND IT MUST GO THROUGH `causes[] -> Act.actor`, BECAUSE THE EVENT HAS NO ACTOR BY RULING.
    #353 §19.3 puts `actor` among the three fields the Event does NOT carry; `driver.resolved` is
    the only surface that knows who acted, which is also what `H-82`'s `log u resolved` integrity
    check is for.

    ⚠ KEEPS THE FOLD SET (`driver.resolved`) ON PURPOSE (REM-10, HR-8): R3 is a corpus STATUS over
    acts that folded, not a census of attempts, and its statuses feed `run_case`'s `status`; reading
    the act store here would be a separate, unmeasured change to those statuses, which REM-10 does not
    make."""
    acts = list(getattr(driver, "resolved", []))
    if len(acts) < 2:
        return False
    # Event id -> the ACTOR of the act that emitted it, by the fold's own id derivation
    # (`H(seed, tick, actor, f"{kind}:{act.id}")`), which is the same route execution attribution
    # uses. One index, built once -- the first draft of this nested four loops and was O(n^4).
    emitter: dict = {}
    for a in acts:
        row = VERB_TABLE.get(a.verb)
        if row is None:
            continue
        for k in tuple(row.emits or ()) + tuple(row.emits_on_refusal or ()):
            for t in range(w.tick + 2):
                emitter[_emission_id(w, t, a, k)] = a.actor
    for e in w.log:
        mine = emitter.get(e.id)
        if mine is None:
            continue
        for c in (e.causes or []):
            theirs = emitter.get(c)
            if theirs is not None and theirs != mine:
                return True
    return False


def _span_status(case: dict) -> str:
    """`A1`: an integer `span_seasons` (`temporal:`, or an authored case's `setup:`) is run in full; a prose span REFUSES rather than defaulting.

    ⚠ REFUSES, NOT DEFAULTS. `MAX_SEASONS` clamps 3 arcs the corpus asks for at 8/10/16, and a
    silent default would report a 2-season run as an arc that ran its span. `W29` lifts the clamp;
    `W28` authors the prose spans."""
    a = AUTHORED.get(str(case.get("id")))
    t = case.get("temporal")
    n = a.setup["span_seasons"] if a is not None else t.get("span_seasons") if isinstance(t, dict) else None
    if not isinstance(n, int) or n <= 0:
        return "SPAN-UNAUTHORED"
    if a is not None and a.setup.get("ongoing"):
        return "ONGOING"          # B39.11: the span is an observation window on a case with no end, authored as such (`setup: ongoing: true`)
    return "CLAMPED" if n > MAX_SEASONS else "OK"


def _emission_id(w: World, t: int, a, kind: str) -> str:
    """The id the fold gives the Event of `kind` that act `a` emitted at tick `t`: `loop/resolve.py`
    derives every emission's id as `H(seed, tick, actor, f"{kind}:{act.id}")`. The one spelling of it
    in this module's attribution readers (`planted_control` spells it inline); attribution reads the log by it."""
    return H(w.world_seed, t, a.actor, f"{kind}:{a.id}")


def attribute(w: World, d, n: int) -> list:
    """`[(act, made, refused)]` for every act the fold resolved over `n` seasons — EXECUTION,
    ATTRIBUTED TO THE ACT, not to any verb that shares an emission kind. `made` is the tuple of the
    act's row's `emits:` kinds whose Event is in the log, `refused` the same over its
    `emits_on_refusal:` kinds — so each is truthy when an Event of that column's kinds is in the
    log, and `refused` says WHICH refusal when there are several. The two are not exclusive
    (measured in the populated realm, 2026-09-30): a `march` can publish TWO
    Events, `march.declared` at RESOLVE and `march.refused` at ENCOUNTER. (A row with one kind in both columns would match both by ONE Event; none has one today.) A graded loss is not a refusal (`04 §C.4`); `Event.degree` is what tells them
    apart, and this function does not read it — a caller that needs the difference reads it there.

    ⚠ THE KIND ALONE IS NOT AN ATTRIBUTION, AND READING IT AS ONE PUT A FALSE POSITIVE IN THE
    PUBLISHED SET. `forge` and `create_record` BOTH emit `record.created` (and `confer` and
    `revoke` both emit `tenure.closed`), so a scan over `{e.kind for e in w.log}` credited
    `forge` with every record `create_record` made — while `forge` has no predicate and no
    effect and cannot execute at all. Caught by cross-checking the executed set against the
    predicate/effect tables: a verb the fold cannot execute appeared among the verbs that did.

    The fold derives every emission's id as `H(seed, tick, actor, f"{kind}:{act.id}")`
    (`shape.py`, `_fold.ev`), so attribution is EXACT and reuses the design's own id scheme
    rather than adding a second rule for the same question (§8). The act id is unique, so a
    match at any tick is a genuine match for that act.

    ⚠ EXTRACTED (the owner of the rule is now `_attribute_acts`, below). This body sat inline in `run_case` and returned only verb SETS; the
    aperture re-measurement (`harness/aperture.py`, plan position `★`) needs the same answer PER
    ACT, so it can say which PERSON executed what. Extracted rather than re-derived there, so the
    corpus's "executed" and the populated realm's "executed" share ONE RULE (`_attribute_acts`), over
    DIFFERENT SETS: the fold set here, the act store in `aperture` (`CLAUDE.md` §0.06 S).

    ⚠ THIS READS `d.resolved`, THE FOLD SET -- the acts that reached `_fold`. A CONTESTED or GRADED
    act refused at admission (`resolve()`'s seam branch) never enters it, so this undercounts what was
    ATTEMPTED; `attempts(w, n)` below reads the act store and counts them. This function keeps its
    signature and its reading for the callers that want the fold set (`soak.py`, the two tests, and
    `run_case`'s `executed` list, which stays here because over the act store an admission refusal whose
    kind is also an `emits:` kind would read as made; no row has one today)."""
    return _attribute_acts(w, getattr(d, "resolved", []), n)


def _attribute_acts(w: World, acts, n: int) -> list:
    """THE ONE OWNER of the made/refused rule: `[(act, made, refused)]` over `acts`, an iterable of
    Acts, read against `w.log` by the fold's id derivation. `attribute` calls it over the fold set
    and `attempts` over the act store, so "made" and "refused" are one rule for both. An act whose
    verb is no table row is skipped here (`unrowed_acts` counts them)."""
    ids = {e.id for e in w.log}
    out = []
    for a in acts:
        row = VERB_TABLE.get(a.verb)
        if row is None:
            continue
        made, refused = (
            tuple(k for k in (kinds or ())
                  if any(_emission_id(w, t, a, k) in ids for t in range(n + 1)))
            for kinds in (tuple(k for k in row.emits if k != COMPLIANCE_DEFERRED), (*(row.emits_on_refusal or ()), *APPROACH_KINDS, COMPLIANCE_DEFERRED)))      # v17 M.D3: turned away or put off by the person he went to: not made
        out.append((a, made, refused))
    return out


def attempts(w: World, n: int) -> list:
    """`[(act, made, refused)]` for every act in the ACT STORE (`w.acts`) -- every act that entered
    RESOLVE, ATTEMPTED and not only folded. `w.acts.append(a)` is the first statement of the per-act
    loop in `loop/resolve.py::resolve`, before `_survives`, the S27.4 gate and the contest branch, so
    a contested act refused at admission is here though it never reaches `SeasonDriver.resolved`
    (`attribute`'s set). Same `(act, made, refused)` rule as `attribute`, through `_attribute_acts`."""
    return _attribute_acts(w, tuple(w.acts), n)


def unrowed_acts(w: World) -> int:
    """How many acts in the act store name a verb that is no `VERB_TABLE` row. `_attribute_acts`
    drops them silently; this says how many it dropped."""
    return sum(1 for a in w.acts if a.verb not in VERB_TABLE)


def foreign_kinds(w: World) -> Counter:
    """`Counter({(verb, kind): n})` over Events in the log an act of the store caused (`causing_act`: the first act in
    `causes[]`, never one it merely answers) and whose kind that act's row declares nowhere: not in `emits`, `emits_on_refusal`,
    `draw_kinds` or `access_kinds` (the last two are the kinds of a lost roll, kept out of the refusal
    union) -- what an act's Events say that its row does not declare (`act.ineligible` lands here).
    Acts with no row are `unrowed_acts`'s."""
    out: Counter = Counter()
    for e in w.log:
        a = causing_act(w, e)
        row = VERB_TABLE.get(a.verb) if a is not None else None
        if row is None:
            continue
        if not any(e.kind in (k or ()) for k in
                   (row.emits, row.emits_on_refusal, row.draw_kinds, row.access_kinds)):
            out[(a.verb, e.kind)] += 1
    return out


def graded_loss(act, events) -> bool:
    """Is `act` a GRADED LOSS: the contest ran and went against the actor, which `emits_on_refusal`
    records but is not a refusal (`04 §C.4`). True when the act's row has a kind in BOTH `emits` and
    `emits_on_refusal`, `events` (the Events the act emitted) hold at least one refusal-kind Event,
    EVERY refusal-kind Event carries `degree == "Failure"`, and at least one of those kinds is in
    `emits`: no row shares a kind between the two today, so none is one. A refusal at
    admission carries no degree (`None`), so it is not a graded loss: the `degree` test is what
    separates the two, and the kind alone cannot."""
    row = VERB_TABLE.get(act.verb)
    if row is None:
        return False
    emits, on_refusal = set(row.emits or ()), set(row.emits_on_refusal or ())
    if not (emits & on_refusal):
        return False
    ref = [e for e in events if e.kind in on_refusal]
    return bool(ref) and all(e.degree == "Failure" for e in ref) \
        and any(e.kind in emits for e in ref)


def graded_losses(w: World, n: int) -> list:
    """The acts of the act store that are a `graded_loss`, over the same store and the same id
    derivation as `attempts`. Every one is also a `both` act (`made and refused`), because a graded
    loss has a kind in both columns."""
    by_id = {e.id: e for e in w.log}
    out = []
    for a in tuple(w.acts):
        row = VERB_TABLE.get(a.verb)
        if row is None:
            continue
        evs = [by_id[i] for k in (row.emits_on_refusal or ()) for t in range(n + 1)
               if (i := _emission_id(w, t, a, k)) in by_id]
        if graded_loss(a, evs):
            out.append(a)
    return out


# REM-13. THE GRADED BANDS, BY VERB, AND THE ROWS THAT EMIT AND WRITE NOTHING. Three readers over
# what the game already holds; none writes, none is read by the game.

NO_ACT = "(no act)"


def seats(w) -> dict:
    """`{person id: [office id, ...]}` — every live `hold` whose object is an OFFICE and whose
    subject is a person. A `hold` on a Record or a Rung is not a seat and is not counted."""
    out: dict = defaultdict(list)
    for t in w.tenures:
        if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons:
            out[t.subject].append(t.object)
    return dict(out)


def refusal_sets(w, n: int) -> tuple:
    """`(refused, graded)`, two frozensets of act ids over the ACT STORE of `w` after `n` seasons.
    An act is REFUSED when `corpus_run.attempts`' `refused` tuple for it is non-empty -- any Event of
    one of its row's `emits_on_refusal` kinds is in the log, the driver's rule (`loop/driver.py`), so a
    graded loss counts as refused. `graded` is `corpus_run.graded_losses`: the refused acts that are
    losses of a contest rather than refusals (every one of them is also in `refused`). Neither reads
    `attribute`'s `made`, which counts a graded loss as made too. Reads only."""
    refused = frozenset(a.id for a, _made, ref in attempts(w, n) if ref)
    return refused, frozenset(a.id for a in graded_losses(w, n))


def degrees_by_verb(log, act_of: dict) -> dict:
    """`{verb: {degree: n}}` over the graded Events of `log` (an Event carries a `degree` only when
    the fold took the contest branch), each credited to the verb of its act, resolved through
    `act_of` (Event id -> Act, `SeasonDriver.act_of`; `storybar.read`'s precedent). A graded Event
    `act_of` holds no act for is credited to `NO_ACT` rather than dropped, so the per-verb totals sum
    to the unkeyed total by construction and the sum control can fail only if this reader does."""
    out: dict = {}
    for e in log:
        deg = getattr(e, "degree", None)
        if not deg:
            continue
        a = act_of.get(e.id)
        verb = a.verb if a is not None else NO_ACT
        bucket = out.setdefault(verb, Counter())
        bucket[str(deg)] += 1
    return {v: dict(c) for v, c in out.items()}


def bands_that_differ(table=None) -> dict:
    """`{verb: bool}` for each CONTESTED row (`writes_by_degree` is the degree-keyed shape the loader
    requires of a `contests:` row): do at least two of its bands' `VerbRow.writes_at` differ. False
    is a contest whose every band writes the same thing -- the band is graded and then decides
    nothing the row writes (`speak`, whose bands all write nothing, reads False)."""
    table = VERB_TABLE if table is None else table
    return {v: len({tuple(r.writes_at(d)) for d in r.writes_by_degree}) >= 2
            for v, r in table.items() if r.writes_by_degree}


def deposit_only_rulings() -> dict:
    """`{verb: ruling}`: the rows a ruling says are deposit-only (their product is a Claim minted at
    WITNESS, not a typed write). `tell` (`G1`); the graded inquiries (FI-01, RS-21 item 1), read from
    `rosters.yaml: graded_tasks` (its `form: inquiry` rows, B07.01) and not listed here."""
    return {"tell": "G1", **{v: "RS-21 item 1 (FI-01)" for v, r in GRADED_TASKS.items() if r.get("form") == "inquiry"}}


def emits_and_writes_nothing(table=None, effects=None, rulings=None) -> dict:
    """`{verb: tag}` for each row that EMITS (a kind at some band, or flat), WRITES nothing at every
    band (`writes_at` empty for each declared band; the flat `writes` when the row is not degree-
    keyed) and has no `EFFECTS` body. `tag` is `"deposit-only by ruling"` where `rulings` names the
    verb, else `"untagged"`. A contested row that is `untagged` is `04` PART D row 30a's defect in
    substance (`speak`); this reader reports it and decides nothing."""
    table = VERB_TABLE if table is None else table
    effects = EFFECTS if effects is None else effects
    rulings = deposit_only_rulings() if rulings is None else rulings
    out = {}
    for v, r in table.items():
        # `VerbRow.writes` and `.emits` are the UNION over every degree branch (`data/verbs.py`)
        if r.writes or v in effects or not r.emits:
            continue
        out[v] = "deposit-only by ruling" if v in rulings else "untagged"
    return out


def told_redeposits_in(ledger) -> int:
    """How many `told_by` claims in one person's `ledger` arrived when he ALREADY HELD the same
    triple untold -- one belief stored twice, which the told channel's deposit-time guard in
    `loop/witness.py` forbids (a held copy with an empty chain always skips the telling).

    ⚠ DEPOSIT ORDER IS READ OFF THE CLAIM, NEVER OFF ITS LEDGER POSITION. The ledger is not kept in
    arrival order: `state/ledgers.py::evict_over_cap` sorts it in place by `confidence * (when + 1)`
    whenever it overflows its cap (`queries/world_q.py::wounded_with`: "position is NOT arrival
    order"), so comparing positions can put a firsthand claim after a telling it preceded and miss a
    true redeposit. `Claim.when` is the tick of DEPOSIT: every deposit in `loop/witness.py` stamps
    `w.tick`, and `_refract` / `_credit` replace only `confidence`. `Claim.lap`, the day, orders deposits
    within a tick (`state/carriers.py::Claim`). So a told claim is counted when an untold claim of
    its triple was deposited at an EARLIER OR EQUAL `(when, lap)`.
    ⚠ A TIE COUNTS. No field orders two deposits of one `(when, lap)` (the id is a hash), so a told
    claim sharing its day with a firsthand copy is counted as a redeposit: the counter's reader
    asserts zero, and a detector that cannot see the order must not resolve the tie in the
    defect's favour. A told claim whose holder saw the same thing only on a LATER day is not a
    redeposit (B01a.99: EMG-C3, drawn sheets, told at `when` 2, firsthand at 3 and 5) and is not
    counted. The planted ledgers in `engine/season/tests/test_told_by_counter.py` are its falsifier."""
    first_own, told = {}, []
    for c in ledger:
        key = (c.subject, c.predicate, c.value)
        if c.source == "told_by":
            told.append((key, (c.when, c.lap)))
        elif key not in first_own or (c.when, c.lap) < first_own[key]:
            first_own[key] = (c.when, c.lap)
    return sum(1 for key, at in told if key in first_own and first_own[key] <= at)


def run_case(case: dict, seed: int = 0, lane: str = "NPC", seasons_cap: int | None = None, permutations: int = SHUFFLES) -> dict:
    case = apply_rescale(case)
    scale, cid = str(case.get("scale")), case["id"]
    authored = AUTHORED.get(str(cid))                # B39.11: a case with a `setup:` is built and played by it (`build_case`, `case_chooser`)
    setup = authored.setup if authored is not None else None
    # a `realm` base is no rung chain: the case's `scale:` names the template's ladder and the realm has its own (`build_realm`)
    if scale not in set(RUNG_KINDS) and (setup is None or setup["base"] != "realm"):
        return dict(id=cid, scale=scale, status="UNREPRESENTABLE", executed=[], refused=[],
                    seasons=0, why=f"`scale: {scale}` is not a rung kind", checks={})
    n = seasons_for(case, seasons_cap)
    w = None
    try:
        w = build_case(case, seed)            # inside the `try`: a build that refuses (a prehistory act the fold rejects) is this case's gap, not the run's end
        d = SeasonDriver(w)
        ch = case_chooser(w, setup)
        for _ in range(n):
            # `H-87` -- S39.3 gives the contest depth cap NO DEFAULT, so an uncapped call raised
            # `Forbidden` before `contest()` was ever entered, for every case reaching a contested
            # act. `w.fixtures.get(...)`, not a literal -- `DEFAULT_FIXTURES.contest_max_depth`
            # is the one registered number (§0.05).
            d.season(ch, question=None,
                    contest_max_depth=w.fixtures.get("contest_max_depth"))
    except InstrumentDefect as e:
        # ⚠ THE TWO BUCKETS ARE SHAPE'S OWN, NOT A SECOND TAXONOMY (§8). `shape.py` states why the
        # split matters: a call-site bug landing in the design column *"corrupts the measurement in
        # the direction that flatters it"*. Rev 1 merged them and labelled the merged bucket
        # "an INSTRUMENT defect", which mis-attributes every design gap the fold can raise.
        return dict(id=cid, scale=scale, status="INSTRUMENT-DEFECT", executed=[], refused=[],
                    seasons=n, why=f"{type(e).__name__}: {e}", checks={"R1": False})
    except (ShapeGap, Unspecified, Forbidden, NoProducer) as e:
        if w is None and not (setup or {}).get("prehistory"):
            raise                             # a refused build of a case with no opening acts still raises (`test_scale_of_rung`)
        return dict(id=cid, scale=scale, status="DESIGN-GAP", executed=[], refused=[],
                    seasons=n, why=f"{type(e).__name__}: {e}", checks={"R1": False})
    # REM-10: `refused` reads the ACT STORE, not the fold set -- a contested act refused at admission is
    # an attempt that `d.resolved` never held, so R-05's `refused` class read it as never attempted.
    # `executed` STAYS ON THE FOLD SET: `_attribute_acts`'s made rule reads a refusal whose kind is also
    # an `emits:` kind as made, so over the act store an admission refusal of such a row would read as an
    # execution (measured on the 143 worlds when `examine` was one: 0 -> 85 worlds executing, every one refused at admission).
    ok = sorted({a.verb for a, made, _ in attribute(w, d, n) if made})
    no = sorted({a.verb for a, _, refused in attempts(w, n) if refused})
    # ---- `W18`: §6.1's R1/R3/R4/R5 and §6.2's A1, computed. R2/A2/A3 are NOT-COMPUTABLE.
    w2 = build_case(case, seed)
    before = dict(w2.fixtures.reads)         # the fixtures the replay world reads (a realm's are a sweep of the default's, with a counter of its own; a template's is the default's, shared)
    d2 = SeasonDriver(w2)
    ch2 = case_chooser(w2, setup)
    try:
        for _ in range(n):
            # ⚠ THE SAME FIXTURE, ON BOTH CALL SITES. A cap on the measured run and not the R4
            # replay (or vice versa) would make the two runs different EXPERIMENTS -- one
            # reaching the contest seam and one refusing before it -- and R4 would then be
            # comparing a hash that never got a chance to diverge against one that did.
            d2.season(ch2, question=None,
                     contest_max_depth=w2.fixtures.get("contest_max_depth"))
        r4 = w2.content_hash() == w.content_hash()
    except Exception:
        r4 = False
    read = [k for k, c in w2.fixtures.reads.items() if c > before.get(k, 0)]
    sites = _register_sites()
    checks = {
        "R1": True,
        "R3": _r3_propagates(w, d),
        "R4": r4,
        "R5": all(k in sites for k in read) if read else None,
        "A1": _span_status(case),
    }
    # §6.1's statuses. `RUNS` needs R2, which is NOT-COMPUTABLE — so a case that passes everything
    # computable is `RUNS-UNDECLARED`, which is the honest name for it and exists because the first
    # draft had no status a case could occupy today.
    core = checks["R1"] and checks["R4"] and (checks["R5"] is not False)
    beats = None
    if not core:
        status = "HALTS"
    elif lane == "ARC" and checks["A1"] == "SPAN-UNAUTHORED":
        status = "SPAN-UNAUTHORED"
    elif authored is not None and authored.beats:
        # B39.11: an authored case's status is its BEATS (`R2` is computable for it), and loses `RUNS-UNDECLARED`: a beat the log holds is
        # what a case declares. A beat that also holds in the off-arm is no evidence of the setup: `BEATS-UNCONTROLLED`, not a pass.
        try:
            beats = _read_beats(case, seed, n, authored, w, d, permutations)
        except InstrumentDefect as e:
            return dict(id=cid, scale=scale, status="INSTRUMENT-DEFECT", executed=[], refused=[], seasons=n,
                        why=f"the controls: {type(e).__name__}: {e}", checks={"R1": False})
        except (ShapeGap, Unspecified, Forbidden, NoProducer) as e:
            return dict(id=cid, scale=scale, status="DESIGN-GAP", executed=[], refused=[], seasons=n,
                        why=f"the beats: {type(e).__name__}: {e}", checks={"R1": False})
        held = sum(1 for r in beats["on"] if r.held)
        checks["R2"] = held == len(beats["on"]) and not beats["uncontrolled"]
        status = ("BEATS-UNCONTROLLED" if beats["uncontrolled"] else f"BEATS {held}/{len(beats['on'])}")
    elif checks["R3"]:
        status = "RUNS-UNDECLARED"
    else:
        status = "RUNS-ALONE-UNDECLARED" if ok else "NO-EXECUTION"
    # `U1` / R-09: the bands the seam's provider resolved in this case. An Event carries a
    # `degree` only when the fold took the CONTEST branch and `degree_of` read one off the
    # subsystem's own result — so this is a count of rolls that happened, not of acts attempted.
    degrees = Counter(str(e.degree) for e in w.log if getattr(e, "degree", None))
    # REM-13: the same graded Events, credited to the verb of each one's act (`d.act_of`).
    by_verb = degrees_by_verb(w.log, d.act_of)
    # `ED-IN-0222`: HOW EACH BELIEF IN THIS WORLD WAS COME BY. `rosters.yaml: claim_sources`
    # declares four and the loop wrote one until the told channel landed, which is a fact about
    # the GAME that no instrument reported -- so a claim about it could not be reproduced from
    # the tree, and `tools/ci_claim_provenance_check.py` is right to refuse one that cannot be.
    # ⚠ COUNTED PER WORLD AND SUMMED BY THE CALLER, like `degrees` above, rather than recomputed
    # from a second walk: the ledgers are this world's and the report is the corpus's.
    # ⚠ ONE PERSON LOOP, NOT THREE. `sources`, `told_holders` and `told_redeposits` were three
    # independent `for p_ in w.persons.values(): for c in p_.ledger` passes over the same pairs,
    # run once per corpus case (up to 143 a run). Each ledger is now walked twice: once for its
    # sources (which give `told_holders`), once by `told_redeposits_in`, the redeposit count's one
    # owner (its docstring says how it reads deposit order: the ledger itself is not in it).
    sources, told_holders, told_redeposits = Counter(), 0, 0
    for p_ in w.persons.values():
        mine = Counter(c.source for c in p_.ledger)
        sources.update(mine)
        told_holders += 1 if mine["told_by"] else 0
        told_redeposits += told_redeposits_in(p_.ledger)
    # ⚠ THE REDEPOSIT COUNT IS THE ONE THAT CAUGHT A REAL DEFECT, so it is reported rather than
    # left to a probe. A `told_by` claim whose triple the hearer ALREADY HELD firsthand WHEN IT
    # ARRIVED is one belief stored twice — it tells them nothing and takes a `ledger_cap` slot from
    # a claim that would have. The first cut of the told channel deposited 180 and **175 were
    # this**; the corpus is where that is visible, because `build_world(0)` produces none. A told
    # claim whose holder SAW the same thing only LATER is not one (B01a.99: EMG-C3, drawn sheets,
    # told at `when` 2, firsthand at 3 and 5): no deposit-time guard can prevent it, and the
    # counter does not count it.
    # `17`: the cast entries that name a player and so were NOT seated, by `who` -- the PLAN's
    # *"reported `WAITS-ON-PLAYER` naming the entry that caused it"*. Read through `seating`, the
    # same resolver `build_at` seats from, so the two cannot disagree about who was left out.
    return dict(id=cid, scale=scale, status=status, executed=ok, refused=no, seasons=n,
                why="", checks=checks, degrees=dict(degrees), degrees_by_verb=by_verb,
                claim_sources=dict(sources), persons=len(w.persons),
                told_holders=told_holders, told_redeposits=told_redeposits,
                waits_on_player=[str(e["who"]) for e in seating(case)[1]], beats=beats)


def planted_control(seed: int = 0) -> tuple:
    """`W18`'s CONTROL, and the only clause of its proof that demonstrates sensitivity.

    ⚠ PRINTING ZERO WHERE ZERO IS ENTAILED IS NOT A CONTROL (§0.1 pt 4). The first draft called it
    one. This plants a second person's Act caused by the first person's act and asserts `R3` flips
    false -> true; without it the instrument has shown only that it can print a number.

    Returns `(before, after)`."""
    case = next(c for c in R.load_cases("NPC") if str(c.get("scale")) in set(RUNG_KINDS))
    w = build_at(case, seed)
    d = SeasonDriver(w)
    before = _r3_propagates(w, d)
    # Two acts, two actors, the second caused by the first. Hand-built: the point is to prove the
    # DETECTOR works, not that the loop produces one -- the loop producing one is `W24`/`W25`.
    a1 = Act(id="ctl_a", actor="p_a", verb="speak")
    a2 = Act(id="ctl_b", actor="p_b", verb="speak")
    d.resolved.extend([a1, a2])
    k = VERB_TABLE["speak"].emits[0]
    # G1b: `Event.subject` is deleted, so each carries what it is about as a change (`P.about`).
    # `_r3_propagates` reads neither -- it attributes by the fold's id derivation -- so this keeps
    # the planted Events anchored for every OTHER reader of the log without moving the control.
    e1 = Event(H(w.world_seed, 0, "p_a", f"{k}:{a1.id}"), k, [P.about(w, "p_a")], [ROOT], 0)
    e2 = Event(H(w.world_seed, 0, "p_b", f"{k}:{a2.id}"), k, [P.about(w, "p_b")], [e1.id], 0)
    w.log.extend([e1, e2])
    return before, _r3_propagates(w, d)


def main(seed: int = 0, seasons_cap: int | None = None) -> int:
    rows = []
    for lane in ("NPC", "ARC"):
        for c in R.load_cases(lane):
            start = time.monotonic()
            r = run_case(c, seed, lane, seasons_cap); r["lane"] = lane; rows.append(r)
            # one line as each case finishes, flushed: the run is long, and this says where it is
            print(f"  {r['id']:12} {lane}  {time.monotonic() - start:7.1f}s  {' '.join(r['why'].split()) or 'built'}", flush=True)
    by = Counter(r["status"] for r in rows)
    print(f"CORPUS RUN — {len(rows)} cases, seed {seed}, seasons from `temporal.span_seasons`"
          + (f", capped at {seasons_cap}" if seasons_cap is not None else ""))
    for k, v in sorted(by.items()):
        print(f"  {k:18} {v}")
    un = Counter(r["scale"] for r in rows if r["status"] == "UNREPRESENTABLE")
    if un:
        print(f"  unrepresentable scales: {dict(un)}")
    # ⚠ THE DISCRIMINATION MEASUREMENT, which is what explains a single executed set across many
    # different worlds. §F2 ranks candidates by `Σ conviction[axis] · alignment(verb, axis)`, and
    # `alignment` is SPARSE with `default_cell: 0.0` — so a person's convictions separate only the
    # handful of (verb, axis) pairs the table actually carries. Every other candidate scores
    # identically and `sorted(..., key=(-score, c.verb, c.subject))` breaks the tie ALPHABETICALLY
    # BY VERB NAME. Reported rather than inferred, because "the worlds agree" is worthless without
    # saying WHY they agree (`H-97`).
    sep = []
    excluded: set = set()
    celled = celled_verbs()          # ALIGNMENT is not rebound inside this loop: read it once
    for c in R.load_cases("NPC") + R.load_cases("ARC"):
        if str(c.get("scale")) not in set(RUNG_KINDS):
            continue
        w2 = build_at(c, seed); w2.step = Step.DELIBERATE
        pr = w2.persons["p_a"]
        qs = questions_for(w2, pr)
        vw = decision.assemble(pr, qs[0] if qs else None, w2.fixtures.get("view_k"))
        cd = decision.opening_set(pr, vw, qs[0], w2.fixtures) if qs else []
        # ⚠ `U3`: THROUGH THE PROJECTION, AND VIA `decision.project` RATHER THAN A SECOND COPY
        # OF IT. This read `pr.convictions.get(a)` for each AXIS `a`, which was correct while the
        # conviction dict was keyed by axis; after the swap that lookup misses on every person and
        # this line would report a flat `0 of N` — a measurement silently reading zero, which is
        # the failure mode `H-97` exists to report on. `make_chooser` scores the same way (§8: the
        # rule lives once), so this instrument and the chooser were written to agree (CR-17 added `odds_weight` to the chooser's term, which
        # this sum lacks; the NONZERO count differs only where a believed chance is exactly 0) -- and
        # it passes the same `scar_weight_shift` arm `make_chooser` does, or a non-zero arm would
        # score here at the unshifted weights while the chooser read the shifted ones.
        axis_w = decision.project(pr, w2.fixtures.get("scar_weight_shift"), hold=w2.fixtures.get("scar_hold"), mass=w2.fixtures.get("scar_primary_mass"))
        # G-1 [medium; Jordan to correct]: the denominator is the candidates whose verb has a celled
        # axis (`data/verbs.py::celled_verbs`, which holds the reasoning); both figures are printed.
        cc = [x for x in cd if x.verb in celled]
        nz = sum(1 for x in cc if any(axis_w[a] * align(x.verb, a) for a in PURSUIT_AXES))
        sep.append((nz, len(cc), len(cd)))
        excluded.update(x.verb for x in cd if x.verb not in celled)
    if sep:
        print(f"\n  RANKING DISCRIMINATION   {min(s[0] for s in sep)}..{max(s[0] for s in sep)} "
              f"(numerator) of {min(s[1] for s in sep)}..{max(s[1] for s in sep)} (denominator: "
              f"candidates whose verb has >= 1 celled axis; {min(s[2] for s in sep)}.."
              f"{max(s[2] for s in sep)} candidates in all) carry a nonzero pursuit score; the "
              f"rest TIE and the tie is broken BY THE DRAW (U4/H-96), not by the verb's name")
        print(f"  RANKING EXCLUDES         {sorted(excluded)} (no celled axis: declared `uncelled:` or all-`null`)")
    # ⚠ A CASE THAT EXECUTED, WHATEVER ITS BAR STATUS. `W18` renamed the statuses (`RAN` became
    # `RUNS-UNDECLARED` / `RUNS-ALONE-UNDECLARED`), and this filter still named the old ones — so
    # the verb counts went to 0 of 32 the moment the bar landed, silently, because an empty set has
    # no obvious tell. Keyed on `checks["R1"]` now, which is the property meant all along: the run
    # completed. Caught by reading the output rather than by a test, which is the honest account.
    live = [r for r in rows if r.get("checks", {}).get("R1") is True]
    sigs = {tuple(r["executed"]) for r in live}
    print(f"\n  DISTINCT WORLDS RUN      {len(live)} (scales {sorted({r['scale'] for r in live})}, "
          f"season counts {sorted({r['seasons'] for r in live})})")
    print(f"  DISTINCT EXECUTED SETS   {len(sigs)}")
    # ⚠⚠ `U1` / R-09: THE BANDS THE SEAM ACTUALLY RESOLVED, AND THIS LINE IS THE MILESTONE'S OWN
    # OBSERVABLE. Before `U1` nothing in this instrument produced a margin, so `degree_of` was a
    # reader with no producer (`H-98`) and this histogram was necessarily empty. It is not a count
    # of contested ACTS — an act whose precondition fails never reaches the seam — but of rolls
    # that completed and were graded through `degree_from_net`, the tree's single ladder.
    # ⚠ AND IT MUST MOVE WITH THE RUN SEED. If the histogram at `corpus_run 7` matches this one,
    # the generator is not being constructed from the run seed and a same-seed determinism test
    # cannot see it — which is why the acceptance runs two seeds rather than one twice.
    _deg = Counter()
    for r in live:
        _deg.update(r.get("degrees") or {})
    print(f"  DEGREES RESOLVED         {dict(sorted(_deg.items())) or '{} — no contest completed'}")
    # REM-13. THE SAME GRADED EVENTS, BY THE VERB THAT MADE THEM. The pooled histogram above cannot say
    # which verb's rolls it is: a `tell` that lost and a `fight` that lost read alike. Each row keys on
    # the Event's act (`d.act_of`), and the CONTROL line below sums the table against the total.
    _bv: dict = {}
    for r in live:
        for v, ds in (r.get("degrees_by_verb") or {}).items():
            _bv.setdefault(v, Counter()).update(ds)
    print("  DEGREES RESOLVED BY VERB" + ("" if _bv else " {} — no contest completed"))
    for v in sorted(_bv):
        print(f"     {v:24} {sum(_bv[v].values()):6}  {dict(sorted(_bv[v].items()))}")
    _bv_total = sum(sum(c.values()) for c in _bv.values())
    print(f"     CONTROL — per-verb sum {_bv_total} vs DEGREES RESOLVED total {sum(_deg.values())}: "
          f"{'equal' if _bv_total == sum(_deg.values()) else '⚠ NOT EQUAL'}")
    # REM-13, the two STATIC lines: read off the verb table, not off a run.
    _bd = bands_that_differ()
    print(f"  BANDS THAT DIFFER        {' · '.join(f'{v} {_bd[v]}' for v in sorted(_bd))}  "
          f"(per contested row: do >= 2 bands' `writes_at` differ)")
    _eo = emits_and_writes_nothing()
    print(f"  EMITS AND WRITES NOTHING {len(_eo)} rows — emitted at some band, empty `writes_at` at "
          f"every band, no `EFFECTS` body:")
    for _tag in ("deposit-only by ruling", "untagged"):
        _vs = sorted(v for v, t in _eo.items() if t == _tag)
        print(f"     {_tag:24} {len(_vs)}  "
              f"{[v + ' [contested]' if v in _bd else v for v in _vs]}")
    # `ED-IN-0222`. THE LINE THAT MAKES A CLAIM ABOUT BELIEF TRANSMISSION REPRODUCIBLE.
    # `rosters.yaml: claim_sources` declares four values; a run that reports three zeros is
    # reporting a hole, and one that reports none lets a session assert any number it likes.
    _src, _persons, _holders = Counter(), 0, 0
    for r in live:
        _src.update(r.get("claim_sources") or {})
        _persons += r.get("persons") or 0
        _holders += r.get("told_holders") or 0
    print(f"  CLAIMS BY SOURCE         {dict(sorted(_src.items()))} — of the four "
          f"`claim_sources`; {_holders} of {_persons} person-instances hold a `told_by`")
    # `17`: printed ONLY WHERE A CAST NAMES A PLAYER, so a corpus with none prints exactly what it
    # printed before this line existed.
    _waits = {r["id"]: r["waits_on_player"] for r in live if r.get("waits_on_player")}
    if _waits:
        print(f"  WAITS-ON-PLAYER          {len(_waits)} cases name a player the engine does not "
              f"supply: {_waits}")
    ever = sorted({v for r in live for v in r["executed"]})
    tried = sorted({v for r in live for v in r["refused"]})
    foldable = set(resolvable_verbs())
    print(f"\nVERBS THAT EXECUTED : {len(ever)} of {len(VERB_TABLE)} — {ever}")
    print(f"VERBS ONLY REFUSED  : {len(set(tried) - set(ever))} — {sorted(set(tried) - set(ever))}")
    print(f"\nWHERE THE {len(VERB_TABLE)} GO: {len(set(VERB_TABLE) - foldable)} have no "
          f"predicate/effect · {len(foldable - set(ever) - set(tried))} foldable but never even "
          f"attempted ({sorted(foldable - set(ever) - set(tried))}) · "
          f"{len(set(tried) - set(ever))} attempted and always refused · {len(ever)} executed")

    # ---- `W18`: THE BAR, per lane (`PLAN.md` §6.1 / §6.2) --------------------
    # [JUSTIFIED: a TERMINAL RULE WIDTH -- presentation, not a mechanical quantity. Nothing reads it and no value in the game depends on it; it is here because the fabrication gate counts every integer literal and a bare 72 is indistinguishable from a fitted threshold to a scanner]
    print("\n" + "=" * 72)
    print("THE BAR — `PLAN.md` Part 6.  Two counts, one per lane, NEVER averaged (`G10`):")
    print("  the NPC number counts PROPAGATION; the ARC number counts ENDINGS.")
    for lane in ("NPC", "ARC"):
        ls = [r for r in rows if r["lane"] == lane]
        st = Counter(r["status"] for r in ls)
        headline = "RUNS" if lane == "NPC" else "ENDS"
        # ⚠ `RUNS` / `ENDS` ARE NOT ASSIGNED STATUSES. `_case_status` emits only HALTS,
        # SPAN-UNAUTHORED, RUNS-UNDECLARED, RUNS-ALONE-UNDECLARED, NO-EXECUTION,
        # UNREPRESENTABLE, INSTRUMENT-DEFECT and DESIGN-GAP -- so `st.get(headline, 0)` returned
        # a CONSTANT 0 for every corpus, every seed, and was read off as a measurement of the
        # loop (it was quoted as one in PR #368's body and again at adoption). §0.1 pt 4: a
        # number without a control is not a measurement. The bar depends on `R2`, which is
        # NOT-COMPUTABLE, so the honest print is the reason -- not a zero that cannot move.
        blocked = NOT_COMPUTABLE.get("R2" if lane == "NPC" else "A2")
        print(f"\n  {lane}  ({len(ls)} cases)     ** {headline} = NOT-COMPUTABLE "
              f"-- closed by {blocked} **")
        for k, v in sorted(st.items(), key=lambda kv: -kv[1]):
            print(f"     {k:24} {v}")
        live = [r for r in ls if r["checks"]]
        for c in ("R1", "R3", "R4", "R5"):
            n = sum(1 for r in live if r["checks"].get(c) is True)
            print(f"     check {c}: {n} of {len(live)} pass")
            # IN-43: the count says THAT a case failed, not WHICH. Same `live` set as the count.
            failing = [r["id"] for r in live if r["checks"].get(c) is not True]
            print(f"     check {c} not True: {', '.join(failing) if failing else 'none'}")
    # B39.11: printed ONLY WHERE A CASE IS AUTHORED, so a corpus with none prints exactly what it printed before this block existed.
    authored_rows = [r for r in rows if r.get("beats")]
    if authored_rows:
        print("\n  AUTHORED CASES — each beat read off the log (`CORE_case`); the off-arm is the same case minus the setup element `off_arm:` names:")
        for r in authored_rows:
            on, off, bt = r["beats"]["on"], r["beats"]["off"], r["beats"]
            print(f"     {r['id']:12} {r['status']:20} on-arm {sum(1 for x in on if x.held)}/{len(on)} beats held; "
                  + ("off-arm not stated" if off is None else f"{sum(1 for x in off if x.held)} held in the off-arm")
                  + f"; null (shuffled causes): {len(bt['null'])} of {bt['caused']} `caused_by` beats held"
                  + (f"; cast shuffle: {dict(bt['shuffled'])} held of {bt['permutations']} permutations" if bt["shuffled"] else "; the cast shuffle did not run (no actor-keyed beat, or permutations=0)")
                  + (f"; UNCONTROLLED: {bt['uncontrolled']}" if bt["uncontrolled"] else ""))
    b, a = planted_control(seed)
    print(f"\n  CONTROL — planted cross-person edge: R3 {b} -> {a}  "
          f"{'(the detector works)' if (not b and a) else '⚠ THE CONTROL DID NOT FIRE'}")
    print("\n  NOT-COMPUTABLE — reported, never scored:")
    for k, why in NOT_COMPUTABLE.items():
        print(f"     {k}: closed by {why}")
    return 0


def parse_argv(argv: list[str]) -> tuple[list[int], int | None]:
    """`[seed] [--seasons N]`: the positional seed as before; `--seasons N` caps every case at N seasons.
    A bad value, a second seed or a missing number exits with argparse's message."""
    ap = argparse.ArgumentParser(prog="corpus_run", add_help=False)
    ap.add_argument("seed", type=int, nargs="?")
    ap.add_argument("--seasons", type=int)
    ns = ap.parse_args(argv)
    if ns.seasons is not None and ns.seasons < 1:
        ap.error("--seasons must be at least 1")
    return ([] if ns.seed is None else [ns.seed]), ns.seasons




# ---------------------------------------------------------------------------------------------
# WHICH RECORD A RECEIPT WROTE (`_Records`, moved here from `harness/arc.py`) AND WHICH WRITES END SOMETHING (B36.04).
# ---------------------------------------------------------------------------------------------

class _Records:
    """Which `(kind, field)` a Receipt wrote and whose it is, for one world (see the module docstring)."""

    def __init__(self, w):
        self.w = w
        self.tenure_subject = {t.id: t.subject for t in w.tenures}
        self._holder = None
        self._kinds_of_field: dict = defaultdict(set)
        for (kind, field) in MATRIX:
            self._kinds_of_field[field].add(kind)

    def _claim_holder(self) -> dict:
        if self._holder is None:
            self._holder = {c.id: p.id for p in self.w.persons.values() for c in p.ledger}
        return self._holder

    def of(self, r, ev) -> tuple:
        """`((kind or None, field), owner)` for Receipt `r` carried by Event `ev`."""
        sub, field = r.subject, r.field
        if sub in self.tenure_subject and ("Tenure", field) in MATRIX:
            return ("Tenure", field), self.tenure_subject[sub]
        cls = self.w.class_of(sub)
        if cls is not None and (cls, field) in MATRIX:
            return (cls, field), sub
        kinds = self._kinds_of_field.get(field, ())
        if len(kinds) > 1:
            kinds = {k for k in kinds if ev.kind in MATRIX[(k, field)].emits}
        if len(kinds) == 1:
            kind = next(iter(kinds))
            # a claim deposit's id is the claim's, not the holder's: the owner is whose ledger holds it
            owner = self._claim_holder().get(sub, sub) if field == "claim_ledger" else sub
            return (kind, field), owner
        return (None, field), sub



#: The cells whose write can END something (B36.04): a Tenure's `until`, a person's, rung's or office's existence, a
#: docket item. WHICH WRITES OF THEM END IT, and which begin it, is `closed_by`'s direction test, never the cell: a
#: `tenure.opened` and an `office.established` write the same cells a `tenure.closed` and a death do (measured at 74607db, seed 0, two
#: seasons: 6 of the 15 writes of these cells open something). (Every cell is a key of the write matrix; `_Records.of` returns nothing else.)
CLOSE_CELLS = frozenset({("Tenure", "until"), ("Person", "exists"), ("DocketItem", "matter"),
                         ("Rung", "exists"), ("Office", "exists")})


def act_first_tick(w, log) -> dict:
    """`{act id: the tick of the first Event of `log` that names it}`: what tells a close the act made itself (its first tick)
    from MATTER's later maturing of a term it declared, the one owner for `closed_by` and `chronicle.tenure_changes_by_cause`."""
    first_at: dict = {}
    for ev in log:
        if (a := causing_act(w, ev)) is not None:
            first_at[a.id] = min(first_at.get(a.id, ev.emitted_at), ev.emitted_at)
    return first_at


def death_key(e) -> tuple:
    """`(causes, tick)`: what a death write stamps alike on its `person.died` and the `tenure.closed` carrying the seats it empties
    (`state/gate.py::death_subjects`: one write, so one `causes` and one tick). The one pairing of a death with its closings, read by
    `chronicle.tenure_changes_by_cause` and `death_seats`."""
    return (tuple(e.causes), e.emitted_at)


def death_seats(w, log=None) -> dict:
    """`{person.died Event id: frozenset of Office ids}` over `log` (default `w.log`): the seats each death emptied, read off the LOG,
    because a dead man's `hold` Tenures leave `w.tenures` with him (`World.remove_person`). A `tenure.closed` is a death's when it shares
    the death's `death_key`, and its seats are the receipts that name an Office (`Subject.seat`, minted by a death write alone). Two deaths
    may share a key (MATTER's bodies clock writes `causes=[ROOT]` for each); a write emits its `person.died` before its `tenure.closed`
    (`World.write`), so a closing belongs to the LATEST death of its key before it in the log. [ASSUMPTION; medium; Jordan to correct;
    revert: any death of the key, which reads a commoner dying beside a lord at one tick as a leader]. Reads only."""
    latest: dict = {}
    out: dict = {}
    for e in (w.log if log is None else log):
        if e.kind == PERSON_DIED:
            latest[death_key(e)] = e.id
            out[e.id] = set()
        elif e.kind == TENURE_CLOSED and (d := latest.get(death_key(e))) is not None:
            out[d] |= {c.subject for c in e.changes if c.subject in w.offices}
    return {d: frozenset(s) for d, s in out.items()}


def closed_by(w, log=None) -> dict:
    """`{Event id: "act" | "term" | "threshold"}` over the Events of `log` (default `w.log`) that END something: an Event
    one of whose Receipts writes a `CLOSE_CELLS` cell IN THE CLOSING DIRECTION. ONE RULE for who ended it, read off the log
    through `attribution.causing_act` (the driver's `act_of` is the same act on a played run): by ACT when the Event names an
    act and falls on the tick of that act's first Event (the act made it); by TERM when it is a `tenure.closed` that names an
    act on a LATER tick (MATTER's maturing of a declared term closes with `causes=[term.declared_by]`, the declaring act's
    id, so only the tick tells it from a close the act made itself, as `chronicle.tenure_changes_by_cause` reads it); else by
    THRESHOLD (a matter lapsing, a body falling).
    DIRECTION, by cell (the cell alone cannot say): an existence cell (`Person`, `Office`, `Rung`) closes when the Receipt's
    `mode` is `delete`; a Tenure's `until` closes unless the Event is of the kind the write matrix gives the Tenure's OPENING
    (`MATRIX[("Tenure", "since")].emits`, `tenure.opened`: a conferral writes `until` on the edge it opens) and, while the Tenure is still in the world, only when its `until` is the Event's own tick (`succeed` and `revoke ... keeps` carry an `until` receipt and close nothing; a Tenure gone with its dead holder falls back to the kind test); a `DocketItem`
    write closes when the Event's kind is in the `matter.` family (`matter.lapsed`, `matter.determined`; `docket.formed`
    opens). [ASSUMPTION; medium; Jordan to correct: the docket test is by kind family because the gate's Receipt carries no
    direction for that cell (`delta` is `None`).] Reads only."""
    records = _Records(w)
    opening = frozenset(MATRIX[("Tenure", "since")].emits)
    tenures = {t.id: t for t in w.tenures}
    log = list(w.log if log is None else log)
    first_at = act_first_tick(w, log)
    out: dict = {}
    for ev in log:
        for r in ev.changes:
            if not isinstance(r, Receipt) or (ev.kind == TENURE_CLOSED and r.subject in w.offices):
                continue
            pair, _owner = records.of(r, ev)
            if pair not in CLOSE_CELLS:
                continue
            kind, _field = pair
            if kind == "Tenure":
                t = tenures.get(r.subject)       # an edge's `until` is None until a close sets it: `succeed`, `confer` and `revoke ... keeps` write it as a receipt field without closing
                ends = ev.kind not in opening and (t is None or t.until == ev.emitted_at)
            elif kind == "DocketItem":
                ends = ev.kind.startswith("matter.")
            else:
                ends = r.mode == "delete"
            if ends:
                a = causing_act(w, ev)
                out[ev.id] = ("act" if a is not None and ev.emitted_at == first_at[a.id]
                              else "term" if a is not None and ev.kind in TERM_CLOSE_KINDS else "threshold")
                break
    return out


def closes(w, bounds: list, log=None) -> list:
    """Per season: `{"by_act": Counter(Event kind), "by_clock": Counter(Event kind), "term": n, "threshold": n}` over the
    Events `closed_by` names; `bounds[s]` is the log index at which season `s` begins (`storybar.drive`'s).
    `term + threshold == sum(by_clock.values())`. Reads only."""
    log = list(w.log if log is None else log)
    by = closed_by(w, log)
    seasons = [{"by_act": Counter(), "by_clock": Counter(), "term": 0, "threshold": 0}
               for _ in bounds]
    season = 0
    for i, ev in enumerate(log):
        while season + 1 < len(bounds) and i >= bounds[season + 1]:
            season += 1
        how = by.get(ev.id)
        if how is None:
            continue
        row = seasons[season]
        if how == "act":
            row["by_act"][ev.kind] += 1
        else:
            row["by_clock"][ev.kind] += 1
            row[how] += 1
    return seasons


if __name__ == "__main__":
    args, cap = parse_argv(sys.argv[1:])
    raise SystemExit(main(*args, seasons_cap=cap))
