"""`harness.whole_view` -- THE WHOLE RECORD OF A PLAYED WORLD, from the era down to one act (the Chronicle, `proposals/2027-01-01-chronicle.md` section 1; ED-WR-0132).

A reader over a finished World. It changes nothing in it, no choice consults it, and it knows everything that is so, whoever knows it in the world: it is for the director and for development, and is
closed to a player in play (A-49). What happened is read off the log and the act store; how things stood at each season's close is read off the dated readings (`World.readings`), never worked out again.
`record(w, names)` gives it as plain data, and `record_page.page` makes one page of it that needs nothing else (`whole_view.html`, which holds every word that is the page's own).

`python -m engine.season.harness.whole_view --seed 1 --seasons 4 --out FILE.html`
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
from typing import Optional

from ..data import tensions
from ..data.rosters import FACTION_BY_PROP, SEASONS_OF_YEAR
from ..data.states import FIGURES, TROUBLE_KINDS
from ..queries import states_q, trouble_q, world_q
from ..state.carriers import subject_of
from ..state.ledgers import present_confidence
from . import chronicle as CH
from . import matters
from .act_render import Words
from .known import beside
from .record_page import page, played

PAGE = Path(__file__).with_suffix(".html")

#: The figure a write moves, by the field written: what lets a crossing name the act that made it. A figure worked out from many things at once has none.
MOVED_BY = {"body": "health", "scar": "scars", "condition": "building"}

#: The kinds by which a court opens a matter, and by which it decides one or sends it away.
JUDGED = ("case.opened", "matter.determined", "matter.dismissed")

#: The figures read only of whoever holds a post, or only of a town where somebody needs food: left out of a reading, they say nothing of how things stood.
SILENT_WHEN_ABSENT = frozenset(("ill_will", "wrongs_by_own_side", "food_on_hand", "food_within_reach"))


def _num(v):
    return round(v, 2) if isinstance(v, float) else v


def _courses(w) -> dict:
    """`{figure: {whose: [its value at each reading, None where it was left out]}}`."""
    out: dict = {name: defaultdict(lambda: [None] * len(w.readings)) for name in FIGURES}
    for i, r in enumerate(w.readings):
        for name, held in r["figures"].items():
            for whose, v in held.items():
                out[name][whose][i] = _num(v)
    return out


def _from_to(c) -> list:
    """What a write took a figure of `MOVED_BY` from and to, `[]` where it does not say: a number, or of the wounds to each belief the greatest. Health may be written with its ceiling after it, and
    a skill is written to the same field as health, as a table: it is no health."""
    ends = [p[1] for p in c.delta if isinstance(p, tuple) and len(p) > 1] if isinstance(c.delta, tuple) and c.field in MOVED_BY else []
    ends = [max(v.values(), default=0) if c.field == "scar" and isinstance(v, dict) else v for v in ends]
    return ends if len(ends) == 2 and all(isinstance(v, int) for v in ends) else []


def crossings(w, moved: Optional[dict] = None) -> list:
    """`[(figure, whose, line, the reading it is first seen in, True where the line was reached and False where it was left, what did it or None)]` between each two readings. A figure left out of a
    reading stood at its ordinary value, on the near side of every line, if whoever it is of was there at all: if some figure of the same level names them in that reading. Else nothing is said of it,
    for a death is no recovery; nor of a figure in `SILENT_WHEN_ABSENT`, so a line first reached as somebody takes up a post is not seen. `moved` is `{(figure, whose, season): [(the act, what it
    took the figure from, and to)]}`: the act named is the last whose own write passed the line."""
    there = [{(FIGURES[f].level, whose) for f, held in r["figures"].items() for whose in held} for r in w.readings]
    out = []
    for i in range(1, len(w.readings)):
        was, now = (w.readings[k]["figures"] for k in (i - 1, i))
        for name, fig in FIGURES.items():
            for whose in sorted({*was[name], *now[name]}) if fig.lines else ():
                if (fig.level, whose) not in there[i - 1] & there[i] or name in SILENT_WHEN_ABSENT and not (whose in was[name] and whose in now[name]):
                    continue
                for line, at in fig.lines.items():
                    at = at[0] / at[1] if isinstance(at, tuple) else at
                    over = lambda v: v is not None and (v >= at if fig.side == "up" else v <= at)
                    past = over(now[name].get(whose))
                    if over(was[name].get(whose)) != past:
                        by = [k for k, a, b in (moved or {}).get((name, whose, w.readings[i]["season"]), ()) if over(a) != past and over(b) == past]
                        out.append((name, whose, line, i, past, by[-1] if by else None))
    return out


def _field(c, season: int, tenures: dict) -> str:
    """The field a write moved, by what it was: a skill, not health, where the body's table of skills was written; and a hold or an oath begun, not ended, where its end was written as it opened."""
    if c.field == "body" and isinstance(c.delta, tuple) and any(isinstance(p, tuple) and len(p) > 1 and isinstance(p[1], dict) for p in c.delta):
        return "capability"
    t = tenures.get(c.subject) if c.field == "until" else None
    if t is not None and t.since == season:
        return "since" if t.until != season else "within"
    return c.field


