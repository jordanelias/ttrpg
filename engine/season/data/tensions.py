"""`season.data.tensions` -- THE TENSIONS DECK'S ONE LOADER (B12b.45, CL-EVENTS commit (3)).

`engine/season/tensions.yaml` authors the cards; `boot/realm.py::build_realm(tensions=True)` draws ONE at the world's making and applies it.
A TENSION is a strain drawn at the world's making that sets some people's aims (`rosters.yaml: tension_effects`' note); it is read once, at
build, as is one card of the `grievance` family, an old wrong somebody knows of. The cards of `deck/*.yaml` whose family is one of `DRAWN_FAMILIES` are drawn each season at MATTER. This module READS and VALIDATES and, given a picker, fills a card's `choose_one` lists; it draws nothing
(the draw is the realm's, keyed on the world seed) and guesses nothing. Every name a card carries is resolved against the one owner of that fact,
and a card that does not resolve is REFUSED by name, never skipped or coerced (`data/goals.py`'s line, one layer down):

  * a key outside the schema (`id`, `family`, `text`, `source`, `effects`, and for a drawn family `scale`, `where`, `learns`) -- a date, deadline or firing condition, an outcome, a write to standing, a seat,
    a tenure or a stance, `closing`, `successor`, `deal` -- is refused, naming it (M20's line applied to a card);
  * an effect `kind:` is a member of `rosters.yaml: tension_effects`; its own keys are the kind's and no others;
  * a `goal` effect's row is parsed TOGETHER WITH `goals.yaml`'s rows by `data/goals.py::parse` -- ONE VALIDATOR, so a seat, an org, a `derives`
    parent and an id (which may not repeat a `goals.yaml` id) resolve in one pass and refuse in goals' own words, law string and all;
  * a `yield_scale` effect's territory is a territory of `data/geography.py`, its scale a finite number above zero, and a territory is scaled
    once per card;
  * `{choose_one: [a, b, ...]}` stands for one of its values wherever a value stands in a goal row; it may not be empty, and EVERY combination of
    picks is parsed, so no draw can reach a card the loader did not accept.
"""
from __future__ import annotations

import contextlib
import itertools
import math
from dataclasses import dataclass
from typing import Optional

from . import claims_seed, files
from .fixtures import DEFAULT_FIXTURES
from . import goals as goals_data
from .geography import geography
from .rosters import SEAT_ROW_BY_ID, TROUBLE_KINDS, load_yaml, read_fragments, require_member, roster, territory_rung_id
from ..gaps import Forbidden, Unspecified

TENSIONS_YAML = files.TENSIONS_YAML
DECK_DIR = files.DECK_DIR

_LAW = ("B12b.45 (CL-EVENTS commit (3)) -- a Tensions card is authored in tensions.yaml and names what is strained at the world's making, "
        "never what happens")
_NOT_DATA = ("a date, a deadline or a firing condition, an outcome, a write to standing, a seat, a tenure or a stance of a person, and a "
             "`closing`, `successor` or `deal` key are not data of a card")

