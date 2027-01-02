"""`harness.matters` -- A COUNT, A CASE, A PLOT AND AN APPOINTMENT, TOLD WITH THEIR NAMES (the Chronicle, `proposals/2027-01-01-chronicle.md`; ED-WR-0132).

What a vote asked, who moved it and who stood where are on its Date; the charge, the accuser and the court are in the case's Record; what ties somebody brings to a post is in their Tenures. This reads them back
and adds nothing. `sentence` is one act's sentence, `facts` the lines beneath it, and `matters` everything done over one thing, from its beginning: each attempt to take a post from its holder, and each
case. It knows what is so, whoever knows it: `act_render.Words` asks it only where there is no reader (a player's page is never told by it)."""
from __future__ import annotations

from collections import defaultdict
from typing import Optional

from ..data.verbs import DEED_KINDS
from ..queries import world_q
from ..state.attribution import causing_act
from ..state.carriers import subject_of

#: What an act also did, and is never told as where it did anything else: old hurts healed or opened, the votes inside a count, a judge taking a case up, a pursuit moved.
ASIDE = frozenset(("scar.taken", "scar.healed", "vote.for", "vote.against", "vote.grant", "vote.deny", "determine.declared", "pursuit.moved", "capability.raised", "plea.granted"))
COUNTED = {"motion.carried": "carried", "motion.failed": "failed", "throne.censured": "censured"}
ENDED = {"matter.determined": "judged", "matter.dismissed": "thrown_out", "matter.undetermined": "undecided"}
#: What an act is told as wherever it did it, whatever larger thing it also did: a vote that empties a post is a vote.
FIRST = frozenset((*COUNTED, *ENDED))
SENTENCES = ("detain", "ban", "oblige")
FILES = ("case", "petition")


def _payload(act) -> dict:
    return act.payload if isinstance(act.payload, dict) else {}


def _motion(w, act) -> Optional[dict]:
    """The Date of the motion `act` brought or counted."""
    d = _payload(act)
    if act.verb != "motion":
        return None
    return w.dates.get(d[world_q.MOTION_KEY]) if d.get(world_q.MOTION_KEY) else next((x for x in w.dates.values() if x.get("motion") and x.get("named_by") == act.id), None)


def _question(words, d: dict) -> str:
    m = words.t.matters
    if d.get("leave") == world_q.NAMING:
        return m["name_heir"].format(who=words.name(d["heir"]), whom=words.name(d["against"]))
    if d["seat"] == world_q.realm_head_seat(words.w) and not d.get("leave") and d.get("behind") is None:      # ED-FA-0185: a member's own wrong asks for no seat
        return m["account"].format(whom=words.name(d["against"]))
    return (m["leave"].format(who=words.name(d["caller"]), what=words.name(d["against"])) if d.get("leave")
            else m["unseat"].format(post=words.name(d["seat"]), whom=words.name(d["against"])))


def _tally(d: dict) -> dict:
    """`{side: [(who, how many votes they cast)]}`, the heaviest first."""
    out = defaultdict(list)
    for who, side in (d.get("votes") or {}).items():
        out[side].append((who, (d.get("cast") or {}).get(who, 1)))
    return {side: sorted(v, key=lambda x: (-x[1], x[0])) for side, v in out.items()}


def _case(w, act) -> Optional[object]:
    """The file `act` opened or ruled on: a case, or the petition a judge heard as it stood."""
    rec = w.records.get(f"rec:{act.id}" if act.verb == "open_case" else _payload(act).get("hearing"))
    return rec if rec is not None and rec.kind in FILES and isinstance(rec.subject_matter, dict) else None


def _warrant(w, act) -> dict:
    """What the paper says that `act` served or would not obey, `{}` where there is none."""
    paper = w.records.get(_payload(act).get("serving") or subject_of(act))
    return paper.subject_matter if paper is not None and isinstance(paper.subject_matter, dict) else {}


def _deed(words, rec) -> str:
    """The deed a file rests on, as a sentence, `""` where it names none."""
    c = rec.subject_matter.get("charge") or rec.subject_matter.get("said")
    told = isinstance(c, dict) and c["predicate"] in DEED_KINDS and not c["predicate"].startswith("news.")      # that there is news of somebody charges them with nothing
    return words.claim(c["subject"], c["predicate"], c["value"], "", c.get("touched")) if told else ""


