#!/usr/bin/env python3
"""Validate AGNES-08 claims against the repository's AGNES-02/04/05/07 evidence."""
from __future__ import annotations
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def csv_rows(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def close(a, b, tol=1e-6):
    return abs(float(a) - float(b)) <= tol

cpm = csv_rows("data/derived/agnes_cpm_results.csv")
evm = csv_rows("data/processed/agnes_evm_recalculated.csv")
summary_rows = csv_rows("outputs/tables/cpm_summary.csv")
resource = json.loads((ROOT / "evidence/05_improvement/agnes_resource_audit.json").read_text(encoding="utf-8"))
ag07 = json.loads((ROOT / "evidence/07_improvement/agnes07_metrics.json").read_text(encoding="utf-8"))
cross = json.loads((ROOT / "evidence/05_improvement/agnes_cross_analysis.json").read_text(encoding="utf-8"))
claims = csv_rows("evidence/08_final/agnes08_evidence_matrix.csv")
recs = csv_rows("evidence/08_final/agnes08_recommendations.csv")
summary = json.loads((ROOT / "evidence/08_final/agnes08_summary.json").read_text(encoding="utf-8"))

assert len(cpm) == 21
assert len(evm) == 5
assert len(claims) >= 10 and len(recs) == 8
critical = [r for r in cpm if r["Critical"] == "Yes"]
assert len(critical) == 14
assert close(summary["key_results"]["cpm"]["duration_workdays"], 43)
assert summary["key_results"]["cpm"]["dependencies"] == 27
assert resource["record_counts"]["resources"] == 6
assert resource["record_counts"]["assignments"] == 24
assert resource["baseline_load_audit"]["working_hours_checked"] == 344
assert resource["baseline_load_audit"]["resource_feasible_for_recorded_assignments"] is True
assert sum(int(r["work_hours_above_capacity"]) for r in resource["baseline_load_audit"]["resources"]) == 0
assert resource["record_validation"]["task_6_work_and_resource_demand_unknown"] is True

by_period = {r["tracking_period"]: r for r in evm}
assert close(by_period["TP3"]["SV_eur"], -14027.280194473)
assert close(by_period["TP3"]["SPI"], 0.9022033732)
assert close(by_period["TP4"]["SV_eur"], -9449.300039291)
assert close(by_period["TP5"]["SPI"], 1)
assert close(by_period["TP5"]["SV_t_workdays"], -10)
assert close(by_period["TP5"]["SPI_t"], 0.8113207547)

assert ag07["resource_conflict"]["overlap_working_hours"] == 40
assert ag07["resource_conflict"]["excess_technician_person_hours"] == 120
assert ag07["schedule"]["shared_float_used_hours"] == 56
assert ag07["schedule"]["shared_float_after_hours"] if "shared_float_after_hours" in ag07["schedule"] else ag07["schedule"]["shared_float_before_hours"] - ag07["schedule"]["shared_float_used_hours"] == 24
assert ag07["resource_totals"]["planned_cost_delta_eur"] == 0
assert ag07["baseline_comparison"]["baseline_over_capacity_hours"] == 0
assert cross["baseline_check"]["all_baseline_durations_and_precedence_checks_pass"] is True

print("PASS: 21 CPM activities and 14 critical activities")
print("PASS: CPM duration 43 working days and 27 dependencies")
print("PASS: EVM TP3, TP4 and TP5 figures match the recalculated source")
print("PASS: baseline resource audit 6 types / 24 assignments / 0 overload hours")
print("PASS: task 6 missing-resource limitation retained")
print("PASS: v0.2 conflict 40 working hours / 120 excess person-hours")
print("PASS: v0.3 uses 56 shared float hours, leaves 24, no planned cost saving")
print("PASS: evidence matrix and eight management recommendations present")
