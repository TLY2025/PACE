# Canonical PACE prompts

This directory contains the canonical PACE prompt templates for both
run-level and probe-level diagnosis.
Scientific Validation is one stage implemented by two complementary
passes: `scientific_validator.md` performs the ordinary scientific
review, while `physics_consistency_auditor.md` independently checks
high-risk physical consistency issues.

`target_evaluation.md` records the code-embedded target solver system
prompt and user suffix. `direct_probe_judge.md` is the current
probe-level mechanism attribution prompt.

`mechanism_judge.md` is the run-level failure-category prompt. It assigns only
one externally defined `failure_category` to each observed F run. It does not
judge mechanism recurrence or emit additional diagnosis fields; that is a
separate layer handled by the joint probe-level relation prompt. Supply the failure taxonomy described in the paper’s Failure Taxonomy appendix section as part of the judge input.

The templates preserve the original experimental instructions; the SKILL references provide operational guidance for method reuse.

The evolution-only `reflector` and `strategy_editor` prompts are not
included in this release. API wrappers,
retry logic, provider configuration, and secrets are not included.
