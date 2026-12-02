#!/usr/bin/env python3
"""Recalculate Agnes CPM from the two AGNES-02A CSV files (stdlib only)."""
import csv
from collections import defaultdict, deque
from datetime import date, datetime, time, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACT = ROOT / "data/processed/agnes_cpm_activities.csv"
DEP = ROOT / "data/processed/agnes_cpm_dependencies.csv"
OUT = ROOT / "data/derived/agnes_cpm_results.csv"
ANCHOR = date(2011, 1, 3)  # Monday
DAY = 480  # working minutes

def wd(d): return d.weekday() < 5

def day_index(d):
    n, cur = 0, ANCHOR
    while cur < d:
        if wd(cur): n += 1
        cur += timedelta(days=1)
    return n

def to_work_minutes(s):
    dt = datetime.fromisoformat(s)
    t = dt.time()
    if time(8) <= t <= time(12):
        within = (t.hour - 8) * 60 + t.minute
    elif time(13) <= t <= time(17):
        within = 240 + (t.hour - 13) * 60 + t.minute
    else:
        raise ValueError(f"Outside working hours: {s}")
    return day_index(dt.date()) * DAY + within

def from_work_minutes(v, finish=False):
    idx, off = divmod(round(v), DAY)
    d = ANCHOR
    while idx:
        d += timedelta(days=1)
        if wd(d): idx -= 1
    if finish and off == 0:
        d -= timedelta(days=1)
        while not wd(d): d -= timedelta(days=1)
        return datetime.combine(d, time(17))
    if finish and off == 240:
        return datetime.combine(d, time(12))
    if off < 240:
        return datetime.combine(d, time(8)) + timedelta(minutes=off)
    return datetime.combine(d, time(13)) + timedelta(minutes=off - 240)

def duration_minutes(s):
    s = s.strip().lower()
    if s.endswith("d"): return float(s[:-1]) * DAY
    if s.endswith("h"): return float(s[:-1]) * 60
    raise ValueError(f"Unknown duration: {s}")

def main():
    with ACT.open(encoding="utf-8-sig", newline="") as f:
        activities = list(csv.DictReader(f))
    with DEP.open(encoding="utf-8-sig", newline="") as f:
        dependencies = list(csv.DictReader(f))
    a = {int(x["Activity ID"]): x for x in activities}
    ids = sorted(a)
    if len(ids) != 21 or len(dependencies) != 27:
        raise SystemExit("Expected exactly 21 activities and 27 dependencies.")
    dur = {i: duration_minutes(a[i]["Duration"]) for i in ids}
    baseline = {i: to_work_minutes(a[i]["Baseline Start"]) for i in ids}
    pred, succ = defaultdict(list), defaultdict(list)
    indeg = {i: 0 for i in ids}
    for r in dependencies:
        p, s = int(r["Predecessor ID"]), int(r["Successor ID"])
        if p not in a or s not in a: raise ValueError(f"Unknown ID in {p}->{s}")
        typ = r["Relationship Type"].upper()
        lag = float(r["Lag"])
        unit = r["Lag Unit"].lower()
        if unit == "working days": lag *= DAY
        elif unit in ("working hours", "hours"): lag *= 60
        else: raise ValueError(f"Unknown lag unit: {unit}")
        pred[s].append((p, typ, lag)); succ[p].append((s, typ, lag)); indeg[s] += 1
    q = deque(i for i in ids if indeg[i] == 0); order=[]
    while q:
        i=q.popleft(); order.append(i)
        for s,_,_ in succ[i]:
            indeg[s]-=1
            if indeg[s]==0: q.append(s)
    if len(order)!=len(ids): raise SystemExit("Dependency cycle detected.")
    project_start=min(baseline.values())
    es,ef={},{}
    for i in order:
        es[i]=project_start if not pred[i] else max(
            ef[p]+lag if typ=="FS" else es[p]+lag for p,typ,lag in pred[i])
        ef[i]=es[i]+dur[i]
    terminals=[i for i in ids if not succ[i]]
    project_finish=max(ef[i] for i in terminals)
    ls,lf={},{}
    for i in reversed(order):
        if not succ[i]: lf[i]=project_finish; ls[i]=lf[i]-dur[i]
        else:
            ls[i]=min(ls[s]-lag-dur[i] if typ=="FS" else ls[s]-lag
                      for s,typ,lag in succ[i])
            lf[i]=ls[i]+dur[i]
    tf={i:ls[i]-es[i] for i in ids}
    ff={}
    for i in ids:
        ff[i]=(min(es[s]-(ef[i]+lag) if typ=="FS" else es[s]-(es[i]+lag)
                   for s,typ,lag in succ[i]) if succ[i] else project_finish-ef[i])
    fields=["Activity ID","Activity Name","Duration","Baseline Start","Baseline Finish",
            "ES","EF","LS","LF","Total Float (working hours)",
            "Total Float (working days)","Free Float (working hours)","Critical",
            "Baseline Start Offset from ES (working days)"]
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for i in ids:
            fmt=lambda v,fin=False: from_work_minutes(v,fin).isoformat(sep=" ")
            w.writerow({
                "Activity ID":i,"Activity Name":a[i]["Activity Name"],"Duration":a[i]["Duration"],
                "Baseline Start":a[i]["Baseline Start"],"Baseline Finish":a[i]["Baseline Finish"],
                "ES":fmt(es[i]),"EF":fmt(ef[i],True),"LS":fmt(ls[i]),"LF":fmt(lf[i],True),
                "Total Float (working hours)":round(tf[i]/60,3),
                "Total Float (working days)":round(tf[i]/DAY,3),
                "Free Float (working hours)":round(ff[i]/60,3),
                "Critical":"Yes" if abs(tf[i])<1e-8 else "No",
                "Baseline Start Offset from ES (working days)":round((baseline[i]-es[i])/DAY,3)})
    print(f"CPM duration: {(project_finish-project_start)/DAY:.3f} working days")
    print("Critical activity IDs:", [i for i in ids if abs(tf[i])<1e-8])
    print("Wrote:", OUT)

if __name__ == "__main__": main()
