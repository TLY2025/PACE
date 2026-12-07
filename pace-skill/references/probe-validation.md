# Probe construction and validation

Use this reference when designing or checking a new Probe. The purpose is to answer two separate questions: **is the candidate scientifically and mechanically gradeable?** and **does it still test the Card's causal mechanism?** A target failure answers neither question by itself.

## Construct the candidate

1. Copy the Card's trigger conditions, source task, required reasoning operations, latent choices, and answer form into a short design note.
2. Choose one meaningful transformation. Preserve the causal trigger; do not add unrelated complexity just to make the item longer or harder.
3. Write a self-contained stem with all facts needed for a unique answer. Do not supply the method, an intermediate answer, or a Card-specific hint.
4. Solve it independently. State the reference derivation, units, tolerances, and accepted equivalent forms.
5. Create verification code only when it can compute the answer from the listed givens. Never hard-code the expected answer in place of a check.

## Write deterministic checks

Build the checker from the probe's stated givens and calculate the requested result in code. Check the declared answer, units, tolerance, answer format, and any important boundary conditions; save the inputs, computed result, and pass/fail reason. Use exact arithmetic or SymPy for symbolic relations, and numerical checks with explicit tolerances for approximate results. Keep the checked equations consistent with the independently reviewed physical model: code can verify a calculation under that model, while scientific review establishes whether the model and assumptions fit the question.

## Check the candidate in layers

The saved PACE admission workflow has these checks:

1. **Format and schema:** required fields, types, givens, and answer metadata agree.
2. **Deterministic semantic lint:** catches narrow contradictions. `blocked` is a hard stop; `review_required` is a warning for focused review, not an automatic rejection.
3. **Executable answer contract:** run supplied verification code and compare its result with the declared answer, units, and output structure.
4. **Primary scientific review:** check well-posedness, physics, reference consistency, uniqueness, and mechanism preservation. A primary `reject` is terminal; a bounded repair must be rechecked.
5. **Final consistency and strict physics review (stage 2):** run only after the Primary scientific review accepts the candidate. Combine the deterministic physics gate with the strict physics review and preserve their joint decision and warning state.

## Final scientific admission decision

Only a candidate accepted by the Primary scientific review (stage 1) enters stage 2. The table gives the frozen joint decision for the stage-2 deterministic gate and strict physics review; it does not replace the earlier format, semantic, and executable checks:

| Deterministic gate | Strict physics review | Final handling | Saved status |
| --- | --- | --- | --- |
| `blocked` | not called | hard deterministic rejection | `hard_deterministic_reject` |
| `pass` | accept | clean admission | `clean` |
| `pass` | reject | flagged physics concern; retain | `flagged_physics_concern` |
| `review_required` | accept | flagged gate concern; retain | `flagged_gate_concern` |
| `review_required` | reject | rejected; not admitted to Bench | `llm_rejected` |

A Primary `reject` is terminal and does not enter stage 2. If a bounded repair is made, review the repaired candidate again; only a new Primary `accept` proceeds to stage 2. Missing, failed, or incomplete review evidence stays `pending` and is not admission. An explicit review `reject` follows the table. `review_required` is a concern, not a hard rejection; only `blocked` is a hard deterministic stop. See `reports/rebuttal_analysis/generation_admission_20261108/PACE_ValidationRules_and_Examples.md` in the full repository for the frozen rules and records.

## Status language

Record which artifact supplied each status. For example:

```text
validation record: saved benchmark row
primary decision: accept
semantic status: well_posed
precision status: exact_or_requested
quality flags: []
full gate ledger: not included in this case packet
```

The six bundled examples have matching saved PACE-Bench rows whose `validation` fields are shown in the JSON. Their wording and reference answer match the frozen case sheet. These are saved validation records, not fresh validation performed by this Skill.

## Existing PACE prompts and tool boundaries

- `../../prompts/probe_generator.md` defines anchor/stress generation and mechanism-preservation constraints.
- `../../prompts/scientific_validator.md` defines the ordinary scientific review.
- `../../prompts/physics_consistency_auditor.md` defines a complementary strict physics review.
- `../../prompts/probe_repairer.md` defines bounded repair.
- `src/format_validator.py`, `src/candidate_semantics_lint.py`, `src/numeric_validator.py`, `src/scientific_consistency_gate.py`, and `src/physics_consistency_gate.py` implement deterministic checks.

These project paths are references for users of the original repository. This Skill does not require those scripts or prompts to explain the validation purpose; a portable user should record the equivalent status fields produced by their own workflow.