def _acts(w, words: Words) -> tuple:
    """`({item: its row}, {Event id: its item})`. An ITEM is one act with everything it did, or one Event no act caused."""
    act_of, items, item_of, kind_of = CH._act_of(w), {}, {}, {e.id: e.kind for e in w.log}
    for e in w.log:
        if not e.changes and not e.observed and e.id not in act_of and e.causes and e.causes[0] in item_of:
            item_of[e.id] = item_of[e.causes[0]]                # it names nothing of its own: only that what caused it passed a floor
        elif e.kind != "claim.deposited":
            a = act_of.get(e.id)
            k = a.id if a is not None else e.id
            items.setdefault(k, (a, []))[1].append(e)
            item_of[e.id] = k
    decay = w.fixtures.claim_decay()
    holder = {c.id: p.id for p in w.persons.values() for c in p.ledger if present_confidence(c.confidence, c.when, w.tick, decay) > 0}
    know = defaultdict(set)                 # who saw it or found it out; whoever was told of it holds a claim of the telling
    for claim, k in CH._deposited_from(w.log, item_of, holder):
        know[k].add(holder[claim])
    cards, size = {c.id: c.text for c in tensions.deck()}, words.t.weights
    rows = {}
    for k, (a, events) in items.items():
        e = max(events, key=lambda e: (e.kind in matters.FIRST, e.kind not in matters.ASIDE, size.get(e.kind, 0)))
        if e.kind == "card.drawn" and e.observed:
            text = f"At {words.name(e.observed[0].subject)}, {cards.get(str(e.observed[0].predicate).partition(':')[2], 'something befell the place')}"
        elif e.kind in (trouble_q.STRIFE_TOLD, trouble_q.STRIFE_CONFIDED):
            text = words.card(e)
        elif a is not None:
            text = words.act(a, e.kind, e.changes[0].subject if e.changes else None, tuple(c.subject for c in e.changes))
        elif e.kind == "body.changed" and (health := next((o for o in e.observed if o.predicate == "body"), None)) is not None:
            text = f"{words.name(health.subject)}'s health came to {health.value}"                        # up or down: the Event says only where it came to
        else:
            text = words.fact(e.kind, "", words.name(CH._about_of(e)) if CH._about_of(e) else "", "")
        why = [f"because {said}" for said in words.because(a.decided.split("+"))] if a is not None and a.decided else []
        asked = getattr(w.acts.scene_of(a.id), "occasion", None) if a is not None else None
        aim = None
        if asked is not None and asked.source == "need" and asked.about in w.propositions and subject_of(a) in asked.asked_about():     # else the aim is not what this act was about
            aim = asked.about
            why.insert(0, f"in pursuit of {words.proposition(aim)}")
        if a is not None and a.prompt:
            led = [a.prompt]
        else:                      # what befalls by the season (a card, a wearing away, a term's end) cites its own last time, which did not cause it
            led = [c for c in events[0].causes if a is not None or kind_of.get(c) != events[0].kind]
        rows[k] = {"text": text[:1].upper() + text[1:], "season": events[0].emitted_at, "who": a.actor if a is not None else None,
                   "place": words.where(a.actor, events[0].emitted_at) if a is not None else words.place(CH._about_of(e) or ""), "why": list(dict.fromkeys(why)), "aim": aim,
                   "led": [u for u in dict.fromkeys(item_of.get(c, c) for c in led) if u in items and u != k],
                   "changed": [[words.name(c.subject), _field(c, x.emitted_at, words.tenures), *_from_to(c)] for x in events for c in x.changes],
                   "know": len(know[k]), "size": max(size.get(x.kind, 0) for x in events), "kinds": sorted({x.kind for x in events} & set(JUDGED)),
                   "told": matters.facts(words, a, {x.kind for x in events}) if a is not None else []}
    return rows, item_of


