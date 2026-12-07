# Decision trace: a generated Probe is rejected before Target evaluation

## The candidate

Candidate `gen_002_037_02` asks for the equilibrium neutron flux from a source at energy `E0`, with energy-dependent scattering and absorption cross sections in a homogeneous medium. It describes energy loss through elastic scattering but does not specify the scattering kernel, the boundary condition at `E0`, or the energy range for the requested flux.

## The saved checks and final action

The primary scientific review accepted the candidate. The consistency gate returned `review_required` because the canonical answer used undeclared symbols. This was a warning that called for review, not a hard deterministic block.

The strict physics review then rejected the candidate for three concrete gaps:

1. The reference assumes a hydrogen-like, uniform-in-log-energy scattering kernel that the question never states.
2. The reference uses a source-energy boundary condition that is not given.
3. The requested energy range is not specified.

The saved reconciliation record gives `final_decision=reject`, `quality_status=llm_rejected`, and `included=false`. The candidate therefore has no admitted Probe, Target runs, or attribution relation.

This example shows why one acceptance is not enough to call a Probe validated, and why a rejected candidate must not be presented as a Target failure.

## Provenance

- Candidate and detailed validation fields: line 1 of `reports/paper_summary/main_experiment_probe_level_v3_20260914/routes/atomic_cross_model/gemini_to_gemini/formal_reconciliation/excluded_from_formal_scope.jsonl` (`challenge_id=gen_002_037_02`).
- Final stage reconciliation: line 51 of the sibling `decision_ledger.jsonl`.
- Written explanation of the stage rule: section 4E of `reports/rebuttal_analysis/generation_admission_20261108/PACE_ValidationRules_and_Examples.md`.

The gate and strict-review records are saved pipeline outputs, not independent human expert judgments.
