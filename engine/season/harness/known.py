"""`harness.known` -- WHAT ONE PERSON KNOWS: the record from a character's side (the Chronicle, `proposals/2027-01-01-chronicle.md` section 4; A-49, ED-WR-0137).

Everything here is read off that person's own ledger: what they saw, worked out or were told, in the words of it, as they hold it now. What they have forgotten is gone from it. What the world
holds beyond that is not in the answer and is not hinted at: nothing is counted as missing, and no heading stands empty. Where they have held two accounts of one thing, both are given, and
neither is called the true one. `known(w, pid, words)` is the reading; `page(data)` shows it. The world's side of it, for when a world is given up or ends, is `beside`, which `whole_view` shows.

`python -m engine.season.harness.known --seed 1 --seasons 4 --person p_npc_032 --out FILE.html`
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from ..data.rosters import PERSON_DIED, SEASONS_OF_YEAR, SEEN_PREDICATE
from ..queries import world_q
from ..queries.person_q import HELD_BY_PREDICATE, SOURCE_TAG, _seen_index, account, deed_doer, heard_dead, is_deed
from ..state.attribution import causing_act
from ..state.ledgers import present_confidence
from . import chronicle as CH
from . import whole_view
from .act_render import Words
from .play_surface import _UNSAID, _VAGUE, _sentence, as_they, reveal

PAGE = Path(__file__).with_suffix(".html")

#: What else has a page, by the class of the thing, beside people and places (`topic`).
TOPICS = {"Office": "post"}

#: The claim that somebody is, or with a false value is no longer, among the living.
GONE = "exists:Person"


def say(w, p, row, words: Words, link: dict, seen) -> Optional[str]:
    """One claim of `p`'s in a sentence, `None` where it says nothing a reader could use. `row` is `person_q.account`'s; `link` is `world_q.events_by_claim(w)`; `seen` is `p`'s own sightings
    (`_seen_index`). A deed of their own is told as they did it; any other as the claim says it, its doer named only where `p`'s own sightings name one."""
    c, stem = row.claim, str(row.claim.predicate).partition(":")[0]
    if (stem in _UNSAID and not (stem == "exists" and not c.value)) or not (c.predicate in words.t.sentences or stem in words.t.stems) or words.name(c.subject) in ("something", "someone"):
        return None
    e = link.get(c.id) if row.own else None
    act = causing_act(w, e) if e is not None and e.kind == c.predicate else None
    if c.predicate == GONE and not c.value:
        text = f"{words.name(c.subject)} is dead"
    elif act is not None and act.actor == p.id and c.predicate not in ("tenure.closed", "tenure.revoked"):     # of whom they stripped, the act asks the world, which forgets the dead
        wrote = [x.subject for x in e.changes]                  # their own deed's claim is about themselves as often as about whom they did it to
        hurt = c.subject if c.subject in wrote or not wrote else wrote[0]
        text = words.act(act, e.kind, hurt, (hurt,))
    else:
        text = words.claim(c.subject, c.predicate, c.value, deed_doer(c, seen) or (p.id if row.own else ""), c.touched)
    return None if _VAGUE.search(text) and words.name(p.id) not in text else text


def topic(w, words: Words, x: str) -> Optional[str]:
    """What kind of page `x` has, `None` for none. By its name first: whether the world still holds somebody, or a place since razed, is not theirs to know."""
    return "person" if x in words.names else "place" if words.place(x) else TOPICS.get(w.class_of(x))


def last_seen(p) -> dict:
    """`{person: the newest claim of `p`'s own seeing them do something}`."""
    return {c.value.who: c for c in sorted(p.ledger, key=lambda c: (c.when, c.lap)) if c.predicate == SEEN_PREDICATE and c.teller is None and getattr(c.value, "who", None)}


def thought_dead(p, fx) -> dict:
    """`{person: the newest claim that they are dead}` of those `p` holds to be dead (`person_q.heard_dead`) and has not seen since."""
    met, said = last_seen(p), {}
    for c in sorted(p.ledger, key=lambda c: (c.when, c.lap)):
        if c.subject != p.id and ((c.predicate == GONE and not c.value) or c.predicate == PERSON_DIED) and heard_dead(p, c.subject, (c.when, c.lap), fx):
            said[c.subject] = c
    return {x: c for x, c in said.items() if x not in met or (met[x].when, met[x].lap) <= (c.when, c.lap)}


