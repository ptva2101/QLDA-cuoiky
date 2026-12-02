# AGNES-07 — Calculation notes and interpretation

## Calendar
- Monday to Friday.
- 08:00–12:00 and 13:00–17:00.
- 8 working hours per working day.
- 344 working hours from 18/05/2011 08:00 to 15/07/2011 17:00.

## Over-allocation
- Task 9 assigns 3 technicians from 26/05 to 20/06.
- Task 12 assigns 3 technicians from 10/06 to 16/06 in v0.2.
- Overlap window: 10/06 08:00 to 16/06 17:00 = 5 working days = 40 working hours.
- Maximum technician capacity: 3 persons.
- Demand during overlap: 3 + 3 = 6 persons.
- Peak utilization: 6 / 3 × 100% = 200%.
- Excess demand: (6 − 3) × 40 = 120 person-hours.
- After v0.3, task 12 starts on 21/06 after task 9 ends on 20/06; overlap is removed.

120 person-hours describes modeled demand above capacity. It is not evidence of actual overtime, idle time, delay cost, or extra expenditure.

## Schedule and slack
- Task 12 and task 13 each shift 7 working days = 56 working hours.
- Task 12 Total Slack: 4,800 minutes / 60 = 80 hours in v0.2; 1,440 / 60 = 24 hours in v0.3.
- Task 13 has the same slack values because it is on the same sequential path.
- Shared float consumed = 80 − 24 = 56 hours. Do not sum the two task slack reductions.
- Project Leveling Delay field on task 12 = 15,840 elapsed minutes = 11 elapsed calendar days. It is not 15,840 working minutes.
- Project finish remains 15/07/2011 17:00; critical activity IDs remain 1,2,3,8,9,10,14,15,16,17,18,19,20,21.

## Work and planned cost
Resource work and costs were read from Microsoft Project COM for both v0.2 and v0.3. Each resource's Work and Cost is identical in the two models.
- Total planned resource work = 2,008 person-hours.
- Total planned resource cost = 108,006.40 EUR.
- Planned resource cost change = 0 EUR (0%).
- The project BAC is 180,485.270056152 EUR, a broader budget measure; do not confuse it with the resource-cost subtotal.

## Baseline caveat
The AGNES-05A resource audit checks the published baseline over all 344 working hours and finds 0 hours above capacity across the 24 recorded assignments. v0.3 matches the baseline dates for tasks 12 and 13. The v0.2 overload exists in the CPM early-start scenario, not in the published baseline.

The EVM analysis reports completion on 29/07/2011, 10 working days after the 15/07/2011 baseline finish. v0.3 is a planning scenario and does not prove that the historical delay would have been avoided.

## Missing data
Task 6 has no documented resource assignment. Conclusions about resource feasibility apply only to recorded assignments. Planned assignments and rates are not actual resource-use or actual-cost evidence.
