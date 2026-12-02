#!/usr/bin/env python3
"""Audit the fixed DSLIB v3.4 release and optionally extract its Agnes inputs."""

import argparse
import csv
import hashlib
import io
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime
from graphlib import TopologicalSorter
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

from openpyxl import load_workbook


PROJECT_ID = "C2011-05"
PROJECT_NAME = "Telecom System Agnes"
STEM = f"{PROJECT_ID} {PROJECT_NAME}"
RELEASE_ROOT = "DSLIB 3.4"
RELEASE_SIZE = 137_394_368
RELEASE_SHA256 = "19f87632c589f5d49f72b5f071992efc6379df2beb35f1efd3a60ac1381dc277"
MEMBERS = {
    "project_workbook": f"Excel/{STEM}.xlsx",
    "protrack_zip": f"Protrack/{STEM}.p2x.zip",
    "project_card": f"Project Card/{STEM}.pdf",
    "analysis_workbook": "DSLIB_Analysis_Sheet.xlsx",
    "readme": "Readme.rtf",
}
PROJECT_MEMBERS = ("project_workbook", "protrack_zip", "project_card")
TRACKING_SHEETS = ("Project Control - TP1", "TP2", "TP3", "TP4", "TP5")
CSV_PATH = Path(__file__).resolve().parents[2] / "agnes_tracking_dates.csv"


def file_metadata(path, content):
    return {"path": str(path), "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()}


def matches_project(path):
    return PurePosixPath(path).name.startswith(f"{PROJECT_ID} ")


def read_release(path):
    with path.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    if path.stat().st_size != RELEASE_SIZE or digest != RELEASE_SHA256:
        raise ValueError(f"Archive must match the published v3.4 size and SHA-256 (got {digest})")

    with ZipFile(path) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"ZIP member failed CRC validation: {bad_member}")
        files = [member for member in archive.infolist() if not member.is_dir()]
        project_paths = {
            member.filename for member in files
            if member.filename.startswith(f"{RELEASE_ROOT}/") and matches_project(member.filename)
        }
        expected = {f"{RELEASE_ROOT}/{MEMBERS[key]}" for key in PROJECT_MEMBERS}
        if project_paths != expected:
            raise ValueError(f"Unexpected project member list: {sorted(project_paths)}")
        counts = Counter()
        for member in files:
            member_path = PurePosixPath(member.filename)
            group = member_path.parent.name if member_path.parts[0] == RELEASE_ROOT else member_path.parts[0]
            counts[f"{group}/{member_path.suffix or '(no extension)'}"] += 1
        metadata = {
            "version": "DSLIB_v3.4",
            "bytes": RELEASE_SIZE,
            "sha256": digest,
            "file_count_including_system_entries": len(files),
            "uncompressed_bytes": sum(member.file_size for member in files),
            "file_counts_by_group_and_extension": dict(sorted(counts.items())),
        }
        inputs = {key: (f"{RELEASE_ROOT}/{member}", archive.read(f"{RELEASE_ROOT}/{member}"))
                  for key, member in MEMBERS.items()}

    with ZipFile(io.BytesIO(inputs["protrack_zip"][1])) as archive:
        source = f"{STEM}.p2x"
        inputs["protrack_xml"] = (f"{inputs['protrack_zip'][0]}!/{source}", archive.read(source))
    return metadata, inputs


def sheet_inventory(data):
    with ZipFile(io.BytesIO(data)) as archive:
        chart_count = sum(re.fullmatch(r"xl/charts/chart\d+\.xml", name) is not None
                          for name in archive.namelist())
    workbook = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    try:
        sheets = {sheet.title: {"rows": sheet.max_row, "columns": sheet.max_column,
                                "populated_cells": sum(value is not None for row in sheet.values for value in row)}
                  for sheet in workbook}
        return sheets, chart_count
    finally:
        workbook.close()


