# PACE-Bench — Supplementary Data

This package accompanies the paper *Do LLMs Fail for the Same Reason? Diagnosing Reasoning Weaknesses Through Physics*.

PACE-Bench contains 545 scientifically validated probes generated through the PACE framework.

## Dataset Contents

| Collection                     | Records |
| ------------------------------ | ------- |
| Gemini — Atomic Physics        | 128     |
| Gemini — Electromagnetism      | 35      |
| Gemini — Statistical Mechanics | 73      |
| GPT — Atomic Physics           | 122     |
| Kimi — Atomic Physics          | 122     |
| Gemini — External PHYSICS      | 65      |
| **Total**                      | **545** |

## Data Format

Each collection contains a `benchmark.jsonl` file with four fields:

- `id`: Record identifier.
- `question`: Generated probe statement, containing `stem`, `knowns`, `target`, and `question`.
- `answer`: Reference answer, containing `value` and `unit`. The value may be numerical, symbolic, or structured (e.g., a list or dictionary). The unit may be empty where applicable.
- `process`: Reference solution process, containing reasoning and equations.

IDs may repeat across collections. Use the collection name and record ID together when locating a record.

During evaluation, the model receives `question.stem` and `question.question`, followed by a fixed answer-format instruction. The `knowns` and `target` fields are not separately appended to the model input. The reference answer and solution process are not provided to the evaluated model. The reference reasoning serves as evidence for LLM-based answer adjudication and reasoning diagnosis.

## Answer Evaluation

Answer evaluation combines deterministic checks with LLM-based adjudication. Deterministically comparable scalar numerical answers are evaluated using a relative tolerance of 2%, with unit conversion applied where supported. Symbolic answers are assessed through normalization and mathematical equivalence checks. Cases that cannot be reliably resolved through deterministic checks are referred to an LLM judge for further assessment of answer equivalence.

## Data Provenance

PACE-Bench consists of generated and validated probes derived from diagnostic seeds constructed using UGPhysics and the text-only subset of PHYSICS. The generation and validation procedures are described in the accompanying paper.

## Companion Software

The separately provided supplementary software package contains canonical prompt templates, the PACE diagnostic SKILL, representative diagnostic records, expert judgments, and offline replay scripts.
