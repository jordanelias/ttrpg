"""battles.py -- mass battles, personal fights and social contests, run through the engine's own modules.
Command (from scratchpad/sim): PYTHONHASHSEED=0 python harness/battles.py [mass|fights|talk ...]
Appends markdown to battles.md, one part per argument."""
from __future__ import annotations
import os, sys, time, math, statistics, collections, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from simlib import *  # noqa: F401,F403  (puts the worktree on sys.path)
from engine.dice_engine import draw

OUT = os.path.join(HERE, "..", "battles.md")


def emit(*lines):
    with open(OUT, "a") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------- mass
def mass():
    from engine.season.queries.inputs import MassBattleInput
    from modules.mass_battle import massbattle, rngsource
    from modules.mass_battle.orderofbattle import OrderOfBattle, UnitRow
    from modules.mass_battle.orchestration import run_battle
    from modules.mass_battle.troop_types import table
    from modules.mass_battle.resolution import tracing
    from systems.mass_battle.sim import movement_probe as MP

    def side(o):
        return ("routed" if o.routed else "conceded the field" if o.conceded else "still standing")

    def verdict(out):
        a = out.attacker.routed or out.attacker.conceded
        b = out.defender.routed or out.defender.conceded
        return "undecided" if a == b else ("defender holds" if a else "attacker wins")

    def field(wa, wb, seed, oob=(None, None), max_bouts=None):
        inp = MassBattleInput(weights=(wa, wb), territory=None, fort_level=0.0, stances=(0.0, 0.0), walls_dr=None,
                              origin=None, geography={}, condition_scale=100,
                              max_bouts=table.deployment()["max_bouts"] if max_bouts is None else max_bouts,
                              orders_of_battle=oob)
        return massbattle.resolve_field(inp, draw.seeded(draw.H2("battles", seed)))

    def table_of(label, wa, wb, n, oob=(None, None)):
        t = time.time()
        res = collections.Counter(); ashare, bshare, ticks = [], [], []
        done = 0
        for s in range(n):
            if done >= 3 and time.time() - t > 75:     # a slow row stops early and says how many it ran
                break
            done += 1
            out = field(wa, wb, s, oob)
            res[verdict(out)] += 1
            ashare.append(out.attacker.share); bshare.append(out.defender.share); ticks.append(out.ticks)
        n = done
        emit(f"| {label} | {n} | {res['attacker wins']} | {res['defender holds']} | {res['undecided']} | "
             f"{statistics.mean(ashare):.1f} | {statistics.mean(bshare):.1f} | {statistics.median(ticks):.0f} | {(time.time()-t)/n:.2f}s |")

    head = ["| case | seeds | attacker wins | defender holds | undecided | attacker % left | defender % left | median ticks | per field |",
            "|---|---|---|---|---|---|---|---|---|"]
    emit("## 1. Mass battles (modules/mass_battle)", "",
         "All through `massbattle.resolve_field`, the entry the season calls, on open ground, unless a row says otherwise.",
         "`% left` is the share of a side's starting troops still in it at the end (100 = untouched).",
         "", "### 1.1 Headcount sides (what the season gives the module when no army has an order of battle)",
         "A side here is a list of person weights; the module sums them and sizes one line from the sum (capped by `under_arms_cap`).", "")
    emit(*head)
    for label, a, b in (("equal, weight 10 v 10", 10, 10), ("two to one, 20 v 10", 20, 10), ("ten to one, 100 v 10", 100, 10),
                        ("equal, weight 1 v 1", 1, 1), ("ten to one, 10 v 1", 10, 1), ("equal, 100 v 100", 100, 100),
                        ("ten to one the other way, 10 v 100", 10, 100), ("defender has nobody, 10 v 0", 10, 0)):
        table_of(label, (a,), (b,) if b else (), 30)
    emit("", "What troops each weight actually became:", "")
    for a in (1, 10, 100, 1000, 10000):
        cap = getattr(massbattle, "under_arms_cap", None)
        emit(f"- weight {a} fields {cap(a) if cap else '?'} troops")
    D = MP.doctrine_army
    emit("", "### 1.2 Sides with an order of battle (the balanced doctrine's mix of troop types)", "")
    emit(*head)
    for label, a, b, n in (("equal, 1500 v 1500", 1500, 1500, 20), ("two to one, 3000 v 1500", 3000, 1500, 20),
                           ("two to one the other way, 1500 v 3000", 1500, 3000, 20),
                           ("ten to one, 15000 v 1500", 15000, 1500, 8), ("ten to one the other way, 1500 v 15000", 1500, 15000, 8)):
        table_of(label, (10,), (10,), n, (D(a), D(b)))

    emit("", "### 1.3 Flanked and surrounded", "",
         "Hand-placed units fought through the module's `run_battle` (the season builds no such placing by itself): a deep holding",
         "defender of 3200 and one attacking body of 400 per named side, three bouts at most. The control has the SAME number of",
         "attackers all on the front.", "",
         "| where the attackers stand | attackers | seeds | defender broke | attackers broke | mean defenders left | mean attackers left |",
         "|---|---|---|---|---|---|---|")
    PLACE = {"front": lambda: MP.unit("heavy_infantry", 107, 104, -1, discipline=5),
             "front2": lambda: MP.unit("heavy_infantry", 107, 90, -1, discipline=5),
             "front3": lambda: MP.unit("heavy_infantry", 107, 118, -1, discipline=5),
             "front4": lambda: MP.unit("heavy_infantry", 114, 104, -1, discipline=5),
             "rear": lambda: MP.unit("heavy_infantry", 95, 104, 1, discipline=5),
             "left": lambda: MP.unit("heavy_infantry", 101, 89, -1, discipline=5),
             "right": lambda: MP.unit("heavy_infantry", 101, 119, -1, discipline=5)}
    for label, places in (("front only", ("front",)),
                          ("control: two on the front", ("front", "front2")), ("front and rear (flanked)", ("front", "rear")),
                          ("control: three on the front", ("front", "front2", "front3")), ("front, left, right", ("front", "left", "right")),
                          ("control: four on the front", ("front", "front2", "front3", "front4")),
                          ("all four sides (surrounded)", ("front", "left", "right", "rear"))):
        n = 20; broke = abroke = 0; dleft, aleft = [], []
        for s in range(n):
            Dn = MP.unit("heavy_infantry", 100, 100, 1, troops=3200, width=16, depth=4, discipline=5, stance="hold")
            atk = [PLACE[p]() for p in places]
            ua, ub = MP.army("A", "A", atk), MP.army("B", "B", [Dn])
            with rngsource.using(draw.seeded(draw.H2("flank_" + "".join(places), s))), tracing(spatial=False):
                MP.fight_bouts(ua, ub)
            broke += bool(ub.routed or ub.rallied); abroke += bool(ua.routed or ua.rallied)
            dleft.append(Dn.cur_troops); aleft.append(sum(u.cur_troops for u in atk))
        emit(f"| {label} | {len(places)}×400 | {n} | {broke} | {abroke} | {statistics.mean(dleft):.0f} of 3200 | {statistics.mean(aleft):.0f} of {400*len(places)} |")

    emit("", "### 1.4 The engine's own hand-run probes for one blow from front, flank or rear, and for an envelopment", "",
         "`systems/mass_battle/sim/movement_probe.py arc` and `envelop`, printed as they print them:", "", "```")
    import io, contextlib
    for fn, n in ((MP.arc, 20), (MP.envelop, 10)):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            fn(0, n)
        emit(buf.getvalue().rstrip())
    emit("```")

    emit("", "### 1.5 One field, blow by blow", "",
         "Doctrine armies 2000 (attacker) v 1500, `resolve_field`, draw key H2('battles', 3). Phases are six ticks; the figures",
         "are shares of the side's troops lost in that phase (of 100) and units broken; `flanked` = struck on flank or rear on the whole.", "")
    with tracing(spatial=False) as rec:
        pass
    out = field((10,), (10,), 3, (D(2000), D(1500)))
    for p in out.report.phases:
        emit(f"- phase {p.phase + 1}: attacker lost {p.attacker[0]}, {p.attacker[1]} unit(s) broke; defender lost {p.defender[0]}, {p.defender[1]} broke; flanked(a,d)={p.flanked}")
    emit(f"- standing orders fired (tick, unit, trigger): {list(out.report.orders_fired)[:20]}",
         f"- named draws (bout, tick, side, unit, kind, band), {len(out.report.draws)} in all:")
    for d_ in out.report.draws[:60]:
        emit(f"    - {d_}")
    emit(f"- end: {out.ended}, {out.ticks} ticks, {out.bouts} bouts, {out.report.minutes} minutes; attacker {side(out.attacker)} with {out.attacker.share}% "
         f"(first to break: {out.attacker.broke_first}); defender {side(out.defender)} with {out.defender.share}% (first: {out.defender.broke_first}). "
         f"Verdict read: {verdict(out)}.", "")
    for s in (out.attacker, out.defender):
        for part in s.parts:
            emit(f"    - {part.id}: {part.share}% left, routed={part.routed}, lost in the fight {part.fight_loss}, lost to pursuit {part.pursuit_loss}, {part.ended}")
    emit("")


