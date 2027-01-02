"""`boot.realm` -- THE REALM BUILDER: the whole map, its buildings, and one person per season loop.

`04` §A.2's `boot/` row (A-102): it reads the authored data
(`npcs.yaml`, `venues.yaml`, `offices.yaml`, `cohorts.yaml`, `goals.yaml`, the geography), constructs
the World once, and hands it on. It holds no token after construction and imports no instrument --
`harness/` imports it, never the reverse (`04` PART D row 53; `tests/test_boot_module.py`).

Three things the builder reads are read by the instruments too, so they live here: the case loader
(`load_cases`, with `CORPUS_DEFECTS` and `CASE_SERIES`), the two derivations of a person from a case
(`state/carriers.py::seed_pursuits`, `wants_of`), and the `scale:`/`office:` overlay (`_rescales_once`, with the
loader's own checks). `harness/run_cases.py` and `harness/corpus_run.py` import them from here.

The census of what was built, the season run and the creed sweep belong to the instrument,
`harness/populated.py`.
"""

from __future__ import annotations

from dataclasses import replace

import re
import itertools
from copy import deepcopy
from dataclasses import replace
from functools import cache
from collections import Counter, defaultdict

from engine.substrate.descriptors import capability
from ..data import cast, claims_seed, files
from ..data.affiliations import conviction_map
from ..data import goals as goals_data
from ..data import tensions as tensions_data
from ..queries import world_q
from ..queries.person_q import ASKED_IN_VAIN, KIN_OF, PROMISED_POST, stands_for, KIN_STEM, BOND_STEM, DUTY_TAKEN, CAPABILITY_CLAIM, skill_as_known, HELD_BY_PREDICATE, JOINED_KIND, SEAT_FOUNDING_KINDS, SELF_STEM, as_read, content_value, paper_words, holds_self_key, known_persons
from ..queries.world_q import (WORD_SENT, granting_seat, paper_seat, neighbours, HUNGER_KIND, settlement_at as town_of_rung, townspeople, SITE_WORN_PREDICATE, worn_news, RESIDE_KIND, WORKS_KIND, _site_rungs, labour, presence_map, ancestry, capacity, demanded, enclosing_territory, governing_hold,
                               home_of as home_of_q, landing_floor, members, rulers_known, subsistence_draw, seed_met, treasury_above)
from ..gaps import Forbidden, Unowned, Unspecified
from ..data.instruments import INSTRUMENTS
from ..queries.want_q import COMPLAINED_OF
from ..data.fixtures import DEFAULT_FIXTURES, SITE_YIELD, endowment_for, training_for, works_plans
from ..data.rosters import (seat_rank, CARDS_DEALT, DONE_TO_HOLDER, SEAT_ROW_BY_ID, ACCOUNT_KIND, AXIS_SIDES, GOAL_DEEDS, NEWCOMER_PREFIX, SHRINE_KIND, HEAD_SEAT, HEAD_SEATS, OPENLY_LED_BY, SECRET_SEATS, hidden_house, OPEN_LEADERS, CIRCLES, known_by_its_people, PARISH, old_faith, COHORT_PREFIX, REALM_RUNG, SCRUPLE_OVERRIDDEN, cohort_id, DUCHY_RESERVE_SHARE, GROWN_KINDS, SEASONS_OF_YEAR, BODY_FACTION, CHANNEL_CLAIM_SOURCE, FACTION_BY_PROP, FACTION_CREED, FACTIONS, FOREIGN_CAST, FOREIGN_SEATS, OFFICES_BY_HOLDER, RECORD_CONTENT,
                            OFFICES_SEATS, ROLE_TEMPLATE_OF, RUNG_KINDS, SELF_BELIEVED, authored_remit,
                            faction_prop_id, load_yaml, read_fragments, require_member, refuse_a_titled_post_off_its_rung,
                            remit_or_default, roster as site_roster, settlement_rung_id, slug, province_rung_id, territory_rung_id, title_domain)
from ..data.geography import area_of, geography, place_rungs, provinces, ruins, territories, town_of
from ..data.pursuits import temperament_pursuits
from ..loop.census import _individuate, _seat_home, seed_acquaintances
from ..loop.effects import EFFECTS
from ..loop.effects_information import _addressed
from ..loop.money import opening_purses
from ..data.requires import KNOWN_PERSON_CLAIM
from ..data.verbs import DEED_KINDS, VERB_TABLE
from ..epistemic import CHANNEL_PREDICATES, claim_subjects
from ..state.carriers import (Act, Claim, Event, Office, Person, Proposition, Record, Rung, Site, StateChange, Tenure,
                              generated_attributes, seed_pursuits)
from ..state.gate import may_fill, heads_parish, is_parish, NO_CHANGE, is_sworn_to, may_claim, may_dismiss, purview_reaches, seat_faction, sworn_to
from ..state.ids import H, ROOT, draw_factory
from ..state.world import World

GEOGRAPHY = files.GEOGRAPHY_YAML.relative_to(files.REPO_ROOT).as_posix()  # the path's one owner is `data/files.py`
VENUES = "engine/season/venues.yaml"
VENUES_DIR = files.VENUES_DIR
ROSTER = "engine/season/npcs.yaml"



def who_could_grant(w: World, want, sits: dict) -> tuple:
    """WHO COULD BRING `want` ABOUT FOR ITS HOLDER (ED-IN-0656), the nearest first and then whoever stands above them, so that one refused has somebody to go on to: whom the row names, and by what the world allows the seats that
    may fill a post or dismiss whoever is in it, that may give a paper over the place, or that may judge the one complained of; for a deed of somebody else's, whoever is to do it. `sits`: who holds each seat. Seats by id, for who sits in
    them changes."""
    ranked = sorted(sits, key=lambda x: (seat_rank(x), x))
    done = want.done or (None, None, None)
    post = want.thing if want.how == "get" and want.thing in w.offices else next((x for x, h in sits.items() if h == done[2]), None) if done[0] == "tenure.revoked" else None
    if post is not None:
        found = [x for x in ranked if seat_rank(x) > seat_rank(post) and may_fill(w, sits[x], x, w.offices[post])]
    elif want.how == "get" and want.thing in INSTRUMENTS:
        found = [x for x in ranked if paper_seat(w, sits[x], want.place) == x]
    elif want.how == "done" and done[0] in COMPLAINED_OF and done[2] in w.persons:
        found = [x for x in ranked if sits[x] not in (done[2], *want.against) and granting_seat(w, sits[x], "open_case", want.holder, done[2]) == x]
    else:
        found = [done[1]] if want.how == "done" and done[1] is not None else []
    first = [x for x in want.gives if x not in {sits[y] for y in found}] if want.gives else []
    at = next((n for n, x in enumerate(found) if sits.get(x) in want.gives), 0)      # from whom the row names upward
    return tuple(x for x in (*first, *found[at:]) if x != want.holder and sits.get(x) != want.holder)


# ===========================================================================
# WHAT THE BUILDER READS AND THE INSTRUMENTS READ TOO: a name both sides read lives here, and
# `harness/` imports it (`04` PART D row 53).
# ===========================================================================

CHAIN = files.CHAIN_CASES_DIR

CORPUS_DEFECTS: list[str] = []

# CASE_SERIES -- series name -> the regex a case id of that series must fully match.
# THE RULE: an id is its series prefix plus a label. A bare arc number is never an identifier.
# A colliding series takes a NEW PREFIX, never a new number; bare `ARC-19` is never allocated; a
# new id needs a row here FIRST. Neither of the two 16-18 series is canonical (both are evidence),
# and no cited id is renumbered.
CASE_SERIES: dict[str, str] = {
    "arc": r"ARC-\d{2}",
    "arc_recovered": r"ARC-R\d{2}",
    "arc_meta_collision": r"ARC-META-COLLISION",
    "nsc": r"NSC-\d{2}",
    "scn": r"SCN-\d{2}|SCN-LOOP-[A-D]",
    "emg": r"EMG-\d{2}|EMG-[CX]\d",
    "npc": r"NPC-\d{3}",
    "orphan": r"ARC\d-ORPHAN",
}


def load_cases(kind: str) -> list[dict]:
    """`kind` in {NPC, ARC}. NPC cases come from both the in-chain corpus and `files.CASES_DIR`;
    ARC cases likewise. A duplicate id or an id in no `CASE_SERIES` row is recorded in `CORPUS_DEFECTS`."""
    out: list[dict] = []
    seen: dict[str, str] = {}      # case id -> the file it was first loaded from
    sources = []
    if kind == "NPC":
        sources = sorted(CHAIN.glob("NPC*.yaml")) + sorted(files.CASES_DIR.glob("NPC*.yaml"))
    else:
        sources = sorted(CHAIN.glob("ARC*.yaml")) + sorted(files.CASES_DIR.glob("ARC*.yaml"))
    for f in sources:
        for c in load_yaml(f.read_text()) or []:
            cid = str(c["id"])
            if cid in seen:
                CORPUS_DEFECTS.append(
                    f"{f.name}: duplicate case id {cid!r} (first in {seen[cid]}); "
                    "second not loaded")
                continue
            if not any(re.fullmatch(p, cid) for p in CASE_SERIES.values()):
                CORPUS_DEFECTS.append(f"{f.name}: case id {cid!r} is in no CASE_SERIES row")
            seen[cid] = f.name
            c["_source"] = f.name
            out.append(c)
    return out


def wants_of(case: dict) -> str:
    """WHAT THIS LOOP WANTS, in the case's own words.

    ⚠ THE CASES CARRY THIS: `season_requires` is a list of `{need, why, hardness}`, and the first
    `core` need is what the case says it cannot do without.

    Falls back through `important` and then to the one-line summary, because a case with no `core`
    row is a corpus gap and a person with no want does not act at all -- and an ambition invented
    here would be the fabrication this module refuses everywhere else.
    """
    rows = [r for r in (case.get("season_requires") or []) if isinstance(r, dict)]
    for hardness in ("core", "important", "flavour"):
        for r in rows:
            if r.get("hardness") == hardness and r.get("need"):
                return str(r["need"])
    return str(case.get("one_line") or case.get("name") or case.get("id"))


def rescales() -> dict:
    """`W28`. The corpus's `scale:` re-authoring, as an OVERLAY keyed by case id.

    ⚠ AN OVERLAY, NOT AN EDIT TO THE CORPUS, AND THE REASON IS ARCHITECTURAL. The unrepresentable
    cases live in `engine/season/cases/chain/` — a predecessor proposal's committed corpus, which
    this chain reads and does not own; the corpus is evidence. `cases/exercises/` is the
    established overlay: per-case files, bound by id, carrying this chain's answers about someone
    else's rows. One overlay mechanism, not two (§8).

    ⚠ EVERY RE-SCALE CARRIES ITS `why:`, WHICH IS WHAT MAKES IT AUTHORING RATHER THAN INVENTION.
    `rung_kinds` has no `faction` or `world`. A re-scale is a reading of the case's OWN text; where
    the text does not say, the case stays unrepresentable, which is the honest answer (§42.2's
    polarity rule).

    ⚠ AND THERE IS NO CLASSIFIER: a keyword rule would cover half the corpus and silently
    mis-scale the rest."""
    out: dict = {}
    files_of: dict = {}                   # case id -> the file that authored its re-scale
    for f, doc in _exercise_docs():
        sc = doc.get("scale")
        if doc.get("case") and isinstance(sc, dict):
            if not sc.get("why"):
                raise SystemExit(f"{f.name}: a `scale:` re-authoring with no `why:` — the "
                                 "derivation is what distinguishes this from an invention")
            _check_office(f.name, sc.get("office"))
            # REFUSED, NOT OVERWRITTEN: two files naming one `case:` let the LAST silently replace
            # the first -- the refusal `cast_overlay` makes for a `cast:`, in the same words.
            if doc["case"] in files_of:
                raise SystemExit(f"{f.name}: `case: {doc['case']}` is already the case of "
                                 f"{files_of[doc['case']]}'s `scale:` -- the later file would "
                                 "silently replace the earlier one")
            files_of[doc["case"]] = f.name
            out[doc["case"]] = sc
    return out


def _exercise_docs():
    """The one directory walk `rescales()` and `cast_overlay()` both read a different top-level
    key off — `cases/exercises/*.yaml`, "ONE OVERLAY MECHANISM, NOT TWO" (this module's own
    header). Yields `(path, doc)` so a caller can still cite the file by name in its own error
    messages; tolerant of a missing directory."""
    d = files.EXERCISES_DIR
    if not d.is_dir():
        return
    for f in sorted(d.glob("*.yaml")):
        yield f, (load_yaml(f.read_text()) or {})


def _check_office(where: str, off) -> None:
    """`H-99`. An overlay's `office:` block, resolved against canon AT LOAD.

    ⚠ THE CHECK IS HERE BECAUSE THE ERROR IS A RE-SCALING ERROR. Offices are authored by hand; the
    failure mode is a body seated in the wrong faction, which nothing downstream would notice — a
    Cardinal would quietly belong to the Crown. `office_faction` refuses the mismatch, and
    refusing at LOAD means a bad overlay never reaches a world.

    ⚠ IT ALSO REFUSES A REMIT ACT THAT IS NOT IN THE ROSTER, for the same reason `Office` does:
    a remit is what the office MAY DO, and an unrecognised verb there is a silent no-op."""
    if off is None:
        return
    if not isinstance(off, dict) or not off.get("post"):
        raise SystemExit(f"{where}: an `office:` block with no `post:`")
    if not off.get("why"):
        raise SystemExit(f"{where}: an `office:` with no `why:` — same rule as `scale:`")
    if not off.get("body") and not off.get("faction"):
        # ⚠ REQUIRED AT THE OVERLAY, WHERE THE RULING APPLIES. `Office` leaves belonging optional
        # because a test fixture is not a canon office; a corpus overlay that names neither a
        # `body` nor a `faction` has simply not answered Jordan's question, and §42.2's polarity
        # rule makes no evidence a refusal rather than a default.
        raise SystemExit(f"{where}: an `office:` names neither a `body` nor a `faction`")
    # ⚠ THE VALIDATOR IS THE CONSTRUCTOR, NOT A SECOND COPY OF ITS RULES (§8). Building a
    # throwaway Office means every rule the class enforces -- present and future -- applies at
    # LOAD, before any world exists (e.g. `Office.__post_init__` refuses a post that is both a
    # TITLE and a body).
    try:
        Office("probe:" + where, str(off["post"]), None,
                 list(off.get("remit") or []),
                 body=off.get("body"), faction=off.get("faction"))
    except (Unspecified, Forbidden, Unowned) as e:
        raise SystemExit(f"{where}: {e}") from None


@cache
def _rescales_once() -> dict:
    """THE OVERLAYS, read on first use and kept: importing this module reads no `cases/exercises/` overlay (it still
    loads `data.rosters`, which can `SystemExit` at import), and `data/__init__.py` records the cost of an eager read.
    `corpus_run` binds the same dict as its `RESCALES`, so the builder and the corpus read one object;
    never `cache_clear()` this, which would give the builder a new dict and leave `corpus_run` the old one
    (a test re-reading a patched `EXERCISES_DIR` calls `rescales()` itself, as `test_u8_cast_fields` does)."""
    return rescales()


def _load(rel):
    """A repo-relative YAML file, through the package's OWN anchor and its OWN reader.

    ⚠ NEITHER HALF IS A STYLE CHOICE. The anchor is `data/files.py`'s, the package's only one (its
    docstring makes that a CHECKABLE property: *"`grep -rln <the dunder> season/` must print this
    file and nothing else"*; a wrong anchor fails SILENTLY). The reader is `data/rosters.load_yaml`,
    because `yaml.safe_load` keeps the LAST of two identical keys without a word, and `venues.yaml`
    is exactly the shape that hides one (a settlement type listed twice would lose its first
    building set).
    """
    return load_yaml((files.REPO_ROOT / rel).read_text(encoding="utf-8"))


def venues() -> dict:
    """`venues.yaml` with its fragments (`venues/*.yaml`, X0) merged; a planned-works id met twice is refused.

    X1: a fragment MAY carry `settlements: {<geography code>: {quarters: [...], buildings: [...]}}`, the quarters and buildings THAT settlement
    has beside its type's, and under `drop:` the slugs of its
    type's buildings it does NOT have (PLC-3). One block per settlement across the fragments; a building row is a type row's shape; its quarter is one the settlement
    has; a quarter or slug the settlement already has is refused."""
    ven = _load(VENUES)
    blocks: dict = {}
    for name, more in read_fragments(VENUES_DIR, {"planned_works": list, "settlements": dict}):
        ven["planned_works"] = [*(ven.get("planned_works") or []), *(more.get("planned_works") or [])]
        for sid, block in (more.get("settlements") or {}).items():
            _settlement_block(ven, sid, block, f"venues/{name} -- {sid}", blocks)
    if blocks:
        ven["settlements"] = blocks
    ids = [r.get("id") for r in ven.get("planned_works") or [] if isinstance(r, dict)]
    repeated = sorted({str(i) for i in ids if ids.count(i) > 1})
    if repeated:
        raise Forbidden(f"venues.yaml and venues/*.yaml carry more than one `planned_works` row under the id(s) {repeated}",
                        "engine/season/venues -- planned_works", needs="one row per `id`", law="X0 -- an id met twice is refused")
    return ven


BUILDING_REQUIRED = frozenset({"slug", "name", "quarter", "serves"})


def _settlement_block(ven: dict, sid, block, where: str, blocks: dict) -> None:
    """One fragment's per-settlement block, checked against geography and the settlement's type, into `blocks`."""
    def refuse(what: str, needs: str):
        raise Unspecified(f"{where}: {what}", where, needs=needs, law="X1 -- a settlement's own quarters and buildings")
    places = geography()["settlements"]          # the cached reading: one block is checked per settlement, and the file is not parsed once for each
    if sid not in places:
        refuse("no settlement of the geography file", "a geography code, `S-nnn`")
    if sid in blocks:
        refuse("a second block for this settlement", "one block per settlement")
    if not isinstance(block, dict) or set(block) - {"quarters", "buildings", "drop"}:
        refuse(f"the block is {block!r}", "`quarters:`, `buildings:` and `drop:` and nothing else")
    kind = places[sid]["type"]
    quarters, buildings = list(ven["quarters"][kind]), [b["slug"] for b in ven["buildings"][kind]]
    if any(not isinstance(block.get(k, []), list) for k in ("quarters", "buildings", "drop")):
        refuse(f"the block is {block!r}", "`quarters:`, `buildings:` and `drop:` are lists")
    for slug_ in block.get("drop") or []:
        if slug_ not in buildings:
            refuse(f"drop {slug_!r}", "the slug of one of the type's buildings")
    for q in block.get("quarters") or []:
        if not isinstance(q, str) or q in quarters:
            refuse(f"quarter {q!r}", "a new quarter name")
        quarters.append(q)
    for b in block.get("buildings") or []:
        if not isinstance(b, dict) or not BUILDING_REQUIRED <= set(b) or set(b) - BUILDING_REQUIRED - {"site"}:
            refuse(f"building {b!r}", f"the keys {sorted(BUILDING_REQUIRED)}, and `site` if it has one")
        if not all(isinstance(b[k], str) and b[k] for k in ("slug", "name", "quarter")) or not isinstance(b["serves"], list) \
                or not all(isinstance(s, str) for s in b["serves"]):
            refuse(f"building {b!r}", "`slug`, `name` and `quarter` strings and a `serves:` list of strings")
        if b["quarter"] not in quarters or b["slug"] in buildings:
            refuse(f"building {b['slug']!r}", "a new slug, a quarter the settlement has and a `serves:` list")
        buildings.append(b["slug"])
    blocks[sid] = block


_slug = slug  # an id fragment, `data/rosters.py::slug`'s: one owner, since `settlement_rung_id` is built on it


# ---------------------------------------------------------------------------
# THE RUNG ANCHOR (r2 `03` §A.14).
# `offices.yaml` never spells a rung id, so a `build_realm` rename cannot rot the file (`CLAUDE.md`
# §5's hand-transcription hazard, one layer earlier). A seat's `rung:` is a FORM -- a one-entry
# mapping `{<rung kind>: <key>}` -- and there is ONE resolver over all of them. The forms in use are
#     {realm: true} · {duchy: "<faction>"} · {province: "<code>"} · {territory: "<code>"} · {settlement: "<code>"}
#     · {hearth: "<geography code>:<building slug>"} (v10 IN-45: `venues.yaml: planned_works`' `at:`)
# and the resolver does not know that: it asks the INDEX `build_realm` fills as it mints each rung
# (`_index_anchor`, at the mint sites, where the key is already in hand) for exactly one rung of
# exactly that kind. It names no rung kind and no seat, so another form is a line at one more mint
# site and a row, never a branch here -- and it is why a rung kind with no minted rung refuses instead of
# resolving to something near it.
# ---------------------------------------------------------------------------

def _index_anchor(w: World, anchors: dict, key, rid: str) -> None:
    """Record that `rid` is the rung the anchor `{<its kind>: key}` names. A second rung under one
    anchor is REFUSED, not shadowed: the anchor would then resolve to whichever was minted last,
    which is `r2 03` §A.14's "resolves to more than one" failure arriving without a sound."""
    kind = w.rungs[rid].kind
    if (kind, key) in anchors:
        raise Forbidden(
            f"the anchor {{{kind}: {key!r}}} names two rungs: {anchors[(kind, key)]!r} and {rid!r}",
            "boot/realm.py -- rung anchors",
            needs="one rung per anchor; a form's key must tell its rungs apart",
            law="r2 03 §A.14 -- an anchor that resolves to more than one rung is refused")
    anchors[(kind, key)] = rid


def resolve_anchor(w: World, anchors: dict, form, whose: str = "") -> str:
    """The rung id an `offices.yaml` `rung:` FORM names -- ONE resolver over every form.

    `form` is `{<kind>: <key>}`: exactly one entry, `kind` a rung kind that `build_realm` minted
    and `key` what tells that kind's rungs apart. Refuses (`Unspecified`) a form that is not a
    one-entry mapping, and one that resolves to NO rung -- the unknown key, the kind the realm has
    none of, or a key of the wrong type (`{realm: "x"}` is not `{realm: true}`). It never guesses
    and never falls back to a nearby rung: a seat with the wrong ground reaches the wrong rungs
    quietly, which is worse than a seat that does not build."""
    if not isinstance(form, dict) or len(form) != 1:
        raise Unspecified(
            f"{whose or 'a seat'} declares the rung anchor {form!r}", "offices.yaml -- rung",
            needs="a one-entry mapping `{<rung kind>: <key>}`",
            law="r2 03 §A.14 -- four anchor forms, never a rung id")
    (kind, key), = form.items()
    # THE KEY'S TYPE IS PART OF THE ANCHOR. `True == 1` and the two hash alike, so `{realm: 1}` would
    # find `{realm: true}`'s rung through the dict below; and an unhashable key (`{duchy: [..]}`)
    # would raise `TypeError` out of `anchors.get` instead of the refusal this function owes. Every
    # form is `{<text kind>: <text key>}`, or `true` for the one realm: refuse the rest, by name.
    if not isinstance(kind, str) or not isinstance(key, (str, bool)):
        raise Unspecified(
            f"{whose or 'a seat'} declares the rung anchor {form!r}, whose "
            f"{'kind' if not isinstance(kind, str) else 'key'} has the wrong type",
            "offices.yaml -- rung",
            needs="a text kind and a text key (`true` for the realm)",
            law="r2 03 §A.14 -- `True == 1` and an unhashable key would otherwise resolve to the "
                "wrong rung or raise `TypeError`, not refuse")
    rid = anchors.get((kind, key))
    if rid is None or rid not in w.rungs or w.rungs[rid].kind != kind:
        raise Unspecified(
            f"{whose or 'a seat'} declares the rung anchor {{{kind}: {key!r}}}, which names no "
            f"{kind} rung in this realm", "offices.yaml -- rung",
            needs="an anchor `build_realm` indexed as it minted the rung",
            law="r2 03 §A.14 -- the anchor resolves to exactly one rung or the seat is refused")
    return rid