#: THE EVENT KINDS A FALLEN CARD IS: `card.spell` where it sets the year's spell, `card.spread` where it falls on a territory and is told there,
#: `card.drawn` otherwise. The three differ only in how far the news goes (`rosters.yaml: event_reach`) and in what reads them back.
CARD_DRAWN, CARD_SPREAD, CARD_SPELL = "card.drawn", "card.spread", "card.spell"
CARD_KINDS = (CARD_DRAWN, CARD_SPREAD, CARD_SPELL)
CARD_PREDICATE = "card"
#: v19 GATHERINGS: THE FAMILIES A TROUBLE CALLS, never drawn. Such a card is a `kind:` of `rosters.yaml: trouble_kinds` that plays a card, its sentence (`text:`) and the `question:` put to a gathering,
#: and nothing else (no `effects:`). `loop/matter.py::_trouble_cards` calls it: one `CARD_CALLED` Event when its trouble passes its line, and `loop/matter.py` logs `rosters.yaml: logged_kinds.card_closed`
#: when the trouble ends. `TROUBLE_PREDICATE:<kind>` is the claim its hearers take, its value the trouble's sides; `TROUBLE_DUE_PREDICATE:<kind>` the season its time runs out, where it has one.
CALLED_FAMILIES = ("strife",)
CARD_CALLED = "card.called"
#: v19 GATHERINGS (C): the card was left unanswered. `TROUBLE_UNANSWERED_PREDICATE:<kind>` is the claim its hearers take, its value who left it.
CARD_UNANSWERED, TROUBLE_UNANSWERED_PREDICATE = "card.unanswered", "trouble_unanswered"
TROUBLE_PREDICATE, TROUBLE_DUE_PREDICATE = "trouble", "trouble_due"
#: THE EFFECTS THAT FALL ON A DRAWN CARD'S OWN PLACE, and the kinds of place each can fall on.
PLACE_EFFECTS = {"store_share": ("settlement", "farming_territory"), "site_share": ("harbour_town", "farming_territory"),
                 "paper_to": ("seat",), "landings_short": ("harbour_town",), "road_days": ("territory", "settlement"), "body_step": ("household", "garrison"),
                 "garrison_loss": ("garrison",), "set_spell": ("territory", "farming_territory")}
#: E01 (DRW-1): THE FAMILIES MATTER DRAWS FROM IN PLAY. `tension` is drawn once at the world's making and `grievance` beside it (K11); neither is drawn here.
DRAWN_FAMILIES = ("weather", "sickness", "tear", "outside")
#: A CARD'S `where: {kind}` AND THE `scale:` IT MUST CARRY. The one closed list of kinds of place; `loop/matter.py::PLACE_FINDERS` finds them, and is held to
#: these names at import. No kind names a particular place. [ASSUMPTION; Jordan to correct: the list and each scale.]
PLACE_SCALES = {"territory": "territory", "farming_territory": "territory", "settlement": "settlement", "harbour_town": "settlement",
                "garrison": "settlement", "household": "household", "seat": "realm"}
#: THE CLOSED LIST OF CONDITIONS a card may put on its place, what the v17 cards need and no more; `loop/matter.py::PLACE_CONDITIONS` reads them.
CONDITIONS = ("not_poor_year", "stores_above_two_seasons", "hungry_and_lived_in", "borders_broken_site", "seat_held_free", "spring", "guest_from_a_sick_place", "winter", "spring_or_autumn")
#: THE KINDS OF PLACE EACH CONDITION CAN HOLD ON; any other pair would always pass or never pass, so it is refused.
CONDITION_KINDS = {"not_poor_year": ("territory", "farming_territory", "settlement", "harbour_town", "garrison", "household"),
                   "stores_above_two_seasons": ("settlement", "harbour_town", "garrison"), "hungry_and_lived_in": ("household",),
                   "borders_broken_site": ("territory", "farming_territory"), "seat_held_free": ("seat",),
                   "spring": ("territory", "farming_territory"), "guest_from_a_sick_place": ("household",),
                   "winter": ("territory",), "spring_or_autumn": ("settlement",)}
#: WHO IS TOLD WHICH CARD FELL: `place`, those who stand at the place's own rung and the seats over it; `addressee`, nobody by the card's own announcement (an effect tells him).
LEARNS = ("place", "addressee")
#: The kind of place a card names a seat for (an office is no person and no place).
SEAT_KIND = "seat"
# The one key a `choose_one` mapping carries; a mapping holding it with any other key is no pick, and is refused.
_PICK = "choose_one"


