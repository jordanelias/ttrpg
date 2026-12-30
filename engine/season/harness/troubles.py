"""`harness.troubles` -- HOW OFTEN EACH KIND OF TROUBLE PASSES ITS LINE, AND WHETHER IT IS ONLY A DATE (strife decks S1).

An INSTRUMENT, like `harness/strife.py`: it reads the log and the world and writes nothing, so it moves no hash. After each season it reads `world_q.every_trouble` as of the season just
closed and counts the troubles that passed their line (`rosters.yaml: trouble_kinds`) in it, each spell once: a kind, a place and its sides that stood past the line last season pass nothing new.

    by season   how many passed in each season, summed over the worlds
    a world     how many passed in each world
    everywhere  of those, how many passed at the same place, between the same sides, in the same season in EVERY world: a line all of whose crossings are so is a DATE, and is struck
    open        the most that stood past the line at once, in any one world
    of its own  how many were over no other trouble (`world_q.trouble_over`)
    heard       of those at a place somebody holds, how many its holder had heard of when the season closed, and by the last season

It also prints, for each season of each world, how many troubles that play a card passed their line, and in how many STRIFES (`world_q.strife_of`: troubles over one root) they were; and, over all the
seasons, how many strifes of each deck there were, and the most troubles one gathered.

And what the cards led to (v19 GATHERINGS), for each world: cards called, gatherings called on one, the DECISIONS made at one (an act by whoever is looked to that cites the gathering; of those, the refusals to
somebody who asked), each by kind; and, FOR THE CONTROL, the acts of the same verbs, by the same holders, about the same troubles, per season a card stood open, whether or not a gathering was called. Who is
looked to is read here the same way on every tree (every holder of a seat over the place that may convene, and a person the trouble names), so the control runs on a tree without the gathering.

    python -m engine.season.harness.troubles <seasons> <seed> [seed ...]
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from typing import NamedTuple, Optional

from ..boot.realm import build_realm
from ..data import tensions as tensions_data
from ..data.rosters import CARD_CLOSED, TROUBLE_KINDS
from ..data.verbs import CONVENING_REMIT_ACTS
from ..queries import world_q
from . import populated


class Passed(NamedTuple):
    """One trouble that passed its line: `over` is the kind it is over; `held`, that somebody holds its place; `at_once`, that they had heard of it when the season
    closed, and `heard`, by the last season; `strife`, the root of its strife: its kind and the Event that opened it."""
    kind: str
    place: Optional[str]
    level: str
    sides: tuple
    season: int
    over: Optional[str]
    held: bool
    at_once: bool
    heard: bool
    strife: tuple


def _holder(w, place: Optional[str]):
    held = world_q.governing_hold(w, place) if place in w.rungs else None
    return w.persons.get(held.subject) if held is not None else None


def level_of(w, kind: str, place: Optional[str]) -> str:
    """The kind of land a kind counted over lands stands in; blank for every other."""
    return w.rungs[place].kind if "of" in TROUBLE_KINDS[kind].line and place in w.rungs else ""


def read(w, now: int, stood: set) -> tuple:
    """`(every trouble, those that passed their line in the season `now`, the keys of those standing past it, how many stand of each kind at each level)`; `stood` is last season's keys."""
    rows = world_q.every_trouble(w, now)
    past = [t for t in rows if world_q.past_line(t, now)]
    key = lambda t: t[:3]
    standing = {key(t) for t in past if t.closed_season is None}
    new = [t for t in past if world_q.line_season(t) == now and key(t) not in stood]
    return rows, list(dict.fromkeys(new)), standing, Counter((k, level_of(w, k, place)) for k, place, _ in standing)


#: THE VERBS THAT ANSWER A CARD'S QUESTION (`rosters.yaml: occasion_answers`, the `gathering_*` rows), written out so the control reads the same on a tree without those rows.
ANSWERS = ("confer", "succeed", "determine", "evade / defy", "march", "covenant", "dispatch", "discharge_troops", "issue", "open_case", "pardon", "revoke", "petition", "surrender")
_REFUSED = (".refused", ".unauthorized", ".unlicensed")


def looked_to(w, c) -> set:
    held = (world_q.hold_force(w, s) for s in world_q.seats_over(w, c.place))
    return {t.subject for t in held if t is not None and not CONVENING_REMIT_ACTS.isdisjoint(t.granted_acts)} | {x for x in c.sides if x in w.persons and c.kind == "plea_unanswered"}


