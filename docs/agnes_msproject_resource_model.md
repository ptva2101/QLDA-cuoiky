# AGNES-06A — Microsoft Project resource model

**Status: verified on Windows Admin using Microsoft Project Professional 16.0.**

## Model files

- CPM source model: `C2011-05_Telecom_System_Agnes_CPM_v0.1.mpp`
- Resource-loaded model: `C2011-05_Telecom_System_Agnes_Resource_Model_v0.2.mpp`
- Original v0.1 was preserved; v0.2 was saved as a separate model.

## Import and read-back

| Check | Result |
|---|---:|
| Activities | 21 |
| Predecessor relationships | 27 |
| Resource types | 6 |
| Resource assignments | 24 |
| Activities with recorded assignments | 20 |
| Task 6 assignments | 0 — source demand is unavailable |
| Critical activities | 14 |
| Schedule changes after resource import | None |

Critical activity IDs: **1, 2, 3, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20, 21**.

The v0.2 schedule retains the CPM dates, durations, predecessor links, Total Slack and Critical flags from v0.1. The project spans 18 May 2011 08:00 to 15 July 2011 17:00 (43 working days / 344 working hours). Historical baseline dates are stored in Baseline Start and Baseline Finish fields; no constraints were added to force dates.

## Resource configuration

| Resource | Max Units | Standard rate | Cost per use |
|---|---:|---:|---:|
| project leader | 1 | EUR 100/hour | EUR 0 |
| procurement manager | 1 | EUR 55/hour | EUR 0 |
| technician | 3 | EUR 46/hour | EUR 0 |
| programmer | 1 | EUR 80/hour | EUR 0 |
| steeplejack | 1 | EUR 0/hour | EUR 200 |
| subcontracted technicians | 9 | EUR 55.20/hour | EUR 0 |

Project currency is EUR. The source does not specify Accrue At for the six resources, so those settings were not inferred.

## Source limitation

Task 6 (*key technical area*) has no recorded resource assignment in the source workbook, any of the five tracking sheets, or ProTrack. Its resource type, units and work are unknown. It was deliberately left unassigned; this does not mean the real activity used no resources.

Assignments represent the published plan, not actual resource usage. No resource leveling was run in v0.2.

## Interpretation

AGNES-05B found that CPM early-start dates would place tasks 9 and 12 together, requiring six technicians against a capacity of three for five working days. This is a resource conflict in the CPM early-start model, not proof that the historical baseline was overallocated. The v0.2 model provides the unlevelled resource-loaded case for comparison with the v0.3 leveling scenario.

## Evidence files

- `evidence/06_msproject/agnes_resource_model_verification.csv` — 21 task records read back from Microsoft Project.
- `evidence/06_msproject/agnes_resource_sheet_verification.csv` — six resource definitions read back from Microsoft Project.
- `evidence/06_msproject/agnes_resource_model_verification.txt` — automated verification summary.