def seat_anchor(w: World, anchors: dict, row: dict) -> str:
    """The rung an authored seat ROW stands at: its anchor, resolved, plus the one content rule
    r2 `03` §A.8 re-homed from the constructor -- a TITLED post stands at the rung kind its title
    governs, or a Duke seated at the realm has realm-wide purview (`Office.__post_init__`'s own
    comment; `title_domain` is the ladder's one owner). The rule itself is
    `rosters.refuse_a_titled_post_off_its_rung`, which `corpus_run._seat_office` calls too."""
    rid = resolve_anchor(w, anchors, row["rung"], f"{row['id']} ({row['post']!r})")
    refuse_a_titled_post_off_its_rung(row["id"], row["post"], w.rungs[rid].kind, rid)
    return rid


def seat_scope(w: World, anchors: dict, row: dict | None, rung: str | None) -> str | None:
    """The rung a seat SITS IN JUDGMENT over (`Office.scope_rung`): its row's `scope:` anchor, resolved as `rung:` is, else its own rung. v12 B24a.04 (CR-60, P4 repair
    m): the church's `determine` seats act in T9 (`rung`) and judge the realm (`scope`), so `scope_rung` is no longer always `rung`; a row with no `scope:` is as before."""
    if row is None or "scope" not in row:
        return rung
    return resolve_anchor(w, anchors, row["scope"], f"{row['id']} ({row['post']!r}) scope")


# ---------------------------------------------------------------------------
# WHICH INSTITUTION A SEASON LOOP BELONGS TO.
#
# ⚠ THE CASES DO NOT NAME PLACES, WHICH IS THE REASON FOR THE INDIRECTION. They are requirement
# specifications -- *"a person holding no office must be able to perform a repeated, multi-week
# task"* -- and carry no setting, so a place cannot be read off a case directly.
#
# What they DO name is an institution, and institutions have canonical seats. That is the
# overlap this seats people on: a place that serves many loops is the shared SEAT, not a
# coincidence of wording.
#
# ⚠ ORDER IS SIGNIFICANT AND IS NOT ALPHABETICAL. A case naming both the Church and the Crown is
# seated by the FIRST match, so the more specific institution is listed first -- `Löwenritter`
# before `Crown`, because a knightly order is a Crown body and the barracks is the better answer
# than the court. Re-ordering this list moves people, which is a game change, which is why it is
# stated rather than sorted.
_INST_CACHE = None


def _mentions(candidate: str, text: str) -> bool:
    """Does `text` name `candidate` as a whole word? The one owner of this file's match rule
    (`institution_of` uses it)."""
    return re.search(r"\b" + re.escape(candidate) + r"\b", text) is not None


def _institutions() -> list:
    """The institution match order, from `venues.yaml: seat_precedence`. ONE owner.

    ⚠⚠ The order is read from `venues.yaml`, not re-typed here (ED-IN-0230): a second literal of
    the `seats:` keys would fail silently in both directions -- a seat added was never matched, a
    seat removed sent its people to `commons`.
    ⚠ THE REFUSAL IS THE POINT: a precedence list that has drifted from the seats it orders is a
    world built on a matcher that cannot see part of its own map."""
    global _INST_CACHE
    if _INST_CACHE is not None:
        return _INST_CACHE
    ven = venues()
    order = list(ven.get("seat_precedence") or [])
    seats = set(ven.get("seats") or {})
    if set(order) != seats:
        raise Unspecified(
            f"venues.yaml: seat_precedence and seats disagree — "
            f"only in precedence: {sorted(set(order) - seats)}; "
            f"only in seats: {sorted(seats - set(order))}",
            "engine/season/venues.yaml",
            needs="every `seats:` key ordered exactly once in `seat_precedence`",
            law="ED-IN-0230 — two literals of one set with no refusal between them is how the "
                "ethical axes drifted; a seat nobody ordered is a seat nobody is ever matched to")
    _INST_CACHE = order
    return order


def institution_of(case: dict) -> str | None:
    """The institution this loop answers to, or `None` for an unaffiliated life."""
    import json
    blob = " ".join([str(case.get("name", "")), str(case.get("one_line", "")),
                     json.dumps(case.get("season_requires", ""), ensure_ascii=False),
                     json.dumps(case.get("who_acts", ""), ensure_ascii=False),
                     json.dumps(case.get("knowledge", ""), ensure_ascii=False),
                     json.dumps(case.get("ends_when", ""), ensure_ascii=False)])
    for inst in _institutions():
        if _mentions(inst, blob):
            return inst
    return None




# -- THE POPULATION SYNECDOCHES (`ED-IN-0255`) --------------------------------------------------
#
# The row's own field names -- the schema `cohorts.yaml` is checked against, `Rung._DECLARED`'s
# shape -- not the game's vocabulary. `rung` and `weight` are required; the other three are optional, so a row without
# them reads as it always did (CR-107): `label` (one word), `heritage` (a `Person.heritage` member) and `conviction`
# (`data/affiliations.py::conviction_map`'s `{affiliation: intensity}`). `faction:` is HELD (CR-107b) and so refused as undeclared.
COHORT_REQUIRED = frozenset({"rung", "weight"})
COHORT_FIELDS = COHORT_REQUIRED | {"label", "heritage", "conviction", "side"}
# A cohort's `Person` (and its `person` rung) is minted under `data/rosters.py::cohort_id(rung, label)`. One cohort per
# `(rung, label)`, so those two are the whole of what distinguishes two of them.
_LABEL = re.compile(r"[a-z][a-z0-9]*")


def _cohort_label(row: dict, n: int) -> str | None:
    """The row's `label:` -- one lowercase word, so it can close an id -- or `None` where the key is absent or null."""
    v = row.get("label")
    if v is None:
        return None
    if not isinstance(v, str) or not _LABEL.fullmatch(v):
        raise Unspecified(
            f"`cohorts.yaml` row {n} ({row['rung']!r}) has label {v!r}", "engine/season/cohorts.yaml",
            needs="one lowercase word (letters and digits, a letter first), or no label",
            law="CR-107 -- a label closes the cohort's id, so it is one word and not free text")
    return v


def _cohort_side(row: dict, n: int) -> None:
    """X1: a row MAY name its `side:`, a `rosters.yaml: factions` member. Validated only; nothing is minted from it (P02). Not `faction:`,
    which stays refused while CR-107b is held."""
    if row.get("side") is not None:
        require_member(row["side"], FACTIONS, f"`cohorts.yaml` row {n} ({row['rung']!r}) has side {row['side']!r}, which is no faction",
                       "engine/season/cohorts.yaml", law="X1 -- a cohort's side is a rostered faction")


def _cohort_traits(row: dict, n: int) -> tuple:
    """`(heritage, conviction)` of a row, each through its one owner: `data/cast.py::heritage_of` (a `Person.heritage` member, or
    `None`) and `data/affiliations.py::conviction_map` (rostered affiliations on the 0-5 spine, `{}` where none)."""
    where = f"`cohorts.yaml` row {n} ({row['rung']!r})"
    return (cast.heritage_of({"id": where, "heritage": row.get("heritage")}),
            conviction_map(row.get("conviction"), f"{where}: conviction"))


def cohort_rows(text: str | None = None) -> list:
    """THE AUTHORED ROWS OF `cohorts.yaml`, schema-checked: `[{rung, weight[, label, heritage, conviction]}, ...]` in file order.
    `text` is the file's contents, for a caller that plants rows; `None`
    reads the file through `data/files.py`'s one anchor and `load_yaml`'s duplicate-key refusal.

    Everything a row can get wrong WITHOUT a world is refused here; what needs the built world
    (the rung exists, the weight fits its capacity) is `seat_cohorts`'s. Each refusal names the row.
      * NO ROWS AT ALL. The larder draw feeds only cohorts (`world_q.subsistence_draw`), so a realm
        seeded from an empty file would run its whole subsistence pass over nobody and report a
        quiet world; the loader refuses that silent emptying.
      * A FIELD THE FILE DOES NOT DECLARE (`COHORT_FIELDS`). A `case:`, `want:` or `concerns:` would
        be `npcs.yaml`'s schema arriving here, the invented character this file exists not to be.
      * A WEIGHT THAT IS NOT AN INT `> 1`. S9: a person at weight 1 is an individual, and this file
        mints no individuals. `bool` is refused too, because YAML's `yes` would otherwise pass as 1.
      * THE SAME `(rung, label)` TWICE. One cohort per rung and label is the design (item 10's *"one authored
        `weight > 1` `Person` row per populated rung"*, which `label:` widens to several cohorts a settlement); a second
        row on the pair would quietly double the mouths under one roof, and the minted ids would collide. A row with no
        `label` is the pair `(rung, None)`, so two unlabelled rows on a rung still refuse.
      * A `label` THAT IS NOT ONE WORD, A `heritage` THAT IS NO MEMBER, A `conviction` THAT IS NO ROSTERED MAP: each through
        its owner (`_cohort_label`, `_cohort_traits`), naming the row."""
    if text is None:
        text = files.COHORTS_YAML.read_text(encoding="utf-8")
    rows = (load_yaml(text) or {}).get("cohorts") or []
    if not rows:
        raise Unspecified(
            "`cohorts.yaml` declares no cohort", "engine/season/cohorts.yaml",
            needs="one `{rung, weight}` row per populated rung",
            law="plan position `24f` -- only a cohort eats (`ED-IN-0255`), so a world with none "
                "has no eater and its subsistence pass runs over nobody")
    seen: set = set()
    for n, row in enumerate(rows):
        extra = set(row) - COHORT_FIELDS if isinstance(row, dict) else None
        if extra is None or extra or not COHORT_REQUIRED <= set(row):
            raise Unspecified(
                f"`cohorts.yaml` row {n} is {row!r}", "engine/season/cohorts.yaml",
                needs=f"the fields {sorted(COHORT_REQUIRED)}, and of {sorted(COHORT_FIELDS - COHORT_REQUIRED)} only those",
                law="plan position `24f` -- a cohort traces to no case, so it carries none of "
                    "`npcs.yaml`'s fields and nothing undeclared")
        wt = row["weight"]
        if isinstance(wt, bool) or not isinstance(wt, int) or wt <= 1:
            raise Forbidden(
                f"`cohorts.yaml` row {n} ({row['rung']!r}) has weight {wt!r}", "S9",
                law="S9 -- A COHORT IS A PERSON AT weight > 1; a weight-1 row would mint a named "
                    "individual, which this file never does")
        label = _cohort_label(row, n)
        _cohort_traits(row, n)
        _cohort_side(row, n)
        if (row["rung"], label) in seen:
            raise Unspecified(
                f"`cohorts.yaml` names {row['rung']!r} twice" + (f" with the label {label!r}" if label else " with no label"),
                "engine/season/cohorts.yaml",
                needs="one row per populated rung and label",
                law="plan position `24f`, CR-107 -- one synecdoche per `(rung, label)`; a second row doubles its "
                    "mouths and collides on the minted id")
        seen.add((row["rung"], label))
    return rows


TEMPERAMENT_FIELDS = frozenset({"territory", "alpha", "beta"})


def temperament_rows(text: str | None = None) -> list | None:
    """THE `temperaments:` BLOCK OF `cohorts.yaml`, schema-checked: `[{territory, alpha, beta}, ...]` in file
    order, or `None` when the file carries no such block (cohorts then stay uniform). `text` is the file's
    contents, for a caller that plants a block.

    Refused here, without a world: a block with no row, a field the file does not declare
    (`TEMPERAMENT_FIELDS`), an `alpha` or `beta` that is not a number in `[0, 1]` (`bool` refused: YAML's
    `yes` is not 1), a territory that is no row of the geography file's `areas:`, and the same territory
    twice. What needs the built world (every cohort's territory has a row) is `seat_cohorts`'s."""
    if text is None:
        text = files.COHORTS_YAML.read_text(encoding="utf-8")
    block = (load_yaml(text) or {}).get("temperaments")
    if block is None:
        return None
    if not isinstance(block, list) or not block:
        raise Unspecified(
            "`cohorts.yaml: temperaments` declares no list of rows", "engine/season/cohorts.yaml",
            needs="one `{territory, alpha, beta}` row per territory holding a cohort, or no block at all",
            law="SE-06 -- an empty block would read as a configured realm and configure nothing")
    provinces = set(geography()["areas"])
    seen: set = set()
    for n, row in enumerate(block):
        if not isinstance(row, dict) or set(row) != TEMPERAMENT_FIELDS:
            raise Unspecified(
                f"`cohorts.yaml: temperaments` row {n} is {row!r}", "engine/season/cohorts.yaml",
                needs=f"exactly the fields {sorted(TEMPERAMENT_FIELDS)}",
                law="SE-06 -- a temperament row is a territory and its two weights, and nothing undeclared")
        for f in ("alpha", "beta"):
            v = row[f]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 1:
                raise Forbidden(
                    f"`cohorts.yaml: temperaments` row {n} ({row['territory']!r}) has {f} {v!r}", "SE-06",
                    law="SE-06 -- alpha and beta are weights, numbers in [0, 1]")
        if not isinstance(row["territory"], str) or row["territory"] not in provinces or row["territory"] in seen:
            raise Unspecified(
                f"`cohorts.yaml: temperaments` row {n} names the territory {row['territory']!r}, "
                f"{'twice' if isinstance(row['territory'], str) and row['territory'] in seen else 'which the geography file does not carry'}",
                "engine/season/cohorts.yaml",
                needs="one row per geography `areas:` area",
                law="SE-06 -- one temperament per territory; a second would be two answers to one question")
        seen.add(row["territory"])
    return block


def age_years_to_born(years: int) -> int:
    """R04.c2d B37.08 (`HAP_A` edit 1): AN AGE IS AUTHORED IN YEARS (`npcs.yaml: age_years`) and HELD AS `Person.born`, in seasons: `-(years x the year's length)`, the year read
    from its one owner (`rosters.yaml: seasons_of_year`), so `world_q.age_of` keeps returning seasons. THE ONE CONVERSION, shared by every caller that ages an authored person."""
    return -(years * len(SEASONS_OF_YEAR))


def _authored_age(row: dict) -> "int | None":
    """`npcs.yaml`'s `age_years` for one roster row, or `None` where it authors none. Refused here, naming the row, if it is not a non-negative int (`bool` is refused
    too: YAML's `yes` would pass as 1)."""
    if "age_years" not in row:
        return None
    years = row["age_years"]
    if isinstance(years, bool) or not isinstance(years, int) or years < 0:
        raise Forbidden(f"`npcs.yaml` row {row.get('case')!r} has age_years {years!r}", "R04.c2d B37.08",
                        law="HAP_A edit 1 -- an age is authored as a non-negative whole number of years")
    return years


def _authored_lines(row: dict) -> tuple:
    """`npcs.yaml`'s `lines` for one roster row, `()` where it authors none. Refused here, naming the row: what is not a list of distinct verbs of the table, and a
    verb whose row cannot emit `scruple.overridden` (crossing that line would leave no Event)."""
    lines = row.get("lines", ())
    if not isinstance(lines, (list, tuple)) or len(set(map(str, lines))) != len(lines) or any(
            v not in VERB_TABLE or SCRUPLE_OVERRIDDEN not in VERB_TABLE[v].emits for v in map(str, lines)):
        raise Forbidden(f"`npcs.yaml` row {row.get('case')!r} has lines {lines!r}", "ED-IN-0606",
                        law=f"ED-IN-0606 D -- a line is an act of `verb_table.yaml` whose `emits:` names `{SCRUPLE_OVERRIDDEN}`, listed once")
    return tuple(lines)


def _authored_sides(row: dict) -> dict:
    """`npcs.yaml`'s `sides` for one roster row, `{}` where it authors none: the side they take themself in a quarrel of the realm (`rosters.yaml: political_axes`), or `null` where they have taken none though their house
    has. Refused, naming the row, where a key is no quarrel or the side is one no body takes in it."""
    sides = row.get("sides") or {}
    if not isinstance(sides, dict) or any(x is not None and not any(x in body.get(axis, {}) for body in AXIS_SIDES.values()) or axis not in site_roster("political_axes") for axis, x in sides.items()):
        raise Forbidden(f"`npcs.yaml` row {row.get('case')!r} has sides {sides!r}", "ED-FA-0175", law="a side is one some body takes in a quarrel of `rosters.yaml: political_axes`, or null")
    return dict(sides)


def _authored_tongues(row: dict) -> tuple:
    """`npcs.yaml`'s `tongues` for one roster row, `()` where it authors none: the tongues beside the common speech that they read. Refused, naming the row, where one is none of `rosters.yaml: tongues` or listed twice."""
    tongues = row.get("tongues", ())
    if not isinstance(tongues, (list, tuple)) or len(set(map(str, tongues))) != len(tongues) or not set(map(str, tongues)) <= set(site_roster("tongues")):
        raise Forbidden(f"`npcs.yaml` row {row.get('case')!r} reads {tongues!r}", "ED-IN-0657", law="a tongue somebody reads is one of `rosters.yaml: tongues`, listed once")
    return tuple(tongues)


def place_person(w: World, pid: str, name: str, rung: str, *, home: str | None = None, weight: int = 1,
                 **fields) -> Person:
    """PLACE ONE PERSON: the `Person`, its person `Rung`, the `contain` Tenure `t_<pid>_in` at `rung` and
    the `reside` Tenure `t_<pid>_home` at `home` (default `rung`), written in that order. The word is
    *place*, not *seat*: a seat is an office in this tree. `fields` are `Person` fields (`pursuits`,
    `attributes`, ...). A tenure after these four (a guard's `oblige`) is the caller's own write."""
    fields.setdefault("born", w.tick - w.fixtures.get("age_at_build"))      # R04.c2d B37.19: the WORLD's `age_at_build`, as `loop/census.py` reads it -- not the carrier default's module binding
    w.persons[pid] = p = Person(pid, name, weight=weight, **fields)
    w.rungs[pid] = Rung(pid, "person")
    w.add_tenure(Tenure(f"t_{pid}_in", pid, rung, "contain", 0))
    w.add_tenure(Tenure(f"t_{pid}_home", pid, rung if home is None else home, RESIDE_KIND, 0))
    return p


def _temperament_vectors(temperaments: list | None) -> dict | None:
    """`cohorts.yaml: temperaments` rows -> `{territory: its pursuit vector}`, once per seating; None (the control) where there are none."""
    if temperaments is None:
        return None
    return {r["territory"]: temperament_pursuits(r["alpha"], r["beta"]) for r in temperaments}


def _temperament_of(w, place, who: str, pid: str, vector_of) -> dict:
    """SE-06: the pursuit vector of the territory enclosing `place`, as a COPY (`{}` where `vector_of` is None, the control). A territory
    with no `cohorts.yaml: temperaments` row is refused, not left uniform. The one owner of that lookup for cohorts and guards."""
    if vector_of is None:
        return {}
    terr = area_of(enclosing_territory(w, place))
    if terr not in vector_of:
        raise Unspecified(
            f"{who} {pid!r} lives in the territory {terr!r}, which `cohorts.yaml: temperaments` has no row for",
            "engine/season/cohorts.yaml",
            needs=f"a `{{territory: {terr}, alpha, beta}}` row, or no `temperaments:` block",
            law="SE-06 -- a cohort's pursuits are its territory's temperament; a territory with no row is refused, not left uniform")
    return dict(vector_of[terr])


def seat_cohorts(w: World, rows: list, names: dict | None = None, temperaments: list | None = None) -> list:
    """SEAT THE AUTHORED COHORTS IN A BUILT WORLD, and return their person ids in row order, read at
    world-gen beside the case-derived cast.

    Each row becomes what every builder mints for a person, and nothing else: a `Person` at the
    row's weight, its `person` rung, a `contain` edge (where it IS) and a `reside` edge (where it
    LIVES, `19c`'s rule) to the row's rung. No `commit`, so it is no faction's member; no `hold`,
    so it holds nothing. Its id is `cohort_<rung>`, or `cohort_<rung>_<label>` where the row names a label (CR-107): several
    cohorts a settlement. Its `heritage` and `conviction` are the row's, where it authors them, and stay `None` and `{}` where
    it does not: inventing convictions for a population is authoring a creed nobody wrote, so a creed is a row's and never
    derived (`cohorts.yaml: temperaments:` names the residue). Its PURSUITS are its
    territory's temperament when `temperaments` is given (SE-06, ED-IN-0293 row 1 reading (b):
    `cohorts.yaml: temperaments:`, translated by `data/pursuits.py::temperament_pursuits`),
    and none when it is `None`, so it ranks by the uniform arm a person with no authored pursuits gets. Two
    cohorts of one territory hold the same vector (declared); no spread between them, and no goals.
    It is a Person in full, though (S9.1, ONE CLASS; probe `P21`: *"a crowd must be able to
    act"*), so it witnesses, holds claims and deliberates like anyone. Nothing here stops that, and
    doing so would be special-casing an entity (`CLAUDE.md` §10's scripting drift).

    ⚠ THE CEILING, CHECKED AND NEVER USED AS A SOURCE (`ED-SE-0051`, `ED-WR-0011`). A row whose
    weight passes `capacity(w, rung)` REFUSES, and so does the SUM of one rung's cohort weights (CR-107: `population` sums
    residents' weights and `migrate` is throttled on that sum, so two cohorts of weight 2 at a capacity-4 settlement would each
    pass alone and fill it): the synecdoches would stand for more people than the place's dwellings house. It is the COHORTS'
    weights that are checked, not the rung's `population` with them. The case-derived cast can overfill a settlement, and that is `npcs.yaml`'s placement,
    not this file's; refusing a cohort for it would leave the court's own town with no people. The
    check reads the Query at build, once, so it sees exactly the dwellings `build_realm` minted.
      * AN UNKNOWN RUNG REFUSES. A row naming a place the builder did not build would otherwise
        seat nobody and look like a quiet town.
      * A CLASH WITH AN EXISTING PERSON ID REFUSES, rather than overwriting a cast member.

    `temperaments` is `temperament_rows()`'s output, or `None` for a uniform cohort. When given, EVERY
    cohort's territory (the old area of the rung that CONTAINS its settlement, `geography.area_of`) must have a row, else
    `Unspecified` names the territory and the cohort: a block that covered some cohorts would leave the rest
    uniform and read as complete.

    `names` maps a rung to the place's canon name, so the cohort reads *"the people of
    Valorsplatz"*; a rung it does not name is named by its id. Display only: nothing resolves on a
    `Person.name`."""
    names = names or {}
    vector_of = _temperament_vectors(temperaments)      # territory -> its vector, once; a cohort takes a COPY
    out: list = []
    seated: Counter = Counter()      # rung -> the cohort weight seated at it so far, this call
    for n, row in enumerate(rows):
        rung, wt = row["rung"], row["weight"]
        label = _cohort_label(row, n)
        heritage, conviction = _cohort_traits(row, n)
        if rung not in w.rungs:
            raise Unspecified(
                f"`cohorts.yaml` seats a cohort at {rung!r}, which this world did not build",
                "engine/season/cohorts.yaml",
                needs="a rung id `build_realm` builds (a settlement is `set_` + its geography id)",
                law="plan position `24f` -- a cohort at a missing place seats nobody silently")
        room = capacity(w, rung)
        seated[rung] += wt
        if seated[rung] > room:
            raise Forbidden(
                f"`cohorts.yaml` gives {rung!r} cohorts of weight {seated[rung]} in all; its capacity is {room}",
                "ED-SE-0051",
                law="RR-2 -- capacity bounds POPULATION; the authored cohorts of a rung may not stand for more "
                    "people than its dwellings house (checked, never derived)")
        pid = cohort_id(rung, label)
        if pid in w.persons or pid in w.rungs:
            raise Unspecified(
                f"cohort id {pid!r} is already taken in this world", "engine/season/cohorts.yaml",
                needs="a rung whose cohort id no cast member or rung already uses",
                law="plan position `24f` -- a cohort is seated beside the cast, never over it")
        pursuits = _temperament_of(w, rung, "cohort", pid, vector_of)
        place_person(w, pid, f"the people of {names.get(rung, rung)}" + (f" ({label})" if label else ""), rung, weight=wt,
                     pursuits=pursuits, heritage=heritage, conviction=conviction)
        out.append(pid)
    return out


# -- THE GUARD COHORTS (v9 IN-36 carrying IN-60's guard content, RS-26) ------------------------------
GUARD_FIELDS = frozenset({"seat", "weight"})


