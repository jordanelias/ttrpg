"""analyze.py -- counts read from the run directories (runs/*/sNN.pkl): verbs offered/tried/outcomes, events, writes,
cross-slice cause chains. `python harness/analyze.py [RUNNAME ...]` prints a summary; by_slice.py and metrics.py import it.
The slice table is read from ../audit_plan/map.py (its `S` dict)."""
import os, sys, glob, re, ast
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import simlib as S  # noqa: E402
import render as R  # noqa: E402
from engine.season.data.verbs import VERB_TABLE  # noqa: E402

SIM = os.path.dirname(HERE)
MAP = os.path.join(SIM, "..", "audit_plan", "map.py")
LONG = ("seed0", "seed1", "seed2", "seed3")


def slices():
    src = open(MAP).read()
    tree = ast.parse(src)
    d = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "S")
    raw = ast.literal_eval(d.value)
    out = {}
    for name, (_who, verbs, _files) in raw.items():
        out[name] = [v.replace("_/_", " / ") for v in verbs.replace("|", " ").split()]
    return out


SLICES = slices()
VERB_SLICE = {v: s for s, vs in SLICES.items() for v in vs}
for v in VERB_TABLE:
    VERB_SLICE.setdefault(v, "(unassigned verb)")

# events no act of a person stands behind: which slice the writer belongs to (by the event kind's first word)
KIND_SLICE = (
    ("claim.", "Knowledge, rumour, records, secrets"), ("record.", "Knowledge, rumour, records, secrets"), ("news.", "Knowledge, rumour, records, secrets"),
    ("card.", "Places, buildings, health, migration"), ("condition.", "Places, buildings, health, migration"), ("site.", "Places, buildings, health, migration"),
    ("body.", "Places, buildings, health, migration"), ("sickness.", "Places, buildings, health, migration"), ("migration.", "Places, buildings, health, migration"),
    ("works.", "Places, buildings, health, migration"), ("residence.", "Places, buildings, health, migration"),
    ("goods.", "Food and goods"), ("harvest.", "Food and goods"), ("stores.", "Food and goods"), ("yield.", "Food and goods"), ("docket.", "Petitions, councils, law and courts"), ("term.", "Time, turn order, world setup, ending"), ("weight.", "Time, turn order, world setup, ending"), ("hunger.", "Food and goods"), ("store.", "Food and goods"), ("levy.", "Food and goods"), ("produce.", "Food and goods"),
    ("tenure.", "Offices, seats, succession"), ("succession.", "Offices, seats, succession"), ("office.", "Offices, seats, succession"), ("person.", "Offices, seats, succession"),
    ("matter.", "Petitions, councils, law and courts"), ("case.", "Petitions, councils, law and courts"), ("date.", "Petitions, councils, law and courts"),
    ("order.", "Orders, obedience, loyalty, unrest"), ("compliance.", "Orders, obedience, loyalty, unrest"), ("unrest.", "Orders, obedience, loyalty, unrest"), ("riot.", "Orders, obedience, loyalty, unrest"),
    ("bond.", "Bonds, pledges, peace and factions"), ("stance.", "Bonds, pledges, peace and factions"), ("commitment.", "Bonds, pledges, peace and factions"),
    ("field.", "Mass battle"), ("war.", "War and armies across a season"), ("army.", "War and armies across a season"), ("siege.", "War and armies across a season"), ("unit.", "War and armies across a season"),
    ("fight.", "Personal combat and duels"), ("duel.", "Personal combat and duels"),
    ("travel.", "Time, turn order, world setup, ending"), ("approach.", "Time, turn order, world setup, ending"), ("season.", "Time, turn order, world setup, ending"), ("ending.", "Time, turn order, world setup, ending"),
)


def kind_slice(kind):
    for p, s in KIND_SLICE:
        if kind.startswith(p):
            return s
    return "(other)"


def runs(names=None):
    out = {}
    for d in sorted(glob.glob(os.path.join(SIM, "runs", "*"))):
        n = os.path.basename(d)
        if names and n not in names:
            continue
        ds = R.digests(d)
        if len(ds) >= 1:
            out[n] = ds
    return out