# ------------------------------------------------------------------------------------------- fights
def fights():
    from engine.season.boot.realm import build_realm
    from engine.season.seam.wrappers import combat as C
    from modules.combat.fight import fight
    w = build_realm(0)
    N = Namer(); N.refresh(w)
    byname = {p.name: p.id for p in w.persons.values()}
    king = next(o for o in w.offices.values() if o.id == "off_king")
    from engine.season.queries import world_q
    def holder(oid):
        for t in w.tenures.values():
            if t.kind == "hold" and t.object == oid and getattr(t, "ended", None) is None:
                return t.subject
        return None
    guard = next(p.id for p in w.persons.values() if p.name == "Theodor Kreutz")
    pairs = [("the King (also Duke of Valorsmark) v the Duke of Varfell", "p_npc_020", "p_npc_052"),
             ("the Duchess of Hafenmark v the Confessor", "p_npc_050", "p_npc_021"),
             ("the guard captain Theodor Kreutz v the copyist Carin Vedel", guard, "p_npc_088"),
             ("the copyist Carin Vedel v the guard captain (order reversed)", "p_npc_088", guard),
             ("the King v the copyist", "p_npc_020", "p_npc_088")]
    emit("## 2. Personal fights (modules/combat)", "",
         "Each pair is two people of the realm as built (seed 0), their record made by the season's own builder",
         "`seam/wrappers/combat.py::combat_input` (their own arms, attributes and wounds), fought by `modules/combat/fight.py::fight`",
         "with automated choices, 40 draws each. `felled` = one party's wounds reached the limit; `yield` = one gave up.", "",
         "| pair | terms (verb) | first wins | second wins | yields | felled | unresolved | mean rounds | died of a mortal wound |",
         "|---|---|---|---|---|---|---|---|---|")
    sample = None
    for label, a, b in pairs:
        for verb, ctx in (("accept", None), ("fight", "war")):
            res = collections.Counter(); rounds = []
            for s in range(40):
                inp = C.combat_input(w, [a, b], verb, context=ctx, mortal_keyed=False)   # each draw rolls its own mortal wound
                o = fight(inp, draw.seeded(draw.H2("fight_" + a + b + verb, s)))
                rounds.append(o.rounds)
                loser = None
                if o.surrender is not None:
                    loser = o.surrender.by; res["yield"] += 1
                else:
                    fel = [k for k, v in o.wounds.items() if v.felled]
                    if fel:
                        loser = fel[0]; res["felled"] += 1
                if loser is None:
                    res["unresolved"] += 1
                elif loser in (b, w.persons[b].name):
                    res["a"] += 1
                else:
                    res["b"] += 1
                res["dead"] += sum(1 for m in (o.mortal or {}).values() if m.mortal)
                if sample is None and o.rounds >= 3 and verb == "accept":
                    sample = (label, verb, a, b, s, inp, o)
            emit(f"| {label} | {inp.terms} ({verb}{' in war' if ctx else ''}) | {res['a']} | {res['b']} | {res['yield']} | {res['felled']} | {res['unresolved']} | {statistics.mean(rounds):.1f} | {res['dead']} |")
        emit_kit = C.combat_input(w, [a, b], "accept")
        emit(f"  <br>kits: {N.tr(str(emit_kit.kits or 'default'))[:300]}; scores: {N.tr(str(emit_kit.scores))[:200]}")
    if sample:
        label, verb, a, b, s, inp, o = sample
        emit("", f"### 2.1 One fight blow by blow: {label}, `{verb}`, draw {s}", "")
        for e in o.trace:
            emit("- " + N.tr(", ".join(f"{k}={v:.2f}" if isinstance(v, float) else f"{k}={v}" for k, v in e.items()))[:420])
        emit(f"- outcome: rounds {o.rounds}; wounds {N.tr(str(dict(o.wounds)))[:600]}; surrender {N.tr(str(o.surrender))}; "
             f"decisive beat {N.tr(str(o.beat))}; mortal {N.tr(str(o.mortal))[:300]}", "")


