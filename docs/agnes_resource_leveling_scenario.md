# AGNES-06B — Resource leveling scenario

**Status: VERIFIED — Microsoft Project Professional 16.0**

## 1. Source and scenario files

- Source model, preserved unchanged: `C2011-05_Telecom_System_Agnes_Resource_Model_v0.2.mpp`
- Alternative scenario: `C2011-05_Telecom_System_Agnes_Resource_Leveled_v0.3.mpp`
- Working folder: `C:\Users\Admin\Documents\QLDA_Agnes\`

The v0.3 file is a separate scenario copy. The v0.2 model remains available as the unlevelled comparison case.

## 2. Conflict detected in v0.2

Microsoft Project marks only the **technician** resource as overallocated.

- Maximum capacity: 3 technicians.
- Task 9 — delivering and installing glassfiber: 3 technicians, 26 May–20 June 2011.
- Task 12 — delivering and installing I55 PABX: 3 technicians, 10–16 June 2011.
- Overlap: 10–16 June, five working days.
- Combined demand during overlap: 6 technicians against capacity 3 (200% utilization).

The conflict is a result of the CPM early-start schedule in v0.2. It is not proof that the historical baseline was overallocated.

## 3. Tested leveling alternative in v0.3

An explicit leveling delay was applied to task 12 so that it starts after task 9 finishes. Task 13 moves automatically because it depends on task 12.

| Task | v0.2 CPM early-start | Published baseline | v0.3 leveled scenario | v0.3 total slack |
|---|---|---|---|---:|
| 12 — I55 PABX | 10–16 Jun 2011 | 21–27 Jun 2011 | 21–27 Jun 2011 | 1,440 min (3 working days) |
| 13 — PABX programming | 17–23 Jun 2011 | 28 Jun–4 Jul 2011 | 28 Jun–4 Jul 2011 | 1,440 min (3 working days) |

The delay is stored in Microsoft Project as a Leveling Delay of 15,840 elapsed minutes on task 12. It is a manually specified leveling scenario, not a claim that the automatic Level Now algorithm selected this exact solution. The resulting dates for tasks 12 and 13 match their published baseline dates exactly.

## 4. Verification results

| Check | Result |
|---|---|
| Tasks | 21 |
| Resources | 6 |
| Assignments | 24 |
| Resources overallocated in v0.3 | 0 |
| Technician overallocated | No |
| Project finish | 15 July 2011 17:00 — unchanged |
| Critical path | Unchanged |
| Predecessor relationships | Unchanged |
| Other task dates | Unchanged |
| Task 6 | Remains unassigned; source demand is unavailable |

Critical activity IDs remain: **1, 2, 3, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20, 21**.

The resource summary shows all six resources within their Max Units in v0.3. Work totals and resource costs are retained; the delay changes timing, not the assigned work quantities.

## 5. Limitations and interpretation

- Task 6 (*key technical area*) has no documented resource assignment in the available source data. It remains unassigned rather than inventing a resource requirement.
- Assignments represent the published plan, not actual resource usage.
- No additional people, task splitting, or project-end extension was assumed.
- The scenario demonstrates resource feasibility and schedule preservation, not cost savings. Assigned work quantities and planned resource costs are unchanged; actual cost data is not available to verify realized savings.
- The scenario uses available slack to remove the technician conflict while preserving the overall project finish.
- v0.3 is an analytical alternative for the coursework; it should be compared with the historical baseline, not described as the actual historical schedule.

## 6. Evidence files

- `AGNES_Resource_Leveled_v0.3_Verification.csv` — all 21 task dates, dependencies, slack and critical flags.
- `AGNES_Resource_Leveled_v0.3_Resource_Summary.csv` — all six resources, capacity flags, assignment counts, work and cost.
- `AGNES-06B_Resource_Leveling_Scenario.txt` — automated verification report.