def about(w, a, c) -> bool:
    """Is the act `a` about the trouble of the card `c`: it names its place or a side of it, or a petition from or on its place."""
    d = a.payload if isinstance(a.payload, dict) else {}
    named = {x for x in (d.get("subject"), d.get("plea"), d.get("dest"), d.get("at")) if isinstance(x, str)}
    if named & {c.place, *c.sides}:
        return True
    return any(r.kind == "petition" and world_q._petition_town(w, r) == c.place for r in (w.records.get(x) for x in named) if r is not None)


def answers_of(w, now: int, cards: list) -> list:
    """`[(card, act, cites the gathering, is a refusal to an asker)]`: the answering acts folded in the season `now`, by whoever is looked to, about each of `cards`."""
    events: dict = defaultdict(list)
    for e in w.log:
        if e.emitted_at == now and e.causes and (a := w.acts.get(e.causes[0])) is not None and a.verb in ANSWERS:
            events[a.id].append(e)
    out = []
    for c in cards:
        holders, dates = looked_to(w, c), [d for d in w.dates.values() if d.get("card") == c.event]
        gathered = {w.last_emission_of(world_q.SCHEDULED_KIND, (d.get("adjourned_from") or (d["id"],))[-1], written=True) for d in dates}
        asked = {x for d in dates for x in d["called"]}
        for aid, es in events.items():
            a = w.acts.get(aid)
            if a.actor not in holders or not about(w, a, c) or all(e.kind.endswith(_REFUSED) for e in es):
                continue
            cites = any(gathered & set(e.causes) for e in es)
            paper = w.records.get((a.payload or {}).get("subject")) if a.verb == "evade / defy" else None
            out.append((c, a, cites, paper is not None and paper.kind == "petition" and world_q.issuer_of(w, (a.payload or {}).get("subject")) in asked))
    return out


def cards_of(w, now: int, tally: dict) -> None:
    """Add the season `now` to `tally`: the cards that stood open in it (told by then, not closed before it), and what answered them."""
    closed = {e.causes[0]: e.emitted_at for _i, e in w.log.of_kinds((CARD_CLOSED,))}
    live = []
    for _i, e in w.log.of_kinds((tensions_data.CARD_CALLED,)):
        if e.emitted_at <= now and closed.get(e.id, now) >= now:
            o = e.observed[0]
            live.append(world_q.CalledCard(o.predicate.partition(":")[2], o.subject, o.value, e.id))
    for c in live:
        row = tally.setdefault(c.event, {"kind": c.kind, "seasons": 0, "gathered": False, "acts": Counter(), "cited": Counter(), "refusals": 0})
        row["seasons"] += 1
        row["gathered"] = row["gathered"] or any(d.get("card") == c.event for d in w.dates.values())
    for c, a, cites, refusal in answers_of(w, now, live):
        tally[c.event]["acts"][a.verb] += 1
        if cites:
            tally[c.event]["cited"][a.verb] += 1
            tally[c.event]["refusals"] += refusal


def card_lines(seed: int, tally: dict) -> list:
    out = []
    rows = list(tally.values())
    out.append(f"cards called, world {seed}: {len(rows)} " + ", ".join(f"{k} {n}" for k, n in Counter(r["kind"] for r in rows).most_common()))
    got = [r for r in rows if r["gathered"]]
    out.append(f"gatherings, world {seed}: {len(got)} " + ", ".join(f"{k} {n}" for k, n in Counter(r["kind"] for r in got).most_common()))
    cited, by_kind = sum((r["cited"] for r in rows), Counter()), Counter()
    for r in rows:
        by_kind[r["kind"]] += sum(r["cited"].values())
    out.append(f"decisions, world {seed}: {sum(cited.values())} (refusals to an asker {sum(r['refusals'] for r in rows)}); by kind " + ", ".join(f"{k} {n}" for k, n in by_kind.most_common() if n)
               + "; by act " + ", ".join(f"{k} {n}" for k, n in cited.most_common()))
    for label, part in (("gathered", [r for r in tally.values() if r["gathered"]]), ("not gathered", [r for r in tally.values() if not r["gathered"]]), ("all", list(tally.values()))):
        acts, seasons = sum((r["acts"] for r in part), Counter()), sum(r["seasons"] for r in part)
        out.append(f"control, world {seed}, {label}: {sum(acts.values())} answering acts in {seasons} card-seasons" + (f" ({sum(acts.values()) / seasons:.2f})" if seasons else "")
                   + " " + ", ".join(f"{k} {n}" for k, n in acts.most_common()))
    return out


