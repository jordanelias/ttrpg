"""`season.data.rosters` -- the roster/table layer.

A ROSTER, in this repo, is a closed set of allowed values that a loader validates against
(`rosters.yaml` is the file; the `roster()` reader below is the check).

Owns everything that loads or reads `rosters.yaml`: the closed-set/mapping readers (`roster`,
`roster_map`, `table`, `table_meta`), the roster constants bound at import (Jordan 2026-09-02 --
"I do not want definitions etc to be hardcoded"), and the two lookups that resolve canon's own
axes rather than the game's (`office_faction`, `title_domain`).

Also owns `load_yaml` -- the one YAML reader every loader in this package shares, so a duplicate
mapping key raises instead of `safe_load`'s silent last-one-wins. It lives here rather than
beside `write_matrix.yaml`'s loader because `season.data.matrix` needs it and
`season/data/__init__.py` loads this module first for exactly that reason.
"""

from __future__ import annotations

import math as _math
from functools import cache as _cache
from dataclasses import MISSING as _MISSING, dataclass as _dataclass, fields as _fields
from fractions import Fraction
from typing import NamedTuple, Optional

from . import files
from ..gaps import Forbidden, Unspecified
from engine.substrate.descriptors import (
    ATTRIBUTES as _ATTRIBUTES, CAPABILITIES as _CAPABILITIES, PEOPLE_OF, PRACTITIONER_STATS as _PRACTITIONER_STATS, TRAITS as _TRAITS,
    capability as _capability, rank_in_scale,
)


# ---------------------------------------------------------------------------
# ONE YAML READER FOR EVERY DATA FILE THIS INSTRUMENT OWNS, AND IT REFUSES A DUPLICATE KEY.
#
# ⚠ `yaml.safe_load` SILENTLY KEEPS THE LAST OF TWO IDENTICAL KEYS. What earns the guard under
# `CLAUDE.md` §0.1 pt 5 is the class at the ROW level: two `(Office, exists)` rows where the loader
# took the last would make gate behaviour depend on file order. This guards every mapping in every
# file.
# ---------------------------------------------------------------------------

def load_yaml(text: str):
    """The instrument's only YAML entry point. Raises on a duplicate mapping key.

    Built per call rather than at module scope because this file imports `yaml` inside the
    functions that need it, and a class body cannot wait for that."""
    import yaml as _y

    class _NoDuplicateKeys(_y.SafeLoader):
        pass

    def _no_dup(loader, node, deep=False):
        seen, out = set(), {}
        for k, v in node.value:
            key = loader.construct_object(k, deep=deep)
            if key in seen:
                raise ValueError(
                    f"duplicate key {key!r} at line {k.start_mark.line + 1} -- `safe_load` would "
                    f"silently keep the last, which is how two `writes_note` cells became one")
            seen.add(key)
            out[key] = loader.construct_object(v, deep=deep)
        return out

    _NoDuplicateKeys.add_constructor(
        _y.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _no_dup)
    return _y.load(text, _NoDuplicateKeys)


# ===========================================================================
# THE ROSTERS, LOADED FROM DATA.
#
# ⚠ RULED BY JORDAN, 2026-09-02: *"I do not want definitions etc to be hardcoded"* … *"these must
# be easy to modify"* … *"that goes for all"*. Six rosters — 35 definitions — were literals in
# this file. They are `rosters.yaml` now, and changing one is a data edit.
#
# `roster()` RAISES on a name the file does not carry. That is §42.2's polarity rule applied to
# definitions: an absent roster is a REFUSAL, never an empty set, because an empty set silently
# makes every membership test false and every closed-set guard vacuous.
# ===========================================================================

ROSTERS_YAML = files.ROSTERS_YAML


def _load_rosters() -> tuple:
    if not ROSTERS_YAML.exists():
        raise SystemExit(f"rosters.yaml not found at {ROSTERS_YAML}")
    doc = load_yaml(ROSTERS_YAML.read_text()) or {}
    rosters = doc.get("rosters") or {}
    # ⚠ BOTH KEYS IS A DECLARED-BUT-UNREAD `values:`, AND THE CHECK IS AT LOAD. `04 §B.13` ID-12
    # puts the loader's cross-validation at load, "not at the first act that would have hit it": a
    # check inside `roster()` only sees rows something CALLED `roster()` on, and `pursuits` is read
    # through the direct `PURSUITS` import below. Here it fires on every row whatever reads it.
    for _n, _r in rosters.items():
        if not isinstance(_r, dict):
            continue
        # ⚠ ONE RULE OVER EVERY POINTER, NOT ONE PER POINTER: spelling the refusal once per pointer
        # is how they would drift apart, which is the defect this refusal is about.
        # roster-exempt: these are THIS LOADER'S OWN YAML GRAMMAR -- the key names a row may carry
        # to name its owner -- not a definition the game resolves from. Moving them into
        # `rosters.yaml` is circular by construction: `roster()` would have to read the file to
        # learn how to read the file. It fails the data-file test in the direction that exempts:
        # changing this list changes how the LOADER works, never what the game is.
        _ptrs = [k for k in ("from_descriptor", "from_names", "from_roster", "from_battle_orders") if k in _r]
        if len(_ptrs) > 1:
            raise Unspecified(
                f"roster {_n!r} carries {len(_ptrs)} owner pointers ({', '.join(_ptrs)})",
                "rosters.yaml",
                needs="keep the one that owns these members and delete the rest",
                law="ED-IN-0230 -- a pointed-at roster has ONE owner. Two pointers is two owners "
                    "with a read-order tiebreak, which is worse than a copy because it looks "
                    "single-owned")
        if _ptrs and "values" in _r:
            raise Unspecified(
                f"roster {_n!r} carries BOTH `{_ptrs[0]}:` and `values:`", "rosters.yaml",
                needs="delete one -- the pointer if this roster owns its members, the `values:` "
                      "if the owner is the registry it points at",
                law="ED-IN-0230 -- a pointed-at roster has ONE owner. The pointer wins at read "
                    "time, so a `values:` beside it is never read and never noticed, which is "
                    "exactly the second copy the pointer was introduced to prevent")
    return rosters, (doc.get("tables") or {})


_ROSTERS, _TABLES = _load_rosters()

OFFICES_YAML = files.OFFICES_YAML
OFFICES_DIR = files.OFFICES_DIR


def read_fragments(directory, keys: dict) -> list:
    """THE FRAGMENT FILES OF ONE DATA FAMILY, `[(file name, doc), ...]` in file-name order; `[]` where the directory is absent, and an empty
    file is `{}`. `keys` maps each top-level key a fragment may carry to its type (`list` or `dict`); any other key, or another shape, is
    refused. The merge, and the refusal of an id met twice, stay with the family's own loader."""
    out = []
    for path in sorted(directory.glob("*.yaml")) if directory.is_dir() else ():
        where = f"{directory.name}/{path.name}"
        doc = load_yaml(path.read_text(encoding="utf-8"))
        doc = {} if doc is None else doc
        stray = sorted(str(k) for k in doc if k not in keys) if isinstance(doc, dict) else None
        if stray is None or stray or any(not isinstance(v, keys[k]) for k, v in doc.items()):
            raise Forbidden(f"{where} carries " + (f"the top-level key(s) {stray}" if stray else "a value of the wrong shape"), where,
                            needs="a mapping of " + ", ".join(f"`{k}:` (a {t.__name__})" for k, t in keys.items()) + " and nothing else",
                            law="X0 -- a fragment carries only the keys its family's loader reads")
        out.append((path.name, doc))
    return out


def is_nonneg_number(x) -> bool:
    """Is `x` a finite number >= 0? The one bound a worth in valence steps is held to (`occasion_steps`, a roster row's `steps:`); a bool and a NaN are none."""
    return is_number(x) and _math.isfinite(x) and x >= 0


def is_season_count(n) -> bool:
    """Is `n` a positive whole number of seasons? `True` is no whole number here (a bool is an int to Python and not to a term)."""
    return isinstance(n, int) and not isinstance(n, bool) and n >= 1


def require_member(value, roster, what: str, where: str, law: str, needs: str = "") -> None:
    """THE ROSTER-MEMBERSHIP REFUSAL, IN ONE PLACE: test a runtime value against a bound roster,
    and on a miss raise `Unspecified` naming the hole, the accepted members and the law.
    `data/verbs._check_sparse_table` states the split used here -- centralise the mechanical
    check, leave the LAW STRINGS per-caller "because what a violation means differs by table":
    `what`, `where` and `law` stay the caller's words; the test and the rendering come here.

    ⚠ THE RENDERING IS WORTH CENTRALISING. An ORDERED roster is a tuple and its order is semantic,
    so it renders with `list()`; an unordered one is a frozenset and renders `sorted()` so the
    message is stable. A caller needing prose instead passes `needs=`.
    """
    try:
        if value in roster:
            return
    except TypeError:   # a value that cannot be hashed is no member of a set or a mapping: refused, not crashed
        pass
    raise Unspecified(
        what, where, law=law,
        needs=needs or f"one of {list(roster) if isinstance(roster, tuple) else sorted(roster)}")


def _larder_reach_refusals(rows) -> list:
    """A SEAT ROW MAY NAME HOW ITS HOLDER LEARNS WHAT A LARDER UNDER HIM HOLDS (B12c.30, A-116): `larder_reach: <a `larder_reaches` member>`,
    absent reading `report` (`queries/world_q.py::larder_reach_of`). Refuses, naming each row id, a row whose key is present and
    no member of `rosters.yaml: larder_reaches`; returns the rows it checked and found lawful. Called by `_load_offices`."""
    members = roster("larder_reaches")
    bad = [(row.get("id"), row["larder_reach"]) for row in rows if isinstance(row, dict) and "larder_reach" in row
           and row["larder_reach"] not in members]
    if bad:
        raise Unspecified(
            "offices.yaml names a `larder_reach` that is no `larder_reaches` member: "
            + "; ".join(f"row {rid!r} names {val!r}" for rid, val in bad),
            "offices.yaml -- seats",
            needs="one of " + ", ".join(sorted(members)) + ", or no key (reads `report`)",
            law="A-116 -- a seat's larder reach is report or residence; an unknown value would read as neither")
    return [row for row in rows if isinstance(row, dict) and "larder_reach" in row]


def _refuse_unlike_seats(rows: list, known: list) -> None:
    """A FRAGMENT'S SEAT ROW carries only keys some `offices.yaml` seat carries, and every key all of them carry: the schema is read off the
    base file, never listed twice, so a misspelt key is refused instead of being skipped."""
    allowed, required = set().union(*map(set, known)), set.intersection(*map(set, known))
    for row in rows:
        if not isinstance(row, dict) or set(row) - allowed or required - set(row):
            raise Forbidden(f"offices/*.yaml carries the seat row {row!r}", "offices/*.yaml -- seats",
                            needs=f"the keys {sorted(required)}, and of {sorted(allowed - required)} only those",
                            law="X0 -- a fragment's seat row is an offices.yaml seat row")


PARISHIONERS = "parish"      # `offices.yaml: posts`, `from:` beside the callings: whoever lives in the parish


def _load_offices() -> dict:
    """`engine/season/offices.yaml`, parsed once at import -- world-gen content: the governance
    ladder's titles and the authored seats (`seats:`, and `foreign_seats:` for a foreign faction). Not a `rosters.yaml` row, so it does not go through `_load_rosters`'s
    `from_descriptor`/`from_names`/`from_roster` pointer machinery -- it is a sibling content file
    with its own top-level shape (`meta:`, `titles:`, `seats:`, `foreign_seats:`), read the same way
    `harness/governance_spine.py::spec` reads `governance_spine.yaml`: through this module's own
    `load_yaml` (the duplicate-key refusal), never a bare `yaml.safe_load`.

    ⚠ `titles` is bound at import rather than read lazily: an absent or empty mapping fails OPEN,
    and a silently-empty `title_domain` would misfire on the title-in-a-body refusal
    (`state/carriers.py::refuse_a_title_in_a_body`)."""
    if not OFFICES_YAML.exists():
        raise SystemExit(f"offices.yaml not found at {OFFICES_YAML}")
    doc = load_yaml(OFFICES_YAML.read_text()) or {}
    base = dict(doc)
    for _, more in read_fragments(OFFICES_DIR, {"seats": list, "foreign_seats": list}):   # X0; the one-row-per-id check below covers them
        for key, rows in more.items():
            _refuse_unlike_seats(rows, [r for k in ("seats", "foreign_seats") for r in base.get(k) or [] if isinstance(r, dict)])
            doc[key] = [*(doc.get(key) or []), *rows]
    domains = (doc.get("titles") or {}).get("domains")
    if not isinstance(domains, dict) or not domains:
        raise Unspecified(
            "offices.yaml has no `titles: domains:` mapping, or it is empty", "offices.yaml",
            needs="give `titles:` a `domains:` mapping",
            law="carried from `rosters.yaml`'s former `TITLE_DOMAINS` refusal at the `8a` fold -- "
                "an absent or empty mapping fails OPEN into a behaviour Jordan ruled against")
    if not doc.get("seats"):
        raise Unspecified(
            "offices.yaml has no `seats:` list, or it is empty", "offices.yaml",
            needs="give `seats:` at least one row",
            law="`04_CODE_ARCHITECTURE.md` §B.13 ID-12 -- a declared-but-empty section is the "
                "defect this file's own loader refuses, applied to its own top level")
    # A ROW ID IS UNIQUE, CHECKED HERE AND NOWHERE ELSE. `boot/realm.py::build_realm` keys the seats it
    # matched by row id (`authored[row["id"]]`) and skips a row already in that dict, so a second row
    # under one id would be collapsed without a sound -- and the minted-id guard runs after that skip.
    # `foreign_seats:` (v9 IN-36) is the same row shape under its own key; its ids share the one namespace.
    ids = [row.get("id") for row in (*doc["seats"], *(doc.get("foreign_seats") or ())) if isinstance(row, dict)]
    repeated = sorted({i for i in ids if i is not None and ids.count(i) > 1}, key=str)
    if repeated:
        raise Unspecified(
            f"offices.yaml `seats:` and `foreign_seats:` carry more than one row under the id(s) {repeated}",
            "offices.yaml -- seats",
            needs="one row per `id`",
            law="`offices.yaml: meta: rule` -- one seat = one row; a repeated id is collapsed "
                "by the seat index without a sound")
    _larder_reach_refusals([row for row in (*doc["seats"], *(doc.get("foreign_seats") or ())) if isinstance(row, dict)])
    # WHAT EACH POST ASKS FOR (ED-FA-0158): a kind's skills are defined ones, and every seat's post is in one kind, or in `unasked`, and in one alone.
    kinds = doc.get("post_kinds") or {}
    bad = sorted(k for k, row in kinds.items() if set(row) != {"main", "also", "posts"} or not {row["main"], *row["also"]} <= set(_CAPABILITIES) or row["main"] in row["also"])
    named = [post for row in kinds.values() for post in row.get("posts", ())] + list(doc.get("unasked") or ())
    amiss = sorted({str(s.get("post")) for s in (*doc["seats"], *(doc.get("foreign_seats") or ())) if isinstance(s, dict)} ^ set(named)) + sorted({x for x in named if named.count(x) > 1})
    if bad or amiss:
        raise Unspecified(f"offices.yaml `post_kinds:` is wrong at the kinds {bad} and the posts {amiss}", "offices.yaml -- post_kinds",
                          needs="`{main: <skill>, also: [<other skills>], posts: [...]}` for each kind, and each seat's post in one kind or in `unasked`, once", law="ED-FA-0158 -- whoever fills a post weighs what it asks for")
    # WHO MAY HOLD A POST AND WHO GIVES IT (ED-FA-0183): each row a post some seat has, filled from a known source, and given by posts some seat has.
    there = {s.get("post") for s in doc["seats"]}
    givers = lambda rule: given["voices"] if isinstance(given := rule["given_by"], dict) else given
    bad = sorted(post for post, rule in doc["posts"].items() if set(rule) != {"from", "given_by"} or rule["from"] not in (PARISHIONERS, *doc["callings"]) or not {post, *givers(rule)} <= there)
    if bad:
        raise Unspecified(f"offices.yaml `posts:` is wrong at {bad}", "offices.yaml -- posts", needs="`{from: parish or one of callings:, given_by: [<post>] or {voices: [<post>]}}` for a post some seat has",
                          law="ED-FA-0183 -- who may hold a post, and who gives it, is read off this table and nowhere else")
    # A SEAT ROW MAY NAME THE ONE LEVEL AN ACT THROUGH IT BRINGS (B05.20, U1-D, D-U1-01a): `modifier: <a level> | null`, copied onto
    # `Office.modifier` by the realm builder and read by `seam/wrappers/sigma.py`'s `office` source alone. Absent or `null` is none.
    # A value that is no `sigma_leverage.LEVEL_SIGMA` name is refused here, naming the row: a typo would otherwise be a seat
    # that declares a level and never brings it.
    from engine.dice_engine.sigma_leverage import LEVEL_SIGMA as _LEVELS
    for row in (*doc["seats"], *(doc.get("foreign_seats") or ())):
        if isinstance(row, dict) and row.get("modifier") is not None:
            require_member(
                row["modifier"], _LEVELS,
                f"offices.yaml row {row.get('id')!r} names `modifier: {row['modifier']!r}`, which is not a `LEVEL_SIGMA` level",
                "offices.yaml -- seats",
                needs="one of " + ", ".join(_LEVELS) + " or `null`",
                law="D-U1-01 -- a seat's modifier is one named level of `sigma_leverage.LEVEL_SIGMA`, the only ladder of levels")
    # A SEAT ROW MAY NAME ITS TERM (B21.01): `term: <positive whole number of seasons> | null`, row data and not an `Office` field. It is
    # the DEFAULT a `confer` onto the seat writes onto the hold's `term?` (`loop/effects_governance.py::_declared_term`), never a second
    # store. `True` is no whole number here (a bool is an int to Python and not to this row), so it is refused with the rest.
    for row in (*doc["seats"], *(doc.get("foreign_seats") or ())):
        if isinstance(row, dict) and row.get("term") is not None:
            term = row["term"]
            if not is_season_count(term):
                raise Unspecified(
                    f"offices.yaml row {row.get('id')!r} names `term: {term!r}`, which is not a positive whole number of seasons",
                    "offices.yaml -- seats",
                    needs="a positive whole number of seasons, or `null`",
                    law="`Tenure.term` is `Term(tick + n, act)` and `n` is a whole number of seasons >= 1 (`_declared_term`); a seat row's "
                        "`term:` is the default that `n` takes, so a malformed one would fabricate a term nobody declared")
    # v11 CR-32 (B21c.01): `ladders:` -- per ladder its `faction` (a `factions` member), `livery` (a bool) and `posts` (a non-empty list of distinct names, lowest
    # first). The key must be PRESENT as a mapping; `{}` is lawful and is the control (no post is stamped, shown or ranked), an absent key is not.
    ladders = doc.get("ladders")
    if not isinstance(ladders, dict):
        raise Unspecified(
            "offices.yaml has no `ladders:` mapping", "offices.yaml -- ladders",
            needs="give `ladders:` its rows, or `{}` for none",
            law="CR-32 -- a declared-but-absent section is not read as an empty one")
    for lid, row in ladders.items():
        posts = row.get("posts") if isinstance(row, dict) else None
        ok = (isinstance(posts, list) and posts and all(isinstance(p, str) and p for p in posts) and len(set(posts)) == len(posts)
              and isinstance(row.get("livery"), bool))
        if not ok:
            raise Unspecified(
                f"offices.yaml ladder {lid!r} is not `{{faction:, livery: <bool>, posts: [<distinct names>]}}`", "offices.yaml -- ladders",
                needs="a faction, a boolean `livery:` and a non-empty list of distinct post names, lowest first",
                law="CR-32 -- a ladder is names and order only (A-12)")
        require_member(
            row.get("faction"), roster("factions"),
            f"offices.yaml ladder {lid!r} names `faction: {row.get('faction')!r}`, which is not a `rosters.yaml: factions` member",
            "offices.yaml -- ladders", needs="a member of `rosters.yaml: factions`",
            law="CR-32 -- a ladder serves a roster faction; a sub-office ladder names the member it serves")
    # WHAT A COMPUTED FOUNDING DECLARES (B04.23): `founding:` carries `keeps:` (acts of `remit_acts`), `conferral:` (a member
    # of `conferral_bases`) and `revocation:` (a member of `revocation_bases`). A missing block or key is refused, not
    # defaulted: a founding that defaulted would silently found a seat the data never described.
    founding = doc.get("founding")
    if not isinstance(founding, dict):
        raise Unspecified(
            "offices.yaml has no `founding:` mapping", "offices.yaml -- founding",
            needs="give `founding:` its `keeps:`, `conferral:` and `revocation:`",
            law="B04.23 -- what a computed founding declares is data read at load, never a default in the loop")
    for key, owner, many in (("keeps", "remit_acts", True), ("conferral", "conferral_bases", False),
                             ("revocation", "revocation_bases", False)):
        value, members = founding.get(key), roster(owner)
        what = (f"offices.yaml `founding: {key}` is {value!r}, which is not " +
                ("a list of members" if many else "a member") + f" of `rosters.yaml: {owner}`")
        needs = ("a list of " if many else "one of ") + ", ".join(sorted(members))
        law = f"B04.23 -- each `founding:` value is checked at load against its own roster (`{owner}`)"
        if many and not isinstance(value, list):
            raise Unspecified(what, "offices.yaml -- founding", needs=needs, law=law)
        for member in (value if many else (value,)):
            require_member(member, members, what, "offices.yaml -- founding", law, needs)
    return doc


def _absent_roster(name: str, why: str = "") -> Unspecified:
    """THE REFUSAL FOR A ROSTER THE FILE DOES NOT CARRY, the one spelling (`roster`, `roster_map` and `_roster_rows` raise it); `why` is what
    returning an empty answer would have done, appended to the law where the caller has one."""
    return Unspecified(
        f"roster {name!r} is not in rosters.yaml", "rosters.yaml",
        needs="add the roster to the data file; do not inline it here",
        law="Jordan 2026-09-02 -- definitions are not hardcoded. An absent roster REFUSES" + (f"; {why}" if why else ""))


def roster(name: str, ordered: bool = False):
    """A closed set, from `rosters.yaml`. `ordered=True` returns a tuple because the order is
    semantic (the strata resolve in sequence); otherwise a frozenset, so a caller cannot depend
    on an order the data does not promise."""
    r = _ROSTERS.get(name)
    if r is None:
        raise _absent_roster(name, "returning an empty set would make every membership test silently false")
    # `from_descriptor:` — THE ROW POINTS AT THE SINGLE OWNER INSTEAD OF COPYING IT (ED-IN-0230).
    # A roster whose definition belongs to `references/descriptor_registry.yaml` names the block
    # and carries no `values:`, so there is exactly one place to edit and no second list to drift.
    # A direct import of `PURSUITS` would SKIP the `forbidden:` bar below, which is load-bearing
    # on `pursuit_axes` (#353 `:1897`, the Exposure collision); routing through here keeps the
    # data-side bar on a pointed-at roster.
    if "from_descriptor" in r:
        # ⚠ THE BOTH-KEYS REFUSAL IS AT LOAD, IN `_load_rosters`, NOT HERE.
        from engine.substrate import descriptors as _desc
        block = _desc.block(r["from_descriptor"])
        if not block or not block.get("names"):
            raise Unspecified(
                f"roster {name!r} points at descriptor block {r['from_descriptor']!r}, which is "
                f"absent or has no `names`", "references/descriptor_registry.yaml",
                needs=f"add {r['from_descriptor']}.names, then "
                      "`python tools/export_descriptors.py --build`",
                law="ED-IN-0230 -- a pointed-at roster REFUSES when its owner is missing. Falling "
                    "back to a local literal is how the two axis lists drifted in the first place")
        vals = list(block["names"])
    elif "from_names" in r:
        # `from_names:` — the same pointer aimed at `references/names_index.yaml`, whose rows carry
        # a `token_class:`. A roster of NAMES (factions, clocks, the npc cast) belongs to the naming
        # index, not the descriptor registry: `names_index.yaml` calls itself *"the one place a
        # definition's name lives"*, and its canonical/alias pair is what resolves `Church` to
        # `Church of Solmund`. Pointing here rather than copying is what lets a naming ruling reach
        # `systems/`.
        from engine.substrate import names as _names
        vals = list(_names.of_class(r["from_names"]))
        if not vals:
            raise Unspecified(
                f"roster {name!r} points at token_class {r['from_names']!r}, which no row in the "
                f"naming index carries", "references/names_index.yaml",
                needs=f"set `token_class: {r['from_names']}` on the rows that belong to it, then "
                      "`python tools/export_names.py`",
                law="ED-IN-0230 -- a pointed-at roster REFUSES when its owner is empty. Returning "
                    "an empty set would be the silent-false `rosters.yaml`'s own header forbids")
    elif "from_battle_orders" in r:
        # `from_battle_orders:` (CP-T04-02) -- the same pointer aimed at the mass-battle module's standing-order
        # vocabulary, cooked by `tools/export_battle_orders.py` and read through `engine/substrate/battle_orders.py`.
        # The roles and `retreat_at` values are the MODULE's (`massbattle.ORDER_ROLES`, `ORDER_RETREAT_AT`); a roster of
        # them here is a pointer, never a second list.
        from engine.substrate import battle_orders as _orders
        vals = list(getattr(_orders, str(r["from_battle_orders"]).upper(), ()))
        if not vals:
            raise Unspecified(
                f"roster {name!r} points at battle-order set {r['from_battle_orders']!r}, which "
                f"`engine/substrate/battle_orders.py` does not carry or carries empty", "engine/engine_params/battle_orders.json",
                needs="`roles` or `retreat_at`, then `python tools/export_battle_orders.py`",
                law="ED-IN-0230 -- a pointed-at roster REFUSES when its owner is empty. Returning an empty set "
                    "would be the silent-false `rosters.yaml`'s own header forbids")
    elif "from_roster" in r:
        # `from_roster:` — the same pointer aimed at a SIBLING ROW IN THIS FILE, for the case where
        # one roster's members ARE another's (`remit_default` points at `remit_acts`; §0.05 cl.3,
        # "never keep a second copy"). A row that later needs to NARROW the set replaces this
        # pointer with its own `values:`, which is an explicit edit rather than a silent divergence.
        src = _ROSTERS.get(r["from_roster"])
        if not isinstance(src, dict) or not src.get("values"):
            raise Unspecified(
                f"roster {name!r} points at roster {r['from_roster']!r}, which is absent or "
                f"carries no `values:`", "rosters.yaml",
                needs=f"give {r['from_roster']} its members, or point somewhere that has them",
                law="ED-IN-0230 -- a pointed-at roster REFUSES when its owner is missing. Falling "
                    "back to a local literal is how the two lists drifted in the first place")
        if r["from_roster"] == name:
            raise Unspecified(
                f"roster {name!r} points at itself", "rosters.yaml",
                needs="point at the roster that owns these members",
                law="ED-IN-0230 -- a pointer names ANOTHER row's ownership, never its own")
        vals = list(src["values"])
    elif "values" not in r:
        raise Unspecified(
            f"{name!r} is not a roster -- it has no `values:`", "rosters.yaml",
            needs="read a MAPPING with table(), a SET with roster()",
            law="rosters.yaml -- a roster is a SET and a table is a MAPPING. Reading one with the "
                "other's function raises, so the two shapes cannot be confused at a call site")
    else:
        vals = r["values"]
        # ⚠ PRESENT BUT EMPTY IS THE SAME DEFECT AS ABSENT: *"an absent roster is a REFUSAL, never
        # an empty set, because an empty set silently makes every membership test false and every
        # closed-set guard vacuous"*. The header is the law; this is the line that applies it.
        if not vals:
            raise Unspecified(
                f"roster {name!r} carries an EMPTY `values:`", "rosters.yaml",
                needs="give the roster its members, or delete the `values:` key if the row's "
                      "content is a mapping read with roster_map()",
                law="rosters.yaml's header -- an empty set makes every membership test silently "
                    "false, so it REFUSES exactly as an absent roster does")
    # A roster may FORBID a member by name. `pursuit_axes` forbids `exposure` bare, because
    # #353 `:1897` names it as three senses of one word; a data edit that added it would
    # otherwise reintroduce the collision silently, which is the whole failure mode this file
    # exists to prevent. The check is on the DATA, so it survives every route into the roster.
    for bad in (r.get("forbidden") or []):
        if bad in vals:
            raise Forbidden(
                f"roster {name!r} carries the forbidden member {bad!r}", "rosters.yaml",
                needs=f"spell the sense meant; {bad!r} is named as a collision, not a value",
                law=f"rosters.yaml -- {name}'s `forbidden:` list. A roster may bar a member by "
                    "name, and the bar is DATA so no code path can route around it")
    return tuple(vals) if (ordered or r.get("ordered")) else frozenset(vals)


def roster_map(name: str, key: str) -> dict:
    """A MAPPING that lives inside a roster row -- `titles.domains`, `contest_subsystems.prizes`.

    ⚠ A BARE `_ROSTERS.get(x) or {}` SILENTLY DEFAULTS. `rosters.yaml`'s own header states the
    polarity: *"a name the code asks for that is not here RAISES rather than defaulting, which is
    §42.2's polarity rule applied to definitions -- an absent roster is a refusal, never an empty
    set."* A guard that fails open would, for `titles`, make `title_domain` return `None` for every
    post.

    One owner, so a third mapping inherits the refusal by existing (§8)."""
    r = _ROSTERS.get(name)
    if r is None:
        raise _absent_roster(name, "returning an empty mapping would make every lookup silently answer `None`")
    m = r.get(key)
    if not isinstance(m, dict):
        raise Unspecified(
            f"roster {name!r} has no mapping `{key}:`", "rosters.yaml",
            needs=f"give {name!r} a `{key}:` mapping, or read it with roster()/table()",
            law="rosters.yaml -- the mapping is the DEFINITION. An absent one cannot be "
                "substituted by an empty dict without inverting the answer it gives")
    return dict(m)


def roster_list(name: str, key: str) -> list:
    """An ORDERED LIST that lives inside a roster row -- `site_endowment.uniform`, whose order is the order its Sites are minted in. `roster_map`'s
    refusal for a name the file does not carry and for a key that is not the shape asked for, so an absent list cannot answer `[]`."""
    r = _ROSTERS.get(name)
    if r is None:
        raise _absent_roster(name, "returning an empty list would make every lookup silently answer nothing")
    m = r.get(key)
    if not isinstance(m, list):
        raise Unspecified(
            f"roster {name!r} has no list `{key}:`", "rosters.yaml",
            needs=f"give {name!r} a `{key}:` list, or read it with roster()/roster_map()/table()",
            law="rosters.yaml -- the list is the DEFINITION. An absent one cannot be substituted by an empty list "
                "without inverting the answer it gives")
    return list(m)


# roster-exempt: this is the loader's own grammar -- the two values a `bound:` cell may take -- as `_ptrs`'s key names are; the MEMBERS
# the cells sort are `rosters.yaml: obstacle_terms`, and no game fact lives here.
_OBSTACLE_BOUND = ("host", "module")


def obstacle_bound(side: str) -> tuple:
    """THE MEMBERS OF `rosters.yaml: obstacle_terms` BOUND TO `side` (`host`: read by `sigma.OBSTACLE_TERMS`; `module`: supplied by the
    proceeding module's `TERMS`), in the roster's order (B24p.05). The `bound:` column is closed both ways: a member with no cell, a cell for
    no member, and a value but `host` or `module` are each refused, so a member is bound to exactly one reader and none is read by neither."""
    members = roster("obstacle_terms", ordered=True)
    bound = roster_map("obstacle_terms", "bound")
    if side not in _OBSTACLE_BOUND:
        raise Unspecified(f"`obstacle_terms` has no binding {side!r}", "rosters.yaml: obstacle_terms",
                          needs=f"one of {list(_OBSTACLE_BOUND)}",
                          law="B24p.05 -- a member is read by the host or supplied by the module, and nothing else reads the obstacle")
    odd = {k: v for k, v in bound.items() if v not in _OBSTACLE_BOUND}
    if odd:
        raise Unspecified(f"`obstacle_terms` `bound:` carries {odd}, not one of {list(_OBSTACLE_BOUND)}", "rosters.yaml: obstacle_terms",
                          needs="`host` or `module` on each member",
                          law="B24p.05 -- another value would be a member no reader owns")
    if set(bound) != set(members):
        raise Unspecified(f"`obstacle_terms` members {list(members)} and their `bound:` cells {sorted(bound)} differ", "rosters.yaml: obstacle_terms",
                          needs="a `bound:` cell for every member and a member for every cell",
                          law="B24p.05 -- every member is bound exactly once; a member with no cell would be read by neither reader")
    return tuple(n for n in members if bound[n] == side)


# `_load_offices` is CALLED here, after `roster()` above: its `founding:` check reads three rosters (B04.23).
_OFFICES_DOC = _load_offices()
# Every authored seat, in file order. `boot/realm.py` is the caller (the `8a` overlay);
# read directly rather than through a second index for anything that must see BOTH of NPC-020's
# two rows (`off_king`, `off_duke_valorsmark`) -- `OFFICES_BY_HOLDER` below deliberately is not
# that reader.
OFFICES_SEATS = tuple(_OFFICES_DOC.get("seats") or ())
PARISH = dict(_OFFICES_DOC["parish"])      # v19 PARISH: the priest post, the site kind it follows and the old faith's
SHRINE_KIND = PARISH["shrine"]       # v19 HOLY PLACES: the site kind of an old-faith shrine
TITHE_PROP = PARISH["questions"]["tithe"]["id"]      # v19 PARISH: what a tithe agreement gives one's word to
TORN_PROP = PARISH["questions"]["torn"]["id"]        # v19 PARISH: the torn ground as a question
DUCHY_RESERVE_SHARE = float(_OFFICES_DOC.get("duchy_reserve_share", 0.0))   # v19 OFFICIALS: `boot/realm.py::seed_stores`
# The seats of a FOREIGN faction (`rosters.yaml: foreign_cast`), authored in the same row shape under their own key
# so the realm's own seat count stands (v9 IN-36). `build_realm(foreign=True)` reads them beside `OFFICES_SEATS`
# and `foreign=False` reads neither them nor any goal about them; `data/goals.py` knows both, as a goal row's
# `org: {seat:}` may name either; the orphan check below reads them too.
FOREIGN_SEATS = tuple(_OFFICES_DOC.get("foreign_seats") or ())
#: seat id -> its row over BOTH keys. The ids share one namespace (`_load_offices` refuses a repeat), so nothing is lost.
SEAT_ROW_BY_ID = {s["id"]: s for s in (*OFFICES_SEATS, *FOREIGN_SEATS) if isinstance(s, dict) and "id" in s}
#: ED-IN-0655: the posts nobody is told of (`offices.yaml`, `secret: true`).
SECRET_SEATS = frozenset(s for s, row in SEAT_ROW_BY_ID.items() if row.get("secret") is True)
_POST_SKILLS = {post: (row["main"], tuple(row["also"])) for row in _OFFICES_DOC["post_kinds"].values() for post in row["posts"]}
#: seat id -> the title whose holder it is regent for (`offices.yaml: regent_for`, v19 SUCCESSION): while that holder is a child, a claim through this seat is a regency.
REGENT_FOR = {sid: row["regent_for"] for sid, row in SEAT_ROW_BY_ID.items() if "regent_for" in row}
for _rs, _rw in REGENT_FOR.items():
    require_member(_rw, SEAT_ROW_BY_ID, f"seat {_rs!r} is `regent_for` {_rw!r}, which no row of offices.yaml authors", "offices.yaml -- regent_for",
                   law="v19 SUCCESSION -- a regent is regent for a title that exists", needs="a seat id from `offices.yaml: seats`")
#: seat id -> `larder_reach` (`report | residence`), for the rows that author the key (B12c.30, A-116; none ships one). Read through
#: `queries/world_q.py::larder_reach_of`, which answers `report` for every seat absent here.
SEAT_LARDER_REACH = {sid: row["larder_reach"] for sid, row in SEAT_ROW_BY_ID.items() if "larder_reach" in row}
# case id -> every seat row that names it as `holder`, so a caller matches on POST rather than
# guessing which of a multi-seat holder's rows applies (NPC-020 holds two). A list, not a single
# row, because `roster_map`'s single-mapping shape would silently keep the LAST of NPC-020's two
# and make the choice invisible at the call site -- the same defect `load_yaml`'s duplicate-key
# refusal exists to catch one layer up, avoided here by not building a lossy map at all.
OFFICES_BY_HOLDER: dict = {}
for _seat in OFFICES_SEATS:
    OFFICES_BY_HOLDER.setdefault(_seat["holder"], []).append(_seat)