def _charge(words, rec) -> str:
    """The offence charged, by the list's name for it; else the deed alleged; `""` where the file says neither."""
    offence = rec.subject_matter.get("offence")
    return words.t.matters.get(f"offence_{offence}", str(offence).replace("_", " ")) if offence else _deed(words, rec)


def _charged(words, rec) -> str:
    """What follows somebody's name in a sentence about the file."""
    said = _charge(words, rec)
    return words.t.matters["charged" if rec.subject_matter.get("offence") else "alleged"].format(charge=said) if said else ""


def _asker(w, rec) -> Optional[str]:
    """Who brought a file: a case's accuser, a petition's maker."""
    made = w.acts.get(rec.id.removeprefix("rec:"))
    return rec.subject_matter.get("accuser") or (made.actor if made is not None else None)


def _sentenced(words, act) -> list:
    """What a judgment laid on somebody: custody, a ban or a service, or the paper it made, to make amends or to have them taken."""
    paper = words.w.records.get(f"rec:{act.id}")
    content = paper.subject_matter if paper is not None and isinstance(paper.subject_matter, dict) else {}
    return [words.t.matters[t.kind].format(by=words.name(t.object)) for t in words.opened_by(act) if t.kind in SENTENCES] + [words.t.matters[k] for k in ("amends", "warrant") if content.get(k)]


def ties(words, pid: str, act) -> list:
    """`[(how, whom)]`: who somebody was bound to as `act` was done, and nothing begun by a later act: their family, their friends, whoever then held a seat they were sworn to (the seat itself where its holder
    has died since, whose holds the world no longer has), their faction. `[]` for the dead, whose own ties are gone too."""
    there = lambda t: words.stood_at(t, act)
    out = []
    for t in filter(there, words.bonds.get(pid, ())):
        other = t.object if t.subject == pid else t.subject
        if t.kind in ("kin", "tie", "knot") and other in words.names:
            out.append(("kin" if t.kind == "kin" else "friend", other))
        elif t.kind == "oblige" and t.subject == pid and t.sworn and t.object in words.w.offices:
            out += [("sworn", h.subject) for h in words.holds.get(t.object, ()) if there(h) and h.subject != pid] or [("sworn_seat", t.object)]
        elif t.kind == "commit" and t.subject == pid and str(t.object).startswith("fac_"):
            out.append(("faction", t.object))
    order = ("kin", "sworn", "sworn_seat", "friend", "faction")
    return sorted(dict.fromkeys(out), key=lambda x: (order.index(x[0]), str(x[1])))


def _appointed(words, act, kind: str) -> Optional[tuple]:
    """`(whom, the post)` where `act` gave somebody a post."""
    d = _payload(act)
    return (d["to"], subject_of(act)) if kind == "tenure.opened" and d.get("to") in words.names and subject_of(act) in words.w.offices else None


def sentence(words, act, kind: str) -> Optional[str]:
    """`act` told as `kind`, with its names; `None` for an act this module has nothing more to say of."""
    w, m, who, d = words.w, words.t.matters, words.name(act.actor), _payload(act)
    if kind in COUNTED or kind == "date.scheduled":
        motion = _motion(w, act)
        if motion is None:
            return None
        mover, against = words.name(motion["caller"]), words.name(motion["against"])
        if kind == "date.scheduled":
            if said_as := words._parliament_asked(motion["caller"], motion["against"]):
                return said_as
            return m["called_leave"].format(who=mover, what=against) if motion.get("leave") else m["called"].format(who=mover, whom=against, post=words.name(motion["seat"]))
        sides = {k: sum(n for _, n in v) for k, v in _tally(motion).items()}
        few = kind == "motion.failed" and sides.get("for", 0) > sides.get("against", 0)      # more for it than against, and not enough came
        return m["failed_few" if few else COUNTED[kind]].format(who=mover, question=_question(words, motion), tally=m["tally"].format(for_=sides.get("for", 0), against=sides.get("against", 0)))
    if kind == "case.opened" or kind in ENDED:
        rec = _case(w, act)
        return None if rec is None else m[ENDED.get(kind, "opened")].format(who=who, whom=words.name(rec.subject_matter["terms"]), charged=_charged(words, rec), sentence=" and ".join(_sentenced(words, act)) or m["no_sentence"])
    if kind in ("plot.laid", "plot.joined") and (plot := _plot(words, act)) is not None:
        return m[kind.replace(".", "_")].format(who=who, to=words.name(d.get("to")), post=words.name(plot[0]), whom=words.name(plot[1]))
    if (given := _appointed(words, act, kind)) is not None:
        to, post = given
        if to == act.actor:
            return m["appointed_self"].format(who=who, post=words.name(post))
        how = next((how for how, x in ties(words, to, act) if x == act.actor), None)
        return m["appointed_tie" if how else "appointed"].format(who=who, post=words.name(post), to=words.name(to), tie=m.get(f"by_{how}", ""))
    if kind == "arrest.made" and d.get("serving") and (by := _warrant(w, act).get("by")) not in (None, act.actor):
        return m["arrested"].format(who=who, whom=words.name(subject_of(act)), by=words.name(by))
    if kind == "tenure.closed" and (dead := next((c.subject for e in words.events_of(act) if e.kind == "person.died" for c in e.changes if c.subject not in w.persons and c.subject in words.names), None)) is not None:
        return m["killed"].format(who=who if dead != act.actor else words.name(d.get("to") or subject_of(act)), whom=words.name(dead))      # a post emptied by a killing is told as the killing
    if kind == "deed.condemned" and d.get("said") is not None:
        return m["condemned"].format(who=who, said=words.said(d["said"]))
    if kind == "petition.filed" and (paper := w.records.get(f"rec:{act.id}")) is not None and d.get("to") and (said := _deed(words, paper)):
        return m["petitioned"].format(who=who, to=words.name(d["to"]), said=said)
    return None


