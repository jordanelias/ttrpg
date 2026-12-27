"""Hand-built game states put to three firing rules. EVERY strength here is made up. Run: python3 firing_logic_test.py
Trouble = (kind, seasons it has stood, strength 0..1, past its own line in part 8 section 1.1?)
PLAN   the rules of workplan v19 part 8 sections 1.1-1.4, as written
SUM    the proposal in its plainest form: add the strength of every trouble standing there; fire at a line
SUM-K  the proposal at its strongest: each KIND once, at its worst strength, added; fire at a line (0.8 here)
SMALL  the plan with the changes recommended in the report: count the kinds past their own lines; 1 calls the card, 3 add the superior"""
LINE = {"hunger":2,"occupation":1,"empty seat":1,"due refused":1,"plea":2,"case":2,"sickness":2,"rising":0,"war":2}
past = lambda t: t[1] >= LINE[t[0]] and (t[1] > 0 or LINE[t[0]] == 0)
def plan(ts, open_on=(), holder=True):
    if open_on: return "nothing new: a card naming %s is open here and holds back the rest" % ", ".join(open_on)
    if len({t[0] for t in ts}) >= 3: return "ONE card naming " + ", ".join(t[0] for t in ts) + "; holder and superior"
    c = sorted([t for t in ts if past(t)], key=lambda t: -t[1])
    if not c: return "nothing"
    return f"card for {c[0][0]} alone" + (f"; {c[1][0]} waits its turn" if c[1:] else "") + ("" if holder else "; its addressee does not exist")
def total(ts): return round(sum(t[2] for t in ts), 2)
def by_kind(ts): return round(sum(max(t[2] for t in ts if t[0] == k) for k in {t[0] for t in ts}), 2)
def small(ts, open_on=(), holder=True, severe=0.5):
    crossed = [t for t in ts if past(t) or (t[0] == "hunger" and t[2] > severe)]
    new = [t for t in crossed if t[0] not in open_on]
    if not new: return "nothing" if not open_on else "nothing new"
    who = "holder" if holder else "next officer up"
    if len({t[0] for t in crossed}) >= 3 and holder: who += " and superior"
    return f"ONE card (called by {', '.join(t[0] for t in new)}) naming everything standing: {', '.join(t[0] for t in ts)}; {who}"
CASES = [
 ("1 starving town, first season", [("hunger",1,.9)], {}),
 ("2 barely short, second season", [("hunger",2,.03)], {}),
 ("3 three small paper troubles, all fresh", [("plea",1,.1),("case",1,.1),("due refused",0,.1)], {}),
 ("4 ten small matters of paper", [("plea",1,.1)]*5+[("case",1,.1)]*5, {}),
 ("5 two middling troubles, both fresh", [("hunger",1,.5),("sickness",1,.5)], {}),
 ("6 the same two a season later", [("hunger",2,.5),("sickness",2,.5)], {}),
 ("7 hungry because an army sits there", [("hunger",2,.6),("occupation",1,.6)], {}),
 ("8 a rising in a town whose three-trouble card is open", [("hunger",6,.6),("empty seat",5,.5),("due refused",4,.5),("rising",0,.9)], {"open_on":("hunger","empty seat","due refused")}),
 ("9 hungry two seasons and nobody holds the seat", [("hunger",2,.6),("empty seat",1,.5)], {"holder":False}),
]
def measure(seed, seasons):
    """Run the shipped game (from the root of a copy of the repository) and print what stands after each season."""
    from engine.season.harness import storybar as SB
    from engine.season.queries import world_q as Q
    def snap(w, summary, k):
        draw, un = Q.subsistence_draw(w), {}
        for r, g in w.rungs.items():
            if g.kind == "settlement" and Q.hunger(w, r, draw)[0] == "starving":
                short = float(Q.hunger(w, r, draw)[2]); fed = float(sum(Q.delivered(w, r, draw).values()))
                un[r] = round(short / (short + fed), 2)
        up = {t.place: t for t in Q.troubles(w) if t.closed is None and t.place}
        print(seed, "seasons run", w.tick, "turmoil", Q.clock(w, "turmoil"), "church reach", Q.clock(w, "church_influence"), "share unfed", un,
              "standing", sorted((t.kind, t.place, t.opened_season) for t in Q.troubles(w) if t.closed is None and t.place), flush=True)
    SB.drive(seed, seasons, "off", on_season=snap)