del _seat


def table(name: str) -> dict:
    """A MAPPING from `rosters.yaml`'s `tables:`, returned as `{outer: {inner: float}}`.

    Sparse: a pair the data does not list reads as `default_cell`, which is NOT the same claim as
    an all-zero table -- `alignment` may be sparse and may not be uniformly zero, and the two are
    checked separately below."""
    t = _TABLES.get(name)
    if t is None:
        if name in _ROSTERS:
            raise Unspecified(
                f"{name!r} is a roster, not a table", "rosters.yaml",
                needs="read a SET with roster(), a MAPPING with table()",
                law="rosters.yaml -- a roster is a SET and a table is a MAPPING")
        raise Unspecified(
            f"table {name!r} is not in rosters.yaml", "rosters.yaml",
            needs="add the table to the data file; do not inline it here",
            law="Jordan 2026-09-02 -- definitions are not hardcoded. An absent table REFUSES")
    return {outer: dict(inner) for outer, inner in (t.get("cells") or {}).items()}


_FACTION_PROP_PREFIX = "fac_"  # [JUSTIFIED: an id SPELLING, not a game value -- the faction half of the id relations `faction_prop_id` and `is_faction_id` own]


COHORT_PREFIX = "cohort_"


def crowd_of(town: str, x: str) -> bool:
    """Is `x` a crowd that lives in `town` (`cohort_id`'s spelling, read back)?"""
    return x == cohort_id(town) or x.startswith(cohort_id(town) + "_")


def cohort_id(rung: str, label: Optional[str] = None) -> str:
    """A cohort's person id, `cohort_<rung>` or `cohort_<rung>_<label>`: the one owner of the spelling, minted by `boot/realm.py::seat_cohorts`, read by `cohort_sides`."""
    return COHORT_PREFIX + rung + (f"_{label}" if label else "")


@_cache
def cohort_sides() -> dict:
    """v19 SIDES: `{cohort person id: faction Proposition id}` for each `cohorts.yaml` row that names a `side:` -- the crowds whose people back someone other than whoever holds
    their ground. An opinion, never a membership: nothing is minted from it. `boot/realm.py::_cohort_side` refuses a side that is no faction."""
    rows = (load_yaml(files.COHORTS_YAML.read_text(encoding="utf-8")) or {}).get("cohorts") or []
    return {cohort_id(r["rung"], r.get("label")): faction_prop_id(r["side"]) for r in rows if r.get("side")}


@_cache
def cohort_weights() -> dict:
    """`{rung id: the weight of the people `cohorts.yaml` has there}`: the size a place is commonly known to be, whoever lives there now."""
    out: dict = {}
    for r in (load_yaml(files.COHORTS_YAML.read_text(encoding="utf-8")) or {}).get("cohorts") or []:
        out[r["rung"]] = out.get(r["rung"], 0) + r["weight"]
    return out


def faction_prop_id(name: str) -> str:
    """`'Valorsmark'` -> `'fac_valorsmark'`. THE ONE OWNER OF THE FACTION-ID RELATION.

    ⚠ ONE RELATION, ONE OWNER: `boot/realm.py` forms the id from the name, and `queries/world_q.py:
    leaders()` must not recover the NAME from the other end by reading `Proposition.subject`, which
    is the LEADER'S PERSON ID for every faction that has a creed (the name is in `value`). It is the
    §0.1 pt 1 shape: a getter's source changes while its readers go on reading the old one, and the
    wrong answer (`[]`) is a PLAUSIBLE answer, so nothing raises.
    """
    return _FACTION_PROP_PREFIX + "".join(c if c.isalnum() else "_" for c in str(name).lower()).strip("_")


# The prefix of a territory RUNG id, and nothing else. Named so the relation below has one spelling.
_TERRITORY_RUNG_PREFIX = "terr_"  # [JUSTIFIED: an id SPELLING, not a game value -- the territory-rung half of the faction-id relation's shape above]


def territory_rung_id(tid: str) -> str:
    """`'T9'` -> `'terr_T9'`. THE ONE OWNER OF THE TERRITORY-RUNG-ID RELATION, `faction_prop_id`'s
    shape one row down: `boot/realm.py` mints a `territory` Rung per town's
    land (`systems/settlements/valoria_geography_v30.yaml`) and
    `data/geography.py::area_of` gets from that Rung back to the
    old-area row `terrain.py::terrain_row_for_territory` is keyed on. Two spellings of one
    relation is how `leaders()` goes silently empty (the docstring above)."""
    return _TERRITORY_RUNG_PREFIX + str(tid)


def province_rung_id(pid: str) -> str:
    """`'P1'` -> `'prov_P1'`, the one spelling of a province rung's id (`valoria_geography_v30.yaml: provinces`)."""
    return "prov_" + str(pid)


def slug(text: str) -> str:
    """An id fragment: lowercase, alphanumerics and underscores only. `boot/realm.py` builds every minted id from it (`_slug` there is this)."""
    return "".join(c if c.isalnum() else "_" for c in str(text).lower()).strip("_")


REALM_RUNG = "r_valoria"         # [JUSTIFIED: an id SPELLING, not a game value -- the realm's own rung]
_SETTLEMENT_RUNG_PREFIX = "set_"  # [JUSTIFIED: an id SPELLING, not a game value -- the settlement-rung half of `territory_rung_id`'s shape above]


def settlement_rung_id(sid: str) -> str:
    """`'S-001'` -> `'set_s_001'`. THE ONE OWNER OF THE SETTLEMENT-RUNG-ID RELATION, `territory_rung_id`'s shape one row down: `boot/realm.py`
    mints a `settlement` Rung per geography row (`valoria_geography_v30.yaml: settlements`) and `queries/world_q.py::route` has to get
    from a Rung back to the geography row the settlement graph is keyed on. The inverse is read off the geography (`world_q.route`'s
    `{settlement_rung_id(s): s}`), never off the spelling, since the slug is lossy."""
    return _SETTLEMENT_RUNG_PREFIX + slug(sid)


def _load_territory_weight(raw) -> dict:
    """B21.68 (`U5d_FA_owed_edits` §4): `rosters.yaml: tables.territory_weight`, `{territory id: weight}`, REFUSED at import for a key that is no
    area of the geography file's `areas:` and for a value that is not a positive number (a `bool` is not
    one). The geography file is read only when the table names a key, so the shipped empty table costs no parse. A territory the table does not
    name reads 1.0 at `territory_weight_of`, the one reader of the default."""
    where = "rosters.yaml -- tables.territory_weight"
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise Unspecified(f"`tables.territory_weight` is a {type(raw).__name__}, not a mapping", where,
                          needs="a `{territory id: weight}` mapping (`{}` for none)",
                          law="U5d_FA_owed_edits §4 -- the table is keyed by territory id")
    if raw:
        known = set((load_yaml(files.GEOGRAPHY_YAML.read_text(encoding="utf-8")) or {}).get("areas") or {})
        for k, v in raw.items():
            if k not in known:
                raise Unspecified(f"`territory_weight` key {k!r} is no territory of the geography file", where,
                                  needs=f"a key from `valoria_geography_v30.yaml: areas` ({sorted(known)})",
                                  law="U5d_FA_owed_edits §4 -- a key that is no territory of the geography is refused")
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not v > 0:
                raise Unspecified(f"`territory_weight[{k!r}]` is {v!r}, not a positive number", where,
                                  needs="a number above 0 (1.0 is the default an absent key reads)",
                                  law="U5d_FA_owed_edits §4 -- a value that is not a positive number is refused")
    return {k: float(v) for k, v in raw.items()}


_TERRITORY_WEIGHT = _load_territory_weight(_TABLES.get("territory_weight"))


def territory_weight_of(territory: "str | None") -> float:
    """The political weight of one territory (its geography id, `'T1'`), 1.0 where the table does not name it or where there is no territory
    (`None`). THE ONE READER of `tables.territory_weight` and of its default; `queries/faction_q.py::weight` reads it per member."""
    return _TERRITORY_WEIGHT.get(territory, 1.0)


def table_meta(name: str) -> dict:
    """The table's own declarations -- `default_cell`, `row`, `keys`. Read rather than assumed, so
    a data edit that changes the sparse default cannot leave a stale constant in a body."""
    return {k: v for k, v in (_TABLES.get(name) or {}).items() if k != "cells"}


TENURE_KINDS = roster("tenure_kinds")
# `release`'s domain, DERIVED ONCE. `04_CODE_ARCHITECTURE.md` PART D row 15 states it as
# `tenure_kinds \ {contain}`, and `verb_table.yaml` DECLARES the same set as a column so the
# loader has something to disagree with -- declaration there, derivation here, and loader
# invariant 6 compares them. `contain` is the one kind whose end is a MOVE rather than a release:
# `_eff_move` closes the old leg and opens the new one, so a releasable `contain` would let a
# person leave a place for nowhere.
# ⚠ IT LIVES BESIDE `TENURE_KINDS` BECAUSE THE DERIVATION MUST LIVE ONCE (§8): `data/verbs.py`'s
# loader and `loop/predicates.py` both read it, and the declared-there/derived-here argument is
# satisfied by ONE derivation, not two.
# ⚠ `reside` IS EXCLUDED FOR `contain`'s OWN REASON: it (where a person lives) ends by a relocation
# too -- `_eff_migrate` closes the old edge as it opens the new -- and a releasable residence would
# let a person leave a home for nowhere. `verb_table.yaml`'s declared `release` domain lists exactly
# what remains, and loader invariant 6 compares the two.
# ⚠ FOUR MEMBERS SINCE v9 SC-03a (#453 §8.2/§8.3, K-53), AND FOR A DIFFERENT REASON THAN THE FIRST
# TWO: `detain` and `ban` end by an AUTHORITY, not a relocation. Each is a sentence (a custody, an
# exclusion) its holder would otherwise end himself under `release` (`_req_release` admits any live
# edge of a releasable kind the actor owns), so the convict's own act would undo the bench's. Named
# once as `RESTRAINT_KINDS`, because the write gate reads the same pair as the only kinds its
# `determination` basis may CLOSE (`state/gate.py::tenure_write_basis`) -- one set, two readers.
# Each member is also named alone, for the readers that ask about ONE of them
# (`queries/world_q.py::restrained`: `move` declines a `detain` holder, `confer` a `ban` holder).
DETAIN_KIND, BAN_KIND = "detain", "ban"
RESTRAINT_KINDS = frozenset({DETAIN_KIND, BAN_KIND})
if not RESTRAINT_KINDS <= frozenset(TENURE_KINDS):
    raise Unspecified(
        f"restraint kinds {sorted(RESTRAINT_KINDS - frozenset(TENURE_KINDS))} are not "
        f"`tenure_kinds` members ({sorted(TENURE_KINDS)})", "rosters.yaml -- tenure_kinds",
        needs="a `detain` and a `ban` member, or every restraint reader retired with them",
        law="#453 §8.3 -- a kind its holder may not release must exist to be excluded; a name "
            "the roster does not carry would exclude nothing and read as a world with no prisoner")
# ⚠ ID-14 (04:391): `determine` and `arrest` open `detain`, `determine` and `revoke` open `ban`; `pardon` (IN-12 step 5,
# `loop/effects_governance.py::_eff_pardon`) closes both through the gate's bench closure, and the loader's
# closer clause (`data/verbs.py`) refuses a table in which a RESTRAINT_KINDS member is in no row's `domain:`.
# Loader invariant 6 compares `release`'s domain against THIS line, so it cannot see a restraint no row closes.
RELEASABLE_KINDS = frozenset(TENURE_KINDS) - {"contain", "reside"} - RESTRAINT_KINDS
# `holonic §15`'s DOMAIN and CODOMAIN for the `hold` row, read by `World._refuse_bad_hold`.
# Rostered rather than inlined at the guard (Jordan, 2026-09-02 -- *definitions are not
# hardcoded*), so widening `hold` to a new carrier is a data edit and an absent roster
# REFUSES instead of defaulting to a silent pass.
HOLD_OBJECT_KINDS = roster("hold_object_kinds")
HOLD_SUBJECT_KINDS = roster("hold_subject_kinds")
# `ARCH §B.5`'s fold: `Petition` and `Dispensation` are KINDS of `Record`, and
# each kind declares the EXACT key set of its `subject_matter` (r2 `05`'s ⊕L35, refused in
# `Record.__post_init__`). `RECORD_KINDS` is the member set; `RECORD_KIND_KEYS` is the mapping,
# read through `roster_map` so an absent row refuses rather than answering `{}`; `RECORD_CONTENT`
# is how a mint reads the keys off an act and what the deposit rule names the claim.
RECORD_KINDS = roster("record_kinds")
RECORD_KIND_KEYS = {k: tuple(v or ()) for k, v in roster_map("record_kinds", "values").items()}
RECORD_CONTENT = roster_map("record_kinds", "content")
# v12 B32.03 (COL_A edit 3): THE CONTENT KEYS A KIND MAY CARRY BEYOND ITS EXACT SET (`rosters.yaml: record_kinds.optional`), read by `Record.__post_init__` beside
# `RECORD_KIND_KEYS`. `FORM_KEY` is the one that names an `instruments.yaml` form, and it is a `dispensation`'s alone: refused on any other kind ("the loader
# refuses `form` on any other kind"), as is an optional key a kind already declares (one key, one meaning) and a kind that is no member.
FORM_KEY, FORM_KIND = "form", "dispensation"
RECORD_KIND_OPTIONAL = {k: tuple(v or ()) for k, v in roster_map("record_kinds", "optional").items()}
for _k, _opt in RECORD_KIND_OPTIONAL.items():
    if _k not in RECORD_KIND_KEYS or set(_opt) & set(RECORD_KIND_KEYS[_k]):
        raise Unspecified(f"`record_kinds.optional` names {_k!r}: {list(_opt)}, a kind that is no member or a key the kind already declares",
                          "rosters.yaml -- record_kinds.optional", needs="a `record_kinds` member, and keys beyond its exact set",
                          law="v12 B32.03 -- an optional content key widens one kind's key set by one key, never a second spelling of one it has")
for _k in RECORD_KINDS:
    if _k != FORM_KIND and FORM_KEY in (*RECORD_KIND_KEYS[_k], *RECORD_KIND_OPTIONAL.get(_k, ())):
        raise Unspecified(f"record kind {_k!r} carries {FORM_KEY!r}, which only a {FORM_KIND!r} may name", "rosters.yaml -- record_kinds",
                          needs=f"`{FORM_KEY}` on `{FORM_KIND}` alone", law="COL_A edit 3 -- a form is the shape of an instrument, and an instrument is a dispensation")
if FORM_KEY not in RECORD_KIND_OPTIONAL.get(FORM_KIND, ()):
    raise Unspecified(f"`record_kinds.optional.{FORM_KIND}` lacks {FORM_KEY!r}, which `_mint_dispensation` writes (B32.05)", "rosters.yaml -- record_kinds.optional",
                      needs=f"`{FORM_KIND}: [{FORM_KEY}]`", law="v12 B32.03 -- the form a writ or covenant names is written into its content")
NAMES_VOTE_KEY = "names_vote"      # v19 PARLIAMENT: the mark that tells a paper naming a town's voter from an order about the town
if NAMES_VOTE_KEY not in RECORD_KIND_OPTIONAL.get(FORM_KIND, ()):
    raise Unspecified(f"`record_kinds.optional.{FORM_KIND}` lacks {NAMES_VOTE_KEY!r}", "rosters.yaml -- record_kinds.optional", needs=f"`{FORM_KIND}: [{NAMES_VOTE_KEY}]`",
                      law="ED-IN-0612 -- a head names who votes for a town")
# v17 NOTICE/2 (change 7): WHICH CONTENT KEY MARKS A RECORD OF A KIND AS A WARRANT (`rosters.yaml: warrant_sourced.mark`), written by `_eff_warrant` alone.
WARRANT_MARK = dict(roster_map("warrant_sourced", "mark"))
for _k, _m in WARRANT_MARK.items():
    if _m not in RECORD_KIND_OPTIONAL.get(_k, ()):
        raise Unspecified(f"`warrant_sourced.mark` names {_k!r}: {_m!r}, which is no `record_kinds.optional` key of that kind", "rosters.yaml -- warrant_sourced.mark",
                          needs=f"a `record_kinds.optional.{_k}` member", law="change 7 -- a mark no document can carry would make no paper a warrant")
AMENDS_KEY = "amends"      # `record_kinds.optional`: the order an upheld complaint gives
#: The stem a refusal for want of reach leaves its actor: the ground the person it named answers to.
WHERE_REFUSED = "stands_at"
#: ARREST: ALL A PRISONER IS STILL OFFERED, AND ALL THEY STILL DO OF WHAT THEY CHOSE BEFORE THE ARREST -- what is said to whoever comes, and what is settled in their own mind. No court, writ, office,
#: work or road. [ASSUMPTION; Jordan to correct: which acts custody leaves a person]
CUSTODY_VERBS = frozenset({"tell", "lie", "forgive", "construe", "tend"})      # `tend`: a prisoner may still dress their own hurts
#: The journeys that refuse a prisoner themselves, in their own words (`travel.blocked`): left to do so.
CUSTODY_REFUSED_BY_ROW = frozenset({"move", "migrate"})


def is_warrant(kind, content) -> bool:
    """IS THIS PAPER A WARRANT? `content` is its `subject_matter` or the dict a content claim says (`person_q.content_said`). The one reading every
    warrant reader asks: an order or a covenant is a `dispensation` too, and only the mark `warrant`'s effect writes makes it a warrant."""
    mark = WARRANT_MARK.get(kind)
    return mark is not None and isinstance(content, dict) and bool(content.get(mark))


# v9 IN-12 step 10 (#453 §8.2, §9.3; K-19): THE `record_kinds` MEMBER A CONCEALED IDENTITY IS, and its
# TWO content keys, read off the roster and never spelt: the first names the person the cover hides (`terms`), the second
# (B11.64, CP-T06-07) the person whose NAME the cover borrows (`as`, `None` for a plain cover; its payload source is
# `content.read_from`'s). Named once here, `WORKS_KIND`'s shape, for its readers: `conceal`'s effect (the mint),
# `state/attribution.py::live_cover` (the `anchor_of` cover read, `COVER_KEY`) and `cover_at_logging` (`COVER_AS`), and `decision/options.py` (the
# person-side decline, through `held_document_declines`). Refused at import if the roster stops carrying
# the kind or gives it other than two keys, or `as` has no payload source: the cover read would otherwise match nothing forever.
COVER_KIND = "cover"
if len(RECORD_KIND_KEYS.get(COVER_KIND, ())) != 2:
    raise Unspecified(
        f"record kind {COVER_KIND!r} is not a two-key `record_kinds` member "
        f"({RECORD_KIND_KEYS.get(COVER_KIND)!r})", "rosters.yaml -- record_kinds",
        needs=f"a `{COVER_KIND}: [terms, as]` row, or every cover reader retired with it",
        law="#453 §8.2 -- a cover is a Record whose first key names the actor it conceals; CP-T06-07 -- its second, the name it borrows")
(COVER_KEY, COVER_AS) = RECORD_KIND_KEYS[COVER_KIND]
if COVER_AS not in (RECORD_CONTENT.get("read_from") or {}):
    raise Unspecified(
        f"record kind {COVER_KIND!r} carries {COVER_AS!r}, which `record_kinds.content.read_from` does not source",
        "rosters.yaml -- record_kinds.content.read_from", needs=f"a `{COVER_AS}: <payload key>` row",
        law="CP-T06-07 -- the borrowed name is a non-operand source, read as declared; no row means no act can set it")
# v10 PC-10b (RS-25; H-240 route (1)): THE `record_kinds` MEMBER A STANDING CHALLENGE IS, its two keys that
# no act operand fills -- `stakes`, the duel's term, and `challenger`, the actor the effect writes -- and the
# closed set of terms `stakes` may name (`challenge_terms`, held equal to `modules/combat/wrapper.py::
# DUEL_TERMS` by a test, never by an import). Named once here, `COVER_KIND`'s shape, for the mint
# (`_eff_challenge`) and the seam's read of a duel's stakes (`queries/world_q.py::stakes_of`). Refused at
# import if the roster stops carrying either key: the mint would write a key the constructor refuses, and
# the stakes read would match nothing forever.
CHALLENGE_KIND = "challenge"
STAKES_KEY, CHALLENGER_KEY, GROUNDS_KEY = "stakes", "challenger", "grounds"     # B28.38: `grounds`, the deed claims the challenge answers
if not {STAKES_KEY, CHALLENGER_KEY, GROUNDS_KEY} <= set(RECORD_KIND_KEYS.get(CHALLENGE_KIND, ())):
    raise Unspecified(
        f"record kind {CHALLENGE_KIND!r} does not carry {STAKES_KEY!r}, {CHALLENGER_KEY!r} and {GROUNDS_KEY!r} "
        f"({RECORD_KIND_KEYS.get(CHALLENGE_KIND)!r})", "rosters.yaml -- record_kinds",
        needs=f"a `{CHALLENGE_KIND}` row with all three keys, or the challenge mint and its stakes read retired",
        law="PC-10b -- a challenge's term rides `stakes` and its maker `challenger`; the person is `terms`; B28.38 -- its `grounds` the wrongs it answers")
CHALLENGE_TERMS = roster("challenge_terms", ordered=True)
CHALLENGE_TERM_WHEN = dict(roster_map("challenge_terms", "when"))     # v19 FORMS: the reason a challenger would name each term
if set(CHALLENGE_TERM_WHEN) != set(CHALLENGE_TERMS) or not set(CHALLENGE_TERM_WHEN.values()) <= {"any", "serious_wrong", "hatred"}:
    raise ValueError(f"`rosters.yaml: challenge_terms: when` must name a reason (any, serious_wrong, hatred) for each of {CHALLENGE_TERMS}, got {CHALLENGE_TERM_WHEN}")
# v11 CP-T04-02 (B10-12): THE `record_kinds` MEMBER A STANDING ORDER IS, its two keys (B22.32: `role` left it, H-361), and the closed set
# its `retreat_at` ranges over (`order_retreat_at`: a pointer at the mass-battle module's own vocabulary, `from_battle_orders`). Named once here, `CHALLENGE_KIND`'s shape, for the mint (`_eff_marshal`), the read
# (`seam/wrappers/mass_battle.py::field_input`) and the chooser's fan (`data/verbs.py::CHOICE_RANGES`). Refused at import if
# the roster stops carrying the two keys: the mint would write a key set the constructor refuses.
ORDER_KIND = "standing_order"
ORDER_AT_KEY = "at"
ORDER_RETREAT_KEY = "retreat_at"
if set(RECORD_KIND_KEYS.get(ORDER_KIND, ())) != {ORDER_AT_KEY, ORDER_RETREAT_KEY}:
    raise Unspecified(
        f"record kind {ORDER_KIND!r} does not carry exactly {ORDER_AT_KEY!r} and "
        f"{ORDER_RETREAT_KEY!r} ({RECORD_KIND_KEYS.get(ORDER_KIND)!r})", "rosters.yaml -- record_kinds",
        needs=f"an `{ORDER_KIND}` row with those two keys, or `marshal` and its field read retired",
        law="CP-T04-02 -- a standing order names where it is read and a retreat point; the omitted "
            "`reserve`, `general` and (B22.32, H-361) `role` are not keys")
ORDER_RETREAT_AT = roster("order_retreat_at", ordered=True)
# B20.19 (`IS-MB-03`): THE CLOSED SETS OF A COMMANDER'S ANSWER AT A WINDOW, and the key of the choice. `WINDOW_KINDS` is what a commander may do at a window (the mass-battle module's
# `massbattle.WINDOW_KINDS`, a pointer: `rosters.yaml: window_kinds`), `LULL_KINDS` the ones legal only in a lull, `FORMATION_POSTS` the post names of the army's formations
# (`commander_post`'s set). `COMMANDER_ACTION_KEY` is the choice (`data/verbs.py::CHOICE_RANGES`), chosen in the battle at the window and fanned at no verb.
# `WINDOW_PHASES` and `WINDOW_BANDS` are what a `window_responses` row's `window` and `own` name, and the host reads off a `FieldWindowView` by one rule each
# (`seam/wrappers/mass_battle.py::window_phase`, `window_band`): the window a bout's own, or the lull between two; his own side `broken` when any unit of it has routed.
WINDOW_KINDS = roster("window_kinds", ordered=True)
LULL_KINDS = roster("lull_kinds", ordered=True)
FORMATION_POSTS = roster("formation_posts", ordered=True)
COMMANDER_ACTION_KEY = "commander_action"
BOUT, LULL = "bout", "lull"
UNBROKEN, BROKEN = "unbroken", "broken"
WINDOW_PHASES = (BOUT, LULL)
WINDOW_BANDS = (UNBROKEN, BROKEN)
# v11 CR-36 (B21c.04): THE `record_kinds` MEMBER A BODY'S RESOLUTION IS -- `terms` the seat it names, the addressee key (`content.addressee`)
# the person it names. Named once here, `ORDER_KIND`'s shape, for the mint (`loop/effects_information.py::_eff_determine`) and the read
# (`queries/world_q.py::confirming_resolutions`). Refused at import if the roster stops carrying exactly those two keys: the mint would write a
# key set the constructor refuses, and the confirmation would match nothing forever.
RESOLUTION_KIND = "resolution"
RESOLUTION_SEAT_KEY = "terms"
if set(RECORD_KIND_KEYS.get(RESOLUTION_KIND, ())) != {RESOLUTION_SEAT_KEY, RECORD_CONTENT.get("addressee")}:
    raise Unspecified(
        f"record kind {RESOLUTION_KIND!r} does not carry exactly {RESOLUTION_SEAT_KEY!r} and the addressee key "
        f"({RECORD_KIND_KEYS.get(RESOLUTION_KIND)!r})", "rosters.yaml -- record_kinds",
        needs=f"a `{RESOLUTION_KIND}: [terms, to]` row, or the determination's Record disposal and `confer`'s confirmation retired",
        law="v11 CR-36 -- a resolution names the seat and the nominee, and nothing else")
# v12 B24a.05 (CR-61): THE `record_kinds` MEMBER A CASE FILE IS, named once for the mint (`_eff_open_case`), `forge` and `world_q.case_file_held`. Refused at import if the roster drops it.
CASE_KIND = "case"
if CASE_KIND not in RECORD_KIND_KEYS:
    raise Unspecified(f"`rosters.yaml: record_kinds` has no {CASE_KIND!r}", "rosters.yaml -- record_kinds",
                      needs=f"a `{CASE_KIND}: []` row, or `open_case`, `forge` and `determine`'s `case` conjunct retired", law="v12 B24a.05 (CR-61) -- the case file is a Record of kind `case`")
# v12 B26.07 (`14_VERBS_MATERIAL_D` §2): THE `record_kinds` MEMBER A WRITTEN ACCOUNT IS, and the key its `Said` rides under -- named once for the mint
# (`loop/effects_information.py::_eff_create_record`) and its holder's told deposit (`loop/witness.py`). Refused at import if the roster stops carrying it.
ACCOUNT_KIND = "account"
ACCOUNT_SAID_KEY = "said"
#: LITERATURE (ED-IN-0653): the optional key a longer writing says its other things under, and the writer of a paper nobody signed: no person, so nobody writes to them, accuses them or seeks them out.
ACCOUNT_FURTHER_KEY = "further"
ACCOUNT_TONGUE_KEY = "tongue"
UNKNOWN_HAND = "hand:unknown"
if not {ACCOUNT_FURTHER_KEY, ACCOUNT_TONGUE_KEY} <= set(RECORD_KIND_OPTIONAL.get(ACCOUNT_KIND, ())):
    raise Unspecified(f"`record_kinds.optional.{ACCOUNT_KIND}` lacks {ACCOUNT_FURTHER_KEY!r} or {ACCOUNT_TONGUE_KEY!r}", "rosters.yaml -- record_kinds.optional",
                      needs=f"`{ACCOUNT_KIND}: [{ACCOUNT_FURTHER_KEY}, {ACCOUNT_TONGUE_KEY}]`", law="ED-IN-0653 -- a writing may say several things, in a tongue not everybody reads (`person_q.paper_words`, `as_read`)")
if ACCOUNT_SAID_KEY not in RECORD_KIND_KEYS.get(ACCOUNT_KIND, ()):
    raise Unspecified(f"`rosters.yaml: record_kinds` has no {ACCOUNT_KIND!r} carrying {ACCOUNT_SAID_KEY!r}", "rosters.yaml -- record_kinds",
                      needs=f"an `{ACCOUNT_KIND}: [terms, {ACCOUNT_SAID_KEY}]` row, or `create_record`'s account branch retired",
                      law="v12 B26.07 -- an account is a paper that says what its writer held")
# v12 B26.09 (`14_VERBS_MATERIAL_D` §3): THE PAPERS A `forge` COPIES (`rosters.yaml: forgeable_kinds`) AND THE KEY OF EACH THE COPY LIES ABOUT (`forged_key`: the person it names, the act's `to`).
# Read by `queries/world_q.py::papers_held` (what `forge` forms on) and `loop/effects_information.py::_eff_forge` (the key it sets). Refused at import where a forgeable kind is no
# `record_kinds` member, has no forged key, or its forged key is none of the kind's keys: the copy would be refused by `Record.__post_init__`, or lie about nothing.
FORGEABLE_KINDS = roster("forgeable_kinds")
FORGED_KEY = roster_map("forged_key", "values")
_forge_bad = sorted(k for k in FORGEABLE_KINDS if k not in RECORD_KIND_KEYS or FORGED_KEY.get(k) not in RECORD_KIND_KEYS.get(k, ())) \
    + sorted(k for k in FORGED_KEY if k not in FORGEABLE_KINDS)
if _forge_bad:
    raise Unspecified(f"`rosters.yaml: forgeable_kinds` / `forged_key` disagree with `record_kinds` on {_forge_bad!r}", "rosters.yaml -- forgeable_kinds, forged_key",
                      needs="each forgeable kind a `record_kinds` member whose `forged_key` row names one of its keys, and no `forged_key` row for a kind not forgeable",
                      law="v12 B26.09 -- a forgery lies about one key the kind carries")
# R04.c7: AND THE KEY IT LIES ABOUT IS ONE A READER READS -- a value of the kind's `record_sourced_operands` row (`data/requires.py::RECORD_SOURCED_OPERANDS`, read here off the raw
# map because `requires` imports this module), so the false name reaches an operand a holder's act binds; a lie about a key no reader reads moves nothing.
_forge_unread = sorted(k for k in FORGEABLE_KINDS if FORGED_KEY.get(k) not in set(roster_map("record_sourced_operands", "values").get(k, {}).values()))
if _forge_unread:
    raise Unspecified(f"`rosters.yaml: forged_key` names a key no `record_sourced_operands` row reads for {_forge_unread!r}", "rosters.yaml -- forged_key, record_sourced_operands",
                      needs="each forgeable kind's forged key a value of that kind's `record_sourced_operands` row",
                      law="R04.c7 -- a forgery lies about the key a reader takes an operand from, or it misleads nobody")
# THE TWO ROSTERS OF WHO LEARNS A DOCUMENT'S CONTENT WITHOUT HOLDING IT, one shape: `{record_kinds member: verbs whose mint of
# that kind the roster covers}`. `read_to_addressee` (B11 lane A) is "put to the addressee's face": the content reaches a witness
# the document is ADDRESSED TO. `proclaimed` (B21.17, A-21) is "made public": the content reaches EVERYONE who learns of the
# mint. Read by `loop/witness.py::addressee_reads` (`proclaimed` through `witness.py::proclaimed`, since B21.18). Both refused at import
# by `check_record_verb_rosters` below (refusals (a), (b), (d)) and `data/verbs.py::_check_record_verb_minting` (refusal (c), which
# needs the verb table this module loads before).
def check_record_verb_rosters(named: dict, kinds=None, keys=None, addressee=None) -> dict:
    """THE LOAD CHECK OF `read_to_addressee` AND `proclaimed`, on the raw maps `{roster name: {kind: [verb, ...]}}`; returns each as
    `{kind: frozenset(verbs)}`. Refuses (a) a key that is no `record_kinds` member, (b) a key whose content keys hold no
    addressee key (`record_kinds.content.addressee`), (d) a (kind, verb) pair named in two of the rosters (one mint is read to
    its addressee or proclaimed, never both; one kind may be in both under different verbs), and an entry that is no non-empty list of verb names. (c), a verb that is no `verb_table.yaml` row
    or whose effect does not mint the kind, is `data/verbs.py`'s. The three arguments default to the live rosters and are
    parameters only so a test can plant a bad line and watch it refuse."""
    kinds = RECORD_KINDS if kinds is None else kinds
    keys = RECORD_KIND_KEYS if keys is None else keys
    addressee = RECORD_CONTENT.get("addressee") if addressee is None else addressee
    out: dict = {}
    for name, raw in named.items():
        if not isinstance(raw, dict):
            raise Unspecified(
                f"`rosters.yaml: {name}` is no `{{record kind: [verb, ...]}}` mapping", f"rosters.yaml -- {name}",
                needs="a mapping from a `record_kinds` member to the verbs whose mint of that kind it covers",
                law="B21.17 -- the two document-reach rosters share one shape, so one loader reads them")
        for kind, verbs in raw.items():
            if kind not in kinds:
                raise Unspecified(
                    f"`rosters.yaml: {name}` names {kind!r}, no record kind", f"rosters.yaml -- {name}",
                    needs=f"`record_kinds` members only ({sorted(kinds)})",
                    law="B21.17 (a) -- only a document can be read to the man it is addressed to or proclaimed")
            if addressee not in keys.get(kind, ()):
                raise Unspecified(
                    f"`rosters.yaml: {name}` names {kind!r}, whose content keys {list(keys.get(kind, ()))} hold no "
                    f"addressee key {addressee!r}", f"rosters.yaml -- {name}",
                    needs="a kind that names whom it addresses (`record_kinds.content.addressee`)",
                    law="B21.17 (b) -- the addressee key is what `addressed_to` reads and what the answer to the "
                        "document is offered by")
            if not isinstance(verbs, (list, tuple)) or not verbs or not all(isinstance(v, str) and v for v in verbs):
                raise Unspecified(
                    f"`rosters.yaml: {name}.{kind}` is no non-empty list of verb names ({verbs!r})",
                    f"rosters.yaml -- {name}", needs="the verbs whose mint of this kind the roster covers",
                    law="B21.17 -- the verb qualifier is what keeps `covenant`'s dispensation out of `proclaimed`")
        out[name] = {kind: frozenset(verbs) for kind, verbs in raw.items()}
    names = list(out)
    for i, n1 in enumerate(names):
        for n2 in names[i + 1:]:
            both = sorted((k, v) for k in set(out[n1]) & set(out[n2]) for v in out[n1][k] & out[n2][k])
            if both:
                raise Unspecified(
                    f"`rosters.yaml`: {both} named in both `{n1}` and `{n2}`", "rosters.yaml",
                    needs="each (record kind, verb) pair in one of them: read to its addressee, or proclaimed",
                    law="B21.17 (d) -- one mint is carried by one document-reach roster, so which reader reaches a "
                        "witness never depends on read order")
    return out


_DOCUMENT_REACH = check_record_verb_rosters(
    {n: roster_map(n, "values") for n in ("read_to_addressee", "proclaimed")})
READ_TO_ADDRESSEE = _DOCUMENT_REACH["read_to_addressee"]
PROCLAIMED = _DOCUMENT_REACH["proclaimed"]
SEALED_PAPERS = {kind: frozenset(verbs) for kind, verbs in roster_map("sealed_papers", "values").items()}      # ED-IN-0639: whose writing tells a bystander nothing but that it was written
WRITTEN_AS = roster_map("sealed_papers", "bystander")["holds"]
if not set(SEALED_PAPERS) <= set(RECORD_KINDS) or any(PROCLAIMED.get(k, frozenset()) & v for k, v in SEALED_PAPERS.items()):
    raise Forbidden("`sealed_papers` names no record kind, or a paper `proclaimed` cries aloud", "rosters.yaml -- sealed_papers", needs="`record_kinds` members, under verbs `proclaimed` does not list",
                    law="ED-IN-0639 -- a paper is a secret of its room or the realm's news, never both")