@dataclass(frozen=True)
class Card:
    """One validated `tensions.yaml` row. `goals` are the `goal` effects' rows as authored (a `{choose_one: [...]}` mapping still standing where one
    was written), `scales` the `yield_scale` effects as `((territory rung id, scale), ...)` sorted by rung, and `lists` the `choose_one` lists in
    the order the draw keys them (`(card id, ordinal)`)."""
    id: str
    text: str
    source: str
    goals: tuple
    scales: tuple
    lists: tuple
    family: str = "tension"
    seeds: tuple = ()      # `seed_fact` effects, as `claims_seed.SeedClaim`s
    spells: tuple = ()     # `set_spell` effects' obstacle terms (members of `Fixtures season_spell_draw`)
    scale: Optional[str] = None      # E01, of a card MATTER draws (`DRAWN_FAMILIES`): where it falls, what must hold there, and who is told
    place_kind: Optional[str] = None
    condition: Optional[str] = None
    seat: Optional[str] = None
    learns: Optional[str] = None
    effects: tuple = ()      # the effects that fall on the place: `((kind, {key: value}), ...)` (`PLACE_EFFECTS`; `set_spell` is in `spells`)
    trouble: Optional[str] = None     # of a CALLED card: the `trouble_kinds` member it is played for, and the question put to a gathering
    question: Optional[str] = None


@dataclass(frozen=True)
class Drawn:
    """A card applied: its id, its goals as `data/goals.py::Goal`s (every pick made), its scales and the claims it seeds (`claims_seed.SeedClaim`s)."""
    card: str
    goals: tuple
    yield_scale: tuple
    seeds: tuple = ()


def _refuse(cls, cid, what: str, needs: str):
    raise cls(f"tension {cid!r}: {what}", f"tensions.yaml -- {cid}", needs=needs, law=_LAW)


def _text(cid, row: dict, key: str) -> str:
    v = row.pop(key, None)
    if not isinstance(v, str) or not v.strip():
        _refuse(Unspecified, cid, f"carries no `{key}:` string", f"a non-empty `{key}:`")
    return v


def _lists(node, out: list) -> None:
    """Append every `choose_one` list under `node` to `out`, in document order; refuse an empty or malformed one."""
    if isinstance(node, dict):
        if _PICK in node:
            options = node[_PICK]
            if len(node) != 1 or not isinstance(options, list) or not options:
                raise Unspecified(f"`{_PICK}` is {node!r}, not the one key of a non-empty list", "tensions.yaml",
                                  needs=f"`{{{_PICK}: [a, b, ...]}}` with at least one value, and no other key beside it", law=_LAW)
            out.append(options)
            return
        for v in node.values():
            _lists(v, out)
    elif isinstance(node, list):
        for v in node:
            _lists(v, out)


def _filled(node, picks):
    """`node` with each `choose_one` mapping replaced by the next of `picks` (document order, as `_lists` found them)."""
    if isinstance(node, dict):
        if _PICK in node:
            return next(picks)
        return {k: _filled(v, picks) for k, v in node.items()}
    if isinstance(node, list):
        return [_filled(v, picks) for v in node]
    return node


def _goal_effect(cid, e: dict) -> dict:
    row = e.pop("goal", None)
    if not isinstance(row, dict):
        _refuse(Unspecified, cid, f"a `goal` effect's `goal:` is {row!r}, not a goals.yaml row", "`goal: {id: ..., org: ..., ...}`")
    return row


def _scale_effect(cid, e: dict, seen: set) -> tuple:
    territory, scale = e.pop("territory", None), e.pop("scale", None)
    if not isinstance(territory, str) or territory not in geography()["provinces"]:
        _refuse(Unspecified, cid, f"a `yield_scale` effect names the territory {territory!r}, which geography does not hold",
                "a territory code of `valoria_geography_v30.yaml: provinces`")
    if territory in seen:
        _refuse(Forbidden, cid, f"`yield_scale` scales {territory!r} twice", "one `yield_scale` per territory per card")
    if isinstance(scale, bool) or not isinstance(scale, (int, float)) or not math.isfinite(scale) or not scale > 0:
        _refuse(Unspecified, cid, f"a `yield_scale` effect's `scale:` is {scale!r}", "a finite number above 0")
    seen.add(territory)
    return territory_rung_id(territory), scale


def _goals_doc() -> dict:
    """`goals.yaml`, parsed raw: the document a card's goal rows are checked beside."""
    try:
        text = goals_data.GOALS_YAML.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise Unspecified(f"the goals file at {goals_data.GOALS_YAML}", "engine/season/goals.yaml",
                          needs="`goals: []` or a list of goal rows",
                          law="a card's goals are parsed beside goals.yaml's; none can be read from nothing") from exc
    return load_yaml(text) or {}