def guard_rows(text: str | None = None) -> list:
    """THE AUTHORED GUARD ROWS OF `cohorts.yaml: guards`, schema-checked: `[{seat, weight}, ...]` in file
    order. `text` is the file's contents for a caller that plants rows. Refused here, without a world: a row
    with a field the file does not declare (`GUARD_FIELDS`), a weight that is not an int `> 1` (S9: a guard
    is a cohort, and a weight-1 row would mint a named individual), a seat that is no `offices.yaml: seats`
    id, a seat twice, and NO ROWS AT ALL (`guards=True` over an empty section would seat nobody and read as
    a guarded realm)."""
    if text is None:
        text = files.COHORTS_YAML.read_text(encoding="utf-8")
    rows = (load_yaml(text) or {}).get("guards") or []
    if not rows:
        raise Unspecified(
            "`cohorts.yaml` declares no `guards:` row", "engine/season/cohorts.yaml",
            needs="one `{seat, weight}` row per guarded principal's seat",
            law="v9 IN-36 (IN-60's content, RS-26) -- `build_realm(guards=True)` over no row guards nobody")
    seats = {s["id"] for s in OFFICES_SEATS}
    seen: set = set()
    for n, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) != GUARD_FIELDS:
            raise Unspecified(
                f"`cohorts.yaml` guards row {n} is {row!r}", "engine/season/cohorts.yaml",
                needs=f"exactly the fields {sorted(GUARD_FIELDS)}",
                law="v9 IN-36 -- a guard row names a seat and a weight, and nothing undeclared")
        wt = row["weight"]
        if isinstance(wt, bool) or not isinstance(wt, int) or wt <= 1:
            raise Forbidden(f"`cohorts.yaml` guards row {n} ({row['seat']!r}) has weight {wt!r}", "S9",
                            law="S9 -- A COHORT IS A PERSON AT weight > 1; a guard is one")
        if row["seat"] not in seats or row["seat"] in seen:
            raise Unspecified(
                f"`cohorts.yaml` guards row {n} names the seat {row['seat']!r}, "
                f"{'twice' if row['seat'] in seen else 'which offices.yaml does not carry'}",
                "engine/season/cohorts.yaml",
                needs="one row per `offices.yaml: seats` id",
                law="v9 IN-36 -- one guard per principal's seat; a second doubles the sworn weight under one id")
        seen.add(row["seat"])
    return rows


def _first_holder(w: World, oid) -> "str | None":
    """THE PERSON WHO HOLDS THE OFFICE `oid` (a seat held by two persons reads as the FIRST, `w.tenures` order), or
    `None` when `oid` is `None` or nobody holds it: `seat_guards`' read of a guard's holder and
    `mint_planned_works`' of a works' master (`world_q.hold_force` raises on two live holders; these post at the first)."""
    return next((t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object == oid
                 and t.subject in w.persons), None) if oid else None


def _seat_id(row, cid: str) -> str:
    """The Office id a loop-built seat is minted under: its `offices.yaml` row's id where a row stands for
    it (the throne is `off_king`), else the registry slug (`off_<case>`; NPC-084's `guild leader` has no
    row). One owner of the choice, so a test can read the pre-CP-T02-02 ids by replacing it."""
    return row["id"] if row is not None else f"off_{_slug(cid)}"


# THE LOWEST RUNG KIND WHOSE TITLED SEAT IS "HIGH STATUS" (CR-81, `ED-IN-0318` source (2)). A seat is high
# status when its `offices.yaml` row's `post` is a TITLE (`title_domain`) and that title governs a rung kind
# ranking at or above this one in `rung_kinds`: today the King and Queen (`realm`) and the Dukes and Duchess
# (`duchy`). A province ranks between them: it is a built rung (`geography.provinces`) that carries no hold and no title (`world_q.provinces_of` says who has it whole).
# [ASSUMPTION; medium; Jordan to correct; revert: delete the build step] the duchy seats are the high-status
# set with the throne and its consort (Jordan's example: "Duke Duchess king queen").
HIGH_STATUS_FLOOR = "duchy"


def acquaintance_pairs(w: World, seat_rows, authored: dict) -> list:
    """WHO KNOWS WHOM WHEN THE REALM STARTS (CR-81, `ED-IN-0318`): the sorted `(holder, known)` person-id pairs,
    each directed, never a person with himself, from three sources and no other:

      (1) FACTION BELONGING -- every two members of one faction, membership read by `world_q.members` (the
          live `commit` to the faction's Proposition, §14.2's one route; `faction_holding` reads the same
          edge from the person's end);
      (2) HIGH STATUS -- every two holders of a high-status seat (`HIGH_STATUS_FLOOR`): an `offices.yaml`
          seat row (`seat_rows`, the rows this realm seated, through `authored`: row id -> Office id) whose
          post is a title governing the floor's rung kind or a higher one, held at build (`_first_holder`);
      (3) NEIGHBOURS -- whoever lives in one town knows everybody of name who lives there (`world_q.neighbours`): before it, 112 of the cast's 236 town-mates
          were strangers, and 22 of its 46 had nobody in their own town to call on. [ASSUMPTION; Jordan to correct]

    Chosen by data (the membership edge; a row's post and its title's rung kind), never by a name list.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the build step] "know one another" is MUTUAL and
    COMPLETE within a faction (Jordan said "many"; every pair is the reading that needs no draw to thin it).
    A cohort (`is_cohort`) commits to no faction and holds no seat, so neither source reaches one."""
    floor = RUNG_KINDS.index(HIGH_STATUS_FLOOR)
    groups = [members(w, faction_prop_id(f)) for f in sorted(FACTIONS) if faction_prop_id(f) in w.propositions and not known_by_its_people(f)]      # of such a body, those in one circle (`circle_pairs`)
    groups += [[a, b] for _f, a, b in circle_pairs(w)]
    high = sorted({h for row in seat_rows
                   if (dom := title_domain(row.get("post"))) is not None and RUNG_KINDS.index(dom) >= floor
                   and (h := _first_holder(w, authored.get(row["id"]))) is not None})
    pairs = {(a, b) for g in groups + [high] for a in g for b in g if a != b} | {(a, b) for a in w.persons for b in neighbours(w, a)}
    return sorted(pairs)


def circle_pairs(w: World, partial: bool = True) -> list:
    """`[(body's Proposition, a, b)]`, sorted: WHO KNOWS OF WHOM IN A BODY WITH NO SEAT (ED-IN-0660): members who live in one town, and the written pairs (`rosters.yaml: factions.circles`), either of
    whom may be no member. A pair a `cap` left unseated is skipped (`partial`); a name nobody has is refused."""
    out = set()
    for body, pairs in CIRCLES.items():
        prop = faction_prop_id(body)
        ours = members(w, prop) if prop in w.propositions else []
        out |= {(prop, a, b) for a in ours for b in neighbours(w, a) if b in ours and a < b}
        if not partial and (unknown := sorted({x for pair in pairs for x in pair if f"p_{_slug(x)}" not in w.persons})):
            raise Unspecified(f"`factions.circles` names {unknown} in {body!r}, and nobody of that id was built", "rosters.yaml -- factions", needs="cast ids", law="ED-IN-0660 -- a circle is of people the realm holds")
        out |= {(prop, *sorted((a, b))) for x, y in pairs if (a := f"p_{_slug(x)}") in w.persons and (b := f"p_{_slug(y)}") in w.persons}
    return sorted(out)


def seed_circles(w: World, partial: bool = False) -> None:
    """EACH OF A `circle_pairs` PAIR KNOWS THAT THE OTHER BELONGS, if they do, and holds it in confidence (`Claim.visibility`, the two of them): to tell anybody else is to break it (ED-IN-0660).
    `seed_open_leaders`' shape: `when` before the first floor, value `1`, no deed of the season's. Of its open leader it is no confidence."""
    conf, when = w.fixtures.get("confidence_default"), landing_floor(w)[0] - 1
    for prop, a, b in circle_pairs(w, partial):
        ours = set(members(w, prop))
        for knows, of in ((a, b), (b, a)):
            if of in ours and not any(c.subject == of and c.touched == prop for c in w.persons[knows].ledger):
                w.persons[knows].ledger.append(Claim(f"c_circle_{knows}_{of}", knows, of, JOINED_KIND, 1, when, CHANNEL_CLAIM_SOURCE["reach"], conf, "own" if of in OPEN_LEADERS else (a, b), touched=prop))


def goal_named_seats(w: World) -> dict:
    """`{seat id: the goal ids naming it}` for every seat a loaded goal of object kind `seat_holders` is AGAINST the holder of (ED-IN-0606: whoever a house is for, its king or its heir, is public; whom one is against, a person may not have heard of), read off the Proposition
    `seed_goals` minted for it (`Proposition.scope`, the Office ids the listed seats built as). Empty when no goal was seeded (`goals=False`). The goals
    are the world's own (`goals_data.world_rows(w.fixtures)`, B47.08): a drawn Tension's seat is goal-named in the world that drew it."""
    named: dict = {}
    for g in goals_data.world_rows(w.fixtures):
        prop = w.propositions.get(g.id)
        if g.object["kind"] == "seat_holders" and prop is not None and (g.stance == -1 or GOAL_DEEDS.get(g.deeds, {}).get("follows")):
            for seat in prop.scope or ():
                named.setdefault(seat, set()).add(g.id)
    return {seat: frozenset(gids) for seat, gids in named.items()}


def _settlement_of(w: World, rung) -> "str | None":
    """The settlement rung at or above `rung` (`seat_guards`' walk), `None` for a place in no settlement."""
    return next((r for r in ancestry(w, rung) if w.rungs[r].kind == "settlement"), None) if rung in w.rungs else None


def holder_known_class(w: World, pid: str, seat: str, holder: str, goals, homes: dict) -> str:
    """WHICH `Fixtures holder_known_chance` CLASS `pid` DRAWS IN FOR HAVING HEARD WHO HOLDS `seat` (v12 B34.24, `16_PESSIMIST_GO` §2), the first
    that applies: `same_settlement` -- he lives (`homes`, `world_q.home_of`) in the settlement the seat's `holder` lives in; `same_faction_or_goal`
    -- his own live `commit` Tenures include a goal naming the seat (`goals`, `goal_named_seats`' row) or the seat's faction (`state/gate.py::
    seat_faction`); else `elsewhere`.
    [ASSUMPTION; medium; Jordan to correct; revert: the seat's own rung's settlement] `same_settlement` reads the HOLDER'S settlement: every seat a
    shipped goal names sits on a territory or the realm, so the seat's own rung stands in no settlement and the class would hold nobody.
    [ASSUMPTION; medium; Jordan to correct] one class per person, in the order above (the order of the chances, highest first)."""
    town = _settlement_of(w, homes.get(holder))
    if town is not None and _settlement_of(w, homes.get(pid)) == town:
        return "same_settlement"
    faction = seat_faction(w, seat)
    if any(t.kind == "commit" and t.live and t.subject == pid and (t.object in goals or (faction is not None and t.object == faction))
           for t in w.persons[pid].tenures):
        return "same_faction_or_goal"
    return "elsewhere"


def _holder_known_chances(w: World) -> dict:
    """`Fixtures holder_known_chance`, refused unless it is exactly the three classes, each a chance in [0, 1] (`H-758`)."""
    chances = dict(w.fixtures.get("holder_known_chance"))
    if set(chances) != {"same_settlement", "same_faction_or_goal", "elsewhere"}:
        raise ValueError(f"holder_known_chance names {sorted(chances)}, not the three classes (H-758)")
    for cls, rate in chances.items():
        if not 0 <= float(rate) <= 1:           # `not ... <=`, so a NaN is refused too
            raise ValueError(f"holder_known_chance {cls} {rate} is not a chance in [0, 1] (H-758)")
    return chances


def seed_seat_news(w: World) -> list:
    """THE REALM DOES NOT START BLIND (v12 B11.08, `08_FI_01` edit 6; A-32): FOR EACH SEAT HELD AT BUILD, EVERY PERSON THE `reach`
    CHANNEL CARRIES ITS OPENING TO HOLDS THE CLAIMS A WITNESS OF IT WOULD. The Event is the one WITNESS would deposit -- `tenure.opened`
    over the hold's edge and its seat -- and the subjects are `epistemic.claim_subjects`' own (`per_change`: the holder and the seat, no
    actor at build), so the starting ledger and a played deposit are one shape. Who it reaches is the channel's own answer
    (`CHANNEL_PREDICATES["reach"]`, `event_reach`'s row for the kind), and the source is the channel's (`told_by`, an empty chain).
    A seat with no rung reaches nobody. A DEATH IS NOT SEEDED (A-33): nobody is told why a seat was filled.

    ⚠ `when` IS ONE SEASON BEFORE THE FIRST DELIBERATION'S FLOOR, `seed_self_knowledge`'s reason: what a person has always known of who
    holds what is not news, and a claim at `when` 0 would raise a question on each holder in season one. ⚠ `lap` IS THE SEAT'S OWN
    INDEX, in seat order, counted down from -1 (v17 M.C: below 0 is the building of the world, never a day): `person_q.holders_named` pairs a seat's holder with the claims deposited at the seat's own `(when, lap)`, and
    seats opened at one `(when, lap)` would name each other's holders. ⚠ `value` IS `1`, NOT `True` (`seed_acquaintances`' shape): a played deposit
    carries `True` and so is a DEED claim (`person_q.is_deed`: `value is True`), which every deed reader takes the subject of as the doer of it --
    seeded so, every seat and every holder of the realm would be the doer of `tenure.opened`, and `goal_inquisitors_find_heresy` and
    `goal_church_root_out_heresy` (`engaging: einhir_restoration`, which `tenure.opened` engages) would name all of them (60 referents, 31 of them
    Offices, measured; 0 before). Who holds a seat is no act of the seat's. `holders_named` reads the kind and not the value.
    ⚠ A SEAT A LOADED GOAL NAMES (`goal_named_seats`) IS HEARD OF BY A DRAW (v12 B34.24, `16_PESSIMIST_GO` §2; `H-190`'s keyed-chance shape): each
    person the channel reaches holds its claims only if `draw(pid, "knows_holder:<seat>")` falls under his class's `Fixtures holder_known_chance`
    (`holder_known_class`), so a fugitive may not have heard who the new Cardinal Justice is, and learns it, if at all, through the channels in
    play. A seat's own holder is never subject to the draw (he knows who holds his seat). Nor is whoever heads a house, for who heads each other one (ED-FA-0144). Every other seat is deposited as before, and no draw is taken for it; at 1.0 in every class the deposit is the ungated one exactly.
    Returns the claim ids written, in seat then person order.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the build step] a seat is held, and so known, from the build."""
    conf = w.fixtures.get("confidence_default")
    when = landing_floor(w)[0] - 1
    source = CHANNEL_CLAIM_SOURCE["reach"]
    named = goal_named_seats(w)
    chances = _holder_known_chances(w)
    draw = draw_factory(w.world_seed, lambda: w.tick)
    homes = home_of_q(w)
    rulers = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in HEAD_SEATS}
    written = []
    held = sorted(((t.object, t) for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices), key=lambda x: x[0])
    for n_kept, (seat, t) in enumerate(held):
        e = Event(f"e_seat_{seat}", "tenure.opened", [StateChange(t.id, "set", "Event"), StateChange(seat, "set", "Event")], [ROOT], 0)
        subjects = claim_subjects(w, e, "per_change")
        for pid in sorted(w.persons):
            if not CHANNEL_PREDICATES["reach"](w, e, pid) or not world_q.in_on_post(w, pid, seat):
                continue
            if seat in named and pid != t.subject and not (seat in HEAD_SEATS and pid in rulers) and draw(pid, f"knows_holder:{seat}").random() >= chances[
                    holder_known_class(w, pid, seat, t.subject, named[seat], homes)]:
                continue
            for n, subject in enumerate(subjects):
                cid = f"c_seat_{pid}_{seat}_{n}"
                w.persons[pid].ledger.append(Claim(cid, pid, subject, e.kind, 1, when, source, conf, "own", -1 - n_kept))
                written.append(cid)
    return written


def _as_heard(seed) -> object:
    """The value a seeded claim (`data/claims_seed.py`'s row, a fragment's or a card's) is held at. A `value: true` under a DEED kind is written as `1`:
    `True` there is a deed claim (`person_q.is_deed`), which would make the row's subject the doer of its predicate, and what a person remembers is
    not an act anybody did. Any other predicate (`bond:kin`) keeps `True`, which its readers ask for."""
    return 1 if seed.value is True and seed.predicate in DEED_KINDS else seed.value


def seat_parish_questions(w: World) -> None:
    """v19 PARISH: the two questions the Church speaks on beside its creed (`offices.yaml: parish.questions`), each about the rung its head sits at; none where the head's seat is not built."""
    head = w.offices.get(HEAD_SEAT.get(PARISH["faction"]))
    if head is None:
        return
    for q in PARISH["questions"].values():
        w.propositions[q["id"]] = Proposition(q["id"], "HOLDS", head.rung, q["predicate"], q["value"], 0)


def seat_the_raised(w: World, rows) -> None:
    """ED-SE-0119: A POST WHOSE ROW NAMES WHO HAD SOMEBODY PUT IN IT BEFORE THE GAME BEGAN (`raised_by:`), filled as play fills an empty one: somebody of its place is raised to it
    (`census._individuate`) and thinks well of whoever raised them, a whole person as any such one is; but they have been there a while, so they belong to the post's house. After the crowds, whose descent and names they take. A raiser the cast did not build leaves it empty."""
    for row in rows:
        by = f"p_{_slug(str(row.get('raised_by')))}"
        if row.get("raised_by") is None or by not in w.persons or row["id"] not in w.offices:
            continue
        pid, home = f"{NEWCOMER_PREFIX}{row['id']}", _seat_home(w, row["id"], None)
        _individuate(w, pid, home, by)
        w.persons[pid].ledger.clear()      # who rules them they are told with everyone else (`seed_held_by`)
        house = faction_prop_id(w.offices[row["id"]].faction)
        for name, obj, kind in (("member", house, "commit"), ("hold", row["id"], "hold")):
            w.add_tenure(Tenure(f"t_{pid}_{name}", pid, obj, kind, 0))


def seat_shrines(w: World) -> None:
    """v19 HOLY PLACES: THE OLD FAITH'S SHRINES, AS BUILDINGS. One `shrine` Site at every town with a crowd that stands for the old faith (`person_q.stands_for`'s `stands` reading). No
    town is named; a shrine has no owner of its own, so it is held by whoever holds the ground (`faction_q.owner_of`). [ASSUMPTION; Jordan to correct: where they stand]"""
    old = old_faith()
    written = {town_of_rung(w, s.rung) for s in w.sites.values() if s.kind == SHRINE_KIND}      # one a town: a shrine the venue rows write (Oastad's Shore Shrine) is the town's
    for town in sorted(r for r, g in w.rungs.items() if g.kind == HUNGER_KIND and r not in written):
        if any(old in stands_for(p, "stands") for p in townspeople(w, town)):
            sid = f"s_{town}_shrine"
            w.sites[sid] = Site(sid, town, SHRINE_KIND, condition=w.fixtures.get("condition_scale"))


def seed_content(w: World, seat_rows, anchors: dict, partial: bool = False) -> list:
    """WHAT THE CONTENT FRAGMENTS PUT IN PEOPLE'S HEADS AS THE WORLD IS MADE (ROY-1; K07a, W03), and what is heard of an empty seat.

    (1) Each `claims/*.yaml` row (`data/claims_seed.py`) is one claim on each of its holders, and on nobody else, its value `_as_heard`. A holder a `cap` left unseated is skipped (`partial`), and so is a document whose holder it is; in a whole realm a holder with no person is refused.
    (2) For each row of `seat_rows` with a null `holder:`, every holder of a seat above it (`state/gate.py::purview_reaches`) and everyone who may
    claim it by title (`may_claim`)
    holds its founding claim (`SEAT_FOUNDING_KINDS`), which `person_q.vacant_named` reads as empty: `world_q.vacancies` offers a seat only to one who
    has heard it so, and nobody has held or left this one. Returns the claim ids written.

    A row with a `record:` is no claim. It is a `Record` of that kind saying that content, with no stages: held by its one holder and drawn up at them
    (as `create_record` draws one up at its maker), or, with a `place:`, lying at that rung with nobody holding it (a clue). Its holder holds what it
    says, the `content:<kind>` claim WITNESS deposits to whoever comes to hold a paper, since no Event opens this hold; `firsthand`, as the hand it is in. A claim's `subject` and a record's `content` name
    things by world id (`terr_T15`, `p_npc_001`, `off_king`), not by cast id as `holders:` does.

    `when` is one season before the first floor and the source `told_by` (the `reach` channel's), `seed_held_by`'s shape: what was always known
    is not news."""
    conf = w.fixtures.get("confidence_default")
    when = landing_floor(w)[0] - 1
    source = CHANNEL_CLAIM_SOURCE["reach"]
    written = []

    def tell(pid, cid, subject, predicate, value, ago=0, **deed):
        w.persons[pid].ledger.append(Claim(cid, pid, subject, predicate, value, when - ago, source, conf, "own", **deed))
        written.append(cid)

    for claim in claims_seed.claims():
        for holder in claim.holders:
            pid = f"p_{_slug(holder)}"
            if pid not in w.persons:
                if partial:
                    continue
                raise Unspecified(f"seeded claim {claim.id!r} names the holder {holder!r}, who is not in the cast this realm built",
                                  "claims/*.yaml", needs="a holder from the built cast", law="X0 -- a holder is a case id in the cast")
            if claim.doer is not None:          # an old wrong: a deed somebody did, which weighs as one
                world_id = lambda x: f"p_{_slug(x)}" if cast.row(x) is not None else x
                by, ago = world_id(claim.doer), len(SEASONS_OF_YEAR) * claim.years_ago
                for n, to in enumerate((*map(world_id, claim.harmed), *(KIN_OF + world_id(x) for x in claim.harmed_kin_of))):
                    if {by, to.removeprefix(KIN_OF)} <= w.persons.keys() | w.rungs.keys():
                        known = holder not in claim.unknown_to
                        tell(pid, f"c_seed_{pid}_{claim.id}" + (f"_{n}" if n else ""), by if known else to, claim.predicate, True, ago, doer=by if known else None, touched=to)
                    elif not partial:
                        raise Unspecified(f"seeded claim {claim.id!r} is of {by} and {to}, and the realm built holds no such person or place", "claims/*.yaml", needs="two of the built cast, or one and a place", law="X0")
                if claim.asked is not None and holder == claim.holders[0] and holder not in claim.unknown_to:      # whoever asked is named first
                    tell(pid, f"c_seed_{pid}_{claim.id}_asked", by, ASKED_IN_VAIN, f"{claim.asked[1]} by {world_id(claim.asked[0])}", ago)
            elif claim.record is None:
                tell(pid, f"c_seed_{pid}_{claim.id}", claim.subject, claim.predicate, _as_heard(claim))
        if claim.record is None:
            continue
        holder = f"p_{_slug(claim.holders[0])}" if claim.holders else None
        if holder is not None and holder not in w.persons:
            continue                  # refused above in a whole realm
        rid = f"rec:seed:{claim.id}"
        rung = holder if holder is not None else resolve_anchor(w, anchors, claim.place, f"seeded clue {claim.id!r}")
        # the mint's own addressee shape (`to` an id list), on a copy: the loader's rows are cached and shared by every world built
        w.records[rid] = Record(rid, rung, claim.record["kind"], subject_matter=_addressed(deepcopy(claim.record["content"])))
        if holder is not None:
            w.add_tenure(Tenure(f"t_{rid}_hold", holder, rid, "hold", 0))
            w.persons[holder].ledger.append(Claim(f"c_seed_{holder}_{claim.id}", holder, rid, f"{RECORD_CONTENT['predicate']}:{w.records[rid].kind}",
                                                  content_value(as_read(w.persons[holder], w.records[rid].subject_matter)), when, CHANNEL_CLAIM_SOURCE["co_located"], conf, "own"))
            written.append(f"c_seed_{holder}_{claim.id}")
            if w.records[rid].kind == ACCOUNT_KIND:      # LITERATURE: and they have read it, each thing it says as its writer's word
                for i, word in enumerate(paper_words(as_read(w.persons[holder], w.records[rid].subject_matter))):
                    if word.chain[-1] != holder:
                        w.persons[holder].ledger.append(Claim(f"c_seed_{holder}_{claim.id}_{i}", holder, word.subject, word.predicate, word.value, when, source, word.confidence, "own",
                                                              chain=word.chain, touched=word.touched, as_of=word.as_of))
                        written.append(f"c_seed_{holder}_{claim.id}_{i}")
    founded = sorted(SEAT_FOUNDING_KINDS)[0]
    filled = {t.object for t in w.tenures if t.kind == "hold" and t.live}      # a null holder whose post somebody was raised to is no vacancy
    vacant = sorted(r["id"] for r in seat_rows if r["holder"] is None and r["id"] in w.offices and r["id"] not in filled)
    held = {pid: {t.object for t in w.seat_holds(pid)} for pid in sorted(w.persons)} if vacant else {}
    for seat in vacant:
        off = w.offices[seat]
        for pid, seats in held.items():
            # a seat above it (`purview_reaches`, `may_fill`'s own walk), or a claim to it by a title they hold (`may_claim`)
            if any(heads_parish(w, v, off) if is_parish(off) else not is_parish(w.offices[v]) and purview_reaches(w, w.offices[v], off.rung) for v in seats) or may_claim(w, pid, off, seats):
                tell(pid, f"c_vacant_{pid}_{seat}", seat, founded, 1)
    return written


