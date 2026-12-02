# AGNES-07 — Quantitative improvement evidence

This folder contains the reproducible comparison of the unlevelled CPM early-start resource model v0.2 and the manually leveled scenario v0.3.

- `agnes07_kpi_comparison.csv` — key before/after metrics.
- `agnes07_resource_comparison.csv` — resource-level Work, Cost and overallocation status.
- `agnes07_task_schedule_comparison.csv` — task 12 and 13 dates and slack.
- `agnes07_calculation_notes.md` — formulas, calendar assumptions and interpretation limits.
- `agnes07_metrics.json` — machine-readable results and caveats.
- `agnes07_project_com_verification.txt` — direct Microsoft Project COM read-back for both models.
- `agnes07_three_way_comparison.csv` — CPM early-start, published baseline and leveled scenario.
- `charts/agnes07_technician_capacity.svg` — comparison of technician demand against capacity in v0.2, the published baseline and v0.3.

Main interpretation: v0.3 removes the technician overload in the CPM early-start case and restores the published baseline dates for tasks 12 and 13. The published baseline was already resource-feasible for the 24 recorded assignments; no actual cost savings are demonstrated.