def _together(base: dict, rows: list) -> tuple:
    """`goals.yaml`'s document with `rows` appended to its goals, through `data/goals.py::parse`: the `Goal`s of `rows` alone, in order."""
    out = goals_data.parse({**base, "goals": [*(base.get("goals") or []), *rows]})
    return tuple(out[len(base.get("goals") or []):])


def _placed(cid, family: str, left: dict) -> tuple:
    """`(scale, kind, condition, seat, learns)` popped from `left`. A card of a `DRAWN_FAMILIES` family carries `scale:`, `where:` and `learns:`; any other
    family carries none of them (they stay in `left` and are refused as keys a card does not read)."""
    if family not in DRAWN_FAMILIES:
        return None, None, None, None, None
    scale, where, learns = left.pop("scale", None), left.pop("where", None), left.pop("learns", None)
    if not isinstance(where, dict):
        _refuse(Unspecified, cid, f"`where:` is {where!r}", "`where: {kind: <a kind of place>, condition: <a condition, or left out>}`")
    where = dict(where)
    kind, condition = where.pop("kind", None), where.pop("condition", None)
    require_member(kind, tuple(PLACE_SCALES), f"tension {cid!r}: `where.kind` {kind!r} is no kind of place", f"tensions.yaml -- {cid}", law=_LAW)
    if condition is not None:
        require_member(condition, CONDITIONS, f"tension {cid!r}: `where.condition` {condition!r} is not a condition", f"tensions.yaml -- {cid}", law=_LAW)
        if kind not in CONDITION_KINDS[condition]:
            _refuse(Unspecified, cid, f"`where.condition` {condition!r} cannot hold on the kind {kind!r}", f"one of the kinds {list(CONDITION_KINDS[condition])}")
    seat = where.pop("seat", None) if kind == SEAT_KIND else None
    if where:
        _refuse(Forbidden, cid, f"`where:` carries {sorted(map(str, where))}; a card names a kind of place and never a particular one",
                "`kind:`, `condition:`, and `seat:` for the kind `seat`")
    if kind == SEAT_KIND and seat not in SEAT_ROW_BY_ID:
        _refuse(Unspecified, cid, f"`where.seat` is {seat!r}, no seat of `offices.yaml`", "`seat: <an office id>`")
    if scale != PLACE_SCALES[kind]:
        _refuse(Unspecified, cid, f"`scale:` is {scale!r}", f"{PLACE_SCALES[kind]!r}, the scale of the kind {kind!r}")
    require_member(learns, LEARNS, f"tension {cid!r}: `learns:` {learns!r} is not one of {list(LEARNS)}", f"tensions.yaml -- {cid}", law=_LAW)
    return scale, kind, condition, seat, learns


def _share(cid, kind: str, left: dict) -> int:
    v = left.pop("per_mille", None)
    if isinstance(v, bool) or not isinstance(v, int) or not 0 < v <= 1000:
        _refuse(Unspecified, cid, f"a `{kind}` effect's `per_mille:` is {v!r}", "a whole number from 1 to 1000")
    return v


