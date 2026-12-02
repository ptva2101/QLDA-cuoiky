# Microsoft Project models

The three files in this directory were created or read back on Windows Admin using Microsoft Project Professional 16.0.

| File | Purpose |
|---|---|
| `C2011-05_Telecom_System_Agnes_CPM_v0.1.mpp` | CPM model with the original 21 activities and 27 dependencies |
| `C2011-05_Telecom_System_Agnes_Resource_Model_v0.2.mpp` | Resource-loaded CPM early-start model; preserves the CPM dates and shows technician overallocation |
| `C2011-05_Telecom_System_Agnes_Resource_Leveled_v0.3.mpp` | Alternative leveling scenario; task 12 delayed to use available slack and remove recorded technician overallocation without changing project finish |

The v0.2 and v0.3 models are analytical scenarios, not claims about actual historical resource usage. Task 6 remains unassigned because the published source does not identify its resource demand.

Read the detailed verification reports in `docs/agnes_msproject_resource_model.md` and `docs/agnes_resource_leveling_scenario.md`.
