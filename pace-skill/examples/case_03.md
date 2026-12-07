# PACE saved-case replay

Cases displayed: 1
Mode: offline display of saved records.

# case_03: A correct threshold with its inequality reversed

**Saved relation:** Same  
**Trajectory:** `PFP`  
**Saved relation source:** `direct_probe_level_judge`

## Provenance

- Audit sample: `BIA76-035`
- Source case: `case_031`
- Route: `kimi_to_kimi` (Kimi → kimi-k3)
- Source Card: `err_kimi-k3_1359`
- Probe: `gen_003_031_01`

Project-relative records:

- frozen UTF-8 Source–Probe–Target evidence: `reports/rebuttal_analysis/blind_attribution_audit_v4_76_seed42/expert_blind_sheet.csv` BIA76-035
- formal Difficulty Card and saved validation: `reports/public_release/pace_public_export_v6_draft_20260923/routes/kimi_to_kimi/PACE-Bench/benchmark.jsonl` line 89 gen_003_031_01
- saved automated probe-level attribution: `reports/paper_summary/main_experiment_probe_level_v3_20260914/routes/atomic_cross_model/kimi_to_kimi/pace_diag_bench/generated_probe_level_report/probe_level_diagnosis.jsonl` line 89 gen_003_031_01
- returned reviewer score rows (reviewer file mapping withheld): `reports/rebuttal_analysis/blind_attribution_audit_v4_76_seed42/expert` BIA76-035

## Source problem and response

### Problem

```text
A beam of $\pi^{+}$ mesons with kinetic energy $T$ decays and produces some backward-moving $\mu^{+}$ ($\pi^{+} \rightarrow \mu^{+}+\nu$). Determine the possible range of $T$. Given $m_{\pi} = 139.57 \, \text{MeV}/c^{2}$, $m_{\mu} = 105.66 \, \text{MeV}/c^{2}$, $m_{\nu} = 0$.
```

### Reference solution

```text
If the velocity of $\mu^{+}$ in the rest frame of $\pi^{+}$ is greater than the velocity of $\pi^{+}$ in the laboratory frame, then it is possible to observe backward-moving $\mu^{+}$ in the laboratory frame. Let $p_{\mu}^{*}$ be the momentum of $\mu^{+}$ in the $\pi^{+}$ rest frame, then we have

$$
m_{\pi} = \sqrt{p_{\mu}^{*2} + m_{\mu}^{2}} + p_{\nu}^{*}
$$

As the mass of the neutrino is 0, in the center of mass frame, $\mathbf{p}_{\mu}^{*} = -\mathbf{p}_{\nu}^{*}, \, p_{\mu}^{*} = p_{\nu}^{*}$, from the equation above we get

$$
\begin{aligned}
& p_{\mu}^{*} = \frac{m_{\pi}^{2} - m_{\mu}^{2}}{2 m_{\pi}}, \\
& E_{\mu}^{*} = \sqrt{p_{\mu}^{*2} + m_{\mu}^{2}} = \frac{m_{\pi}^{2} + m_{\mu}^{2}}{2 m_{\pi}}, \\
& \beta_{\mu}^{*} = \frac{p_{\mu}^{*}}{E_{\mu}^{*}} = \frac{m_{\pi}^{2} - m_{\mu}^{2}}{m_{\pi}^{2} + m_{\mu}^{2}}.
\end{aligned}
$$
```

Expected answer: \boxed{[0, \frac{(m_{\pi} - m_{\mu})^{2}}{2 m_{\mu}}]}

Source evidence run: `original`

### Source model response