def _place_effect(cid, kind: str, left: dict, place_kind: str) -> dict:
    """The keys of one `PLACE_EFFECTS` effect, popped from `left` and checked against their owners."""
    if kind == "body_step":
        return {}
    if kind == "garrison_loss":
        return {"per_mille": _share(cid, kind, left)}
    if kind == "store_share":
        store = left.pop("store", None)
        require_member(store, roster("matter_kinds"), f"tension {cid!r}: `store:` {store!r} is no matter kind", f"tensions.yaml -- {cid}", law=_LAW)
        return {"store": store, "per_mille": _share(cid, kind, left)}
    if kind == "landings_short":
        return {"per_mille": _share(cid, kind, left)}
    if kind == "road_days":          # `times:` the days, or `legs:` more; and what a late traveller is told
        why, times, legs = left.pop("why", None), left.pop("times", None), left.pop("legs", None)
        n = times if times is not None else legs
        if not (isinstance(why, str) and why.strip() and (times is None) != (legs is None) and type(n) is int and n >= (2 if times is not None else 1)):
            _refuse(Unspecified, cid, f"a `road_days` effect has `times:` {times!r}, `legs:` {legs!r}, `why:` {why!r}", "one of `times:` (2 or more) or `legs:` (1 or more), and a `why:`")
        return {"why": why, **({"times": times} if times is not None else {"legs": legs})}
    if kind == "paper_to":
        terms = left.pop("terms", None)
        if not (isinstance(terms, list) and terms and all(t in SEAT_ROW_BY_ID for t in terms)):
            _refuse(Unspecified, cid, f"a `paper_to` effect's `terms:` is {terms!r}", "a list of office ids of `offices.yaml`")
        return {"terms": tuple(terms)}
    site = left.pop("site", None)          # `site_share`
    want = {"harbour_town": "harbour", "farming_territory": "field"}[place_kind]
    if site != want:
        _refuse(Unspecified, cid, f"a `site_share` effect's `site:` is {site!r} on a card that falls on {place_kind!r}", f"`{want}`")
    return {"site": site, "per_mille": _share(cid, kind, left)}


def _called(cid, family: str, text: str, source: str, left: dict) -> Card:
    """A card a trouble calls: `kind`, the sentence and the `question`. Any other key -- an effect, a date, an outcome -- is refused."""
    kind = left.pop("kind", None)
    if kind not in TROUBLE_KINDS or TROUBLE_KINDS[kind].card is None:
        _refuse(Unspecified, cid, f"`kind:` is {kind!r}", "a `rosters.yaml: trouble_kinds` member that plays a card")
    question = _text(cid, left, "question")
    if left:
        _refuse(Forbidden, cid, f"carries {sorted(map(str, left))}, which a called card does not read", f"a called card is its id, family, kind, text, question and source ({_NOT_DATA})")
    return Card(cid, text, source, (), (), (), family, trouble=kind, question=question)