def audit_workbook(workbook):
    baseline = list(workbook["Baseline Schedule"].values)
    tasks = {row[0]: row for row in baseline[3:] if isinstance(row[0], int) and row[0] > 0}
    links = set()
    for task_id, row in tasks.items():
        for relation in (row[3] or "").split(";"):
            if not relation:
                continue
            match = re.fullmatch(r"(\d+)(FS|SS)(?:\+(\d+)d)?", relation)
            if match is None:
                raise ValueError(f"Unexpected predecessor syntax: {relation}")
            predecessor, kind, lag_days = match.groups()
            links.add((int(predecessor), task_id, kind, int(lag_days or 0)))
    if any(predecessor not in tasks for predecessor, _, _, _ in links):
        raise ValueError("Predecessor ID absent from baseline")
    successors = {(task_id, int(match[2]), match[1], int(match[3] or 0))
                  for task_id, row in tasks.items()
                  for match in re.finditer(r"(FS|SS)(\d+)(?:\+(\d+)d)?", row[4] or "")}
    if links != successors:
        raise ValueError("Predecessor and successor lists disagree")
    graph = TopologicalSorter({task_id: [] for task_id in tasks})
    for predecessor, successor, _, _ in links:
        graph.add(successor, predecessor)
    tuple(graph.static_order())  # Raises if the network contains a cycle.

    summary = baseline[2]
    agenda = list(workbook["Agenda"].values)
    resources = [row for row in list(workbook["Resources"].values)[2:] if isinstance(row[0], int)]
    result = {
        "activities": len(tasks),
        "activities_with_duration": sum(row[7] is not None for row in tasks.values()),
        "activities_with_baseline_dates": sum(row[5] is not None and row[6] is not None for row in tasks.values()),
        "activities_with_planned_cost": sum(row[13] is not None for row in tasks.values()),
        "activities_with_resource_demand": sum(row[8] is not None for row in tasks.values()),
        "relations": dict(sorted(Counter(kind for _, _, kind, _ in links).items())),
        "positive_lag_workdays": sorted(lag for _, _, _, lag in links if lag > 0),
        "planned_start": summary[5].isoformat(),
        "planned_finish": summary[6].isoformat(),
        "planned_duration": summary[7],
        "budget_at_completion_eur": round(summary[13], 2),
        "resource_types": dict(Counter(row[2] for row in resources)),
        "resource_assignments": sum(len([item for item in row[6].split(";") if item]) for row in resources),
        "working_days": [row[3] for row in agenda[1:] if row[4] == "Yes"],
        "daily_working_hours": sum(row[1] == "Yes" for row in agenda),
        "listed_holidays": sum(row[6] is not None for row in agenda[1:]),
    }
    overview = list(workbook["Tracking Overview"].values)[2:]
    tracking = []
    for index, sheet_name in enumerate(TRACKING_SHEETS):
        rows = list(workbook[sheet_name].values)
        details = {row[0]: row for row in rows[5:] if isinstance(row[0], int)}
        status = rows[0][2]
        project = rows[4]
        values = project[23], project[22], project[18]
        if details.keys() != tasks.keys() or (status, *values) != overview[index][2:6]:
            raise ValueError(f"Tracking data disagrees with the task list or overview: {sheet_name}")
        counts = {rows[3][column]: sum(row[column] is not None for row in details.values())
                  for column in (11, 12, 18, 20, 22, 23)}
        tracking.append({
            "sheet": sheet_name,
            "status_date": status.isoformat(),
            "project_tracking_duration": project[12],
            "populated_activity_cells": counts,
            "activity_states": dict(sorted(Counter(row[21] for row in details.values()).items())),
            "project_evm_values_present": all(value is not None for value in values),
            "project_percent_matches_ev_over_bac": abs(project[20] - project[22] / summary[13]) < 1e-10,
            "project_ev_and_ac_equal_to_cent": round(project[22], 2) == round(project[18], 2),
            "absolute_project_ev_ac_difference_eur": round(abs(project[22] - project[18]), 9),
        })
    return result, tasks, links, tracking


def audit_protrack(data, baseline, tasks, links, tracking):
    project = ET.fromstring(data)
    activities = project.findall("Activities/Activity")
    relations = project.findall("Relations/Relation")
    # Compare these codes with the workbook's visible FS/SS labels for this release.
    xml_links = {(int(link.findtext("FromTask")), int(link.findtext("ToTask")),
                  {"2": "FS", "0": "SS"}[link.findtext("LagType")], int(link.findtext("Lag")))
                 for link in relations}
    periods = project.findall("TrackingList/TrackingPeriod")
    period_dates = [datetime.strptime(period.findtext("EndDate"), "%d%m%Y%H%M").isoformat() for period in periods]
    resources = project.findall("Resources/Resource")
    assignments = project.findall("ResourceAssignments/ResourceAssignment")
    working_hours = baseline["daily_working_hours"]
    if (project.findtext("NAME") != PROJECT_NAME
            or len(activities) != len(tasks)
            or {int(task.findtext("UniqueID")) for task in activities} != tasks.keys()
            or len(relations) != len(links)
            or xml_links != {(src, dst, kind, days * working_hours) for src, dst, kind, days in links}
            or period_dates != [period["status_date"] for period in tracking]
            or len(resources) != sum(baseline["resource_types"].values())
            or len(assignments) != baseline["resource_assignments"]):
        raise ValueError("ProTrack and Excel disagree on identity, tasks, links, periods or resources")

    groups = project.findall("TrackingList/TProTrackActivities-1")
    records_by_period = [group.findall("TProTrackActivityTracking-1") for group in groups]
    # This P2X uses the literal 0 where Excel has a blank actual start.
    starts_by_period = [sum(record.findtext("ActualStart") not in (None, "", "0") for record in records)
                        for records in records_by_period]
    if ([len(records) for records in records_by_period] != [len(tasks)] * len(tracking)
            or starts_by_period != [period["populated_activity_cells"]["Actual Start"] for period in tracking]):
        raise ValueError("ProTrack and Excel disagree on tracking record or actual start counts")
    records = [record for period in records_by_period for record in period]
    return {
        "activities": len(activities),
        "relations": len(relations),
        "resources": len(resources),
        "resource_assignments": len(assignments),
        "resource_calendar_breakpoints": sum(len(series) for series in project.findall(
            "Resources/DATEPERCSERIE/DATEPERCBREAKPOINTS")),
        "tracking_periods": len(periods),
        "tracking_records": len(records),
        "tracking_fields": sorted({field.tag for record in records for field in record}),
        "nonzero_actual_cost_deviations": sum(float(record.findtext("ActualCostDev")) != 0 for record in records),
        "xml_sections": list(dict.fromkeys(section.tag for section in project)),
    }