def seed_grievance(w: World, seeds: tuple, person_of: dict) -> None:
    """A DRAWN CARD'S `seed_fact` CLAIMS, into each holder's own ledger (K11): the old wrong he knows of. `seed_held_by`'s shape -- the `reach` channel's
    source, `confidence_default`, `when` one season before the first floor -- and no draw. `person_of` is case id -> person id (a claim names a holder by
    his cast row); a holder the world did not seat (`cap`) is skipped. A wrong that says whom it was done to (`touched`) is held as the deed it was, and so is one done to its holder (`done_to_holder`: a plea of theirs left unanswered); one that says how many seasons ago is dated so (ED-FA-0155). Whoever the card says was written to about it (`told_to`) holds it as told by the first holder (ED-FA-0171)."""
    for seed in seeds:
        teller = person_of.get(str(seed.holders[0]))
        for case in (*sorted(seed.holders), *(seed.told_to if teller in w.persons else ())):
            pid = person_of.get(str(case))
            if pid in w.persons:
                w.persons[pid].ledger.append(Claim(f"c_wrong_{pid}_{seed.id}", pid, seed.subject, seed.predicate, True if seed.touched or seed.predicate in DONE_TO_HOLDER else _as_heard(seed),
                                                   -seed.seasons_ago if seed.seasons_ago else landing_floor(w)[0] - 1, CHANNEL_CLAIM_SOURCE["reach"], w.fixtures.get("confidence_default"), "own", touched=seed.touched, chain=(teller,) if case in seed.told_to else ()))
                if case in seed.told_to:      # and whoever wrote remembers having written (`world_q.quarrel_words`)
                    w.persons[teller].ledger.append(Claim(f"c_wrote_{teller}_{seed.id}", teller, pid, WORD_SENT, seed.predicate, landing_floor(w)[0] - 1, "firsthand", w.fixtures.get("confidence_default"), "own", doer=teller))


def seed_held_by(w: World) -> None:
    """WHO HOLDS WHAT IS SOMETHING PEOPLE KNOW, FROM THE START (B38.04, `20_NARRATIVE_C` edit 1; A-32): FOR EVERY PERSON AND EVERY SEAT WITH A LIVE HOLDER,
    ONE CLAIM `(seat, "held_by", holder)` WHEN THE PERSON'S HOME IS WITHIN THE SEAT'S PURVIEW (`state/gate.py::purview_reaches`, the one owner of that walk)
    OR HE IS SWORN TO IT (`is_sworn_to`); AND ONE `(rung, "held_by", holder)` FOR EACH RUNG ON HIS HOME'S ANCESTRY THAT A LIVE `hold` GOVERNS
    (`world_q.governing_hold`, the holder of the nearest held rung at or above it). `person_q.believed_holder` reads it back, and it may be stale once a
    holder changes and he is not told (AX-7). The same CLAIM a look at a rung matches in meaning (`loop/matter.py` reads the governing holder);
    the look itself also deposits an `Observation` of `held_by:<holder>`, which `believed_holder` does not read.

    `seed_seat_news`' shape and reasons: source the `reach` channel's (`told_by`, an empty chain), `confidence_default`, and `when` ONE SEASON BEFORE THE
    FIRST DELIBERATION'S FLOOR (the plan's `-1` is the floor itself, `landing_floor`, and a claim there is NEW to every person in season one: a question
    on every seat he lives under); no draw. A seat whose holder is no person (a hand-built world's) is not seeded. Writes in seat then person order,
    then rung then person order.
    [ASSUMPTION; medium; Jordan to correct; revert: `build_realm(seed_holders=False)`] the seat's own holder holds the claim too (he is within his own purview)."""
    conf = w.fixtures.get("confidence_default")
    when = landing_floor(w)[0] - 1
    source = CHANNEL_CLAIM_SOURCE["reach"]
    homes = home_of_q(w)
    held = {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.subject in w.persons}
    for seat in sorted(o for o in w.offices if o in held):
        for pid in sorted(w.persons):
            if (purview_reaches(w, w.offices[seat], homes.get(pid)) or is_sworn_to(w, pid, seat)) and world_q.in_on_post(w, pid, seat):
                cid = f"c_held_{pid}_{seat}"
                w.persons[pid].ledger.append(Claim(cid, pid, seat, HELD_BY_PREDICATE, held[seat], when, source, conf, "own"))
    for pid in sorted(w.persons):
        if (home := homes.get(pid)) is not None:
            w.persons[pid].ledger.extend(rulers_known(w, pid, home))


def seed_worn_sites(w: World) -> None:
    """A HOLDER KNOWS WHICH OF HIS SITES STAND BELOW FULL: what `world_q.worn_news` says of each producing Site below `condition_scale` as the world is made, one a town a holder, as the claim a
    played wear deposits. `seed_held_by`'s shape (source, confidence, `when` before the first floor). `site_news_step` 0 seeds none, the control."""
    if not w.fixtures.get("site_news_step"):
        return
    full, when = w.fixtures.get("condition_scale"), landing_floor(w)[0] - 1
    rows = [(s.id, s.condition, None) for s in w.sites.values() if SITE_YIELD.get(s.kind) and s.condition < full]
    for pid, sid, condition, _ in worn_news(w, rows):
        w.persons[pid].ledger.append(Claim(f"c_worn_{pid}_{sid}", pid, sid, SITE_WORN_PREDICATE, condition, when, CHANNEL_CLAIM_SOURCE["reach"], w.fixtures.get("confidence_default"), "own"))


def seed_creed_news(w: World) -> list:
    """THE REALM DOES NOT START BLIND TO ITS PARTIES EITHER (v14 B43.08, c_war BS-1; A-32 by precedent): FOR EACH ROSTERED FACTION'S
    PROPOSITION THE WORLD MINTED (`FACTION_BY_PROP`, the set `world_q.war_targets` reads), EVERY SEATED PERSON (a live `hold` on an Office)
    HOLDS THE CLAIMS A WITNESS OF ITS UTTERANCE WOULD -- `seed_seat_news`' shape: the Event is the one WITNESS would deposit for an
    `utter` (the kind read off its row, the change the Proposition itself), the subjects are `epistemic.claim_subjects`' own (`per_change`:
    the Proposition), the source the `reach` channel's (`told_by`, an empty chain), `when` one season before the first floor, `value` `1`
    (not a deed), `lap` negative, off the creed's own index (no day of play). `propositions_heard` then names the creed, so `joinable` and `war_targets` can read it.
    ⚠ WHO HEARS IS NOT THE `reach` CHANNEL'S ANSWER, AND CANNOT BE: `rosters.yaml: witness_channels.event_reach` gives the utterance's kind
    no reach (`utter` is of stratum `social`) and a Proposition has no place, so the channel admits nobody. [ASSUMPTION; medium; Jordan to
    correct; revert: delete the build step, and every muster-seat holder again starts with no rival creed heard] the seated persons
    (c_war BS-1's "every seated person"), which holds every muster-seat holder. No draw; a member is told of his own creed as any witness
    would be. Returns the claim ids written, in creed then person order."""
    conf = w.fixtures.get("confidence_default")
    when = landing_floor(w)[0] - 1
    source = CHANNEL_CLAIM_SOURCE["reach"]
    kind, *_ = VERB_TABLE["utter"].emits_at("Failure")     # B25.06: `utter` is banded; that he said it is not in doubt, so every band reports this kind
    seated = sorted({t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons})
    written = []
    for n_kept, fid in enumerate(f for f in sorted(FACTION_BY_PROP) if f in w.propositions and not known_by_its_people(FACTION_BY_PROP[f])):      # a hidden house says its creed to nobody it has not brought in (ED-IN-0660)
        e = Event(f"e_creed_{fid}", kind, [StateChange(fid, "set", "Event")], [ROOT], 0)
        subjects = claim_subjects(w, e, "per_change")
        for pid in seated:
            for n, subject in enumerate(subjects):
                cid = f"c_creed_{pid}_{fid}_{n}"
                w.persons[pid].ledger.append(Claim(cid, pid, subject, e.kind, 1, when, source, conf, "own", -1 - n_kept))
                written.append(cid)
    return written


def seed_open_leaders(w: World, partial: bool = False) -> None:
    """WHOEVER LEADS A HOUSE OPENLY IS KNOWN FOR ITS OWN FROM THE START (`rosters.yaml: factions.openly_led_by`), post or no post: one claim that they gave it their word, as word of a
    joining leaves it (`Claim.touched` the house), so `faction_named` reads it and a telling passes it on. Held by the heads of the houses; the holders of the seats the house's own
    goals name as against it (the Inquisition's, for the Restoration); everybody who lives in the leader's town; and the house's own people. `seed_seat_news`' shape: `when` before the
    first floor, the `reach` channel's source, and the value `1`, no deed of the season's. A house's other people are known to nobody by this. A leader a `cap` left unseated is
    skipped (`partial`); one the realm did not seat, or who is not of the house, is refused. [ASSUMPTION; Jordan to correct: that the house's own people know them]"""
    conf, when, homes = w.fixtures.get("confidence_default"), landing_floor(w)[0] - 1, home_of_q(w)
    heads = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in HEAD_SEAT.values()}
    for house, cases in sorted(OPENLY_LED_BY.items()):
        prop = faction_prop_id(house)
        own = {t.subject for t in w.tenures if t.kind == "commit" and t.live and t.object == prop}
        ours = {g.id for g in goals_data.world_rows(w.fixtures) if (g.org_kind, g.org) == ("faction", house)}
        hunting = {seat for seat, goals in goal_named_seats(w).items() if goals & ours}
        hunters = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in hunting}
        for case in cases:
            leader = f"p_{_slug(case)}"
            if leader not in own:
                if partial and leader not in w.persons:
                    continue
                raise Unspecified(f"`factions.openly_led_by` names {case!r} a leader of {house!r}, and no such member was built", "rosters.yaml -- factions",
                                  needs="a cast id whose row is of that house", law="whoever leads a house openly is one of it")
            town = _settlement_of(w, homes.get(leader))
            for pid in sorted((heads | hunters | own | {p for p in w.persons if town is not None and _settlement_of(w, homes.get(p)) == town}) & set(w.persons)):
                w.persons[pid].ledger.append(Claim(f"c_leads_{pid}_{leader}", pid, leader, JOINED_KIND, 1, when, CHANNEL_CLAIM_SOURCE["reach"], conf, "own", touched=prop))


def seed_command_knowledge(w: World) -> list:
    """WHAT A SEAT'S HOLDER KNOWS AT THE START OF WHOM HIS SEAT COMMANDS (B21.55 repair; A-22): a lord knows who is sworn to him
    and who sits in the seats he may dismiss. `queries/person_q.py::commanded_read` forms `issue` and `dispatch` from his own ledger
    alone (AX-2), and a realm seeded with oaths as Tenures on the sworn men gave that ledger nothing to read. For every live `hold`
    on a seat, its holder takes, at the seated edge's `since` (season 0 for every seeded edge):

      * per live `oblige` to that seat (`state/gate.py::sworn_to`, the walk `world_q.establishment_of` composes on), the firsthand
        claim `(sworn man, duty.taken, True)` -- the event-kind claim `loop/witness.py` deposits for a witnessed oath (its
        `Claim(cid, pid, subj, e.kind, True, w.tick, src, conf, "own", ...)`, the kind `oblige`'s own row emits, the subject the man
        who swore), so a built oath and a played one read the same;
      * per live `hold` on ANOTHER seat that he, exercising this one, may dismiss (`state/gate.py::may_dismiss`, A-22 class (ii)'s
        rule), the claim `(that seat, hold, its holder)` -- the shape `state/gate.py::Subject.seat` observes (predicate the edge's
        own kind);
      * and, for a sworn man he does not yet know (`person_q.known_persons`), the `exists:Person` reading `seed_acquaintances`
        writes: to know a man is sworn to you is to know he exists. Only the missing pairs, so no acquaintance is written twice.

    Source `firsthand`, at `confidence_default`; no draw. A man sworn to two of his seats gives two oath claims, as two witnessed
    oaths would. The ledger rules of `seed_acquaintances` hold (a claim at `when` 0 is the first evicted at `ledger_cap`). Returns
    the claim ids written. [ASSUMPTION; medium; Jordan to correct; revert: delete the build step, and `issue`/`dispatch` again form
    for nobody in the built realm (B21.55's reading)]"""
    conf = w.fixtures.get("confidence_default")
    holds = [t for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.subject in w.persons]
    written, missing = [], []
    for h in holds:
        lord, via = h.subject, h.object
        p = w.persons[lord]
        known = set(known_persons(p.ledger, lord))
        for t in sworn_to(w, via):
            if t.subject == lord or t.subject not in w.persons:
                continue
            cid = f"c_oath_{lord}_{t.id}"
            p.ledger.append(Claim(cid, lord, t.subject, DUTY_TAKEN, True, t.since, "firsthand", conf, "own"))
            written.append(cid)
            if t.subject not in known and (lord, t.subject) not in missing:
                missing.append((lord, t.subject))
        for o in holds:
            cid = f"c_holder_{lord}_{o.id}"
            if (o.object == via or o.subject == lord or cid in written
                    or not may_dismiss(w, lord, via, w.offices[o.object])):
                continue
            p.ledger.append(Claim(cid, lord, o.object, o.kind, o.subject, o.since, "firsthand", conf, "own"))
            written.append(cid)
    return written + seed_acquaintances(w, missing)


def seed_skill_knowledge(w: World) -> None:
    """WHAT PEOPLE KNOW OF ONE ANOTHER'S SKILL AS THE WORLD IS MADE (ED-FA-0158): of a housemate (one faction's `commit`, `members`) each skill held, one off either way by
    `Fixtures skill_known`'s chance; of anybody, a rank as high as its first figure. Each is the holder's own claim `capability:<skill>` (`person_q.believed_capability`), old news as
    `seed_held_by`'s are, and it may be wrong. A cohort neither holds nor is known for a skill."""
    arm = w.fixtures.get("skill_known")
    if arm is None:
        return
    famed, chance = arm
    conf, when, source = w.fixtures.get("confidence_default"), landing_floor(w)[0] - 1, CHANNEL_CLAIM_SOURCE["reach"]
    draw = draw_factory(w.world_seed, lambda: w.tick)
    houses = [set(members(w, faction_prop_id(f))) for f in sorted(FACTIONS) if faction_prop_id(f) in w.propositions]
    people = [p for _, p in sorted(w.persons.items()) if not p.is_cohort]
    for p in people:
        for other in people:
            if other is p:
                continue
            near = any(p.id in h and other.id in h for h in houses)
            for skill, rank in sorted((other.capability or {}).items()):
                if capability(skill).secret or not near and rank < famed:
                    continue
                roll = draw(p.id, f"skill_known:{other.id}:{skill}").random() if near and rank < famed else 1.0
                said = skill_as_known(roll, rank, chance)
                p.ledger.append(Claim(f"c_skill_{p.id}_{other.id}_{skill}", p.id, other.id, CAPABILITY_CLAIM + skill, said, when, source, conf, "own", -1))


def seed_relations(w: World, relations) -> list:
    """SEED EACH AUTHORED RELATION ON THE SIDE THAT HOLDS IT (B10.62). For each `(holder, other, ground, valence, weight)` the holder takes the stance row
    `(other, valence, weight)` -- the row type `queries/person_q.py::regard` already sums with judged and told deeds, and `decision/choose.py::stance_term` reads --
    and his own firsthand claim `(other, "bond:<ground>", True)` at `confidence_default`, season 0 (`queries/person_q.py::BOND_STEM`): his knowledge of what
    the other is to him, which can be told, doubted and lied about like any claim. NO READER IS ADDED. A symmetric relation is two rows, one on each person.
    Returns the claim ids written, in row order. The ledger rules of `seed_acquaintances` hold: a claim at `when` 0 is the first evicted at `ledger_cap`
    and wears like any build-time claim. `relations` comes from `data/cast.py::relations_of`, read per case row by `build_realm`; no row ships one."""
    conf = w.fixtures.get("confidence_default")
    written = []
    for holder, other, ground, valence, weight in relations:
        w.persons[holder].stance.append((other, valence, weight))
        cid = f"c_bond_{holder}_{other}_{ground}"
        w.persons[holder].ledger.append(Claim(cid, holder, other, BOND_STEM + ground, True, 0, "firsthand", conf, "own"))
        written.append(cid)
    return written


def write_common_knowledge(w: World, secrets=None) -> None:
    """WHAT EVERYBODY OF A TOWN IS TAKEN TO KNOW AS THE GAME OPENS (ED-IN-0655), written once on the town (`Rung.known`) and copied into nobody's memory: of each person of name who lives there, and of the great
    (whoever holds a head seat, or a post over a duchy or a realm), THEIR KIN and THE HOUSE THEY ARE OPENLY OF. Dated before anything is news, as `seed_seat_news`' claims are, and the value `1`, no deed.
    LEFT OUT: every one of `secrets` (`{(person, kin or house): who else knows}`, off the cast rows), which whoever else knows it is given as a memory of their own; and, of a house whose people are hidden
    (`OPENLY_LED_BY`), everyone but its open leaders. Who holds a post is in people's own memories already (`seed_seat_news`). [ASSUMPTION; Jordan to correct: who the great are]"""
    secrets = secrets or {}
    conf, when, src = w.fixtures.get("confidence_default"), landing_floor(w)[0] - 1, CHANNEL_CLAIM_SOURCE["reach"]
    homes = {pid: world_q.home_town(w, pid) for pid in sorted(w.persons) if not w.persons[pid].is_cohort}
    great = {t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices and t.object not in SECRET_SEATS
             and (t.object in HEAD_SEATS or (rung := w.rungs.get(w.offices[t.object].rung)) is not None and rung.kind in ("duchy", world_q.REALM_KIND))}
    led = {faction_prop_id(house): {f"p_{_slug(case)}" for case in cases} for house, cases in OPENLY_LED_BY.items()}
    said: dict = {pid: [] for pid in homes}
    for pid in homes:
        for t in w.persons[pid].tenures:
            if not t.live or not (t.kind == "kin" or t.kind == "commit" and t.object in FACTION_BY_PROP):
                continue
            kin = t.kind == "kin"
            c = Claim(f"c_common_{pid}_{t.object}", "", pid, KIN_STEM + t.payload if kin else JOINED_KIND, t.object if kin else 1, when, src, conf, "own", touched=None if kin else t.object)
            if (pid, t.object) in secrets:
                for who in secrets[pid, t.object]:
                    w.persons[who].ledger.append(replace(c, id=f"{c.id}_{who}", holder=who))
            elif kin or not hidden_house(t.object) or pid in led[t.object]:
                said[pid].append(c)
    for town in sorted({h for h in homes.values() if h is not None}):
        w.rungs[town].known[:] = [c for pid, claims in said.items() if homes[pid] == town or pid in great for c in claims]


def seed_kin(w: World, kin) -> list:
    """OPEN EACH AUTHORED KIN TIE AS A `kin` TENURE, ON THE SIDE THAT HOLDS IT (B37p.01). For each `(holder, other, role)` one edge `t_kin_<holder>_<other>`,
    holder -> other, `since` 0, the role (a `rosters.yaml: kin_roles` member) as its payload. A symmetric tie is two rows, one on each person, so a spouse
    is two edges and a `release` by one closes only his own (`loop/effects_governance.py::_eff_release`). `kin` comes from `data/cast.py::kin_of`, read per
    case row by `build_realm`. Returns the edge ids, in row order."""
    return [w.add_tenure(Tenure(f"t_kin_{holder}_{other}", holder, other, "kin", 0, payload=role)).id for holder, other, role in kin]


def seed_promises(w: World, promised, holders: bool = True) -> None:
    """ED-FA-0188: EACH POST PROMISED BEFORE THE GAME OPENS, `(maker, to, post)`, as both of them remember it, dated as `seed_held_by`'s claims are so that it is no news; and, where nobody sits there, that it stands empty (not where `seed_holders` is off)."""
    when, conf = landing_floor(w)[0] - 1, w.fixtures.get("confidence_default")
    for maker, to, post in promised:
        empty = holders and not any(t.kind == "hold" and t.object == post and t.live for t in w.tenures)
        for who in (maker, to):
            w.persons[who].ledger += [Claim(f"c_promised_{maker}_{post}_{to}_{who}", who, maker, f"{PROMISED_POST}:{post}", to, when, "firsthand", conf, "own"),
                                      *([Claim(f"c_empty_{who}_{post}", who, post, HELD_BY_PREDICATE, None, when, "firsthand", conf, "own")] if empty else [])]


def seed_self_knowledge(w: World, unaware=None) -> list:
    """SEED WHAT EACH PERSON BELIEVES OF HIMSELF (B10.65; `U5a_CHAR_self_knowledge_is_a_belief` edit 3, the one seeder). For every person in the world and every
    key of `data/rosters.py::SELF_BELIEVED` he holds (`queries/person_q.py::holds_self_key`: a pursuit he has a weight on, the gated gift's field authored) that his
    row does NOT mark, one firsthand claim in his own ledger, `(himself, "self:<key>", True)`, at `confidence_default`. A marked key seeds none: the mark IS the
    absence of the claim, so `knows_self` reads one ledger for everybody. `unaware` maps a person id to the keys his cast row marks (`data/cast.py::unaware_of`);
    a person absent from it, and every person who is no cast row (the population, the guards), is marked for nothing. Returns the claim ids written, in person then key order.
    Every person who holds a key is seated one, the cohorts too, because the sheet and the reason trail ask `knows_self` of them as of anyone and a person with no claim
    would read as one who does not know himself.

    ⚠ `when` IS ONE SEASON BEFORE THE FIRST DELIBERATION'S FLOOR (`world_q.landing_floor(w)`), NOT 0, AND THAT IS WHAT KEEPS THE SEEDING OUT OF THE LOOP. `questions_for` Q2 raises a
    `claim_landed` question on every claim of his own that landed at or after the floor and whose subject is within his reach, and he is within his own: a claim seeded at `when` 0
    (as `seed_acquaintances`' are) would be news to him in season one, fifteen questions about himself each, and every one a scene he could spend on it. What a person has always
    known of himself is not news. [ASSUMPTION; medium; Jordan to correct; revert: `when` 0, which moves every season's tallies]. The claim still ranks lowest under
    `state/ledgers.py::eviction_key` (the ledger cap is never reached early, `tests/test_cr82_ledger_retention.py`), and `knows_self` reads the stored value. ⚠ AT `when` -2 THE KEY IS NEGATIVE (`confidence * (recency + 1)`), so at `ledger_cap` it is the FIRST claim evicted and `knows_self` then reads False: a latent defect past about eight seasons at the shipped cap, no durable carrier ruled (B10.99's close)."""
    conf = w.fixtures.get("confidence_default")
    when = landing_floor(w)[0] - 1
    unaware = unaware or {}
    written = []
    for pid in sorted(w.persons):
        p = w.persons[pid]
        for key in sorted(SELF_BELIEVED):
            if key in unaware.get(pid, ()) or not holds_self_key(p, key):
                continue
            cid = f"c_self_{pid}_{key}"
            p.ledger.append(Claim(cid, pid, pid, SELF_STEM + key, True, when, "firsthand", conf, "own"))
            written.append(cid)
    return written