def _card(row, base: dict) -> Card:
    if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
        raise Unspecified(f"a card is {row!r}, with no `id:` string", "tensions.yaml", needs="a unique `id:`", law=_LAW)
    left = dict(row)
    cid = left.pop("id")
    text, source = _text(cid, left, "text"), _text(cid, left, "source")
    family = left.pop("family", "tension")
    require_member(family, roster("card_families"), f"tension {cid!r}: family {family!r} is not rostered", f"tensions.yaml -- {cid}", law=_LAW)
    if family in CALLED_FAMILIES:
        return _called(cid, family, text, source, left)
    effects = left.pop("effects", None)
    scale, place_kind, condition, seat, learns = _placed(cid, family, left)
    if left:
        _refuse(Forbidden, cid, f"carries {sorted(map(str, left))}, which a card does not read",
                f"a card is its id, family, text, source and effects (and, where MATTER draws it, `scale`, `where`, `learns`) and nothing else ({_NOT_DATA})")
    if not isinstance(effects, list):
        _refuse(Unspecified, cid, f"`effects:` is {effects!r}, not a list", "`effects: []` or a list of effects")
    kinds = roster("tension_effects")
    goals, scales, seen, seeds, spells, falls = [], [], set(), [], [], []
    for e in effects:
        if not isinstance(e, dict):
            _refuse(Unspecified, cid, f"an effect is {e!r}, not a mapping", "`{kind: <tension_effects member>, ...}`")
        left = dict(e)
        kind = left.pop("kind", None)
        require_member(kind, kinds, f"tension {cid!r}: effect kind {kind!r} is not rostered", f"tensions.yaml -- {cid}", law=_LAW)
        if kind in ("seed_fact", "set_spell") and family == "tension":
            _refuse(Forbidden, cid, f"a `{kind}` effect on a tension card, which the world's making would draw and not apply",
                    "a card of another family, in deck/*.yaml")
        if family in DRAWN_FAMILIES and kind in ("goal", "seed_fact", "yield_scale"):
            _refuse(Forbidden, cid, f"a `{kind}` effect on a card MATTER draws names a person or a particular territory",
                    "an effect that falls on the card's own place")
        if kind in PLACE_EFFECTS and place_kind not in PLACE_EFFECTS[kind]:
            _refuse(Forbidden, cid, f"a `{kind}` effect on a card that falls on {place_kind!r}",
                    f"a card MATTER draws whose `where.kind` is one of {list(PLACE_EFFECTS[kind])}")
        if kind == "set_spell" and learns != "place":
            _refuse(Forbidden, cid, "a `set_spell` card with `learns:` other than `place`", "`learns: place`: a poor year is felt by all who live in it")
        if family == "grievance" and kind == "yield_scale":
            _refuse(Forbidden, cid, "a `yield_scale` effect on a grievance card", "a claim (`seed_fact`) and an aim about it (`goal`)")
        if kind == "goal":
            goals.append(_goal_effect(cid, left))
        elif kind == "seed_fact":
            row = {k: left.pop(k) for k in ("holders", "subject", "predicate", "value") if k in left}
            seeds.append(claims_seed.claim_of({"id": f"{cid}/{len(seeds)}", "source": source, **row}))
        elif kind == "set_spell":
            spell, terms = left.pop("spell", None), DEFAULT_FIXTURES.get("season_spell_draw")
            if isinstance(spell, bool) or not terms or spell != max(terms):
                _refuse(Unspecified, cid, f"a `set_spell` effect's `spell:` is {spell!r}",
                        f"the largest of `season_spell_draw` {list(terms)}: a drought is the poorest year")
            spells.append(spell)
        elif kind in PLACE_EFFECTS:
            falls.append((kind, _place_effect(cid, kind, left, place_kind)))
        else:
            scales.append(_scale_effect(cid, left, seen))
        if left:
            _refuse(Forbidden, cid, f"a `{kind}` effect carries {sorted(map(str, left))}, which it does not read",
                    f"an effect is its `kind:` and the kind's own keys and nothing else ({_NOT_DATA})")
    lists: list = []
    _lists(goals, lists)
    for combo in itertools.product(*(range(len(o)) for o in lists)):
        picks = iter(lists[i][j] for i, j in enumerate(combo))
        _together(base, _filled(goals, picks))
    return Card(cid, text, source, tuple(goals), tuple(sorted(scales)), tuple(tuple(o) for o in lists), family, tuple(seeds), tuple(spells),
                scale, place_kind, condition, seat, learns, tuple(falls))


def parse(doc, goals_doc: Optional[dict] = None) -> tuple:
    """`doc` (a parsed `tensions.yaml`) as `Card`s in file order; raise on the first card that breaks the schema. `tensions: []` is the shipped
    state and loads to `()`. `goals_doc` (default: `goals.yaml`, read raw) is the document a card's goal rows are parsed beside."""
    rows = doc.get("tensions") if isinstance(doc, dict) else None
    if not isinstance(rows, list):
        raise Unspecified("tensions.yaml has no `tensions:` list", "tensions.yaml", needs="`tensions: []` or a list of cards", law=_LAW)
    stray = sorted(str(k) for k in doc if k != "tensions")
    if stray:
        raise Forbidden(f"tensions.yaml carries the top-level key(s) {stray}", "tensions.yaml", needs="`tensions:` only", law=_LAW)
    ids = [r.get("id") for r in rows if isinstance(r, dict)]
    for cid in ids:
        if ids.count(cid) > 1:
            _refuse(Forbidden, cid, "more than one card carries this id", "one card per `id`")
    base = _goals_doc() if goals_doc is None else goals_doc
    out = tuple(_card(r, base) for r in rows)
    called = [c.trouble for c in out if c.trouble is not None]
    for c in out:
        if c.trouble is not None and called.count(c.trouble) > 1:
            _refuse(Forbidden, c.id, f"more than one card is called for the kind {c.trouble!r}", "one called card per kind")
    named = [(g["id"], c.id) for c in out for g in c.goals if isinstance(g.get("id"), str)]
    for gid, cid in named:
        if any(other == gid and card != cid for other, card in named):
            _refuse(Forbidden, cid, f"carries the goal id {gid!r} another card carries too (a tension and a grievance are applied together)", "one card per goal id")
    return out