def _plot(words, act) -> Optional[tuple]:
    """`(the post, its holder)` of the plot `act` laid or brought somebody into."""
    at = next((t.object for t in words.opened_by(act) if t.kind == "commit" and str(t.object).startswith("plot:")), None)
    p = words.w.propositions.get(at)
    return None if p is None else (str(p.predicate).partition(":")[2], p.subject)


def facts(words, act, kinds) -> list:
    """`[(what it is, [(a person's or a thing's id or None, words, how many votes)])]` beneath an act's sentence: of a count, the sides; of a case, the charge, who brought it and how it ended; of an appointment,
    the ties it brings. What each is called, and what is said where the list is empty, is the page's."""
    w, m, out, say, them = words.w, words.t.matters, [], lambda *xs: [(None, x, 0) for x in xs if x], lambda xs: [(x, "", 0) for x in xs if x]
    d = _motion(w, act) if kinds & set(COUNTED) or "date.scheduled" in kinds else None
    if d is not None:
        out += [("question", say(_question(words, d))), ("mover", them([d["caller"]]))]
        if "motion.lapsed" in kinds:
            out.append(("lapsed", []))
        if kinds & set(COUNTED):
            out += [(side, [(x, "", n) for x, n in _tally(d).get(side, ())]) for side in ("for", "against")]
            out.append(("silent", them(x for x in d.get("called") or () if x in words.names and x not in (d.get("votes") or {}) and x != d["against"])))
    rec = _case(w, act) if kinds & {"case.opened", *ENDED} else None
    if rec is not None:
        charge = rec.subject_matter.get("charge") or rec.subject_matter.get("said")
        out += [("charge", say(_charge(words, rec) if rec.subject_matter.get("offence") else "", _deed(words, rec))), ("accuser", them([_asker(w, rec)])), ("word", them((charge or {}).get("chain") or ()))]
        if kinds & set(ENDED):
            out += [("judge", them([act.actor])), ("bound", [(x, m[f"tie_{how}"], 0) for how, x in ties(words, act.actor, act) if x in (rec.subject_matter["terms"], _asker(w, rec))]), ("dismissed" if "matter.dismissed" in kinds else "sentence", say(*_sentenced(words, act)))]
    given = _appointed(words, act, "tenure.opened") if "tenure.opened" in kinds else None
    if given is not None:
        out += [("ties", [(x, m[f"tie_{how}"], 0) for how, x in ties(words, given[0], act)] if given[0] in w.persons else say(m["ties_lost"]))]
    return out


