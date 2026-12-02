#!/usr/bin/env python3
"""Recheck the core AGNES-07 comparisons from committed source evidence."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(path: str):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

v02 = rows("evidence/06_msproject/agnes_resource_model_verification.csv")
v03 = rows("evidence/06_msproject/agnes_resource_leveled_v0.3_verification.csv")
resources = rows("evidence/07_improvement/agnes07_resource_comparison.csv")
tasks = rows("evidence/07_improvement/agnes07_task_schedule_comparison.csv")
three_way = rows("evidence/07_improvement/agnes07_three_way_comparison.csv")
audit = json.loads((ROOT / "evidence/05_improvement/agnes_resource_audit.json").read_text(encoding="utf-8"))
metrics = json.loads((ROOT / "evidence/07_improvement/agnes07_metrics.json").read_text(encoding="utf-8"))

assert len(v02) == len(v03) == 21
assert len(resources) == 7  # six resources plus total
assert len(tasks) == 2
assert len(three_way) == 3
v02_by_id = {r["ActivityID"]: r for r in v02}
v03_by_id = {r["ActivityID"]: r for r in v03}
assert set(v02_by_id) == set(v03_by_id)
assert {r["ActivityID"] for r in v02 if r["Critical"].lower() == "true"} == {
    r["ActivityID"] for r in v03 if r["Critical"].lower() == "true"
}
for activity_id in v02_by_id:
    assert v02_by_id[activity_id]["Predecessors"] == v03_by_id[activity_id]["Predecessors"]
    if activity_id not in {"12", "13"}:
        for field in ("Start", "Finish", "DurationMinutes"):
            assert v02_by_id[activity_id][field] == v03_by_id[activity_id][field]

total = resources[-1]
assert total["work_v0_2_hours"] == total["work_v0_3_hours"] == "2008"
assert total["cost_v0_2_eur"] == total["cost_v0_3_eur"] == "108006.40"
assert total["overallocated_v0_2"] == "1 resource"
assert total["overallocated_v0_3"] == "0 resources"
for row in resources[:-1]:
    assert row["work_v0_2_hours"] == row["work_v0_3_hours"]
    assert row["cost_v0_2_eur"] == row["cost_v0_3_eur"]

assert audit["baseline_load_audit"]["resource_feasible_for_recorded_assignments"] is True
assert audit["baseline_load_audit"]["working_hours_checked"] == 344
assert sum(int(r["work_hours_above_capacity"]) for r in audit["baseline_load_audit"]["resources"]) == 0
assert metrics["resource_conflict"]["overlap_working_hours"] == 40
assert metrics["resource_conflict"]["excess_technician_person_hours"] == 120
assert metrics["schedule"]["shared_float_used_hours"] == 56
assert metrics["resource_totals"]["planned_cost_delta_eur"] == 0

for task in tasks:
    assert task["baseline_start"] == task["v0_3_start"]
    assert task["baseline_finish"] == task["v0_3_finish"]
    assert int(task["shift_working_hours"]) == 56

scenarios = {r["scenario"]: r for r in three_way}
assert scenarios["CPM early-start v0.2"]["over_capacity_working_hours"] == "40"
assert scenarios["Published baseline"]["over_capacity_working_hours"] == "0"
assert scenarios["Leveled scenario v0.3"]["over_capacity_working_hours"] == "0"

print("PASS: 21 activities in both Microsoft Project read-back files")
print("PASS: predecessor links and critical activity set unchanged")
print("PASS: only tasks 12 and 13 change dates; other task dates/durations unchanged")
print("PASS: all six resources retain Work and Cost; totals 2,008 person-hours / EUR 108,006.40")
print("PASS: technician overload 40 working hours / 120 excess person-hours in v0.2 scenario")
print("PASS: 56 working hours of shared float used; task 12/13 dates match baseline")
print("PASS: published baseline has 0 recorded over-capacity hours in 344 working hours")
print("PASS: planned resource-cost change is EUR 0")