# ⚠ ONE STEM READS BOTH VOCABULARIES, SO THEY MAY NOT SHARE A WORD. `exists:<kind>`
# (`queries/world_q.py::WorldReader.read`) answers a `tenure_kinds` member as a live EDGE and a
# `record_kinds` member as a Record OF THAT KIND; a word in both rosters would be answered by
# whichever branch is tested first and the other reading would be silently unreachable. Refused
# at load, where the two rosters first meet, rather than at the first act that asks.
if RECORD_KINDS & TENURE_KINDS:
    raise Unspecified(
        f"`record_kinds` and `tenure_kinds` share {sorted(RECORD_KINDS & TENURE_KINDS)}",
        "rosters.yaml -- record_kinds",
        needs="rename one; each word the `exists:` stem reads must mean one thing",
        law="`queries/world_q.py::WorldReader.read`'s `exists` branch reads both rosters; a "
            "shared word is two questions spelled one way")


def _holds_entries(holds):
    """One `holds:` list read as a tuple of entries, or `None` where it is no list. An entry is `(skill id,)` for a bare id
    (held at `pool_default`, B04.11 keeps that) or `(skill id, rank)` for a one-key mapping `{<id>: <rank>}` (a rank of `None`
    is a rank, refused as off its scale); any other entry reads as `(entry,)` so the loader's own id check names it. The one
    place the two forms are told apart."""
    if not isinstance(holds, list):
        return None
    return tuple(tuple(next(iter(h.items()))) if isinstance(h, dict) and len(h) == 1 else (h,) for h in holds)


def _load_lifepaths(cells: dict, lifepaths, vocations) -> tuple:
    """`rosters.yaml: tables: lifepath_templates`, CLOSED BOTH WAYS against `rosters: lifepaths` (v10 CR-33): a row
    for every lifepath and for nothing else, each `holds:` entry a defined skill (`descriptors.CAPABILITIES`, B04.04: read
    off the leaf because this module loads BEFORE the verb table and may not import it), each row carrying a `ground:`.
    An entry is a bare id or `{<id>: <rank>}` (B04.11): the rank a whole number inside that skill's own scale
    (`descriptors.rank_in_scale`); a bare id keeps the untrained value. A template may grant a skill no verb yet tests
    (`data/verbs.py::skills_without_a_verb` reports those). A template naming a key that is no defined skill would grant a
    capability nothing reads; a row for an id outside the 34 would never be reached and would read as live. Refused
    whole, naming the difference. Each `holds:` cell is read ONCE; returns `({lifepath id: tuple of capability keys},
    {lifepath id: {skill id: rank}})` -- the lifepath id is the key of this table and is stored on no `Person`; the ranks
    are the `{<id>: <rank>}` entries alone (a bare id has none and is held at `pool_default` by `data/cast.py::capability_of`)."""
    held = {str(lid): _holds_entries(c.get("holds") if isinstance(c, dict) else None) for lid, c in cells.items()}
    out = {lid: None if es is None else tuple(e[0] for e in es) for lid, es in held.items()}
    missing, extra = sorted(set(lifepaths) - set(out)), sorted(set(out) - set(lifepaths))
    malformed = sorted(k for k, v in out.items() if v is None)
    outside = sorted(f"{k}:{h}" for k, v in out.items() for h in (v or ()) if not isinstance(h, str) or h not in vocations)
    repeated = sorted(k for k, v in out.items() if v and len(set(map(str, v))) != len(v))
    offscale = sorted(f"{k}:{e[0]}={e[1]}" for k, es in held.items() for e in (es or ())
                      if len(e) == 2 and isinstance(e[0], str) and e[0] in vocations and not rank_in_scale(*e))
    ungrounded = sorted(k for k, c in cells.items()
                        if not (isinstance(c, dict) and str(c.get("ground") or "").strip()))
    if missing or extra or malformed or outside or repeated or offscale or ungrounded:
        raise Unspecified(
            f"`rosters.yaml: lifepath_templates` is not closed over the lifepaths: no row for {missing}, a row for "
            f"a non-lifepath {extra}, no `holds:` list {malformed}, a key that is no defined skill "
            f"{outside}, a key held twice {repeated}, a rank off its skill's scale {offscale}, no `ground:` {ungrounded}", "rosters.yaml",
            needs="exactly one row per `lifepaths` id, each `holds:` a list of `descriptors.CAPABILITIES` ids or "
                  "`{id: rank}` (the rank inside that skill's scale), each with a `ground:`",
            law="CR-33 -- which capability keys a lifepath's starting skills name is stated once, for every lifepath")
    return out, {lid: {e[0]: e[1] for e in es if len(e) == 2} for lid, es in held.items()}


LIFEPATHS = roster("lifepaths")
LIFEPATH_TEMPLATES, LIFEPATH_RANKS = _load_lifepaths(table("lifepath_templates"), LIFEPATHS, frozenset(_CAPABILITIES))
# v9 FI-01 (`ED-FI-0009`, J-22 (A)); B07.01 (18-A edit 2): verb -> `{provider, module_entry, form[, armed_by]}`, the roll
# that grades it with no prize -- the three inquiries and every `task`-class row. Validated against the verb table at load
# (`data/verbs.py`) and against the prize rows at driver construction (`manifest/registry.py::check_graded_tasks`); the
# loop reads a route through `graded_route` alone.
GRADED_TASKS = roster_map("graded_tasks", "values")
# B07.01 (18-A item 1; UNDECIDED (10)): `{verb: {why}}`, the `bookkeeping` class; refused at load by `data/verbs.py`.
BOOKKEEPING_VERBS = roster_map("bookkeeping_verbs", "values")
# B07.01 (UNDECIDED (1) (ii)): `{verb: carrying proposal}`, the rows 18-A classes `contest`, owed to the lane named.
CONTEST_OWED = roster_map("contest_owed", "values")


def graded_route(verb: str, fixtures) -> Optional[dict]:
    """THE ROUTE THE LOOP TAKES FOR `verb`, or `None`: its `graded_tasks` row, except that a row carrying `armed_by:` is
    taken only while that `Fixtures` member reads `on` (B07.01, UNDECIDED (11) (iii): `task_draw_arm` ships `on` since B07.05; `off` folds each
    such verb flat, as before B07). The ONE reader for the fold (`loop/resolve.py`) and the believer's odds
    (`seam/wrappers/sigma.py::_rolled_as`), so the two cannot disagree on whether an act is drawn. The loader reads the
    whole roster (`GRADED_TASKS`), armed or not: a row's shape does not depend on a fixture's value."""
    route = GRADED_TASKS.get(verb)
    return None if armed_route_off(verb, fixtures) else route


def armed_route_off(verb: str, fixtures) -> bool:
    """`verb`'s route carries `armed_by:` and that `Fixtures` member does not read `on`: the act is NOT drawn and folds flat (B07.05's
    `UNROUTED_BAND` read). `graded_route` answers `None` exactly for these, so the fold asks this, the one place the predicate lives."""
    route = GRADED_TASKS.get(verb)
    return bool(route and route.get("armed_by") and fixtures.get(route["armed_by"]) != "on")
# RS-21 item 1 (H-111): the Event kinds WITNESS deposits nothing for (`loop/witness.py::witness`).
UNDEPOSITED_KINDS = roster("undeposited_kinds")
# ED-IN-0306 phase 2: the verbs that change an `army` Record (`loop/effects_army.py`); a person who holds an army Record forms them (B22.23, B22.27).
ARMY_VERBS = roster("army_verbs")
ARMY_COMMAND_KEYS = roster("army_command_keys")       # B22.21: what a spoken army command names (`data/verbs.py::act_key`)
# B38.82 (A-56): the heavy moves of the common people (`rosters.yaml: cohort_moves`), read by `decision/options.py::_opening_set` (B38.83: a cohort forms only these while `cohort_moves_on`, ON since B38.88). A member that is no
# `verb_table.yaml` row is refused at load by `data/verbs.py::_check_resolution_classes`. Read as a list: `roster()` refuses an empty set.
COHORT_MOVES = roster("cohort_moves")
# v9 SE-01 (`24g`) / `H-51`: the refusal kind a row (`dispatch`) declares and the fold keeps ONLY when
# the act earns it (`loop/resolve.py::_demand_earned`: from the precondition refusal of an act naming
# nobody the world holds). ONE OWNER, read by the fold and by the loader's flat-row rule (`data/verbs.py`,
# loader invariant 4's flat half, v9 SC-02 `23`), which exempts exactly this kind from the two-kind
# refusal because the fold publishes it solely when earned. A second such kind is an earning predicate
# beside `_demand_earned` and a member here, in one edit.
PERSON_DEMANDED = "person.demanded"
ADMIT_ACT = "confer"      # the remit act whose holder names people to posts, and so may admit them to the house (`state/gate.py::may_admit`)
WORD_KEY = "word"      # ORDERS, GO AND SEE: on a telling, the order to see that it answers (`world_q.word_for`)


def seat_opens(sid: Optional[str], act: str, verb: str) -> bool:
    """DOES THE GRANT OF `act` TO THE SEAT `sid` OPEN `verb` TO ITS HOLDER: always, save that a seat given `ADMIT_ACT` to name people to certain posts alone (`NAMES_A_POST`) may name
    somebody to a post by it (`state/gate.py::may_fill` says which) and not found a post, proclaim or retain."""
    return act != ADMIT_ACT or verb == ADMIT_ACT or sid not in NAMES_A_POST


def seat_admits(sid: str) -> bool:
    """MAY THE HOLDER OF `sid` TAKE SOMEBODY INTO ITS HOUSE: its row grants `ADMIT_ACT`, and for more than the naming of people to certain posts (`NAMES_A_POST`)."""
    return ADMIT_ACT in (SEAT_ROW_BY_ID.get(sid, {}).get("remit_acts") or ()) and sid not in NAMES_A_POST


LETTER_ANSWER_KEY = "answered"      # v19 JOINING: on a written asking to be taken into a house, what the one written to said where it was not yes
FOR_BIRTH_KEY = "for_birth"      # ED-FA-0176: beside it, where that no was for the writer's birth
#: v19 JOINING (decision C4): the id of "someone of the place" an empty seat's filler may raise, `<prefix><seat id>`: held by nobody until a `confer` demands them.
NEWCOMER_PREFIX = "p_of_"
#: ED-FA-0126 (Jordan, 30 December: "allow filling a post by a generic placeholder for now"): the id of the STAND-IN who keeps a post nobody of name has, `<prefix><seat id>#<season>`, and the few acts one does.
STAND_IN_PREFIX = "p_acting_"
STAND_IN_MOVES = frozenset(roster("stand_in_moves"))


def is_stand_in(pid) -> bool:
    return isinstance(pid, str) and pid.startswith(STAND_IN_PREFIX)


def is_event_kind(k) -> bool:
    """THE ONE SPELLING OF AN EVENT KIND: `<noun>.<verb>`, two non-empty dotted parts. `check_fold_kinds` and
    `data/verbs.py::derive_event_kinds` both ask it, so the shape lives once (`CLAUDE.md` §8)."""
    return isinstance(k, str) and len(k.split(".")) == 2 and all(k.split("."))


_FOLD_KEY_INELIGIBLE = "ineligible"
_FOLD_KEY_REFUSED = "refused"
_FOLD_KEY_BIRTH = "birth_refused"      # ED-FA-0176
_FOLD_KEYS_APPROACH = ("approach_refused", "approach_deferred", "approach_lapsed", "motion_lapsed", "vote_uncast", "sitting_put_off", "sitting_unkept")      # v17 M.D3


def check_fold_kinds(mapping: dict) -> dict:
    """LOADER INVARIANT 7, THE FOLD'S HALF (`04 §B.13 #7`, `F.20b`): THE KINDS THE FOLD EMITS WITH NO
    VERB ROW BEHIND THEM ARE A DECLARED COLUMN, NOT A BODY LITERAL. The keys are a closed set (the
    ones the loop reads, below) and every value is a non-empty `<noun>.<verb>` kind; a key
    missing is a body literal waiting to come back, and a key nothing reads is `ID-13`. A function and
    not an inline `if`, so a test can plant a drifted mapping and watch the load refuse
    (`CLAUDE.md` §0.1 pt 3). Raises `SystemExit`, as every load-time refusal in this package does
    (`verbs.py`, `H-115`), naming the row."""
    # The KEYS are the fold's own call sites (`FOLD_INELIGIBLE` and `FOLD_REFUSED` below read exactly
    # these), named once as constants so no literal collection stands here.
    wanted = frozenset((_FOLD_KEY_INELIGIBLE, _FOLD_KEY_REFUSED, _FOLD_KEY_BIRTH, *_FOLD_KEYS_APPROACH))
    missing, extra = sorted(wanted - set(mapping)), sorted(set(mapping) - wanted)
    bad = sorted(k for k, v in mapping.items() if not is_event_kind(v))
    if missing or extra or bad:
        raise SystemExit(
            f"rosters.yaml: `fold_kinds` {'misses ' + str(missing) + '; ' if missing else ''}"
            f"{'carries ' + str(extra) + ' that nothing reads; ' if extra else ''}"
            f"{'has malformed kind(s) for ' + str(bad) + '; ' if bad else ''}"
            f"04 §B.13 #7 / F.20b -- the fold's own Event kinds are declared columns "
            f"{sorted(wanted)}, each a `<noun>.<verb>` kind, or the derived Event-kind roster is "
            "not derived.")
    return dict(mapping)


FOLD_KINDS = check_fold_kinds(roster_map("fold_kinds", "values"))
FOLD_INELIGIBLE = FOLD_KINDS[_FOLD_KEY_INELIGIBLE]
FOLD_REFUSED = FOLD_KINDS[_FOLD_KEY_REFUSED]
BIRTH_REFUSED = FOLD_KINDS[_FOLD_KEY_BIRTH]
APPROACH_REFUSED, APPROACH_DEFERRED, APPROACH_LAPSED, MOTION_LAPSED, VOTE_UNCAST, SITTING_PUT_OFF, SITTING_UNKEPT = APPROACH_KINDS = tuple(FOLD_KINDS[k] for k in _FOLD_KEYS_APPROACH)


def check_logged_kinds(mapping: dict) -> dict:
    """LOADER INVARIANT 7 for the kinds MATTER logs with no write behind them (`rosters.yaml:
    logged_kinds`): the keys are a closed set (the ones `loop/matter.py` reads) and
    each value a `<noun>.<verb>` kind, or the load refuses naming the row. A function, so a test can plant
    a drifted mapping."""
    wanted = frozenset(("standing_crossed", "hunger_began", "hunger_ended", "dearth_began", "dearth_ended", "army_unpaid", "kept_well", "kept_badly", "army_passed"))
    bad = sorted(k for k, v in mapping.items() if not is_event_kind(v))
    if set(mapping) != wanted or bad:
        raise SystemExit(
            f"rosters.yaml: `logged_kinds` keys {sorted(mapping)} (expected {sorted(wanted)})"
            f"{'; malformed kind(s) for ' + str(bad) if bad else ''}. 04 §B.13 #7 / F.20b -- a kind "
            "MATTER logs directly is a declared column, each a `<noun>.<verb>` kind, or the derived "
            "Event-kind roster is not derived.")
    return dict(mapping)


LOGGED_KINDS = check_logged_kinds(roster_map("logged_kinds", "values"))
STANDING_CROSSED = LOGGED_KINDS["standing_crossed"]
HUNGER_BEGAN, HUNGER_ENDED, DEARTH_BEGAN, DEARTH_ENDED = (LOGGED_KINDS[_k] for _k in ("hunger_began", "hunger_ended", "dearth_began", "dearth_ended"))
ARMY_UNPAID = LOGGED_KINDS["army_unpaid"]
KEPT_WELL, KEPT_BADLY = LOGGED_KINDS["kept_well"], LOGGED_KINDS["kept_badly"]      # ED-FA-0158
ARMY_PASSED = LOGGED_KINDS["army_passed"]      # v19 A TOWN CAN FALL
KEPT_KINDS = frozenset({KEPT_WELL, KEPT_BADLY})
RUNG_KINDS = roster("rung_kinds", ordered=True)
# v12 B24a.01 (CR-58): THE RUNG KINDS WHOSE CESSION OR REQUISITION NEEDS A COUNCIL'S COUNT (`rosters.yaml: consent_acts`), read by the one stem
# `consent` (`queries/world_q.py::consented`). Refused at import for a kind that is no `rung_kinds` member: it would gate nothing, forever.
CONSENT_RUNG_KINDS = frozenset(roster_list("consent_acts", "rung_kinds"))
for _k in CONSENT_RUNG_KINDS:
    if _k not in RUNG_KINDS:
        raise Unspecified(
            f"`rosters.yaml: consent_acts` names rung kind {_k!r}, which is no `rung_kinds` member ({list(RUNG_KINDS)})", "rosters.yaml -- consent_acts",
            needs="a `rung_kinds` member, or the line removed",
            law="v12 B24a.01 -- a consent row names a kind of rung the world holds")
HUNGER_BANDS = roster("hunger_bands", ordered=True)
SEASONS_OF_YEAR = roster("seasons_of_year", ordered=True)   # ED-IN-0332: its length IS the year
MOTION_QUORUM = roster_map("motion_quorum", "values")["voters"]      # v19 PARLIAMENT: how many people must cast a vote for a motion to carry (`loop/effects_governance.py::_eff_motion`)
if not isinstance(MOTION_QUORUM, int) or MOTION_QUORUM < 1:
    raise Unspecified(f"`motion_quorum.voters` is {MOTION_QUORUM!r}", "rosters.yaml -- motion_quorum", needs="a whole number of people, one or more", law="v19 PARLIAMENT -- a count nobody came to carries nothing")
# v19 PARLIAMENT: THE ONE DAY OF THE YEAR IT SITS (`rosters.yaml: parliament_sitting`), read by `queries/world_q.py::next_sitting`. Refused at import for a season the year lacks: it would never come.
NO_NAMED_VOTE_SEATS = frozenset(roster("no_named_vote_seats"))      # v19 PARLIAMENT (ED-IN-0612)
PARLIAMENT_SITTING = roster_map("parliament_sitting", "values")
if set(PARLIAMENT_SITTING) != {"season", "day"} or PARLIAMENT_SITTING["season"] not in SEASONS_OF_YEAR or not isinstance(PARLIAMENT_SITTING["day"], int) or PARLIAMENT_SITTING["day"] < 1:
    raise Unspecified(f"`parliament_sitting` is {dict(PARLIAMENT_SITTING)}", "rosters.yaml -- parliament_sitting", needs=f"`season`, one of {list(SEASONS_OF_YEAR)}, and `day`, a day of it",
                      law="v19 PARLIAMENT -- a day that never comes counts nothing")


def check_season_terms(mapping: dict, seasons) -> dict:
    """B12b.01 / CP-T10-03: `rosters.yaml: season_terms` is keyed by EXACTLY the members of `seasons_of_year` (a key the year lacks is a term nothing
    reads, a season with no key would index a missing entry) and each entry carries a number for every term the engine reads, `yield`, `want`,
    `illness` and `hardship` (a `bool` is no number here). A function, so a test can plant a drifted mapping and watch the load refuse."""
    keys = ("yield", "want", "illness", "hardship")
    if set(mapping) != set(seasons):
        raise Unspecified(
            f"`season_terms` is keyed {sorted(mapping)}, and `seasons_of_year` is {list(seasons)}", "rosters.yaml -- season_terms",
            needs="one entry per season of the year and no other key",
            law="D-U1-10 -- the year is `seasons_of_year`; a table keyed off it carries a second year")
    for season, entry in mapping.items():
        bad = [k for k in keys if not isinstance(entry, dict) or isinstance(entry.get(k), bool) or not isinstance(entry.get(k), (int, float))]
        if bad:
            raise Unspecified(
                f"`season_terms` entry {season!r} lacks a number for {bad}", "rosters.yaml -- season_terms",
                needs=f"a number for each of {list(keys)}",
                law="CP-T10-03 -- each season states every term, so no reader falls back to a default of its own")
    return {season: dict(entry) for season, entry in mapping.items()}


SEASON_TERMS = check_season_terms(roster_map("season_terms", "values"), SEASONS_OF_YEAR)


from engine.dice_engine.dice_engine import Degree as _Degree   # noqa: E402


#: ED-SE-0106: THE WEATHER A PLAYER CAN NAME, read off the ladder's band the season's draw landed in. [ASSUMPTION; Jordan to correct]
WEATHER_OF_BAND = {_Degree.OVERWHELMING: "good", _Degree.SUCCESS: "ordinary", _Degree.PARTIAL: "ordinary", _Degree.FAILURE: "bad"}


def check_season_band_factors(mapping: dict) -> dict:
    """`rosters.yaml: season_band_factors` is keyed by EXACTLY the three kinds of weather (`WEATHER_OF_BAND`'s values) and each factor is a
    non-negative number (a `bool` is none). A function, so a test can plant a drifted mapping and watch the load refuse."""
    kinds = set(WEATHER_OF_BAND.values())
    if set(mapping) != kinds:
        raise Unspecified(
            f"`season_band_factors` is keyed {sorted(mapping)}, and the kinds of weather are {sorted(kinds)}", "rosters.yaml -- season_band_factors",
            needs="one factor per kind of weather and no other key", law="ED-SE-0106 -- weather a season can have must have a factor")
    bad = [b for b, f in mapping.items() if isinstance(f, bool) or not isinstance(f, (int, float)) or f < 0]
    if bad:
        raise Unspecified(f"`season_band_factors` has no non-negative number for {sorted(bad)}", "rosters.yaml -- season_band_factors",
                          needs="a factor of at least 0 for each kind", law="a factor multiplies a yield; a negative one would mint a debt")
    return dict(mapping)


SEASON_BAND_FACTORS = check_season_band_factors(roster_map("season_band_factors", "values"))


def check_keeping_bands(mapping: dict) -> dict:
    """`rosters.yaml: keeping_bands` has one row for each band of the ladder, each a whole per cent of at least 0 for `rot` and, no more than 100 (nobody mints coin), for `dues`."""
    labels = {d.name.capitalize() for d in _Degree}
    bad = sorted(b for b in {*mapping, *labels} if set(row := mapping.get(b) or {}) != {"rot", "dues"} or b not in labels
                 or any(isinstance(n, bool) or not isinstance(n, int) or n < 0 for n in row.values()) or row["dues"] > 100)
    if bad:
        raise Unspecified(f"`keeping_bands` is wrong at {bad}", "rosters.yaml -- keeping_bands", needs="`{rot, dues}` in whole per cent for each band, `dues` no more than 100", law="ED-FA-0158")
    return dict(mapping)


KEEPING_BANDS = check_keeping_bands(roster_map("keeping_bands", "values"))


def _check_scale_of_rung(mapping: dict, kinds) -> None:
    """`SCALE_OF_RUNG`'s domain must be EXACTLY `RUNG_KINDS` -- a function and not an inline `if`,
    so the test can plant a drifted mapping and watch it refuse (`CLAUDE.md` §0.1 pt 3: a load
    check with no falsifier cannot be told from one that never runs)."""
    if set(mapping) != set(kinds):
        raise Unspecified(
            f"`scale_of_rung` covers {sorted(mapping)}, and `rung_kinds` is {sorted(kinds)}",
            "rosters.yaml -- scale_of_rung",
            needs="give every rostered rung kind a scale, and give every scale a rostered rung "
                  "kind",
            law="`04 §B.13` ID-12 -- a declared row that reaches no code, or a key the domain "
                "does not have, is the defect the loader's cross-validation exists to catch")


# U9/R-04. A rung_kind -> one of canon's five scales (`rosters.yaml:
# scale_of_rung`'s own note states which of the two problems it solves and which it does not --
# read that note before touching either roster row). Bound beside `RUNG_KINDS`, its domain, for
# the identical reason `SITE_KINDS` is bound beside it above.
SCALE_OF_RUNG = roster_map("scale_of_rung", "scale")
_check_scale_of_rung(SCALE_OF_RUNG, RUNG_KINDS)
# The kinds `build` may make -- a works' `plan` is a Site only if it is one of
# these (`loop/effects_founding.py::_eff_build`). Bound beside `RUNG_KINDS`, `found`'s twin roster, rather
# than read by a bare `roster(...)` at the one call site. `data/fixtures.py` reads the same row for
# its both-direction table checks, so a kind here always has a wear and a band-floor row.
SITE_KINDS = roster("site_kinds")


#: v19 MATERIALS (ED-SE-0105): THE MATERIALS A WORKS MAY NEED AND THE LEVELS A TERRITORY MAY HOLD, and what each plan needs.
MATERIALS = roster("materials")
MATERIAL_LEVELS = roster("material_levels")
def _check_works_needs(needs: dict, plans: set, materials: set) -> dict:
    """A plan no roster carries, an empty list or a material no `materials` row holds is refused at load."""
    if set(needs) - plans or any(not wants or set(wants) - materials for wants in needs.values()):
        raise Forbidden(f"`works_needs` names a plan no roster carries or a material no `materials` row holds: {needs!r}", "rosters.yaml -- works_needs",
                        needs="a `site_kinds` member, and a non-empty list of `materials`", law="S42.2.1 -- a table keyed past its own roster answers for a kind nobody declared")
    return {plan: tuple(wants) for plan, wants in needs.items()}


WORKS_NEEDS = _check_works_needs(roster_map("works_needs", "needs"), set(SITE_KINDS), set(MATERIALS))      # `build` alone reads it, and it builds sites
PLANNABLE = tuple(sorted(roster("plannable")))      # v19 PLANS: the buildings a plan may be drawn for in play
if not set(PLANNABLE) <= set(WORKS_NEEDS):
    raise ValueError(f"`plannable` names {sorted(set(PLANNABLE) - set(WORKS_NEEDS))}, which `works_needs` cannot raise")


def _load_works_verbs(values: dict) -> dict:
    """`rosters.yaml: works_verbs`' `values`, `{verb: the members of the roster it names}` (B12c.19, `14_VERBS_MATERIAL_C` §3 (b)): the plan kinds a row's works may plan, READ off the
    named roster (`roster`, which refuses a name this file does not carry) and never spelt here. Refused where the value is no roster name; `data/verbs.py` refuses a verb its table lacks."""
    out = {}
    for verb, name in values.items():
        if not isinstance(name, str):
            raise Unspecified(
                f"`rosters.yaml: works_verbs` maps {verb!r} to {name!r}", "rosters.yaml -- works_verbs",
                needs="the name of a roster in this file (`rung_kinds`, `site_kinds`)",
                law="14_VERBS_MATERIAL_C §3 (b) -- the plan kind is read off a roster, never spelt")
        out[verb] = roster(name)
    return out


WORKS_VERBS = _load_works_verbs(roster_map("works_verbs", "values"))


def _check_arms_kinds(mapping: dict, matter_kinds, fields: dict) -> dict:
    """`rosters.yaml: arms_kinds.kinds`, VALIDATED AT LOAD (v11 CP-T03-03): each arms kind a `matter_kinds` member,
    its `field` one of `fields`' names, its `key` a member of THAT FIELD'S closed set, its `rank` a whole number and
    unique among the kinds of one field (a tie would make the top-ranked kind a read-order accident). `fields` is
    `engine/substrate/combat_kit.py::FIELDS`, the typed export of the engine's own weapon keys and armour tiers, so
    no key list is copied into the roster. A function, so a test can plant a drifted mapping and watch it refuse.
    Returns `{kind: (field, key, rank)}`."""
    out, bad = {}, []
    for kind, row in mapping.items():
        row = row if isinstance(row, dict) else {}
        field, key, rank = row.get("field"), row.get("key"), row.get("rank")
        # three entries, each read below and none of them absent, are exactly `field`, `key` and `rank`
        if (kind not in matter_kinds or len(row) != 3 or not isinstance(field, str) or field not in fields
                or not isinstance(key, str) or key not in fields[field] or isinstance(rank, bool)
                or not isinstance(rank, int)):
            bad.append(kind)
        else:
            out[kind] = (field, key, rank)
    seen, tied = set(), []
    for field, _key, rank in out.values():
        if (field, rank) in seen:
            tied.append((field, rank))
        seen.add((field, rank))
    if bad or tied:
        raise Unspecified(
            f"`rosters.yaml: arms_kinds` is malformed: {sorted(bad)} (each must be a `matter_kinds` member, a row of "
            f"exactly `field`/`key`/`rank` with `field` in {sorted(fields)}, `key` in that field's engine set and an "
            f"integer `rank`); ties in rank among one field's kinds: {tied}", "rosters.yaml -- arms_kinds",
            needs="register the kind in `matter_kinds`, spell `key` as `weapons.py` / the armour tiers do "
                  "(`engine_params/combat_engine_v1.json: sections.kit`), and give each kind of a field its own rank",
            law="CP-T03-03 -- a kit is validated against the engine that fights; an arms kind naming a weapon the "
                "engine lacks would reach `Combatant(weapon=...)` and fail at the first fight, not at load")
    return out


def _check_arms_at_build(mapping: dict, rung_kinds, arms_kinds) -> dict:
    """`rosters.yaml: arms_at_build.kinds`, VALIDATED AT LOAD (v11 CP-T03-03): each key a `rung_kinds` member, each
    inner key an `arms_kinds` member, each amount a positive whole number. Returns `{rung kind: {arms kind: amount}}`."""
    out, bad = {}, []
    for rung_kind, stock in mapping.items():
        stock = stock if isinstance(stock, dict) and stock else None
        if rung_kind not in rung_kinds or stock is None or any(
                a not in arms_kinds or isinstance(n, bool) or not isinstance(n, int) or n < 1
                for a, n in stock.items()):
            bad.append(rung_kind)
        else:
            out[rung_kind] = dict(stock)
    if bad:
        raise Unspecified(
            f"`rosters.yaml: arms_at_build` is malformed at {sorted(bad)} (each a `rung_kinds` member holding a "
            f"non-empty mapping of `arms_kinds` members to positive whole numbers)", "rosters.yaml -- arms_at_build",
            needs="a rostered rung kind, an arms kind that `arms_kinds` declares, and an amount of at least 1",
            law="CP-T03-03 -- a seed names only arms that have a kind, on rungs that exist")
    return out


from engine.substrate import combat_kit as _combat_kit  # noqa: E402
def _check_grown_kinds(grown, matter_kinds) -> frozenset:
    """B12b.22: `rosters.yaml: grown_kinds` is a subset of `matter_kinds` (a name no store holds would scale nothing and read as a grown kind)."""
    stray = sorted(set(grown) - set(matter_kinds))
    if stray:
        raise Unspecified(
            f"`rosters.yaml: grown_kinds` names {stray}, which `matter_kinds` does not", "rosters.yaml -- grown_kinds",
            needs="register the kind in `matter_kinds`, or drop it from `grown_kinds`",
            law="B12b.22 -- the stores a season's factor multiplies are matter kinds; a name outside them scales nothing")
    return frozenset(grown)


GROWN_KINDS = _check_grown_kinds(roster("grown_kinds"), roster("matter_kinds"))   # the kinds `settlements.produce` scales by the season's factor
ARMS_KINDS = _check_arms_kinds(roster_map("arms_kinds", "kinds"), roster("matter_kinds"), _combat_kit.FIELDS)
ARMS_AT_BUILD = _check_arms_at_build(roster_map("arms_at_build", "kinds"), RUNG_KINDS, ARMS_KINDS)
REMIT_ACTS = roster("remit_acts")
# B24.03: the faults a sitting records (`rosters.yaml: proceeding_faults`), a tuple in the file's order beside the charge ladder.
PROCEEDING_FAULTS = roster("proceeding_faults", ordered=True)


def _roster_rows(name: str):
    """The `rows:` list of a row roster, the one reader (`roster_map`'s refusal for a name the file does not carry)."""
    if name not in _ROSTERS:
        raise _absent_roster(name)
    return _ROSTERS[name].get("rows")


def _proceeding_rows(rows, name: str, cells: frozenset, required: frozenset) -> dict:
    """The shared grammar of the proceeding's row rosters (`rosters.yaml: grounds`, `proceeding_moves`, `issue_rungs`,
    `matters`): a non-empty list of mappings, each with a string `id` no other row repeats, only cells in `cells` and every
    cell in `required` present. Returns `{id: {cell: value}}` in the file's order. A function, not an inline check, so a test
    can plant a bad row and watch it refuse (`_check_scale_of_rung`'s reason); every refusal names the row."""
    where = f"rosters.yaml -- {name}"
    if not isinstance(rows, list) or not rows:
        raise Unspecified(f"`{name}` carries no list of rows", where, needs=f"a non-empty list of `{{id, {', '.join(sorted(cells))}}}` rows",
                          law="rosters.yaml's header -- an empty set makes every membership test silently false, so it REFUSES")
    out: dict = {}
    for row in rows:
        rid = row.get("id") if isinstance(row, dict) else None
        if not isinstance(rid, str) or not rid:
            raise Unspecified(f"a `{name}` row has no string `id`: {row!r}", where, needs="a row `{id: <name>, ...}`",
                              law="a closed roster names its members by id")
        if rid in out:
            raise Unspecified(f"`{name}` row {rid!r} appears more than once", where, needs="each id once",
                              law="a repeated id is a second owner of the row, with a read-order tiebreak")
        extra = sorted(set(row) - cells - {"id"})
        if extra:
            raise Unspecified(f"`{name}` row {rid!r} carries the cell(s) {extra}", where, needs=f"only {sorted(cells)}",
                              law="04 §B.13 invariant 10 -- an unknown cell is rejected at load, never read by no one")
        missing = sorted(required - set(row))
        if missing:
            raise Unspecified(f"`{name}` row {rid!r} has no {missing}", where, needs=f"every one of {sorted(required)}",
                              law="a cell with no value is a decision nobody made, and is refused rather than defaulted")
        out[rid] = {k: v for k, v in row.items() if k != "id"}
    return out