if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3: measure(int(sys.argv[1]), int(sys.argv[2])); sys.exit()
    for n, ts, k in CASES:
        print(f"\n{n}\n  PLAN  {plan(ts,**k)}\n  SUM   {total(ts)}   SUM-K {by_kind(ts)} {'FIRES' if by_kind(ts) >= .8 else 'silent'}\n  SMALL {small(ts,**k)}")
    a, b, c = total(CASES[0][1]), total(CASES[3][1]), total(CASES[8][1])
    print(f"\nIs there one line that fires case 1 ({a}) and not case 4 ({b})? {'yes' if a > b else 'NO: the ten small matters add to more'}")
    towns = {"A":[("hunger",2,.5)],"B":[("empty seat",1,.5)],"C":[("due refused",1,.5)]}
    every = [t for ts in towns.values() for t in ts]
    print("\n10 three towns of one territory, a different trouble in each\n  PLAN ", {k:plan(v) for k,v in towns.items()}, "\n        and for the territory: section 1.2 does not say whether its towns' troubles count as its own")
    print("  SUM-K", by_kind(every), "at the territory: one card\n  SMALL three kinds on one territory's ground, each past its own line: one card at the territory, none at the towns")
    seasonal = [("hunger",1,.5),("due refused",0,.5),("hunger",1,.5),("sickness",1,.5),("hunger",1,.5),("plea",1,.5)]
    print("\nChurn: six seasons, a different trouble each, each ending in time")
    print("  PLAN ", [plan([t]) for t in seasonal]); print("  SUM   at once", [t[2] for t in seasonal], "| kept over time", round(sum(t[2] for t in seasonal),1))
    print("  SMALL", [small([t]) for t in seasonal])
    v = 0; out = []
    for s in range(8): v += 0.5; out.append(v)
    print("\nA count that never falls, one 0.5 trouble a season that always ends:", out, "-> above any line for ever once crossed")
    t = 3; tr = [t]
    for s in range(4): t += 1; tr.append(t)      # rosters.yaml turmoil feeders: convene.refused +1, matter.undetermined +1
    print("Turmoil line at 3, the gathering it calls refused each season (+1 each, as the roster has it):", tr)
    print("Church reach, five for and five against in a season: net", 5-5, "| sizes added", 5+5)

    # SCENES (ED-IN-0600, point 5: under test). A word = (from, to, matter, kind, made-up weight). NOTABLE acts count a whole one.
    W = {"tell":.1,"ask":.3,"grant":.1,"refuse":.4,"press again":.3,"disobey":1.0}
    def plain(ws): return round(sum(W[w[3]] for w in ws), 2)
    def paired(ws):                      # same two people, one matter, each kind once
        best = 0
        for key in {(frozenset(w[:2]), w[2]) for w in ws}:
            best = max(best, sum(W[k] for k in {w[3] for w in ws if (frozenset(w[:2]), w[2]) == key}))
        return round(best, 2)
    def nowts(ws):                       # no weights: a notable act, or a refusal pressed again between the same two on one matter
        ks = [{w[3] for w in ws if (frozenset(w[:2]), w[2]) == k} for k in {(frozenset(w[:2]), w[2]) for w in ws}]
        return any("disobey" in k or {"refuse","press again"} <= k for k in ks)
    print("\nScenes, line at 1: plain sum | same two people, one matter, each kind once | no weights at all")
    for n, ws in {"ten people pass on one rumour":[(f"p{i}",f"q{i}","rumour","tell") for i in range(10)],
                  "one man asks four times, no answer":[("a","b","grain","ask")]*4,
                  "asked and granted":[("a","b","grain","ask"),("b","a","grain","grant")],
                  "asked, refused, pressed again":[("a","b","grain","ask"),("b","a","grain","refuse"),("a","b","grain","press again")],
                  "an order openly disobeyed":[("a","b","levy","disobey")]}.items():
        print(f"  {n}: {plain(ws)} {'opens' if plain(ws)>=1 else '-'} | {paired(ws)} {'opens' if paired(ws)>=1 else '-'} | {'opens' if nowts(ws) else '-'}")
