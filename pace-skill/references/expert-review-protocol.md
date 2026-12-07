# Reviewer evidence

Use this reference to present saved reviewer judgments alongside automated attribution and audits of automated evidence.

## Preserve each reviewer row

For every reviewer, report:

- an anonymous ID (`R1`, `R2`, `R3`);
- the separate Same/Partial/Different scores as returned;
- any `special_case` flag, including `Problematic`, `Boundary`, or `Unclear`;
- the written explanation, or explicitly say that no written note was supplied.

Do not infer a relation from a blank score. In the frozen audit protocol, `Problematic` is a separate validity flag, not an `Unclear` relation; preserve both fields when both are present.

Show each reviewer row separately and label any majority or unanimous summary.

## Keep review tasks separate

- A **saved automated attribution** is the output of the direct probe-level Judge.
- A **human audit of an automated output** asks whether the recorded evidence supports that output or whether a pipeline stage behaved reasonably.
- A **relation review** gives reviewers the source, Probe, and all target failure traces and asks them to assign Same/Partial/Different/Unclear without relying on the saved automated relation.

These are different records: a stage-audit score is not a per-case mechanism label, and a saved Judge label is not reviewer consensus.

## Frozen 76-case materials in this project

The selected judgments are copied from the three returned reviewer CSV rows for their corresponding `BIA76-*` IDs. Only score, special-case, and explanation columns are used from those CSVs. Problem statements, references, Cards, and model responses come from the frozen UTF-8 case sheet and the matching PACE-Bench record.

The frozen packet manifest records that the reviewer worksheet omitted model identities, routes, Cards, automated labels, and automated rationales. The six included cases have three unanimous one-hot relation scores, no recorded `special_case` flag, and blank explanation fields.

The package preserves the three reviewer rows and displays the saved automated relation separately.