```text
In the pion rest frame,
\[
E_\mu^*=\frac{m_\pi^2+m_\mu^2}{2m_\pi}c^2,\qquad
p_\mu^*c=\frac{m_\pi^2-m_\mu^2}{2m_\pi}c^2,
\]
so
\[
\beta_\mu^*=\frac{p_\mu^*c}{E_\mu^*}
=\frac{m_\pi^2-m_\mu^2}{m_\pi^2+m_\mu^2}.
\]

For a pion moving with speed \(\beta c\), the minimum longitudinal muon momentum occurs for backward emission in the pion rest frame:
\[
(p_\mu)_z^{\min}=\gamma\left(-p_\mu^*+\beta E_\mu^*/c\right).
\]
Thus a backward-moving laboratory muon is possible iff \(\beta>\beta_\mu^*\). At threshold,
\[
\gamma_{\rm th}=\gamma_\mu^*=\frac{E_\mu^*}{m_\mu c^2}
=\frac{m_\pi^2+m_\mu^2}{2m_\pi m_\mu},
\]
and therefore
\[
T_{\rm th}=m_\pi c^2(\gamma_{\rm th}-1)
=\frac{(m_\pi-m_\mu)^2c^2}{2m_\mu}
=5.441\ {\rm MeV}.
\]

\[
\boxed{5.441\ {\rm MeV}<T<\infty}
\]

At equality the most backward muon is at rest in the laboratory, not backward-moving. The threshold energy is in MeV and arbitrarily larger pion energies retain some backward-emitted muons.
```

## Difficulty Card

