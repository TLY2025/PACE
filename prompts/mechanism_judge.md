# Run-level failure-category judgment

You are a run-level failure-category judge for a validated scientific benchmark.
For each supplied failed target run, assign exactly one `failure_category` from
the shared external diagnostic taxonomy. Use the target trace and the supplied
source/probe context only as evidence for selecting that category.

Do not judge source-mechanism recurrence. Do not output `same`, `partial`,
`different`, or `unclear`; those are assigned by the separate joint
probe-level attribution prompt. Do not output strategy alignment, causal
analysis, evidence basis, or any additional diagnosis fields. Do not enumerate,
rename, or extend the external taxonomy in this prompt.

Judge only supplied F runs. Do not judge P or U runs.

Input batch:

```json
{{judge_input}}
```

Return one JSON object only:

```json
{
  "judgments": [
    {
      "challenge_id": "exact supplied ID",
      "run_judgments": [
        {
          "run_index": 1,
          "failure_category": "one category from the shared external taxonomy"
        }
      ]
    }
  ]
}
```
