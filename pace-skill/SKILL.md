---
name: pace-skill
description: Diagnose scientific reasoning failures from source answers, write Difficulty Cards, validate diagnostic probes, and make traceable probe-level attributions from repeated target responses.
---

# PACE diagnostic workflow

Use this skill when someone has a scientific problem and model answer and wants to understand whether the answer shows a reusable reasoning failure, turn that failure into a Difficulty Card, test it with a probe, or compare a target model's failed responses with the source mechanism.

Use this guide to diagnose supplied scientific problems and model responses. Report a model, validator, target, or reviewer run only when it is supported by a saved record or was performed for the current task.

Reasoning mechanisms are characterized through observable reasoning steps, assumptions, and errors in model responses.

## What to collect

For the source, collect the exact problem statement, reference solution or grading rule, model response, run ID, and any assumptions or conventions needed to solve it. For a probe, also collect the exact probe statement, its independently checked reference, saved validation record, and every target run with its P/F/U outcome and response. Across repeated runs, keep the target model/version, prompt, generation settings, and grading contract fixed; record the setup with the runs. If the setup changes, treat it as a separate trajectory. Keep IDs and relative source paths with the evidence.

If the question, reference, relevant condition, or a failed response is missing, write down the gap. Do not fill it from a Card summary or an earlier Judge label. Use `Unclear` where the missing evidence prevents a defensible probe-level relation.

## Procedure

### 1. Audit the source problem and answer

Read the problem before reading the model's answer. Write down what quantity or decision it asks for, the physical system, units, coordinate/sign conventions, and conditions that determine the answer. Identify ordinary professional assumptions that are recoverable from context, and distinguish them from information that is truly missing.

Check the reference with the shortest independent derivation that settles the answer. Then compare the model's actual steps with that path. Look for the first step that changes the result. Accept algebraically equivalent answers and valid alternative methods. Separate a reasoning error from a bad reference, ambiguous wording, an isolated arithmetic slip, or an answer that is wrong but gives no traceable reason.

If the source does not support an attributable, transferable error, do not make a failure Card. Record the appropriate source decision and why; see [source audit and Cards](references/difficulty-card.md).

### 2. Construct a mechanism-specific Difficulty Card

Describe the error at the first outcome-changing step. State what the model did, what the checked solution requires, and what observable error and conditions characterize the wrong move. Record the exact trigger conditions, applicability limits, governing equations, and source run IDs. Include only equations needed to identify or verify the mechanism.

Avoid labels such as “calculation error” or “weak reasoning.” For example:

- **Too vague:** “The model misuses a formula.”
- **Traceable:** “It multiplies the already-given gamma-transition count by the beta-branching ratio. Here the count is de-excitations, so the ratio is not applied again; the model likely treats the count as parent decays.” (Case BIA76-057.)

Use `single_observed` when one source response visibly supports the mechanism; use `recurrent` only when at least two cited source runs show that same mechanism. Repeated wrong answers alone do not establish recurrence. Preserve the source's equations, assumptions, conventions, and answer form. See [source audit and Cards](references/difficulty-card.md).

### 3. Design a probe that tests the Card

Keep the mechanism-specific trigger and every condition needed to interpret it. Use anchor, strategy-modified, or composite transformations as appropriate, changing the setting, values, representation, or reasoning structure needed to test transfer. Preserve the source task and answer form unless that change is itself the diagnostic target. Do not put the method, a key intermediate result, or a missing condition into the question as a hint.

Write a standalone question with one grading target, a complete reference solution, units and tolerances, and an answer contract that can be applied consistently. More steps or harder arithmetic do not make a probe more diagnostic. A probe is useful only if it preserves the target mechanism and remains scientifically solvable. See [probe construction and validation](references/probe-validation.md).

### 4. Solve and validate the probe independently

Start from the probe statement, not from the proposed answer. Check the physical model, assumptions, dimensions, signs, equations, numerical values, and requested answer form. Independently derive the target and compare it with the supplied reference. If executable verification is available, run it to check that the code and declared answer agree; see [how to design a deterministic checker](references/probe-validation.md#write-deterministic-checks).

Record the validation evidence by layer: format, deterministic consistency, scientific review, strict physical review, warnings, repairs, and final admission status. Keep `pending`, `flagged`, `accepted`, and `rejected` distinct. “Target failed” is not probe validation. The PACE-specific saved workflow is summarized in [probe construction and validation](references/probe-validation.md).

### 5. Record target behavior, then judge the mechanism

For one fixed probe and target setup, retain every run in order:

- `P`: the answer passes the stated grading contract;
- `F`: the answer is observably incorrect under that contract;
- `U`: the run is unresolved, unscored, missing, or unusable.

The trajectory describes behavior. It does not identify a mechanism. A repeated `F` is repeated failure behavior, not proof that the same reasoning error recurred. A `P` or `U` gives context but is not evidence of a failed mechanism.

Inspect **all** observed `F` responses together and assign one relation to the probe:

- **Same:** every observed `F` reproduces the source mechanism.
- **Partial:** at least one observed `F` is only partly aligned with the source mechanism, or the failed runs disagree on its recurrence.
- **Different:** every observed `F` is independent of the source mechanism.
- **Unclear:** at least one `F` cannot be classified from the supplied evidence, or an expected failed response is missing.
- **Not applicable:** there is no observed `F`; report behavior only.

List exactly the run indices (`run_index`) of all observed `F` responses in `considered_failure_runs`. Do not vote across runs or convert `P`/`U` to mechanism labels. See [probe-level attribution](references/attribution-contract.md).

### 6. Write a short diagnostic report

Report the source decision; Card and supporting source runs; probe statement, reference, and saved validation status; ordered target trajectory; one probe-level relation; evidence for every `F`; and provenance for automated and human judgments. Close with what the evidence supports and the next useful action, such as clarifying a convention, repairing an answer contract, or collecting a missing trace.

When reviewers supplied judgments, present individual reviewer judgments separately and identify any majority or unanimous summary. Keep automated attribution, review of whether an automated output is evidence-supported, and independent relation judgments distinct; see [review evidence](references/expert-review-protocol.md).

## References and examples

- Use [source audit and Cards](references/difficulty-card.md) when deciding whether a Card is justified or how to make it specific.
- Use [probe construction and validation](references/probe-validation.md) when designing or checking a candidate.
- Use [probe-level attribution](references/attribution-contract.md) when reading P/F/U trajectories or assigning Same/Partial/Different/Unclear.
- Use [review evidence](references/expert-review-protocol.md) when presenting reviewer scores, flags, or comments.
- Read the six complete chains and two early-stop decision examples in [`examples/`](examples/README.md). The decision examples show when to stop before making a Card or attributing a Target.
- Use the replay commands in [README.md](README.md) to display one or all saved cases.