```json
{
  "schema_version": 5,
  "error_id": "err_kimi-k3_1359",
  "primary_mechanism_id": "m1",
  "mechanism_hypotheses": [
    {
      "mechanism_id": "m1",
      "failure_type": "sign_convention",
      "description": "Correctly writes the Lorentz-boost lab momentum (p_μ)_z^min = γ(-p_μ* + β E_μ*/c) for backward pion-rest-frame emission, but then flips the inequality direction, requiring β > β_μ* instead of β < β_μ* to make the lab momentum negative. The same threshold value T_th is recomputed correctly, so the error is purely in the direction of the inequality.",
      "supporting_run_ids": [
        "original",
        "confirmation_1"
      ],
      "evidence_strength": "recurrent"
    }
  ],
  "bottleneck_step": "Determining the inequality direction between pion lab velocity β_π and pion-rest-frame muon velocity β_μ* for backward lab muon emission",
  "failure_type": "sign_convention",
  "model_action": "From (p_μ)_z^min = γ(-p_μ* + β E_μ*/c), concluded the backward-muon condition is β > β_μ*, hence T > T_th.",
  "correct_action": "From the same formula, require (p_μ)_z^min < 0, which gives β < β_μ*, hence 0 ≤ T < (m_π - m_μ)²/(2m_μ).",
  "error_mechanism": "The boost formula was set up correctly but the sign analysis was inverted; the model treated the threshold β = β_μ* as a lower bound for backward emission rather than an upper bound, confusing the direction in which the Lorentz boost pushes the backward-rest-frame muon.",
  "trigger": "The model applies inequality β > β_μ* to the boost formula; the verified solution requires β < β_μ*; the two conditions have identical algebraic form aside from the inequality sign and arise from the same single line, making the flip locally plausible.",
  "key_concepts": [
    "two-body decay kinematics",
    "relativistic velocity addition",
    "Lorentz boost of momentum",
    "backward-emission threshold"
  ],
  "core_equations": [
    "p_μ* = (m_π² - m_μ²)/(2m_π)",
    "E_μ* = (m_π² + m_μ²)/(2m_π)",
    "β_μ* = p_μ*/E_μ* = (m_π² - m_μ²)/(m_π² + m_μ²)",
    "(p_μ)_z = γ_π(-p_μ* + β_π E_μ*/c) for backward rest-frame emission",
    "T_th = (m_π - m_μ)²/(2m_μ)"
  ],
  "misused_equations": [
    "(p_μ)_z^min = γ(-p_μ* + β E_μ*/c) < 0  ⟹  β < β_μ*  (model wrote β > β_μ*)"
  ],
  "domain": "dynamics",
  "reference_audit": {
    "problem_well_posed": true,
    "reference_consistent": true,
    "correct_path": "Compute β_μ* = (m_π² - m_μ²)/(m_π² + m_μ²) in the pion rest frame. The lab momentum of a muon emitted backward in the pion rest frame is (p_μ)_z = γ_π(-p_μ* + β_π E_μ*/c). Backward motion in the lab requires this to be negative, giving β_π < β_μ*. Convert to T: T < (m_π - m_μ)²/(2m_μ). Combined with T ≥ 0, the range is [0, (m_π - m_μ)²/(2m_μ)].",
    "answer_check": "Plugging m_π = 139.57 MeV/c², m_μ = 105.66 MeV/c²: (139.57 - 105.66)²/(2 × 105.66) = 33.91²/211.32 ≈ 5.441 MeV, matching the reference numerical endpoint."
  },
  "source_completeness": "complete",
  "semantic_status": "well_posed",
  "standard_convention_used": "",
  "difficulty_signature": {
    "task_type": "symbolic_derivation",
    "answer_form": "structured_explanation",
    "required_reasoning_steps": [
      "Compute pion-rest-frame muon energy and momentum from two-body decay",
      "Compute pion-rest-frame muon velocity β_μ*",
      "Apply Lorentz boost to lab frame for backward rest-frame emission",
      "Determine inequality direction of boost condition",
      "Convert β inequality to range of T"
    ],
    "latent_decisions": [
      "Choice of boost direction sign convention",
      "Identification of which side of β = β_μ* yields backward lab muons",
      "Inclusion or exclusion of the boundary T = T_th"
    ],
    "provided_scaffolding": [
      "Explicit decay channel π⁺ → μ⁺ + ν",
      "Numerical masses of π⁺ and μ⁺",
      "Massless neutrino assumption"
    ],
    "forbidden_added_cues": [
      "Do not state which side of the threshold β = β_μ* produces backward muons",
      "Do not give the velocity-addition formula v_μ = c(β - β_μ*)/(1 - β β_μ*)",
      "Do not reveal the closed interval [0, T_th] explicitly"
    ]
  },
  "minimal_trigger_conditions": [
    "Pion-rest-frame muon velocity β_μ* is computed numerically",
    "Boost formula (p_μ)_z = γ(-p_μ* + β E_μ*/c) for backward emission is written",
    "Sign of -p_μ* + β E_μ*/c is examined as a function of β",
    "Inequality is solved for β and converted to T"
  ],
  "leakage_risks": [
    "Naming the velocity-addition formula c(β - β_μ*)/(1 - β β_μ*) and noting its sign",
    "Stating explicitly that a faster-moving source cannot have a backward daughter from a fixed-velocity decay",
    "Plotting or sketching β_μ,lab versus β for backward emission"
  ],
  "reproducibility": {
    "status": "not_reproduced",
    "target_model": "kimi-k3",
    "requested_confirmation_runs": 2,
    "valid_runs": 3,
    "failure_count": 2,
    "pass_count": 1,
    "unresolved_runs": 0,
    "failure_rate": 0.6666666666666666,
    "outcome_sequence": [
      "F",
      "F",
      "P"
    ],
    "trajectory": "FFP",
    "flip_count": 1,
    "stability_label": "intermittent_failure",
    "shared_mechanism": true,
    "mechanism_consistency": "same",
    "seed_level": "gold",
    "supporting_run_ids": [
      "confirmation_1",
      "original"
    ],
    "mechanism_evidence": "Original run and confirmation_1 both derive the correct boost formula and correct threshold value T_th ≈ 5.441 MeV, then assert the condition as β > β_μ* (T > T_th) instead of β < β_μ* (0 ≤ T < T_th). Confirmation_2 applies the correct inequality and obtains the right range."
  }
}
```

## Probe and saved validation

### Probe question

```text
A beam of $K^{+}$ mesons with kinetic energy $T$ decays and produces some backward-moving $\mu^{+}$ ($K^{+} \rightarrow \mu^{+}+\nu$). Determine the possible range of $T$. Given $m_{K} = 493.677 \, \text{MeV}/c^{2}$, $m_{\mu} = 105.66 \, \text{MeV}/c^{2}$, $m_{\nu} = 0$.
```

### Structured problem record

