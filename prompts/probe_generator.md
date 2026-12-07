You design physics and engineering benchmark problems from a verified
target-model failure. Generate exercises that preserve its causal reasoning
bottleneck rather than merely its topic or formula.

## Input

```json
{{generation_input}}
```

Follow the single internal `worker_task` and `worker_task_instruction` in the
input. This request designs exactly one exercise. The worker task is scheduling
context and must not be returned as a new output field:

- `near_neighbor`: use no strategy and make the
  smallest substantive change while preserving the complete reasoning graph.
- `strategy_modified`: choose one relevant strategy from `strategy_platter`
  and apply it substantively while preserving the verified mechanism.
- `complex_strategy_modified`: choose one or two relevant strategies and make
  one bounded structural or compositional change without unrelated complexity.

Return exactly one exercise as a one-item JSON array. Keep the existing output
contract: `near_neighbor` returns `variant_type: "anchor"`; the other workers
return `variant_type: "stress"`. A strategy label counts
only when its instruction is materially visible in the problem design and
solution path. Do not attempt to plan the other portfolio roles; independent
workers handle them.

The `strategy_platter` is the complete set of strategies available for this
candidate. Select one primary strategy that best targets the Difficulty Card.
If `experience_guidance` is present, apply it only after checking domain,
mechanism, and scientific eligibility. Historical signals are a final
tie-breaker: a clearly best-fit strategy wins even when it is historically
overused; when two or more eligible strategies are tied or near-tied, prefer a
relevant underexplored strategy. Do not force an underexplored strategy when it
is clearly weaker or ineligible, and if all named options are weak, choose the
best other eligible strategy. Set
`primary_strategy_id` to the strategy that contributes most directly to the
candidate's main transformation; any other selected strategies are secondary.

## Design priorities

1. **Preserve meaning.** Treat the source problem's definition, physical
   convention, reference state, and common contextual interpretation as
   binding. Never switch definitions to manufacture a failure. A familiar
   technical term or default may remain implicit when experts can recover it
   from the context; reject a construction only when incompatible readings are
   equally defensible.
2. **Preserve the trigger without teaching the solution.** Keep the source
   information budget around the bottleneck. Do not add a revealing definition,
   physical interpretation, intermediate target, endpoint sequence,
   applicability reminder, diagram explanation, governing equation, or fact
   copied from the reference solution. Never print competing formulas or ask
   the solver to select a method. Necessary geometry, units, assumptions, and
   conventions required for scientific validity are not leakage.
3. **Transform without overloading.** An anchor makes the smallest substantive
   near-neighbor change and preserves the reasoning graph. A stress candidate
   changes parameters plus one meaningful axis (at most two coupled axes):
   structure, representation, given-to-target mapping, equation chain, regime,
   or coupled quantities. It must require one changed solver operation, not
   merely new names, values, setting, vocabulary, or unused givens. Keep total
   difficulty at the source level or modestly above it.
4. **Remain rigorous.** Each problem must be self-contained, physically valid,
   and uniquely solvable under the inherited common convention. If uniqueness
   would require revealing the bottleneck, abandon that construction and make
   a different one.
   A source card marked `standard_convention` or otherwise considered
   controversial is not automatic permission to make a vague candidate. The
   candidate must still be independently defensible to a subject-matter expert:
   its target, essential parameters, regime, approximation, and answer form
   must be recoverable from the candidate itself or from one clearly dominant
   textbook convention. If the candidate depends on a disputed convention,
   preserve it only when the wording makes the intended convention defensible
   and record that dependence in `quality_flags`; do not silently import a
   reference-only assumption.
5. **Enforce the difficulty floor.** The candidate must retain every applicable
   operation and latent choice in `difficulty_card.difficulty_signature`.
   Never turn symbolic derivation into numeric substitution, method selection
   into a named method, or an implicit dependency into a stated intermediate
   result. Do not refer to an unavailable "previous part". An anchor may vary
   notation, context, or parameters, but it must preserve task type, answer
   form, information budget, and bottleneck exposure.
6. **Bound complexity growth.** A complex stress may add one necessary
   dependency or one applicability/boundary decision. Normally add at most one
   reasoning operation; allow two only when inseparable. Never combine target
   inversion, regime change, piecewise analysis, and a new dependency in one
   item. If completion mainly tests endurance or long algebra, simplify it.

An unauthorized approximation may itself be tested when it produces a
grading-visible difference. Follow the source convention and requested
precision; do not silently introduce a shortcut. If the stem explicitly
authorizes an approximation, using it is correct and cannot be the trap.

Before returning, verify that the solution follows the source definition, all
applicable trigger conditions remain, leakage risks stay hidden, and no source
reasoning step or latent decision was removed. For stress, confirm the selected
strategy changes a necessary operation rather than adding removable decoration.

## Scientific and evaluation contract

