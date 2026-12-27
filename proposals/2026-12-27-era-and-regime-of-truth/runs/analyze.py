"""Read the run dumps (nothing was fed to these runs): what the four leads did, chains, and arc steps that occurred unprompted."""
import sys, json, gzip, glob, collections as C

LEADS = {"p_npc_020": "King Almud Almqvist", "p_npc_050": "Duchess Inge Baralta",
         "p_npc_052": "Duke Magnus Vaynard", "p_npc_021": "Confessor Arne Himlensendt"}
MARET, EHREN, LENNETH, TORBEN, YRSA = "p_npc_002", "p_npc_070", "p_npc_032", "p_npc_031", "p_npc_003"
S = "/tmp/claude-0/s/555736865382/scratchpad/narr/"


def load():
    out = []
    for f in sorted(glob.glob(S + "run_s*.json.gz")):
        d = json.loads(gzip.open(f, "rt").read())
        d["ev_by_id"] = {e["id"]: e for e in d["events"]}
        d["act_by_id"] = {a["id"]: a for a in d["acts"]}
        ev_of = C.defaultdict(list)
        for e in d["events"]:
            if e["act"]:
                ev_of[e["act"]].append(e)
        d["ev_of"] = ev_of
        out.append(d)
    return out


def nm(d, x):
    if x is None:
        return "-"
    v = d["names"].get(x)
    return v if v else x


def kinds(d, a):
    return [e["kind"] for e in d["ev_of"].get(a["id"], []) if e["kind"] != "claim.deposited"]


def parents(d, a):
    """Other people's acts among the causes of this act's events."""
    out = []
    for e in d["ev_of"].get(a["id"], []):
        for c in e["causes"]:
            p = d["ev_by_id"].get(c)
            if p and p["act"] and p["act"] != a["id"]:
                q = d["act_by_id"].get(p["act"])
                if q and q["actor"] != a["actor"] and q["id"] not in out:
                    out.append(q["id"])
    return out


def line(d, a):
    return (f"s{a['season']+1}d{a['day']:02d} {nm(d, a['actor'])} {a['verb']} {nm(d, a['subject'])[:60]} "
            f"-> {', '.join(kinds(d, a))[:120]}{' [REFUSED]' if a['refused'] else ''} ({a['id'][:8]})")