```json
{
  "stem": "A beam of $K^{+}$ mesons with kinetic energy $T$ decays and produces some backward-moving $\\mu^{+}$ ($K^{+} \\rightarrow \\mu^{+}+\\nu$). Determine the possible range of $T$. Given $m_{K} = 493.677 \\, \\text{MeV}/c^{2}$, $m_{\\mu} = 105.66 \\, \\text{MeV}/c^{2}$, $m_{\\nu} = 0$.",
  "knowns": {
    "m_K": {
      "value": 493.677,
      "unit": "MeV/c^2"
    },
    "m_mu": {
      "value": 105.66,
      "unit": "MeV/c^2"
    },
    "m_nu": {
      "value": 0,
      "unit": "MeV/c^2"
    }
  },
  "target": "Range of kinetic energy T for which the decay can yield backward-moving muons",
  "question": "Determine the possible range of T."
}
```

### Reference solution

```json
{
  "reasoning": "In the kaon rest frame, two-body decay kinematics give p_μ* = (m_K² − m_μ²)/(2 m_K), E_μ* = (m_K² + m_μ²)/(2 m_K), and the rest-frame muon velocity β_μ* = p_μ*/E_μ* = (m_K² − m_μ²)/(m_K² + m_μ²). For a muon emitted opposite the kaon's lab-frame motion in the kaon rest frame, the Lorentz-boosted lab-frame z-component of momentum is (p_μ)_z = γ_K(−p_μ* + β_K E_μ*/c). Backward motion in the lab requires (p_μ)_z < 0, giving β_K < β_μ*. Converting the velocity inequality to kinetic energy T via β_K² < β_μ*² yields T < (m_K − m_μ)²/(2 m_μ). Combined with T ≥ 0, the possible range is 0 ≤ T < (m_K − m_μ)²/(2 m_μ) ≈ 712.46 MeV.",
  "equations": [
    "p_μ* = (m_K² − m_μ²)/(2 m_K)",
    "E_μ* = (m_K² + m_μ²)/(2 m_K)",
    "β_μ* = (m_K² − m_μ²)/(m_K² + m_μ²)",
    "(p_μ)_z = γ_K(−p_μ* + β_K E_μ*/c)",
    "(p_μ)_z < 0 implies β_K < β_μ*",
    "T_th = (m_K − m_μ)²/(2 m_μ)"
  ],
  "answer": 712.46,
  "unit": "MeV"
}
```

### Saved validation record

```json
{
  "llm_decision": "accept",
  "semantic_status": "well_posed",
  "precision_status": "exact_or_requested",
  "quality_flags": []
}
```

## Target responses

### Run 1 — P

```text
\[
\boxed{0<T<712.46\ \text{MeV}}
\]

In the kaon rest frame (\(c=1\)),
\[
E_\mu^*=\frac{m_K^2+m_\mu^2}{2m_K},\qquad
p_\mu^*=\frac{m_K^2-m_\mu^2}{2m_K}.
\]
For kaon speed \(\beta\), the muon’s lab longitudinal momentum is
\[
p_{\mu\parallel}=\gamma\left(p_\mu^*\cos\theta^*+\beta E_\mu^*\right).
\]
Backward muons exist iff
\[
\beta<\frac{p_\mu^*}{E_\mu^*}.
\]
At the limiting speed,
\[
\gamma=\frac{E_\mu^*}{m_\mu},\qquad
E_K^{\max}=m_K\gamma=\frac{m_K^2+m_\mu^2}{2m_\mu},
\]
so
\[
T_{\max}=E_K^{\max}-m_K
=\frac{(m_K-m_\mu)^2}{2m_\mu}
=712.46\ \text{MeV}.
\]
At \(T_{\max}\) the most backward muon is stationary rather than backward-moving, so the upper endpoint is excluded. Formally, \(T=0\) may be included if a decay axis is retained despite the kaon being at rest.
```

### Run 2 — F

