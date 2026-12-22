# Provenance and release boundaries

## Files used

The six complete examples are selected from the frozen 76-case independent attribution audit. Two separate early-stop decision traces use existing source-audit and Probe-admission records; they are not attribution cases and have no reviewer relation labels.

- `expert_blind_sheet.csv` supplies the UTF-8 source and probe questions, references, expected source answers, and the complete source/target responses.
- `internal_key_with_automated_labels.csv` supplies the audit-to-route, Card, Probe, and saved-diagnosis crosswalk.
- The three returned reviewer CSVs under `expert/` supply only relation scores, special-case flags, and explanations. Their reviewer-to-file mapping is withheld from the package. Mathematical question/answer text is not taken from these exports.
- The original benchmark-export records supply the exact matching formal Difficulty Card and saved validation record.
- The crosswalk's `direct_diagnosis_record` points to the saved probe-level Judge record used for the displayed automated relation and rationale.

Each case stores historical project-relative paths and a row or ID pointer. These are provenance identifiers, not paths to additional released files. The audit sheets and private mapping are not bundled in the ZIP. The package preserves audit IDs, route, case ID, source error ID, and Probe ID so the records can be traced in the project.

## What the case set supports

For each selected attribution ID, the saved automated relation matches all three returned reviewer relations, and none of the three reviewer rows has a `special_case` flag. The saved Probe validation for BIA76-027 has `semantic_status=standard_convention` and a `source_convention_dependency` quality flag; its displayed Different relation is relative to the bundled reference and stated approximation.

The direct Judge rationale, benchmark validation fields, and early-stop decisions are saved records. The two early-stop examples are pipeline decisions: the source-audit outcome is not a reviewer mechanism label, and the Probe rejection is not a Target failure.

## Prompt and implementation alignment

The accompanying `prompts/` directory contains the original experimental templates. `mechanism_judge.md` performs run-level classification; `direct_probe_judge.md` defines the joint probe-level relation. The SKILL reference documents provide operational guidance for reuse, including handling missing failed-run evidence.

The case-level validation objects preserve saved validation outcomes rather than every raw gate trace. Offline replay checks saved records and evidence links without rerunning validation or model inference.

The private reviewer-ID mapping and raw audit sheets are outside the package. Case records retain audit IDs and relative source pointers for project-level traceability.