def _troubles(w, words: Words, item_of: dict, acts: dict) -> list:
    """Every trouble the record holds, each with the one it grew from (`root`), and any that stood at a season's close and that the record no longer shows, marked `lost` with the last season it stood."""
    why = {e.id: o.value for e in w.log for o in e.observed if o.predicate == world_q.HUNGER_CAUSE}
    rows = trouble_q.every_trouble(w, w.tick - 1)          # as of the last season played: read a season later, a harvest not yet taken would count
    key = lambda t: (t.kind, t.place, t.sides, t.opened)
    at = {key(t): i for i, t in enumerate(rows)}
    told: dict = {}                                         # (place, the card's predicate) -> the items that told of it, or that it was over
    for _i, e in w.log.of_kinds((trouble_q.STRIFE_TOLD, trouble_q.STRIFE_CONFIDED)):
        told.setdefault((e.observed[0].subject, e.observed[0].predicate), []).append((e.emitted_at, item_of[e.id]))
    sits = lambda seat: held.subject if (held := world_q.hold_force(w, seat)) is not None else None
    led = defaultdict(set)                                  # item -> who did something because of it
    for a in acts.values():
        for u in a["led"] if a["who"] is not None else ():
            led[u].add(a["who"])
    out = []
    for t in rows:
        news = [i for season, i in told.get((trouble_q.card_subject(t), trouble_q.card_predicate(t)), ()) if season >= t.opened_season and (t.closed_season is None or season <= t.closed_season + 1)]
        people = {*t.sides, *(sits(x) for x in t.sides if x in w.offices)}
        took = sorted({x for u in (item_of.get(t.opened), *news) for x in led.get(u, ())} - people)
        row, over = TROUBLE_KINDS[t.kind], trouble_q.trouble_over(w, t, rows)
        out.append({"kind": t.kind, "deck": row.deck, "card": row.card, "place": t.place, "sides": list(t.sides), "opened": t.opened_season, "closed": t.closed_season,
                    "opener": item_of.get(t.opened), "closer": item_of.get(t.closed), "why": why.get(t.opened), "past": trouble_q.past_line(t, w.tick - 1), "line_season": trouble_q.line_season(t),
                    "deadline": trouble_q.deadline_of(w, t),
                    "told": news,
                    "took": [[x, words.shares(trouble_q.in_common(w, w.persons[x], t.place, t.sides, sits)) if x in w.persons else None] for x in took], "root": at[key(trouble_q.strife_of(w, t, rows))], "over": None if over is None else at.get(key(over))})
    last: dict = {}
    for r in w.readings:
        for kind, place, sides, opened, season in r["troubles"]:
            if (kind, place, sides, opened) not in at:
                last[kind, place, sides, opened] = season, r["season"]
    for (kind, place, sides, opened), (began, stood) in last.items():
        out.append({"kind": kind, "deck": TROUBLE_KINDS[kind].deck, "card": TROUBLE_KINDS[kind].card, "place": place, "sides": list(sides), "opened": began, "closed": stood, "opener": item_of.get(opened),
                    "closer": None, "why": why.get(opened), "past": None, "line_season": None, "deadline": None, "root": len(out), "over": None, "lost": True})
    return out


