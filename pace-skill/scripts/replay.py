#!/usr/bin/env python3
"""Display saved PACE case records and check their structural links offline.

This script reads local JSON only. It does not call a model, run a validator,
or recompute a probe-level attribution.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
OUTCOMES = {"P", "F", "U"}
RELATIONS = {"same", "partial", "different", "unclear"}
RELATION_KEYS = ("same", "partial", "different")


def read_case(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path}: top-level JSON value must be an object")
    return value


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _normalized_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().replace("−", "-").replace("–", "-")


def check_case(case: dict[str, Any]) -> list[str]:
    """Return structural problems; an empty list means checks passed."""
    problems: list[str] = []
    provenance = case.get("provenance")
    source = case.get("source")
    card = case.get("difficulty_card")
    probe = case.get("probe")
    saved = case.get("saved_attribution")
    reviewers = case.get("reviewer_judgments")

    if not _nonempty_string(case.get("case_id")):
        problems.append("case_id is missing")
    if not isinstance(provenance, dict):
        problems.append("provenance object is missing")
        provenance = {}
    if not isinstance(source, dict):
        problems.append("source object is missing")
        source = {}
    if not isinstance(card, dict):
        problems.append("difficulty_card object is missing")
        card = {}
    if not isinstance(probe, dict):
        problems.append("probe object is missing")
        probe = {}
    if not isinstance(saved, dict):
        problems.append("saved_attribution object is missing")
        saved = {}

    for key in (
        "review_sample_id",
        "source_case_id",
        "route",
        "source_model",
        "target_model",
        "source_error_id",
        "probe_id",
    ):
        if not _nonempty_string(provenance.get(key)):
            problems.append(f"provenance.{key} is missing")

    for key in ("question", "reference_solution", "expected_answer", "model_response", "evidence_run_id"):
        if not _nonempty_string(source.get(key)):
            problems.append(f"source.{key} is missing")
    if card.get("error_id") != provenance.get("source_error_id"):
        problems.append("source error ID does not match the Card error_id")

    if probe.get("probe_id") != provenance.get("probe_id"):
        problems.append("Probe ID does not match provenance")
    if not _nonempty_string(probe.get("question")):
        problems.append("probe.question is missing")
    if not isinstance(probe.get("reference_solution"), dict):
        problems.append("probe.reference_solution must be an object")
    validation = probe.get("validation_record")
    if not isinstance(validation, dict) or not _nonempty_string(validation.get("llm_decision")):
        problems.append("saved probe validation record is missing its decision")
    problem_record = probe.get("problem_record")
    if not isinstance(problem_record, dict):
        problems.append("saved structured problem_record is missing")
    elif not isinstance(problem_record.get("stem"), str) or _normalized_text(problem_record["stem"]) != _normalized_text(probe.get("question", "")):
        problems.append("frozen question text does not match the saved benchmark stem")
    validation_pointer = probe.get("validation_record_pointer")
    if not isinstance(validation_pointer, dict):
        problems.append("validation_record_pointer is missing")
    elif not isinstance(provenance.get("project_records"), list) or not any(
        item.get("kind") == "formal Difficulty Card and saved validation"
        and item.get("path") == validation_pointer.get("path")
        and item.get("line") == validation_pointer.get("line")
        and item.get("record_id") == provenance.get("probe_id")
        for item in provenance.get("project_records", []) if isinstance(item, dict)
    ):
        problems.append("validation pointer does not match the formal benchmark record pointer")

    trajectory = case.get("trajectory")
    runs = case.get("target_runs")
    if not isinstance(runs, list) or not runs:
        problems.append("target_runs must be a nonempty list")
        runs = []
    outcomes: list[str] = []
    run_indices: list[int] = []
    for position, run in enumerate(runs, 1):
        if not isinstance(run, dict):
            problems.append(f"target_runs[{position}] must be an object")
            continue
        index = run.get("run_index")
        outcome = run.get("outcome")
        response = run.get("response")
        if not isinstance(index, int):
            problems.append(f"target run {position} has no integer run_index")
        else:
            run_indices.append(index)
        if outcome not in OUTCOMES:
            problems.append(f"target run {position} outcome must be P, F, or U")
        else:
            outcomes.append(outcome)
        if not _nonempty_string(response):
            problems.append(f"target run {position} response is missing")
    if run_indices != list(range(1, len(runs) + 1)):
        problems.append("target run indices must be ordered consecutively from 1")
    if isinstance(trajectory, str) and outcomes and trajectory != "".join(outcomes):
        problems.append("trajectory does not match the ordered target run outcomes")
    elif not isinstance(trajectory, str):
        problems.append("trajectory is missing")

    relation = str(saved.get("relation", "")).strip().lower()
    if relation not in RELATIONS | {"not_applicable"}:
        problems.append("saved attribution relation is not recognized")
    failure_runs = [
        run.get("run_index") for run in runs
        if isinstance(run, dict) and run.get("outcome") == "F"
    ]
    considered = saved.get("considered_failure_runs")
    if considered != failure_runs:
        problems.append("considered_failure_runs does not exactly cover the observed F runs")
    if not failure_runs and relation != "not_applicable":
        problems.append("a probe with no F must use not_applicable")
    if failure_runs and relation not in RELATIONS:
        problems.append("a probe with observed F runs needs one of the four relations")
    if saved.get("source") != "direct_probe_level_judge":
        problems.append("saved attribution provenance is not direct_probe_level_judge")
    if not _nonempty_string(saved.get("rationale")):
        problems.append("saved attribution rationale is missing")
    if not any(
        isinstance(item, dict)
        and item.get("kind") == "saved automated probe-level attribution"
        and item.get("path") == saved.get("record_path")
        and item.get("line") == saved.get("record_line")
        and item.get("record_id") == provenance.get("probe_id")
        for item in provenance.get("project_records", [])
    ):
        problems.append("saved attribution pointer does not match the provenance record")

    if not isinstance(provenance.get("project_records"), list) or not provenance["project_records"]:
        problems.append("project-relative record pointers are missing")
    else:
        for pos, record in enumerate(provenance["project_records"], 1):
            if not isinstance(record, dict) or not _nonempty_string(record.get("path")):
                problems.append(f"project record pointer {pos} is incomplete")
            elif Path(record["path"]).is_absolute():
                problems.append(f"project record pointer {pos} must be relative")

    if not isinstance(reviewers, list) or not reviewers:
        problems.append("reviewer_judgments must be a nonempty list")
        reviewers = []
    reviewer_ids: list[str] = []
    reviewer_relations: list[str] = []
    for pos, reviewer in enumerate(reviewers, 1):
        if not isinstance(reviewer, dict):
            problems.append(f"reviewer_judgments[{pos}] must be an object")
            continue
        reviewer_id = reviewer.get("reviewer_id")
        if not _nonempty_string(reviewer_id):
            problems.append(f"reviewer row {pos} has no anonymous reviewer_id")
        else:
            reviewer_ids.append(reviewer_id)
        scores = reviewer.get("scores")
        if not isinstance(scores, dict) or set(scores) != set(RELATION_KEYS):
            problems.append(f"reviewer row {pos} must preserve all three relation scores")
            continue
        values: list[float] = []
        valid_scores = True
        for key in RELATION_KEYS:
            value = scores[key]
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                valid_scores = False
                break
            values.append(float(value))
        if not valid_scores or not math.isclose(sum(values), 1.0, abs_tol=1e-8):
            problems.append(f"reviewer row {pos} relation scores must be finite, nonnegative, and sum to 1")
            continue
        chosen = [key for key, value in zip(RELATION_KEYS, values) if value == max(values)]
        if len(chosen) == 1:
            label = chosen[0]
            if reviewer.get("relation", "").lower() != label:
                problems.append(f"reviewer row {pos} relation does not match returned scores")
            reviewer_relations.append(label)
        if not isinstance(reviewer.get("special_case"), str):
            problems.append(f"reviewer row {pos} special_case must preserve the returned text")
        if not isinstance(reviewer.get("opinion"), str):
            problems.append(f"reviewer row {pos} opinion must preserve the returned text")
    if len(reviewer_ids) != len(set(reviewer_ids)):
        problems.append("reviewer IDs are not unique")
    if len(reviewers) != 3:
        problems.append("this teaching bundle expects the three returned reviewer rows")
    if len(reviewer_relations) == len(reviewers) and reviewer_relations and len(set(reviewer_relations)) != 1:
        problems.append("reviewer summary is not unanimous; display individual rows without a consensus claim")
    if reviewer_relations and relation in RELATIONS and any(label != relation for label in reviewer_relations):
        # Disagreement is allowed in the format, but the package summary must not hide it.
        summary = case.get("reviewer_summary", {})
        if summary.get("comparison_to_saved_relation") != "disagrees":
            problems.append("reviewer/Judge disagreement is not labeled in reviewer_summary")
    return problems


def code_block(value: str, language: str = "text") -> str:
    longest = max((len(part) for part in re.findall(r"`+", value)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{value}\n{fence}"


def json_block(value: Any) -> str:
    return code_block(json.dumps(value, ensure_ascii=False, indent=2), "json")


def render_case(case: dict[str, Any], checks: list[str]) -> str:
    provenance = case["provenance"]
    source = case["source"]
    probe = case["probe"]
    saved = case["saved_attribution"]
    lines = [
        f"# {case['case_id']}: {case.get('title', '')}",
        "",
        f"**Saved relation:** {saved['relation'].title()}  ",
        f"**Trajectory:** `{case['trajectory']}`  ",
        f"**Saved relation source:** `{saved['source']}`",
        "",
        "## Provenance",
        "",
        f"- Audit sample: `{provenance['review_sample_id']}`",
        f"- Source case: `{provenance['source_case_id']}`",
        f"- Route: `{provenance['route']}` ({provenance['source_model']} → {provenance['target_model']})",
        f"- Source Card: `{provenance['source_error_id']}`",
        f"- Probe: `{provenance['probe_id']}`",
        "",
        "Project-relative records:",
        "",
    ]
    for record in provenance.get("project_records", []):
        pointer = record.get("record_id") or record.get("row_key") or ""
        line = f" line {record['line']}" if record.get("line") else ""
        lines.append(f"- {record.get('kind', 'record')}: `{record['path']}`{line} {pointer}".rstrip())

    lines.extend([
        "",
        "## Source problem and response",
        "",
        "### Problem",
        "",
        code_block(source["question"]),
        "",
        "### Reference solution",
        "",
        code_block(source["reference_solution"]),
        "",
        f"Expected answer: {source['expected_answer']}",
        "",
        f"Source evidence run: `{source['evidence_run_id']}`",
        "",
        "### Source model response",
        "",
        code_block(source["model_response"]),
        "",
        "## Difficulty Card",
        "",
        json_block(case["difficulty_card"]),
        "",
        "## Probe and saved validation",
        "",
        "### Probe question",
        "",
        code_block(probe["question"]),
        "",
        "### Structured problem record",
        "",
        json_block(probe["problem_record"]),
        "",
        "### Reference solution",
        "",
        json_block(probe["reference_solution"]),
        "",
        "### Saved validation record",
        "",
        json_block(probe["validation_record"]),
        "",
        "## Target responses",
        "",
    ])
    for run in case["target_runs"]:
        lines.extend([
            f"### Run {run['run_index']} — {run['outcome']}",
            "",
            code_block(run["response"]),
            "",
        ])
    lines.extend([
        "## Saved automated attribution",
        "",
        f"- Relation: **{saved['relation'].title()}**",
        f"- Status: `{saved.get('status', '')}`",
        f"- Considered F runs: `{saved['considered_failure_runs']}`",
        f"- Record: `{saved.get('record_path', '')}` line {saved.get('record_line', '')}",
        "",
        saved["rationale"],
        "",
        "## Reviewer reference judgments",
        "",
    ])
    for reviewer in case["reviewer_judgments"]:
        reviewer_lines = [
            f"### {reviewer['reviewer_id']} — {reviewer['relation'].title()}",
            "",
            f"Scores: Same `{reviewer['scores']['same']}`, Partial `{reviewer['scores']['partial']}`, Different `{reviewer['scores']['different']}`  ",
            f"Problem flag: `{reviewer['special_case'] or 'none recorded'}`  ",
        ]
        if reviewer["opinion"].strip():
            reviewer_lines.append(f"Opinion: {reviewer['opinion']}")
        reviewer_lines.append("")
        lines.extend(reviewer_lines)
    summary = case.get("reviewer_summary", {})
    lines.extend([
        f"Reviewer summary: {summary.get('text', '')}",
        "",
        "## Teaching note",
        "",
        case.get("teaching_note", ""),
    ])
    if case.get("editorial_note"):
        lines.extend(["", "## Editorial note", "", case["editorial_note"]])
    lines.extend(["", "## Offline structural checks", ""])
    if checks:
        lines.extend(f"- FAIL: {item}" for item in checks)
    else:
        lines.append("- PASS: required source, Card, Probe, and attribution IDs are linked")
        lines.append("- PASS: the saved trajectory matches ordered target runs")
        lines.append("- PASS: the saved relation lists exactly every observed F run")
        lines.append("- PASS: reviewer rows retain three scores, flag, and comment fields")
    lines.append("")
    return "\n".join(lines)


def load_paths(case_path: Path | None, all_cases: bool) -> list[Path]:
    if all_cases:
        paths = sorted(EXAMPLES.glob("case_*.json"))
        if not paths:
            raise ValueError(f"no case_*.json files found in {EXAMPLES}")
        return paths
    if case_path is None:
        raise ValueError("provide a case JSON path or use --all")
    return [case_path]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", type=Path, help="one saved case JSON file")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_true", help="check every examples/case_*.json")
    parser.add_argument("--report", type=Path, help="write the readable Markdown report here")
    args = parser.parse_args()
    try:
        paths = load_paths(args.case, args.all)
        cases = [(path, read_case(path)) for path in paths]
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    duplicate_issues: dict[int, list[str]] = {i: [] for i in range(len(cases))}
    for field in ("case_id",):
        seen: dict[str, int] = {}
        for i, (_, case) in enumerate(cases):
            value = str(case.get(field, ""))
            if value in seen:
                duplicate_issues[i].append(f"duplicate {field}: {value}")
                duplicate_issues[seen[value]].append(f"duplicate {field}: {value}")
            seen[value] = i
    if args.all:
        for field in ("review_sample_id", "probe_id", "source_error_id"):
            seen = {}
            for i, (_, case) in enumerate(cases):
                value = str((case.get("provenance") or {}).get(field, ""))
                if value in seen:
                    duplicate_issues[i].append(f"duplicate provenance.{field}: {value}")
                    duplicate_issues[seen[value]].append(f"duplicate provenance.{field}: {value}")
                seen[value] = i

    reports: list[str] = []
    all_passed = True
    for i, (path, case) in enumerate(cases):
        issues = check_case(case) + duplicate_issues[i]
        all_passed = all_passed and not issues
        reports.append(render_case(case, issues))
        print(f"{'PASS' if not issues else 'FAIL'} {path}: {len(issues)} structural issue(s)")
        for issue in issues:
            print(f"  - {issue}")

    header = [
        "# PACE saved-case replay",
        "",
        f"Cases displayed: {len(cases)}",
        "Mode: offline display of saved records.",
        "",
    ]
    report = "\n".join(header + reports)
    if args.report:
        try:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(report, encoding="utf-8")
        except OSError as exc:
            print(f"error writing report: {exc}", file=sys.stderr)
            return 2
        print(f"Markdown report: {args.report}")
    else:
        print(report)
    print(f"Structural checks: {'PASS' if all_passed else 'FAIL'} ({len(cases)} case(s))")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
