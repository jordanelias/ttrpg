"""Every sample-arc step as a forced choice; for each, the SMALLEST set of hand-fed items that lets it happen.
Every step also feeds the CHOICE itself (the engine's chooser did not pick it)."""
import dataclasses, json, itertools
from probe import *
from engine.season.queries.world_q import home_of, court_of, DOCKET_ARRANGEMENT

CHURCH_LAND = home_of(BASE)["cohort_set_s_036"]      # a building in Himmelenger, the Confessor's own ground

def stand(s, who, place):
    w = s.w
    for i, t in enumerate(list(w.tenures)):
        if t.subject == who and t.kind == "contain" and t.live:
            try: t.object = place
            except Exception: w.tenures[i] = dataclasses.replace(t, object=place)
    w.discard_caches()

# ---- feed items: (label, fn(scene, ctx))
def F_with(a, b):   return (f"PLACE: put {N(a)} in the same building as {N(b)}", lambda s, c: stand(s, a, home_of(s.w)[b]))
def F_land(a):      return (f"PLACE: put {N(a)} on Church land (Himmelenger)", lambda s, c: stand(s, a, CHURCH_LAND))
def F_court(a, b):  return (f"PLACE: bring {N(a)} to the court where {N(b)}'s case sits", lambda s, c: stand(s, a, court_of(s.w, b) or home_of(s.w)[b]))
def F_know(a, b):   return (f"KNOWLEDGE: give {N(a)} a first-hand memory of {N(b)}", lambda s, c: s.knows(a, c.get(b, b)))
def F_act(label, **kw):
    def run(s, c):
        kw2 = {k: c.get(v, v) if isinstance(v, str) else v for k, v in kw.items()}
        r = s.do(**kw2); c["prior_ok"] = r["ok"]
    return (label, run)
def F_prop(who, text):
    def run(s, c):
        before = set(s.w.propositions)
        s.knows(who, who)
        s.do(who, "utter", who, content=text)
        new = [p for p in s.w.propositions if p not in before]
        c["PROP"] = new[0] if new else "none"
    return (f"TEXT + PRIOR ACT: {N(who)} states a claim I worded (“{text}”); the engine never reads the words", run)
def F_day(d):       return (f"TIME: jump the season clock to day {d} so a marching army arrives", lambda s, c: setattr(s.d, "day", d))

def N(x):
    return BASE.persons[x].name if x in BASE.persons else str(x)

def attempt(beat, feeds, k):
    s = Scene(); c = {}
    for lab, fn in feeds: fn(s, c)
    kw = dict(beat["act"])
    for key, v in list(kw.items()):
        if isinstance(v, str) and v in c: kw[key] = c[v]
    r = s.do(_id=f"{beat['id']}_{k}", **kw)
    ev = [e for e, _ in r.get("events", [])]
    hit = any(x in ev for x in beat["want"])
    if hit and beat.get("check"): hit = beat["check"](s)
    return hit, r

def rate(beat, feeds, n=10):
    hits, last = 0, None
    for k in range(n):
        h, r = attempt(beat, feeds, k); hits += h; last = r
    return hits, last

def run(beat, n=10):
    feeds = beat.get("feeds", [])
    hits, last = rate(beat, feeds, n)
    needed = []
    if hits:
        kept = list(feeds)
        for f in list(feeds):                     # drop each feed in turn; keep only those the step cannot do without
            trial = [g for g in kept if g is not f]
            if rate(beat, trial, n)[0] > 0: kept = trial
        needed = [lab for lab, _ in kept]
        hits, last = rate(beat, kept, n)
    out = {"id": beat["id"], "arcs": beat["arcs"], "step": beat["step"], "hits": hits, "n": n, "fed": needed,
           "tried": [lab for lab, _ in feeds], "events": last.get("events", [])[:8], "observed": last.get("observed", []), "error": last.get("error")}
    print(json.dumps(out, ensure_ascii=False), flush=True)
    return out

