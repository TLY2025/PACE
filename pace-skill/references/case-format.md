# Case record format

Each `examples/case_*.json` is a frozen display packet. It stores evidence rather than asking replay to recreate the research decisions.

| Key | Contents |
|---|---|
| `provenance` | Audit sample ID, project case ID, route/model names, source error ID, Probe ID, and historical project-relative source pointers. |
| `source` | Source question, reference and expected answer, the original model response, and the supporting run ID. |
| `difficulty_card` | The saved formal Card for the linked source error. |
| `probe` | Probe question, structured problem record, reference solution, and saved validation object. |
| `target_runs` | Ordered run index, P/F/U outcome, and complete saved response for every target run. New runs in one trajectory must use the same recorded target setup and grading contract. Historical case packets retain the setup metadata available in their source records. |
| `saved_attribution` | Saved relation, status, considered F run indices, rationale, and source pointer. |
| `reviewer_judgments` | One anonymous row per reviewer with separate scores, flag, and returned comment. |
| `teaching_note` | A short explanation of what the case helps a new user notice. |
| `editorial_note` (optional) | A package-level correction or context note, kept separate from the saved source, Card, Probe, Target, and attribution records. |

The replay script checks structural links and consistency among these fields.