def audit_analysis_workbook(workbook):
    rows = [(number, row) for number, row in enumerate(workbook["DSLIB"].values, 1) if row[0] == PROJECT_ID]
    if len(rows) != 1 or rows[0][1][1] != PROJECT_NAME:
        raise ValueError("Unexpected Agnes entry in the DSLIB index")
    row_number, project = rows[0]
    updates = Counter()
    version = None
    for row in workbook["Updates"].values:
        if version_match := re.search(r"DSLIB Version (\d+\.\d+)", str(row[0])):
            version = version_match[1]
        if version and re.fullmatch(r"C\d{4}-\d{2}", str(row[0])):
            updates[version] += 1
    return {
        "project_index_row": row_number,
        "resource_conflict_classification": project[16],
        "tracking_authenticity_code": project[9],
        "update_rows_by_version": dict(updates),
        "agnes_update_rows": [i for i, row in enumerate(workbook["Updates"].values, 1) if PROJECT_ID in row],
        "agnes_known_problem_rows": [i for i, row in enumerate(workbook["Known Problems"].values, 1)
                                     if PROJECT_ID in row],
    }


def verify_tracking_csv(tracking):
    with CSV_PATH.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    actual = [(row["project_id"], int(row["update_number"]), row["status_date"],
               int(row["elapsed_workday_on_baseline_calendar"]), row["source_doi"]) for row in rows]
    expected = [(PROJECT_ID, i, period["status_date"][:10], int(period["project_tracking_duration"].removesuffix("d")),
                 "10.1016/j.autcon.2022.104583") for i, period in enumerate(tracking, 1)]
    if actual != expected:
        raise ValueError("Tracking date CSV differs from the release dates or workday numbers")
    return {**file_metadata(CSV_PATH.name, CSV_PATH.read_bytes()), "matching_rows": len(rows)}


def extract_inputs(inputs, directory):
    directory.mkdir(parents=True, exist_ok=True)
    pending = []
    for member_path, content in inputs.values():
        target = directory / PurePosixPath(member_path).name
        if target.exists():
            if target.read_bytes() != content:
                raise FileExistsError(f"Keeping existing file with different content: {target}")
        else:
            pending.append((target, content))
    for target, content in pending:
        with target.open("xb") as handle:
            handle.write(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Path to the official DSLIB3.4.zip asset")
    parser.add_argument("--extract-to", type=Path, help="Optional local directory for the six audited inputs")
    args = parser.parse_args()

    archive, inputs = read_release(args.archive)
    file_info = {key: file_metadata(*source) for key, source in inputs.items()}
    for key in ("project_workbook", "analysis_workbook"):
        sheets, chart_count = sheet_inventory(inputs[key][1])
        file_info[key].update(sheet_count=len(sheets), sheets=sheets, chart_count=chart_count)

    project_workbook = load_workbook(io.BytesIO(inputs["project_workbook"][1]), read_only=True, data_only=True)
    analysis_workbook = load_workbook(io.BytesIO(inputs["analysis_workbook"][1]), read_only=True, data_only=True)
    try:
        baseline, tasks, links, tracking = audit_workbook(project_workbook)
        release_index = audit_analysis_workbook(analysis_workbook)
    finally:
        project_workbook.close()
        analysis_workbook.close()

    result = {
        "project_id": PROJECT_ID,
        "project_name": PROJECT_NAME,
        "archive": archive,
        "files": file_info,
        "release_index": release_index,
        "baseline": baseline,
        "tracking": tracking,
        "protrack": audit_protrack(inputs["protrack_xml"][1], baseline, tasks, links, tracking),
        "repository_csv": verify_tracking_csv(tracking),
    }
    if args.extract_to:
        extract_inputs(inputs, args.extract_to)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
