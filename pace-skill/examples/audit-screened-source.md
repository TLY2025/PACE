# Decision trace: source audit stops before a Card

## The candidate

The source asked for the “average random velocity” of electrons in a conductor and offered values from `10^2` to `10^8 cm/s`. The reference selected `10^6 cm/s`. The saved source trajectory was `FFF`; the model's answer used a Fermi-velocity estimate near `10^8 cm/s`.

## The audit decision

The saved audit record identifies two plausible readings: a classical thermal speed and a quantum Fermi speed. The problem does not name the physical model or give the electron density needed for a Fermi-speed calculation. The audit also notes that the reference's `10^6 cm/s` is not the usual direct result of either calculation.

The record therefore says:

- `raw_decision`: `ambiguous_problem`
- `source_eligibility`: `quarantined`
- `source_eligibility_reason_codes`: `analyzer_hard_ambiguity`
- `detailed_category`: `reference_depends_on_unstated_context`

**Stop here.** `FFF` records repeated answer failure under the original grading, but the audit does not accept that as evidence of a reusable model failure. No Difficulty Card, Probe, or Target attribution follows from this record.

This is the saved source-audit outcome, not an independent expert conclusion.

## Provenance

- Audit row: `record_key=1:1`, line 2 in `reports/paper_summary/main_experiment_probe_level_v3_20260914/article_analysis_clean_rejudge_20260921/source_audit_detail_20260922/source_audit_detailed.csv`.
- The row preserves the exact question, reference answer, original response, repeated trajectory, competing interpretations, and screening decision.
