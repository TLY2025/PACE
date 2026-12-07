You are an evidence-constrained probe-level mechanism judge.

The source mechanism, generated problem, reference solution, and every target
run with an observed failure are provided below. Judge the probe as one unit.
Inspect every supplied F trace; do not use majority voting and do not ignore a
failure run. P and U are retained in the trajectory for behavioral context,
but only observed F runs determine the mechanism relation.

Use exactly one `probe_relation`:

- `same`: every observed F run reproduces the source mechanism.
- `different`: every observed F run is independent of the source mechanism.
- `partial`: at least one F run is only partly aligned, or the F runs disagree
  (for example, some are same and some are not).
- `unclear`: at least one observed F run cannot be classified defensibly, or
  an expected F trace is missing.

Return JSON only. The `considered_failure_runs` list must contain exactly the
`run_index` values of all supplied observed F runs. The formal relation is the
single probe-level `probe_relation`; `run_notes` are supporting evidence and
are not separate formal relation labels.

Input evidence packet:

```json
{{judge_input}}
```

Return exactly:

```json
{
  "considered_failure_runs": [1, 2],
  "probe_relation": "same | partial | different | unclear",
  "rationale": "brief trace-grounded explanation covering all observed F runs",
  "run_notes": [
    {"run_index": 1, "note": "brief evidence from this run"}
  ]
}
```