def seat_guards(w: World, rows: list, authored: dict, partial: bool = False,
                temperaments: list | None = None) -> None:
    """SEAT THE GUARD COHORTS IN A BUILT WORLD. Each row becomes a
    Person at the row's weight, its `person` rung, a `contain` edge (where it IS) at the exact rung its seat's
    HOLDER is present at, a `reside` edge at the nearest settlement above that rung (a guard is posted at a
    door and lives in the town, so the capacity ceiling is checked against the town's, as for any cohort),
    and a live `oblige` to the seat -- the edge `world_q.guard_weight` (IN-60) counts. No `commit`, no `hold`:
    a guard is a cohort, not a character.

    ITS PURSUITS ARE ITS HOME TERRITORY'S TEMPERAMENT when `temperaments` is given (`temperament_rows()`'s
    output, translated by `data/pursuits.py::temperament_pursuits`, the projection `seat_cohorts` gives the
    population rows), and none when it is `None`. Without one every candidate a guard forms scored 0 and the
    draw chose for it (S-R06.ch.04: 11 of 305 first picks at seed 0, one season, all three guards, each `oblige`).
    [ASSUMPTION; Jordan to correct; revert: pass no `temperaments` at `build_realm`'s call] a guard is drawn
    from the town it lives in, so it holds the temperament of the territory containing that town (`reside`),
    not of the post it stands at nor its principal's. A territory with no row REFUSES, as for a population cohort.

    `authored` is `_office_census["authored"]` (an `offices.yaml` seat id -> the Office id standing for it).
    A seat this world did not seat, or one nobody holds, REFUSES -- unless `partial` (a `cap` dropped the
    cast), where the row is skipped as the per-case loops skip their absent. The holder of a seat held by two
    persons posts the guard at the FIRST (`w.tenures` order)."""
    vector_of = _temperament_vectors(temperaments)      # territory -> its vector, once; a guard takes a COPY
    where = home_of_q(w)
    for row in rows:
        oid = authored.get(row["seat"])
        holder = _first_holder(w, oid)
        if holder is None or holder not in where:
            if partial:
                continue
            raise Unspecified(
                f"`cohorts.yaml` guards the seat {row['seat']!r}, which this realm "
                f"{'did not seat' if oid is None else 'seated and nobody holds, or whose holder stands nowhere'}",
                "engine/season/cohorts.yaml",
                needs="a seat `build_realm` seated, held by a person who is present at a rung",
                law="v9 IN-36 (IN-60's content) -- a guard stands where the principal is; none is guessed")
        post = where[holder]
        town = _settlement_of(w, post) or post
        wt = row["weight"]
        room = capacity(w, town)
        if wt > room:
            raise Forbidden(
                f"`cohorts.yaml` gives the guard of {row['seat']!r} a weight of {wt}; its town {town!r} "
                f"has capacity {room}", "ED-SE-0051",
                law="RR-2 -- capacity bounds POPULATION; a guard lives in the town and may not stand for "
                    "more people than its dwellings house (checked, never derived)")
        pid = f"{COHORT_PREFIX}guard_{row['seat']}"
        if pid in w.persons or pid in w.rungs:
            raise Unspecified(
                f"guard id {pid!r} is already taken in this world", "engine/season/cohorts.yaml",
                needs="a seat whose guard id no cast member or rung already uses",
                law="v9 IN-36 -- a guard is seated beside the cast, never over it")
        pursuits = _temperament_of(w, town, "guard", pid, vector_of)
        place_person(w, pid, f"the guard of {w.offices[oid].post}", post, home=town, weight=wt, pursuits=pursuits)
        w.add_tenure(Tenure(f"t_{pid}_oblige", pid, oid, "oblige", 0))