# ------------------------------------------------------------------------------------------- talk
def talk():
    from engine.season.harness import scenarios
    import modules.social_contest.proceeding as PR
    LOG = []
    real = PR.proceed
    @functools.wraps(real)
    def spy(inp, rng, decide=None, deciders=None, rulings=None):
        out = real(inp, rng, decide=decide, deciders=deciders, rulings=rulings)
        LOG.append((inp, out, w_ref[0]))
        return out
    PR.proceed = spy
    w_ref = [None]
    rites, beats_n, ended, moves, grounds = (collections.Counter() for _ in range(5))
    heads = []
    passed = collections.Counter(); total = collections.Counter()
    best = None
    for seed in range(8):
        LOG.clear()
        r = scenarios.run("hearing", seed, 2, on_build=lambda w: w_ref.__setitem__(0, w))
        heads.append(f"seed {seed}: ending `{r['ending']}` ({r['kind']}), {len(LOG)} sittings")
        for inp, out, w in LOG:
            rid = inp.rite.id
            rites[rid] += 1; beats_n[(rid, len(out.beats))] += 1; ended[(rid, out.ended)] += 1
            for b in out.beats:
                moves[(rid, b.side, b.move)] += 1
                if b.ground:
                    grounds[b.ground] += 1
            for who, m in out.verdicts:
                total[rid] += 1; passed[rid] += m.net >= m.ob
            if rid == "default" and (best is None or len(out.beats) > len(best[1].beats)):
                best = (inp, out, w, seed)
    emit("## 3. Social contests (modules/social_contest, the proceeding)", "",
         "The engine's own `hearing` scenario (`harness/scenarios.py`; also `python -m engine.season.harness.headless --world hearing --auto`),",
         "seeds 0 to 7, every decider automatic. Every call of `modules/social_contest/proceeding.py::proceed` is captured. A `rite` is the",
         "kind of sitting: `conversation` (one speech or a short exchange, judged by those addressed), `default` (a charged matter before a bench).", "")
    emit(*[f"- {h}" for h in heads], "")
    emit("| rite | sittings | beats per sitting | how it ended | listeners' verdicts that met the obstacle |", "|---|---|---|---|---|")
    for rid, n in rites.most_common():
        emit(f"| {rid} | {n} | {dict(sorted((k[1], v) for k, v in beats_n.items() if k[0] == rid))} | "
             f"{dict((k[1], v) for k, v in ended.items() if k[0] == rid)} | {passed[rid]} of {total[rid]} |")
    emit("", f"Moves made (rite, side, move): {dict((' '.join(k), v) for k, v in moves.most_common())}",
         f"Grounds argued on: {dict(grounds.most_common())}", "")
    if best:
        inp, out, w, seed = best
        N = Namer(); N.refresh(w)
        emit(f"### 3.1 One sitting blow by blow (seed {seed}, the longest `default` sitting)", "",
             f"Matter: {N.tr(str(inp.matter))}. Rite: live `{inp.rite.live}`, close by `{inp.rite.close}`, turns {inp.rite.turns}, difficulty {inp.rite.difficulty}. Person ids are the scenario's own (`lp_accuser`, `lp_accused`, ...).", "")
        for b in out.beats:
            emit(f"- beat {b.n}: {N.n(b.mover)} ({b.side}) **{b.move}**" + (f" on {b.ground}" if b.ground else "") + (f" citing {N.tr(str(b.item))}" if b.item else "")
                 + f"; margin {b.margin:+.2f}; moved " + ", ".join(f"{N.n(p)} {v:+.2f}" for p, v in b.moved)
                 + (f"; frame {b.frame}" if b.frame else "") + (f"; rattled {N.n(b.rattled)}" if b.rattled else "") + (f"; fault {b.fault}" if b.fault else "")
                 + (f"; entered {N.tr(str(b.entered))}" if b.entered else "") + (f"; struck {N.tr(str(b.struck))}" if b.struck else ""))
        emit(f"- ended: {out.ended} (by {N.n(out.ended_by) if out.ended_by else 'nobody'}); ruled: {N.tr(str(out.ruled))}; faults: {N.tr(str(out.faults))}")
        for who, m in out.verdicts:
            emit(f"- {N.n(who)}'s judgement: net {m.net:.2f} against obstacle {m.ob:.2f} -> {'met' if m.net >= m.ob else 'not met'} (obstacle terms {dict(m.terms)})")
        emit("")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["mass", "fights", "talk"]
    for p in parts:
        t = time.time()
        {"mass": mass, "fights": fights, "talk": talk}[p]()
        print(f"[{p} done in {time.time()-t:.0f}s]", file=sys.stderr)
