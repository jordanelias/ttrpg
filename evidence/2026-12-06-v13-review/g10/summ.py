"""Summarise g10 run dirs: per-season table + cumulative event kinds of interest. usage: python summ.py DIR [DIR...]"""
import sys, json
from collections import Counter

INTEREST = ["person.died", "tenure.closed", "tenure.opened", "petition.filed", "petition.carried", "march.declared",
            "field.won", "field.lost", "field.drawn", "duel.yielded", "challenge.issued", "plot.laid", "plot.joined",
            "dispensation.issued", "compliance.given", "covenant.offered", "duty.taken", "argument.won",
            "travel.moved", "migration.made", "transfer.made", "seat.conferred", "succession", "finding.made",
            "conclusion.reached", "news.told", "claim.deposited", "body.changed", "condition.worn", "scar.taken"]
for d in sys.argv[1:]:
    allrows = [json.loads(l) for l in open(f"{d}/seasons.jsonl")]
    r0 = next((r for r in allrows if r["season"] == 0), None)
    rows = [r for r in allrows if r["season"] > 0]
    if not rows:
        print(f"== {d}: no completed season"); continue
    print(f"== {d}: {len(rows)} seasons; build: stores {r0 and r0['stores_total']}; census {r0 and r0['census']}; tenures {r0 and r0['tenures_live']}; claims {r0 and r0['claims_total']}")
    print(f"{'s':>2} {'wall':>6} {'cpu':>6} {'events':>6} {'log':>7} {'acts':>5} {'pers':>4} {'died':>4} {'held':>4} "
          f"{'vac':>3} {'chg':>3} {'grain':>6} {'salt':>5} {'coh_w':>5} {'short':>5} {'claims':>7} {'topverb':>14} {'share':>5} {'rss':>5}")
    cum = Counter()
    for r in rows:
        mix = r["fold_mix"]
        tot = sum(mix.values()) or 1
        tv, tn = max(mix.items(), key=lambda kv: kv[1]) if mix else ("-", 0)
        st = r["stores_total"]
        c = r.get("census", {})
        print(f"{r['season']:>2} {r['wall_s']:>6} {r['cpu_s']:>6} {r['events']:>6} {r['log_len']:>7} {sum(mix.values()):>5} "
              f"{r['persons']:>4} {r['deaths']:>4} {r['seats_held']:>4} {len(r['vacant']):>3} {len(r['seat_changes']):>3} "
              f"{st.get('grain', 0):>6} {st.get('salt', 0):>5} {str(c.get('cohort_weight')):>5} {str(c.get('eaters_short')):>5} "
              f"{r['claims_total']:>7} {tv:>14} {tn/tot:5.2f} {r['rss_mb']:>5}")
        cum.update(r["kinds"])
    print("  seat changes by season:", [(r["season"], r["seat_changes"]) for r in rows if r["seat_changes"]])
    print("  vacant at end:", rows[-1]["vacant"])
    print("  removed persons:", [(r["season"], r["removed"]) for r in rows if r["removed"]])
    print("  tenures live first/last:", rows[0]["tenures_live"], "|", rows[-1]["tenures_live"])
    print("  hunger first/last:", rows[0]["census"].get("hunger_by_settlement"), "|", rows[-1]["census"].get("hunger_by_settlement"))
    print("  uncontrolled_in_realm by season:", [r["census"].get("uncontrolled_in_realm") for r in rows])
    print("  kinds of interest per season:")
    for k in INTEREST:
        series = [r["kinds"].get(k, 0) for r in rows]
        if any(series):
            print(f"    {k:<22} {series}  total {sum(series)}")
    print("  hashes:", [r["hash"][:10] for r in rows])
    print("  distinct kinds total:", len(cum))