class Tally:
    """Counts over a set of runs' seasons (s00 excluded)."""
    def __init__(self, rs, max_season=None):
        self.offered, self.offered_delib, self.ndelib = Counter(), Counter(), 0
        self.verb = defaultdict(Counter)       # verb -> outcome counts
        self.ek = defaultdict(Counter)         # slice -> event kinds
        self.writes = defaultdict(Counter)     # slice -> (subject type, field)
        self.cross = Counter()                 # (from slice, to slice) via an act's prompt
        self.cross_ex = defaultdict(list)      # (from, to) -> examples
        self.ecross = Counter()                # (from slice, to slice) event causes
        self.seasons = 0
        for run, ds in rs.items():
            seasons = ds[1:] if max_season is None else ds[1:max_season + 1]
            oc = R.outcomes(seasons)
            self.seasons += len(seasons)
            names = {}
            for dg in seasons:
                self.offered.update(dg["offered"]); self.offered_delib.update(dg["offered_delib"]); self.ndelib += dg["ndelib"]
                names.update(dg["names"])
            r = R.R(seasons[-1], names) if seasons else None
            for aid, (a, k, o, es) in oc.items():
                if a.get("earlier"):
                    continue
                self.verb[a["verb"]][o] += 1
                pr = a.get("prompt")
                if pr and pr[0] in ("act", "event"):
                    src = VERB_SLICE.get(pr[3]) if pr[3] else kind_slice(pr[1]) if pr[0] == "event" else None
                    dst = VERB_SLICE.get(a["verb"])
                    if src and src != dst:
                        self.cross[src, dst] += 1
                        if len(self.cross_ex[src, dst]) < 3:
                            self.cross_ex[src, dst].append(f"[{run} s{k}] after {r.cause(pr)} → {r.act(a)} ({o})")
            for dg in seasons:
                for e in dg["events"]:
                    a = dg["acts"].get(e["act"]) if e["act"] else None
                    sl = VERB_SLICE.get(a["verb"]) if a else kind_slice(e["kind"])
                    self.ek[sl][e["kind"]] += 1
                    for subj, field, mode, _d in e["changes"]:
                        self.writes[sl][(obj_type(subj), field)] += 1
                    for c in e["causes"]:
                        if c[0] == "act":
                            src = VERB_SLICE.get(c[3])
                        elif c[0] == "event":
                            src = VERB_SLICE.get(c[3]) if c[3] else kind_slice(c[1])
                        else:
                            continue
                        if src and sl and src != sl:
                            self.ecross[src, sl] += 1


def obj_type(x):
    x = str(x)
    for p, t in (("p_npc", "person"), ("cohort_", "cohort"), ("set_", "town"), ("terr_", "territory"), ("duchy_", "duchy"), ("r_valoria", "realm"), ("off_", "office"),
                 ("b_s_", "building"), ("s_s_", "site"), ("rec:", "paper"), ("prop:", "proposition"), ("army_", "army"), ("fac_", "faction"), ("q_s_", "quarter"), ("t_", "tie"), ("works_", "works")):
        if x.startswith(p):
            return t
    return "other"


def verb_rows(T, verbs):
    rows = ["| verb | rows offered | deliberations it was on offer | tried | done | partial | lost the roll | refused | no event |", "|---|---|---|---|---|---|---|---|---|"]
    for v in verbs:
        c = T.verb.get(v, Counter())
        rows.append(f"| {v} | {T.offered.get(v, 0)} | {T.offered_delib.get(v, 0)} | {sum(c.values())} | {c['done']} | {c['partial']} | {c['lost roll']} | {c['refused']} | {c['no event']} |")
    return rows


if __name__ == "__main__":
    T = Tally(runs(sys.argv[1:] or None))
    print("seasons", T.seasons, "deliberations", T.ndelib)
    for s, vs in SLICES.items():
        print("##", s)
        print("\n".join(verb_rows(T, vs)))
        print("events:", T.ek[s].most_common(15))
    print("cross act:", T.cross.most_common(25))
    print("cross events:", T.ecross.most_common(25))
    print("other events:", T.ek["(other)"].most_common(30))
