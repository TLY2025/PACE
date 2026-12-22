# Worked examples

These examples show two different outcomes in the PACE workflow:

- **Six complete chains** go from Source problem and response through Card, validated Probe, repeated Target responses, and one saved probe-level relation.
- **Two decision traces** stop early. One source is quarantined during audit; one generated Probe is rejected during scientific validation. Neither has a Target attribution.

The six chains are selected for teaching clarity and contrast from the frozen 76-case review sample. Each has a saved automated relation and three reviewer rows; case files list individual scores and flags, with comments included when supplied.

| File | Audit ID / Probe ID | Saved relation | Trajectory | What it teaches |
|---|---|---:|---|---|
| [Case 1](case_01.md) · [JSON](case_01.json) | BIA76-057 / `gen_003_021_01` | Same | PPF | One failed run repeats the source's branch-ratio error; the two passing runs remain behavior context. |
| [Case 2](case_02.md) · [JSON](case_02.json) | BIA76-058 / `gen_003_020_01` | Same | PFF | Two failed runs report the Zeeman splitting factor as the total state moment; the passing run applies the angular-momentum magnitude factor. |
| [Case 3](case_03.md) · [JSON](case_03.json) | BIA76-035 / `gen_003_031_01` | Same | PFP | One failed run finds the right relativistic threshold, then reverses the inequality. |
| [Case 4](case_04.md) · [JSON](case_04.json) | BIA76-001 / `gen_004_006_01` | Partial | FFP | One failed run uses a lab-frame oscillation phase; another uses a different incorrect scaling, while the third passes. |
| [Case 5](case_05.md) · [JSON](case_05.json) | BIA76-065 / `gen_002_005_01` | Different | PFP | The failed run makes a numerical root error rather than repeating the source's invalid substitution. |
| [Case 6](case_06.md) · [JSON](case_06.json) | BIA76-027 / `gen_002_031_03` | Different | PFF | Failed runs use the right quantum angular momentum but miss the lab-to-center-of-mass energy conversion. The saved Probe validator carries a `source_convention_dependency` flag; keep that qualification visible. |

## Early-stop decision traces

- [Source audit: quarantine before Card construction](audit-screened-source.md). A repeated wrong answer does not justify a Card when the problem allows competing physical interpretations.
- [Probe generation: rejection before Target evaluation](generation-rejected-probe.md). A generated candidate can pass one review and still be excluded after the gate and strict physics review identify unresolved assumptions.

The UTF-8 audit sheet supplies the six complete chains' source/probe text, references, and responses. Matching original benchmark-export records supply their formal Cards and saved validation fields; direct-diagnosis rows supply the saved automated relations. Historical project-relative pointers are stored in each JSON record. See [`reviewer evidence`](../references/expert-review-protocol.md) for rating fields and [`provenance`](../references/release-evidence.md) for source records.
