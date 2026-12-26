"""horizontal.py -- event counts season by season for the long runs (what accumulates, what ends). PYTHONHASHSEED=0 python harness/horizontal.py"""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simlib as S, render as R, analyze as A
K = "record.forged record.created record.spoiled petition.filed matter.determined matter.carried construal.impossible compliance.given compliance.failed dispensation.ignored plot.laid riot.made riot.put_down commitment.made commitment.ended tie.refused proposition.uttered hunger.began hunger.ended requisition.unlicensed requisition.taken travel.moved army.arrived field.unopposed field.won field.lost rung.razed rung.founded rung.seized office.established confer.held person.died scar.taken scar.healed challenge.issued duel.yielded condition.worn site.restored body.changed march.declared declare.refused train.refused".split()


def main():
    for run, ds in A.runs(A.LONG + ("KingDies", "NobodyActs")).items():
        print(f"### {run}")
        cs = [collections.Counter(e["kind"] for e in dg["events"]) for dg in ds[1:]]
        for k in K:
            if any(c[k] for c in cs):
                print(f"{k}: " + " ".join(str(c[k]) for c in cs))
        print("grain held on land:", " ".join(str(sum(v["stores"].get("grain", 0) for v in dg["state"]["land"].values())) for dg in ds[1:]))
        print("sites: mean condition (of 1000)", " ".join(str(round(sum(x[2] for x in dg["state"]["sites"].values()) / max(len(dg["state"]["sites"]), 1))) for dg in ds[1:]), "| sites under 500:", " ".join(str(sum(1 for x in dg["state"]["sites"].values() if x[2] < 500)) for dg in ds[1:]), "| hearth grain:", " ".join(str(dg["state"]["hearth_grain"])[:40] for dg in ds[1:]))


main()