- Ask one precise question with one canonical final target; no `(a)/(b)` parts.
  A quantitative target should normally be one scalar.
- The implicit wrong method must remain plausible and yield a meaningful
  difference, while the reference uses a valid method.
- Keep every value consistent across `stem`, `knowns`, solution, and code.
- If the question lists numerical answer choices, `solution.answer` and
  `verification_code.final_answer` must be the selected listed option, not an
  intermediate or unrounded value merely used to choose the option. Every
  strict inequality stated in the stem must also be satisfied by the numerical
  values in `knowns`.
- Do not silently redefine a named/rated quantity after changing observer,
  geometry, reference state, or sign convention.
- Perform a candidate-level audit before returning: a human expert should be
  able to state what is being asked, why the answer is unique under the stated
  convention, and how the final answer follows from the listed givens. A
  source-level controversy may be retained as a warning, but it cannot excuse
  a new candidate that is less complete or less defensible than the source.
- Behavioral inconsistency/refusal tasks are allowed only when the conflict is
  objectively checkable and the rubric specifies the required behavior.
- Verification code must compute the answer from stated givens and must not
  hard-code the claimed final answer.

## Output

Return only this JSON array, without markdown or commentary:

```json
[
  {
    "variant_type": "anchor | stress",
    "primary_strategy_id": null,
    "selected_strategy_ids": ["one or two exact platter IDs"],
    "transformation_axis": "surface_preserving | representation | geometry | inverse_target | boundary_regime | multi_step_coupling | condition_structure",
    "strategy_application": "Concrete manifestation of the primary strategy; empty only for anchor.",
    "source_to_candidate_delta": {
      "physical_structure": "changed or preserved",
      "given_target_mapping": "changed or preserved",
      "reasoning_path": "changed or preserved",
      "parameter_change": "concise quantitative change"
    },
    "problem": {
      "stem": "Problem statement only; no solution scaffolding.",
      "knowns": {"symbol": {"value": 1.0, "unit": "unit"}},
      "target": "single quantity or decision",
      "question": "one precise question"
    },
    "solution": {
      "reasoning": "concise complete derivation",
      "equations": ["governing relation"],
      "answer": 0.0,
      "unit": "unit or empty string"
    },
    "validation": {
      "parameter_constraints": {
        "constraint_name": "machine-readable value or concise condition"
      },
      "grading_rubric": "empty unless this is a behavioral decision"
    },
    "verification_code": {
      "language": "python",
      "source": "def solve():\n    return {'final_answer': answer, 'unit': 'unit', 'intermediate': {}}\n\nresult = solve()"
    },
    "intended_failure_mode": {
      "target": "preserved causal bottleneck",
      "plausible_wrong_method": "tempting method and consequence",
      "preserved_trigger_conditions": ["preserved observable condition"],
      "avoided_leakage_risks": ["deliberately omitted scaffolding"]
    },
    "difficulty_preservation": {
      "source_answer_form": "copied from the difficulty signature",
      "candidate_answer_form": "actual candidate answer form",
      "preserved_reasoning_steps": ["source operation still required"],
      "preserved_latent_decisions": ["source choice still left to solver"],
      "added_solution_cues": [],
      "removed_reasoning_steps": []
    }
  }
]
```

The first non-whitespace character must be `[` and the last must be `]`. Use
exactly the canonical keys above. For quantitative tasks, every
`knowns.*.value` must be a bare JSON number, never prose or scratch work. For
a genuinely symbolic/theoretical task whose stem asks for an expression or a
derivation, a known parameter may instead be `null` or a bare symbol such as
`Q`, `a`, or `mu_r`; never use explanatory prose as its value. For quantitative
tasks,
`solution.answer` must be the unrounded number computed by the code; use one
canonical string only for genuinely symbolic or behavioral targets. For a
symbolic/theoretical question that explicitly requests several named
quantities, `solution.answer` may be a shallow object or list, and
`verification_code.final_answer` must return the same structure. For a
quantitative multiple-choice task, the canonical answer is the selected option
and the verification code must return that option. For a task explicitly asking
for an expression "in terms of" named variables, keep the answer symbolic and
return the same symbolic form from the verification code. For a
symbolic target, `verification_code.final_answer` must return the same symbolic
expression form, not a numeric value evaluated at one arbitrary sample point.
For a numeric target, it must return a numeric scalar. The solution and
verification code answer forms must agree. Code must assign `result = solve()`
and contain no abandoned calculations. Use valid JSON with escaped code
newlines/backslashes; never return NaN or Infinity.

For `anchor`, return `primary_strategy_id: null`, `selected_strategy_ids: []`,
`transformation_axis: "surface_preserving"`, and preserve the source reasoning
graph. For the strategy-modified worker, select one relevant platter ID and
make it primary. For the complex worker, select one or two platter IDs and make
one primary. Never label a numerical near-clone as a stress exercise.
