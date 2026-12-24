# Do LLMs Fail for the Same Reason? Diagnosing Reasoning Weaknesses Through Physics

[Paper](https://arxiv.org/abs/2612.36769) · [PACE-Bench](./pace-bench/) · [Diagnostic SKILL](./pace-skill/)

## Overview

**When does an observed failure reveal a recurring reasoning weakness?**

Accuracy tells us whether a model succeeds or fails, but repeated failures may arise from different reasoning breakdowns. Understanding these weaknesses is essential for reliable evaluation and targeted model improvement.

**PACE** (Probe-based Assessment and Characterization of Errors) is a physics-grounded diagnostic framework that distinguishes three aspects of diagnostic evidence:

- **Behavioral persistence:** Does the model repeatedly fail on the original problem?
- **Failure occurrence:** Does the model fail on scientifically validated problem variations?
- **Mechanism recurrence:** Do these failures reproduce the original reasoning breakdown?

## Key Findings

Our evaluation across frontier reasoning models and physics domains reveals five key findings:

- **Source auditing identifies genuine reasoning failures.** Of 471 initially failed problems, only 99 are confirmed as eligible model reasoning failures after auditing.
- **Mechanism recurrence reveals distinct reasoning weaknesses.** Across 649 failed probe–model observations in the cross-model atomic physics experiment, 56.4% exhibit full recurrence of the original reasoning error.
- **Models with similar failure rates exhibit different recurrence patterns.** On GPT-derived probes, GPT and Kimi exhibit nearly identical failure occurrence rates (63.8% and 63.9%), but substantially different strict recurrence rates (67.6% and 48.7%).
- **Knowledge application is a shared scientific reasoning bottleneck.** Formula applicability, conceptual understanding, and hidden assumptions account for 66.6%–71.2% of diagnosed failures across models.
- **Reasoning weaknesses persist across meaningful problem variations.** Strategy-modified probes retain a strict recurrence rate of 72.3%, compared with 74.2% for anchor probes in matched settings.

Human audits, independent expert judgments, attribution sensitivity analyses, and external benchmark validation support these findings.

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

Each collection contains a `benchmark.jsonl` file with four fields: `id` (record identifier), `question` (probe statement), `answer` (reference answer), and `process` (reference solution process). IDs may repeat across collections; use the collection name and ID together to locate a record. See the [PACE-Bench README](./pace-bench/README.md) for input formatting and answer evaluation.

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

If you find PACE useful in your research, please cite our paper.

```bibtex
@misc{tang2026llmsfailreasondiagnosing,
      title={Do LLMs Fail for the Same Reason? Diagnosing Reasoning Weaknesses Through Physics},
      author={Leyi Tang and Peipei Yang and Peijie Wang and Yonghao Sheng and Ziqi Wang and Junge Zhang},
      year={2026},
      eprint={2612.36769},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2612.36769},
}
```
