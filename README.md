# Beyond Accuracy: Re-evaluating Failures in LLM Physics Reasoning

Paper (forthcoming) · [PACE-Bench](./pace-bench/) · [Diagnostic SKILL](./pace-skill/)

## Overview

**When does an observed failure reveal a recurring reasoning weakness?**

Accuracy tells us whether a model succeeds or fails, but repeated failures may arise from different reasoning breakdowns. Understanding these weaknesses is essential for reliable evaluation and targeted model improvement.

**PACE** (Probe-based Assessment and Characterization of Errors) is a physics-grounded diagnostic framework that distinguishes three aspects of diagnostic evidence:

- **Behavioral persistence:** Does the model repeatedly fail on the original problem?
- **Failure occurrence:** Does the model fail on scientifically validated problem variations?
- **Mechanism recurrence:** Do these failures reproduce the original reasoning breakdown?

## Key Findings

Our evaluation across frontier reasoning models and physics domains reveals several insights beyond aggregate accuracy:

- **Benchmark-scored failures are not always genuine reasoning failures.** Source auditing reveals reference, scoring, and problem-specification issues.
- **Repeated failure does not necessarily reveal a recurring reasoning weakness.** Similar behavioral outcomes can arise from different reasoning breakdowns.
- **Error category agreement does not guarantee mechanism recurrence.** Mechanism-level diagnosis provides a more fine-grained understanding of reasoning weaknesses.
- **Scientific reasoning bottlenecks extend well beyond calculation.** Models exhibit shared difficulties in formula applicability, conceptual understanding, and hidden assumptions, alongside model-specific failure patterns.
- **Problem variation matters.** Different probe constructions exhibit different degrees of preservation of the original reasoning mechanism.

Independent expert assessments, attribution sensitivity analyses, and external validation support these findings.

## Framework

![PACE diagnostic framework](./assets/framework.png)

1. **Source Diagnosis:** Audit observed failures and summarize their underlying reasoning mechanisms in reviewed Difficulty Cards.
2. **Probe Construction:** Generate scientifically validated problem variations targeting the identified mechanisms.
3. **Evaluation and Attribution:** Evaluate target models repeatedly and determine whether their failures reproduce the source mechanism.

## Released Resources

| Resource                       | Description                                                  |
| ------------------------------ | ------------------------------------------------------------ |
| [PACE-Bench](./pace-bench/)    | 545 scientifically validated physics reasoning probes across six collections |
| [PACE-SKILL](./pace-skill/)    | Reusable diagnostic workflow, representative cases, expert judgments, and offline replay |
| [Prompt Templates](./prompts/) | Nine canonical prompts for the core diagnostic components    |

## PACE-Bench

PACE-Bench contains generated and scientifically validated probes derived from diagnostic seeds constructed using UGPhysics and the text-only subset of PHYSICS.

| Collection                     | Records |
| ------------------------------ | ------: |
| Gemini — Atomic Physics        |     128 |
| Gemini — Electromagnetism      |      35 |
| Gemini — Statistical Mechanics |      73 |
| GPT — Atomic Physics           |     122 |
| Kimi — Atomic Physics          |     122 |
| Gemini — External PHYSICS      |      65 |
| **Total**                      | **545** |

Each collection contains a `benchmark.jsonl` file with four fields: `id` (record identifier), `question` (probe statement), `answer` (reference answer), and `process` (reference solution process). IDs may repeat across collections; use the collection name and ID together to locate a record.

## PACE Diagnostic SKILL

The SKILL provides an example-led workflow for diagnosing scientific reasoning failures, constructing and validating probes, and examining mechanism-level attribution. It includes six complete diagnostic cases and two early-stop examples, with saved validation evidence, repeated model responses, and representative expert judgments.

Read [`pace-skill/SKILL.md`](./pace-skill/SKILL.md) to get started. For project-level installation, copy the entire `pace-skill/` folder to:

- Codex: `.agents/skills/pace-skill/`
- Claude Code: `.claude/skills/pace-skill/`

To inspect the saved cases without model API access:

```bash
cd pace-skill
python scripts/replay.py --all --report all_cases_report.md
```

See [`pace-skill/README.md`](./pace-skill/README.md) for further details. Offline replay checks saved records and evidence links; it does not rerun model inference.

## Prompt Templates

The [`prompts/`](./prompts/) directory provides nine canonical prompt templates covering source-failure analysis, Difficulty Card review, probe generation and repair, scientific validation, strict physics review, target evaluation, run-level failure categorization, and probe-level attribution. These resources support method reuse and diagnostic inspection.

## License

Original PACE materials are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

PACE draws on [UGPhysics](https://huggingface.co/datasets/UGPhysics/ugphysics) (CC BY-NC-SA 4.0) and [PHYSICS](https://github.com/yale-nlp/Physics) (MIT License). Third-party materials remain subject to their respective original licenses. PACE constructs and validates new diagnostic probes from source problems rather than distributing the source benchmarks as a whole.

## Citation

If you find PACE useful in your research, please cite our paper. BibTeX will be available upon release of the arXiv preprint.