def restraint(kind, who):
    return lambda s: any(t.kind == kind and t.subject == who and t.live for t in s.w.tenures)
def moved(who):
    return lambda s: s.w.persons[who].pursuits != BASE.persons[who].pursuits

ABD = F_act("PRIOR ACT: Almud first gives up the throne", actor=A, verb="release", subject="off_king")
BEATS = [
 dict(id="S01", arcs="ARC-29", step="Almud gives up the throne", act=dict(actor=A, verb="release", subject="off_king"), want=["tenure.closed"]),
 dict(id="S02", arcs="ARC-29", step="Torben claims the empty throne", act=dict(actor=TORBEN, verb="succeed", subject="off_king"), want=["succession.claimed"], feeds=[ABD]),
 dict(id="S03", arcs="ARC-29/NSC-03", step="Baralta claims the empty throne", act=dict(actor=B, verb="succeed", subject="off_king"), want=["succession.claimed"], feeds=[ABD]),
 dict(id="S04", arcs="ARC-29", step="Almud stays and goes on holding formal sessions", act=dict(actor=A, verb="convene", via="off_king"), want=["date.scheduled"]),
 dict(id="S05", arcs="NSC-02/ARC-30", step="Lenneth's argument changes what the King values", act=dict(actor=LENNETH, verb="argue", subject="PROP", to=A), want=["argument.won"], check=moved(A),
      feeds=[F_prop(LENNETH, "The Einhir are owed their own rites"), F_with(LENNETH, A), F_know(LENNETH, "PROP")]),
 dict(id="S06", arcs="ARC-01", step="The Confessor's argument changes what the King values", act=dict(actor=H_, verb="argue", subject="PROP", to=A), want=["argument.won"], check=moved(A),
      feeds=[F_prop(H_, "The Crown's peace rests on Solmund"), F_with(H_, A), F_know(H_, "PROP")]),
 dict(id="S07", arcs="NSC-03", step="Baralta publicly lays claim on Solmund's authority", act=dict(actor=B, verb="utter", subject="off_king", content="Hafenmark holds Solmund's claim"), want=["proposition.uttered"],
      feeds=[F_know(B, "off_king")]),
 dict(id="S08", arcs="NSC-03/ARC-21", step="The Confessor opens a case against Baralta", act=dict(actor=H_, verb="open_case", subject=B, via="off_confessor"), want=["case.opened"],
      feeds=[F_land(B), F_know(H_, B)]),
 dict(id="S09", arcs="ARC-21", step="Baralta is excommunicated", act=dict(actor=H_, verb="determine", subject=B, via="off_confessor"), want=["matter.determined"], check=restraint("ban", B),
      feeds=[F_land(B), F_land(H_), F_know(H_, B),
             F_act("TEXT + PRIOR ACT: the Confessor opens the case AND names the excommunication court (the engine's chooser cannot name a court)", actor=H_, verb="open_case", subject=B, via="off_confessor", arrangement="excommunication_deliberation"),
             F_court(H_, B), F_court(B, B)]),
 dict(id="S10", arcs="ARC-04/ARC-32", step="The Church opens a case against Vaynard's researcher Maret", act=dict(actor=H_, verb="open_case", subject=MARET, via="off_confessor"), want=["case.opened"],
      feeds=[F_land(MARET), F_know(H_, MARET)]),
 dict(id="S11", arcs="ARC-31", step="The King opens a case against Baralta", act=dict(actor=A, verb="open_case", subject=B, via="off_king"), want=["case.opened"], feeds=[F_know(A, B)]),
 dict(id="S12", arcs="ARC-31", step="The King's court finds against Baralta", act=dict(actor=A, verb="determine", subject=B, via="off_king"), want=["matter.determined"],
      feeds=[F_know(A, B), F_act("PRIOR ACT: the King opens the case", actor=A, verb="open_case", subject=B, via="off_king"), F_court(A, B), F_court(B, B)]),
 dict(id="S13", arcs="ARC-31", step="A third party's violence strikes Baralta (not inside a sitting)", act=dict(actor=MARET, verb="fight", subject=B), want=["person.died", "body.changed"],
      feeds=[F_with(MARET, B), F_know(MARET, B)]),
 dict(id="S14", arcs="ARC-03", step="Baralta commits her held army against the Crown", act=dict(actor=B, verb="march", subject="terr_T1", via="off_duchess_hafenmark"), want=["field.won", "field.lost", "army.arrived"],
      feeds=[F_day(89)]),
 dict(id="S15", arcs="ARC-31/NSC-02", step="Ehrenwall renounces the oath to the King", act=dict(actor=EHREN, verb="release", subject="off_king"), want=["tenure.closed"]),
 dict(id="S16", arcs="ARC-31", step="Ehrenwall's army takes the field on Crown land", act=dict(actor=EHREN, verb="march", subject="terr_T1", via="off_grand_master"), want=["field.won", "field.lost"], feeds=[F_day(89)]),
 dict(id="S17", arcs="ARC-04", step="Vaynard takes Maret into service (open support)", act=dict(actor=V, verb="retain", via="off_duke_varfell", to=MARET), want=["retain.accepted"],
      feeds=[F_with(V, MARET), F_know(V, MARET)]),
 dict(id="S18", arcs="ARC-04", step="Vaynard abandons Maret", act=dict(actor=V, verb="release", subject=MARET), want=["tenure.closed", "commitment.ended"], feeds=[F_with(V, MARET), F_know(V, MARET)]),
 dict(id="S19", arcs="ARC-04", step="Maret builds an ally outside Vaynard's reach (Yrsa)", act=dict(actor=MARET, verb="tie", to=YRSA), want=["bond.formed"],
      feeds=[F_with(MARET, YRSA), F_know(MARET, YRSA)]),
 dict(id="S20", arcs="ARC-32", step="The King orders Maret arrested and it is carried out", act=dict(actor=EHREN, verb="arrest", subject=MARET, via="off_grand_master"), want=["arrest.made"],
      feeds=[F_know(A, MARET), F_with(A, MARET), F_with(EHREN, MARET),
             F_act("PRIOR ACT: the King issues a warrant naming Maret to Ehrenwall", actor=A, verb="warrant", subject=MARET, via="off_king", to=EHREN, _id="wr"),
             ("KNOWLEDGE: give Ehrenwall a memory of the warrant itself", lambda s, c: [s.knows(EHREN, r) for r in s.w.records if r == "rec:wr"])]),
 dict(id="S21", arcs="ARC-04", step="Vaynard sits in judgment on Maret", act=dict(actor=V, verb="determine", subject=MARET, via="off_duke_varfell"), want=["matter.determined"],
      feeds=[F_with(MARET, V), F_know(V, MARET), F_act("PRIOR ACT: Vaynard opens the case", actor=V, verb="open_case", subject=MARET, via="off_duke_varfell"), F_court(V, MARET), F_court(MARET, MARET)]),
 dict(id="S22", arcs="ARC-04/32", step="Maret reads the Thread (the research)", act=dict(actor=MARET, verb="thread_read"), want=["finding.made"]),
 dict(id="S23", arcs="NSC-09/ARC-28/32/EMG-C2", step="Vaynard's own understanding of the Thread advances", act=dict(actor=V, verb="thread_read"), want=["finding.made"], feeds=[F_with(V, MARET), F_know(V, MARET)]),
 dict(id="S24", arcs="(open drama)", step="A duke's violence against a duchess", act=dict(actor=V, verb="fight", subject=B), want=["person.died", "body.changed"], feeds=[F_with(V, B), F_know(V, B)]),
]
if __name__ == "__main__":
    res = [run(b) for b in BEATS]
    json.dump(res, open("/tmp/claude-0/s/555736865382/scratchpad/narr/arcs_result.json", "w"), ensure_ascii=False, indent=1)