def main():
    runs = load()
    for d in runs:
        print(f"\n===== seed {d['seed']}: {d['seasons']} seasons, {len(d['acts'])} acts, {len(d['events'])} events")
        for pid, label in LEADS.items():
            acts = [a for a in d["acts"] if a["actor"] == pid]
            ok = [a for a in acts if not a["refused"]]
            v = C.Counter(a["verb"] for a in acts)
            r = C.Counter(a["verb"] for a in ok)
            print(f"-- {label}: {len(acts)} acts, {len(ok)} not refused; verbs (tried/succeeded): "
                  + ", ".join(f"{k} {n}/{r.get(k,0)}" for k, n in v.most_common(14)))
            if acts:
                distinct = len({(a['verb'], a['subject']) for a in acts})
                crossed = sum(1 for a in ok if parents(d, a))
                print(f"   distinct (verb, target) pairs: {distinct}; successful acts answering another person: {crossed}/{len(ok)}")
            dead = [e for e in d["events"] if e["kind"] == "person.died" and any(c[2] == pid for c in e["changes"])]
            for e in dead:
                a = d["act_by_id"].get(e["act"])
                print(f"   DIED s{e['season']+1}d{e['day']:02d}: " + (line(d, a) if a else f"no act ({e['causes'][:2]})"))
        # arc steps unprompted
        def find(pred):
            return [a for a in d["acts"] if pred(a)]
        def has(a, *k):
            return any(x in kinds(d, a) for x in k)
        L = LEADS
        A, B, V, H = list(L)
        steps = {
            "S01 Almud releases the throne": lambda a: a["actor"] == A and a["verb"] == "release" and a["subject"] == "off_king" and not a["refused"],
            "S02 any succession claim": lambda a: a["verb"] == "succeed" and has(a, "succession.claimed"),
            "S04 Almud convenes": lambda a: a["actor"] == A and a["verb"] == "convene" and not a["refused"],
            "S05 Lenneth argues to the King": lambda a: a["actor"] == LENNETH and a["verb"] == "argue" and a["payload"].get("to") == A,
            "S06 Confessor argues to the King": lambda a: a["actor"] == H and a["verb"] == "argue" and a["payload"].get("to") == A,
            "S07 Baralta utters a claim": lambda a: a["actor"] == B and a["verb"] == "utter" and not a["refused"],
            "S08 Confessor opens case on Baralta": lambda a: a["actor"] == H and a["verb"] == "open_case" and a["subject"] == B,
            "S09 anyone is banned (excommunication)": lambda a: a["verb"] == "determine" and any(k.startswith("ban") for k in kinds(d, a)),
            "S09b any case names a court (arrangement)": lambda a: a["verb"] == "open_case" and a["payload"].get("arrangement"),
            "S10 Confessor opens case on Maret": lambda a: a["actor"] == H and a["verb"] == "open_case" and a["subject"] == MARET,
            "S11 King opens case on Baralta": lambda a: a["actor"] == A and a["verb"] == "open_case" and a["subject"] == B and not a["refused"],
            "S12 King determines on Baralta": lambda a: a["actor"] == A and a["verb"] == "determine" and a["subject"] == B and has(a, "matter.determined"),
            "S13 violence on Baralta": lambda a: a["verb"] in ("fight", "accept", "challenge", "capture") and a["subject"] == B,
            "S14 Baralta marches": lambda a: a["actor"] == B and a["verb"] == "march",
            "S15 Ehrenwall renounces the King": lambda a: a["actor"] == EHREN and a["verb"] == "release" and a["subject"] == "off_king" and not a["refused"],
            "S16 Ehrenwall marches": lambda a: a["actor"] == EHREN and a["verb"] == "march",
            "S17 Vaynard retains Maret": lambda a: a["actor"] == V and a["verb"] == "retain" and a["payload"].get("to") == MARET,
            "S18 Vaynard releases Maret": lambda a: a["actor"] == V and a["verb"] == "release" and a["subject"] == MARET,
            "S19 Maret ties Yrsa": lambda a: a["actor"] == MARET and a["verb"] == "tie" and a["payload"].get("to") == YRSA,
            "S20 Maret arrested": lambda a: a["verb"] == "arrest" and a["subject"] == MARET,
            "S21 Vaynard judges Maret": lambda a: a["actor"] == V and a["verb"] in ("open_case", "determine") and a["subject"] == MARET,
            "S22 Maret reads the Thread": lambda a: a["actor"] == MARET and a["verb"] == "thread_read",
            "S23 Vaynard reads the Thread": lambda a: a["actor"] == V and a["verb"] == "thread_read",
            "S24 Vaynard fights Baralta": lambda a: {a["actor"], a["subject"]} == {V, B} and a["verb"] in ("fight", "challenge", "accept"),
        }
        print("-- arc steps arising unprompted (tried / not refused; first instance):")
        for k, p in steps.items():
            hit = find(p)
            good = [a for a in hit if not a["refused"]]
            first = line(d, good[0]) if good else (line(d, hit[0]) if hit else "")
            print(f"   {k}: {len(hit)}/{len(good)}  {first[:230]}")
        # acts BY others aimed at the leads
        aimed = [a for a in d["acts"] if a["subject"] in LEADS and a["actor"] not in (a["subject"],)]
        print("-- aimed at the four by others:", C.Counter(a["verb"] for a in aimed).most_common(12))
        between = [a for a in d["acts"] if a["actor"] in LEADS and (a["subject"] in LEADS or a["payload"].get("to") in LEADS) and a["actor"] != (a["subject"] if a["subject"] in LEADS else None)]
        print(f"-- acts among the four: {len(between)}; " + str(C.Counter((LEADS[a['actor']].split()[-1], a['verb'], LEADS.get(a['subject'], LEADS.get(a['payload'].get('to'), '?')).split()[-1], a['refused']) for a in between).most_common(15)))


if __name__ == "__main__":
    main()
