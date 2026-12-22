# Probe-level attribution

Judge a fixed Probe under one fixed target setup as one unit. Keep the target model/version, prompt, generation settings, and grading contract constant across runs; if any changes, analyze a separate trajectory. Read every observed failed response in that trajectory and return one relation.

## Separate four observations

| Question | Evidence |
|---|---|
| Did a response fail? | Its `F` grade under the saved answer contract. |
| Did failure recur? | More than one `F` for the same fixed Probe and target setup. |
| Was the Probe scientifically admitted? | The saved Probe-validation checks and decision. |
| Did the source mechanism recur? | The evidence in every observed `F` and one joint relation. |

These statements are not interchangeable. `FFF` shows repeated failure behavior; it does not establish a repeated mechanism. `PPF` still permits a relation based on its one failed response. `U` is unresolved behavior, not a failure.

## Outcomes and relation

Mechanism attribution is based on observable reasoning evidence in the source and target responses.

`P` is a response that passes the stated grading contract. `F` is an observed incorrect answer. `U` is an unresolved, unscored, missing, or unusable run. Keep run order and preserve the raw answer and grading evidence.

| Relation | Rule for all observed `F` runs |
|---|---|
| `Same` | Every observed `F` reproduces the source mechanism. |
| `Partial` | At least one observed `F` is only partly aligned with the source mechanism, or the failed runs disagree on its recurrence. |
| `Different` | Every `F` is independent of the source mechanism. |
| `Unclear` | An `F` cannot be classified defensibly or an expected `F` trace is missing. |
| `not_applicable` | There is no observed `F`; report behavior without an attribution relation. |

For a judgment, `considered_failure_runs` must list exactly the run indices whose saved outcome is `F`. Check that list against the full trajectory before interpreting the rationale. `P` and `U` remain context only; do not turn them into run-level mechanism votes.

If a response is wrong only because of an unexplained numerical slip, that is not enough to say `Same`. If there is not enough evidence to prove independence either, use `Unclear` rather than forcing `Different`.