def run(seed: int, seasons: int) -> dict:
    """One world: `{passed: [Passed], open: {(kind, level): most at once}}`."""
    w, found, stood, most, tally = build_realm(seed), [], set(), Counter(), {}

    def after(w) -> None:
        nonlocal stood
        now = w.tick - 1
        rows, new, stood, count = read(w, now, stood)
        cards_of(w, now, tally)
        most.update({k: n - most[k] for k, n in count.items() if n > most[k]})
        knows: dict = {}
        for t in new:
            over, root, lord = world_q.trouble_over(w, t, rows), world_q.strife_of(w, t, rows), _holder(w, t.place)
            if lord is not None and lord.id not in knows:
                knows[lord.id] = {x[:2] + (x.opened,) for x, _ in world_q.troubles_known(w, lord, rows, now)}
            heard = lord is not None and t[:2] + (t.opened,) in knows[lord.id]
            found.append((t, over.kind if over is not None else None, lord.id if lord is not None else None, heard, now, level_of(w, t.kind, t.place), rows, (root.kind, root.opened)))
    populated.run(seasons, seed, w=w, on_season=after)
    out = []
    for t, over, lord, heard, now, level, rows, strife in found:
        late = heard or (lord in w.persons and any(x[:2] == t[:2] for x, _ in world_q.troubles_known(w, w.persons[lord], [r for r in rows if r == t or "of" in TROUBLE_KINDS[t.kind].line or t.kind == world_q.FAILING_PLACE], now)))
        out.append(Passed(t.kind, t.place, level, t.sides, now, over, lord is not None, heard, late, strife))
    return {"passed": out, "open": most, "cards": tally}


def measure(seasons: int, seeds: tuple) -> dict:
    with ProcessPoolExecutor(len(seeds)) as pool:
        return dict(zip(seeds, pool.map(run, seeds, [seasons] * len(seeds))))


def report(worlds: dict, seasons: int) -> str:
    out = [f"troubles past their line: {seasons} seasons, seeds {list(worlds)}", "",
           f"{'deck':<13} {'kind':<18} {'at':<11} {'by season':<{3 * seasons}} {'a world':<14} {'every-':>6} {'open':>4} {'own':>4} {'heard':>13}"]
    rows: dict = defaultdict(list)
    for seed, got in worlds.items():
        for p in got["passed"]:
            rows[(p.kind, p.level)].append((seed, p))
    for kind, row in TROUBLE_KINDS.items():
        levels = sorted(lv for k, lv in rows if k == kind) or [""]
        for level in levels:
            got = rows.get((kind, level), [])
            seen = defaultdict(set)
            for seed, p in got:
                seen[(p.place, p.sides, p.season)].add(seed)
            same = sum(len(s) for s in seen.values() if len(s) == len(worlds) > 1)
            held = [p for _, p in got if p.held]
            by, a_world = Counter(p.season for _, p in got), Counter(s for s, _ in got)
            out.append(f"{row.deck:<13} {kind:<18} {level:<11} " + "".join(f"{by[n] or '.':>3}" for n in range(seasons)) + " " + f"{' '.join(str(a_world[s]) for s in worlds):<14} "
                       + (f"{same:>6} {max(g['open'][(kind, level)] for g in worlds.values()):>4} {sum(p.over is None for _, p in got):>4} "
                          f"{f'{sum(p.at_once for p in held)}, {sum(p.heard for p in held)} of {len(held)}':>13}" if got else "never")
                       + ("   A DATE" if got and same == len(got) else ""))
    over = Counter((p.kind, p.over) for g in worlds.values() for p in g["passed"] if p.over is not None)
    out += ["", "what they are over: " + "; ".join(f"{k} over {o} {n}" for (k, o), n in over.most_common())]
    for seed, g in worlds.items():
        out += card_lines(seed, g.get("cards", {}))
        cards = [p for p in g["passed"] if TROUBLE_KINDS[p.kind].card is not None]
        out.append(f"cards a season, world {seed}: " + " ".join(f"{sum(p.season == n for p in cards)} in {len({p.strife for p in cards if p.season == n})}" for n in range(seasons)))
        strifes = Counter(p.strife for p in g["passed"])
        decks = Counter(TROUBLE_KINDS[kind].deck for kind, _ in strifes)
        out.append(f"strifes, world {seed}: {len(strifes)} of {len(g['passed'])} troubles, the largest {max(strifes.values(), default=0)}; " + ", ".join(f"{d} {n}" for d, n in decks.most_common()))
    return "\n".join(out)


def main(argv=None) -> int:
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) < 2:
        print("usage: python -m engine.season.harness.troubles <seasons> <seed> [seed ...]")
        return 2
    print(report(measure(int(a[0]), tuple(int(x) for x in a[1:])), int(a[0])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
