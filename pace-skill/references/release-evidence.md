# Provenance and release boundaries

## Files used

The six complete examples are selected from the frozen review sample under `reports/rebuttal_analysis/blind_attribution_audit_v4_76_seed42/`. Two separate early-stop decision traces use existing source-audit and Probe-admission records; they are not attribution cases and have no reviewer relation labels.

- `expert_blind_sheet.csv` supplies the UTF-8 source and probe questions, references, expected source answers, and the complete source/target responses.
- `internal_key_with_automated_labels.csv` supplies the audit-to-route, Card, Probe, and saved-diagnosis crosswalk.
- The three returned reviewer CSVs under `expert/` supply only relation scores, special-case flags, and explanations. Their reviewer-to-file mapping is withheld from the package. Mathematical question/answer text is not taken from these exports.
- `reports/public_release/pace_public_export_v6_draft_20260923/routes/<route>/PACE-Bench/benchmark.jsonl` supplies the exact matching formal Difficulty Card and saved validation record.
- The crosswalk's `direct_diagnosis_record` points to the saved probe-level Judge record used for the displayed automated relation and rationale.

Each case stores relative paths and a row or ID pointer. The audit sheets and private mapping are not bundled in the ZIP. The package preserves audit IDs, route, case ID, source error ID, and Probe ID so the records can be traced in the project.

## What the case set supports

For each selected attribution ID, the saved automated relation matches all three returned reviewer relations, and none of the three reviewer rows has a `special_case` flag. The saved Probe validation for BIA76-027 has `semantic_status=standard_convention` and a `source_convention_dependency` quality flag; its displayed Different relation is relative to the bundled reference and stated approximation.

The direct Judge rationale, benchmark validation fields, and early-stop decisions are saved records. The two early-stop examples are pipeline decisions: the source-audit outcome is not a reviewer mechanism label, and the Probe rejection is not a Target failure.

## Prompt and implementation alignment

In this checkout, `prompts/direct_probe_judge.md` and `PACE_release/prompts/direct_probe_judge.md` are identical. The two `card_reviewer.md` files are also identical. `prompts/source_analyzer.md` and `prompts/probe_generator.md` are absent at repository-root `prompts/`; their current copies are under `PACE_release/prompts/`.

`PACE_release/prompts/mechanism_judge.md` is run-level classification; `direct_probe_judge.md` defines the one probe-level relation. The code reducer in `src/diagnostic_status.py` summarizes stored relation labels and does not inspect response text. `scripts/compare_probe_level_direct_judge.py::reduce_relations` returns `None` for an expected-count mismatch, while the direct prompt describes missing expected F evidence as `unclear`. The portable rule in this Skill follows the evidence contract and records the code/output difference; see [`attribution-contract.md`](attribution-contract.md).

For Probe admission, the five layers and stage-2 disposition are documented in `reports/rebuttal_analysis/generation_admission_20261108/PACE_ValidationRules_and_Examples.md` and `src/`. The case-level validation object in PACE-Bench does not expose every raw gate trace. This Skill labels it as a saved validation record rather than a newly executed full validation.

The private reviewer-ID mapping and raw audit sheets are outside the package. Case records retain audit IDs and relative source pointers for project-level traceability.