def is_number(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def in_tenths(x, lo: float, hi: float) -> bool:
    """A number in `[lo, hi]` that is a whole number of tenths (R11's dials are set in tenths)."""
    # [canonical: the tenth is the unit R11 sets its dials in, a unit and not a tuned value]
    return is_number(x) and lo <= x <= hi and abs(x * 10 - round(x * 10)) < 1e-9


def _load_grounds(rows) -> dict:
    """`rosters.yaml: grounds`: each row's `reason` a number in [0, 1] and a whole number of tenths, its `reads` a member of
    `ground_reads`. R11: `reason` is Reason's share of a speech's dice on that ground (V2 p2 §C.2)."""
    reads = roster("ground_reads", ordered=True)
    out = _proceeding_rows(rows, "grounds", frozenset({"reason", "reads", "backed_by"}), frozenset({"reason", "reads"}))
    for gid, g in out.items():
        r = g["reason"]
        if not in_tenths(r, 0, 1):
            raise Unspecified(
                f"ground {gid!r} has `reason: {r!r}`", "rosters.yaml -- grounds", needs="a number in [0, 1], a whole number of tenths",
                law="R11 -- the dice are a blend of Reason and Presence by content; the share is set in tenths, as every other dial of the blend is")
        require_member(g["reads"], reads, f"ground {gid!r} has `reads: {g['reads']!r}`", "rosters.yaml -- grounds",
                       "V2 p2 §A.2 -- a ground's fit reads one channel of the bearing reading, or the item's credit")
        if "backed_by" in g:
            _refuse_backed_by(gid, g["backed_by"])
    return out


#: THE `when` KEYS A USES ROW'S READER EVALUATES (`when_holds`): the rest of `capability_when_keys` are the conditions of an ACT, read at the proceeding's host (B24.35).
ROW_WHEN_KEYS = ("rank_at_least",)
#: THE CONDITIONS OF AN ACT: the `capability_when_keys` members a ROW does not read (`ROW_WHEN_KEYS`), in the roster's order -- the keys a ground's `backed_by` may name and `sigma.WHEN_BACKING` binds.
ACT_WHEN_KEYS = tuple(k for k in roster("capability_when_keys", ordered=True) if k not in ROW_WHEN_KEYS)


def _refuse_backed_by(gid: str, cond) -> None:
    """B24.35: a ground's `backed_by` is a non-empty mapping whose every key is a `capability_when_keys` member a ROW does not read (`ROW_WHEN_KEYS`): the conditions the
    proceeding's host evaluates (`seam/wrappers/sigma.py::WHEN_BACKING`, which binds the roster to its functions both ways). An unknown key, `rank_at_least` and an empty map
    are refused naming the ground; the argument's type is the function's to refuse."""
    if not isinstance(cond, dict) or not cond or not set(cond) <= set(ACT_WHEN_KEYS):
        raise Unspecified(f"ground {gid!r} has `backed_by: {cond!r}`", "rosters.yaml -- grounds", needs=f"a mapping from one or more of {list(ACT_WHEN_KEYS)} to its argument",
                          law="WGM edit 2 -- a ground is backed by a condition of the act, from the closed `when` roster; a key nothing evaluates would back it silently")


def _load_proceeding_moves(rows, rungs) -> dict:
    """`rosters.yaml: proceeding_moves`: each row's `effect` a member of `proceeding_effects`, `draw` a bool, `descends`
    (optional) a bool: a yield that also descends one rung of a type with an issue ladder. A repeated id is refused by the shared
    row grammar (`_proceeding_rows`). `capability` (B24.04; HCAP "Exact edits" 3) is the skill whose rank joins the dice, and it is
    the cell that says WHAT A DRAWING MOVE DRAWS ON: a drawing move carries one, a draw-free move none, and it is either a member of
    `descriptors.CAPABILITIES` or a map from EACH member of `rungs` (the `issue_rungs` ids, in this module's order) to one, the
    rung argued being what is in issue (D-U1-03). An unknown id, a map missing a rung or naming one that is no rung, a skill on a
    draw-free move and a drawing move with no skill are each refused naming the row."""
    effects = roster("proceeding_effects", ordered=True)
    where = "rosters.yaml -- proceeding_moves"
    out = _proceeding_rows(rows, "proceeding_moves", frozenset({"effect", "draw", "capability", "descends"}), frozenset({"effect", "draw"}))
    for mid, m in out.items():
        if "descends" in m and not isinstance(m["descends"], bool):
            raise Unspecified(f"move {mid!r} has `descends: {m['descends']!r}`", where, needs="true or false",
                              law="a move either descends a rung or it does not; an odd cell is refused, not read as false")
        require_member(m["effect"], effects, f"move {mid!r} has `effect: {m['effect']!r}`", where,
                       "V2 p2 §B -- a move is read by its effect, and no effect names a winner")
        if not isinstance(m["draw"], bool):
            raise Unspecified(f"move {mid!r} has `draw: {m['draw']!r}`", where, needs="true or false",
                              law="a move either draws or it does not; a missing or odd cell is refused, not read as false")
        if "capability" not in m:
            if m["draw"]:
                raise Unspecified(f"move {mid!r} draws and names no skill", where, needs="`capability:` a skill or a map from each issue rung to one",
                                  law="V2 p2 §A.1 -- a rank joins the dice of a draw; a rolled move with no skill is a pool nobody built")
            continue
        if not m["draw"]:
            raise Unspecified(f"move {mid!r} draws nothing and names the skill {m['capability']!r}", where,
                              needs="delete the skill, or make the move draw",
                              law="V2 p2 §A.1 -- a rank joins the dice of a draw; a move with no draw has none to join")
        cap = m["capability"]
        if isinstance(cap, dict):
            if set(cap) != set(rungs):
                raise Unspecified(f"move {mid!r} maps the rungs {sorted(cap)} to a skill", where,
                                  needs=f"exactly one skill for each of {list(rungs)} (missing {sorted(set(rungs) - set(cap))}, "
                                        f"not a rung {sorted(set(cap) - set(rungs))})",
                                  law="D-U1-03 -- the rung argued is what is in issue, so a map by rung names every rung and no other")
            skills = cap.values()
        else:
            skills = (cap,)
        for skill in skills:
            require_member(skill, _CAPABILITIES, f"move {mid!r} names the skill {skill!r}", where,
                           "B04 -- one skill roster, `descriptors.CAPABILITIES`")
    return out


def _load_issue_rungs(rows, grounds) -> dict:
    """`rosters.yaml: issue_rungs`: each row's `weighs` (optional) maps a member of `grounds` to a positive number; a ground a
    rung does not name weighs 1.0 (V2 p2 §B)."""
    out = _proceeding_rows(rows, "issue_rungs", frozenset({"weighs"}), frozenset())
    for rid, r in out.items():
        weighs = r.setdefault("weighs", {})
        if not isinstance(weighs, dict):
            raise Unspecified(f"issue rung {rid!r} has `weighs: {weighs!r}`", "rosters.yaml -- issue_rungs",
                              needs="a mapping from a ground to its weight", law="V2 p2 §B's stasis table")
        for g, w in weighs.items():
            require_member(g, grounds, f"issue rung {rid!r} weighs the ground {g!r}", "rosters.yaml -- issue_rungs",
                           "V2 p2 §B -- the stasis table weighs the grounds, and only those")
            if not is_number(w) or w <= 0:
                raise Unspecified(f"issue rung {rid!r} weighs {g!r} at {w!r}", "rosters.yaml -- issue_rungs", needs="a positive number",
                                  law="a weight of 0 or less would silence a ground, which is a rite's `silence`, not a weight")
    return out


def _load_matters(rows, rungs) -> dict:
    """`rosters.yaml: matters`: each row names its `carrier`, `brings`, `cost` and `bears_on`, each a non-empty string, and
    `bears_on` (B24.17) a member of `rungs` (the `issue_rungs` ids): the rung an exhibit of the kind bears on, from which an item's
    `rung` is derived (EVID_B "Exact edits" 1). A `bears_on` outside `rungs` is refused naming the row."""
    cells = frozenset({"carrier", "brings", "cost", "bears_on"})
    out = _proceeding_rows(rows, "matters", cells, cells)
    for mid, m in out.items():
        for k, v in m.items():
            if not isinstance(v, str) or not v:
                raise Unspecified(f"matter {mid!r} has `{k}: {v!r}`", "rosters.yaml -- matters", needs="a non-empty token",
                                  law="V2 p2 §G -- an item is a typed reference; its carrier, who brings it, what it costs and the rung it bears on are each named")
        require_member(m["bears_on"], rungs, f"matter {mid!r} has `bears_on: {m['bears_on']!r}`", "rosters.yaml -- matters",
                       "V2 p2 §B -- an exhibit bears on one issue of the matter, and the issues are the `issue_rungs`")
    return out


def _load_disposal_writes(rows) -> dict:
    """`rosters.yaml: disposal_writes`: each row's one optional cell, `weight`, a positive number (how much a claim a write
    leaves in a ledger counts: V2 p2 §J's yield 1 against a hint 0.4)."""
    out = _proceeding_rows(rows, "disposal_writes", frozenset({"weight"}), frozenset())
    for wid, w in out.items():
        if "weight" in w and (not is_number(w["weight"]) or w["weight"] <= 0):
            raise Unspecified(f"disposal write {wid!r} has `weight: {w['weight']!r}`", "rosters.yaml -- disposal_writes",
                              needs="a positive number", law="a write of no weight leaves nothing, which is no write")
    return out


def _load_authority_by_faction(mapping: dict, authorities, factions, templated) -> dict:
    """`rosters.yaml: authorities.by_faction`: each key a `factions` member, each value an `authorities` member, and every
    faction `role_templates.by_faction` keys (`templated`) mapped."""
    for f, a in mapping.items():
        require_member(f, factions, f"`authorities.by_faction` names {f!r}, which is not a faction", "rosters.yaml -- authorities",
                       "V2 p2 §H -- an authority is read off the faction a person serves")
        require_member(a, authorities, f"`authorities.by_faction` maps {f!r} to {a!r}", "rosters.yaml -- authorities",
                       "V2 p2 §H -- an authority is one of the closed set")
    unmapped = sorted(set(templated) - set(mapping))
    if unmapped:
        raise Unspecified(f"`authorities.by_faction` leaves {unmapped} unmapped", "rosters.yaml -- authorities",
                          needs="a member of `authorities` for each faction `role_templates.by_faction` keys",
                          law="a faction the realm seats has an authority; absence is a refusal, never `polity` by default")
    return dict(mapping)


# B24p.01: THE PROCEEDING'S CLOSED SETS (V2 p2 §B, §C.2, §C.5, §G, §H), bound here beside `PROCEEDING_FAULTS` so an absent or malformed
# row refuses at import. Nothing reads them until B24p.07; the module reads cells, never an id (`effect`, `draw`, `reason`).
GROUNDS = _load_grounds(_roster_rows("grounds"))
PROCEEDING_ENDS = roster("proceeding_ends", ordered=True)
ISSUE_RUNGS = _load_issue_rungs(_roster_rows("issue_rungs"), GROUNDS)
PROCEEDING_MOVES = _load_proceeding_moves(_roster_rows("proceeding_moves"), tuple(ISSUE_RUNGS))     # after the rungs: a `capability:` map is keyed by them (B24.04)
PLAIN_RUNG = "fact"      # an `ISSUE_RUNGS` member: what a talk with no issue ladder is about: the thing said, and nobody disputes what a word means


def _move_skills(moves: dict) -> dict:
    """WHICH SKILL A SPEECH DRAWS ON (ED-FA-0158): `{what the speaker does: {the rung argued: skill}}`, for the four things that roll; `None` is a sitting with no issue ladder, read at `PLAIN_RUNG`. An argument
    that answers a point and an answer to an exhibit are one skill, `answer`'s."""
    out = {}
    for does, move in (("raises", "argue"), ("answers", "answer"), ("presses", "press"), ("impugns", "impugn")):
        cell = moves[move]["capability"]
        by_rung = dict(cell) if isinstance(cell, dict) else dict.fromkeys(ISSUE_RUNGS, cell)
        out[does] = {**by_rung, None: by_rung[PLAIN_RUNG]}
    return out


MOVE_SKILLS = _move_skills(PROCEEDING_MOVES)
#: making a case, and meeting one, in plain talk
ARGUING_SKILL, ANSWERING_SKILL = MOVE_SKILLS["raises"][None], MOVE_SKILLS["answers"][None]
AUTHORITIES = roster("authorities", ordered=True)
AUTHORITY_BY_FACTION = _load_authority_by_faction(roster_map("authorities", "by_faction"), AUTHORITIES, roster("factions"),
                                                  roster_map("role_templates", "by_faction"))
MATTERS = _load_matters(_roster_rows("matters"), tuple(ISSUE_RUNGS))
for _ground, _row in GROUNDS.items():      # B24.35: a ground's `backed_by.cites` is a `matters` member (here, where `MATTERS` loads: 04 §A.1, one loader that cross-validates and raises)
    if (_kind := (_row.get("backed_by") or {}).get("cites")) is not None and _kind not in MATTERS:
        raise Unspecified(f"ground {_ground!r} is backed by `cites: {_kind!r}`, which is no `matters` member", "rosters.yaml -- grounds",
                          needs=f"one of {sorted(MATTERS)}", law="a cited kind is a proof kind (`matters`); any other would back nothing, silently")
#: The Record kinds a `matters` row names by its carrier (`Record:decree` is a `law`), read off the roster and never restated (the one owner: `seam/wrappers/sigma.py::_items_of` and `loop/effects_information.py::_eff_speak` read it).
RECORD_MATTER = {m["carrier"].partition(":")[2]: mid for mid, m in MATTERS.items() if m["carrier"].startswith("Record:")}
#: The ledger-claim kinds a `matters` row names by its carrier (`Claim:testimony` is `testimony`), read off the roster the same way (`data/verbs.py::CONFESSION_BAND`'s loader reads it).
CLAIM_MATTER = {m["carrier"].partition(":")[2]: mid for mid, m in MATTERS.items() if m["carrier"].startswith("Claim:")}
#: B25.17: The Propositions a `matters` row names by its carrier, keyed by the VERB that minted them (`Proposition:construe` is a `construal`), read off the roster the same way (`queries/world_q.py::matter_of_proposition`).
PROPOSITION_MATTER = {m["carrier"].partition(":")[2]: mid for mid, m in MATTERS.items() if m["carrier"].startswith("Proposition:")}


def matter_of_record(kind: str) -> str:
    """The `matters` member a Record of `kind` is as proof (`RECORD_MATTER`), `record` for a kind no row carries."""
    return RECORD_MATTER.get(kind, "record")


# B24p.03: THE TYPED WRITES OF `arrangements.yaml: disposal:` (V2 p2 §J). `MATTERS` absorbed the `proofs` roster, which was deleted here.
DISPOSAL_WRITES = _load_disposal_writes(_roster_rows("disposal_writes"))


class WindowResponse(NamedTuple):
    """One `window_responses` row, checked: the window `phase` and own-side `band` it holds at, the `kind` it offers, the `post` naming the unit it goes to (`None`: no unit), the `arg`
    and the `weight` it adds to the offered value's score."""
    window: str
    own: str
    kind: str
    post: Optional[str]
    arg: object
    weight: float


def _load_window_responses(rows) -> tuple:
    """B20.19 (`IS-MB-03` step 3): `rosters.yaml: window_responses` rows `{window, own, value: {kind, post, arg}, weight}` -> a tuple of `WindowResponse`, in the file's order. `None` or
    `[]` is the shipped table and loads: an unplayed commander then has `none` alone to answer with. Refused at load, naming the row (its place and its text): a row that is no mapping
    or that carries a key beyond those four or lacks one; a `window` outside `WINDOW_PHASES` or an `own` outside `WINDOW_BANDS`; a `value` that is no mapping of `kind`, `post`, `arg`
    or has no `kind`; a `kind` outside `WINDOW_KINDS` (a kind of `LULL_KINDS` at a `window` other than `lull`, which the field would refuse at the window); a `post` outside
    `FORMATION_POSTS`, or a post missing where the kind goes to a unit (`order`, `rally` and the lull kinds) or given where it does not (`signal`, `withdraw`, `none`); an `arg` that is
    not `None`, a non-empty name or a mapping of the standing order's behaviours (`engine/substrate/battle_orders.py::BEHAVIOURS`), which an `order` needs and nothing else takes; a `weight` that
    is no finite number. Whether a behaviour's VALUE is one the engine reads is the module's refusal at the window (`validate_standing_orders`). NAMED LIMIT: a row of kind `reform` or `relieve` is refused (`relieve` names the unit relieved, which no row can know; a `reform` kind's argument is a formation, not a behaviour mapping); an `order` row whose mapping carries a `reform` behaviour loads, and a malformed one is the module's refusal at the window."""
    from engine.substrate import battle_orders as _orders
    where = "rosters.yaml -- window_responses"
    if rows is None:
        rows = []
    if not isinstance(rows, list):
        raise Unspecified(f"`window_responses` is {rows!r}, no list of rows", where, needs="a list of `{window, own, value: {kind, post, arg}, weight}` rows, `[]` shipped",
                          law="B20.19 (IS-MB-03) -- a row is how a commander responds to what he sees; a table of another shape answers nothing")
    out = []
    for i, row in enumerate(rows):
        def refuse(why: str):
            raise Unspecified(f"`window_responses` row {i} {row!r}: {why}", where,
                              needs="`{window: bout|lull, own: unbroken|broken, value: {kind, post, arg}, weight: <number>}` with `kind` of `window_kinds`, `post` of `formation_posts`, `arg` of the standing order's behaviours",
                              law="B20.19 (IS-MB-03 step 3) -- a row names a closed kind, post and argument, or it offers a commander something the field would refuse at the window")
        if not isinstance(row, dict) or set(row) != {"window", "own", "value", "weight"}:
            refuse("is no mapping of exactly `window`, `own`, `value` and `weight`")
        if row["window"] not in WINDOW_PHASES:
            refuse(f"`window` {row['window']!r} is not one of {list(WINDOW_PHASES)}")
        if row["own"] not in WINDOW_BANDS:
            refuse(f"`own` {row['own']!r} is not one of {list(WINDOW_BANDS)}")
        value = row["value"]
        if not isinstance(value, dict) or "kind" not in value or set(value) - {"kind", "post", "arg"}:
            refuse("`value` is no mapping of `kind` and optionally `post` and `arg`")
        kind, post, arg = value["kind"], value.get("post"), value.get("arg")
        if kind not in WINDOW_KINDS:
            refuse(f"`kind` {kind!r} is not one of {list(WINDOW_KINDS)}")
        if kind in LULL_KINDS and row["window"] != LULL:
            refuse(f"`kind` {kind!r} is legal only in a lull, and the row's window is {row['window']!r}")
        if post is not None and post not in FORMATION_POSTS:
            refuse(f"`post` {post!r} is not one of {list(FORMATION_POSTS)}")
        goes_to_a_unit = kind not in ("signal", "withdraw", "none")      # the kinds of `WINDOW_KINDS` that act on the army or on nothing; every other one acts on one unit
        if goes_to_a_unit != (post is not None):
            refuse(f"`kind` {kind!r} {'names the unit it goes to by a `post`' if goes_to_a_unit else 'goes to no unit, and takes no `post`'}")
        if isinstance(arg, dict):
            stray = sorted(set(arg) - set(_orders.BEHAVIOURS))
            if not arg or stray:
                refuse(f"`arg` {arg!r} is {'empty' if not arg else f'beyond the standing order behaviours {list(_orders.BEHAVIOURS)}: {stray}'}")
        elif not (arg is None or (isinstance(arg, str) and arg)):
            refuse(f"`arg` {arg!r} is not a name or a mapping of behaviours")
        if (kind == "order") != isinstance(arg, dict):
            refuse(f"`kind` {kind!r} {'needs `arg` a mapping of behaviours' if kind == 'order' else 'takes no mapping of behaviours'}")
        if kind in ("relieve", "reform"):
            refuse(f"`kind` {kind!r} cannot be authored: `relieve` names the unit relieved, which no row can know, and a `reform` kind's argument is a formation, which a row's mapping cannot carry (B20.19's NOT DONE)")
        if (kind == "signal") != isinstance(arg, str):
            refuse(f"`kind` {kind!r} {'needs `arg` the name of the signal' if kind == 'signal' else 'takes no signal name'}")
        if not (is_number(row["weight"]) and _math.isfinite(row["weight"])):
            refuse(f"`weight` {row['weight']!r} is no finite number")
        out.append(WindowResponse(row["window"], row["own"], kind, post, dict(arg) if isinstance(arg, dict) else arg, float(row["weight"])))
    return tuple(out)


#: B20.19 (`IS-MB-03`): HOW A COMMANDER NOBODY PLAYS RESPONDS TO A WINDOW, `rosters.yaml: window_responses`, shipped `()`: the one owner of the table. Read by
#: `seam/wrappers/mass_battle.py::window_pick`, which turns a window's view into the values he may choose among and the weight each row adds.
WINDOW_RESPONSES = _load_window_responses(_roster_rows("window_responses"))
# ED-IN-0256 rulings (2) and (3): HOW A SEAT IS FILLED and WHO MAY STRIP IT.
# Bound at import: an unbound roster is the one whose absence goes unnoticed.
# `Office.__post_init__` refuses a declared basis off either; `state/gate.py`'s
# `has_conferral_basis`/`REVOCATION_RULES` read them.
CONFERRAL_BASES = roster("conferral_bases")
REVOCATION_BASES = roster("revocation_bases")
# B04.23: WHAT A COMPUTED FOUNDING DECLARES (`offices.yaml: founding:`, validated against the three rosters above and
# `REMIT_ACTS` in `_load_offices`); read by `loop/predicates.py::office_founded_by`. The [ASSUMPTION] mark on `keeps` is
# in the file beside the value.
FOUNDER_KEEPS = tuple(_OFFICES_DOC["founding"]["keeps"])
FOUNDED_CONFERRAL = _OFFICES_DOC["founding"]["conferral"]
FOUNDED_REVOCATION = _OFFICES_DOC["founding"]["revocation"]
# v10 IN-61 (RS-27), B21.16 (HAPPENINGS-B edit 3): `{seat: (title, ...)}` -- the titles whose holders may claim a seat of
# conferral basis `inheritance` (`rosters.yaml: successions`); the tuple is eligibility, never an order, and a bare string
# in the file reads as a one-title tuple. Read IN PLACE (never copied) by `state/gate.py::claim_titles` (which adds a house's officers for
# a head seat with no row) and `decision/options.py`. Its cross-check against `offices.yaml`
# and `state/gate.py::FILLED_BY` is the gate's (`check_successions`), since the claim basis lives there
# and `data/` may not import `state/`.
SUCCESSIONS = {str(k): ((str(v),) if isinstance(v, str) else tuple(str(t) for t in v))
               for k, v in roster_map("successions", "values").items()}
# v10 CP-T02-06 (B10-10), ED-WR-0137: THE ORDER IN WHICH THOSE A PLAYER MAY TAKE UP ARE SHOWN when their character dies
# (`rosters.yaml: continuation_ties`, ORDERED). The reader per member is `queries/world_q.py::_TIE_READERS`,
# cross-checked there at import (`data/` may not import `queries/`, `SUCCESSIONS`' reason).
CONTINUATION_TIES = roster("continuation_ties", ordered=True)
SAFE_HOUSES = tuple(sorted(roster("safe_houses")))     # ED-FA-0129: the three houses whose leaders are largely immune to death (`world_q.ruler_spared`)
# r2 `05` RULED (b), `ARCH F.17`: HOW A SEAT TAKES ON THOSE WHO SERVE IT, the
# third basis beside the two above and bound the same way. `Office.__post_init__` refuses a value
# off it; `loop/predicates.py::_req_oblige` admits an `oblige` only to a seat whose `binds` is on it.
BINDS_BASES = roster("binds_bases")
# ⚠ A TESTING FIXTURE, NOT CANON — see the roster's own note. Jordan, 2026-09-18: "for testing
# purposes for now, just build out a generic remit". It fills an EMPTY remit and never overwrites
# a grounded one.
REMIT_DEFAULT = roster("remit_default")


def remit_or_default(declared) -> list[str]:
    """A seat's remit, or the TESTING default when it declares none — the ONE owner of that rule.

    ⚠ IT FILLS AN EMPTY REMIT AND NEVER OVERWRITES A DECLARED ONE. The three grounded overlays
    (NPC-008/033/038) keep exactly what their case text supports; `remit_default` reaches only the
    seats that carry `[]`. Every seat with an `offices.yaml` row takes the row's remit through
    `authored_remit` (below), so only a seat no row authors, the spine and the
    fixtures fall through to this default.

    ⚠⚠ THE DEFAULT IS NOT CANON — see `rosters.yaml: remit_default`'s own note for why a
    transparently-wrong placeholder is the safe shape and what replaces it (per-POST remits, which
    need `Office.post` normalised first). Jordan, 2026-09-18: *"for testing purposes for now, just
    build out a generic remit"*.

    ⚠ NO FILTERING, DELIBERATELY: a filter `[a for a in ... if a in REMIT_ACTS]` would drop an
    unrecognised remit act on the floor, *"a quiet default sitting underneath
    `Office.__post_init__`'s loud one"*. A declared remit passes through untouched and
    `Office.__post_init__` refuses it loudly if it is off-roster.
    """
    declared = list(declared or [])
    # ⚠ `sorted`, NOT `list`. `REMIT_DEFAULT` is a frozenset, so `list()` would give a PER-PROCESS
    # order and `build_realm(0).content_hash()` a different digest on every run. R4 byte-identical
    # replay breaks, and a determinism break that only shows across processes is exactly the kind a
    # same-process self-comparison cannot see.
    return declared if declared else sorted(REMIT_DEFAULT)


def authored_remit(row: dict) -> list[str]:
    """A seat's remit from its authored `offices.yaml` row -- the ONE owner of the overlay rule,
    beside `remit_or_default`, which it supersedes wherever a row exists.

    A seat holds a remit act if and only if its row names it (B21.03): the row's `remit_acts` IS the
    remit, `[]` included, and a loop-built seat keeps nothing it held before the overlay. A declared
    empty list is NOT passed to `remit_or_default` (which would fill it with every act): the row was
    authored from canon and the default is a testing fixture (`rosters.yaml: remit_default`).
    `sorted`, for `remit_or_default`'s reason: a set's order is per-process and the grant folds into
    `World.content_hash`."""
    return sorted(set(row["remit_acts"]))


WITNESS_CHANNELS = roster("witness_channels", ordered=True)
CLAIM_SOURCES = roster("claim_sources")
# Proceedings `19_PLAN.md` step 4 (b): the source a deposit carries is set by
# the ONE channel `epistemic.observers_for` credits the witness to -- `WITNESS_CHANNELS`' order is
# that precedence. Cross-validated here, where both rosters it is keyed on are bound, and at import:
# a channel with no source would deposit under a source nothing declared (or `KeyError` mid-barrier,
# inside WITNESS's parallel map), and a source outside `claim_sources` is a fifth way of coming to
# hold a claim that the roster -- *"every value here is a way ONE person came to hold ONE claim"* --
# does not have.
CHANNEL_CLAIM_SOURCE = roster_map("witness_channels", "claim_source")
if (set(CHANNEL_CLAIM_SOURCE) != set(WITNESS_CHANNELS)
        or not set(CHANNEL_CLAIM_SOURCE.values()) <= set(CLAIM_SOURCES)):
    raise Unspecified(
        f"`witness_channels.claim_source` is {CHANNEL_CLAIM_SOURCE!r}; it must key exactly the "
        f"channels {list(WITNESS_CHANNELS)} and name only {sorted(CLAIM_SOURCES)}",
        "rosters.yaml",
        needs="give every channel exactly one source from `claim_sources`",
        law="19_PLAN.md step 4 (b) -- the claim's source is set FROM A CHANNEL->SOURCE MAP, so "
            "the map is total over the channels and closed over the sources")
# THE ORDINAL OF REMOVE, ONE OWNER (`19_PLAN.md`'s *firsthand > knot-sourced > told > inferred*): the
# distinct `claim_source:` values in `WITNESS_CHANNELS`' order, strongest first -- that roster's note
# says its order IS this ordinal. Read by `decision/options.py::channel_remove` (refraction, v9 IN-15)
# and `queries/world_q.py::remove_weight` (reception and proofs, v9 SC-02 `22a`); it lives here, in
# the data layer both sides may import, so neither copies it. Refused at import unless it ranks every
# `claim_sources` member: a claim held under a source with no rank would raise mid-season.
REMOVE_ORDINAL = tuple(dict.fromkeys(CHANNEL_CLAIM_SOURCE[ch] for ch in WITNESS_CHANNELS))
if set(REMOVE_ORDINAL) != set(CLAIM_SOURCES):
    raise Unspecified(
        f"the ordinal of remove {REMOVE_ORDINAL!r} (read off `witness_channels.claim_source`) does "
        f"not rank every claim source {sorted(CLAIM_SOURCES)}", "rosters.yaml",
        needs="a witness channel minting each `claim_sources` member",
        law="19_PLAN.md step 17 -- every claim is weighted by an ordinal of remove; a source the "
            "ordinal does not rank has no weight")


def remove_distance(source: str) -> float:
    """How far from the thing itself a claim held under `source` stands: its rank in the ordinal of
    remove over the number of ranks, `k / K` (0 firsthand; the most removed rank (K-1)/K, never 1, so
    every rank still counts as evidence). The ONE spacing of the ordinal (`H-199`): refraction's
    `channel_remove` and the weight's `remove_weight` both read it. The ordinal is ruled; the
    spacing is the [ASSUMPTION]."""
    return REMOVE_ORDINAL.index(source) / len(REMOVE_ORDINAL)


# The coercive deed kinds (`standing_routes.kinds.dominance`); `prestige` is the complement and carries
# no list. Checked against the deed kinds beside `covert_kinds`' own check (`data/verbs.py::
# _check_dominance_kinds`).
DOMINANCE_KINDS = frozenset(roster_map("standing_routes", "kinds")["dominance"])
STRATA = roster("strata", ordered=True)

#: The one reach that is no rung kind: the Event's own place (`epistemic._ch_reach`). Every other reach is a member of
#: `RUNG_KINDS`, the rung of that kind that contains the Event's place.
REACH_ROOM = "room"
#: The key of an `event_reach` entry that names a verb-table stratum instead of one kind.
REACH_FROM_STRATUM = "from_stratum"
#: The key of an `event_reach` entry that names ONE reach for the unrest kinds (`DOMINANCE_KINDS` less `PERSON_DIED`, A-33).
REACH_FROM_UNREST = "from_unrest"
#: The key of an `event_reach` entry that names ONE reach for the strife openers (`STRIFE_KINDS["opens"]`, B51.12), read only while
#: `Fixtures strife_reach` is on (`epistemic._reach_of`).
REACH_FROM_STRIFE = "from_strife"


def check_event_reach(mapping: dict, rung_kinds, strata) -> dict:
    """CR-29 (`rosters.yaml: witness_channels.event_reach`): THE `reach` CHANNEL'S KIND -> REACH MAP, held to its closed
    sets at import or refused naming the row. A key is an event kind (`is_event_kind`'s spelling; that it is one the loop
    declares is `epistemic.py`'s check, where `EVENT_KINDS` is bound) or `from_stratum`, whose value is `{stratum: reach}`
    over `strata`, or `from_unrest` / `from_strife` whose value is one reach; a reach is `room` or a member of `rung_kinds`. A function,
    so a test can plant a bad row. Returns it."""
    reaches = {REACH_ROOM, *rung_kinds}
    bad = []
    for k, v in mapping.items():
        if k == REACH_FROM_STRATUM:
            ok = isinstance(v, dict) and all(s in strata and r in reaches for s, r in v.items())
        elif k in (REACH_FROM_UNREST, REACH_FROM_STRIFE):
            ok = v in reaches
        else:
            ok = is_event_kind(k) and v in reaches
        if not ok:
            bad.append((k, v))
    if bad:
        raise Unspecified(
            f"`witness_channels.event_reach` has row(s) {bad}", "rosters.yaml -- event_reach",
            needs=f"a `<noun>.<verb>` kind (or `{REACH_FROM_STRATUM}: {{stratum: reach}}`) mapped to one of "
                  f"{sorted(reaches)}",
            law="CR-29 -- a reach is `room` or a rung kind; a value outside that set names a place no Event has")
    return dict(mapping)


EVENT_REACH_ROWS = check_event_reach(roster_map("witness_channels", "event_reach"), RUNG_KINDS, STRATA)
#: SITES: the kinds whose reach is measured from where the thing stands and whose townspeople are not lost to the notice draw.
TOWN_NEWS_KINDS = roster("town_news")
if set(TOWN_NEWS_KINDS) - set(EVENT_REACH_ROWS):
    raise Forbidden(f"`town_news` names a kind with no `event_reach` row: {sorted(set(TOWN_NEWS_KINDS) - set(EVENT_REACH_ROWS))}", "rosters.yaml -- town_news",
                    needs="a `witness_channels.event_reach` row for each", law="SITES -- news with no reach reaches nobody")
UNANNOUNCED_KINDS = frozenset(roster("unannounced_kinds"))
TAKEN_KINDS = frozenset(roster("taken_kinds"))
CAPTIVE_KINDS = frozenset(roster("captive_kinds"))
BESIEGED_KINDS = roster("besieged_kinds")
PLACE_NEWS_KINDS = frozenset(TAKEN_KINDS) | frozenset(BESIEGED_KINDS)      # told by name, with the place
OFFERED_ONCE = frozenset(roster("offered_once"))            # v19 WANTS: the verbs whose offer is not made twice
CHALLENGE_WRONGS = frozenset(roster("challenge_wrongs"))     # v19 DUELS: the deeds that harm as done
OWN_WORTH = roster_map("own_worth", "values")      # ED-IN-0606: how much a person is one's own, by what makes them so
PROMISE_SIGNS = {kind: frozenset(signs) for kind, signs in roster_map("promise_signs", "values").items()}      # ED-FA-0144: the news that makes each promise worth asking for
QUARREL_GAINS = roster_map("quarrel_gains", "values")      # ED-FA-0144: how far each quiet gain on a house builds a quarrel
SOFT_MEANS = {verb: tuple(at) for verb, at in roster_map("soft_means", "values").items()}
BROKEN_OATH = roster_map("harm_grades", "broken_oath")      # ED-FA-0144: how grave a harm a broken oath is, by the form it was sworn in
WORD_FAULTS = roster_map("word_faults", "values")      # ED-FI-0062: what makes somebody's word worth less to whoever knows of it, and how much
FAULT_SCALE = roster_map("word_faults", "scale")
HARM_GRADES = roster_map("harm_grades", "values")  # ED-IN-0606: how grave a harm each kind of deed is
FEAR_PROOFS = {at: {side: frozenset(kinds) for side, kinds in row.items()} for at, row in roster_map("fear_and_respect", "proofs").items()}      # ED-FA-0172: what is feared for, and what shows it is taken or is not
FEAR_TAKES = roster_map("fear_and_respect", "takes")
DEED_SHOWS = {what: frozenset(kinds) for what, kinds in roster_map("fear_and_respect", "shows").items()}      # what a deed shows of whoever did it
FEELING_WORTH = roster_map("fear_and_respect", "worth")
ORDERING_ACTS = frozenset(roster_list("fear_and_respect", "orders_by"))
ORDER_HARMS = roster_map("fear_and_respect", "harm_of")
OWED_FOR = roster_map("fear_and_respect", "owed_for")
SEEN_OF = roster_map("seen_words", "of")
SEEN_WORDS = {what: tuple(words) for what, words in roster_map("seen_words", "words").items()}      # what a presence and a grace look like, a word for each point of the scale
GOAL_DEEDS = roster_map("goal_deeds", "rows")      # ED-IN-0606: the deeds that serve an ambition or hurt it
AMBITION_KINDS = frozenset(k for row in GOAL_DEEDS.values() for at in ("serves", "hurts", "arms") for k in row.get(at, ()))
REALM_HOUSES = frozenset(roster_list("goal_deeds", "houses"))
AXIS_SIDES = roster_map("political_axes", "bodies")          # ED-IN-0611: `{body: {axis: {side: strong | mild}}}`
for _people, _power in PEOPLE_OF.items():
    require_member(_power, roster("factions"), f"`heritage_roster.people_of.{_people}` is {_power!r}, which is not a faction", "references/descriptor_registry.yaml -- heritage_roster",
                   law="a people's power is a faction the roster names", needs="a `token_class: faction` name")
RELIEF_ACTS = roster("relief_acts")                # ED-IN-0606: the acts of war that can save a place
UNSENT_HARMS = frozenset(roster_list("harm_grades", "unsent"))      # and those no word is sent of to the head of the house (`epistemic._heads_hurt`)
ENDING_KINDS = frozenset(roster_list("harm_grades", "ends"))        # the harms that end the one they are done to, and with it every tie to them
HARM_ASKS = {k: ask for ask, kinds in roster_map("harm_grades", "asks").items() for k in kinds}      # ED-FA-0144: what a demand over each kind asks: whoever did it, or that it be made good
if not set(HARM_ASKS) <= set(HARM_GRADES) or set(HARM_ASKS.values()) - {"back", "doer", "good"}:
    raise Unspecified("`harm_grades.asks` names a kind `values` does not grade, or an ask that is none of `back`, `doer` and `good`", "rosters.yaml -- harm_grades", needs="graded kinds under `back`, `doer` and `good`", law="ED-FA-0144 -- a demand is read off the wrong")
SLIGHT_KINDS = frozenset(roster_list("harm_grades", "slights"))      # the harms that cool liking and build no quarrel between two houses
DEMAND_ID = "demand:"          # a demand's id begins with it (`loop/effects_information.py::_eff_declare`)
PLOT_PREDICATE = "plot"        # a plot's predicate and its id begin with it (`state/gate.py::is_plot`, `queries/world_q.py::plot_id`)
TOWN_TAKEN = "town.taken"     # v19 AFTERMATH: the claim by which whoever it is owed to holds WHICH town was taken or razed
# The leaf import: the fifteen pursuits are owned one layer out (`references/descriptor_registry.yaml:
# pursuit_roster`, exported behind a blocking `--check`). `roster("pursuits")` resolves to the same
# set through `from_descriptor:` -- two routes, one owner; a third route carrying its own literal is
# what `roster()` and `tests/valoria/test_conviction_roster_single_owner.py` refuse.
from engine.substrate.descriptors import PURSUITS  # noqa: E402
PURSUIT_AXES = roster("pursuit_axes")
# IN-08 H10: the religious affiliations `Person.conviction` is keyed on, through the same pointer
# (`from_descriptor: affiliation_roster`); its intensity bounds are the leaf's.
AFFILIATIONS = roster("affiliations")
#: v19 DIVIDED TOWNS: the faith's two rival creeds, the split `world_q.creed_divide` reads.
FAITH_CREEDS = roster("faith_creeds")
if len(FAITH_CREEDS) != 2 or not FAITH_CREEDS <= AFFILIATIONS:
    raise Unspecified(f"rosters.yaml `faith_creeds` is {sorted(FAITH_CREEDS)}, not two `affiliations` members", "rosters.yaml -- faith_creeds",
                      needs="exactly two members of the `affiliations` roster",
                      law="v19 DIVIDED TOWNS -- a split is between two creeds a crowd can hold; a name no one holds would read every town as undivided")
QUESTION_SOURCES = roster("question_sources", ordered=True)


def _load_utter_mood_by_source(raw) -> dict:
    """v12 B25.06 (S2B §1): `rosters.yaml: utter_mood_by_source` -> `{question source: mood}`, frozen. Refused at load: a table that is no mapping, a key that is
    no `question_sources` member, a mood that is no non-empty string. A source with no row is absent here, and `decision/options.py::_derive_operand` answers
    `None` for it, so a row that mints what it says forms no Candidate on its questions (S2B: *a source with no row forms no `utter`*)."""
    where = "rosters.yaml -- utter_mood_by_source"
    law = "v12 B25.06 (S2B §1) -- the mood an utterance is spoken in is the table's for the question's source, keyed by the closed sources"
    if not isinstance(raw, dict):
        raise Unspecified(f"`utter_mood_by_source` is {raw!r}, no mapping of question source to mood", where,
                          needs="`<question source>: <mood>`", law=law)
    for source, mood in raw.items():
        require_member(source, QUESTION_SOURCES, f"`utter_mood_by_source` keys {source!r}, which is no question source", where, law=law)
        if not isinstance(mood, str) or not mood:
            raise Unspecified(f"`utter_mood_by_source` gives {source!r} the mood {mood!r}, no non-empty string", where,
                              needs="a mood name, as `HOLDS` or `OUGHT`", law=law)
    return dict(raw)


#: v12 B25.06: THE MOOD A PERSON SPEAKS IN, BY THE SOURCE OF THE QUESTION HE ANSWERS (`rosters.yaml: utter_mood_by_source`).
UTTER_MOOD_BY_SOURCE = _load_utter_mood_by_source(roster_map("utter_mood_by_source", "values"))
#: v17 NEWS/2: WHAT IS NEVER NEWS (`rosters.yaml: said_slants` `never_news:`), read by `queries/person_q.py::said_of`, which derives the two verb-table sets.
NEVER_NEWS = dict(roster_map("said_slants", "never_news"))
if set(NEVER_NEWS) != {"stems", "kinds", "refused", "own_failed"}:
    raise ValueError(f"rosters.yaml: said_slants.never_news carries {sorted(NEVER_NEWS)}, not stems, kinds, refused, own_failed")

#: v12 B25.06: THE EVENT KINDS ON WHICH WHAT AN ACT SAID IS DEPOSITED AS A TOLD COPY (`rosters.yaml: told_on_kinds`); checked against the Event kinds by
#: `check_told_on_kinds`, which `loop/witness.py` calls at import (the kinds are derived in `data/verbs.py`, which imports this module).
TOLD_ON_KINDS = roster("told_on_kinds")
WARNING_KINDS = roster("warning_kinds")      # what is a warning to whoever it touches


def check_told_on_kinds(kinds, event_kinds) -> frozenset:
    """v12 B25.06 (S2B §1: *checked against `EVENT_KINDS` at load*): each member of `told_on_kinds` must be an Event kind, else the told deposit would key on a
    kind no Event carries and pass nothing on, silently. Returns `kinds` frozen; refuses the first member that is no Event kind."""
    for k in sorted(kinds):
        require_member(k, event_kinds, f"`told_on_kinds` names {k!r}, which is no Event kind", "rosters.yaml -- told_on_kinds",
                       law="v12 B25.06 (S2B §1) -- the told deposit fires on a rostered Event kind; a kind no Event carries deposits nothing")
    return frozenset(kinds)


def mints_what_it_says(row) -> bool:
    """v12 B25.06 (S2B §1): DOES A VERB ROW MINT WHAT ITS ACT SAYS -- its typed cell carries `said` (a NAMED `own_ledger` conjunct, `TypedRequires.
    named_own_ledger_operands`, what `decision/options.py::opening_set` copies the said claim off) AND it writes `Proposition.exists`. Read off the row's
    columns, never its name (`utter`, today the one such row): such a row's Candidate carries the mood of `utter_mood_by_source` (`decision/options.py`),
    and its roll is opposed by the room, not by the person it is about (`seam/wrappers/sigma.py::_opposite_of`)."""
    req = getattr(row, "requires_typed", None)
    return bool(req is not None and req.named_own_ledger_operands() and "Proposition.exists" in (row.writes or ()))


#: v12 B25.15 (S2A edit 2): THE `Record` CLASS IS QUALIFIED -- `Record.<kind>`, `<kind>` a `record_kinds` member, a class a verb row declares (`verb_table.yaml`'s `referent_class:`)
#: and `queries/world_q.py::_stamped` stamps beside the bare one (every Record carries both pairs). The qualified names are DERIVED from `RECORD_KINDS`, never listed, so a new
#: kind is a class when it is a kind; `rosters.yaml: referent_classes` lists the collection-level classes. `record_qualifier` and `collection_class` are the one reading of a name.
RECORD_CLASS = "Record"


def record_subclass(kind: str) -> str:
    """`Record.<kind>`: the qualified class of a Record of `kind`."""
    return f"{RECORD_CLASS}.{kind}"


def record_qualifier(cls: str) -> Optional[str]:
    """The `<kind>` of a `Record.<kind>` class name; `None` for the bare `Record` and for every other class."""
    head, dot, kind = (cls or "").partition(".")
    return kind if dot and head == RECORD_CLASS else None


def collection_class(cls: str) -> str:
    """The collection a class name is of: `Record` for `Record.<kind>`, else the name itself (`World.class_of`'s answer for an id of it)."""
    return (cls or "").partition(".")[0]


#: IN-53 (H-207, DECISION 2026-10-13 D1): THE CLASSES A QUESTION MAY CARRY A REFERENT AS -- the
#: closed set a `Question.classes` pair and a verb row's `referent_class:` column may name. A classed
#: referent is a partition beside the plain `referents` (`rosters.yaml: referent_classes`' note).
#: DECREES: a Proposition that says something to be done -- what ought to be, or a war to be waged -- which a person can be ordered to; `HOLDS` (a thing held to be so, news and outcomes among
#: them), a claim to a territory, a faction's creed and a plot are none. Which those are is `queries/world_q.py::_class_pairs`.
DEED_CLASS = "Proposition.Deed"
REFERENT_CLASSES = roster("referent_classes") | frozenset(record_subclass(k) for k in RECORD_KINDS) | {DEED_CLASS}
#: v10 REM-21 (AM-A-06's exclusion): THE CLASSES ONLY A STANDING OCCASION STAMPS -- held back from
#: `queries/world_q.py::own_referents_of_class` (`rosters.yaml: occasion_only_classes`' note). A member
#: that is no referent class would hold back nothing and let its namesake through, so it refuses here.
OCCASION_ONLY_CLASSES = roster("occasion_only_classes")
for _c in sorted(OCCASION_ONLY_CLASSES):
    require_member(_c, REFERENT_CLASSES,
                   f"`occasion_only_classes` names {_c!r}, which is no referent class",
                   "rosters.yaml -- occasion_only_classes",
                   law="v10 REM-21 -- the own-referent term holds back a declared class; a misspelt one "
                       "holds back nothing")
del _c
#: v12 B25.03: THE CLASSES A QUESTION IS RAISED CARRYING, never stamped (`rosters.yaml: question_own_classes`' note); read by
#: `state/carriers.py::Question.asked_about`. A member that is no referent class would read nothing and hide a misspelling.
QUESTION_OWN_CLASSES = roster("question_own_classes")
for _c in sorted(QUESTION_OWN_CLASSES):
    require_member(_c, REFERENT_CLASSES,
                   f"`question_own_classes` names {_c!r}, which is no referent class",
                   "rosters.yaml -- question_own_classes",
                   law="v12 B25.03 -- a class a question is raised with is one a row may declare; a misspelt one "
                       "makes its question about nothing")
del _c
#: v11 CR-78 (B11-S4): THE CLASSES A FLOW'S STAKE MAY BE STAMPED AS (`rosters.yaml: flow_stake_classes`' note).
FLOW_STAKE_CLASSES = roster("flow_stake_classes")
for _c in sorted(FLOW_STAKE_CLASSES):
    require_member(_c, REFERENT_CLASSES,
                   f"`flow_stake_classes` names {_c!r}, which is no referent class",
                   "rosters.yaml -- flow_stake_classes",
                   law="v11 CR-78 -- the stamp's class test; a misspelt member would refuse its namesake")
del _c


def _load_standing_occasion_opened_by(by_class: dict) -> dict:
    """`rosters.yaml: standing_occasion_opened_by.values`, SHAPE-CHECKED: each key a `REFERENT_CLASSES` member, each value a
    non-empty list of distinct strings (order is semantic, most specific first). Returns `{class: tuple of kinds}`. The check
    that needs the Event-kind roster (every kind an Event the log accepts) is `data/verbs.py::_check_standing_occasion_opened_by`,
    run where `EVENT_KINDS` is built, as `_load_strife_kinds`' is. A function, so a test can plant a bad shape."""
    out = {}
    for cls, kinds in by_class.items():
        require_member(cls, REFERENT_CLASSES,
                       f"rosters.yaml `standing_occasion_opened_by` keys {cls!r}, which is no referent class",
                       "rosters.yaml -- standing_occasion_opened_by",
                       law="B09.12 -- an opening Event is asked of a classed referent, by its class; a misspelt class is never asked")
        if (not isinstance(kinds, list) or not kinds or not all(isinstance(k, str) for k in kinds)
                or len(set(kinds)) != len(kinds)):
            raise Unspecified(
                f"rosters.yaml `standing_occasion_opened_by.{cls}` is not a non-empty list of distinct kind names",
                "rosters.yaml -- standing_occasion_opened_by",
                needs="a non-empty list of Event kind names, each once, most specific first",
                law="rosters.yaml's header -- an empty list makes the lookup silently answer nothing, so it REFUSES")
        out[cls] = tuple(kinds)
    return out


#: B09.12: `{referent class: Event kinds that OPEN a standing occasion of it, most specific first}`, read by
#: `loop/resolve.py::_occasion_ids`; held to `EVENT_KINDS` at import (`data/verbs.py::_check_standing_occasion_opened_by`).
STANDING_OCCASION_OPENED_BY = _load_standing_occasion_opened_by(roster_map("standing_occasion_opened_by", "values"))


def _load_tally_axes(members: dict, about_classes) -> dict:
    """`rosters.yaml: tally_axes.members` (B12b.13, L3 clause 1's closed registry), SHAPE-CHECKED: each key a non-empty string, each
    value exactly `{counts, about, at}` -- `counts` a non-empty list of distinct strings, `about` a lower-case spelling of one of
    `about_classes` (which are `referent_classes` members), `at` a whole number above 0 (a bool is none). That each `counts` kind
    is an Event kind the loop declares is `data/verbs.py::_check_tally_axes`, run where `EVENT_KINDS` is built. Returns
    `{axis: {"counts": tuple, "about": <class name>, "at": int}}`. `{}` is the shipped control and is NOT refused: no axis is
    authored, so no person is reached (unlike a roster whose empty set would make a membership test silently false). A function,
    so a test can plant a bad member."""
    where = "rosters.yaml -- tally_axes"
    classes = {c.lower(): c for c in about_classes}
    out = {}
    for axis, m in members.items():
        if not isinstance(axis, str) or not axis:
            raise Unspecified(f"`tally_axes` has a member keyed {axis!r}", where, needs="a non-empty string axis id",
                              law="L3 clause 1 -- the closed registry names its axes")
        if not isinstance(m, dict) or set(m) != {"counts", "about", "at"}:
            raise Unspecified(f"`tally_axes` member {axis!r} is not exactly {{counts, about, at}}: {m!r}", where,
                              needs="`{counts: [<Event kind>, ...], about: <person | office | rung>, at: <int>}`",
                              law="04 §B.13 invariant 10 -- an unknown or absent cell is refused at load, never read by no one")
        counts, about, at = m["counts"], m["about"], m["at"]
        if (not isinstance(counts, list) or not counts or not all(isinstance(k, str) and k for k in counts)
                or len(set(counts)) != len(counts)):
            raise Unspecified(f"`tally_axes` member {axis!r} has `counts` {counts!r}", where,
                              needs="a non-empty list of distinct Event kind names",
                              law="an axis that counts nothing is reached by nothing, and reads as built")
        if about not in classes:
            raise Unspecified(f"`tally_axes` member {axis!r} has `about` {about!r}", where, needs=f"one of {sorted(classes)}",
                              law="a tally is about a person, an office or a rung -- the three a question's referent may be")
        if isinstance(at, bool) or not isinstance(at, int) or at < 1:
            raise Unspecified(f"`tally_axes` member {axis!r} has `at` {at!r}", where, needs="a whole number above 0",
                              law="a count of 0 is reached by every referent and by none, and a bool is no count")
        out[axis] = {"counts": tuple(counts), "about": classes[about], "at": at}
    return out


#: B12b.13: `{axis: {counts, about, at}}`, the closed registry L3 clause 1 asks for; `{}` as B12b.13 shipped it, two members from B12b.15.
#: Read by `queries/world_q.py::tally_reached`, and by `harness/exercises.py::resolve` for an `axis:<id>` overlay token.
TALLY_AXES = _load_tally_axes(roster_map("tally_axes", "members"), roster_list("tally_axes", "about_classes"))
for _c in roster_list("tally_axes", "about_classes"):
    require_member(_c, REFERENT_CLASSES, f"`tally_axes.about_classes` names {_c!r}, which is no referent class",
                   "rosters.yaml -- tally_axes", law="B12b.13 -- a tally's referent is stamped as its class; a misspelt class stamps nothing")
del _c
PERSON_PREDICATES = roster("person_predicates")
VIEW_BUILDER_RULES = roster("view_builder_rules")
QUESTION_AGGREGATION = roster("question_aggregation", ordered=True)
SCENE_PACKING_RULES = roster("scene_packing_rules")
CLAIM_SUBJECT_RULES = roster("claim_subject_rules")
# `W-B` / `H-122`. WHO RECEIVES A CLAIM MINTED FROM WHAT THE FOLD READ. Bound at import
# like every other roster, and for the reason `TITLE_DOMAINS` records below: an unbound
# roster is the one whose absence goes unnoticed.
OBSERVATION_DEPOSIT_MODES = roster("observation_deposit_modes")
# `H-33`. THE THREE ARMS OF THE FAN-OUT SWEEP, and the SIBLING of the line above -- two switches
# on one pipeline, both data (Jordan 2026-09-02, quoted at the head of this file). Bound at
# import: an unbound roster is the one whose absence goes unnoticed.
FAN_OUT_MODES = roster("fan_out_modes")
# `H-465`. THE ARMS OF `Fixtures.scar_season_cap`, bound at import like the roster above; `None` (the control) is not a member.
SCAR_SEASON_CAPS = roster("scar_season_caps")
# `H-466`, `H-469`. THE ARMS OF `Fixtures.scar_hold` and `Fixtures.scar_vindication`, bound at import; unlike the cap, each control (`any`, `off`) is a member.
SCAR_HOLDS = roster("scar_holds")
SCAR_VINDICATIONS = roster("scar_vindications")
# `H-470`. THE ARMS OF `Fixtures.regard_unit`, bound at import; the control `raw` is a member.
REGARD_UNITS = roster("regard_units")
# `H-481` (B10.58). THE AXES A CAST ROW'S `manner:` MAY NAME (`data/cast.py::manner_offset_of`), bound at import; each is an axis `projected_axes` projects onto.
MANNER_OFFSET_AXES = roster("manner_offset_axes")
if not MANNER_OFFSET_AXES <= PURSUIT_AXES:
    raise Unspecified(f"`rosters.yaml: manner_offset_axes` names {sorted(MANNER_OFFSET_AXES - PURSUIT_AXES)}, which are none of `pursuit_axes`", "rosters.yaml",
                      needs=f"members of {sorted(PURSUIT_AXES)}",
                      law="B10.58 (A-108) -- a stored offset is added to a projected axis, so it can sit only on one the projection has")
# B10.62. THE GROUNDS A CAST ROW'S `relations:` MAY NAME (`data/cast.py::relations_of`), bound at import; each is the suffix of a `bond:<ground>` claim.
RELATION_GROUNDS = roster("relation_grounds")
# B37p.01. THE ROLES A `kin` TENURE MAY HOLD AND A CAST ROW'S `kin:` ENTRY MAY NAME (`data/cast.py::kin_of`), bound at import.
KIN_ROLES = roster("kin_roles")
# B37p.03. THE CLASSES OF A DEAD MAN'S HELD OBJECTS THAT PASS AS HIS ESTATE (`World.remove_person`), and THE HEIR'S PRECEDENCE by the payload of
# his own `kin` edge naming the dead man (`state/gate.py::heir_of`), ordered; each a `kin_roles` member, refused at import otherwise.
ESTATE_OBJECT_KINDS = roster("estate_object_kinds")
ESTATE_HEIR_ORDER = roster("estate_heir_order", ordered=True)
SEAT_HEIR_ORDER = roster("seat_heir_order", ordered=True)
if set(SEAT_HEIR_ORDER) != set(ESTATE_HEIR_ORDER):
    raise Unspecified("`rosters.yaml: seat_heir_order` names other roles than `estate_heir_order`", "rosters.yaml",
                      needs=f"an order of {sorted(ESTATE_HEIR_ORDER)}", law="ED-FA-0162 -- one family, two orders")
if not set(ESTATE_HEIR_ORDER) <= KIN_ROLES:
    raise Unspecified(f"`rosters.yaml: estate_heir_order` names {sorted(set(ESTATE_HEIR_ORDER) - KIN_ROLES)!r}, no `kin_roles` member", "rosters.yaml",
                      needs=f"members of {sorted(KIN_ROLES)}", law="B37p.03 -- the heir's precedence is read off a kin edge's role")
# B10.64. THE KEYS A CAST ROW MAY MARK `unaware:` (`data/cast.py::unaware_of`): the roster's own members and the pursuit roster, joined here, once.
SELF_BELIEVED = roster("self_believed") | roster("pursuits")
# `R8.1`. THE `seen` CLAIM -- its four terms (ordered: they are the struct's fields), the one
# predicate it is deposited under, and which terms each witness channel shows. Bound at import for
# `TITLE_DOMAINS`' reason; the terms are cross-validated against `WITNESS_CHANNELS` and
# `epistemic.Seen` at import in `epistemic.py`, beside the channel predicates they are keyed on.
OBSERVATION_TERMS = roster("observation_terms", ordered=True)
# The `person.died` Event kind's name. It lives here and not in `state/gate.py` (where it was spelt) because
# `queries/person_q.py::deed_doer` must read it and `person_q` may not import the write path: a name two modules
# need, below both. `state/gate.py` imports it back, so `gate.PERSON_DIED` still resolves for every importer.
PERSON_DIED = "person.died"
# The `conviction.moved` Event kind (B10.15), spelt here for the same reason: `loop/resolve.py::_drawn_crisis` tells it, and `queries/world_q.py::practice` must not credit it.
SCRUPLE_OVERRIDDEN = "scruple.overridden"   # [canonical: engine/season/verb_table.yaml `emits:` on every row a person's `lines` may name (`boot/realm.py::_authored_lines`)]
CONVICTION_MOVED = "conviction.moved"     # [canonical: engine/season/write_matrix.yaml §(Person, conviction) emits]
OBSERVATION_DEPOSIT = roster_map("observation_terms", "deposit")
# THE ONE NAME THE `seen` CLAIM IS DEPOSITED UNDER. It lives here and not in `epistemic.py` (where
# it was bound) because `queries/person_q.py::said_of` must read it and `epistemic` imports
# `person_q`: a name two modules need, below both, so the import edge runs one way. `epistemic`
# imports it back, so `epistemic.SEEN_PREDICATE` still resolves for every existing importer.
SEEN_PREDICATE = OBSERVATION_DEPOSIT.get("predicate")
if not isinstance(SEEN_PREDICATE, str) or not SEEN_PREDICATE:
    raise Unspecified(
        "`observation_terms.deposit.predicate` is absent or not a name", "R8",
        needs="name the predicate the `seen` claim is deposited under",
        law="Jordan 2026-09-02 -- a definition is data. A deposit with no declared predicate "
            "would have to spell one in a body")
# B11.83: THE PREDICATE A REFUSED `with` CONJUNCT TEACHES ITS ACTOR (`rosters.yaml: absence_claim`), spelt once here for the writer
# (`loop/witness.py`) and, at B11.84, the reader (`queries/person_q.py::present_persons`).
ABSENT_PREDICATE = roster_map("absence_claim", "claim").get("predicate")
if not isinstance(ABSENT_PREDICATE, str) or not ABSENT_PREDICATE or ":" in ABSENT_PREDICATE:
    raise Unspecified(
        "`absence_claim.claim.predicate` is absent or not a bare name", "B11.83",
        needs="name the predicate a refused `with` conjunct deposits under",
        law="Jordan 2026-09-02 -- a definition is data. A deposit with no declared predicate would have to spell one in a body")
TERMS_SUPPLIED_BY = roster_map("observation_terms", "supplied_by")


# B11.71 (`08_FI_03` §2, FRES §8): THE READS A LOOK MAY TAKE (`rosters.yaml: look_reads`), listed beside the trail's terms in a `finding_terms` row.
LOOK_READS = roster("look_reads")


def _load_finding_terms(mapping: dict, bands, terms, reads=()) -> dict:
    """v9 FI-03 (`ED-FI-0002`): `rosters.yaml: finding_terms` -- degree band -> the observation terms
    a finding at that band shows of a trail, and (B11.71) the `look_reads` it deposits of what is looked at --
    refused at import naming the row when a key is no band of the one ladder or a value names a member
    neither `observation_terms` nor `look_reads` carries; and when the two rosters share a name, which
    one row could not tell apart. A function, not an
    inline check, so a test can plant a bad row and watch it refuse (`_check_scale_of_rung`'s reason).
    Values come back as tuples, in the row's own order."""
    allowed = [*terms, *reads]
    bad = sorted([f"band {b!r}: not on the degree ladder {sorted(bands)}" for b in mapping
                  if b not in bands]
                 + [f"band {b!r}: {v!r} is not a list of {allowed}" for b, v in mapping.items()
                    if not isinstance(v, list) or not set(v) <= set(allowed)]
                 + [f"`{n}` is a term of both `observation_terms` and `look_reads`" for n in sorted(set(terms) & set(reads))])
    if bad:
        raise Unspecified(
            f"`finding_terms` rows {bad}", "rosters.yaml -- finding_terms",
            needs="key each row by a band `engine/dice_engine/dice_engine.py::DEGREE_LABEL` names, "
                  "and list only `observation_terms` and `look_reads` members, which share no name",
            law="ED-FI-0002 -- what a finding shows is a mask over the `seen` struct, keyed by the "
                "degree the one ladder decides; a band off the ladder is never reached and a term "
                "off the struct is a field nothing has. B11.71 (FRES §8) -- one band-keyed table, so a look's reads are listed here")
    return {b: tuple(v) for b, v in mapping.items()}


# THE DEGREE BANDS, FROM THE LADDER'S OWNER, BOUND ONCE HERE. `engine/dice_engine/dice_engine.py::DEGREE_LABEL`
# is the single owner of the ladder (Jordan ruling, 2026-08-14: "THE degree ladder... for every scale of
# the game"); `data/arrangements.py` imports `DEGREE_BANDS` from this module. A second spelling of the
# four labels is a second owner (`test_jordan_no_definition_is_hardcoded_in_a_body` (retired)).
from engine.dice_engine.dice_engine import DEGREE_LABEL as _DEGREE_LABEL   # noqa: E402
from engine.dice_engine.dice_engine import DEGREE_ORDINAL as _DEGREE_ORDINAL   # noqa: E402
DEGREE_BANDS = frozenset(_DEGREE_LABEL.values())
# v9 SC-02 `22b` step 24: THE LADDER'S OWN ORDINAL (`DEGREE_ORDINAL`, 0-3, the social contest kernel's
# numeric degree), keyed by the band's label, measured FROM THE HELD BAND (`Partial`): a determination's
# consequence on its maker's pursuits is `-1 / 0 / +1 / +2` at Failure / Partial / Success /
# Overwhelming -- *"the top band hardens, success moves a little, a held matter moves nothing, and a
# failure moves the determiner AGAINST their own axis"* (`proposals/2026-09-05-proceedings-subsystem/
# 19_PLAN.md` step 24, intent). Read off the owner, so no band table is written here.
# [ASSUMPTION; medium; Jordan to correct; revert: the ordinal unshifted, Failure 0]
DEGREE_STEP = {_DEGREE_LABEL[d]: _DEGREE_ORDINAL[d] - _DEGREE_ORDINAL[_Degree.PARTIAL]
               for d in _DEGREE_LABEL}
FINDING_TERMS = _load_finding_terms(roster_map("finding_terms", "bands"), DEGREE_BANDS, OBSERVATION_TERMS, LOOK_READS)


def _load_band_numbers(name: str, mapping: dict, bands, *, whole: bool, complete: bool) -> dict:
    """B07.02: `rosters.yaml: <name>.bands` -- degree band -> a non-negative number, refused at import naming the row when a key
    is no band of the one ladder, a value is not a number (or, `whole`, not an integer), or (`complete`) a band is missing.
    A function so a test can plant a bad row and watch it refuse (`_load_finding_terms`' reason). Values come back as
    `Fraction`s (`str` first, so `0.5` is one half and not a float's neighbour) or, `whole`, as `int`."""
    bad = sorted([f"band {b!r}: not on the degree ladder {sorted(bands)}" for b in mapping if b not in bands]
                 + [f"band {b!r}: {v!r} is not a non-negative {'integer' if whole else 'number'}" for b, v in mapping.items()
                    if isinstance(v, bool) or not isinstance(v, (int,) if whole else (int, float)) or v < 0]
                 + ([f"band {b!r}: no row" for b in sorted(bands) if b not in mapping] if complete else []))
    if bad:
        raise Unspecified(
            f"`{name}` rows {bad}", f"rosters.yaml -- {name}",
            needs="key each row by a band `engine/dice_engine/dice_engine.py::DEGREE_LABEL` names, with a non-negative number"
                  + (" for every band" if complete else ""),
            law="B07.02 (18-A edit 5) -- what a drawn act's band yields is one table read by every effect through "
                "`task_share` / `forge_quality_at`; a band off the ladder is never reached and a missing one would be read as nothing")
    return {b: (v if whole else Fraction(str(v))) for b, v in mapping.items()}


# B07.02 (18-A edit 5): THE ONE SHARE TABLE (`rosters.yaml: task_fraction`, every band) and the quality table a drawn `forge` /
# `conceal` writes (`forge_quality`, a band with no row makes no document). Read through the two functions below, never by key.
TASK_FRACTION = _load_band_numbers("task_fraction", roster_map("task_fraction", "bands"), DEGREE_BANDS, whole=False, complete=True)
FORGE_QUALITY = _load_band_numbers("forge_quality", roster_map("forge_quality", "bands"), DEGREE_BANDS, whole=True, complete=False)
# B12c.09 (`IS-B3-SE-05`): THE OBSTACLE A DEED'S OWN BAND ADDS TO A BYSTANDER'S NOTICE DRAW (`rosters.yaml: deed_band_step`, every band), read through the `deed_band` member of `obstacle_terms`.
DEED_BAND_STEP = _load_band_numbers("deed_band_step", roster_map("deed_band_step", "bands"), DEGREE_BANDS, whole=False, complete=True)


def deed_band_operands(band) -> tuple:
    """THE ONE OWNER OF THE `deed_band` OPERAND (B12c.09): `(("deed_band", 1.0, step),)` for a band of the ladder whose step is above 0, else `()` (a member that weighs nothing is not listed). Read by
    `seam/wrappers/sigma.py::_deed_band_term` (the host function the loader binds) and by `notice.py::notice` directly, so neither imports the other (a lazy import made a cycle)."""
    step = DEED_BAND_STEP.get(band) if band is not None else None
    return (("deed_band", 1.0, float(step)),) if step else ()
def _load_crisis_bands(mapping: dict, bands, kinds) -> dict:
    """B10.13: `rosters.yaml: tables.crisis_bands.bands` -- degree band -> an ordered tuple of typed writes `(kind, value)`, refused at import
    naming the row when a key is no band of the one ladder, a band has no row, a row is not a list of one-key mappings, a write's kind is outside
    `kinds` (`rosters: crisis_write_kinds`), or its value is not the kind's type (`intensity`: a whole number; any other kind: a non-empty name), or the Overwhelming row writes no `scar` (the
    reader names the creed in crisis through it).
    A function so a test can plant a bad table and watch it refuse. What a NAME means (`zero`, `threshold_less_one`, a branch) is the reader's,
    `person_q.conviction_after_crisis` from B10.14: this loader keeps the table's shape and nothing else."""
    bad = [f"band {b!r}: not on the degree ladder {sorted(bands)}" for b in mapping if b not in bands]
    bad += [f"band {b!r}: no row" for b in sorted(bands) if b not in mapping]
    out: dict = {}
    for b, row in mapping.items():
        if b not in bands:
            continue
        if not isinstance(row, list) or not row:
            bad.append(f"band {b!r}: {row!r} is not a non-empty list of writes")
            continue
        writes = []
        for w in row:
            if not isinstance(w, dict) or len(w) != 1:
                bad.append(f"band {b!r}: write {w!r} is not a one-key mapping")
                continue
            (kind, val), = w.items()
            if kind not in kinds:
                bad.append(f"band {b!r}: write {kind!r} is not one of {sorted(kinds)}")
            elif kind == "intensity" and (isinstance(val, bool) or not isinstance(val, int)):
                bad.append(f"band {b!r}: intensity {val!r} is not a whole number")
            elif kind != "intensity" and not (isinstance(val, str) and val):
                bad.append(f"band {b!r}: {kind} {val!r} is not a name")
            else:
                writes.append((kind, val))
        out[b] = tuple(writes)
    # `loop/resolve.py::_creed_in_crisis` names the creed in crisis through THE OVERWHELMING ROW'S `scar` WRITE (the one key of the `scar_delta` it returns), so a table
    # whose Overwhelming row writes none would leave nobody to roll and say nothing: refused here, naming the row.
    top = _DEGREE_LABEL[_Degree.OVERWHELMING]
    if top in out and not any(kind == "scar" for kind, _v in out[top]):
        bad.append(f"band {top!r}: writes no `scar` reset, which `_creed_in_crisis` reads to name the creed in crisis")
    if bad:
        raise Unspecified(
            f"`crisis_bands` rows {sorted(bad)}", "rosters.yaml -- tables.crisis_bands",
            needs="key each row by a band `engine/dice_engine/dice_engine.py::DEGREE_LABEL` names, every band once, each a list of "
                  "one-key writes whose kind `rosters: crisis_write_kinds` names",
            law="B10.13 (`16_PESSIMIST_CHAR_A` item 3) -- what a crisis does is one table read by one reader through the one ladder; "
                "a band off the ladder is never reached and a write it does not know would be read as nothing")
    return out


# B10.13: THE CRISIS TABLE AND ITS ARMS. `CRISIS_ARMS` bounds `Fixtures.crisis_arm` (`H-472`, checked by `data/fixtures.py::load`); `CRISIS_BANDS` is
# read by `person_q.conviction_after_crisis` from B10.14 and by nothing at `crisis_arm: rule`.
CRISIS_ARMS = roster("crisis_arms")
CRISIS_BANDS = _load_crisis_bands(table_meta("crisis_bands").get("bands") or {}, DEGREE_BANDS, roster("crisis_write_kinds"))

# The band an act that was never drawn reads as -- `Success`, "as today" (`DEGREE_LABEL` names it; no label is spelt here).
UNROUTED_BAND = _DEGREE_LABEL[_Degree.SUCCESS]


_WHOLE = Fraction(1)


def task_share(degree: Optional[str]):
    """THE FRACTION OF AN EFFECT A BAND LETS LAND, as a `Fraction`. `None` -- the arm `off`, or a flat un-routed act, which has
    no degree -- reads the full effect, share 1, so a fold with no draw is the fold before the draw existed (B07.02 control).
    A band the table lacks cannot occur (`TASK_FRACTION` is complete at load); a token that is no band raises `KeyError`."""
    return _WHOLE if degree is None else TASK_FRACTION[degree]


def forge_quality_at(degree: Optional[str]) -> Optional[int]:
    """THE `Record.forgery_quality` A DRAWN DOCUMENT CARRIES AT `degree`, or `None` where the band makes none (Failure). `None` for
    the degree -- an act never drawn -- reads the `Success` row, the shipped value (`default_forgery_quality`'s, 1) before the draw."""
    return FORGE_QUALITY.get(UNROUTED_BAND if degree is None else degree)
# v9 FI-03: the deed kinds whose Events an inquiry can uncover (`epistemic.trail_of`). Checked against
# the verb table's deed kinds at import, in `data/verbs.py::_check_covert_kinds` (the table loads there).
COVERT_KINDS = roster("covert_kinds")
# R04.c7: the covert kinds that make a paper FALSE (`queries/person_q.py::doubted`, `impeaches`); a burning is covert and falsifies nothing.
FALSIFYING_KINDS = roster("falsifying_kinds")
if not FALSIFYING_KINDS <= COVERT_KINDS:
    raise Unspecified(f"`rosters.yaml: falsifying_kinds` names {sorted(FALSIFYING_KINDS - COVERT_KINDS)!r}, no `covert_kinds` member", "rosters.yaml",
                      needs=f"members of {sorted(COVERT_KINDS)}",
                      law="R04.c7 -- a paper is known false through a covert deed done to it; a kind no trail carries is a falsehood nobody can learn")
# v12 B25.23: the deed kinds whose untold claim records a deed done to its holder (`queries/person_q.py::done_to_holder`). Checked against the verb
# table's UNPAIRED deed kinds at import, in `data/verbs.py::_check_done_to_holder` (the table loads there).
DONE_TO_HOLDER = roster("done_to_holder")

# B42.11: the deed kinds whose claim's subject is the DOER though several rows emit them (a yield is earned by the yielder alone). Checked
# against the verb table's deed kinds at import, in `data/verbs.py::_check_doer_subject_kinds`; read by `queries/person_q.py::PAIRED_KINDS`
# and `epistemic.claim_subjects`.
DOER_SUBJECT_KINDS = roster("kinds_whose_subject_is_the_doer")
# B27.29: the deed kinds an Event that wrote nothing deposits ABOUT THE ACTOR, not about what the act named. Checked against the verb table's deed kinds at import, in `data/verbs.py::_check_actor_deed_kinds`; read by `epistemic.claim_subjects`.
ACTOR_DEED_KINDS = roster("kinds_about_the_actor")
GAVE_AWAY_KEY = "gave_away"       # FIELDWORK: what the fold writes on a telling that gave somebody away (`person_q.gives_away`), for WITNESS to name them by
# B27.03 (SC_C edit 2): the deed kinds a sentence's Event emits -- the claim's subject may be the one the deed was done TO. Checked against the verb table's deed kinds at import, in
# `data/verbs.py::_check_counterparty_kinds`; unioned into `queries/person_q.py::PAIRED_KINDS`.
COUNTERPARTY_KINDS = roster("counterparty_kinds")


def _load_strife_kinds(lists: dict) -> dict:
    """`rosters.yaml: strife_kinds.lists`, SHAPE-CHECKED: exactly the four lists, each a non-empty list of
    strings with no kind twice in it. Returns `{list name: frozenset}`. The checks that need the verb table
    (a kind in any list absent from `EVENT_KINDS`; a kind in two of opens, joins, never; a `concludes` kind
    outside opens and joins) are `data/verbs.py::_check_strife_kinds`, run at import where `EVENT_KINDS` is
    built: this module cannot import it (`data/verbs.py` imports this one). A function, so a test can plant
    a bad shape and watch it refuse (`04` §B.13 invariant 10, unknown keys rejected)."""
    names = roster("strife_kinds", ordered=True)   # the row's `values:`: the names of its lists
    if set(lists) != set(names):
        raise Unspecified(
            f"rosters.yaml `strife_kinds.lists` has keys {sorted(lists)}, not {sorted(names)}", "rosters.yaml -- strife_kinds",
            needs=f"exactly the lists {list(names)}: a missing one is a decision nobody made, an extra one is read by no one",
            law="04 §B.13 invariant 10 -- unknown keys are rejected at load, and an absent list is a refusal, never an empty set")
    out = {}
    for n in names:
        kinds = lists[n]
        if (not isinstance(kinds, list) or not kinds or not all(isinstance(k, str) for k in kinds)
                or len(set(kinds)) != len(kinds)):
            raise Unspecified(
                f"rosters.yaml `strife_kinds.lists.{n}` is not a non-empty list of distinct kind names", "rosters.yaml -- strife_kinds",
                needs="a non-empty list of Event kind names, each once",
                law="rosters.yaml's header -- an empty set makes every membership test silently false, so it REFUSES")
        out[n] = frozenset(kinds)
    return out


#: `{list name: frozenset of Event kinds}` for `opens`, `joins`, `never` and `concludes` (CR-75). Which kinds the
#: person reading may count as a strife move, and which may conclude a strand at that reading. Nothing in the
#: loop reads it yet; `data/verbs.py::_check_strife_kinds` holds it to `EVENT_KINDS` at import.
STRIFE_KINDS = _load_strife_kinds(roster_map("strife_kinds", "lists"))
#: B38.57: who rules (`standing`) and what is the matter with the realm (`condition`), the two closed sets an era reads, in roster order.
ERA_RULE_STANDINGS = roster("era_rule_standings", ordered=True)
ERA_CONDITIONS = roster("era_conditions", ordered=True)
#: B38.62: the linking rules of `Fixtures strand_links` (`queries/world_q.py::link_rule`), `all` first (the control).
STRAND_LINK_RULES = roster("strand_link_rules", ordered=True)
#: B38.75: the kinds of a portent `decision/sheet.py::portents` reads, in the order it lists them (`rosters.yaml: portent_kinds`).
PORTENT_KINDS = roster("portent_kinds", ordered=True)
#: The members `decision/sheet.py::portents` names, each checked against the roster at import (a member renamed in the data refuses here, never reads as another; the ERA_* shape below).
PORTENT_FAILING, PORTENT_DUE_LAPSING, PORTENT_ENEMY_PLACED, PORTENT_UNREST, PORTENT_GONE_QUIET = "failing", "due_lapsing", "enemy_placed", "unrest", "gone_quiet"
for _k in (PORTENT_FAILING, PORTENT_DUE_LAPSING, PORTENT_ENEMY_PLACED, PORTENT_UNREST, PORTENT_GONE_QUIET):
    require_member(_k, PORTENT_KINDS, f"portent kind {_k!r} is not in the roster", "B38.75", law="rosters.yaml -- portent_kinds")
del _k
#: The members the era code names, checked against the rosters at import (a member renamed in the data refuses here, never reads as another), and the one
#: standing a PERSON reads that the world does not: `unknown`, he has heard nothing of the seat (`person_q.era_known`; no roster member).
ERA_HELD, ERA_VACANT, ERA_CAPTIVE, ERA_TROUBLED, ERA_UNKNOWN = "held", "vacant", "captive", "troubled", "unknown"
for _s in (ERA_HELD, ERA_VACANT, ERA_CAPTIVE):
    require_member(_s, ERA_RULE_STANDINGS, f"era rule standing {_s!r} is not in the roster", "B38.57", law="rosters.yaml -- era_rule_standings")
require_member(ERA_TROUBLED, ERA_CONDITIONS, f"era condition {ERA_TROUBLED!r} is not in the roster", "B38.57", law="rosters.yaml -- era_conditions")
del _s


def _load_fabric_news(lists: dict) -> dict:
    """`rosters.yaml: fabric_news.lists`, SHAPE-CHECKED (`_load_strife_kinds`' shape, B12c.07): exactly the three lists (`lowers`, `raises`, `begun`), each a list of strings
    with no kind twice in it, and no kind in two lists (a kind that lowers and raises a fabric would be read by `fabric_known` as both). EMPTY IS ALLOWED, where the strife
    lists refuse it: `lowers: []` is the control arm (a person hears no fabric fall, so no `restore` forms), a decision and not an absent one. The check that needs the verb
    table (a kind absent from `EVENT_KINDS`) is `data/verbs.py::_check_fabric_news`. Returns `{list name: frozenset}`. A function, so a test can plant a bad shape."""
    names = roster("fabric_news", ordered=True)
    if set(lists) != set(names):
        raise Unspecified(
            f"rosters.yaml `fabric_news.lists` has keys {sorted(lists)}, not {sorted(names)}", "rosters.yaml -- fabric_news",
            needs=f"exactly the lists {list(names)}: a missing one is a decision nobody made, an extra one is read by no one",
            law="04 §B.13 invariant 10 -- unknown keys are rejected at load, and an absent list is a refusal, never an empty set")
    out = {}
    for n in names:
        kinds = lists[n]
        if not isinstance(kinds, list) or not all(isinstance(k, str) for k in kinds) or len(set(kinds)) != len(kinds):
            raise Unspecified(
                f"rosters.yaml `fabric_news.lists.{n}` is not a list of distinct kind names", "rosters.yaml -- fabric_news",
                needs="a list of Event kind names, each once (empty is the control arm)",
                law="rosters.yaml's header -- a roster's shape is checked at load")
        out[n] = frozenset(kinds)
    twice = sorted(k for k in set().union(*out.values()) if sum(k in v for v in out.values()) > 1)
    if twice:
        raise Unspecified(
            f"rosters.yaml `fabric_news` places {twice} in more than one list", "rosters.yaml -- fabric_news",
            needs="move each kind to the one list it belongs in",
            law="one decision per kind: a kind that lowers and raises a fabric has no reading")
    return out


#: `{list name: frozenset of Event kinds}` for `lowers`, `raises` and `begun` (B12c.07): which kinds tell a person a fabric fell, rose or was begun.
#: Read by `queries/world_q.py::fabric_known`; `data/verbs.py::_check_fabric_news` holds it to `EVENT_KINDS` at import.
FABRIC_NEWS = _load_fabric_news(roster_map("fabric_news", "lists"))
# `W-E`. THE THREE BANDS PERSONAL COMBAT CAN DISTINGUISH, and HOW MUCH BODY A WOUND COSTS. Bound
# here with every other roster rather than beside their reader in the S39 block below, because
# that is where an absent roster's refusal is guaranteed to fire (`TITLE_DOMAINS`' lesson, above).
# ⚠ `ordered=True` AND UNPACKED POSITIONALLY: the order is SEVERITY, worst first, and the roster's
# own note says so. These are NOT the ladder's four bands -- combat is exempt from the ladder by
# Jordan's 2026-09-03 ruling, and `degree_of`'s margin branch calls the tree's owner for those.
COMBAT_BANDS = roster("combat_degree_bands", ordered=True)
FELLED, WOUNDED, UNTOUCHED = COMBAT_BANDS
# `H-98` (plan position `8`). THE QUANTITIES THE SEAM LIFTS OFF THE ENGINE'S `WoundTracker`, and the
# EDGES between the bands above, over those quantities. Both are rosters.yaml rows; the loader
# below refuses an edge that is not about a lifted quantity AT IMPORT, here, where every roster's
# absence is guaranteed to fire (`TITLE_DOMAINS`' lesson, above).
WOUND_QUANTITIES = roster("wound_quantities", ordered=True)
# CP-T03-05 (`H-251`): the four endings `seam/wrappers/combat.py::fight_estimate` shares out, in `odds_of`'s order.
ESTIMATE_OUTCOMES = roster("estimate_outcomes", ordered=True)
# CP-T03-02: how each party's fight ended, as `Event.ending` carries it (`loop/effects_combat.py::fight_ending`).
ENDING_FELLED, ENDING_YIELDED, ENDING_UNDECIDED, ENDING_PREVAILED, ENDING_LEFT_FOR_DEAD, ENDING_SPARED = roster("fight_endings", ordered=True)
# B15.06 (`HAP_A` edit 3): the causes `queries/world_q.py::mortal_terms` answers for; a cause outside it is refused here, once.
MORTAL_CAUSES = roster("mortal_causes", ordered=True)


def require_mortal_cause(cause) -> None:
    """THE REFUSAL OF A CAUSE OUTSIDE `mortal_causes`, for `world_q.mortal_terms` and any later caller of the draw."""
    require_member(
        cause, MORTAL_CAUSES, f"mortal cause {cause!r} is not a member of `mortal_causes`", "rosters.yaml -- mortal_causes",
        law="HAP_A edit 3 -- one owner of how hard a body is to kill, over a CLOSED set of causes; a cause it does not name has "
            "no obstacle, and answering one would be a number nobody declared")


# SC-P1 (B05.18): the keys of a margin provider's `Event.ending` tuple, in order (`loop/resolve.py::_fold`).
MARGIN_ENDING = roster("margin_endings", ordered=True)
# B24p.20 (V2 p2 §C.1; p4 §L 20): the five bands of a beat's mood in order from the lowest, and the stance of a yield that decided.
ENDING_HEAD, ENDING_BEAT, ENDING_SITTING, ENDING_VERDICT, ENDING_CARD, ENDING_EXCHANGE, ENDING_BENCH = roster("proceeding_endings", ordered=True)   # B24p.20, .22, B24.14, B24.29: the tags of a proceeding's `Event.ending`
# B24p.22: the kinds of claim a sitting leaves with those who saw it (`rosters.yaml: sitting_claims`), each kind's predicate `<stem>:<kind>`; and the four
# effects a move may have (`proceeding_effects`: the four of the speech, then B24.03's five of the hearing), so a witness reads a beat's move by
# its effect and never by its id.
SITTING_CLAIMS = roster("sitting_claims", ordered=True)
_SITTING_CLAIM = roster_map("sitting_claims", "claim")
SITTING_PREDICATES = {kind: f"{_SITTING_CLAIM['predicate']}:{kind}" for kind in SITTING_CLAIMS}
SITTING_SOURCE = _SITTING_CLAIM["source"]
if SITTING_SOURCE not in CLAIM_SOURCES:
    raise Unspecified(f"`sitting_claims` has `claim.source: {SITTING_SOURCE!r}`", "rosters.yaml -- sitting_claims", needs="a `claim_sources` member",
                      law="V2 p2 §J -- a claim is held by one of the ways a person comes to hold one")
EFFECT_TRACK, EFFECT_STRIKE, EFFECT_YIELD, EFFECT_NONE, *_HEARING_EFFECTS = roster("proceeding_effects", ordered=True)
EFFECT_ADJOURN = "adjourn"          # B24.38: the bench's move that holds the stage to the next sitting; a member of the closed set above, refused below if the roster loses it
if EFFECT_ADJOURN not in _HEARING_EFFECTS:
    raise Unspecified(f"`proceeding_effects` holds no {EFFECT_ADJOURN!r}", "rosters.yaml -- proceeding_effects", needs="an `adjourn` member",
                      law="B24.38 -- a sitting's ending is read by the effect of its last move")
*STANCE_BANDS, STANCE_DECIDED = roster("stance_bands", ordered=True)
# B05 close: the levels a verb row's `difficulty:` and an arrangement row's `standard:` name, and `Fixtures.difficulty_ob` sizes; bound once.
DIFFICULTY_LEVELS = roster("difficulty_levels", ordered=True)


def check_edge_above(above, quantities, what: str, where: str) -> None:
    """THE ONE GRAMMAR OF AN EDGE'S THRESHOLD: a non-negative count, or the NAME of a quantity.

    Read by `load_combat_band_edges` for the authored edges and by `seam/ladder.py::party_degree`
    for the swept `Fixtures.combat_wounded_above`, so the data and the injected value cannot come to
    disagree about what a threshold may be (§8). `bool` is an `int` in Python and `above: true` is
    a typo for a count, so it is refused by name rather than read as 1."""
    if isinstance(above, bool) or not (
            (isinstance(above, int) and above >= 0) or above in quantities):
        raise Unspecified(
            f"{what}: `above` is {above!r}", where,
            needs=f"a count >= 0, or one of the lifted quantities {list(quantities)}",
            law="H-98 -- an edge is a quantity compared with a count or with another quantity the "
                "tracker returns; anything else is a third kind of thing nobody ruled on")


def load_combat_band_edges(row, bands, quantities) -> tuple:
    """`combat_band_edges`, VALIDATED, as `((band, quantity, above), ...)` in the bands' own order.

    ⚠ ONE EDGE PER BAND EXCEPT THE LAST, AND THE LAST IS THE RESIDUAL -- what is left once every
    earlier edge failed (`combat_degree_bands`' order is SEVERITY, worst first, so the first edge
    that holds is the band). Every refusal is a way the old two literals could not drift and a
    data row can: an edge on a quantity the tracker does not return (the instruction's own
    falsifier), an edge on a band the roster does not carry, a band with no edge, an edge on the
    residual, a `keyed_on` that does not name the roster `bands` came from, an unreadable
    threshold. ID-12 -- at load, not at the first act that would have hit it. Pure over its
    arguments so a test can hand it a bad row and watch it refuse."""
    where = "rosters.yaml: combat_band_edges"
    if not isinstance(row, dict):
        raise Unspecified(
            "roster 'combat_band_edges' is not in rosters.yaml", "rosters.yaml",
            needs="add the row to the data file; do not inline the edge in a body",
            law="Jordan 2026-09-02 -- definitions are not hardcoded. An absent row REFUSES; "
                "falling back to the old literal would be the second copy this row replaced")
    keyed = row.get("keyed_on")
    if not isinstance(keyed, str) or tuple(roster(keyed, ordered=True)) != tuple(bands):
        raise Forbidden(
            f"combat_band_edges.keyed_on is {keyed!r}, which is not the roster the bands came from",
            where, needs="`keyed_on: combat_degree_bands`",
            law="H-98 -- the edges are keyed on the bands; keyed on anything else they would "
                "grade a scene into tokens `verb_table.yaml` does not write on")
    edges = row.get("edges")
    if not isinstance(edges, dict) or not edges:
        raise Unspecified(
            "combat_band_edges has no `edges:` mapping, or it is empty", where,
            needs="one `{quantity, above}` per band but the last",
            law="rosters.yaml's header -- an empty mapping makes every lookup silently answer "
                "the residual band, i.e. everyone Untouched")
    stray = [b for b in edges if b not in bands]
    if stray:
        raise Forbidden(
            f"combat_band_edges names band(s) combat_degree_bands does not carry: {stray}", where,
            needs=f"keys from {list(bands)}",
            law="H-98 -- an edge keyed past its own roster grades into a band nobody declared")
    if bands[-1] in edges:
        raise Forbidden(
            f"combat_band_edges carries an edge on {bands[-1]!r}, the residual band", where,
            needs="delete it -- the last band is what is left when every earlier edge failed",
            law="H-98 -- an edge on the residual would have to be tested after nothing")
    out = []
    for band in bands[:-1]:
        e = edges.get(band)
        if not isinstance(e, dict) or set(e) != {"quantity", "above"}:
            raise Unspecified(
                f"combat_band_edges has no well-formed edge for {band!r}: {e!r}", where,
                needs="`{quantity: <wound_quantities member>, above: <count or member>}`",
                law="H-98 -- a band with no edge is unreachable, and an unreachable band is a "
                    "definition that was never graded")
        if e["quantity"] not in quantities:
            raise Forbidden(
                f"combat_band_edges[{band}] is an edge on {e['quantity']!r}, which the tracker "
                f"does not return", where, needs=f"a quantity from {list(quantities)}",
                law="H-98 -- an edge reads the engine's own WoundTracker fields; one the seam "
                    "does not lift would be read off nothing")
        check_edge_above(e["above"], quantities, f"combat_band_edges[{band}]", where)
        out.append((band, e["quantity"], e["above"]))
    return tuple(out)


COMBAT_EDGES = load_combat_band_edges(
    _ROSTERS.get("combat_band_edges"), COMBAT_BANDS, WOUND_QUANTITIES)
WOUND_HARM_MODELS = roster("wound_harm_models")
BODY_MARK_MODELS = roster("body_mark_models")     # v11 CP-T03-07 (`H-258`): `_eff_kill`'s mark
# M4 (`ED-IN-0279` clause (a)). `field_degree_bands`' own note: ordered and unpacked the same way,
# `Declared` first because ENCOUNTER's declaration fold writes it at RESOLVE, before anything has
# fought. `FIELD_CASUALTY_MODELS`/`MARCH_TARGET_KINDS` bound here for `TITLE_DOMAINS`' reason: an
# unbound roster is the one whose absence goes unnoticed.
FIELD_BANDS = roster("field_degree_bands", ordered=True)
DECLARED, WON, LOST, UNOPPOSED, INVESTED, DRAWN = FIELD_BANDS     # CP-T04-06 appends `Invested`, B17.01 `Drawn`: the positions before them do not move
FIELD_CASUALTY_MODELS = roster("field_casualty_models")
FIELD_WINNER_CASUALTY_ARMS = roster("field_winner_casualty_arms")     # CR-24 (`H-360`)
FIELD_AFTERMATHS = roster("field_aftermaths")     # B20.14 (SCN section G)
MARCH_TARGET_KINDS = roster("march_target_kinds")
#: B23.12 (IS-B3-FA-04 (1); A-74, A-103): the occasions a march is formed on, in the order they are asked. ORDERED: the first that holds names the occasion.
#: What each member means is `queries/world_q.py::MARCH_OCCASION_READERS`, which refuses an unknown member at import.
MARCH_OCCASIONS = roster("march_occasions", ordered=True)
CROSSING_PRICE = roster_map("crossing_price", "values")      # ED-SE-0127: what crossing another ruler's land without leave takes from a march's worth
if set(CROSSING_PRICE) != {"land", "capital"} or not 0 < CROSSING_PRICE["land"] < CROSSING_PRICE["capital"]:
    raise Unspecified(f"`crossing_price` is {CROSSING_PRICE}", "rosters.yaml -- crossing_price", needs="`land` and `capital`, the capital the dearer", law="ED-SE-0125 -- a crossing is a small wrong, a capital's a grave one")
#: v12 B21b.13 (CR-91 (1), A-103): the grounds a claim to a territory may be uttered on, in the order they are asked. ORDERED: the first that
#: holds is the claim's ground. What each member means is `queries/world_q.py::CASUS_GROUND_READERS`, which refuses an unknown member at import.
CASUS_GROUNDS = roster("casus_grounds", ordered=True)
# CP-T04-06 (`besiege`): HOW A `march` MEETS AN OPPOSING SIDE, a payload key (`MARCH_POSTURE_KEY`) the act declares and the
# mass-battle provider reads. Ordered, because `choice_sourced` fans the Candidates in this order; shipped `[storm]`. The two
# NAMES are the posture's semantics (a storm fights, a besiege wears the walls and fights nothing) and are what the roster
# may carry: refused at import for a member that is neither, or for a roster without `storm`, the default an act with no
# posture is read under.
MARCH_POSTURES = roster("march_postures", ordered=True)
MARCH_POSTURE_KEY = "posture"
# B12b.19 (`07_SE_arc_needs` (b); A-56): THE SHARE OF THE GIVING RUNG'S STOCK A STORE MOVE TAKES, per-mille, a payload key (`AMOUNT_SHARE_KEY`) `requisition`
# carries as a choice (v19 LEVY: `transfer` no longer). Ordered, because `choice_sourced` fans the Candidates in this order; shipped a quarter, a half or all (`["250", "500", "1000"]`). Spelt as strings (a closed
# roster's members are names); `decision/options.py::_amount_of_share` reads each as an integer per-mille. Refused at import for a member that is no whole number of
# per-mille in 1..1000 (a share of nothing, or of more than the stock, is no choice of a share).
AMOUNT_SHARES = roster("amount_shares", ordered=True)
AMOUNT_SHARE_KEY = "amount_share"
if not AMOUNT_SHARES or any(not (isinstance(s, str) and s.isdigit() and 1 <= int(s) <= 1000) for s in AMOUNT_SHARES):      # [canonical: engine/season/rosters.yaml §amount_shares, per-mille: 1000 is the whole stock]
    raise Unspecified(
        f"`amount_shares` is {list(AMOUNT_SHARES)!r}", "rosters.yaml -- amount_shares",
        needs="a non-empty roster of strings, each a whole number of per-mille from 1 to 1000",
        law="B12b.19 -- a share is a part of a stock handed over (A-56); a member no arithmetic can apply would be a choice nothing performs")
# B26.01 (`19_LACUNA_questioning_has_an_approach_and_a_cost`; A-25): HOW HARD A QUESTIONER PRESSES, a payload key (`QUESTIONING_KEY`) `interrogate` carries as a choice.
# Ordered, because `choice_sourced` fans the Candidates in this order; exactly `calm` (the default and the control: no level) and `press`. Refused at import for any other roster.
QUESTIONING_LEVELS = roster("questioning_levels", ordered=True)
QUESTIONING_KEY = "questioning"
CALM, PRESS = "calm", "press"
if tuple(QUESTIONING_LEVELS) != (CALM, PRESS):
    raise Unspecified(
        f"`questioning_levels` is {list(QUESTIONING_LEVELS)!r}", "rosters.yaml -- questioning_levels",
        needs=f"exactly [{CALM}, {PRESS}], in that order",
        law="B26.01 -- the two names are the approach's semantics (a press brings a level and costs regard; a calm brings neither) and the first is the default")

#: B26.01 (R-19-10): the predicate of the one claim a questioned man holds of being asked, `(questioner, questioned_about, <the question's subject>)` (`loop/witness.py`); a `person_predicates` member.
QUESTIONED_ABOUT = "questioned_about"
#: FIELDWORK (ED-FI-0061): what somebody who asked noticed of the answer, `(the matter, <one of these>, whoever answered)`: that they were uneasy, or that it does not fit. Each is one's own impression and is told to nobody.
UNEASY, MISFIT = HINTS = ("uneasy", "misfit")
HINT_KEY = "hints"       # the same, on the act that asked
if not set(HINTS) <= set(PERSON_PREDICATES):
    raise Unspecified(f"`person_predicates` {list(PERSON_PREDICATES)!r} lacks one of {HINTS!r}", "rosters.yaml -- person_predicates", needs="both among the members", law="ED-FI-0061")
if QUESTIONED_ABOUT not in PERSON_PREDICATES:
    raise Unspecified(f"`person_predicates` {list(PERSON_PREDICATES)!r} lacks {QUESTIONED_ABOUT!r}", "rosters.yaml -- person_predicates",
                      needs=f"{QUESTIONED_ABOUT!r} among the members", law="B26.01 -- the deposit's predicate is the roster's, as every claim's vocabulary is")


#: FIELDWORK: the occasions that are cause to ride to somebody in another town (`world_q.worth_the_road`), each a row of `occasion_answers` that a call on them answers.
WORTH_A_RIDE = roster("worth_a_ride")


def pressed(payload) -> bool:
    """WHETHER AN ACT'S PAYLOAD CARRIES `questioning: press` -- the one reader of the key, for the `approach` source, the regard cost and the questioned man's own read."""
    return isinstance(payload, dict) and payload.get(QUESTIONING_KEY) == PRESS


# B15.08 (PHY_A A3): THE PAYLOAD KEY A VIOLENCE DECLINE SETS -- the context of violence that admitted a `fight`'s subject
# (`decision/options.py::opening_set`), read by `seam/wrappers/combat.py::combat_input` for the terms (`rosters.yaml:
# context_terms`). Its range is the names of `options.py::VIOLENCE_CONTEXT_READERS` (`data/` imports no `decision/`, so
# the registry stays there). Not `choice_sourced`: the decline sets it, the chooser does not choose it, so it is in
# neither `CHOICE_RANGES` nor `CHOICE_CARRIER`, and no roster names it.
CONTEXT_KEY = "context"
# B37.14's band table (`HAP_C`, Partial: "he reaches him and is seen coming: the target fights at no disadvantage"): THE PAYLOAD KEY
# THE ACCESS DRAW SETS on an act whose draw landed Partial (`loop/encounter.py::_access`), read by `seam/wrappers/combat.py::seen_coming`
# into `combat_input`, where it withholds the opener's edge as `expected_by` does. Set by the engine, never chosen, like `CONTEXT_KEY`.
SEEN_COMING_KEY = "seen_coming"
# B37.12/B37.14 (`HAP_C` edits 4, 8b): THE TWO RESULT KEYS THE FORMED `capture`'s synthetic result carries (`loop/encounter.py::_access`, the
# writer), each read once in `loop/effects_combat.py`: `STOPPED_KEY` names the man the access draw stopped (`_stopped`, which `_eff_capture`'s
# licence and the fold's `detention` basis ask); `SURRENDER_KEY` the yield a scene's result carries (`_yielder`; a fought scene's is the combat
# wrapper's `surrender` field, `queries/inputs.py::CombatOutcome.surrender`, lifted by that name).
STOPPED_KEY = "stopped"
SURRENDER_KEY = "surrender"
STORM = "storm"
BESIEGE = "besiege"
if STORM not in MARCH_POSTURES or not set(MARCH_POSTURES) <= {STORM, BESIEGE}:
    raise Unspecified(
        f"`march_postures` is {list(MARCH_POSTURES)!r}", "rosters.yaml -- march_postures",
        needs=f"a roster holding {STORM!r} (the default) and at most {BESIEGE!r} beside it",
        law="CP-T04-06 -- a posture is a way of meeting the opposing side that code reads; a name no code reads would "
            "be a posture nothing performs")
# B24p.24 (V2 p2 §H): HOW HARD AN ARRANGER RIGS THE FORUM, a payload key (`RIG_KEY`) `open_case` and `convene` declare; the closed set is the
# roster's, `0` first (no rig) and the levels above it the ones a chooser may offer. Refused at import for a roster that does not open on `0`.
RIG_LEVELS = roster("rig_levels", ordered=True)
RIG_KEY = "rig"
if RIG_LEVELS[0] != 0 or list(RIG_LEVELS) != sorted(RIG_LEVELS):
    raise Unspecified(
        f"`rig_levels` is {list(RIG_LEVELS)!r}", "rosters.yaml -- rig_levels", needs="`0` first, then the levels in ascending order",
        law="V2 p2 §H -- `rig` is the arranger's choice from none to full; a roster that does not open on none has no act that carries none")
SUBTREE_OCCUPATION_KINDS = roster("subtree_occupation_kinds")
RAZE_TARGET_KINDS = roster("raze_target_kinds")
ARRIVAL_ONLY_KINDS = roster("arrival_only_kinds")
#: B12b.04: the verbs whose act is a person's journey over the road to the place it names (`queries/world_q.py::_bound_for`). `march` is not in it (`march_postures` own an army's march).
JOURNEY_VERBS = roster("journey_verbs")
#: WOUNDS: what a person near death does not do, beside a journey (`decision/options.py::opening_set`).
BED_VERBS = roster("bed_verbs")
#: FORGERY: the operand a forged paper carries of the person it is to be handed to (`decision/options.py` forms it, `decision/choose.py::pack_scenes` hands it over).
SHOWN_KEY = "show"
#: WOUNDS: what takes a body, which a person near death does not do (`bed_verbs`' note; a prisoner is not bound by it).
SICKBED_VERBS = roster("sickbed_verbs")
#: B03.68 (`09_WR_threadwork_module` edit 3): THE THREAD OPERATIONS -- the closed set of the names of the workings a
#: practitioner attempts on the thread (leap, weave, pull, past_pull, lock, dissolve, mend). A thread operation is
#: one named working, as an operation is one task performed. `data/verbs.py`'s verb loader refuses a row whose
#: `operation:` column names a value outside this set; no shipped row names one yet (the thread rows are B35's).
THREAD_OPERATIONS = roster("thread_operations")
# ⚠ BOUND AT IMPORT LIKE THE OTHERS, AND THAT IS THE POINT: an unbound roster is the one whose
# absence goes unnoticed. An empty mapping would make every post a non-title: `Office` would
# stop refusing a title in a body and `build_realm` would seat no titled office.
# ⚠⚠ `titles.domains` is world-gen DATA in `engine/season/offices.yaml` (Layer 1
# `04_CODE_ARCHITECTURE.md` §B.7/§E.1; r2 `05_LEDGER_AND_BUILD.md` RULED (c)) -- read
# `_load_offices`'s docstring for the refusal shape.
TITLE_DOMAINS = dict(_OFFICES_DOC["titles"]["domains"])
RULERS_GROUND = roster("rulers_ground")      # ED-SC-0110
for _r in RULERS_GROUND:
    require_member(_r, RUNG_KINDS, "rulers_ground", "rung_kinds", "ED-SC-0110 -- a ruler is known by the ground their title governs")

# ⚠ THE OFFICE'S THREE CANON AXES -- `H-99`, and they are BOUND AT IMPORT for the reason the
# comment above gives: an unbound roster is the one whose absence goes unnoticed. Jordan asked
# *"does the office schema include faction belonging, scale of office, type of office, etc?"* and
# it did not. `FACTIONS` is the belonging, `BODY_FACTION`/`BODY_FUNCTION` the type. SCALE is
# deliberately not here -- an office's scale is the RUNG it is seated at, which `Office.seat`
# already carries; a body does not fix a rung.
#
# ⚠ SOURCED UNDER THE 2026-09-02 PRECEDENCE RULING, WHICH `rosters.yaml`'s header states in full:
# `systems/world/` is CANON for identity/names/organizations, `systems/factions/` near-canon only
# where it concerns a faction's identity AND world is silent, `research/` reference. The first
# version of these rosters was sourced from the near-canon tier and carried a name that tier
# itself calls *"institutional infrastructure, not a faction"*.
FACTIONS = roster("factions")

#: `{proposition id: faction name}`. Derived from the roster, so it cannot disagree with it, and
#: it is the direction `leaders()` needs: a caller holds `fac_valorsmark` and wants `Valorsmark`.
FACTION_BY_PROP = {faction_prop_id(f): f for f in FACTIONS}
#: `{faction name: office id}` -- the seat whose live holder heads the faction (`faction_q.head`; CR-86). A faction
#: absent here has no head seat authored and `head` answers `None` for it.
HEAD_SEAT = roster_map("factions", "head_seat")
CARDS_DEALT = roster_map("card_families", "dealt")      # ED-FA-0171: how many cards of a family the world's making deals, where it is not one
for _hf, _hs in HEAD_SEAT.items():
    require_member(_hf, FACTIONS, f"`factions.head_seat` names {_hf!r}, which is not a faction",
                   "rosters.yaml -- factions", law="CR-86 -- a head seat belongs to a faction the roster names",
                   needs="key `head_seat:` by a `token_class: faction` name")
    require_member(_hs, SEAT_ROW_BY_ID, f"`factions.head_seat` names the seat {_hs!r}, which no row of offices.yaml authors",
                   "rosters.yaml -- factions", law="CR-86 -- a head seat is an `offices.yaml` seat",
                   needs="a seat id from `offices.yaml: seats`")


def one_bench(a: str, b: str) -> bool:
    """DO TWO POSTS JUDGE TOGETHER: two seats of one place that each grant `determine`. Nobody is named to a second seat on one bench. A founded post has no row and sits on none."""
    rows = [SEAT_ROW_BY_ID.get(x) or {} for x in (a, b)]
    return a != b and all("determine" in (r.get("remit_acts") or ()) for r in rows) and rows[0].get("rung") == rows[1].get("rung")


def held_by_right(seat: str) -> bool:
    """IS `seat` NOBODY'S TO GIVE: a house's own head, or one that is inherited."""
    return seat in HEAD_SEATS or (SEAT_ROW_BY_ID.get(seat) or {}).get("conferral") == "inheritance"


def seat_rank(seat: str) -> int:
    """A SEAT'S RANK: the index in the ordered `rung_kinds` roster of its `offices.yaml` row's `rung:` kind (`person` 0 .. `realm`), the reading
    `seam/wrappers/sigma.py::_rung_rank` makes World-side, here off the static row so a person-side reader holds no World. 0 for a seat with no
    row (an unrostered or founded seat: a limit, stated). Never the seat's `modifier:` (A-12: it helps a roll and gates nothing)."""
    rung = (SEAT_ROW_BY_ID.get(seat) or {}).get("rung")
    kind = next(iter(rung), None) if isinstance(rung, dict) else None
    return RUNG_KINDS.index(kind) if kind in RUNG_KINDS else 0


def _sovereign_faction() -> Optional[str]:
    """v12 B21d.06 (CR-91's "the sovereign's faction", the target of a vassal's war and the theocratic one): the faction whose head seat stands HIGHEST --
    the one `HEAD_SEAT` row whose seat's `seat_rank` is greatest, by name -- or `None` where two tie (no one sovereign). Read off the static rows."""
    ranks = {f: seat_rank(s) for f, s in HEAD_SEAT.items()}
    top = [f for f, r in ranks.items() if r == max(ranks.values(), default=None)]
    return top[0] if len(top) == 1 else None


#: v12 B21d.06: THE SOVEREIGN'S FACTION, by name (`_sovereign_faction`); `world_q.faction_prop_id` gives its creed.
SOVEREIGN_FACTION = _sovereign_faction()
#: THE HEAD SEATS, the realm's FIRST (the sovereign faction's, `world_q.realm_head_seat`'s fallback), then the others sorted: the one tuple a View's `head_seats` carries, in the order
#: `person_q.era_seat` reads it (the first seat he holds a `held_by` claim on), so a person who believes a Church seat and the throne held reads the realm's head, as the world's own era does. [ASSUMPTION: a person who has heard only of another faction's head seat reads that holder as the era, standing `held` (B38.58's `era_known` contract; narrowing to the realm seat alone would read `unknown` there): kept as built, tagged.]
HEAD_SEATS = tuple(dict.fromkeys((*([HEAD_SEAT[SOVEREIGN_FACTION]] if SOVEREIGN_FACTION in HEAD_SEAT else []), *sorted(set(HEAD_SEAT.values())))))
def _post_rule(seat: Optional[str]) -> dict:
    return _OFFICES_DOC["posts"].get((SEAT_ROW_BY_ID.get(seat) or {}).get("post"), {})      # by the row's post: a seat the world builds may carry another name


def _seats_of(posts) -> frozenset:
    return frozenset(s for s, row in SEAT_ROW_BY_ID.items() if row.get("post") in posts)


def filled_from(seat: Optional[str]) -> Optional[str]:
    """WHOM THE POST OF `seat` IS FILLED FROM (`offices.yaml: posts`, `from:`), `None` where it has no rule of its own."""
    return _post_rule(seat).get("from")


def given_by(seat: Optional[str]) -> Optional[frozenset]:
    """THE SEATS WHOSE HOLDERS NAME SOMEBODY TO THE POST OF `seat`, AND NOBODY ELSE DOES (`offices.yaml: posts`, `given_by:`), none where it is given by voices; `None` where it has no rule of its own."""
    givers = _post_rule(seat).get("given_by")
    return None if givers is None else _seats_of(()) if isinstance(givers, dict) else _seats_of(givers)


def chosen_by(seat: Optional[str]) -> frozenset:
    """THE SEATS WHOSE HOLDERS CHOOSE WHO HAS THE POST OF `seat`, BY THEIR VOICES (`offices.yaml: posts`, `given_by: {voices:}`); empty where nobody does."""
    givers = _post_rule(seat).get("given_by")
    return _seats_of(givers["voices"]) if isinstance(givers, dict) else frozenset()


if _odd := sorted(s for s in SEAT_ROW_BY_ID if chosen_by(s) and s not in HEAD_SEATS):
    raise Unspecified(f"the posts of {_odd} are given by `voices:` and head no house", "offices.yaml -- posts", needs="`voices:` on the post of a house's head alone", law="ED-FA-0182 -- the calendar calls the electors of a head's seat and of no other")
#: a calling -> (its faction, the person ids written as of it) (`offices.yaml: callings`)
CALLINGS = {name: (row["faction"], frozenset(f"p_{slug(c)}" for c in row["written"])) for name, row in _OFFICES_DOC["callings"].items()}
#: the seats that name people to the posts that say so and to no other (`offices.yaml: posts`): the givers of a post who head no house, as a cardinal names priests
NAMES_A_POST = frozenset(g for s in SEAT_ROW_BY_ID for g in given_by(s) or ()) - set(HEAD_SEATS)


def _load_site_owner() -> dict:
    """B11F1.01 (CR-106 (b)): `{site kind: faction Proposition id | None}`, one entry per `site_kinds` member, from `rosters.yaml: tables.site_owner`. A non-null cell
    names a `factions` member (the `HEAD_SEAT` precedent: refused at load, `require_member`), and is read as that faction's Proposition id (`faction_prop_id`), the
    shape `holder_faction_of` answers in, so `faction_q.owner_of` returns one kind of value from either source. A kind the table does not list reads `default_cell` (null:
    owned through its rung). A key that is no `site_kinds` member is refused."""
    where = "rosters.yaml -- tables.site_owner"
    t = _TABLES.get("site_owner")
    if not isinstance(t, dict) or not isinstance(t.get("cells"), dict):
        raise Unspecified("`tables.site_owner` is absent or has no `cells:` mapping", where,
                          needs="a `site_owner:` table with `default_cell: null` and a `cells:` mapping (`{}` for none)",
                          law="CR-106 (b) -- WHO OWNS A SITE is its kind's cell, and an absent table cannot be read as `owned through the rung` for every kind")
    kinds, cells, default = roster("site_kinds"), t["cells"], t.get("default_cell")
    out = {k: default for k in kinds}
    for k, v in cells.items():
        require_member(k, kinds, f"`site_owner` keys {k!r}, which is not a site kind", where,
                       law="CR-106 (b) -- the table is keyed on `site_kinds`", needs="a `site_kinds` member")
        if v is not None:
            require_member(v, FACTIONS, f"`site_owner[{k}]` names {v!r}, which is not a faction", where,
                           law="CR-106 (b) -- a non-null owner is a `factions` member", needs="a `token_class: faction` name, or null")
            v = faction_prop_id(v)
        out[k] = v
    return out


#: `{site kind: owning faction Proposition id | None}`. `faction_q.owner_of` is its one reader (CR-106 (c)).
SITE_OWNER = _load_site_owner()
#: `{faction name: [faction names]}` -- B21.63 (`16_PESSIMIST_FA_B` edit 3): the EXCEPTIONS to the default below, and the only data the
#: rule carries (`04` PART D 27a: a proper noun in the content layer is a declaration, never a rule). Shipped empty.
COMPATIBLE_WITH = roster_map("factions", "compatible_with")
for _name in {n for _cf, _others in COMPATIBLE_WITH.items() for n in (_cf, *(_others or ()))}:
    require_member(_name, FACTIONS, f"`factions.compatible_with` names {_name!r}, which is not a faction",
                   "rosters.yaml -- factions", law="B21.63 -- a compatibility exception pairs two factions the roster names",
                   needs="a `token_class: faction` name, as key and in each list")


def _check_creed(creed: dict) -> None:
    if not {"mood", "predicate"} <= set(creed) or not set(creed) <= {"mood", "predicate", "poles"} \
            or not all(isinstance(creed[k], str) and creed[k] for k in ("mood", "predicate")):
        raise Unspecified(
            f"rosters.yaml `factions.creed` is {creed!r}, not a non-empty `mood` and `predicate` and at most a `poles`", "rosters.yaml -- factions",
            needs="`creed: {mood: <a Proposition mood>, predicate: <the creed predicate>[, poles: {<faction>: {<affiliation>: -1 | 1}}]}` and no other key",
            law="B21b.05 (IN-30) -- a creed Proposition is identified by its mood and predicate; B38.14 adds the optional `poles`; any other key would be read by nothing")
    if not isinstance(creed.get("poles", {}), dict):
        raise Unspecified(f"rosters.yaml `factions.creed.poles` is {creed['poles']!r}, not a mapping", "rosters.yaml -- factions",
                          needs="`poles: {<faction>: {<affiliation>: -1 | 1}}`", law="B38.14 -- a creed's poles are keyed by the faction that holds them")
    for _cf, _cpoles in (creed.get("poles") or {}).items():
        require_member(_cf, FACTIONS, f"`factions.creed.poles` names {_cf!r}, which is not a faction", "rosters.yaml -- factions",
                       law="B38.14 -- a creed's poles belong to a faction the roster names", needs="key `poles:` by a `token_class: faction` name")
        if not isinstance(_cpoles, dict):
            raise Unspecified(f"`factions.creed.poles.{_cf}` is {_cpoles!r}, not a mapping", "rosters.yaml -- factions",
                              needs="`{<affiliation>: -1 | 1}`", law="B38.14 -- a creed pole is an affiliation and a side")
        for _ca, _cs in _cpoles.items():
            require_member(_ca, AFFILIATIONS, f"`factions.creed.poles.{_cf}` names {_ca!r}, which is not an affiliation", "rosters.yaml -- factions",
                           law="B38.14 -- a creed pole is an `affiliations` member", needs="an `affiliations` roster member")
            if isinstance(_cs, bool) or _cs not in (-1, 1):
                raise Unspecified(f"`factions.creed.poles.{_cf}.{_ca}` is {_cs!r}, not -1 or 1", "rosters.yaml -- factions",
                                  needs="`-1` or `1`", law="B38.14 -- a creed pole's side is a sign only, as the `affiliation_engagement` cells' own")


#: `{mood, predicate[, poles]}` -- B21b.05 (IN-30): the shape of a creed Proposition (`rosters.yaml: factions.creed`). The realm builder mints
#: each rostered faction's creed in it; `queries/world_q.py::faction_props` reads every Proposition of this shape as a faction. B38.14 (`20_NARRATIVE_D`
#: edit 1): the optional `poles: {<faction>: {<affiliation>: -1 | 1}}` names the affiliation poles a faction's creed stands on (sign only, the
#: `affiliation_engagement` cells' own rule); `queries/world_q.py::engaged_poles` joins them to the goal pairs. No faction need carry one.
FACTION_CREED = roster_map("factions", "creed")
_check_creed(FACTION_CREED)


def is_faction_proposition(pid: str, prop=None) -> bool:
    """IS `pid` A FACTION? (B21b.05, IN-30; the test moved here at B21c.02 so `state/gate.py`, which may not import `queries/`, asks the same
    one.) A rostered faction id (`FACTION_BY_PROP`), or -- `prop` being the world's Proposition under `pid`, or `None` -- one of the creed
    shape (`FACTION_CREED`): an EMERGED faction. `queries/world_q.py::faction_props` is this test over the world's Propositions."""
    return pid in FACTION_BY_PROP or (prop is not None and prop.mood == FACTION_CREED["mood"]
                                      and prop.predicate == FACTION_CREED["predicate"])


def factions_compatible(a: str, b: str) -> bool:
    """MAY ONE PERSON BELONG TO BOTH `a` AND `b`? (B21.63, `16_PESSIMIST_FA_B` edit 3.) The two are FACTION NAMES, the roster's own
    (`FACTION_BY_PROP` turns a Proposition id into one). THE DEFAULT IS INCOMPATIBLE for two different rostered factions, and a
    pair is compatible only where one row lists the other (`COMPATIBLE_WITH`, either direction): the rule is stated here once and the
    data carries only the exceptions. A faction is compatible with itself (a re-commit is no second membership)."""
    return a == b or b in (COMPATIBLE_WITH.get(a) or ()) or a in (COMPATIBLE_WITH.get(b) or ())


def stands_beside(body: Optional[str], house: Optional[str]) -> bool:
    """MAY SOMEBODY SWORN TO `house` BELONG TO `body` BESIDES, keeping both (a key of `compatible_with` that lists the house)? One direction alone: the house is where they stand (ED-IN-0660)."""
    return house in (COMPATIBLE_WITH.get(body) or ())


BODY_FACTION = roster_map("office_bodies", "faction")
BODY_FUNCTION = roster_map("office_bodies", "function")
# v11 CR-37 (B21c.05): THE BODIES WHOSE SEAT MAY CONCUR IN A JOINT-CONCURRENCE REVOCATION (`rosters.yaml: concurring_bodies`), read by
# `state/gate.py::REVOCATION_RULES`. Refused at import when a member is no `office_bodies` member: a body no seat can belong to would
# make the basis strippable by nobody, silently.
CONCURRING_BODIES = roster("concurring_bodies")
for _body in CONCURRING_BODIES:
    require_member(_body, BODY_FACTION, f"rosters.yaml `concurring_bodies` names {_body!r}, which is not an `office_bodies` member",
                   "rosters.yaml -- concurring_bodies", law="v11 CR-37 -- a concurring body is a body a seat can belong to",
                   needs="a member of `office_bodies.faction`")
ROLE_TEMPLATE_OF = roster_map("role_templates", "by_faction")
#: v19 JOINING: the factions that are a cause or a faith, not a house (`rosters.yaml: cause_templates`): a house's head converts to one in their seat.
#: v19 JOINING: `{house: the house it serves}` (`rosters.yaml: factions.serves`).
SERVES = roster_map("factions", "serves")
#: `{house: the cast ids who lead it openly}` (`rosters.yaml: factions.openly_led_by`).
OPENLY_LED_BY = roster_map("factions", "openly_led_by")
for _name in OPENLY_LED_BY:
    require_member(_name, FACTIONS, f"`factions.openly_led_by` names {_name!r}, which is not a faction", "rosters.yaml -- factions",
                   law="a house somebody leads openly is a faction the roster names", needs="key it by a `token_class: faction` name")


def hidden_house(prop) -> bool:
    """ED-IN-0655: IS THE FACTION `prop` (its Proposition's id) ONE WHOSE PEOPLE KEEP IT HIDDEN? It is where the roster says who leads it openly (`OPENLY_LED_BY`): they are known for its own, and nobody else. THE ONE MARK:
    no town's common knowledge holds its other people (`boot/realm.py::write_common_knowledge`), and nobody's joining it is announced (`epistemic.py::joins_openly`)."""
    return FACTION_BY_PROP.get(prop) in OPENLY_LED_BY


CAUSE_FACTIONS = frozenset(f for f, t in ROLE_TEMPLATE_OF.items() if t in roster("cause_templates"))
#: `{body: [[cast id, cast id], ...]}`: who knows of whom, at the start, in a body with no seat (`rosters.yaml: factions.circles`; ED-IN-0660).
CIRCLES = roster_map("factions", "circles")
for _name in CIRCLES:
    require_member(_name, FACTIONS, f"`factions.circles` names {_name!r}, which is not a faction", "rosters.yaml -- factions",
                   law="ED-IN-0660 -- a circle is of a faction the roster names", needs="key it by a `token_class: faction` name")


def known_by_its_people(faction) -> bool:
    """IS `faction` (a name) A HIDDEN HOUSE: one with a row in `rosters.yaml: factions.openly_led_by`, whose only open people are those the row names? Nobody knows of it but through somebody they have heard belongs: no post
    tells of it, and it has no roll (ED-IN-0659). THE ONE MARK IS THAT ROW (the coordinator, 2027-01-02); `hidden_house` of ED-IN-0655 reads it too, and this folds into it once both are on main. [ASSUMPTION; Jordan to correct]"""
    return faction in OPENLY_LED_BY


for _name in OPENLY_LED_BY:
    if _name in HEAD_SEAT:
        raise Unspecified(f"`factions.openly_led_by` hides {_name!r}, whose head's seat {HEAD_SEAT[_name]!r} tells everybody who leads it", "rosters.yaml -- factions",
                          needs="a hidden house with no `head_seat` row", law="ED-IN-0660 -- whoever most of it follow leads it, and there is no post for an outsider to fill")
    if _posts := sorted(s for s, r in SEAT_ROW_BY_ID.items() if r.get("faction") == _name):
        raise Unspecified(f"`factions.openly_led_by` hides {_name!r}, and `offices.yaml` gives it the posts {_posts}", "offices.yaml -- seats",
                          needs="no seat of a hidden house", law="ED-IN-0660 -- a post tells everybody whose its holder is, and lets somebody be taken in by asking it")
#: The open leaders of the hidden houses, as person ids: the only ones of whom it is no confidence that they belong.
OPEN_LEADERS = frozenset(f"p_{slug(x)}" for cases in OPENLY_LED_BY.values() for x in cases)


#: v19 JOINING: what a tie is worth against an offer (`rosters.yaml: theirs_worth`).
THEIRS_WORTH = roster_map("theirs_worth", "worth")
if set(THEIRS_WORTH) != roster("theirs_worth"):
    raise Unspecified("`rosters.yaml: theirs_worth` names a member with no worth, or a worth for no member", "rosters.yaml", needs="`worth:` keyed by `values:`", law="v19 JOINING")
#: `{faction name: {territory: {code}}}` -- the factions whose persons exist only in a world built with `build_realm(foreign=True)`
#: (v9 IN-36), and the one place beyond the border each stands in. A member of `FACTIONS` in both arms; absent from the control arm's world.
FOREIGN_CAST = roster_map("foreign_cast", "by_faction")
if not FOREIGN_CAST:
    raise Unspecified(
        "rosters.yaml `foreign_cast` names no faction", "rosters.yaml -- foreign_cast",
        needs="a `by_faction:` row for each foreign faction, or no `foreign_cast:` consumer at all",
        law="v9 IN-36 -- an empty section reads as a quiet empire (`_load_offices` refuses an empty `seats:` alike)")
for _f, _place in FOREIGN_CAST.items():
    # Checked at load, `_load_rosters`' reason: a row naming no faction, or a place with no code, would seat
    # nobody in `foreign=True` and read as a quiet empire (a roster declared and never read).
    if _f not in FACTIONS or not isinstance(_place, dict) or set(_place) != {"territory"} \
            or not isinstance((_place.get("territory") or {}).get("code"), str):
        raise Unspecified(
            f"rosters.yaml `foreign_cast` row {_f!r} is not a `factions` member with one `territory: {{code}}`",
            "rosters.yaml -- foreign_cast", needs="a faction named in `names_index.yaml` (`token_class: faction`) and its one place",
            law="ED-IN-0609 -- a foreign faction has no town here; its people stand in the one place beyond the border")
del _f, _place
#: The rungs that lie beyond the border (ED-IN-0609), read by `queries/world_q.py::beyond_border` alone.
BEYOND_BORDER = frozenset(territory_rung_id(place["territory"]["code"]) for place in FOREIGN_CAST.values())
# A foreign seat for a faction `foreign_cast` does not name is dropped by `build_realm` without a sound, and its
# goal rows would be seeded with no committer: the quiet empire, one key over.
_orphan_seats = [row.get("id") if isinstance(row, dict) else row for row in FOREIGN_SEATS
                 if not isinstance(row, dict) or row.get("faction") not in FOREIGN_CAST]
if _orphan_seats:
    raise Unspecified(
        f"offices.yaml `foreign_seats:` row(s) {_orphan_seats!r} name a faction that `rosters.yaml: foreign_cast` "
        f"does not", "offices.yaml -- foreign_seats",
        needs="a `faction:` that is a key of `foreign_cast: by_faction`",
        law="v9 IN-36 -- a seat of a faction with no foreign places seats nobody")
del _orphan_seats
#: The two foreign nations, by faction name (`rosters.yaml: foreign_factions`; R16). Not `FOREIGN_CAST`: that is the
#: factions `build_realm(foreign=True)` seats, and Schoenland is not among them. Read as `FOREIGN_FACTION_IDS`, below.
FOREIGN_FACTIONS = roster("foreign_factions")
for _f in FOREIGN_FACTIONS:
    require_member(_f, FACTIONS, f"rosters.yaml `foreign_factions` names {_f!r}, which is not a faction",
                   "rosters.yaml -- foreign_factions", law="R16 -- a foreign nation is a faction first",
                   needs="a faction named in `names_index.yaml` (`token_class: faction`)")
del _f
#: The faction Proposition ids of `FOREIGN_FACTIONS` (the side read's `O`), derived as `FACTION_BY_PROP` is. Read by
#: `queries/world_q.py` (the side read's default).
FOREIGN_FACTION_IDS = frozenset(faction_prop_id(f) for f in FOREIGN_FACTIONS)

# ---------------------------------------------------------------------------
# THE `modules:` ROSTER (plan position `30`; A-25, `ED-IN-0284` revised by `ED-IN-0285`) -- THE ONE
# OWNER OF RETENTION. Terms, defined where the loader reads them (`CLAUDE.md` §4):
#   * a MODULE is one unit of this roster, `kind:` its descriptor; a registered one is running code reached
#     by a composition row (`composition_roles:`); its one identity is its directory name, an entry's key here.
#   * an entry's `kind:` is a `module_kinds` member -- minigame, management space, world surface,
#     loop-resident, data register, host or stub (`rosters.yaml` defines each in one line).
#   * an entry's `home:` is the repo-relative path it lives at: a directory, written with a trailing
#     `/`, or -- for `npcs` -- the one file that holds it. The loader checks it is a non-empty,
#     relative string and nothing more; the consumer (`R04_PENDING_SUBSYSTEMS`)
#     compares a directory home with the slash stripped. It may
#     name a path that does not exist yet (`game/`); nothing here checks the disk, because a home is
#     a declaration about where an entry BELONGS, and moving code is `31a`-`31c`'s, not a loader's.
# Validated AT LOAD, `_load_rosters`' reason: a check that only runs when something reads the roster
# misses the rows nothing reads. The one reader is `R04_PENDING_SUBSYSTEMS`
# (`tests/valoria/test_engine_does_not_import_systems.py`, computed from `home:`).
# ---------------------------------------------------------------------------
MODULE_KINDS = roster("module_kinds")
#: This loader's own row grammar -- the two keys an entry carries -- not a definition the game
#: resolves from (`_load_rosters`' pointer-key reason).
_MODULE_FIELDS = ("kind", "home")


def _load_modules(members: dict, kinds) -> dict:
    """`{identity: {"kind": str, "home": str}}`, every row refused by name if it is malformed."""
    out = {}
    for name, row in members.items():
        if not isinstance(row, dict):
            raise Unspecified(
                f"`modules` entry {name!r} is not a row", "rosters.yaml",
                needs="a mapping with `kind:` and `home:`",
                law="A-25 -- every retained entry says what it is and where it lives")
        extra = sorted(k for k in row if k not in _MODULE_FIELDS
                       and not (k == "note" or str(k).endswith("_note")))
        if extra:
            raise Unspecified(
                f"`modules` entry {name!r} carries unknown key(s) {extra}", "rosters.yaml",
                needs=f"only {list(_MODULE_FIELDS)}, or an annotation spelled `note` or `*_note`",
                law="04 §B.13 #10's rule for a data row -- a column nobody reads is a column that "
                    "silently does nothing")
        require_member(
            row.get("kind"), kinds, f"`modules` entry {name!r} has kind {row.get('kind')!r}",
            "rosters.yaml", law="A-25 -- an entry's kind is a `module_kinds` member")
        home = row.get("home")
        if not isinstance(home, str) or not home.strip() or home.startswith("/"):
            raise Unspecified(
                f"`modules` entry {name!r} has home {home!r}", "rosters.yaml",
                needs="a repo-relative path (a directory ends in `/`)",
                law="A-25 -- the roster says where each retained entry lives; an absent home is an "
                    "entry nobody can find")
        out[str(name)] = {"kind": row["kind"], "home": home}
    return out


MODULES = _load_modules(roster_map("modules", "members"), MODULE_KINDS)


# ---------------------------------------------------------------------------
# THE CAPABILITY USES TABLE (B04.05; MAP §C, U1 §3) -- where a skill is USED.
#
# `rosters.yaml: capability_roles` names the ten ways a skill changes an outcome, `capability_use_sites` maps each SITE to
# the one function that reads its rows, and `tables.capability_uses` is the rows. This loader is the closure of both ways:
# a row naming no registered site, role or key is refused, and so is a site with no reader. NOTHING READS THE ROWS BEFORE
# B04.06 -- the table is data, the refusals are the mechanism.
#
# LAZY, NOT AT IMPORT: the shipped rows are loaded on first read (`capability_uses()`) and by `data.load_all()`, which every
# driver runs. A `gain`, `add` or `floor` must be a registered Fixture, and `data/fixtures.py` imports this module, so THIS
# module cannot name the registry without an import cycle: the load is structural (`fixtures=None` skips the Fixture checks)
# and `fixtures.py::load` (reached by `data.load_all()`) runs `check_capability_fixtures` with the registered values, so an
# unregistered Fixture is still refused at driver construction, before play.
#
# "A reader whose `use` has no row reads NO CAPABILITY -- a factor of exactly 1, or UNKNOWN for a gate -- never a default."
# ---------------------------------------------------------------------------
@_dataclass(frozen=True)
class CapabilityUse:
    """One `tables.capability_uses` row. ITS FIELDS ARE THE ROW GRAMMAR (U1 §3's columns), so the column set is written
    once, here: the three without a default are the columns every row carries; `capability_roles: fields:` says which of the
    rest each role takes."""
    use: str
    role: str
    key: str
    side: Optional[str] = None
    when: Optional[dict] = None
    level: Optional[str] = None
    per: Optional[str] = None
    against: bool = False
    gain: Optional[str] = None
    add: Optional[str] = None
    floor: Optional[str] = None


_CAPABILITY_USE_COLUMNS = tuple(f.name for f in _fields(CapabilityUse))
_CAPABILITY_USE_BASE = tuple(f.name for f in _fields(CapabilityUse) if f.default is _MISSING)
_CAPABILITY_USES_WHERE = "rosters.yaml -- tables: capability_uses"


def _capability_use_sites() -> dict:
    """`{site: its site string}`, refused if a site's string is blank. The string names the reader, or says plainly that no
    reader reads the site's rows on this tree yet; the loader checks a non-blank string, not that the reader exists or calls
    `capability_uses()`. Read from `_ROSTERS` at call time, so the shipped map is checked at import (`CAPABILITY_USE_SITES`
    below) and a planted one is checked at the load that reads it."""
    sites = _ROSTERS.get("capability_use_sites")
    if not isinstance(sites, dict) or not sites:
        raise Unspecified(
            "roster 'capability_use_sites' is absent, empty or not a site -> reader map", "rosters.yaml",
            needs="a map from each site to the one function that reads its rows",
            law="U1 §3 item 7 -- a site is a place with ONE reader; a table with no site map has no reader to close it against")
    for site, reader in sites.items():
        if not isinstance(reader, str) or not reader.strip():
            raise Unspecified(
                f"`capability_use_sites` site {site!r} has a blank site string ({reader!r})", "rosters.yaml",
                needs="the one host function (or typed-input field) that reads the site's rows, or a plain statement that none does yet, or delete the site",
                law="U1 §3 item 7 -- a use that no reader registers is refused at import; a row nothing reads is a column "
                    "that silently does nothing")
    return {str(s): r for s, r in sites.items()}


def _capability_site_reads(sites, roles) -> dict:
    """`{site: {role: {column: the one value its reader reads}}}` from `rosters.yaml: capability_site_reads`, closed against the
    registered sites and the ten roles and against the two columns a reader can fix (`key`, `side`). A site with no entry is
    unconstrained: its reader reads each row's own columns."""
    reads = _ROSTERS.get("capability_site_reads") or {}
    if not isinstance(reads, dict):
        raise Unspecified("`capability_site_reads` is not a site -> role -> columns map", "rosters.yaml",
                          needs="a map from a site to the roles its reader reads by role, each to the `key` and `side` it reads",
                          law="U1 §3 item 7 -- a row's columns are read or refused, never ignored")
    for site, by_role in reads.items():
        for role, cols in (by_role or {}).items():
            if site not in sites or role not in roles or not isinstance(cols, dict) or not set(cols) <= {"key", "side"}:
                raise Unspecified(f"`capability_site_reads` entry {site!r}/{role!r} names an unregistered site or role, or a "
                                  "column other than `key` and `side`", "rosters.yaml",
                                  needs="a registered site, one of the ten roles, and only `key` and `side`",
                                  law="U1 §3 item 7 -- a row's columns are read or refused, never ignored")
    return reads


def _capability_role_fields(roles) -> dict:
    """`{role: frozenset of the columns it takes}` from `capability_roles: fields:`, closed against the ten roles and the
    row grammar."""
    fields = (_ROSTERS.get("capability_roles") or {}).get("fields")
    if not isinstance(fields, dict) or set(fields) != set(roles):
        raise Unspecified(
            "`capability_roles: fields:` is absent or does not name exactly the roles", "rosters.yaml",
            needs=f"one row of columns per role in {list(roles)}",
            law="MAP §C -- the role-field table is closed both ways: every role says which columns it takes")
    extras = _CAPABILITY_USE_COLUMNS
    out = {}
    for role, cols in fields.items():
        bad = [c for c in (cols or []) if c not in extras or c in _CAPABILITY_USE_BASE]
        if bad:
            raise Unspecified(
                f"`capability_roles: fields:` role {role!r} names {bad}, which are not optional columns of a uses row",
                "rosters.yaml", needs=f"columns from {[c for c in extras if c not in _CAPABILITY_USE_BASE]}",
                law="MAP §C -- a role takes columns the row grammar has")
        out[role] = frozenset(cols or [])
    return out


def _refuse_when(i, row, when, when_keys, refuse) -> None:
    """A row's `when`, closed against `capability_when_keys` (B04.10). `rank_at_least: n` names a whole skill rank on the row's
    own scale, above its floor (every holder is at the floor) and at most its ceiling (nobody is above it), and the row's `key`
    must be a skill: only a skill has a held rank. Nothing else about a skill's rank is read by a row."""
    unknown = [k for k in when if k not in when_keys]
    if unknown:
        refuse(i, row, f"has `when` key {unknown[0]!r}", f"only {sorted(when_keys)}",
               "MAP §C -- the `when` keys are a closed roster; an unregistered one is a condition nothing reads")
    act_scoped = [k for k in when if k in ACT_WHEN_KEYS]
    if act_scoped:
        refuse(i, row, f"has `when` key {act_scoped[0]!r}", f"only {list(ROW_WHEN_KEYS)}",
               "B24.35 -- that key is a condition of the act read at the proceeding's host (`grounds`' `backed_by`), which no row's reader evaluates")
    if "rank_at_least" in when:
        n, key = when["rank_at_least"], row["key"]
        if key not in _CAPABILITIES:
            refuse(i, row, f"has `rank_at_least` on key {key!r}, which is not a skill", "a skill key",
                   "DEF Edit 2 -- `rank_at_least` reads the holder's skill rank; only a skill has one")
        cap = _capability(key)
        if isinstance(n, bool) or not isinstance(n, int) or not cap.floor < n <= cap.ceiling:
            refuse(i, row, f"has `rank_at_least` {n!r}", f"a whole rank above {cap.floor} and at most {cap.ceiling} (the scale of {key!r})",
                   "DEF Edit 2 -- a rank outside the row's `scale` selects nothing or everything")


def when_holds(row: CapabilityUse, holder) -> bool:
    """WHETHER `row`'s `when` holds for `holder` (B04.10) -- the one comparison, which a reader of the rows calls to select them.

    A row with no `when` holds for everyone. `rank_at_least: n` holds when `holder.capability` -- his HELD skill ranks -- has
    the row's `key` at `n` or more; a holder who holds no rank in the skill is at 0 and fails it. It reads the skill rank, never a
    seat rank, and it is never a condition of attempting an act (A-11): it selects which rows apply, and the loader refuses it on
    a `gate` row. The loader has closed `when` to `capability_when_keys`, so a key read here and not named is a refusal."""
    when = row.when
    if not when:
        return True
    for k, n in when.items():
        if k not in ROW_WHEN_KEYS:
            raise Unspecified(f"`when` key {k!r} has no comparison", _CAPABILITY_USES_WHERE,
                              needs=f"a comparison for {k!r} here, or remove it from `capability_when_keys`",
                              law="MAP §C -- a closed `when` key is read by one function; a registered key nothing reads silently holds")
        if ((getattr(holder, "capability", None) or {}).get(row.key, 0)) < n:
            return False
    return True


def _load_capability_uses(rows, fixtures) -> tuple:
    """`tuple[CapabilityUse]`, every row refused by name if it is malformed (U1-A step 4; USES "Closed both ways"; MAP §G edit 2).

    `fixtures` is `{registered Fixture name: its shipped value}` -- a `gain`, `add` or `floor` must be one, and a
    `circumstance` row's gain must not be negative; `None` skips those two checks (the structural load `capability_uses()`
    does, since this module may not import the registry: `check_capability_fixtures` runs them). Each role's required
    field is refused where absent: a `judgement` or a `gate` row with no `gain`, an `edge` row with no `level`."""
    from engine.dice_engine.sigma_leverage import LEVEL_SIGMA as _LEVELS

    roles = roster("capability_roles", ordered=True)
    sites = _capability_use_sites()
    role_fields = _capability_role_fields(roles)
    sides, pers, selectors = roster("capability_sides"), roster("capability_per"), roster("capability_key_selectors")
    gate_keys, gate_sites = roster("capability_gate_keys"), roster("capability_gate_sites")
    fixture_cols = roster("capability_fixture_columns", ordered=True)
    when_keys = roster("capability_when_keys")
    site_reads = _capability_site_reads(sites, roles)
    seen_reads: set = set()
    if not isinstance(rows, (list, tuple)) or not rows:
        raise Unspecified("`tables: capability_uses` has no `rows:`", _CAPABILITY_USES_WHERE,
                          needs="the uses rows", law="ED-IN-0230 -- a declared-but-empty table is the defect the loaders refuse")

    def refuse(i, row, what, needs, law):
        label = "/".join(str(row.get(c)) for c in _CAPABILITY_USE_BASE) if isinstance(row, dict) else repr(row)
        raise Unspecified(f"`capability_uses` row {i} ({label}) {what}", _CAPABILITY_USES_WHERE, needs=needs, law=law)

    out = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            refuse(i, row, "is not a mapping", "a mapping with `use`, `role` and `key`", "U1 §3 -- a row is a mapping of the columns")
        unknown = [c for c in row if c not in _CAPABILITY_USE_COLUMNS]
        if unknown:
            refuse(i, row, f"carries unknown column(s) {unknown}", f"only {list(_CAPABILITY_USE_COLUMNS)}",
                   "U1 §3 -- a column nobody reads silently does nothing (04 §B.13 #10)")
        missing = [c for c in _CAPABILITY_USE_BASE if c not in row]
        if missing:
            refuse(i, row, f"has no {missing}", f"every row carries {list(_CAPABILITY_USE_BASE)}", "U1 §3 -- the base columns")
        role, use, key = row["role"], row["use"], row["key"]
        if role not in roles:
            refuse(i, row, f"has role {role!r}, which is not a `capability_roles` member", f"one of {list(roles)}",
                   "MAP §A -- the ten roles are closed")
        if use not in sites:
            refuse(i, row, f"names site {use!r}, which `capability_use_sites` does not register", f"one of {sorted(sites)}",
                   "U1 §3 item 7 -- a row is read by its site's one reader; a site with no reader is not a site")
        extra = [c for c in row if c not in _CAPABILITY_USE_BASE and c not in role_fields[role]]
        if extra:
            refuse(i, row, f"carries `{extra[0]}`, which role {role!r} does not take",
                   f"only {sorted(role_fields[role])} beside the base columns", "MAP §C -- the role-field table")
        if key in _TRAITS:
            # A-107 (U1 §2a step 5): a trait is held or not and never gives dice -- it is read at `edge`, `per: held`, only.
            if role != "edge":
                refuse(i, row, f"keys the trait {key!r} at role {role!r}", "a trait key only at role `edge`",
                       "A-107 -- a trait is held or not and never gives dice, a factor or a bound; a skill is the key of every other role")
            if row.get("per") != "held":
                refuse(i, row, f"keys the trait {key!r} with per {row.get('per')!r}", "`per: held` on a trait key",
                       "A-107 -- a trait has no rank and no mid-point: it is held (1) or not (0)")
        elif not (key in selectors or key in _CAPABILITIES or key in _ATTRIBUTES or key in _PRACTITIONER_STATS):
            refuse(i, row, f"has key {key!r}, which is none of a skill, a trait, an attribute, a practitioner stat or a selector",
                   f"a skill {sorted(_CAPABILITIES)}, a trait {sorted(_TRAITS)}, an attribute, a practitioner stat, or {sorted(selectors)}",
                   "U1 §3 item 1 -- a key resolves through the leaf reader")
        if row.get("side") is not None and row["side"] not in sides:
            refuse(i, row, f"has side {row['side']!r}", f"one of {sorted(sides)}", "U1 §3 item 3 -- `side` says whose sheet is read")
        if row.get("per") is not None and row["per"] not in pers:
            refuse(i, row, f"has per {row['per']!r}", f"one of {sorted(pers)}", "U1 §3 item 2 -- `per` is closed")
        if row.get("level") is not None and row["level"] not in _LEVELS:
            refuse(i, row, f"has level {row['level']!r}, which is not a `LEVEL_SIGMA` name", f"one of {sorted(_LEVELS)}",
                   "MAP §C -- a level is the named level `sigma_leverage.LEVEL_SIGMA` owns")
        if "against" in row and not isinstance(row["against"], bool):
            refuse(i, row, f"has against {row['against']!r}", "true or false", "U1 §3 item 3 -- `against` is a boolean")
        if "when" in row and not isinstance(row["when"], dict):
            refuse(i, row, "has a `when` that is not a mapping", "a mapping of condition keys", "MAP §C -- `when` is a condition")
        if isinstance(row.get("when"), dict):
            _refuse_when(i, row, row["when"], when_keys, refuse)
        for need, roles_needing in _CAPABILITY_REQUIRED.items():
            if role in roles_needing and row.get(need) is None:
                refuse(i, row, f"is a `{role}` row with no `{need}`", f"a `{need}` on every `{role}` row",
                       f"MAP §C -- `{need}` is the one thing a `{role}` row says; a row without it reads nothing")
        if fixtures is not None:
            for col in fixture_cols:
                if row.get(col) is not None and (not isinstance(row[col], str) or row[col] not in fixtures):
                    refuse(i, row, f"has {col} {row[col]!r}, which is not a registered Fixture",
                           "a name in `Fixtures` (`data/fixtures.py`), graded and swept",
                           "S42.2.1 -- an unregistered rate must REFUSE, never answer plausibly")
            if role == "circumstance" and row.get("gain") is not None and fixtures[row["gain"]] < 0:
                refuse(i, row, f"has a negative gain ({row['gain']} = {fixtures[row['gain']]})", "a non-negative Fixture",
                       "A-25 -- `circumstance` carries hostile terms only; a favourable one is an `edge` row for the roller")
        pinned = (site_reads.get(use) or {}).get(role)
        if pinned is not None:
            for col, want in pinned.items():
                if row.get(col) != want:
                    refuse(i, row, f"has {col} {row.get(col)!r}, but the reader of site {use!r} reads a `{role}` row at `{col}: {want}`",
                           f"`{col}: {want}` on every `{role}` row at {use!r} (`rosters.yaml: capability_site_reads`)",
                           "U1 §3 item 7 -- a reader that reads a row by role ignores its other columns, so a row that differs "
                           "would load, change nothing, and be reported (`fed_by`) as if it had")
            if (use, role) in seen_reads:
                refuse(i, row, f"is a second `{role}` row at site {use!r}", f"one `{role}` row at {use!r}",
                       "U1 §3 item 7 -- the reader reads one row of the role; a second would be reported and never read")
            seen_reads.add((use, role))
        if role == "judgement" and (key not in _ATTRIBUTES or row.get("side", "actor") != "actor"):
            refuse(i, row, "is a `judgement` row its reader cannot read",
                   f"an attribute key ({sorted(_ATTRIBUTES)}) on `side: actor`",
                   "queries/person_q.py::_judgement_factor reads the actor's own `attributes` at the row's key and no "
                   "other side; any other key or side would load and read nothing")
        if role == "gate" and (key not in gate_keys or use not in gate_sites):
            refuse(i, row, "is a `gate` row off its one key or its gate sites",
                   f"key in {sorted(gate_keys)} at a site in {sorted(gate_sites)}",
                   "A-11 -- a gate is closed to Thread Sensitivity; no other skill is a condition of attempting an act")
        out.append(CapabilityUse(**row))
    return tuple(out)


#: `{field a role requires: the roles that require it}` -- the one field each of these roles exists to carry.
_CAPABILITY_REQUIRED = {"gain": ("judgement", "gate"), "level": ("edge",)}

CAPABILITY_USE_SITES = _capability_use_sites()
_CAPABILITY_USES: Optional[tuple] = None


def post_skills(seat_id: str) -> tuple:
    """WHAT THE POST OF THE SEAT `seat_id` ASKS FOR (`offices.yaml: post_kinds`, ED-FA-0158): `(its main skill, the others)`, or `()` where it asks for nothing in particular or no row authors the seat. The one declaration a decision
    reads off a seat row: `decision/` reads the table's declarations (`04` §A.2), never the raw row, which also carries the occupant authored at build (`holder:`)."""
    return _POST_SKILLS.get((SEAT_ROW_BY_ID.get(seat_id) or {}).get("post"), ())


def require_use_site(site: str) -> str:
    """`site`, if `capability_use_sites` registers it; else a refusal naming it. A reader that spells its site as a literal
    binds it through here at import, so a site renamed in `rosters.yaml` refuses instead of the reader finding no row
    (which reads as `no capability`, a factor of exactly 1) and passing silently."""
    if site not in CAPABILITY_USE_SITES:
        raise Unspecified(f"a reader spells the capability use site {site!r}, which `capability_use_sites` does not register",
                          "rosters.yaml -- capability_use_sites", needs=f"one of {sorted(CAPABILITY_USE_SITES)}, or the reader's literal changed",
                          law="U1 §3 item 7 -- a reader's site is a registered one; a renamed site must refuse, not read no capability")
    return site


def capability_uses() -> tuple:
    """The shipped uses rows, loaded and structurally checked once. Lazy (see above); the Fixture-name checks are
    `check_capability_fixtures`'s, run by `fixtures.py::load`."""
    global _CAPABILITY_USES
    if _CAPABILITY_USES is None:
        _CAPABILITY_USES = _load_capability_uses((_TABLES.get("capability_uses") or {}).get("rows"), None)
    return _CAPABILITY_USES


_USES_BY_SITE: tuple = (None, {})   # (the uses tuple the index was built from, `{site: its rows}`)


def capability_rows(use: str) -> tuple:
    """The shipped uses rows of site `use`, in table order, or `()` for a site with none: `capability_uses()` indexed ONCE by
    site, so a reader of one site reads its rows without scanning the table. The index is built lazily and rebuilt when
    `capability_uses()` returns another tuple, so a table rebound in a test is read, not a stale copy."""
    global _USES_BY_SITE
    rows = capability_uses()
    if _USES_BY_SITE[0] is not rows:
        by_site: dict = {}
        for r in rows:
            by_site.setdefault(r.use, []).append(r)
        _USES_BY_SITE = (rows, {site: tuple(rs) for site, rs in by_site.items()})
    return _USES_BY_SITE[1].get(use, ())


def check_capability_fixtures(fixtures: dict) -> None:
    """Refuse, naming the row, a shipped uses row whose `gain`, `add` or `floor` is not a registered Fixture (`fixtures` is
    `{name: shipped value}`) or whose `circumstance` gain is negative. Called by `fixtures.py::load`, where both modules are
    loaded, so this module never imports the registry."""
    _load_capability_uses((_TABLES.get("capability_uses") or {}).get("rows"), fixtures)


# ---------------------------------------------------------------------------
# v12 B21d.02 (CR-89 commit (1); ED-IN-0343): THE CLOCKS -- `rosters.yaml: tables.clocks`, a running total folded from the log's
# Events of named kinds and never stored. This loader keeps the rows' shape and refuses a bad one; what a row MEANS is the fold's,
# `queries/clock.py::clock_fold`, and the attribution an Event carries into it is `queries/world_q.py::clock_events`'.
# ---------------------------------------------------------------------------
_OTHER_FACTION = "other"     # roster-exempt: this loader's own grammar too, whoever is not of the faction a feeder's other cell names (`queries/clock.py::OTHER`, the same word)
_ANY_FACTION = "any"     # roster-exempt: this loader's own grammar, the token a feeder writes for "every faction" (no member is spelt here)


@_dataclass(frozen=True)
class ClockFeeder:
    """One feeder: an Event of `kind` moves its clock by `sign * weight`. `actor_faction` and `against` are faction Proposition ids
    (`faction_prop_id`), `None` for `any`."""
    kind: str
    sign: int
    weight: float
    actor_faction: Optional[str]
    against: Optional[str]


@_dataclass(frozen=True)
class ClockBand:
    """One band: `name`, and `at`, the `Fixtures` field holding its threshold (`check_clock_bands`)."""
    name: str
    at: str


@_dataclass(frozen=True)
class ClockRow:
    """One clock as `clock_fold` reads it."""
    name: str
    lo: float
    hi: float
    start: float
    season_cap: Optional[float]
    feeders: tuple
    bands: tuple


def _load_clocks(rows, kinds, factions) -> dict:
    """`rosters.yaml: tables.clocks.rows` -> `{name: ClockRow}`, refused at load naming the row (B21d.02 step 3): a feeder `kind` outside `kinds`
    (`data/verbs.py::EMITTED_KINDS`), a `sign` outside {+1, -1}, a faction outside `factions` (`rosters: factions`) and not `any`, a `weight` that is
    no number or is below 0, a `start` outside `range`, a `range` that is not two ascending numbers, a `season_cap` that is neither `null` nor a number
    not below 0, a band with no `name` or `at`. A function so a test can plant a bad row and watch it refuse."""
    bad, out = [], {}
    if not isinstance(rows, dict) or not rows:
        raise Unspecified("`rosters.yaml: tables.clocks.rows` is absent or empty", "rosters.yaml",
                          needs="a mapping of clock name to its row", law="CR-89 (1) -- a clock is a roster row plus one fold")

    def _faction(v, where):
        if v == _ANY_FACTION:
            return None
        if v == _OTHER_FACTION:
            return v
        if v not in factions:
            bad.append(f"{where}: {v!r} is neither `{_ANY_FACTION}` nor one of `rosters: factions` {sorted(factions)}")
            return None
        return faction_prop_id(v)

    for name, row in rows.items():
        if not isinstance(row, dict):
            bad.append(f"clock {name!r}: {row!r} is not a mapping")
            continue
        rng, start, cap = row.get("range"), row.get("start"), row.get("season_cap")
        if not (isinstance(rng, list) and len(rng) == 2 and all(is_number(x) for x in rng) and rng[0] < rng[1]):
            bad.append(f"clock {name!r}: range {rng!r} is not two ascending numbers")
            continue
        if not is_number(start) or not rng[0] <= start <= rng[1]:
            bad.append(f"clock {name!r}: start {start!r} is outside range {rng}")
        if cap is not None and (not is_number(cap) or cap < 0):
            bad.append(f"clock {name!r}: season_cap {cap!r} is neither null nor a number not below 0")
        feeders = []
        for i, f in enumerate(row.get("feeders") or ()):
            where = f"clock {name!r} feeder {i}"
            if not isinstance(f, dict) or set(f) != {"kind", "sign", "weight", "actor_faction", "against"}:
                bad.append(f"{where}: {f!r} is not `{{kind, sign, weight, actor_faction, against}}`")
                continue
            if kinds is not None and f["kind"] not in kinds:
                bad.append(f"{where}: kind {f['kind']!r} is no Event kind any verb row emits (`EMITTED_KINDS`)")
            if isinstance(f["sign"], bool) or f["sign"] not in (1, -1):    # a feeder raises or lowers: the two directions are the shape
                bad.append(f"{where}: sign {f['sign']!r} is not +1 or -1")
            if not is_number(f["weight"]) or f["weight"] < 0:
                bad.append(f"{where}: weight {f['weight']!r} is no number not below 0")
            if _OTHER_FACTION in (f["actor_faction"], f["against"]) and {f["actor_faction"], f["against"]} <= {_ANY_FACTION, _OTHER_FACTION}:
                bad.append(f"{where}: `{_OTHER_FACTION}` beside no faction: other than whom?")
            feeders.append(ClockFeeder(f["kind"], f["sign"], f["weight"], _faction(f["actor_faction"], where), _faction(f["against"], where)))
        bands = []
        for i, b in enumerate(row.get("bands") or ()):
            if not isinstance(b, dict) or not (isinstance(b.get("name"), str) and b["name"]) or not (isinstance(b.get("at"), str) and b["at"]):
                bad.append(f"clock {name!r} band {i}: {b!r} names no `name` and `at`")
                continue
            bands.append(ClockBand(b["name"], b["at"]))
        out[name] = ClockRow(name, rng[0], rng[1], start, cap, tuple(feeders), tuple(bands))
    if bad:
        raise Unspecified("`rosters.yaml: tables.clocks` refused: " + "; ".join(bad), "rosters.yaml",
                          needs="a row per clock: `range`, `start` inside it, `season_cap`, feeders of emitted kinds signed +1/-1, named bands",
                          law="CR-89 (1) (B21d.02 step 3) -- a feeder of a kind nothing emits, or a start the range refuses, folds to a number nobody can reach")
    return out


_CLOCKS: Optional[dict] = None


def clocks() -> dict:
    """THE CLOCK ROWS, `{name: ClockRow}`, loaded and refused once. The one refusal that needs `data/verbs.py::EMITTED_KINDS` (a feeder naming a kind no verb
    row emits) is `check_clock_kinds`, which `verbs` asks of itself at its own import: `verbs` imports this module, so this module names it nowhere."""
    global _CLOCKS
    if _CLOCKS is None:
        _CLOCKS = _load_clocks((_TABLES.get("clocks") or {}).get("rows"), None, roster("factions"))
    return _CLOCKS


def check_clock_kinds(kinds) -> None:
    """Refuse a clock feeder whose `kind` is outside `kinds` (`data/verbs.py::EMITTED_KINDS`): `verbs` calls it once its own table is derived."""
    _load_clocks((_TABLES.get("clocks") or {}).get("rows"), kinds, roster("factions"))


#: v19 PRIVATE CARDS: the ties a private card may rest on, NEAREST FIRST (the order is the reading).
CARD_TIES = tuple(_ROSTERS["card_ties"]["values"])
#: v19 OFFICE CARDS: the posts that head a faith and the posts that keep memory, and the verbs whose deeds are violent.
FAITH_HEAD_POSTS = frozenset(_ROSTERS["faith_head_posts"]["values"])
#: `{post: creed}` for the heads whose faith is a creed stood for; a head with no row is read by its faction (its custom).
FAITH_HEAD_CREEDS = dict(_ROSTERS["faith_head_posts"]["creed"])
if not set(FAITH_HEAD_CREEDS) <= FAITH_HEAD_POSTS or not set(FAITH_HEAD_CREEDS.values()) <= set(_ROSTERS["faith_creeds"]["values"]):
    raise Unspecified(f"rosters.yaml `faith_head_posts: creed` {FAITH_HEAD_CREEDS!r} names a post not in `values:` or a creed not in `faith_creeds`", "rosters.yaml -- faith_head_posts",
                      needs="`<post of values>: <faith_creeds member>`", law="v19 OFFICE CARDS -- a head's faith is a rostered creed")
MEMORY_KEEPER_POSTS = frozenset(_ROSTERS["memory_keeper_posts"]["values"])
VIOLENT_DEED_VERBS = tuple(_ROSTERS["violent_deed_verbs"]["values"])


#: The keys an `occasion_answers` row may carry.
_ANSWER_KEYS = ("answered_by", "slot", "needs", "steps", "narrows", "cohorts_only", "asking", "tie", "once", "to_named", "warns")


def _load_occasion_answers(raw) -> dict:
    """v14 B48.02 (D-5): `rosters.yaml: rosters.occasion_answers` -> `{occasion: {answered_by, slot, needs, steps, narrows, cohorts_only, asking, tie}}`, the defaults applied (`slot` `subject`,
    `needs` `none`, `steps` `None`: the row carries no worth of its own; `narrows` `False`). Refused at load: a row that is no mapping, a key beyond `answered_by`/`slot`/
    `needs`/`steps`/`narrows`/`cohorts_only`, `answered_by:` that is not a non-empty list of names, `slot:` that is neither a string nor a non-empty list of strings (B51.15: stored as a tuple of keys, one or several), `needs:` outside `none`/`shortfall`, `steps:` that
    is not a finite number >= 0. Whether each verb is a row is `decision/choose.py`'s, and whether each key names a term `queries/world_q.py`'s (neither
    is read here). `{}` for no block.
    v14 B49.02: `narrows:` (a boolean, default false; any other value is refused, and `true` on a `slot:` other than `subject` is refused, since formation narrows the
    SUBJECT referents): the row's answering verbs FORM only on ids his question carries under this occasion's name (`decision/options.py::opening_set`, through
    `OCCASION_NARROWS`), so a verb that answers only a circumstance is not formed on the ids that are not one."""
    out, bad = {}, []
    if raw is not None and not isinstance(raw, dict):
        raise Unspecified(f"`rosters.yaml: rosters.occasion_answers` refused: {raw!r} is no mapping of occasion to row", "rosters.yaml -- rosters.occasion_answers",
                          needs="`<occasion>: {answered_by: [verb, ...], slot: subject, needs: none, steps: <number >= 0>, cohorts_only: <bool>}`",
                          law="v14 B48.02 (D-5) -- an occasion names the verbs that answer it; a row that names none answers nothing")
    for occasion, row in (raw or {}).items():
        if not isinstance(row, dict) or set(row) - set(_ANSWER_KEYS) or "answered_by" not in row:
            bad.append(f"{occasion!r}: {row!r} is not a mapping with `answered_by` and no key outside {_ANSWER_KEYS}")
            continue
        vs, slot, needs, steps = row["answered_by"], row.get("slot", "subject"), row.get("needs", "none"), row.get("steps")
        narrows, cohorts_only, asking = row.get("narrows", False), row.get("cohorts_only", False), row.get("asking", False)
        once, to_named, warns = row.get("once", False), row.get("to_named", []), row.get("warns", False)
        tie = row.get("tie", [])
        if not (isinstance(vs, list) and vs and all(isinstance(v, str) for v in vs)):
            bad.append(f"{occasion!r}: `answered_by:` {vs!r} is not a list of verb names")
        elif not isinstance(slot, str):
            bad.append(f"{occasion!r}: `slot:` {slot!r} is not a slot name")
        elif needs not in ("none", "shortfall"):
            bad.append(f"{occasion!r}: `needs:` {needs!r} is not `none` or `shortfall`")
        elif steps is not None and not is_nonneg_number(steps):
            bad.append(f"{occasion!r}: `steps:` {steps!r} is not a finite number >= 0")
        elif not isinstance(narrows, bool) or (narrows and slot != "subject"):
            bad.append(f"{occasion!r}: `narrows:` {narrows!r} is not a boolean, or is true on a `slot:` other than `subject`")
        elif not isinstance(cohorts_only, bool) or (cohorts_only and slot != "subject"):
            bad.append(f"{occasion!r}: `cohorts_only:` {cohorts_only!r} is not a boolean, or is true on a `slot:` other than `subject`")
        elif not isinstance(tie, list) or ("tie" in row and not tie) or any(t not in CARD_TIES for t in tie) or len(set(tie)) != len(tie):
            bad.append(f"{occasion!r}: `tie:` {tie!r} is not a list of distinct `rosters.yaml: card_ties` members")
        elif not isinstance(warns, bool):
            bad.append(f"{occasion!r}: `warns:` {warns!r} is not a yes or a no")
        elif not isinstance(to_named, list) or any(v not in vs for v in to_named):
            bad.append(f"{occasion!r}: `to_named:` {to_named!r} is not a list of its own `answered_by:` verbs")
        elif not isinstance(once, bool):
            bad.append(f"{occasion!r}: `once:` {once!r} is not a boolean")
        elif not isinstance(asking, bool):
            bad.append(f"{occasion!r}: `asking:` {asking!r} is not a boolean")
        else:
            out[occasion] = {"answered_by": tuple(vs), "slot": slot, "needs": needs, "steps": None if steps is None else float(steps), "narrows": narrows, "cohorts_only": cohorts_only, "asking": asking, "tie": tuple(tie), "once": once, "to_named": tuple(to_named), "warns": warns}
    if bad:
        raise Unspecified("`rosters.yaml: rosters.occasion_answers` refused: " + "; ".join(bad), "rosters.yaml -- rosters.occasion_answers",
                          needs="`<occasion>: {answered_by: [verb, ...], slot: subject, needs: none, steps: <number >= 0>}`",
                          law="v14 B48.02 (D-5) -- an occasion names the verbs that answer it; a row that names none answers nothing")
    return out


#: v17 OFFER/4: what joins the man, the place and the seat in an `errand_at` stamp (`world_q._errand_rows`); no id holds it.
ERRAND_SEP = "|"
#: v14 B48.02: WHICH VERBS ANSWER EACH OCCASION (`_load_occasion_answers`), `{occasion: {answered_by, slot, needs, steps, narrows}}`: the one owner of the link from a
#: producer's name (`Question.occasions`) to a verb. Read at import by `decision/choose.py` (a verb the table lacks is refused there) and
#: `queries/world_q.py` (a key naming no term is refused there), and by B48.03's `occasion_of`.
OCCASION_ANSWERS = _load_occasion_answers(_ROSTERS.get("occasion_answers"))
#: LETTERS: the rows that tell something, true or a lie: what answers a question put to somebody. They may be written (`loop/resolve.py`, `loop/post.py`).
WRITTEN_TELLINGS = frozenset(OCCASION_ANSWERS["asked"]["answered_by"])
#: v19 STRAWS: the one list of straws, `{Event kind: how a claim of it touches a lord or town}` (`queries/world_q.py::strawed`, which holds it to the Event kinds).
STRAWS = {k: frozenset(v) for k, v in roster_map("straws", "kinds").items()}
#: v14 B49.02: `{verb: frozenset(occasion names)}` for each verb EVERY row answering it narrows (`narrows: true`): the verb forms only on ids his question carries
#: under one of those names (`decision/options.py::opening_set`). A verb one of whose rows does not narrow is absent: that row's ids are not the narrowed ones, so the verb stays as formed. A row that
#: names its id in another slot than the subject says nothing of what the verb may be formed on, and is not read.
OCCASION_NARROWS = {v: frozenset(o for o, r in OCCASION_ANSWERS.items() if v in r["answered_by"] and r["slot"] == "subject")
                    for v in {v for r in OCCASION_ANSWERS.values() if r["narrows"] for v in r["answered_by"]}
                    if all(r["narrows"] for r in OCCASION_ANSWERS.values() if v in r["answered_by"] and r["slot"] == "subject")}
#: (Jordan, 2026-12-24) `{verb: frozenset(occasion names)}` for each verb EVERY row answering it gates for the common people (`cohorts_only: true`): a cohort
#: (`Person.is_cohort`) forms it only on a question that names one of those (`decision/options.py::_opening_set`); a named person forms it as before.
OCCASION_COHORT_NARROWS = {v: frozenset(o for o, r in OCCASION_ANSWERS.items() if v in r["answered_by"])
                           for v in {v for r in OCCASION_ANSWERS.values() if r["cohorts_only"] for v in r["answered_by"]}
                           if all(r["cohorts_only"] for r in OCCASION_ANSWERS.values() if v in r["answered_by"])}


def church_faction() -> Optional[str]:
    """THE CHURCH, structurally (v12 B21d.04's reading, moved here as its one owner at B21d.06): the faction Proposition id the `church_influence` row's
    feeders name as an actor's faction, read from the row and named nowhere in code; `None` where they name none (or several)."""
    named = {f.actor_faction for f in clocks()["church_influence"].feeders} - {None, _OTHER_FACTION}
    return next(iter(named)) if len(named) == 1 else None


def church_creed() -> str:
    """v19 HOLY PLACES: THE FAITH THE CHURCH STANDS FOR -- the one affiliation its creed's poles take (`rosters.yaml: factions.creed.poles`, read through `church_faction`, named nowhere in code)."""
    name = FACTION_BY_PROP[church_faction()]
    return next(a for a, sign in FACTION_CREED["poles"][name].items() if sign > 0)


def old_faith() -> str:
    """v19 HOLY PLACES: THE OLD FAITH -- the other of the faith's two creeds (`rosters.yaml: faith_creeds`): the one whose shrines stand and whose people a sermon moves."""
    return next(iter(FAITH_CREEDS - {church_creed()}))


def band_reached(value: float, clock: str, band: str, fx) -> bool:
    """Is a clock reading `value` at or above `clock`'s band `band` -- its threshold the `Fixtures` field the band's `at` names (`fx`)? A band no row carries
    raises (`StopIteration`); `check_clock_bands` refuses one at load."""
    at = next(b.at for b in clocks()[clock].bands if b.name == band)
    return value >= fx.get(at)


def check_clock_bands(fixtures: dict) -> None:
    """Refuse, naming the row, a clock band whose `at` is no registered Fixture (`fixtures` is `{name: shipped value}`), whose threshold lies outside
    its clock's range, or that is not above the band before it. Called by `fixtures.py::load`, where both modules are loaded
    (`check_capability_fixtures`' reason)."""
    bad = []
    for row in clocks().values():
        prev = None
        for b in row.bands:
            v = fixtures.get(b.at)
            if b.at not in fixtures or not is_number(v) or not row.lo <= v <= row.hi:
                bad.append(f"clock {row.name!r} band {b.name!r}: `Fixtures {b.at}` is {v!r}, not a registered number inside {row.lo}..{row.hi}")
            elif prev is not None and v <= prev:
                bad.append(f"clock {row.name!r} band {b.name!r}: {v!r} is not above the band before it ({prev!r})")
            else:
                prev = v
    if bad:
        raise Unspecified("`rosters.yaml: tables.clocks` bands refused: " + "; ".join(bad), "data/fixtures.py",
                          needs="each band's `at` a `Fixtures` number inside the clock's range, ascending",
                          law="CR-89 (1) (B21d.02 step 3) -- a band is a fixture; one nothing registers is read by nothing")


def load() -> tuple:
    """`data.load_all()`'s hook: force the lazy uses table and the clock rows so a bad row refuses at driver construction."""
    clocks()
    return capability_uses()


# ---------------------------------------------------------------------------
# THE `endings:` ROSTER (v9 IN-27, H-176, GD-1) -- the ending vocabulary, read by
# `queries/world_q.py::endings_reached` and nothing else. `rosters.yaml: endings`' note defines the
# terms; `_load_modules`' shape, validated at load for `_load_rosters`' reason.
# ---------------------------------------------------------------------------
@_dataclass(frozen=True)
class EndingRow:
    """One `endings` row as the Query reads it. ITS FIELDS ARE THE ROW GRAMMAR -- the keys a row may
    carry beside an annotation (`note`, `*_note`) -- so the schema is written once, here. `holds` is
    `(selector, value)`; `settled` is `holds`' optional `settled: true` key (B12a.09) and `of` its `of:` key
    (B12b.05: required beside `site_band` and beside no other selector), both read from INSIDE `holds`, so
    they are not keys a row carries beside it (`_load_endings` leaves them out of `keys`). A `site_band` row
    carries no `under:`, so its `under` is `""`."""
    victory: bool
    holds: tuple
    under: str
    source: str
    settled: bool = False
    of: str = ""


#: This loader's own grammar (`_MODULE_FIELDS`' reason): the three world fields a `holds:` may select
#: by, and the `under:` token that names no faction. `site_band` (B12b.05) selects the Sites under the realm of
#: the kinds `of:` names, by the band floor their condition stands at or below (`queries/world_q.py::_ending_edges`).
ENDING_SELECTORS = ("post", "rung_kind", "site_band")
#: The one optional key a `holds:` may carry beside its selector, and only beside `rung_kind` with the value
#: `true`: the rung must have a `settlement` rung among its descendants (`queries/world_q.py::_ending_edges`).
ENDING_SETTLED = "settled"
#: The key a `holds:` carries beside `site_band` and beside nothing else: a `site_kinds` member with non-empty
#: `band_floors`, or `ENDING_ALL_KINDS`, every kind whose floors name the band.
ENDING_OF = "of"
ENDING_ALL_KINDS = "all"
ENDING_ANY_ONE = "one_faction"


def _load_endings(members: dict, factions, rung_kinds, posts, site_kinds=None, band_floors=None) -> dict:
    """`{ending id: EndingRow}`, every row refused by name if it is malformed, and the roster refused
    if it marks more than one row `victory` (GD-1). `site_kinds` and `band_floors` are what a `site_band`
    row is checked against (default: the shipped roster and table)."""
    site_kinds = SITE_KINDS if site_kinds is None else site_kinds
    band_floors = table("band_floors") if band_floors is None else band_floors
    keys = [f.name for f in _fields(EndingRow) if f.name not in (ENDING_SETTLED, ENDING_OF)]

    def bad(name, what, needs):
        raise Unspecified(f"`endings` row {name!r} {what}", "rosters.yaml -- endings", needs=needs,
                          law="v9 IN-27 -- an ending is defined by who holds which seats or rungs, "
                              "read off the world; a row the Query cannot read reaches nothing silently")
    out = {}
    for name, row in members.items():
        if not isinstance(row, dict):
            bad(name, "is not a row", f"a mapping with {keys}")
        extra = sorted(k for k in row if k not in keys
                       and not (k == "note" or str(k).endswith("_note")))
        if extra:
            bad(name, f"carries unknown key(s) {extra}",
                f"only {keys}, or an annotation spelled `note` or `*_note`")
        if not isinstance(row.get("victory"), bool):
            bad(name, f"has victory {row.get('victory')!r}", "`victory: true` or `victory: false`")
        holds = row.get("holds")
        settled = isinstance(holds, dict) and ENDING_SETTLED in holds
        has_of = isinstance(holds, dict) and ENDING_OF in holds
        picked = ({k: v for k, v in holds.items() if k not in (ENDING_SETTLED, ENDING_OF)}
                  if isinstance(holds, dict) else {})
        if (not isinstance(holds, dict) or len(picked) != 1 or next(iter(picked)) not in ENDING_SELECTORS
                or (settled and (holds[ENDING_SETTLED] is not True or "rung_kind" not in picked))
                or (has_of and "site_band" not in picked)):
            bad(name, f"has holds {holds!r}",
                f"exactly one of {list(ENDING_SELECTORS)}, plus `{ENDING_SETTLED}: true` beside `rung_kind` only "
                f"and `{ENDING_OF}:` beside `site_band` only")
        (sel, val), = picked.items()
        if sel == "site_band":
            of_kind = _check_site_band(name, val, holds.get(ENDING_OF), site_kinds, band_floors, bad)
            if row["victory"]:
                bad(name, "is `victory: true` beside `site_band`", "`victory: false`: a fall of the realm's Sites is no win path")
            if "under" in row:
                bad(name, f"carries `under:` {row['under']!r} beside `site_band`", "no `under:`: the Sites' condition is no faction's")
            if not isinstance(row.get("source"), str) or not row["source"].strip():
                bad(name, "names no `source:`", "the clause or ruling the row rests on")
            out[str(name)] = EndingRow(False, (sel, val), "", row["source"], False, of_kind)
            continue
        # a list or mapping here is unhashable against `posts` and would raise a bare TypeError
        domain, why, wants = ((posts, "no offices.yaml seat carries", "a post of offices.yaml: seats")
                              if sel == "post" else
                              (rung_kinds, "is not a rung_kinds member", "a rung_kinds member"))
        if not isinstance(val, str) or val not in domain:
            bad(name, f"selects {sel} {val!r}, which {why}", wants)
        under = row.get("under")
        if not isinstance(under, str) or (under != ENDING_ANY_ONE and under not in factions):
            bad(name, f"has under {under!r}", f"a `factions` member, or {ENDING_ANY_ONE!r}")
        if not isinstance(row.get("source"), str) or not row["source"].strip():
            bad(name, "names no `source:`", "the GD-1 clause or ruling the row rests on")
        out[str(name)] = EndingRow(row["victory"], (sel, val), under, row["source"], settled)
    won = sorted(n for n, r in out.items() if r.victory)
    if len(won) > 1:
        raise Unspecified(
            f"`endings` marks {len(won)} rows `victory: true` ({won})", "rosters.yaml -- endings",
            needs="one victory row; every other row is an ending, not a win path",
            law="GD-1 -- *Peninsular Sovereignty is the sole victory condition*; the alternates are STRUCK")
    return out


def _check_site_band(name, band, of, site_kinds, band_floors, bad) -> str:
    """A `site_band` row's `of:` and band, refused by name: `of:` is required, a `site_kinds` member whose `band_floors` cell is non-empty, or
    `ENDING_ALL_KINDS`; the band is one of that kind's floors (of `all`: of at least one kind's). Returns `of:`."""
    if not isinstance(of, str):
        bad(name, f"selects site_band {band!r} with no `of:` ({of!r})", f"`of:` a site_kinds member with floors, or {ENDING_ALL_KINDS!r}")
    if of != ENDING_ALL_KINDS:
        if of not in site_kinds:
            bad(name, f"has `of:` {of!r}, which is not a site_kinds member", f"a site_kinds member with floors, or {ENDING_ALL_KINDS!r}")
        if not band_floors.get(of):
            bad(name, f"has `of:` {of!r}, whose band_floors cell is empty", "a kind with floors: a kind with none has no band to fall below")
    kinds = sorted(band_floors) if of == ENDING_ALL_KINDS else [of]
    if not isinstance(band, str) or not any(band in (band_floors.get(k) or {}) for k in kinds):
        bad(name, f"names band {band!r}, which is not in the floors of `of:` {of!r}",
            f"a band of {of!r}'s `band_floors` cell: {sorted({b for k in kinds for b in (band_floors.get(k) or {})})}")
    return of


#: The `post`s an `offices.yaml` seat carries -- what an `endings` row's `post:` selector may name.
OFFICE_POSTS = frozenset(s.get("post") for s in OFFICES_SEATS)
ENDINGS = _load_endings(roster_map("endings", "members"), FACTIONS, RUNG_KINDS, OFFICE_POSTS)


#: `{alias: canonical}` over the `token_class: faction` rows -- the naming leaf's map, read where an authored
#: `faction:` string meets the roster (`cast.py` reads this same relation for a cast cell).
from engine.substrate import names as _faction_names  # noqa: E402

# #353 `:333` types a stance row `(referent, valence -5..+5, weight 0..5)`, and `queries/person_q.py
# ::stance_toward` sums `valence * weight` over the rows naming a candidate's subject. Five is that
# type's own bound, read off the row rather than chosen here.
STANCE_VALENCE_SCALE = 5   # [JUSTIFIED: #353 `:333` types the row `(referent, valence -5..+5, weight 0..5)` — the type's own bound, not a tuning; ED-IN-0229]
# The largest `valence * weight` one stance row can contribute (the weight's bound is the valence's):
# a bound derived from the row type, held beside the type's own constant. `regard` is normalised by it.
STANCE_MAX = STANCE_VALENCE_SCALE ** 2
FACTION_ALIAS = {a: c for a, c in _faction_names.ALIASES.items() if c in _faction_names.FACTIONS}


def office_faction(body: str | None, declared: str | None) -> str:
    """The faction an office belongs to: DERIVED from its canonical body where it has one,
    authored where canon gives its faction no organ.

    ⚠ ONE AUTHORED FIELD, TWO DERIVED, AND A DISAGREEMENT REFUSES. `office_bodies` already binds
    every body to its faction, so an overlay that names a `body` need not -- and may not -- name a
    different faction. A `Cardinal of Justice` seated in the Crown is a mis-seating, and it is
    exactly the kind of error a re-scaling pass makes at volume; without this it would be silent
    and would then read as canon.

    ⚠ AN ABSENT BODY IS NOT AN ERROR. The Restoration Movement's authority is *"informal"*
    (`worldbuilding_v30.md` §8) and canon gives it no organ, so such a case authors `faction`
    directly. That is a real gap in canon, carried as one rather than filled."""
    # CR-86 (ED-IN-0342): a faction named by an ALIAS (`Crown`, Valorsmark's) resolves to its canonical member
    # BEFORE it is compared with a body's derived faction, so `body: "Imperial Court"` with `faction: Crown`, legal
    # before CR-86, stays legal; the many corpus cases that say `faction: Crown` keep saying it.
    if isinstance(declared, str):
        declared = FACTION_ALIAS.get(declared, declared)
    if body is not None:
        require_member(
            body,
            BODY_FACTION,
            f"{body!r} is not a canonical body",
            "rosters.yaml -- office_bodies",
            law="Jordan 2026-09-02 -- systems/world is canon for organizations. Inventing a "
                "body here would be indistinguishable from canon to the next session",
            needs="name a body from `systems/world/`, or drop `body` and author `faction`")
        derived = BODY_FACTION[body]
        if declared is not None and declared != derived:
            raise Forbidden(
                f"office body {body!r} belongs to {derived!r}, not {declared!r}",
                "rosters.yaml -- office_bodies",
                needs="drop the `faction:` field; it derives from `body:`",
                law="H-99 -- one authored field, two derived. A body's faction is canon's, and a "
                    "disagreement is a mis-seating rather than a second opinion")
        return derived
    if declared is None:
        raise Unspecified(
            "an office names neither a `body` nor a `faction`", "the case overlay",
            needs="name a canonical body, or the faction directly where canon gives it no organ",
            law="H-99 -- an office belongs to something. §42.2's polarity rule: no evidence of "
                "belonging is a refusal, never a default faction")
    require_member(
        declared,
        FACTIONS,
        f"{declared!r} is not a canonical faction",
        "rosters.yaml -- factions",
        law="Jordan 2026-09-02 -- systems/world is canon for identity and names",
        needs="use a faction named in `systems/world/`")
    return declared


# `title_domain` -- a pure content read (`TITLE_DOMAINS`), not a verb, so it belongs beside the
# roster/content layer. ED-IN-0256 ruling (3) makes revocation *"rung above of same faction"* --
# structural, not a rank comparison. `boot/realm.py`'s office seating calls `title_domain` to
# decide who holds a titled seat and at which rung, and `Office.__post_init__`'s title-in-a-body
# refusal cannot be stated without it (see `state/carriers.py`).
# ⚠⚠ `TITLE_DOMAINS` READS `engine/season/offices.yaml: titles: domains:` -- see `_load_offices`
# above and `offices.yaml`'s own header.
def title_domain(post: Optional[str]) -> Optional[str]:
    """The rung kind a title governs, from `offices.yaml: titles: domains:`. `None` for a post
    that is not a title -- a Dicastery is an office, not a rank."""
    return TITLE_DOMAINS.get(str(post or ""))


# v11 CR-32 (B21c.01): THE RANK LADDERS, `offices.yaml: ladders:` -- a faction's posts, lowest first. The readers below answer from the module-level
# `LADDERS` at call time (so `{}` is the control: no post is stamped on a `hold`, shown in `marks` or ranked), and are the ONE place the shapes
# are read: `World._grant_remit` (the stamp), `epistemic._term_marks` (the show) and `queries/person_q.rank` (the order) ask these, never the dict.
class Ladder(NamedTuple):
    faction: str
    livery: bool
    posts: tuple


LADDERS = {lid: Ladder(row["faction"], row["livery"], tuple(row["posts"])) for lid, row in _OFFICES_DOC["ladders"].items()}


def ladder_stamp(post) -> Optional[str]:
    """The `post` a seat's grant carries (`Tenure.post`): the seat's own `post` where it is a ladder post or a title, else `None` -- and `None` for
    every seat while no ladder is declared, so a world without ladders carries the grant it always did."""
    if not LADDERS or not isinstance(post, str):
        return None
    return post if title_domain(post) is not None or any(post in lad.posts for lad in LADDERS.values()) else None


def shown_post(post) -> bool:
    """Does a witness see `post` on its holder (`marks`)? A title, and a post on a ladder whose `livery` is true; never a post only an unmarked
    ladder names (the Riskbreakers')."""
    if not LADDERS or not isinstance(post, str):
        return False
    return title_domain(post) is not None or any(lad.livery and post in lad.posts for lad in LADDERS.values())


def ladder_ordinals(posts) -> dict:
    """`{ladder id: ordinal}` over the ladders `posts` stand on (rank 0 first; the highest where one holds two posts of a ladder)."""
    out: dict = {}
    for lid, lad in LADDERS.items():
        at = [lad.posts.index(p) for p in posts if p in lad.posts]
        if at:
            out[lid] = max(at)
    return out


def title_ordinal(posts) -> Optional[int]:
    """The highest `rung_kinds` ordinal among the titles in `posts` (a title governs a rung kind), or `None` where none is a title."""
    at = [RUNG_KINDS.index(d) for d in (title_domain(p) for p in posts) if d is not None]
    return max(at) if at else None


def refuse_a_titled_post_off_its_rung(who: str, post, kind: str, rung_id: str) -> None:
    """THE ONE RULE THAT A TITLED POST STANDS AT THE RUNG KIND ITS TITLE GOVERNS (r2 `03` §A.8,
    re-homed from `Office.__post_init__`), beside `title_domain`, its one input. Raises `Forbidden`
    for a post that IS a title and stands at a rung of any other `kind`; a post that is not a title
    (a Dicastery, an organ) stands anywhere. `who` names the seat in the refusal, `rung_id` the
    rung it was given. Two seaters call it so neither keeps a copy: `boot/realm.py::
    seat_anchor` (an `offices.yaml` row) and `harness/corpus_run.py::_seat_office` (a corpus
    overlay's `office:`) -- without it a cast entry `{post: Duke}` would seat a Duke at a hearth,
    whose purview is then the hearth's, which is canon inverted by a data-entry slip."""
    dom = title_domain(post)
    if dom is not None and kind != dom:
        raise Forbidden(
            f"{who} names the TITLE {post!r} and stands at a {kind!r} rung ({rung_id!r}); the "
            f"title governs a {dom!r}", "offices.yaml -- titles vs rung",
            needs="a rung of the kind the title governs",
            law="r2 03 §A.8 -- a titled post sits at the rung its title governs, never a rung "
                "above or below it")