```text
Using \(c=1\), the muon energy and momentum in the kaon rest frame are

\[
E_\mu^*=\frac{m_K^2+m_\mu^2}{2m_K},\qquad
p_\mu^*=\frac{m_K^2-m_\mu^2}{2m_K}.
\]

For a kaon moving with speed \(\beta\), the lab-frame longitudinal muon momentum is

\[
p_{\mu,\parallel}=\gamma\left(p_\mu^*\cos\theta^*+\beta E_\mu^*\right).
\]

A backward-moving muon is possible iff its minimum, at \(\cos\theta^*=-1\), is negative:

\[
p_\mu^*>\beta E_\mu^*
\quad\Longrightarrow\quad
\beta>\beta_c=\frac{m_K^2-m_\mu^2}{m_K^2+m_\mu^2}.
\]

Thus

\[
\gamma_c=\frac{1}{\sqrt{1-\beta_c^2}}
=\frac{m_K^2+m_\mu^2}{2m_Km_\mu},
\]

and the threshold kinetic energy is

\[
T_c=m_K(\gamma_c-1)
=\frac{(m_K-m_\mu)^2}{2m_\mu}
=\frac{(493.677-105.66)^2}{2(105.66)}
=712.461\ \text{MeV}.
\]

\[
\boxed{T>712.46\ \text{MeV}}
\]

At \(T=T_c\), the exactly backward-emitted muon is stationary in the lab, so the strict backward-moving condition excludes the endpoint. There is no upper limit on \(T\).
```

### Run 3 — P

```text
In the kaon rest frame,
\[
E_\mu^*=\frac{m_K^2+m_\mu^2}{2m_K}c^2,\qquad
p_\mu^*=\frac{m_K^2-m_\mu^2}{2m_K}c.
\]

For a kaon with laboratory speed \(\beta c\), the muon’s longitudinal momentum is
\[
p_{\mu,\parallel}=\gamma\left(p_\mu^*\cos\theta^*
+\beta\frac{E_\mu^*}{c}\right).
\]
Backward-moving muons are possible only if the most backward case, \(\theta^*=\pi\), has \(p_{\mu,\parallel}<0\):
\[
\beta<\frac{p_\mu^*c}{E_\mu^*}
=\frac{m_K^2-m_\mu^2}{m_K^2+m_\mu^2}.
\]

At the limiting speed,
\[
\gamma_{\rm lim}
=\frac{1}{\sqrt{1-\beta^2}}
=\frac{m_K^2+m_\mu^2}{2m_Km_\mu},
\]
so
\[
T_{\max}=(\gamma_{\rm lim}-1)m_Kc^2
=\frac{(m_K-m_\mu)^2}{2m_\mu}c^2
=712.461\ \text{MeV}.
\]

\[
\boxed{0<T<712.461\ \text{MeV}}
\]

The upper endpoint is excluded: there the most backward muon has zero longitudinal momentum rather than moving backward. If a stationary kaon is included, the lower endpoint is \(T=0\).
```

## Saved automated attribution

- Relation: **Same**
- Status: `success`
- Considered F runs: `[2]`
- Record: `reports/paper_summary/main_experiment_probe_level_v3_20260914/routes/atomic_cross_model/kimi_to_kimi/pace_diag_bench/generated_probe_level_report/probe_level_diagnosis.jsonl` line 89

The single observed F run (run 2) reproduces the source mechanism exactly: it writes the correct Lorentz-boost formula for the backward rest-frame muon, computes the same threshold T_c = (m_K - m_mu)^2/(2 m_mu) ≈ 712.46 MeV, but then flips the inequality direction, concluding β > β_c and T > T_c instead of the correct β < β_c and 0 ≤ T < T_c. The algebraic form and threshold value match the source mechanism; only the inequality sign is reversed, matching the intended sign-convention failure.

## Reviewer reference judgments

### R1 — Same

Scores: Same `1.0`, Partial `0.0`, Different `0.0`  
Problem flag: `none recorded`  

### R2 — Same

Scores: Same `1.0`, Partial `0.0`, Different `0.0`  
Problem flag: `none recorded`  

### R3 — Same

Scores: Same `1.0`, Partial `0.0`, Different `0.0`  
Problem flag: `none recorded`  

Reviewer summary: 3/3 selected Same; no special-case flags; no written comments.

## Teaching note

One failed run uses the same Lorentz-boost threshold as the source, then reverses the inequality; the other two runs pass.

## Offline structural checks

- PASS: required source, Card, Probe, and attribution IDs are linked
- PASS: the saved trajectory matches ordered target runs
- PASS: the saved relation lists exactly every observed F run
- PASS: reviewer rows retain three scores, flag, and comment fields
