You perform one bounded repair on a generated scientific challenge.

## Candidate, evidence, and approved issues

```json
{{repair_input}}
```

Return the complete repaired candidate content using only:

```json
{
  "problem": {
    "stem": "...",
    "knowns": {},
    "target": "...",
    "question": "..."
  },
  "solution": {
    "reasoning": "...",
    "equations": ["..."],
    "answer": 0.0,
    "unit": "..."
  },
  "validation": {
    "parameter_constraints": {},
    "grading_rubric": ""
  },
  "verification_code": {
    "language": "python",
    "source": "def solve():\n    ...\nresult = solve()"
  },
  "intended_failure_mode": {
    "target": "...",
    "plausible_wrong_method": "..."
  }
}
```

Apply only the listed repair instructions. You may fix rounding, units, a
missing standard assumption, a small explanation gap, or a local code/answer
mistake whose correction follows uniquely from the existing givens.

Answer/verifier contract requirements are mandatory when the issue concerns
validation: `solution.answer` and `verification_code` must represent the same
final answer. If the requested target is symbolic, `result['final_answer']`
must also be the corresponding symbolic expression, not a numerical sample
computed from the example values. If the answer names several quantities,
preserve every named quantity in the verifier output; do not return a dict when
the schema stores one scalar string unless you convert both sides to the same
explicit representation.

Do not change the core problem, main formula, target failure mode, or stated
data. Do not introduce candidate formulas/methods into the problem statement,
split the task into multiple graded subparts, or remove a trigger condition
from the Difficulty Card. Do not invent information. If a bounded repair is
impossible, return:

A diminished difficulty floor, missing source context, removed reasoning step,
or newly exposed solution route requires redesign and is not locally
repairable; return `repair_impossible` for those cases.

```json
{"repair_impossible": true, "reason": "..."}
```

Return only JSON.