def resolve(card: Card, pick, goals_doc: Optional[dict] = None) -> Drawn:
    """`card` with every `choose_one` list answered by `pick(card id, ordinal, options)` (the draw is the caller's), its goal rows made `Goal`s by
    `data/goals.py::parse` beside `goals.yaml`'s, and its scales as `Fixtures territory_yield_scale` holds them."""
    chosen = iter([pick(card.id, i, options) for i, options in enumerate(card.lists)])
    rows = _filled(list(card.goals), chosen)
    base = _goals_doc() if goals_doc is None else goals_doc
    return Drawn(card.id, _together(base, rows), card.scales, card.seeds)


_CACHE: Optional[tuple] = None
_DECK: Optional[tuple] = None


def cards() -> tuple:
    """Every card, in file order, read once and kept. Raises `Unspecified` rather than returning `()` if the file is absent: a deck read from
    nothing cannot be told from a deck authored empty."""
    global _CACHE
    if _CACHE is None:
        try:
            text = TENSIONS_YAML.read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            raise Unspecified(f"the tensions file at {TENSIONS_YAML}", "engine/season/tensions.yaml", needs="`tensions: []` or a list of cards",
                              law="a deck read from nothing cannot be told from a deck authored empty") from exc
        _CACHE = parse(load_yaml(text) or {})
    return _CACHE


def deck() -> tuple:
    """Every card of the whole deck: `tensions.yaml`'s, then `deck/*.yaml`'s (`cards:`) in file-name order, under one schema, an id met twice
    refused. The world's making draws one tension from `cards()` and one grievance from here; MATTER draws the `DRAWN_FAMILIES` from here."""
    global _DECK
    if _DECK is None:
        rows = list((load_yaml(TENSIONS_YAML.read_text(encoding="utf-8")) or {}).get("tensions") or [])
        for _, more in read_fragments(DECK_DIR, {"cards": list}):
            for row in more.get("cards") or []:
                if not isinstance(row, dict) or row.get("family") in (None, "tension"):
                    raise Unspecified(f"a fragment card is {row!r}", "deck/*.yaml", needs="a `family:` other than `tension`",
                                      law="X1 -- the tension family is tensions.yaml's; a fragment card says which family it is")
                rows.append(row)
        _DECK = parse({"tensions": rows})
    return _DECK


def load() -> tuple:
    """`data.load_all`'s handle on this loader: read the file now, so a malformed card refuses at the one entry rather than at the first world
    that draws one. The same cache `cards()` fills."""
    cards()         # first: an absent `tensions.yaml` refuses by name
    deck()
    return cards()


def called() -> dict:
    """`{trouble kind: the card it calls}`, read off the deck."""
    return {c.trouble: c for c in deck() if c.trouble is not None}


def card_of(predicate) -> Optional[Card]:
    """The deck's card a fallen card's Observation names (`card:<id>`), or `None` for any other predicate."""
    stem, _, cid = str(predicate).partition(":")
    return next((c for c in deck() if c.id == cid), None) if stem == CARD_PREDICATE else None


@contextlib.contextmanager
def deck_replaced(rows: tuple = ()):
    """`cards_replaced`'s twin for the whole deck: what `deck()` sees, swapped for the block and restored after."""
    global _DECK
    saved, _DECK = _DECK, rows
    try:
        yield
    finally:
        _DECK = saved


@contextlib.contextmanager
def cards_replaced(rows: tuple = ()):
    """The deck the reader sees, swapped for `rows` (`Card`s from `parse`) for the block and restored after: the one place that touches the cache."""
    global _CACHE
    saved, _CACHE = _CACHE, rows
    try:
        yield
    finally:
        _CACHE = saved
