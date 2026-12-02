# AGNES-02B — Independent CPM calculation

## Result
Independent forward/backward pass: **43 working days**, from **18 May 2011 08:00** to **15 July 2011 17:00**, matching the source baseline duration.

- 21 activities; 27 relationships (25 FS, 2 SS)
- 14 critical activities (Total Float = 0); 7 non-critical
- 4 complete critical route combinations because of two parallel branches at 15/16 and 19/20.

## Calendar and units
Monday–Friday, 08:00–12:00 and 13:00–17:00; 8 working hours/day. No holidays or activity-specific calendars are recorded. One working day = 480 minutes. Durations in hours are converted at 60 minutes/hour. SS lags 9→10 and 9→11 are +3 working days = 24 working hours.

## CPM logic
FS: ES(successor) >= EF(predecessor) + lag.
SS: ES(successor) >= ES(predecessor) + lag.
EF = ES + duration.
Backward pass: FS gives LS(predecessor) <= LS(successor) - lag - duration(predecessor); SS gives LS(predecessor) <= LS(successor) - lag.
Total Float = LS - ES. Free Float is the minimum remaining time to any immediate successor's applicable FS/SS constraint.

## Critical activities
**1, 2, 3, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20, 21**

Critical network:
**1 → 2 → 3 → 8 → 9 → 10 → 14 → {15,16} → 17 → 18 → {19,20} → 21**

The link 9→10 is SS +3 working days. Parallel branches 15/16 and 19/20 yield four complete route combinations.

## Non-critical activities and float

| ID | Activity | Total Float | Free Float |
|---:|---|---:|---:|
| 4 | discussion list | 26 working days | 0 |
| 5 | final discussion list | 26 working days | 16 working days |
| 6 | key technical area | 3 hours | 0 |
| 7 | DECT measurement | 3 hours | 3 hours |
| 11 | UTP / DECT / MIVA | 3 working days | 3 working days |
| 12 | I55 PABX | 10 working days | 0 |
| 13 | programming PABX | 10 working days | 10 working days |

## Baseline-date offsets
The baseline dates for activities 4, 5, 11, 12 and 13 are later than their calculated early starts by 13.25, 22.25, 1.5, 7 and 7 working days respectively. These dates remain within their CPM early/late windows. The sources do not explain why these activities were scheduled later. Do not label these gaps as proven delay, inefficiency or resource conflict.

## Limitations
The 43-day match shows that the extracted network, durations, two SS lags and stated calendar reproduce the source finish under these assumptions. It does not prove all historical resource decisions are reconstructed. No resource leveling was applied. AC equals EV at all five status dates and independent actual cost data are unavailable; CPI must not be treated as proof of actual cost control.
