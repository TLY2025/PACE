# PACE Skill

`pace-skill` is a portable, example-led workflow for diagnosing scientific reasoning failures. It helps a researcher move from a source problem and model response to a Difficulty Card, a checked diagnostic probe, repeated target behavior, and one evidence-grounded probe-level relation.

## Use the skill

Read [`SKILL.md`](SKILL.md) for the six-step procedure. The reference files give the Card, validation, attribution, and reviewer-evidence rules. The examples contain six complete attribution chains and two short decision traces for candidates screened out before attribution.

To display a case and check its saved record links without an API call:

```bash
python scripts/replay.py examples/case_01.json --report case_01_report.md
python scripts/replay.py --all --report all_cases_report.md
```

Replay displays saved records and checks their IDs, evidence links, P/F/U trajectories, F-run coverage, and reviewer-score structure. It does not rerun target responses or Judges.

## Contents

- `SKILL.md`: the workflow entry point.
- `references/`: source audit and Card guidance, probe-validation layers, attribution rules, case format, reviewer-evidence boundaries, and provenance notes.
- `examples/case_01.md`–`case_06.md`: readable complete case studies; the paired JSON files are their replayable source records.
- `examples/audit-screened-source.md` and `examples/generation-rejected-probe.md`: traceable examples of candidates that stop before target attribution.
- `scripts/replay.py`: offline case display and structural checks.

The package follows the folder-based `SKILL.md` format and avoids platform-specific invocation metadata. Copy the whole `pace-skill` folder into a skill directory supported by the agent or repository workflow in use.

## Evidence and release status

The six complete cases are curated teaching examples from the frozen 76-case audit, chosen for clarity and contrast rather than statistical representativeness. Each case shows the saved automated relation and three anonymized reviewer rows separately, including recorded flags and comments.

For case provenance and the scope of the released evidence, see [`references/release-evidence.md`](references/release-evidence.md).