def _aims(w, words: Words) -> list:
    """`[who, the aim, its words, the first season of a stretch in which they were bound to it, the last, how it stands]`, one row a stretch, by `world_q.ambitions` as each season stood. How it stands: `held`
    where they pursue it now; `rests` where they are bound to it still and it is settled, or waits on another want of theirs; else `past`. The dead's are gone with them."""
    out = []
    for pid, p in sorted(w.persons.items()):
        if p.is_cohort:
            continue
        bound, now, runs = {t.object for t in p.tenures if t.kind == "commit" and t.live}, world_q.ambitions(w, p), {}
        for season in range(w.tick):
            for aim in world_q.ambitions(w, p, at=season):
                if runs.setdefault(aim, []) and runs[aim][-1][1] == season - 1:
                    runs[aim][-1][1] = season
                else:
                    runs[aim].append([season, season])
        out += [[pid, aim, words.proposition(aim), a, b, "past" if b < w.tick - 1 or aim not in bound else "held" if aim in now else "rests"] for aim, rs in runs.items() for a, b in rs]
    return out


def record(w, names: Optional[dict] = None) -> dict:
    """The whole record as plain data. `names` is `{person id: name}` of those who have died since, whom the world no longer holds."""
    words = Words(w, CH.telling(), names or {})
    acts, item_of = _acts(w, words)
    moved = defaultdict(list)
    for e in w.log:
        for c in e.changes if e.id in item_of else ():
            if ends := _from_to(c):
                moved[MOVED_BY[c.field], c.subject, e.emitted_at].append((item_of[e.id], *ends))
    courses, troubles = _courses(w), _troubles(w, words, item_of, acts)
    people = {pid: {"alive": pid in w.persons, "house": world_q.faction_holding(w, pid) if pid in w.persons else None}
              for pid in words.names if pid not in w.persons or not w.persons[pid].is_cohort}
    above = {r: next((x for x in world_q.ancestry(w, r) if x != r and x in w.rungs), None) for r in w.rungs}
    shown = {x for c in courses.values() for x in c} | {x for t in troubles for x in (t["place"], *t["sides"])} | set(w.rungs) | set(people) | set(FACTION_BY_PROP)
    shown |= {v for vs in courses["holder"].values() for v in vs if v}
    return {"seed": w.world_seed, "year": list(SEASONS_OF_YEAR), "played": w.tick, "first": w.readings[0]["season"],
            "counts": {"events": len(w.log), "acts": sum(a["who"] is not None for a in acts.values())},
            "figures": {k: {**f._asdict(), "lines": {n: v[0] / v[1] if isinstance(v, tuple) else v for n, v in f.lines.items()}} for k, f in FIGURES.items()},
            "courses": courses, "crossings": crossings(w, moved), "creeds": {k: _num(v) for k, v in states_q.realm_creed_shares(w).items()},
            "trouble_kinds": {k: {"deck": r.deck, "card": r.card, "line": r.line} for k, r in TROUBLE_KINDS.items()}, "troubles": troubles, "matters": matters.matters(words, item_of, {k: a["season"] for k, a in acts.items()}), "acts": acts, "aims": _aims(w, words),
            "judges": {a.id: (world_q.seat_faction(w, a.via) if a.via else world_q.faction_holding(w, a.actor)) or "" for a in w.acts if a.id in acts and acts[a.id]["kinds"]},
            "places": {r: {"kind": g.kind, "above": above[r]} for r, g in w.rungs.items()}, "people": people, "names": {x: words.name(x) for x in sorted(map(str, shown))}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.whole_view", description="Play a world with nobody at the seat and write its whole record as one page.")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--cap", type=int, default=None, help="build_realm's cast cap; omitted, the full realm")
    ap.add_argument("--lived", nargs="+", metavar="PERSON", help="whom a player has been in it: the world is taken as given up, and what they believed is set beside what was so")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    w, names = played(args.seed, args.seasons, args.cap)
    data = record(w, names)
    if args.lived:
        data["believed"] = beside(w, tuple(args.lived), "given up", Words(w, CH.telling(), names))
    args.out.write_text(page(data, PAGE), encoding="utf-8")
    print(f"{args.out}: {args.out.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