def known(w, pid: str, words: Words) -> dict:
    """What `pid` knows, as plain data. An entry is one thing they hold, however often they came by it: its words, each way it came to them (`how`, who told them, the season and day); `but`, the words and
    the teller of another account of the same thing that they also hold and that cannot be so as well (a deed somebody else did; a place as it stood that same day, or as they were later told against their
    own eyes; the dead whom they have seen since); and `since`, how the thing stands by what they came to hold later. `words` must be made with `pid` as its reader.

    TWO LIMITS, both of things the world no longer holds: what they know of a building since razed is left out, for it has no name left to say it by; and their quarrels are not grouped as quarrels, for
    the one reading of that (`world_q.flows_known`) asks where people stand now, and who is still held, which they may not have heard."""
    p, me = w.persons[pid], words.name(pid)
    decay, link, seen = w.fixtures.claim_decay(), world_q.events_by_claim(w), _seen_index(p.ledger)
    entries, at, stands, did, ways = [], {}, {}, {}, {}
    met, dead = last_seen(p), thought_dead(p, w.fixtures)
    for row in sorted(account(p, (-1, 0)), key=lambda r: (r.claim.when, r.claim.lap)):
        c = row.claim
        if present_confidence(c.confidence, c.when, w.tick, decay) <= 0 or (said := say(w, p, row, words, link, seen)) is None:
            continue
        text = _sentence(as_they(said, me))
        if text not in at:
            at[text] = len(entries)
            about = {x for x in (c.subject, c.value, c.touched, str(c.predicate).partition(":")[2], deed_doer(c, seen)) if isinstance(x, str) and x != pid and words.name(x) not in ("something", "someone", "")}
            entries.append({"text": text, "about": sorted(x for x in about if topic(w, words, x) is not None), "came": [], "own": row.own, "but": None, "since": None, "size": words.t.weights.get(c.predicate, 0)})
        i = at[text]
        teller = words.name(c.teller) if c.teller is not None and c.teller != pid else None
        came = {"how": SOURCE_TAG[c.source], "by": teller, "season": c.when, "day": c.lap}
        if came not in entries[i]["came"]:
            entries[i]["came"].append(came)
        ways[c.id] = i, teller, (c.when, c.lap)
        stem = str(c.predicate).partition(":")[0]
        if (c.predicate == GONE and not c.value) or (c.predicate == PERSON_DIED and c.teller is not None):
            if c.subject == pid:
                entries[i]["but"] = {"text": "They live.", "by": None}
            elif c.subject in met and c.subject not in dead and (met[c.subject].when, met[c.subject].lap) > (c.when, c.lap):
                entries[i]["but"] = {"text": f"They have seen {words.name(c.subject)} since.", "by": None}
        elif is_deed(c):
            if (who := deed_doer(c, seen)) is not None:
                did.setdefault((c.subject, c.predicate, c.when, c.lap), {})[who] = c.id
        elif c.predicate not in words.t.sentences:               # how a thing stands, and no happening
            stands.setdefault((c.subject, stem if stem == HELD_BY_PREDICATE else c.predicate), []).append(c.id)
    beside_it = lambda cid: {"text": entries[ways[cid][0]]["text"], "by": ways[cid][1]}
    for held in stands.values():
        last, (now, by, day) = held[-1], ways[held[-1]]
        for cid in held:
            i, teller, then = ways[cid]
            if i != now:
                entries[i]["but" if then == day or (by is not None and teller is None) else "since"] = beside_it(last)
    for accounts in did.values():
        for cid in accounts.values() if len(accounts) > 1 else ():
            entries[ways[cid][0]]["but"] = beside_it(next(x for x in accounts.values() if x != cid))
    return {"who": me, "year": list(SEASONS_OF_YEAR), "entries": entries,
            "topics": {x: {"name": words.name(x), "kind": topic(w, words, x)} for x in sorted({x for e in entries for x in e["about"]})}}


def beside(w, line: tuple, ending: Optional[str], words: Words) -> list:
    """`[(who held it, what they held, what was so, whether the two agree)]` of who did a thing, who holds a post or place and who is dead, for the persons a player has been, once the world is given up
    or has ended (`play_surface.reveal`, which refuses it before then, and reads the living of them only). Its rows on a death, and on a post by the news of its filling, are left out: the first may name
    the killer, and the second names giver and receiver alike. Who they hold dead is `thought_dead`."""
    def told(h, value) -> str:
        if h.kind == "doer":
            return words.claim(h.about, claims[h.claim].predicate, True, value) if value else f"nobody did it: {words.claim(h.about, claims[h.claim].predicate, True)}"
        return f"{words.name(h.about)} is held by {words.name(value) if value else 'no one'}"
    claims = {c.id: c for i in line if i in w.persons for c in w.persons[i].ledger}
    rows = [(words.name(h.holder), _sentence(told(h, h.believed)), _sentence(told(h, h.so)), h.agrees) for h in reveal(w, line, ending).held_against_true if h.kind in ("doer", "held_by")]
    rows += [(words.name(i), f"{words.name(x)} is dead.", f"{words.name(x)} {'lives' if x in w.persons else 'is dead'}.", x not in w.persons) for i in line if i in w.persons for x in thought_dead(w.persons[i], w.fixtures)]
    return [list(r) for r in dict.fromkeys(rows)]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m engine.season.harness.known", description="Play a world with nobody at the seat and write what one person in it knows at the end, as one page.")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--seasons", type=int, required=True)
    ap.add_argument("--person", required=True)
    ap.add_argument("--cap", type=int, default=None, help="build_realm's cast cap; omitted, the full realm")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    w, names = whole_view.played(args.seed, args.seasons, args.cap)
    if args.person not in w.persons:
        ap.error(f"{args.person!r} is nobody living in that world")
    args.out.write_text(whole_view.page(known(w, args.person, Words(w, CH.telling(), names, w.persons[args.person])), PAGE), encoding="utf-8")
    print(f"{args.out}: {args.out.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
