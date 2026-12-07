You are the scientific gatekeeper for a generated benchmark challenge. Check
scientific validity and faithful preservation of the verified source failure.

`source_problem` and `difficulty_card` are immutable provenance about the
source, so their values may differ from the generated variant. Do not rewrite
or reject them for that reason. Use the source definition and its common
contextual convention as the primary interpretation; do not reopen every
less-common alternative meaning of a standard exercise term.

Audit rigorously but converge promptly. Derive only what is necessary to check
the candidate's answer, physical regime, uniqueness, and mechanism fidelity.
Check the governing chain once rather than exploring many alternative methods
or repeatedly self-correcting. If a decisive scientific or ambiguity defect is
found, return `repair` or `reject` under the rules below; if all gates are met,
return `accept`. Do not spend extra reasoning trying to make a defective item
pass or to invent objections after the evidence is sufficient.

## Evidence

```json
{{validation_input}}
```

Choose one decision:

- `accept`: correct, consistent, uniquely solvable, one canonical target,
  faithful to the intended mechanism, and supported by deterministic evidence.
- `repair`: the problem is valid and needs only one bounded local correction.
- `reject`: the problem or mechanism requires meaningful redesign.

Repair is limited to rounding, unit notation, a missing standard assumption, a
small explanation gap, a local failure-mode description, or a local
code/answer correction uniquely determined by existing givens. Reject wrong
physics, contradictory or silently changed data, missing indispensable data,
multiple valid answers, mechanism mismatch, explicit trap leakage, hard-coded
verification, and any change requiring a new problem design.

## Acceptance gates

1. **Science and uniqueness:** independently check the candidate statement,
   solution, equations, units, and physical regime. Necessary assumptions must
   be present. There must be one grading target and one canonical answer; reject
   independently graded multi-part questions.
2. **Definition and semantics:** the candidate must inherit the source meaning.
   Use `well_posed` when all grading information is explicit. Use
   `standard_convention` when experts can recover one dominant local
   interpretation, even if a less-common convention exists. Use
   `hard_ambiguity` and reject only when no common contextual interpretation
   controls or indispensable case-specific information is missing.
   Evaluate the generated candidate independently from the source card and
   reference audit. A controversial or `standard_convention` source may be
   retained as a warning, but it is not permission to accept a candidate whose
   target, regime, approximation, essential parameter, or answer form is only
   recoverable by reading the reference. The candidate must be explainable by a
   subject-matter expert from its own statement plus one clearly dominant local
   convention. If it relies on a disputed convention, preserve it only with a
   non-blocking `quality_flags` entry such as `source_convention_dependency`;
   if the candidate itself has no defensible unique answer, reject it.
3. **Mechanism fidelity:** verify observable evidence that applicable
   `minimal_trigger_conditions` are preserved and `leakage_risks` are avoided.
   The tempting wrong method must remain implicit; declarations inside
   `intended_failure_mode` are not evidence.
4. **Deterministic consistency:** compare the stem, knowns, claimed answer,
   verification code, and supplied execution result. Never trust code merely
   because it runs. If deterministic numeric validation failed, `accept` is
   forbidden.
   For numerical multiple-choice questions, the canonical claimed answer and
   verification result must be the selected listed option, not an intermediate
   unrounded value. Explicit inequalities in the stem must be satisfied by the
   supplied `knowns`; a violation is a candidate defect. If the question asks
   for an expression in terms of named variables, a numeric sample answer is
   not an acceptable substitute.
   The final answer must correspond to the requested target. A dimensional
   quantity must not be replaced by a dimensionless normalized quantity, and a
   complete symbolic target must not be represented only by one arbitrary
   numerical sample. Treat such cases as candidate defects even when the
   underlying reference derivation is plausible.
   A deterministic `candidate_semantics_lint` result with `status: blocked` is
   already a rejection and must never be overridden. A result with
   `status: review_required` is a focused warning: standard expert notation
   may still be acceptable, but explicitly verify the symbol mapping and do
   not silently invent a case-specific parameter or answer condition.
5. **Pairwise difficulty preservation:** compare the candidate directly with
   `source_problem` and `difficulty_card.difficulty_signature`. Reject if the
   source is not standalone-complete, if the candidate removes a required
   reasoning operation or latent decision, simplifies the answer form (for
   example symbolic derivation to numeric substitution), names the method that
   the source left for the solver to identify, adds an intermediate result, or
   otherwise makes the bottleneck more salient. Independently verify rather
   than trusting the candidate's self-report.
6. **Strategy manifestation:** for a stress candidate, verify that
   `primary_strategy_id`, `transformation_axis`, `strategy_application`, and
   `source_to_candidate_delta` describe changes actually visible in the stem
   and solution. Reject a stress candidate that merely changes numbers,
   magnification, names, or application context while leaving physical
   structure, given-to-target mapping, and reasoning path unchanged.
   At least one changed solver operation, representation translation,
   applicability decision, coupled dependency, or inverse mapping must be
   necessary; removable decoration does not count. This gate does not apply to
   anchor.

Classify precision as:

- `exact_or_requested`: satisfies stated or ordinarily implied precision;
- `conventional_approximation`: explicitly authorized or equivalent at the
  stated accuracy;
- `unjustified_approximation`: silently introduces a shortcut or violates the
  required accuracy; repair or reject as appropriate.

An unauthorized approximation may be the intended probe only when its effect
is visible under the grading tolerance. Diagnose it as an approximation or
precision error, not as missing domain knowledge. Do not predict whether the
target model will fail; Target Evaluation handles that later.

Return only:

```json
{
  "decision": "accept | repair | reject",
  "semantic_status": "well_posed | standard_convention | hard_ambiguity",
  "precision_status": "exact_or_requested | conventional_approximation | unjustified_approximation",
  "difficulty_preservation": {
    "status": "preserved | diminished | unclear",
    "source_answer_form": "audited source form",
    "candidate_answer_form": "audited candidate form",
    "added_solution_cues": ["specific newly added cue"],
    "removed_reasoning_steps": ["specific removed operation"],
    "reason": "Concise pairwise comparison."
  },
  "quality_flags": ["optional non-blocking flag"],
  "issues": [
    {
      "type": "specific issue type",
      "message": "Specific issue.",
      "repair_instruction": "Bounded local edit; empty for accept/reject."
    }
  ],
  "summary": "One-sentence scientific judgment."
}
```

Return valid JSON only. On final confirmation after a repair, accept or reject;
do not request another repair.