def seed_stores(w: World, geo: dict) -> None:
    """B12a.52 (`07_SE_treasury_granary_B` R-SE-28, §4 (b)): THE STOCK A `ground` WORLD STARTS WITH, two world-gen writes before any season (the
    precedent is `harness/scarce.py`'s planted treasury). The starting value is the centre of A-50's bounded draw at zero width (B39).
      * each settlement's `stores`: its Sites' base yield (`SITE_YIELD`, at full condition and factor 1), a year's of a grown kind and a season's of any other;
      * the treasury above each settlement (`world_q.treasury_above`, the nearest rung above it where an Office sits; None where no seat
        stands on its ladder, as Schoenland's, which then seeds nothing): `granary_seasons` x `max(0, want_k - yield_k)` per eaten kind, where `want_k` is what the cohorts
        under the settlement ask of the larder (`world_q.demanded`) and `yield_k` its Sites' base yield for one season (a quarter of a grown kind's). `granary_seasons` 0 (the control) writes
        no key."""
    draw = subsistence_draw(w)
    seasons = w.fixtures.get("granary_seasons")
    for sid, row in geo["settlements"].items():
        # v19 PROVINCES: each entry is reckoned by its own ground and its own mouths, as it was; what a place makes and its granary row are kept in its town's store.
        own, srid = settlement_rung_id(sid), settlement_rung_id(town_of(sid, geo))
        made: dict = {}          # a year's harvest of a grown kind, a season's of any other
        for site in sorted(w.sites.values(), key=lambda s: s.id):
            if site.rung == own:
                for k, n in (SITE_YIELD.get(site.kind) or {}).items():
                    made[k] = made.get(k, 0) + n
        if made:
            stores = dict(w.rungs[srid].stores or {})
            w.rungs[srid].stores = {**stores, **{k: stores.get(k, 0) + n for k, n in made.items()}}
        t = treasury_above(w, srid)
        if t is None:
            continue
        beneath = [demanded(w, settlement_rung_id(p), draw) for p, other in geo["settlements"].items() if other.get("place_of") == sid]
        for k, want in demanded(w, own, draw).items():
            want -= sum(d.get(k, 0) for d in beneath)
            owed = seasons * max(0, want - made.get(k, 0) // (len(SEASONS_OF_YEAR) if k in GROWN_KINDS else 1))
            duchy = next((r for r in ancestry(w, t)[1:] if w.rungs[r].kind == "duchy"), None) if w.rungs[t].kind == "territory" else None
            share = int(owed * DUCHY_RESERVE_SHARE) if duchy is not None else 0       # v19 OFFICIALS: `offices.yaml: duchy_reserve_share`
            for rung, n in ((duchy, share), (t, owed - share)):
                if n:
                    w.rungs[rung].stores = {**(w.rungs[rung].stores or {}), k: (w.rungs[rung].stores or {}).get(k, 0) + n}


# THE KEYS OF ONE `venues.yaml: planned_works` ROW -- a closed set, so a misspelt key REFUSES rather than
# reading as an absent one (the loader-refuses-per-data-family rule `cohort_rows` and `guard_rows` keep).
PLANNED_WORKS_FIELDS = frozenset({"id", "kind", "plan", "at", "rung", "master", "terms"})


def mint_planned_works(w: World, rows: list, anchors: dict, authored: dict, partial: bool = False) -> list:
    """MINT THE WORKS THE SETTING PLANNED, IN A BUILT WORLD (v10 IN-45, M5 option (B)). Returns the minted ids.

    Each row is ONE `create_record` EFFECT RUN AT TICK 0: `EFFECTS["create_record"]` is handed the act the row's
    master would have declared -- `{record, kind, subject_matter: {plan, at}, rung: <the paying rung>, stages}`
    -- and the `Change` it returns is applied, so the Record, its stages, the master's `hold` and the
    one-live-works-per-target decline are the ones a master's declaring `create_record` writes, with no second mint here (a COMPUTED `create_record`
    carries no payload and mints `text`: `loop/effects_information.py`).
    It is NOT folded: no `Event` is logged, no token is minted, and no driver runs (`build_realm` writes the
    world straight, as every other section of it does); the effect's own `Change` is the writer, which is what
    makes a planned works the same Record a master's act would leave. WHY NOT THROUGH THE GATE (`04` §C.2, *"the seam
    every mutation crosses"*; §A.2, *"The driver is the ONLY constructor of write tokens"*): world generation is
    §A.2's tenth module, `boot/`, which holds no token after construction; a builder holds no token and can lawfully hold none, and `build_realm` writes the world
    straight in some two dozen places; the gated route a probe takes (`harness/probes.py`: `w.write(..., mint_token(...),
    change=EFFECTS[...](w, act))`) mints a token outside the driver and logs an Event, so it is not followed here.
    No scan sees a `.apply()` under `boot/`, and none is licensed (`layer-conformance` A3). [ASSUMPTION; medium; Jordan to correct;
    revert: one `create_record` act per row, folded before season 0 -- it moves the log by a `record.created`
    per row and needs a driver in the builder.]

    `anchors` is `build_realm`'s anchor index and `authored` is `_office_census["authored"]` (an `offices.yaml`
    seat id -> the Office id standing for it). `at` and `rung` are anchors, resolved by `resolve_anchor` (a
    building is `{hearth: "<code>:<slug>"}`); `master` is a seat row id and the works' maker is that seat's
    holder -- the first live `hold` on it (`seat_guards`' read). A row whose `kind` is not a record kind that
    carries `{plan, at}` mints a Record WITHOUT that content (`create_record`'s own reading of an act that
    declares none), which `found`, `build` and `work` never name: that is the planted failure
    (`test_in45_planned_works.py`), and why no shipped row is `kind: text`.

    REFUSES (`Unspecified`), each one change from a row that mints: a row that is not a mapping of exactly
    `PLANNED_WORKS_FIELDS`; an `id` already a Record's; a `plan` that neither `works_cost` nor `works_needs` names (`works_cost`
    keys are rung kinds and `works_needs` keys site kinds, checked at import; a works nothing can make is dead data); `terms` that is not a positive integer; an `at` or `rung` that resolves
    to no rung (`resolve_anchor`'s refusal, never a guess); a `master` seat this realm did not seat or nobody
    holds; and a second live works on one `(plan, at)` target (`create_record`'s decline). `partial` (a `cap`
    dropped the cast) skips, without a sound, a row whose master's seat was not seated, as the per-case loops
    skip their absent. No operand is coined: the act carries only what `create_record` already reads."""
    term = w.fixtures.get("record_stage_term")
    plans = works_plans(w.fixtures)
    made: list = []
    for row in rows:
        if not isinstance(row, dict) or set(row) != PLANNED_WORKS_FIELDS:
            raise Unspecified(
                f"a `planned_works` row is {row!r}", "engine/season/venues.yaml -- planned_works",
                needs=f"a mapping of exactly {sorted(PLANNED_WORKS_FIELDS)}",
                law="v10 IN-45 -- a misspelt key must refuse, not read as a missing one")
        rid, plan, terms = row["id"], row["plan"], row["terms"]
        whose = f"planned work {rid!r}"
        if not isinstance(rid, str) or rid in w.records:
            raise Unspecified(
                f"{whose} names an id that is not text, or that a Record already carries",
                "engine/season/venues.yaml -- planned_works",
                needs="a unique text id", law="v10 IN-45 -- one Record per id; a mint would replace it")
        if plan not in plans:
            raise Unspecified(
                f"{whose} plans {plan!r}, which neither `works_cost` nor `works_needs` names",
                "engine/season/venues.yaml -- planned_works",
                needs="a plan `found` or `build` can make: a `works_cost` or `works_needs` row",
                law="v9 IN-28 (H-166 limit 1) -- a works nothing can make is dead data")
        if isinstance(terms, bool) or not isinstance(terms, int) or terms < 1:
            raise Unspecified(
                f"{whose} declares terms {terms!r}", "engine/season/venues.yaml -- planned_works",
                needs="a positive integer", law="r2 04 §A.6.3 -- a works with no terms bounds nothing")
        oid = authored.get(row["master"])
        master = _first_holder(w, oid)
        if master is None:
            if partial:
                continue
            raise Unspecified(
                f"{whose} names the master seat {row['master']!r}, which this realm "
                f"{'did not seat' if oid is None else 'seated and nobody holds'}",
                "engine/season/venues.yaml -- planned_works",
                needs="an `offices.yaml` seat row `build_realm` seated, held by a person",
                law="v10 IN-45 -- the maker's `hold` is what makes a person a works' master; none is guessed")
        at = resolve_anchor(w, anchors, row["at"], whose)
        payer = resolve_anchor(w, anchors, row["rung"], whose)
        kind = row["kind"]
        act = Act(id=rid, actor=master, verb="create_record", payload={
            "record": rid, "kind": kind,
            "subject_matter": {"plan": plan, "at": at} if kind == WORKS_KIND else None,
            "rung": payer,
            # THE WINDER OF EACH TERM IS `ROOT`: MATTER's `term.matured` names `causes[]` the Event that created
            # the Record, else the stage's third element, and a Record minted without a fold has no Event and no
            # act in the act store to name. The setting planned it -- authored world data, caused by the world.
            # A DELIBERATE DEPARTURE from `04` §A.1's AX-5 row (*"a matured term cites the act that wound it"*): no act
            # wound these terms, `ROOT` is PART D row 6's typed origin, and the card's other route (a folded
            # `create_record` per row, above) would satisfy the row at the price of moving the log and every pin.
            "stages": [(w.tick + (i + 1) * term, f"term{i + 1}", ROOT) for i in range(terms)]})
        change = EFFECTS["create_record"](w, act)
        if change is NO_CHANGE:
            raise Unspecified(
                f"{whose} plans a {plan!r} at {at!r}, where a live works already does",
                "engine/season/venues.yaml -- planned_works",
                needs="one live works per (plan, at)", law="r2 04 §A.6.3 -- `create_record` declines the second")
        change.apply()
        made.append(rid)
    return made


def goals_missing(w: World, rows: tuple) -> list:
    """THE ORGANIZATIONS THIS BUILT WORLD SEATS THAT NO GOAL ROW IS ABOUT (v9 FA-06): `["faction X", "body Y",
    ...]`, in roster order. A faction is seated by an AUTHORED HEAD that stands in the cast (`cast.
    faction_leader`, the same read `seed_goals` binds a faction goal's head by); a body by a live `hold` of
    a seat whose `Office.body` it is. Either needs a row whose `org:` is that faction or body -- a goal of
    any kind, an `orientation` included. A faction with no head and a body with no seated holder
    (`Lions' Helm`, an unfilled seat) is asked for nothing: a goal there binds no one."""
    have = {(g.org_kind, g.org) for g in rows}
    held = {t.object for t in w.tenures if t.kind == "hold" and t.live and t.subject in w.persons}
    seated = {o.body for oid, o in w.offices.items() if o.body and oid in held}
    out = []
    for fac in sorted(FACTIONS):
        if fac in FOREIGN_CAST and faction_prop_id(fac) not in w.propositions:
            continue                      # v9 IN-36: a foreign faction this world did not seat is asked for nothing
        lead = cast.faction_leader(fac)
        if lead and f"p_{_slug(lead)}" in w.persons and ("faction", fac) not in have:
            out.append(f"faction {fac!r}")
    out += [f"body {b!r}" for b in BODY_FACTION if b in seated and ("body", b) not in have]
    return out


def seed_goals(w: World, rows: tuple, authored: dict, cid_of: dict, partial: bool = False,
               complete: bool = True) -> dict:
    """SEED THE ORGANIZATIONS' GOALS IN A BUILT WORLD (v9 IN-68, A-32; ED-IN-0293 (8), (10)). `rows` are
    `data/goals.py` `Goal`s, `authored` is `_office_census["authored"]` (an `offices.yaml` seat id -> the
    Office id that stands for it: since v10 CP-T02-02 the SAME string wherever a row stands for the seat,
    `_seat_id`), `cid_of` the built cast's
    person id -> case id, `partial` true when `cap` dropped part of the cast. Returns the counts
    `census` reports (never read by the loop).

    Per row, `orientation` mints NOTHING -- an OUGHT about nobody is not a motive (the rule at the tie
    write above); it is counted, and its `pursuits:` are IN-69's. Every other kind mints
    `Proposition(goal id, "OUGHT", subject, text, org, 0)` and its org's persons `commit` to it:

      * a faction goal -> the faction's members (the creed's `commit` holders) and its authored head;
      * a body goal    -> the live holders of the seats whose `Office.body` is the body;
      * a seat goal    -> the live holder of the seat.

    `derives` combines levels: `establishes` takes the PARENT goal off every person of the child's org
    (they do not commit to it); `influences` keeps both -- the child's persons ALSO commit to the parent
    goal (v9 FA-05), and its stance rows are written as the parent's own members get theirs, the loyalty being to
    the faction of the org that reached them. [ASSUMPTION; medium; Jordan to correct -- revert: head and
    seat-holders only.] THE CLIMB IS BY ORG, TRANSITIVE WHILE THE CHAIN STAYS `influences`
    [ASSUMPTION; medium; Jordan to correct -- revert: the immediate parent only], and `establishes` takes
    off the one parent only: a person taken off a parent still reaches that parent's `influences`
    ancestors through any org he belongs to (the Riskbreakers' holders `establish` over
    `goal_lowenritter_throne_security` yet commit to the Crown goal as Löwenritter members, which
    `goal_lowenritter_military_security` gives them anyway).

    The subject, per kind: `person` -> that person; `rung` -> the rung (REFUSED if this world built no such
    rung -- a rung exists only once built, so the loader could not check it); `seat_holders` -> the first
    listed seat's Office (`world_q.goal_referents` follows the throne and never reads it); `deed_doers` ->
    the org's own name (read from the ledger at the question, never from the subject).

    A row with `stance` takes a stance row toward each PERSON its referent resolves to at seeding
    (`person`; `seat_holders`' holders now -- a succession moves the referent, never the row), for each
    committed person: `(referent, stance * valence, weight)` from `cast.stance_from_loyalty` of that
    person's loyalty to the org's faction -- the creed's own call, so a `stance: +1` goal reads exactly as
    the creed does, and an opposed member's regard inverts with the sign. [ASSUMPTION; medium; Jordan to
    correct -- revert: the row's sign is the goal's `stance` for every member and only the weight is the
    loyalty's.]

    `partial` drops, without a sound, a goal whose person or seats the cap removed (the per-case loops'
    own rule); a complete cast refuses it. A goal id already a Proposition's refuses (a mint would
    replace it).

    `complete` (v9 FA-06, the SHIPPED DEFAULT) refuses a world that seats an organization no row is about:
    a faction with an authored head, or a body with a seated member, and no goal -- `goals_missing` names
    each. It is the law of the shipped file, so a test that plants a PARTIAL goals file passes `False`
    (`build_realm(..., goals_complete=False)`); `build_realm(goals=False)`, the control arm, mints nothing and
    asks for nothing. [ASSUMPTION; medium; Jordan to correct -- revert: no completeness refusal.]"""
    if complete:
        missing = goals_missing(w, rows)
        if missing:
            raise Unspecified(
                "goals.yaml holds no goal for " + ", ".join(missing),
                "goals.yaml -- completeness",
                needs="a row whose `org:` is each named faction or body (an `orientation` row counts)",
                law="v9 FA-06 -- every faction with an authored head and every body with a seated member holds "
                    "at least one goal; none is guessed")

    def refuse(cls, g, what: str, needs: str):
        raise cls(f"goal {g.id!r}: {what}", f"goals.yaml -- {g.id}", needs=needs,
                  law="v9 IN-68 (A-32) -- a goal is seeded onto what the built realm holds; none is guessed")

    def holders(oids) -> list:
        oids = set(oids)
        return list(dict.fromkeys(t.subject for t in w.tenures
                                  if t.kind == "hold" and t.live and t.object in oids
                                  and t.subject in w.persons))

    def org_persons(g) -> tuple:
        """`(the org's faction name, its persons)` -- the persons a goal of this org binds."""
        if g.org_kind == "faction":
            lead = cast.faction_leader(g.org)
            head = f"p_{_slug(lead)}" if lead else None
            mem = members(w, faction_prop_id(g.org))
            return g.org, mem + ([head] if head in w.persons and head not in mem else [])
        if g.org_kind == "body":
            return BODY_FACTION[g.org], holders(oid for oid, o in w.offices.items() if o.body == g.org)
        oid = authored.get(g.org)
        office = w.offices.get(oid)
        return (office.faction if office else None), (holders([oid]) if office else [])

    out = {"goals": 0, "orientation": 0, "commits": 0, "stance_rows": 0, "dropped": 0}
    bound: dict = {}          # goal id -> (faction name, the org's persons)
    minted: list = []         # (goal, referent persons)
    for g in rows:
        bound[g.id] = org_persons(g)
        kind, obj = g.object["kind"], g.object
        if kind == "orientation":
            out["orientation"] += 1
            continue
        if g.id in w.propositions:
            refuse(Forbidden, g, "its id is already a Proposition of this world",
                   "an id no creed, tie or other goal mints")
        referents = ()
        if kind == "person":
            subject = f"p_{_slug(obj['case'])}"
            if subject not in w.persons:
                if partial:
                    out["dropped"] += 1
                    continue
                refuse(Unspecified, g, f"names {obj['case']!r}, who is not in the cast this realm built",
                       "a case id of the built cast")
            referents = (subject,)
        elif kind == "rung":
            subject = obj["rung"]
            if subject not in w.rungs:
                refuse(Unspecified, g, f"names the rung {subject!r}, which this realm did not build",
                       "a rung id `build_realm` builds")
        elif kind == "seat_holders":
            built = [authored[s] for s in obj["seats"] if s in authored]
            if not built:
                if partial:
                    out["dropped"] += 1
                    continue
                refuse(Unspecified, g, f"names the seats {obj['seats']!r}, none of which this realm seated",
                       "a seat id of offices.yaml")
            subject, referents = built[0], tuple(holders(built))
        else:                                   # deed_doers: read from the holder's ledger at the question
            subject = g.org
        # A `seat_holders` goal carries the Office ids its listed seats BUILT as (`scope`), read through
        # `authored`; a seat that stands for a row keeps the row's id (`_seat_id`), so the map is the identity.
        w.propositions[g.id] = Proposition(g.id, "OUGHT", subject, g.text, g.org, 0,
                                           tuple(built) if kind == "seat_holders" else None)
        minted.append((g, referents))
        out["goals"] += 1
    # `establishes`: the parent goal is off every person of the child's org (an orientation child too)
    taken_off: dict = defaultdict(set)
    for g in rows:
        if g.derives_kind == "establishes":
            taken_off[g.derives_from].update(bound[g.id][1])
    # `influences`: the child's persons ALSO hold the parent goal, and the parent of a parent while the
    # chain stays `influences` (an `establishes` link stops it: that link replaces). Each carries the FACTION
    # OF THE ORG THAT REACHED HIM, so a stance row's loyalty is to his own organization, the parent's own
    # members keeping theirs. [ASSUMPTION; medium; Jordan to correct -- revert: the parent org's faction.]
    by_id = {g.id: g for g in rows}
    reach: dict = {g.id: {pid: bound[g.id][0] for pid in bound[g.id][1]} for g in rows}
    for g in rows:
        cur = g
        while cur.derives_kind == "influences":
            for pid in bound[g.id][1]:
                reach[cur.derives_from].setdefault(pid, bound[g.id][0])
            cur = by_id[cur.derives_from]
    quarrels = {r.id for r in w.fixtures.get("tension_goals")}
    for g, referents in minted:
        for pid, fac in reach[g.id].items():
            if pid in taken_off[g.id]:
                continue
            w.add_tenure(Tenure(f"t_{g.id}_{pid}_commit", pid, g.id, "commit", 0))
            out["commits"] += 1
            if g.stance is None or not referents:
                continue
            r = cast.row(cid_of[pid]) if pid in cid_of else None
            st = cast.stance_from_loyalty(cast.loyalty(r, fac)) if r else None
            if st is None:
                continue                        # no template to be loyal to: no row (the creed's rule)
            if g.id in quarrels and g.org_kind == "seat":      # WANTS (WLD-011): a drawn quarrel an office holds gives its holder its own side, however loyal they are [ASSUMPTION; Jordan to correct]
                st = (1, max(st[1], 1))
            # v11 CR-87 (ED-IN-0335; `Fixtures loyalty_toward_creed`, H-256): A DISLOYAL MEMBER'S INVERTED ROW NAMES THE
            # GOAL'S PROPOSITION (the org's creed), never the persons it is about, and no lower than the member band --
            # the inversion is disaffection with the creed, not a grudge against its head. A loyal member's row is the
            # goal's own call, toward its referents. `False` is the revert: every row toward the referents.
            if st[0] < 0 and w.fixtures.get("loyalty_toward_creed"):
                w.persons[pid].stance.append((g.id, *cast.loyalty_in_band(st)))
                out["stance_rows"] += 1
                continue
            for ref in referents:
                w.persons[pid].stance.append((ref, g.stance * st[0], st[1]))
                out["stance_rows"] += 1
    return out


def seed_arms(w: World, seeds: dict | None = None) -> int:
    """SEED ARMS INTO STORES (v11 CP-T03-03): every rung of a kind `seeds` names (`rosters.yaml: arms_at_build`, by
    default) gains that kind's arms, `Rung.stores[arms kind] += amount`, which `world_q.kit_of` reads. Returns how many
    rungs were seeded (0 for the shipped empty roster, which leaves `Rung.stores` and the hash untouched). Rungs are
    visited in id order so the insertion order of a store never depends on dict history."""
    from ..data.rosters import ARMS_AT_BUILD
    seeds = ARMS_AT_BUILD if seeds is None else seeds
    n = 0
    places = place_rungs()      # v19 PROVINCES: a folded place keeps its arms
    for rid in sorted(w.rungs):
        stock = seeds.get("settlement" if rid in places else w.rungs[rid].kind)
        if not stock:
            continue
        r = w.rungs[rid]
        r.stores = dict(r.stores or {})
        for arms, amount in stock.items():
            r.stores[arms] = r.stores.get(arms, 0) + amount
        n += 1
    return n


def draw_tension(world_seed: int, cards: tuple | None = None):
    """B12b.45 (CL-EVENTS commit (3)): WHAT THE WORLD'S MAKING DRAWS -- one tension, one old grievance (K11) and four old quarrels (`deal_quarrels`, ED-FA-0171) -- or `None` where neither deck has a card. ONE tension card, equally likely, by the factory every other world-gen
    draw keys on, `draw_factory(world_seed, lambda: 0)("world", "tension")`, and each of its `choose_one` lists by the same factory keyed on the card's id and
    the list's ordinal (`(card id, "choose_one:<ordinal>")`). A function of the seed alone: it reads no World and writes none, so asking twice agrees.
    `cards` (default: `tensions.yaml`, `data/tensions.py::cards`) is the tension deck; the grievance cards are `data/tensions.py::deck`'s."""
    deck = tensions_data.cards() if cards is None else cards
    draw = draw_factory(world_seed, lambda: 0)

    def pick(card):
        return tensions_data.resolve(card, lambda cid, i, options: draw(cid, f"choose_one:{i}").pick(options))

    drawn = pick(draw("world", "tension").pick(deck)) if deck else None
    # K11 (DRW-2): ONE OLD GRIEVANCE beside the tension, from the deck's `grievance` family, drawn here and nowhere after. Its aims and
    # claims join the tension's in one `Drawn`, so the world (and a resumed one, `harness/scenarios.py`) carries them the one way.
    old = [c for c in tensions_data.deck() if c.family == "grievance"]

    def beside(one, other):
        return other if one is None else tensions_data.Drawn(one.card, one.goals + other.goals, one.yield_scale, one.seeds + other.seeds)
    for card in (draw("world", "grievance").pick(old),) if old else ():
        drawn = beside(drawn, pick(card))
    for card in deal_quarrels(world_seed):
        drawn = beside(drawn, pick(card))
    return drawn


def deal_quarrels(world_seed: int) -> tuple:
    """ED-FA-0171: THE OLD QUARRELS DEALT TO A WORLD, `rosters.yaml: card_families` `dealt` of them: one hand, each equally likely, of those in which every one of the realm's three rulers is in a quarrel (so they are not all
    between the same two: no card is between all three), and one at least can ripen into a demand (two wrongs), and no two of those against one ruler, who would then be pressed by two at once. All read off the cards. `()` from
    a deck no such hand can be made of."""
    rulers = {SEAT_ROW_BY_ID[HEAD_SEAT[house]]["holder"] for house in site_roster("safe_houses")}
    cards = [c for c in tensions_data.deck() if c.family == "quarrel"]
    sides = {c.id: rulers & {h for s in c.seeds for h in s.holders} for c in cards}
    ripe = {c.id: c.goals[0]["object"]["case"] for c in cards if sum(s.touched is not None for s in c.seeds) > 1}

    def fair(hand) -> bool:
        pressed = [ripe[c.id] for c in hand if c.id in ripe]
        return rulers == set().union(*(sides[c.id] for c in hand)) and 0 < len(set(pressed)) == len(pressed)
    hands = [hand for hand in itertools.combinations(cards, CARDS_DEALT["quarrel"]) if fair(hand)]
    return draw_factory(world_seed, lambda: 0)("world", "quarrels").pick(hands) if hands else ()


def with_tension(fixtures, tension):
    """`fixtures` as the world that drew `tension` carries them: its `goal` rows ride them (`Fixtures tension_goals`, B47.08/H-550: never the process, `goals_data.plant` is a
    scenario's) and its `yield_scale` rides them (`territory_yield_scale`), each by `.sweep` (the shared default is never mutated). `fixtures` itself for `None` or a card
    with no such effect. The one owner of that step, applied by `build_realm` at the build."""
    if tension is not None and tension.goals:
        fixtures = fixtures.sweep("tension_goals", tension.goals)
    if tension is not None and tension.yield_scale:
        fixtures = fixtures.sweep("territory_yield_scale", tension.yield_scale)
    return fixtures


def build_realm(seed: int = 0, cap: int | None = None,
                goals: bool = True, goals_complete: bool = True, foreign: bool = True,
                guards: bool = True, acquaintances: bool = True, cast_attributes: bool = True,
                fixtures=None, wound: bool = True, tensions: bool = True, seed_holders: bool = True) -> World:
    """The whole map, its buildings, and one person per season loop.

    `seed_holders` (B38.04, `20_NARRATIVE_C` edit 1) seeds who holds each seat and rung as the person's own `held_by` claims (`seed_held_by`): every person whose
    home lies in a held seat's purview, or who is sworn to it, and the governing hold of each rung on his home's ancestry. `True` ships: a declared mover of the build
    and of every season (a ledger is state). `False` is the CONTROL ARM: no `held_by` claim is written, and the world is the build without the step.
    [ASSUMPTION; medium; Jordan to correct; revert: default `seed_holders=False`, and the realm hashes re-recorded.]

    `wound` (B12a.07) mints the Calamity's source: the one Site `valoria_geography_v30.yaml` T15's `wound:` row names
    (`kind`, `condition`), on `terr_T15`, its id built as the producing Sites' are (`s_` + the place's key + `_` + kind).
    It ships on (v19 TORN GROUND); `False` is the CONTROL ARM: no row is read and the realm is byte-identical to the build without it.
    [ASSUMPTION; medium; Jordan to correct; revert: delete the row] The row's kind, `harbour`, is a kind the roster holds.

    `tensions` (B12b.45, CL-EVENTS commit (3)) draws ONE card of `tensions.yaml` (`draw_tension`: equally likely, keyed on the world seed) and applies it at the
    world's making: its `goal` effects' rows join `goals.yaml`'s in the one `seed_goals` call and are carried by the world as `Fixtures tension_goals` (B47.08: read by
    `goals_data.goal(id, fx)` and `world_rows`), and its `yield_scale` effects ride a NEW `Fixtures` value by `.sweep` (the shared default is never mutated). A card is a world-gen draw, read once here by no step of the season loop, and adds no World field. `True` ships (B98.28: at seeds 0-5 over two seasons a committed
    person forms a candidate on the drawn goal's object at every seed, the six seeds draw four distinct cards, and the aperture's BUILT OUT and NULL SCENES readings
    hold at seeds 0-2): a declared mover of the build and of every season. It also draws one grievance card (K11) and deals four quarrels (ED-FA-0171), and puts their claims in their holders' ledgers (`seed_grievance`). `False` is the CONTROL ARM, and so is `True` over an empty deck or a card with no effects:
    the realm is byte-identical to the build without it. [ASSUMPTION; medium; Jordan to correct (the six cards are D-19 content); revert: default `tensions=False`, and
    the realm hashes and 1-/2-season pins re-recorded.]

    `fixtures` (None: `DEFAULT_FIXTURES`) is the injection point of a sweep: `fixtures=DEFAULT_FIXTURES.sweep("generated_attribute_range", (2, 2))` builds the world H-856's control reads.
    `cast_attributes` (v10 CR-20) reads each cast row's `stats:` into `Person.attributes`
    (`data/cast.py::attributes_of`), over the sheet `state/carriers.py::generated_attributes` DRAWS (`Fixtures
    generated_attribute_range`, B01a.01) for every key a row does not author, and seats a drawn sheet on every other
    person (the cohorts included) last; `Fixtures generated_attribute_range` None draws nothing. ⚠ `True` SHIPS
    (persons hold scores, so a person is opposed by the score he rolls and his resisting attribute, never by the stand-in `opposed_ob(pool_default)`), a declared mover
    of the build (every `Person` repr) and of every season. `False` is the CONTROL ARM: no person holds an attribute, so
    `faculty` falls to `pool_default`. The registry authors `stats:` on the rows `cast.attributes_of` reads, and `True` is a MOVER by
    those persons (a person's pool on the `inquiry` vocation is his Reason, not the default; on `argue`, his Attunement).
    [ASSUMPTION; medium; Jordan to correct; revert: none needed -- flipping
    the default is its own declared mover, with the cast's values Jordan's content.]

    `acquaintances` (CR-81, `ED-IN-0318`) writes the realm's starting acquaintances (`acquaintance_pairs`,
    `seed_acquaintances`): faction co-members and the high-status seats know one another. `True` ships;
    `False` is the CONTROL ARM, the realm without the ruling.

    `foreign` (v9 IN-36) seats the EXTERNAL EMPIRE: the factions `rosters.yaml: foreign_cast` names get their
    root rung, their settlement (no parent, so outside the realm), a Proposition, their cast rows' persons
    homed there, their `offices.yaml: foreign_seats` and their goal rows. `True` is the shipped default since
    ED-IN-0310 (Jordan, 2026-11-04: the Altonian Empire and Schoenland are external nations, spoilers and limits on the game
    world). `False` is the CONTROL ARM: none of it exists (the `foreign_cast` roster says why a faction is a
    `factions` member in both arms and a world's member in one).

    `guards` (v9 IN-36, carrying IN-60's guard content) seats `cohorts.yaml: guards` -- a cohort of `weight > 1`
    sworn (`oblige`) to a principal's seat, posted at the exact rung the seat's holder is present at. `True` ships
    (ED-IN-0317: the ladder takes the flip, after CP-T09-07 (b)'s union; IN-36's EXIT read at B21b.02): `guard_weight` reads above 0
    at the King's rung and IN-59 (b)'s `audience` limb closes `move` and `migrate` into a guarded rung. A declared mover of the build and of
    every season. `False` is the CONTROL ARM (the pre-flip realm). The two switches are independent.
    [ASSUMPTION; medium; Jordan to correct; revert: the default is `False` and the realm hashes and 1-/2-season pins are re-recorded.]

    `goals` seeds `goals.yaml`'s organization goals (`seed_goals`, v9 IN-68). `False` is the CONTROL
    ARM (`harness/decision_spread.py --control`): the same realm with no goal minted, committed to or
    stanced.

    `goals_complete` (v9 FA-06) is the COMPLETENESS REFUSAL's switch, `True` by default: the world that
    seats a faction head or a body member with no goal row refuses, naming it (`goals_missing`). A test
    that plants a deliberately partial goals file passes `False`; nothing else does. Ignored when
    `goals` is `False` (the control arm seeds nothing and asks for nothing).

    `cap` limits the cast for a fast run; `None` seats every case. The cap is a PARAMETER and never
    a hidden default -- a run that quietly seated twenty people while reporting on a hundred and
    forty-three would be the confounded arm `CLAUDE.md` §0.1 pt 1 exists to refuse.

    `engine/season/npcs.yaml` says each person's institution, home and whom or what they want something of; the sentence of the want is their registry row's aim.
    A person whose case has no row yet is seated by `institution_of` and holds no want of their own: whom a want is about is written and never derived.

    ⚠ THE ROSTER IS READ, NOT MERELY SHIPPED. `04 §A.2:124` binds `data/` to RAISE on a
    declared-but-unread row and `01_AXIOMS.md` ID-13 calls such a thing *"a mechanism that does not
    exist, wearing a schema's clothes"*.
    """
    geo, ven = _load(GEOGRAPHY), venues()
    if fixtures is None:
        fixtures = DEFAULT_FIXTURES
    w = World(seed, fixtures)
    if not cast_attributes:
        # The control arm holds no drawn sheet at all: the in-play mint (`loop/census.py::_individuate`) reads the same
        # range, so a person individuated mid-season would otherwise hold one.
        w.fixtures = w.fixtures.sweep("generated_attribute_range", None)
    tension = draw_tension(seed) if tensions else None
    w.fixtures = with_tension(w.fixtures, tension)

    # -- the canonical layers -------------------------------------------------
    realm = REALM_RUNG
    w.rungs[realm] = Rung(realm, "realm")
    # THE ANCHOR INDEX (`resolve_anchor`'s one input), filled at each mint site below -- the only
    # places the key that tells a kind's rungs apart is in hand: the realm is the one (`true`), a
    # duchy is its faction's, a territory and a settlement are their geography codes.
    anchors: dict = {}
    _index_anchor(w, anchors, True, realm)

    # ED-SE-0112: A TERRITORY IS ONE TOWN AND ITS LAND, and a PROVINCE is a fixed list of towns, built as a rung over their territories (`geography.provinces`).
    # A town in no province (Himmelenger, a ruin's land), or on the list of one another power's chief town heads (Halvardshelm, ED-SE-0120), sits directly under its duchy or the realm. No hold is ever written on a province.
    #
    # **THREE DUCHIES, NOT TWO.** The ruling carries PP-726's duchy tier unchanged: *"3 duchies,
    # unchanged ownership: Almud/Valorsmark, Baralta/Hafenmark, Vaynard/Varfell."* The Crown's duchy
    # is **Valorsmark**, and Almud holds the realm seat AS WELL, which §5.3 makes the point of him —
    # *"the rulers of a nation are an exception in that they are able to influence
    # duchies/provinces/territories/settlements outside their direct chain of control."*
    #
    # ⚠ THE TENSION OVER VARFELL IS RECORDED RATHER THAN SMOOTHED. `faction_politics_v30.md:246`
    # frames Vaynard as *"first among the Jarls, not a monarch"*; tier-1 `worldbuilding_v30.md:25`
    # says *"Duke of Varfell"*. The rung is a place on a containment ladder and asserts nothing about
    # how the Jarls choose him.
    duchy_of: dict = {}
    for fac_name, duchy_name in (("Valorsmark", "Valorsmark"), ("Hafenmark", "Hafenmark"),
                                 ("Varfell", "Varfell")):
        did = f"duchy_{_slug(duchy_name)}"
        w.rungs[did] = Rung(did, "duchy")
        w.add_tenure(Tenure(f"t_{did}_in", did, realm, "contain", 0))
        duchy_of[fac_name] = did
        _index_anchor(w, anchors, fac_name, did)

    # ED-SE-0119: a listed town held by another power than the province's chief town hangs under its OWN duchy, whose ruler governs it; it stays on the list (`geography.province_lands`).
    over: dict = {}                                      # territory code -> the province rung over it
    lands = territories()                                # (territory code, old area code, name)
    area_by_code = {code: area for code, area, _name in lands}
    for pid, (_name, codes) in provinces().items():
        rid = province_rung_id(pid)
        w.rungs[rid] = Rung(rid, "province")
        _index_anchor(w, anchors, pid, rid)
        power = {code: cast.resolve_faction(geo["areas"][area_by_code[code]].get("faction")) for code in codes}
        w.add_tenure(Tenure(f"t_{rid}_in", rid, duchy_of.get(power[codes[0]], realm), "contain", 0))
        over.update({code: rid for code in codes if power[code] == power[codes[0]]})
    for tid, area, _name in lands:
        rid = territory_rung_id(tid)                    # one owner: data/rosters.py
        w.rungs[rid] = Rung(rid, "territory")
        _index_anchor(w, anchors, tid, rid)
        # CR-86: the geography's `faction: Crown` is Valorsmark's alias; `resolve_faction` is the one owner of
        # alias -> canonical, so the Crown's territories still hang off its duchy. `Uncontrolled` -> "".
        holder = cast.resolve_faction(geo["areas"][area].get("faction")) or ""
        # ⚠ A FOREIGN TERRITORY GETS NO PARENT, AND THAT IS THE POINT RATHER THAN A GAP. Schoenland
        # is on the faction roster and is FOREIGN — `rosters.yaml` records it as not
        # player-eligible, holding its territory and granting or refusing Altonian naval passage —
        # so a `contain` edge into `r_valoria` would assert it is part of the realm. It is a root
        # rung instead, which keeps it out of `descendants(realm)` and therefore out of the
        # realm's `sovereign_fraction`, where counting it would be a canon error wearing a number.
        if holder == "Schoenland":
            continue
        # The Church holds one territory and is not a duchy; an unheld territory has no duchy
        # either. Both hang off the realm, which the ladder permits.
        w.add_tenure(Tenure(f"t_{rid}_in", rid, over.get(tid) or duchy_of.get(holder, realm), "contain", 0))
    for sid, s in geo["settlements"].items():
        rid, town = settlement_rung_id(sid), s.get("place_of")
        w.rungs[rid] = Rung(rid, "community" if town else "settlement")      # v19 PROVINCES: a place is a community on its town (`geography.town_of`)
        _index_anchor(w, anchors, sid, rid)
        w.add_tenure(Tenure(f"t_{rid}_in", rid, settlement_rung_id(town) if town else territory_rung_id(s["territory"]), "contain", 0))

    # -- THE PLACE BEYOND THE BORDER (v9 IN-36; `foreign=True` only) ------------------------------------
    # A ROOT `territory` with no `contain` edge into `r_valoria` (T16's shape, above), so it is outside `descendants(realm)`, `endings_reached`'s
    # victory selector and `census`'s `uncontrolled_in_realm`. ED-IN-0609: no settlement, no hold, no Site; the faction's persons stand in it, and
    # `world_q.beyond_border` is what keeps it from being marched on or held.
    foreign_home: dict = {}
    for fac_name, place in sorted((FOREIGN_CAST if foreign else {}).items()):
        trid = territory_rung_id(place["territory"]["code"])
        w.rungs[trid] = Rung(trid, "territory")
        _index_anchor(w, anchors, place["territory"]["code"], trid)
        foreign_home[fac_name] = trid
    # A faction named in `foreign_cast` that this world did not build does not exist in it: no Proposition, no
    # member, no seat, no goal. `absent` is that set, and every site below that reads `FACTIONS` filters by it.
    absent = frozenset(FOREIGN_CAST) - frozenset(foreign_home)

    # -- the authored layers: quarters, then buildings -------------------------
    # ⚠ A SETTLEMENT WITH NO VENUE ROW WOULD SILENTLY HOLD NOBODY, so an unknown type RAISES
    # rather than defaulting. `venues.yaml` covers every type a peopled settlement has and a
    # validator asserts that; this is the second reading of the same rule, at the call site.
    buildings_at: dict = defaultdict(list)
    peopled = {sid: s for sid, s in geo["settlements"].items() if sid not in ruins()}    # MAP-1: an unpeopled place is a rung and its ground Site (SIT-1)
    for sid, s in peopled.items():
        kind = s["type"]
        if kind not in ven["buildings"]:
            raise KeyError(
                f"settlement {sid} is type {kind!r} and `venues.yaml` has no buildings for it. "
                f"A settlement with no building holds nobody and would vanish from the world "
                f"silently. Known: {sorted(ven['buildings'])}")
        srid = settlement_rung_id(sid)
        own = (ven.get("settlements") or {}).get(sid) or {}          # X1: what this settlement has beside its type's
        # v19 PROVINCES: a place is itself the community its hearths stand in (`rung_kinds` puts no community inside one), so it has no quarters.
        for q in [] if s.get("place_of") else [*ven["quarters"][kind], *(own.get("quarters") or [])]:
            qid = f"q_{_slug(sid)}_{q}"
            w.rungs[qid] = Rung(qid, "community")
            w.add_tenure(Tenure(f"t_{qid}_in", qid, srid, "contain", 0))
        for b in [*(b for b in ven["buildings"][kind] if b["slug"] not in (own.get("drop") or [])), *(own.get("buildings") or [])]:
            bid = f"b_{_slug(sid)}_{b['slug']}"
            w.rungs[bid] = Rung(bid, "hearth")
            # THE FIFTH ANCHOR FORM (v10 IN-45): a building is `{hearth: "<geography code>:<slug>"}`, so a
            # `venues.yaml: planned_works` row names a building the way a seat names a settlement — by what
            # tells it apart, never by a built rung id. One more line at a mint site, no branch in the resolver.
            _index_anchor(w, anchors, f"{sid}:{b['slug']}", bid)
            w.add_tenure(Tenure(f"t_{bid}_in", bid, srid if s.get("place_of") else f"q_{_slug(sid)}_{b['quarter']}",
                                "contain", 0))
            buildings_at[sid].append((bid, b))

    # -- a site per producing kind, at the settlement ---------------------------
    # Same rule `build_at` uses, one layer up: `work` needs somewhere to be done, and a world whose
    # sites are all in one place is the co-location defect again by another route.
    # B12a.51 (CP-T08-02): WHAT A PLACE IS ENDOWED WITH is `data/fixtures.py::endowment_for`'s answer -- one Site per entry of the settlement's list
    # under `endowment_mode`. The id is `s_<slug>_<kind>` for the first Site of a kind and `s_<slug>_<kind>_<n>` (n the 1-based ordinal) for the
    # rest, so the `uniform` arm (`harbour`) mints today's ids byte for byte. (Looping every `SITE_YIELD` kind would mint a `field` at
    # every settlement once the table has the row.)
    for sid in geo["settlements"]:                              # SIT-1 (b): a ruin is given its ground here and nothing else
        minted: dict = {}
        for k in endowment_for(w.fixtures, sid, area_of(territory_rung_id(geo["settlements"][sid]["territory"]))):
            minted[k] = minted.get(k, 0) + 1
            s_id = f"s_{_slug(sid)}_{k}" if minted[k] == 1 else f"s_{_slug(sid)}_{k}_{minted[k]}"
            w.sites[s_id] = Site(s_id, settlement_rung_id(sid), k,
                                 condition=w.fixtures.get("condition_scale"))

    # -- a dwelling per hearth, at the hearth (`ED-SE-0055`) -----------------------------------
    # `ED-SE-0051`'s `capacity(w, rung)` counts *"the rung's dwelling Sites"*, and the
    # buildings above are `hearth` RUNGS, not Sites. Jordan chose the literal reading on
    # 2026-09-25: a `dwelling` site kind, one per hearth rung. The id and starting condition are
    # built the way the producing Sites' are, one layer down: `s_` + the place's key + `_` + kind,
    # at full `condition_scale`. Iterating `buildings_at` covers every hearth this function builds,
    # because the building loop above is its only `hearth` constructor.
    # `wear_per_season.dwelling` is 0 and `band_floors.dwelling` empty (`rosters.yaml`, which says
    # why), so a dwelling wears nothing and crosses no band; MATTER does not write a Site whose wear
    # is 0 (`H-135`), so it emits no `condition.worn` either.
    # ⚠ `governance_spine.build` mints dwellings by the same rule. `corpus_run.build_at`,
    # `probes.tiny_world` and `headless.build_world` do not.
    for sid in geo["settlements"]:
        for bid, b in buildings_at[sid]:
            s_id = f"s_{_slug(sid)}_{b['slug']}_dwelling"
            w.sites[s_id] = Site(s_id, bid, "dwelling",
                                 condition=w.fixtures.get("condition_scale"))
            # B11F1.01 (CR-106 (d)): a building row MAY carry `site: {kind, condition}` (a `site_kinds` member and its starting condition; one key, because the
            # starting condition differs by row). Uniform: any row, no `serves` tag and no name read. No shipped row carries it yet, so no Site is minted here.
            if "site" in b:
                spec = b["site"]
                if not isinstance(spec, dict) or set(spec) != {"kind", "condition"} or spec["kind"] not in site_roster("site_kinds") \
                        or isinstance(spec["condition"], bool) or not isinstance(spec["condition"], int):
                    raise Unspecified(f"venues.yaml building {sid}:{b['slug']} carries `site: {spec!r}`", "engine/season/venues.yaml -- buildings",
                                      needs="`site: {kind: <a site_kinds member>, condition: <an int>}`",
                                      law="CR-106 (d) -- a venue row's `site:` is exactly a site kind and its starting condition")
                k_id = f"s_{_slug(sid)}_{b['slug']}_{spec['kind']}"
                if k_id in w.sites:
                    raise Unspecified(f"venues.yaml building {sid}:{b['slug']} carries `site: {spec!r}`, whose Site id {k_id!r} is already minted", "engine/season/venues.yaml -- buildings",
                                      needs="a `site:` kind other than the building's own dwelling", law="CR-106 (d) -- a venue row's `site:` mints a second Site, never replaces one")
                w.sites[k_id] = Site(k_id, bid, spec["kind"], spec["condition"])

    # -- a garrison per settlement, at the settlement (M4, `ED-IN-0279` clause (a)) --------------
    # Jordan ruled WHAT garrison strength is (2026-09-28, M4 planning round 2): a Site's own
    # `condition` field, `world_q.fortification_of`'s reader. One per settlement is the ruling's
    # own scope -- there is no second garrison-bearing rung kind to seed against, and `condition
    # scale` matches every other Site's starting value, so a fresh realm starts every settlement
    # equally fortified: every settlement march target here is a `WALLS` field.
    # v19 PROVINCES: a folded place keeps its own garrison, and `fortification_of` counts it among its town's walls (the place is no march target of its own).
    # ⚠ READ ON THE BATTLE PATH (`H-150`, `hole_register.yaml`).
    # `seam/wrappers/mass_battle.py` reads `world_q.fortification_of` at the march target and hands
    # it, with the target's territory, to `terrain.py::terrain_row_for_territory`: a garrison at
    # any positive condition makes the field `WALLS`, A.9's defender DR bonus. A garrison worn to
    # condition 0 is no wall.
    # ⚠ `governance_spine.build`, `corpus_run.build_at`, `probes.tiny_world` and
    # `headless.build_world` do NOT seed a garrison; `fortification_of`'s docstring names only
    # `boot/realm.py`'s build step 11.
    for sid in peopled:
        s_id = f"s_{_slug(sid)}_garrison"
        w.sites[s_id] = Site(s_id, settlement_rung_id(sid), "garrison",
                             condition=w.fixtures.get("condition_scale"))
        # B22.17 (`07_SE_campaign_supply_and_muster` (f)): THE TRAINING SITES A SETTLEMENT OF THIS TYPE IS GIVEN, `training_for`'s answer under `training_mode` (none at `uniform`, the control; shipped is `ground`), at the full
        # scale. ONE PLACE IS ONE THING (`U5b_MB_residue` §3): where the settlement's venue already carries the kind's name as a building (`b_s_014_barracks`), the Site stands at THAT building and takes
        # the venue-Site id; else at the settlement, `s_<slug>_<kind>`.
        for kind in training_for(w.fixtures, geo["settlements"][sid].get("type")):
            venue = next((bid for bid, b in buildings_at[sid] if b["slug"] == kind), None)
            s_id = f"s_{_slug(sid)}_{kind}" if venue is None else f"s_{_slug(sid)}_{kind}_{kind}"
            w.sites[s_id] = Site(s_id, venue or settlement_rung_id(sid), kind, condition=w.fixtures.get("condition_scale"))

    # -- the wound (B12a.07; `wound=True` only) ---------------------------------------------------
    # One Site per province whose geography row carries a `wound:` (Askeheim, T15, at shipped content). Off, nothing here runs.
    if wound:
        for code in sorted(c for c, p in geo["areas"].items() if "wound" in p):       # the rows the geography file authors; none is named here
            row = geo["areas"][code]["wound"]
            s_id = f"s_{_slug(code)}_{row['kind']}"
            w.sites[s_id] = Site(s_id, territory_rung_id(code), row["kind"], condition=row["condition"])

    # -- the cast ---------------------------------------------------------------
    # ⚠ **NPC CASES ARE PEOPLE; ARC CASES ARE NOT.** The NPC lane names persons -- "Carin Vedel",
    # "Inge Baralta", "Orm". The ARC lane names SITUATIONS -- "The Unworked Clause", "Vaynard's
    # Wager", "The Penitent Duke". Jordan asked for *"as many persons as there are NPC season
    # loops"*.
    #
    # ⚠ THE ARC CASES ARE NOT DISCARDED, THEY ARE NOT PEOPLE. What an arc is in this world -- a
    # situation a cast is subject to -- has no carrier yet, and inventing one here would be
    # authoring a mechanism inside a harness. Named as absent rather than faked.
    cases = list(load_cases("NPC"))
    if cap is not None:
        cases = cases[:cap]
    roster = {r["case"]: r for r in _load(ROSTER)["npcs"]}
    seats = ven["seats"]
    # The unaffiliated are spread over every `serves: []` building on the map, in settlement order,
    # so an unaffiliated life is somewhere ordinary and NOT all in one place.
    commons = [(sid, bid) for sid in geo["settlements"]
               for bid, b in buildings_at[sid] if not b["serves"]]
    n_common = 0
    marks: dict = {}        # B10.65: `{person id: the keys his row marks unaware}`, read by `seed_self_knowledge` once everybody is seated
    for case in cases:
        cid = str(case.get("id"))
        pid = f"p_{_slug(cid)}"
        row = roster.get(cid)
        inst = row.get("institution") if row else institution_of(case)
        home = None
        if row and row.get("home") in w.rungs:
            home = row["home"]
        if home is None and inst is not None:
            sid = seats.get(inst)
            if sid is not None:
                for bid, b in buildings_at[sid]:
                    if inst in b["serves"]:
                        home = bid
                        break
        if home is None:
            home = commons[n_common % len(commons)][1]
            n_common += 1
        # v9 IN-36: a person of a faction this world seated FOREIGN lives in that faction's place, over
        # `npcs.yaml`'s home (the roster's home seats NPC-011 at Lowenskyst's
        # barracks and the two others in Feldmark's commons -- the empire's persons are not in the realm).
        # `foreign_home` is empty unless `foreign=True`, so the control arm reads no faction here.
        if foreign_home:
            fac_here = cast.faction_of(cast.row(cid) or {})[0]
            if fac_here in foreign_home:
                home = foreign_home[fac_here]
        # They LIVE where they are -- the `reside` edge a `move` leaves behind and
        # only a `migrate` re-homes (`loop/effects.py::_eff_migrate`); `place_person` mints it beside the
        # first `contain`, so `world_q.residence_of` reads one edge and never falls back.
        years = _authored_age(row) if row else None
        place_person(w, pid, str(case.get("name") or cid), home, lines=_authored_lines(row or {}), sides=_authored_sides(row or {}), tongues=_authored_tongues(row or {}), passes_for=cast.heritage_of({"id": cid, "heritage": (row or {}).get("passes_for")}), **({} if years is None else {"born": age_years_to_born(years)}))
        # ⚠⚠ AUTHORED, NOT DRAWN — AND THE DRAW REMAINS AS THE NAMED FALLBACK.
        # `references/npc_registry.yaml` carries a weighted conviction vector for each of these
        # people, cited to canon, using only canonical names; a `blake2b(seed, case_id, pid)` draw
        # (`seed_pursuits`) would supply the one quantity that orders every candidate in these
        # worlds with a value that can be the precise opposite of the person's own case.
        #
        # ⚠ THE FALLBACK IS NOT DEAD CODE, AND `ID-13` IS WHY THE DISTINCTION MATTERS. It is
        # reached the moment a case is added to the corpus ahead of its registry row — which is the
        # normal authoring order. A `None` here would seed a person with no convictions at all, and a
        # person with no convictions scores every candidate identically, which is `uniform`, the
        # sweep's CONTROL arm, shipped silently as a default.
        #
        # ⚠ `seed_pursuits` IS THE SINGLE OWNER OF THE DRAW (§8) and is called rather than copied.
        authored = cast.pursuits_of(cast.row(cid) or {})
        w.persons[pid].pursuits = authored or seed_pursuits(seed, cid, pid)
        # IN-08 H10: the religious affiliations, from the same row and NEVER drawn -- a drawn creed
        # is an invented one. No fallback: a row without `affiliations:` holds none (`{}`).
        w.persons[pid].conviction = cast.conviction_of(cast.row(cid) or {})
        # v9 PC-06 K-3 (`H-85`): Thread Sensitivity, from the same row's `ts:`, set here and NEVER
        # written in play. No fallback and no draw: a row with no authored value leaves `None`, and a
        # `None` cannot pass `thread_read`'s gate (`Person.thread_sensitivity`'s comment).
        w.persons[pid].thread_sensitivity = cast.thread_sensitivity_of(cast.row(cid) or {})
        # v10 CR-20: the ten attributes, from the same row's `stats:` (legacy spellings resolve through the
        # registry), set here and NEVER written in play. Absent where unauthored: `{}` is no key, and
        # `faculty` then falls to `pool_default`.
        if cast_attributes:
            w.persons[pid].attributes = {**generated_attributes(w.world_seed, pid, w.fixtures.get("generated_attribute_range")),
                                         **cast.attributes_of(cast.row(cid) or {})}
        # v10 CR-30: DESCENT, from the same row's `heritage:`, set here and NEVER written in play. No fallback and
        # no draw: a row that states none leaves `None`, which `epistemic._term_marks` deposits as `()`.
        w.persons[pid].heritage = cast.heritage_of(cast.row(cid) or {})
        # B04.07 (A-107): the traits the row's `resonant_style:` seats, set here and NEVER written in play; a row with
        # no `resonant_style:` holds none (`frozenset()`). Held beside, never in, `Person.capability`.
        w.persons[pid].traits = cast.traits_of(cast.row(cid) or {})
        # B10.58 (A-108): the row's `manner:` offsets, within `Fixtures.manner_offset_bound`, set here and NEVER written in play; a row with no `manner:` holds none (`{}`).
        w.persons[pid].manner_offset = cast.manner_offset_of(cast.row(cid) or {}, w.fixtures.get("manner_offset_bound"))
        # B10.64, B10.65 (`U5a` edits 2, 3): the keys the row marks `unaware:`, handed to `seed_self_knowledge` once the cast is seated (`unaware:` on the registry rows). A mark is the claim NOT written.
        if unaware := cast.unaware_of(cast.row(cid) or {}):
            marks[pid] = unaware
        # v10 CR-33: the row's `lifepath:` EXPANDED into the capability keys its template names, each at
        # `pool_default` (the grant changes no POOL; it makes the key one `train` can raise, and it LOWERS the
        # obstacle the holder presents: a held key at 2 is opposed at `opposed_ob(2, opposition_rate)`, a person
        # holding none at the stand-in `opposed_ob(pool_default, opposition_rate)` -- unmeasured in magnitude), set here and
        # written in play only by `train`. The lifepath id is stored on NO Person: `capability_of` reads it and
        # drops it. No fallback and no draw: a row with no `lifepath:`, or one whose template names no key, leaves
        # `capability` as it was, `{}`.
        # B04.09: the row's authored `capabilities:` scores merge over the lifepath expansion, the authored value winning.
        cast_row = cast.row(cid) or {}
        held = {**cast.capability_of(cast_row, w.fixtures.get("pool_default")), **cast.capabilities_of(cast_row)}
        if held:
            w.persons[pid].capability = {**held, **w.persons[pid].capability}
    # B10.62: each authored `relations:` entry, on the side that holds it, once every person is seated (a `to` seated later in the cast is then a person).
    # A relation toward a case a `cap` left unseated is dropped with the case (`seat_guards`' partial skip); no shipped row authors one.
    seed_relations(w, [(f"p_{_slug(cid)}", f"p_{_slug(to)}", ground, valence, weight)
                       for cid in (str(c.get("id")) for c in cases)
                       for to, ground, valence, weight in cast.relations_of(cast.row(cid) or {})
                       if f"p_{_slug(to)}" in w.persons])
    # B37p.01: each authored `kin:` entry, as a `kin` Tenure on the side that holds it (`seed_kin`); a tie toward a case a `cap` left unseated is dropped with the case.
    secrets: dict = {}
    for cid in (str(c.get("id")) for c in cases):
        row, pid, seated = cast.row(cid) or {}, f"p_{_slug(cid)}", lambda ids: tuple(x for x in (f"p_{_slug(k)}" for k in ids) if x in w.persons)
        secrets.update({(pid, f"p_{_slug(to)}"): seated(who) for to, who in cast.kin_kept_secret(row).items()})
        if (who := cast.house_kept_secret(row)) is not None:
            secrets.update({(pid, prop): seated(who) for prop in FACTION_BY_PROP})
    seed_kin(w, [(f"p_{_slug(cid)}", f"p_{_slug(to)}", role)
                 for cid in (str(c.get("id")) for c in cases)
                 for to, role in cast.kin_of(cast.row(cid) or {})
                 if f"p_{_slug(cid)}" in w.persons and f"p_{_slug(to)}" in w.persons])

    # -- WHO BELONGS TO WHAT ----------------------------------------------------
    #
    # §14.2, verbatim: **"A faction IS a Proposition plus its `commit` edges."** §15's cardinality
    # table annotates `commit : Person -> Proposition, many` as **"this is faction membership"**.
    # `members`, `leaders`, `footprint` and `density` (`queries/world_q.py`) read these
    # edges and return nothing without them.
    #
    # ⚠⚠ **MOOD IS `OUGHT` AND THE SUBJECT IS A PERSON — RULED by Jordan, 2026-09-13: *"Faction
    # creed as an ought: sure. Weight it by their loyalty tho."*** The hazard it clears is real and
    # constrains the SHAPE of the creed:
    #
    # Q4 (`world_q.questions_for`) raises a standing question from every live `commit` to an OUGHT,
    # with `referents = (prop.subject,)`, and `decision/options.py`'s clause 3 is
    # `subject in referents(q)` — so a Proposition's subject becomes the SUBJECT OF EVERY CANDIDATE
    # it generates. Subject the creed on a faction NAME and every faction's members deliberate
    # each season about a string naming no entity in the world (ED-IN-0210 Ruling 1 — *"verbs
    # invoke mechanisms or interactions between a character and another entity/character. they are
    # not fiats."*).
    #
    # So the creed is subjected on **the faction's authored leader**, a person id, and its
    # CONTENT is the `role_template` — `scope` carries the template name and `value` the faction's.
    # Neither is invented: the leader comes from `rosters.yaml: faction_leaders.by_faction` and the
    # template from `role_templates.by_faction`, both transcribed from `faction_canon_v30.md` §4.
    # The Proposition names canon's own two handles and no authored sentence (§14.1 makes the
    # carrier IMMUTABLE).
    #
    # ⚠ **A FACTION WITH NO LEADER AND NO TEMPLATE KEEPS `HOLDS`, AND THAT IS THE SILENCE SHOWING
    # THROUGH RATHER THAN A FALLBACK.** `Guilds` and `Schoenland` have neither in canon, so there
    # is no creed to utter and nothing to be loyal to — `cast.loyalty` returns `None` for both for
    # the same reason. `members()` reads a `commit` edge's KIND and OBJECT, never the Proposition's
    # mood, so membership in those two is unaffected; what they lack is a standing question.
    for fac_name in sorted(FACTIONS):
        if fac_name in absent:            # v9 IN-36: a foreign faction this world did not seat has no creed to utter
            continue
        fid = faction_prop_id(fac_name)   # one owner: data/rosters.py
        # a body with no seat puts forward its known face, and no member is set thinking each season about a leader they may never have heard of (ED-IN-0660)
        lead_cid = OPENLY_LED_BY[fac_name][0] if known_by_its_people(fac_name) and OPENLY_LED_BY.get(fac_name) else cast.faction_leader(fac_name)
        lead_pid = f"p_{_slug(lead_cid)}" if lead_cid else None
        template = ROLE_TEMPLATE_OF.get(fac_name)
        if template is None or lead_pid not in w.persons:
            w.propositions[fid] = Proposition(fid, "HOLDS", fac_name,
                                              "is a faction of this world", True, 0)
            continue
        # B21b.05 (IN-30): the creed's mood and predicate are `rosters.yaml: factions.creed`'s, the shape `world_q.faction_props` reads
        w.propositions[fid] = Proposition(fid, FACTION_CREED["mood"], lead_pid, FACTION_CREED["predicate"],
                                          fac_name, 0, scope=template)
    unplaced: list = []
    for case in cases:
        cid = str(case.get("id"))
        pid = f"p_{_slug(cid)}"
        r = cast.row(cid)
        fac_name, sub, raw = cast.faction_of(r) if r else (None, None, "")
        if fac_name in absent:
            # v9 IN-36: a person of a foreign faction this world did not seat is UNPLACED, exactly as the
            # cell read before the faction was on the roster (`Altonia`, raw) -- counted, not dropped.
            fac_name = None
        if fac_name is None:
            # ⭐ **UNPLACED IS A CORRECT OUTCOME, NOT A PENDING ONE — RULED by Jordan,
            # 2026-09-14: *"Not everyone has to belong to a faction."*** Some cases name an
            # affiliation on no roster (`Independent (Southernmost Wardens)`, the dissolved Virke
            # syndicate) and they stay unaffiliated. `Altonia` is a FOREIGN faction: in a
            # `foreign=True` world its people are placed; otherwise they are unplaced, via `absent`.
            #
            # ⚠ SO DO NOT "FIX" THIS BY GROWING THE ROSTER. Jordan's precedent at
            # `state/carriers.py`'s Office check (*"Wouldn't it just imply that we don't have enough
            # factions?"*) is about an OFFICE, which is a seat inside a faction and cannot exist
            # without one. A PERSON is not a seat. An unaffiliated person is a person, and a world
            # where everyone carries a banner has no room for someone who does not.
            #
            # They are still COUNTED rather than dropped — `census` reports `_unplaced_cast`, and
            # `test_the_populated_world_is_not_everybody_in_one_room` asserts
            # `placed + unplaced == persons`, so a person lost to a resolution bug is still
            # distinguishable from a person who belongs to nobody.
            unplaced.append((cid, raw))
            continue
        fid = faction_prop_id(fac_name)   # one owner: data/rosters.py
        w.add_tenure(Tenure(f"t_{pid}_member", pid, fid, "commit", 0))
        # -- AND WHAT THAT MEMBERSHIP IS WORTH TO THEM --------------------------
        #
        # ⭐ Jordan, 2026-09-13: *"The faction one is factored by loyalty."* The `commit` edge says
        # a person belongs; it cannot say how much they mean it, and a faction whose members all
        # pull equally hard is not a political game. So the creed's referent — the leader — gets a
        # STANCE ROW weighted by `cast.loyalty`, and `queries/person_q.py::stance_toward` is what
        # reads it: `valence * weight` summed over the rows naming a candidate's subject, added to
        # every candidate the creed's own Q4 question generates.
        #
        # ⚠⚠ **THE LOYALTY DOES NOT GO ON `Tenure.degree`.** No builder writes `degree` on a `commit`
        # Tenure (`state/carriers.py`); its one reader, `queries/faction_q.py::head`, is vacuous until
        # one does, and writing the loyalty there would change who heads the faction. A stance row has
        # a reader today, so the loyalty changes what people do.
        #
        # ⚠ **NO ROW WHERE THERE IS NO CREED, AND NO ROW AT ZERO WEIGHT EITHER.** `stance_from_loyalty`
        # returns `None` for the two template-less factions and `(+1, 0)` at exact indifference,
        # which `stance_toward` sums to the same nothing as an absent row — so an indifferent member
        # is not quietly given a push. The row is appended for it anyway, because `census` counting
        # rows is how a zero-weight member stays visible.
        # ⚠⚠ **THE CREED IS NOT PINNED AS A GOLDEN — RULED by Jordan, 2026-09-14:
        # *"whatever you run for the first time IS the baseline since this is new stuff."*** The
        # control arm is the same build with `cast.faction_leader` stubbed to `None`, so every
        # faction falls back to `HOLDS` and no stance row is written. The PINNED claims are
        # structural and live in `test_the_populated_world_is_not_everybody_in_one_room`.
        #
        # THE CREED'S EFFECT DEPENDS ON `question_aggregation_rule`, AND THE TIEBREAK IS `H-54`'s
        # ROW. `question_sources` puts `need` LAST, but the person's OWN want is also a `need`, and
        # `questions_for` breaks a within-source tie on `q.id`: `q:need:fac_…` sorts before
        # `q:need:prop_…`, so under `first` **every member's faction creed silently outranks their
        # personal ambition, decided by the spelling of an id.** That is the undeclared tiebreak
        # `W-D` names and `H-54` owns; disposition follows `W-D`'s: DECLARED and LEFT ALONE --
        # renaming these ids to win the sort would be gaming an undeclared tiebreak, and flipping
        # `question_aggregation_rule` is a design edit to a hole whose own roster note says `first`
        # is kept *"as the sweep's control — not because it is argued for"*.
        prop = w.propositions[fid]
        st = cast.stance_from_loyalty(cast.loyalty(r, fac_name))
        if st is not None and str(prop.mood).upper() == "OUGHT":
            # v11 CR-87 (ED-IN-0335; `Fixtures loyalty_toward_creed`, H-256): THE ROW NAMES THE CREED, NEVER ITS
            # HEAD PERSON, AND NO LOWER THAN THE MEMBER BAND -- a disloyal member's -4 toward the King was a betrayal
            # with no series of events behind it. `False` is the revert: the row toward `prop.subject`, unbounded.
            if w.fixtures.get("loyalty_toward_creed"):
                w.persons[pid].stance.append((fid, *cast.loyalty_in_band(st)))
            else:
                w.persons[pid].stance.append((prop.subject, st[0], st[1]))
    # Reported by `census`, never read by the loop.
    w._unplaced_cast = unplaced

    # -- WHAT EACH FACTION HOLDS ------------------------------------------------
    #
    # §14.2's closing note is both the licence and the warning: *"A Proposition may be a `hold`
    # subject and is never destroyed, so a memberless faction leaves territory held by a banner
    # nobody carries."* That is how canon's holdings attach at all — `geography_v30.md`'s
    # starting-control table names an owner per PROVINCE and never a person, so the holder has to
    # be the faction, and a faction IS a Proposition. The declared defect is §54's, not repaired
    # here.
    #
    # ⚠ `Uncontrolled` WRITES NO EDGE, AND THAT IS THE MECHANISM WORKING. It is the geography's own
    # value for a province nobody holds; `cast.resolve_faction` returns `None` for it, so the
    # province lands in `sovereign_fraction`'s `undetermined_count` instead of being quietly
    # assigned to somebody. An unheld province is a fact about the world and a thing to play for.
    #
    # ⚠⚠ **THE HOLDER IS THE FACTION'S HEAD, A PERSON.** §14.2's note is still true about the
    # CARRIER (a Proposition may be a `hold` subject), but `in_holdings` -- *a `hold` whose object
    # is a RUNG* -- is false for a faction subject, so a seat declaring `revocation: "holdings"`
    # would refuse every revocation forever while looking like a working precondition.
    # `World._refuse_bad_hold` raises on a faction `hold` subject (`rosters.yaml: hold_subject_kinds`).
    #
    # ⚠ **THE LEADER IS `cast.faction_leader`, THE EXISTING OWNER, AND NO SECOND MAPPING IS MINTED
    # HERE.** The same handle the creed above is subjected on (`rosters.yaml:
    # faction_leaders.by_faction`, transcribed from `faction_canon_v30.md` §4) decides who holds
    # the faction's provinces, so "who heads this faction" has one answer in this file rather than
    # two.
    #
    # ⚠ **AND A FACTION WITH NO AUTHORED HEAD HOLDS NOTHING — THE SILENCE SHOWS THROUGH, AS IT
    # DOES FOR THE CREED.** `Guilds` and `Schoenland` have no `leader:` in canon, so a province
    # of theirs becomes unheld -- the same reading `Uncontrolled` gets one comment up: an unheld
    # province is a fact about the world and a thing to play for, and inventing a holder for it
    # would put a person canon does not name in charge of a territory. Counted, not swallowed: the
    # census reports it below.
    unheld_for_want_of_a_head: list = []
    for tid, area, _name in territories():
        held_by = cast.resolve_faction(geo["areas"][area].get("faction"))
        if held_by is None:
            continue
        lead_cid = cast.faction_leader(held_by)
        lead_pid = f"p_{_slug(lead_cid)}" if lead_cid else None
        if lead_pid is None or lead_pid not in w.persons:
            unheld_for_want_of_a_head.append((territory_rung_id(tid), held_by))
            continue
        w.add_tenure(Tenure(f"t_hold_{territory_rung_id(tid)}", lead_pid, territory_rung_id(tid), "hold", 0))
    # Reported by `census`, never read by the loop.
    w._unheld_for_want_of_a_head = unheld_for_want_of_a_head

    # -- WHO GOVERNS: OFFICES AND TITLES ----------------------------------------
    #
    # ⭐ RULED by Jordan, 2026-09-13: *"a faction is not just comprised of people but also offices
    # and titles."* Membership above is the people; this is the other two.
    #
    # ⚠ **BUILT FROM `references/npc_registry.yaml`'s `role`, NOT FROM THE PROSE TABLES.**
    # `faction_politics_v30.md` §1.2c/§1.3c and `npc_behavior_v30.md` §2.16/§2.17 disagree about
    # Inner Circle membership; ⭐ Jordan ruled: *"NPC behaviour supersedes faction politics"*
    # (recorded at `rosters.yaml`'s precedence block as tier 2a). The registry matches the
    # superseding document, so reading `role` per person builds to the ruling and never touches
    # the contested prose.
    #
    # ⚠ `body` IS `None` FOR ALL BUT THE THREE AUTHORED OVERLAYS, AND THAT IS HONEST RATHER THAN
    # LAZY. §11 makes `rung?` optional and `office_bodies` carries a faction's TOP organs only (see
    # `rosters.yaml`'s `office_bodies` note). An office with a declared FACTION and no body is
    # lawful (`office_faction(None, declared)`) and says exactly what is known: who they answer
    # to, not which organ they sit in.
    #
    # ⚠ THE THREE OVERLAYS WIN WHERE THEY EXIST. `cases/exercises/{NPC-008,NPC-033,NPC-038}.yaml`
    # carry an authored `office:` block — post, body-or-faction, and a `remit:` read from the
    # case's own nouns with the reasoning attached. They are the tree's own worked examples of how
    # an office is authored, so they are read rather than overridden, and their `body`/`faction` is
    # taken as-is so a derived faction cannot be forced to disagree with the constructor.
    #
    # ⚠ EVERY OTHER OFFICE CARRIES `remit_acts: []`, WHICH IS A DECLARED ABSENCE. Canon states no
    # per-post remit, and the five remit acts are a CLOSED set whose members gate verbs — inventing
    # one would silently hand somebody an authority nobody granted. An empty remit is lawful and
    # grants nothing.
    # ⚠⚠ **THE SEATING BELOW FILLS AN EMPTY REMIT FROM `rosters.yaml: remit_default`, WHICH IS THE
    # THING THIS PARAGRAPH REFUSES TO DO.** The refusal is correct AS CANON — Jordan asked for a
    # generic remit explicitly and only *"for testing purposes for now"* (2026-09-18), so the tree
    # hands out an authority nobody granted, ON PURPOSE. The default is transparently wrong
    # (every office gets every act), which is what stops it reading as design; the per-POST remits
    # that replace it must meet the standard above.
    overlays = _rescales_once()   # `boot/` owns the overlay
    seated, no_post, occupations, proposed = 0, [], [], []
    # `offices.yaml` row id -> the Office id that stands for it (matched below, or minted after the
    # loop), and the loop-built offices no row matches. Both reported by `_office_census`.
    authored: dict = {}
    unauthored: list = []
    for case in cases:
        cid = str(case.get("id"))
        pid = f"p_{_slug(cid)}"
        r = cast.row(cid)
        if r is None:
            continue
        fac_name, _sub, _raw = cast.faction_of(r)
        if fac_name is None or fac_name in absent:
            continue                          # unplaced above; an office needs a faction (§11)
        over = (overlays.get(cid) or {}).get("office") or {}
        title = cast.title_of(r)
        governs = title_domain(title) if title else None
        # ⚠⚠ **AN OFFICE IS A SEAT, NOT AN OCCUPATION.** An Office per registry `role` would make
        # `leaders(w, faction) == members(w, faction)` — everybody a leader, and no seat scarce
        # enough to be worth competing for. §11: an Office carries `conferral`, `revocation`,
        # `establishment[]` and `upkeep`. A copyist and a hedge-school teacher have none of those;
        # they have work.
        #
        # THE DISCRIMINATOR IS AUTHORED, NOT INFERRED. `references/npc_registry.yaml` packs a
        # SUB-ORGANIZATION into its `faction` cell — `Crown (Inner Circle)`, `Hafenmark (Inner
        # Council)`, `Varfell (Jarl Council)`, `Crown (Ministry)`, `Crown (Royal Family)` — and an
        # occupation carries none. So: a sub-organization, a title on the governance ladder, or an
        # authored `office:` overlay. Anything else is a life, and the registry still records what
        # they do.
        #
        # ⚠ `Royal Family` SEATS ONE, AND THAT IS THE MARGINAL CALL SAID OUT LOUD. A lineage is not
        # an organ, but the three rows it covers are the Heir Apparent, the Widow Regent and a
        # Princess married into Altonia — succession seats, which is the one thing a `hold` on a
        # realm-scale office is for. Recorded rather than silently included.
        if not (over or governs or _sub):
            occupations.append(cid)
            continue
        # A TITLED POST IS THE BARE TITLE, so `title_domain` resolves and `Office.__post_init__`
        # sets `scope_rung` to the rung it governs. `role` carries the same fact as prose
        # ("Duke (Varfell Leader)"), which that lookup cannot match.
        post = str(over.get("post") or (title if governs else r.get("role") or "")).strip()
        if not post:
            no_post.append(cid)
            continue
        # ⚠ THE SUB-ORGANIZATION BECOMES THE `body` WHERE IT NAMES ONE, AND THE GAIN IS THE
        # CONSTRUCTOR'S CROSS-CHECK, NOT THE FIELD. With a body, `office_faction` DERIVES the
        # faction and refuses a body/faction mismatch; with `body=None` the faction is taken on the
        # caller's word. So a Crown person whose row said `Hafenmark (Inner Council)` now raises
        # instead of seating quietly. EXACT MATCH, not substring: `Inner Circle / Löwenritter
        # Liaison` (NPC-035) and `dual-loyalty: Crown Inner Circle agent…` (NPC-034) resolve to
        # nothing and keep `body=None`, which is honest — each names two allegiances and canon has
        # no organ for either shape.
        body = over.get("body") if over else (_sub if _sub in BODY_FACTION else None)
        # ⚠ `offices.yaml`'S OVERLAY. The seat this loop builds is MATCHED to its authored row by
        # `holder` case id, and the row's `rung` (resolved -- `resolve_anchor`), `remit_acts`,
        # `conferral` and `revocation` are laid on it; the loop's own `post`, `body` and `faction`
        # stand (`rosters.yaml: remit_default`'s note). A seat with no rung leaves its holder's
        # purview empty, so `requisition`/`issue`/`open_case` refuse on `authority` (`H-163`).
        # A case may name MORE than one row (NPC-020 holds two): match on `post` first, the one
        # field both this loop and `offices.yaml` author independently. `offices.yaml`'s `post` is
        # a NORMALISED spelling for three rows (`03` §A.15 rows 5, 14, 17 -- a live registry post
        # carrying a parenthetical condition or a co-title, e.g. "Queen (Widow Regent if Almud
        # eliminated)" against the authored `Queen`), so a holder with exactly ONE row is matched
        # on the case id alone rather than left unmatched by a spelling this fold does not correct.
        _off_candidates = OFFICES_BY_HOLDER.get(cid, ())
        if len(_off_candidates) == 1:
            _off_row = _off_candidates[0]
        else:
            _off_row = next((cand for cand in _off_candidates if cand.get("post") == post), None)
        oid = _seat_id(_off_row, cid)
        if _off_row is not None:
            rung = seat_anchor(w, anchors, _off_row)
            # A seat holds a remit act iff its row names it: nothing the loop seated it with survives.
            remit = authored_remit(_off_row)
            authored[_off_row["id"]] = oid
        elif governs is not None:
            # A TITLED holder with no authored row would be seated rungless, silently.
            raise Unspecified(
                f"{cid} holds the title {title!r} and `offices.yaml` has no row for the seat",
                "offices.yaml -- seats",
                needs="a row naming this holder, so the seat has an anchor",
                law="a titled seat sits at the rung its title governs (r2 03 §A.8); no row, no rung")
        else:
            # A seat the registry derives and no row authors (none in the shipped cast since B21.03
            # gave NPC-084's `guild leader` a row). It has no anchor to resolve and invents none.
            rung, remit = None, remit_or_default(over.get("remit"))
            unauthored.append(oid)
        w.offices[oid] = Office(
            oid, post, rung, remit,
            scope_rung=seat_scope(w, anchors, _off_row, rung),
            body=body,
            faction=(over.get("faction") if over else None) or (None if body else fac_name),
            conferral=(_off_row or {}).get("conferral"),
            revocation=(_off_row or {}).get("revocation"),
            modifier=(_off_row or {}).get("modifier"),
        )
        w.add_tenure(Tenure(f"t_{oid}_hold", pid, oid, "hold", 0))
        seated += 1
        # ⚠ A PROPOSED SEAT IS SEATED AND COUNTED AS PROPOSED. The registry marks each row
        # `canonical` or `proposed`; dropping the proposed would discard authored work, and hiding
        # the distinction would let a proposal read as canon.
        if str(r.get("status")) != "canonical":
            proposed.append(cid)
    # -- THE AUTHORED SEATS NO LOOP-BUILT SEAT STANDS FOR: MINTED FROM THE ROW ALONE ---------------
    # The loop seats a person from the registry; it never saw these holders as seated (the King's
    # second seat and people the registry gives no seat). The row IS the seat -- id, post, body/faction, rung, remit, bases --
    # and its holder takes it with a `hold`. A row's holder must be a person the cast built (a seat
    # nobody can sit in would be a ghost in `leaders`), and a minted seat grants exactly its
    # authored remit: it held nothing before, so nothing is "kept" (`authored_remit`).
    minted: list = []
    # v9 IN-36: and the foreign seats of the factions this world seated (`offices.yaml: foreign_seats`).
    seat_rows = tuple(OFFICES_SEATS) + tuple(r for r in FOREIGN_SEATS if r["faction"] in foreign_home)
    for row in seat_rows:
        if row["id"] in authored:
            continue
        # A ROW WHOSE `holder:` IS NULL IS A VACANT SEAT: built, with no `hold`, and filled in play (`seed_content` tells those who may).
        # ⚠ A NEW row only: nulling a shipped row's holder leaves the per-case loop to seat that person again from their registry role.
        pid = None if row["holder"] is None else f"p_{_slug(row['holder'])}"
        if pid is not None and pid not in w.persons and cap is not None:
            continue                  # a deliberately partial cast: the per-case loop skips its absent too
        if pid is not None and pid not in w.persons:
            raise Unspecified(
                f"{row['id']} names the holder {row['holder']!r}, who is not in the cast this "
                f"realm built", "offices.yaml -- seats",
                needs="a holder from the built cast (a `cap` that drops the cast drops the seat)",
                law="r2 03 §A.14 -- the holder is a case id in the cast")
        # a person the cast built may still have no registry row (the per-case loop above skips
        # `r is None` for the same reason), and the seat's `proposed` status is read off that row
        holder_row = None if pid is None else cast.row(row["holder"])
        if pid is not None and holder_row is None:
            raise Unspecified(
                f"{row['id']} names the holder {row['holder']!r}, who is in the cast this realm "
                f"built but has no `npc_registry.yaml` row", "offices.yaml -- seats",
                needs="a holder with a registry row, so the seat's canonical/proposed status is known",
                law="r2 03 §A.14 -- the holder is a case id in the cast; the registry row is what "
                    "says whether the seat is canon or proposed")
        rung = seat_anchor(w, anchors, row)
        if row["id"] in w.offices:
            # a MINTED seat is one no loop-built seat stands for, so its id must be fresh: the
            # assignment below would otherwise REPLACE the seat already standing under it, and its
            # holder's `hold` would then name a different office than the one he sat in
            raise Forbidden(
                f"the minted seat {row['id']!r} names an id a seat already stands under "
                f"({w.offices[row['id']].post!r})", "offices.yaml -- seats",
                needs="a seat id no other seat in the realm carries",
                law="one seat per id -- a minted row that reuses an id overwrites the seat it "
                    "names without a sound")
        w.offices[row["id"]] = Office(
            row["id"], row["post"], rung, authored_remit(row), scope_rung=seat_scope(w, anchors, row, rung),
            body=row.get("body"), faction=row.get("faction"),
            conferral=row.get("conferral"), revocation=row.get("revocation"), modifier=row.get("modifier"))
        if pid is not None:
            w.add_tenure(Tenure(f"t_{row['id']}_hold", pid, row["id"], "hold", 0))
            seated += 1
        authored[row["id"]] = row["id"]
        minted.append(row["id"])
        if holder_row is not None and str(holder_row.get("status")) != "canonical":
            proposed.append(row["holder"])
    # -- A SEAT'S OBLIGEES SERVE IT (`obligees:`; `04 §B.7` call 2: a council is one seat and many
    # holders, through `oblige`). Opened with no term: `term?` is lawful null, and a seat seeded at
    # world-gen has no opening act to declare one (`_eff_oblige` is the act that does).
    for row in seat_rows:
        seat = authored.get(row["id"])
        if seat is None:
            continue                  # a `cap` dropped this seat's holder, so the seat does not exist
        holder_pid = None if row["holder"] is None else f"p_{_slug(row['holder'])}"
        for ob in row.get("obligees") or ():
            opid = f"p_{_slug(ob)}"
            if opid == holder_pid:
                # checked BEFORE the `cap` skip below: a seat's holder does not serve his own seat,
                # whether or not a partial cast kept him (`_req_oblige` clause 3's rule)
                raise Forbidden(
                    f"{row['id']} lists its own holder {row['holder']!r} among its obligees",
                    "offices.yaml -- seats",
                    needs="obligees other than the seat's holder",
                    law="`_req_oblige` clause 3 -- the occupant is not his own seat's obligee")
            if opid not in w.persons and cap is not None:
                continue
            if opid not in w.persons:
                raise Unspecified(
                    f"{row['id']} names the obligee {ob!r}, who is not in the cast this realm "
                    f"built", "offices.yaml -- seats",
                    needs="an obligee from the built cast", law="r2 03 §A.14 -- `obligees` are case ids")
            w.add_tenure(Tenure(f"t_{seat}_oblige_{_slug(ob)}", opid, seat, "oblige", 0))
    # The index `resolve_anchor` read, kept on the world so a test can resolve a form no row uses
    # (`{settlement: ...}`) and so a mutated resolver is observable. The loop never reads it.
    w._anchors = anchors
    seat_parish_questions(w)
    w._office_census = {"seated": seated, "no_post": no_post,
                        "occupations": occupations, "proposed_seats": proposed,
                        "authored": authored, "minted": minted, "unauthored": unauthored}

    # -- WHAT EACH PERSON WANTS, AND WHOM OR WHAT IT IS ABOUT ---------------------
    # `npcs.yaml: wants`, each for a thing (ED-IN-0656): written, never dealt. Each is a person's own OUGHT and `commit`, and rides the world as `Fixtures own_wants`, read person-side. All are committed at the build, and
    # `world_q.ambitions` says which of them a person is after now.
    wants = goals_data.wants_of_rows({f"p_{_slug(str(c.get('id')))}": roster.get(str(c.get("id"))) for c in cases}, lambda x: x if x in w.rungs or x in w.offices else f"p_{_slug(str(x))}")
    held, sits = [], {t.object: t.subject for t in w.tenures if t.kind == "hold" and t.live and t.object in w.offices}
    for want in wants:
        if want.about in w.offices:      # to keep a post nobody else is after is a matter of the ground it stands on
            want = replace(want, about=w.offices[want.about].rung or want.holder)
        if want.holder not in w.persons or (want.about not in w.persons and want.about not in w.rungs):
            continue
        want = replace(want, gives=who_could_grant(w, want, sits))
        w.propositions[want.prop] = Proposition(want.prop, "OUGHT", want.about, want.text, True, 0)
        w.add_tenure(Tenure(f"t_{want.prop}_commit", want.holder, want.prop, "commit", 0))
        held.append(want)
    w.fixtures = w.fixtures.sweep("own_wants", tuple(held))

    # -- WHAT EACH ORGANIZATION IS FOR: THE GOALS (v9 IN-68, A-32) ---------------------------------
    # AFTER the creed (its members are the faction goal's), the offices (a body's and a seat's holders)
    # and the ties (so a goal Proposition cannot enter a tie's pools), and before the cohorts, which
    # commit to nothing. World-gen only: a person committed here keeps the edge through a succession
    # unless a `release` ends it (a seat's or body's aim counts only while they hold the office, `world_q.ambitions`), while a `seat_holders` referent follows the seat (IN-67). `goals=False`
    # builds the control arm.
    # v9 FA-06: the world that seats an organization no row is about REFUSES (`goals_complete`).
    # B12b.45: the drawn Tension's goal rows are seeded beside them, in the one call (`derives` resolves across all three).
    w._goal_census = seed_goals(
        w, tuple(g for g in goals_data.goals() + (tension.goals if tension is not None else ())
                 if goals_data.org_faction(g.org_kind, g.org) not in absent)
        if goals else (), w._office_census["authored"],
        {f"p_{_slug(str(c.get('id')))}": str(c.get("id")) for c in cases}, partial=cap is not None,
        complete=goals and goals_complete)

    # -- THE POPULATION: ONE AUTHORED COHORT PER POPULATED RUNG ------------------------------
    #
    # ⭐ `ED-IN-0255` (Jordan, 2026-09-18): subsistence is *"a territorial issue"*, carried by *"NPC
    # synecdoches that just represent the overall population affected"*, and *"lords and guild
    # members"* do not worry about it. So the larder draw feeds only cohorts
    # (`world_q.subsistence_draw`), and THIS is where the realm gets its cohorts: `cohorts.yaml`,
    # authored rows read once here (`ED-WR-0011` option A -- no clock and no formula mints one).
    #
    # ⚠ LAST, AFTER THE WHOLE CASE-DERIVED CAST: every tie, membership, holding and office has
    # been decided before a cohort exists, so none of them can land on one, and
    # ⚠ AND AFTER THE DWELLINGS, because the ceiling reads `capacity`, which counts them.
    names = {settlement_rung_id(sid): str(s.get("name") or sid)
             for sid, s in geo["settlements"].items()}
    temps = temperament_rows()
    seat_cohorts(w, cohort_rows(), names, temps)
    seat_the_raised(w, seat_rows)
    seat_shrines(w)
    # v9 IN-36 (IN-60's content): AFTER the population cohorts, so a guard never lands on a population row's
    # id or capacity read, and AFTER the seats, whose holders it is posted beside. `guards=False` seats none.
    if guards:
        seat_guards(w, guard_rows(), w._office_census["authored"], partial=cap is not None, temperaments=temps)
    # v10 IN-45 (M5, option (B)): THE WORKS THE SETTING PLANNED, minted LAST so no tie, creed, seat, goal or
    # cohort above can have read them; an empty `venues.yaml: planned_works` is the control.
    mint_planned_works(w, ven.get("planned_works") or [], anchors, w._office_census["authored"],
                       partial=cap is not None)
    # B12a.52 (`07_SE_treasury_granary_B` §4 (b), superseding `07_SE_ground_and_granaries` §4 (c)'s seed): THE TREASURY IS THE GRANARY. Under `ground`
    # only; AFTER the offices are seated (the seed reads them) and the cohorts (it reads their want), beside the works. `uniform` writes nothing here.
    if w.fixtures.get("endowment_mode") == "ground":
        seed_stores(w, geo)
    # -- WHO KNOWS WHOM AT THE START (CR-81, `ED-IN-0318`): last, once every person, seat and membership exists.
    # `acquaintances=False` is the control arm.
    if acquaintances:
        w._acquaintances = seed_acquaintances(w, acquaintance_pairs(w, seat_rows, w._office_census["authored"]))
    # v12 B11.08 (`08_FI_01` edit 6; A-32): WHO HOLDS WHICH SEAT AS THE REALM HEARD IT, beside the acquaintances and after the last seat is seated.
    w._seat_news = seed_seat_news(w)
    # B38.04 (`20_NARRATIVE_C` edit 1): AND WHO HOLDS EACH SEAT AND RUNG, as a claim of his own that can go stale -- beside the seat news, after the last seat is seated.
    # `seed_holders=False` is the control arm.
    if seed_holders:
        seed_held_by(w)
    seed_promises(w, [(f"p_{_slug(cid)}", f"p_{_slug(to)}", post) for cid in (str(c.get("id")) for c in cases) for to, post in cast.promised_posts_of(cast.row(cid) or {})
                      if f"p_{_slug(cid)}" in w.persons and f"p_{_slug(to)}" in w.persons], seed_holders)
    seed_worn_sites(w)
    seed_grievance(w, tension.seeds if tension is not None else (), {str(c.get("id")): f"p_{_slug(str(c.get('id')))}" for c in cases})
    # v14 B43.08 (c_war BS-1; A-32 by precedent): AND WHICH PARTIES THE REALM HOLDS, as its seated persons heard their creeds -- beside the seat news.
    w._creed_news = seed_creed_news(w)
    seed_open_leaders(w, partial=cap is not None)
    seed_circles(w, partial=cap is not None)
    # ROY-1 (K07a, K10): THE CLAIMS THE CONTENT FRAGMENTS SEED, and the vacancy of every seat built empty. No row and no vacant seat writes nothing.
    seed_content(w, seat_rows, anchors, partial=cap is not None)
    # B21.55 repair (A-22): WHAT EACH SEAT'S HOLDER KNOWS OF WHOM IT COMMANDS -- after every seat, oath (the guards' too) and
    # acquaintance exists, so only the sworn men he does not already know are made known.
    seed_command_knowledge(w)
    seed_skill_knowledge(w)
    # B10.65 (`U5a` edit 3): WHAT EACH PERSON BELIEVES OF HIMSELF, once everybody and every acquaintance is seated; a cast row's `unaware:` marks are the claims left out.
    seed_self_knowledge(w, marks)
    # v11 CP-T03-03: THE ARMS A RUNG IS BUILT HOLDING (`rosters.yaml: arms_at_build`), the last-but-one write. The
    # shipped roster is empty (the inventory is Jordan's).
    seed_arms(w)
    # EVERY PERSON HOLDS A DRAWN SHEET (`state/carriers.py::generated_attributes`, one keyed draw per person and
    # attribute on `Fixtures generated_attribute_range`): the cohorts, guards and foreign cast seated after the case loop
    # take theirs under anything they already hold, key by key. The very last write, after the arms;
    # `cast_attributes=False` writes nothing.
    if cast_attributes:
        span = w.fixtures.get("generated_attribute_range")
        for p in w.persons.values():
            p.attributes = {**generated_attributes(w.world_seed, p.id, span), **(p.attributes or {})}
    # v19 FIELDS: THE HEADS EACH RUNG WAS MADE WITH, what it is short of hands against (`world_q.labour_ratios`). Before the armies, so men under arms count as lost.
    here = presence_map(w)
    w.fixtures = w.fixtures.sweep("hands_at_founding", tuple((rid, labour(w, rid, {}, here)) for rid in _site_rungs(w)))
    # B22.23 (`14_VERBS_MILITARY_C` Edit 7; `Fixtures armies_at_build`): THE ARMIES THE WORLD IS MADE WITH, the last step, through the fold: `off` (the control) none, `empty` each faction's first waging leader's empty army,
    # `mustered` the army written for each power (`army_presets.STARTING_ARMIES`), every man in a unit. A realm capped to a reduced cast seats whoever it seats, and the arm reads that.
    arm = w.fixtures.get("armies_at_build")
    if arm != "off":
        from . import army_presets              # inside: it folds acts through the loop, which reads this module
        army_presets.written_armies(w) if arm == "mustered" else army_presets.install(w, organise=False)
    opening_purses(w)      # v19 MONEY: after the armies, whose keep the purses are counted in
    # WANTS: AND NOBODY WANTS SOMETHING OF A PERSON THEY HAVE NEVER HEARD OF: a holder none of whose claims names whom the want is about is made to know them.
    if acquaintances:
        w._want_acquaintances = seed_acquaintances(w, sorted({(x.holder, y) for x in w.fixtures.get("own_wants") for y in (x.about, x.whose, *x.gives, *x.against, *(x.done or ())) if y in w.persons and y not in (x.holder, *known_persons(w.persons[x.holder].ledger, x.holder))}))
    w.fixtures = w.fixtures.sweep("met_at_build", seed_met(w))      # WANTS: after every hold and claim the world is made with
    write_common_knowledge(w, secrets)
    world_q.lend_common(w)
    return w