def matters(words, item_of: dict, season_of: dict) -> list:
    """`[{kind, title, who, place, steps, open}]`, `steps` the items in order: every attempt to take a `post` from its holder that came to a count, a second plot or the loss of the post, with the cases and the
    warrants between its holder and whoever moved against them; and every `case`, with the warrants for the one charged. `item_of` is `{Event id: its item}`, `season_of` `{item: the season it was done in}`, in
    the order things happened. [ASSUMPTION; Jordan to correct: whoever was charged by the holder is part of the attempt only where they laid a plot in it or moved it.]"""
    w, m = words.w, words.t.matters
    acts, held = {a.id: a for a in w.acts._acts}, {t.id: t for ts in words.holds.values() for t in ts}
    tries, lost, files, over, orders = defaultdict(list), defaultdict(list), defaultdict(list), set(), defaultdict(list)
    for e in w.log:
        k, act = item_of.get(e.id), causing_act(w, e)
        for c in e.changes if k is not None else ():
            rec, t = w.records.get(c.subject), held.get(c.subject)
            if rec is not None and rec.kind in FILES and e.kind not in ("term.matured", "petition.filed"):
                files[rec.id].append(k)
            if t is not None and c.field == "until" and t.until == e.emitted_at:
                lost[t.object, t.subject].append(k)
            if e.kind == "person.died" and c.subject not in w.persons:
                lost[None, c.subject].append(k)
        if k is None or act is None:
            continue
        if e.kind in ENDED and (rec := _case(w, act)) is not None:      # the Event names the file only where something was entered on it
            files[rec.id].append(k)
            over |= {rec.id} if e.kind != "matter.undetermined" else set()
        if e.kind in ("plot.laid", "plot.joined") and (plot := _plot(words, act)) is not None:
            tries[plot].append(k)
        elif act.verb == "motion" and (d := _motion(w, act)) is not None and d.get("seat"):
            tries[d["seat"], d["against"]].append(k)
        elif act.verb in ("warrant", "arrest"):
            orders[subject_of(act)].append(k)
        elif e.kind == "compliance.withheld" and (order := _warrant(w, act)).get("warrant"):      # whoever would not serve it
            orders[order.get("terms")].append(k)
    files = {rid: ks for rid, ks in files.items() if w.records[rid].kind == "case" or rid in over}       # a petition nobody heard is no case
    parties = {rid: {_asker(w, w.records[rid]), w.records[rid].subject_matter["terms"]} for rid in files}
    span = {rid: (min(map(season_of.get, ks)), max(map(season_of.get, ks))) for rid, ks in files.items()}
    from_ = lambda a: a.actor if a.verb == "warrant" else _warrant(w, a).get("by", a.actor)
    place = {k: i for i, k in enumerate(season_of)}
    in_order = lambda ks: sorted(dict.fromkeys(ks), key=place.__getitem__)
    waits = {(d["seat"], d["against"]) for d in w.dates.values() if d.get("seat") and not (d.keys() & {"carried", "failed", "closed"})}
    plotted = {(str(p.predicate).partition(":")[2], p.subject) for p in w.propositions.values() if world_q.plot_live(w, p) and world_q.plot_members(w, p.id)}
    out = []
    for (seat, holder), ks in tries.items():
        first = min(map(season_of.get, ks))
        ends = [k for k in (*lost[seat, holder], *lost[None, holder]) if season_of[k] >= first]
        if not ends and not any(acts[k].verb == "motion" for k in ks) and sum(acts[k].verb == "conspire" for k in ks) < 2:
            continue
        movers = {acts[k].actor for k in ks if acts[k].verb == "conspire"} | {_motion(w, acts[k])["caller"] for k in ks if acts[k].verb == "motion"}
        between = [k for rid, its in files.items() if holder in parties[rid] and parties[rid] <= movers | {holder} and span[rid][1] >= first for k in its]
        met = [k for x in sorted(movers) for k in orders[x] if season_of[k] >= first and from_(acts[k]) == holder]
        out.append({"kind": "post", "title": m["title_post"].format(post=words.name(seat), whom=words.name(holder)), "who": [holder, *sorted(movers - {holder})], "place": getattr(w.offices.get(seat), "rung", None),
                    "steps": in_order([*ks, *between, *met, *ends]), "open": not ends and (seat, holder) in waits | plotted})
    for rid, ks in files.items():
        rec = w.records[rid]
        met = [k for k in orders[rec.subject_matter["terms"]] if span[rid][0] <= season_of[k] <= span[rid][1]]
        out.append({"kind": "case", "title": m["title_case"].format(whom=words.name(rec.subject_matter["terms"]), charged=_charged(words, rec)), "who": [x for x in (rec.subject_matter["terms"], _asker(w, rec)) if x], "place": rec.rung,
                    "steps": in_order([*ks, *met]), "open": rid not in over})
    return out
