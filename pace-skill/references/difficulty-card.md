# Source audit and Difficulty Cards

Use this reference while deciding whether a source response supports a reusable failure and while writing its Card. Optional implementation references in the full repository: `PACE_release/prompts/source_analyzer.md` (source decisions and schema) and `PACE_release/prompts/card_reviewer.md` (review checks). These prompt files are not included in this portable package.

## Decide whether a source failure is attributable

Audit the statement before trusting its reference. Identify the requested quantity, definitions, units, reference state, coordinates, sign convention, approximation, and other facts that determine a unique answer. A standard local convention may be enough when it is clearly dominant in the field; a convention that appears only in the reference is not evidence that the problem supplied it.

Check the reference independently, then compare the model's reasoning and answer. Preserve one of these distinctions:

| Finding | What to do |
|---|---|
| Valid but equivalent answer | Do not create a failure Card. |
| Reference or grading error | Record `reference_error`; do not treat the model as failed against a bad key. |
| Equally defensible readings with different answers, or missing essential data | Record `ambiguous_problem`; request clarification or repair the source before Card creation. |
| Wrong answer, but no visible reusable cause | Record `unattributable_failure`; do not infer a mechanism from the answer alone. |
| Specific, transferable, outcome-changing error | Record `model_failure` and write a Card for the supported mechanism. |

An isolated arithmetic slip can be a failure under a strict answer contract without supporting a reusable Card. Verbosity, method preference, or a remote alternative convention is not by itself a scientific weakness.

## Card fields

The PACE source-analyzer schema is version 5. Its core causal story should be easy to read even when the full schema is stored:

| Field | Write down |
|---|---|
| `bottleneck_step` | The first step that changes the scientific result. |
| `model_action` | The operation visible in the cited source response. |
| `correct_action` | The checked operation required by this source problem. |
| `error_mechanism` / `trigger` | Why the wrong move was plausible and what situation activates it. |
| `core_equations` / `misused_equations` | The small set needed to verify the error; list a misused equation only if the response actually used it. |
| `minimal_trigger_conditions` | Conditions that must remain for a future probe to test the same mechanism. |
| `leakage_risks` | Hints or added givens that would make the critical choice for the solver. |
| `reference_audit`, `semantic_status` | The independent check and the status of the source interpretation. |
| `difficulty_signature` | The source task/answer form, required operations, hidden choices, supplied scaffolding, and cues to avoid. |
| `supporting_run_ids`, `evidence_strength` | The actual responses supporting the Card; one visible run is `single_observed`, at least two matching runs are `recurrent`. |

Keep the Card case-specific. Do not repair the source by silently changing its physics, conditions, equation, or expected answer. If a source correction is needed, record that separately and reassess the Card from the corrected evidence.

### Specific versus vague

- **Vague:** “The model has a formula error.”
- **Specific:** “It multiplies `N'` by the beta-decay branching ratio even though the problem already defines `N'` as the excited-state transition rate. Use `N'/(1+α)` directly.” (BIA76-057.)

The specific version names the wrong action, the required action, and the consequence. It also makes clear what a probe must preserve.

## Do not mix two recurrence labels

The source analyzer's `failure_consistency.mechanism_consistency` groups errors across source runs (`same`, `heterogeneous`, `insufficient`). It is not the later probe-level `Same`, `Partial`, `Different`, or `Unclear` relation. Keep source supporting run IDs and target failed run IDs in their own records.

The full schema is in the optional repository prompt `PACE_release/prompts/source_analyzer.md`. When using the original PACE implementation, preserve its exact JSON fields and allowed values.
