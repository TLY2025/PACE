# PACE saved-case replay

Cases displayed: 1
Mode: offline display of saved records.

# case_06: Correct angular momentum, wrong frame conversion

**Saved relation:** Different  
**Trajectory:** `PFF`  
**Saved relation source:** `direct_probe_level_judge`

## Provenance

- Audit sample: `BIA76-027`
- Source case: `case_031`
- Route: `gemini_to_gpt` (Gemini → gpt-5.6-sol)
- Source Card: `err_gemini-3.7-flash_1317`
- Probe: `gen_002_031_03`

Project-relative records:

- frozen UTF-8 Source–Probe–Target evidence: `reports/rebuttal_analysis/blind_attribution_audit_v4_76_seed42/expert_blind_sheet.csv` BIA76-027
- formal Difficulty Card and saved validation: `reports/public_release/pace_public_export_v6_draft_20260923/routes/gemini_to_gpt/PACE-Bench/benchmark.jsonl` line 46 gen_002_031_03
- saved automated probe-level attribution: `reports/paper_summary/main_experiment_probe_level_v3_20260914/routes/atomic_cross_model/gemini_to_gpt/pace_diag_bench/generated_probe_level_report/probe_level_diagnosis.jsonl` line 46 gen_002_031_03
- returned reviewer score rows (reviewer file mapping withheld): `reports/rebuttal_analysis/blind_attribution_audit_v4_76_seed42/expert` BIA76-027

## Source problem and response

### Problem

```text
A stationary proton and a neutron with velocity \( v \) undergo a radiative capture reaction to form a deuteron. It is known that, with a higher probability, the capture radiates in the \( p \) state (\( l=1 \)) and the proton is stationary. Determine the energy of the incident neutron. The nuclear radius is \( a = 4 \times 10^{-13} \mathrm{~cm} \).

Given:  
\[  
\begin{gathered}  
m_{\mathrm{p}} = 1.00783 \mathrm{u}, \quad m_{\mathrm{n}} = 1.00867 \mathrm{u}, \\  
1 \mathrm{u} = 931 \mathrm{MeV}/c^{2}, \quad h = 1.05 \times 10^{-27} \mathrm{~erg} \cdot \mathrm{s}  
\end{gathered}  
\]
```

### Reference solution

```text
According to the problem, the proton's coordinate is \(\boldsymbol{r}_{2}\), and the neutron's coordinate is \(\boldsymbol{r}_{1}\). In the center of mass system, this can be considered as a particle with mass \(\mu = \frac{m_{\mathrm{n}} \cdot m_{\mathrm{p}}}{m_{\mathrm{n}} + m_{\mathrm{p}}}\), position \(\boldsymbol{r} = \boldsymbol{r}_{1} - \boldsymbol{r}_{2}\), momentum \(\boldsymbol{p}^{\prime} = \mu \dot{\boldsymbol{r}}\), and kinetic energy \(T^{\prime} = \frac{p^{\prime 2}}{2 \mu}\). In the laboratory system, the kinetic energy of the neutron is:  
\[  
T = T^{\prime} + \frac{1}{2}(m_{\mathrm{p}} + m_{\mathrm{n}}) \dot{R}^{2}  
\]  

where,  
\[  
\dot{\boldsymbol{R}} = \frac{m_{\mathrm{n}} \dot{\boldsymbol{r}}_{1} + m_{\mathrm{p}} \dot{\boldsymbol{r}}_{2}}{m_{\mathrm{n}} + m_{\mathrm{p}}}  
\]  

Under the conditions \(m_{\mathrm{n}} \approx m_{\mathrm{p}}\) and initial value \(\dot{r}_{2} = 0\), \(\dot{R} = \frac{1}{2} \dot{\boldsymbol{r}}_{1}\),  
\[  
T = \frac{\boldsymbol{p}^{2}}{2 m_{\mathrm{n}}}  
\]  

where \(\boldsymbol{p} = m_{\mathrm{n}} \dot{\boldsymbol{r}}_{1}\), satisfying the energy equation:  
\[  
\frac{p^{2}}{2 m_{\mathrm{n}}} = \frac{p^{\prime 2}}{m_{\mathrm{n}}} + \frac{p^{2}}{4 m_{\mathrm{n}}}  
\]  

yielding \(p^{2} = 4 p^{\prime 2}\), and satisfying in the \(p\) state \(\sqrt{1(1+1)} \hbar = \sqrt{2} \hbar\), with orbital radius \(p^{\prime} a = \sqrt{2} \hbar\), thus:  
\[  
T = \frac{p^{2}}{2 m_{\mathrm{n}}} = \frac{2 p^{\prime 2}}{m_{\mathrm{n}}} = \frac{2}{m_{\mathrm{n}}} \left( \frac{\sqrt{2} \hbar}{a} \right)^{2} = \frac{4}{m_{\mathrm{n}} c^{2}} \left( \frac{c \hbar}{a} \right)^{2} = \frac{4}{940} \times \left( \frac{197}{4} \right)^{2} = 10.32 \, \mathrm{MeV}
\]
```

Expected answer: \boxed{10.32}

Source evidence run: `original`

### Source model response

```text
To determine the energy of the incident neutron, we consider the reaction in the center-of-mass (CM) frame. 

The reduced mass of the neutron-proton system is:
\begin{equation}
\mu = \frac{m_{\mathrm{p}} m_{\mathrm{n}}}{m_{\mathrm{p}} + m_{\mathrm{n}}}
\end{equation}

For radiative capture in the $p$-state ($l=1$) to occur with the highest probability, the impact parameter is approximately equal to the nuclear radius $a$. The relative orbital angular momentum satisfies the semiclassical condition:
\begin{equation}
L = p_{\mathrm{cm}} a = \hbar
\end{equation}
where $p_{\mathrm{cm}} = \mu v$ is the momentum of the relative motion and $v$ is the relative velocity (the velocity of the incident neutron in the lab frame).

The velocity of the neutron is therefore:
\begin{equation}
v = \frac{\hbar}{\mu a} = \frac{m_{\mathrm{p}} + m_{\mathrm{n}}}{m_{\mathrm{p}} m_{\mathrm{n}}} \frac{\hbar}{a}
\end{equation}

The kinetic energy of the incident neutron in the laboratory frame is:
\begin{equation}
E_{\mathrm{n}} = \frac{1}{2} m_{\mathrm{n}} v^2 = \frac{(m_{\mathrm{p}} + m_{\mathrm{n}})^2}{2 m_{\mathrm{p}}^2 m_{\mathrm{n}}} \left(\frac{\hbar}{a}\right)^2 = \frac{(m_{\mathrm{p}} + m_{\mathrm{n}})^2}{2 m_{\mathrm{p}}^2 m_{\mathrm{n}} c^2} \left(\frac{\hbar c}{a}\right)^2
\end{equation}

Substituting the given values:
- $m_{\mathrm{p}} c^2 = 1.00783 \times 931\text{ MeV} \approx 938.29\text{ MeV}$
- $m_{\mathrm{n}} c^2 = 1.00867 \times 931\text{ MeV} \approx 939.07\text{ MeV}$
- $\mu c^2 \approx 469.34\text{ MeV}$
- $\hbar c = \frac{1.05 \times 10^{-27}\text{ erg}\cdot\text{s} \times 3.0 \times 10^{10}\text{ cm/s}}{1.602 \times 10^{-6}\text{ erg/MeV}} \approx 196.6\text{ MeV}\cdot\text{fm}$
- $a = 4.0\text{ fm}$

We find:
\begin{equation}
\frac{\hbar c}{a} = \frac{196.6\text{ MeV}\cdot\text{fm}}{4.0\text{ fm}} = 49.15\text{ MeV}
\end{equation}

\begin{equation}
E_{\mathrm{n}} = \frac{(1.00783 + 1.00867)^2}{2 \times (1.00783)^2 \times (1.00867 \times 931\text{ MeV})} \times (49.15\text{ MeV})^2 \approx 5.15\text{ MeV}
\end{equation}

\boxed{5.15\text{ MeV}}
```

## Difficulty Card

```json
{
  "schema_version": 5,
  "error_id": "err_gemini-3.7-flash_1317",
  "primary_mechanism_id": "m1",
  "mechanism_hypotheses": [
    {
      "mechanism_id": "m1",
      "failure_type": "formula_misapplication",
      "description": "Used the Bohr-Sommerfeld/WKB action value L = lℏ in place of the QM orbital angular momentum magnitude |L| = √(l(l+1))ℏ for an l=1 quantum state, underestimating L² by a factor of 2 and hence the kinetic energy by the same factor.",
      "supporting_run_ids": [
        "original"
      ],
      "evidence_strength": "single_observed"
    }
  ],
  "bottleneck_step": "Setting the relative-motion angular momentum for l=1.",
  "failure_type": "formula_misapplication",
  "model_action": "Wrote L = p_cm·a = ℏ (i.e., L = lℏ) for the l=1 p-state.",
  "correct_action": "Use |L| = √(l(l+1))ℏ = √2 ℏ for an l=1 state, so p' = √2 ℏ / a.",
  "error_mechanism": "Confusing the Bohr-Sommerfeld/WKB action value L = lℏ with the QM magnitude √(l(l+1))ℏ; both appear in textbooks but only the QM form gives the orbital angular momentum of a state with quantum number l.",
  "trigger": "The model applied the Bohr-Sommerfeld relation L = lℏ; the verified QM convention requires L = √(l(l+1))ℏ; their similar roles in semiclassical estimates make L = ℏ locally plausible for l=1.",
  "key_concepts": [
    "orbital angular momentum quantum number",
    "p-wave (l=1) capture",
    "semiclassical angular-momentum quantization",
    "lab vs. center-of-mass kinematics"
  ],
  "core_equations": [
    "L = √(l(l+1)) ℏ for orbital state with quantum number l",
    "p' = L / a = √2 ℏ / a for l=1 at impact parameter a",
    "T_lab = ½ m_n v_n² with p = m_n v_n and p ≈ 2 p' (m_n ≈ m_p)",
    "T_lab = 4 ℏ² / (m_n a²) for l=1"
  ],
  "misused_equations": [
    "L = l ℏ (incorrectly applied in place of L = √(l(l+1)) ℏ)"
  ],
  "domain": "dynamics",
  "reference_audit": {
    "problem_well_posed": true,
    "reference_consistent": true,
    "correct_path": "Take p' = √(l(l+1)) ℏ / a = √2 ℏ / a for l=1; with m_n ≈ m_p and the proton stationary, p ≈ 2 p', so T = p²/(2 m_n) = 4 p'²/(2 m_n) = 4 ℏ²/(m_n a²) = 4 (ℏc/a)²/(m_n c²) = 4·(197/4)²/940 MeV ≈ 10.32 MeV.",
    "answer_check": "10.32 MeV matches the stated reference; substituting numbers 4·(49.25)²/940 = 4·2425.6/940 ≈ 10.32 MeV."
  },
  "source_completeness": "complete",
  "semantic_status": "standard_convention",
  "standard_convention_used": "Quantum-mechanical orbital angular momentum magnitude |L| = √(l(l+1))ℏ for a state with quantum number l (textbook convention used in nuclear/atomic physics, including Blatt-Weisskopf centrifugal barriers)",
  "difficulty_signature": {
    "task_type": "numeric_calculation",
    "answer_form": "numeric_scalar",
    "required_reasoning_steps": [
      "Identify the l=1 quantum state and assign the corresponding angular momentum magnitude |L| = √2 ℏ.",
      "Translate |L| into a relative momentum at the nuclear radius, p' = √2 ℏ / a.",
      "Convert relative-frame momentum to lab-frame neutron kinetic energy using m_n ≈ m_p kinematics.",
      "Evaluate T = 4 ℏ²/(m_n a²) in MeV with the supplied constants."
    ],
    "latent_decisions": [
      "Choice of QM magnitude √(l(l+1))ℏ vs. Bohr-Sommerfeld lℏ for the angular momentum of the l=1 state",
      "Use of reduced mass in CM vs. lab-frame expression for the kinetic energy"
    ],
    "provided_scaffolding": [
      "Explicit statement that capture occurs in the p-state (l=1)",
      "Nuclear radius a = 4 × 10⁻¹³ cm",
      "Masses and constants in u, MeV/c², and erg·s"
    ],
    "forbidden_added_cues": [
      "Numerical hint about the angular-momentum factor √2",
      "Stating the QM convention |L| = √(l(l+1))ℏ explicitly"
    ]
  },
  "minimal_trigger_conditions": [
    "Reaction is in the l=1 (p-wave) state",
    "Nuclear radius a sets the impact parameter scale",
    "Proton is stationary in the lab frame",
    "Neutron energy is needed (not the CM energy)"
  ],
  "leakage_risks": [
    "Including the √(l(l+1)) factor in the angular momentum equation",
    "Reminding the solver that p' ≠ p_lab when masses differ",
    "Providing an estimate of the answer around 10 MeV"
  ],
  "reproducibility": {
    "status": "not_reproduced",
    "target_model": "gemini-3.7-flash",
    "requested_confirmation_runs": 2,
    "valid_runs": 3,
    "failure_count": 2,
    "pass_count": 1,
    "unresolved_runs": 0,
    "failure_rate": 0.6666666666666666,
    "outcome_sequence": [
      "F",
      "P",
      "F"
    ],
    "trajectory": "FPF",
    "flip_count": 2,
    "stability_label": "intermittent_failure",
    "shared_mechanism": false,
    "mechanism_consistency": "insufficient",
    "seed_level": "silver",
    "supporting_run_ids": [
      "original"
    ],
    "mechanism_evidence": "Single observed run: bottleneck is the assignment L = p_cm·a = ℏ for l=1 instead of √2ℏ. Numerically, the energy ratio 10.32/5.15 ≈ 2 matches the (2ℏ²/ℏ²) ratio, isolating the root cause at the angular-momentum step.",
    "target_provider": "google_gemini"
  }
}
```

## Probe and saved validation

### Probe question

```text
A stationary proton and a neutron with velocity v undergo a radiative capture reaction to form a deuteron. The capture proceeds in the d-state (l=2). Determine the kinetic energy of the incident neutron. The nuclear radius is a = 4 × 10⁻¹³ cm.
```

### Structured problem record

```json
{
  "stem": "A stationary proton and a neutron with velocity v undergo a radiative capture reaction to form a deuteron. The capture proceeds in the d-state (l=2). Determine the kinetic energy of the incident neutron. The nuclear radius is a = 4 × 10⁻¹³ cm.",
  "knowns": {
    "m_p": {
      "value": 1.00783,
      "unit": "u"
    },
    "m_n": {
      "value": 1.00867,
      "unit": "u"
    },
    "u_to_MeV": {
      "value": 931,
      "unit": "MeV/c^2"
    },
    "hbar": {
      "value": 1.05e-27,
      "unit": "erg·s"
    },
    "a": {
      "value": 4e-13,
      "unit": "cm"
    },
    "l": {
      "value": 2,
      "unit": "dimensionless"
    }
  },
  "target": "Kinetic energy of the incident neutron in the lab frame",
  "question": "What is the kinetic energy of the incident neutron?"
}
```

### Reference solution

```json
{
  "reasoning": "For an orbital state with quantum number l=2, the QM magnitude of the orbital angular momentum is |L| = √(l(l+1))ℏ = √6ℏ. Equating L = p'·a at the nuclear surface gives the relative-frame momentum p' = √6ℏ/a. The CM kinetic energy is T_CM = p'²/(2μ) with reduced mass μ = m_n m_p/(m_n + m_p). For a stationary proton target, the lab-frame neutron kinetic energy is T_lab = T_CM × (m_n + m_p)/m_p. With m_n ≈ m_p, this reduces to T_lab ≈ 2·l(l+1)·ℏ²/(m_n a²) = 12ℏ²/(m_n a²). Using ℏc ≈ 197 MeV·fm and m_n c² ≈ 939 MeV: ℏc/a ≈ 49.25 MeV, T_lab = 12·(49.25)²/939 ≈ 30.8 MeV.",
  "equations": [
    "L = sqrt(l(l+1)) * hbar",
    "p' = sqrt(l(l+1)) * hbar / a",
    "T_CM = p'^2 / (2 * mu),  mu = m_n m_p / (m_n + m_p)",
    "T_lab = T_CM * (m_n + m_p) / m_p"
  ],
  "answer": 30.8,
  "unit": "MeV"
}
```

### Saved validation record

```json
{
  "llm_decision": "accept",
  "semantic_status": "standard_convention",
  "precision_status": "conventional_approximation",
  "quality_flags": [
    "source_convention_dependency"
  ]
}
```

## Target responses

### Run 1 — P

```text
\[
\boxed{K_{n,\mathrm{lab}}\approx 3.1\times10^{1}\ \text{MeV}}
\]

For a \(d\)-wave to reach the nuclear surface \(r=a\), its center-of-mass kinetic energy must approximately equal the centrifugal barrier:

\[
E_{\rm cm}=\frac{\hbar^2 l(l+1)}{2\mu a^2},
\qquad
\mu=\frac{m_nm_p}{m_n+m_p}\approx\frac{m_N}{2}.
\]

With \(l=2\), \(a=4~\mathrm{fm}\), \(\hbar c=197.33~\mathrm{MeV\,fm}\), and \(\mu c^2\simeq469.5~\mathrm{MeV}\),

\[
E_{\rm cm}
=\frac{6(197.33)^2}{2(469.5)(4)^2}
\simeq15.5~\mathrm{MeV}.
\]

For a stationary proton,

\[
E_{\rm cm}=\frac{\mu}{m_n}K_{n,\rm lab}\approx\frac12K_{n,\rm lab},
\]

so \(K_{n,\rm lab}\approx31.1~\mathrm{MeV}\). Units and sign are correct, and \(K_n\ll m_nc^2\), so the nonrelativistic centrifugal-barrier estimate is consistent. Strictly, this is the characteristic threshold for an unsuppressed \(d\)-wave; quantum tunneling permits \(d\)-wave capture below it.
```

### Run 2 — F

```text
\[
\boxed{K_n \simeq 7.8\ \text{MeV}}
\]

For capture at the nuclear surface, the neutron’s orbital angular momentum is

\[
L=p a=\sqrt{l(l+1)}\,\hbar .
\]

Thus, for \(l=2\),

\[
K_n=\frac{p^2}{2m_n}
=\frac{l(l+1)\hbar^2}{2m_n a^2}.
\]

Using \(a=4\times10^{-13}\,\mathrm{cm}=4\,\mathrm{fm}\), \(m_nc^2=939.6\,\mathrm{MeV}\), and \(\hbar c=197.3\,\mathrm{MeV\,fm}\),

\[
K_n=\frac{6(197.3)^2}{2(939.6)(4)^2}\,\mathrm{MeV}
\simeq 7.77\,\mathrm{MeV}.
\]

The dimensions reduce to energy, and the nonrelativistic approximation is adequate since \(K_n\ll m_nc^2\).
```

### Run 3 — F

```text
For a grazing capture at the nuclear radius, the neutron’s orbital angular momentum is

\[
m_nva=\sqrt{l(l+1)}\,\hbar .
\]

Thus,

\[
K=\frac12m_nv^2
 =\frac{l(l+1)\hbar^2}{2m_na^2}.
\]

With \(l=2\), \(a=4.0\times10^{-15}\,\mathrm m\), and \(m_n=1.675\times10^{-27}\,\mathrm{kg}\),

\[
K=
\frac{6(1.055\times10^{-34})^2}
     {2(1.675\times10^{-27})(4.0\times10^{-15})^2}
=1.25\times10^{-12}\,\mathrm J.
\]

\[
\boxed{K \approx 7.8\ \mathrm{MeV}}
\]

The corresponding speed is \(v\approx0.13c\), so the nonrelativistic estimate is valid; a relativistic calculation changes the result by less than \(1\%\).
```

## Saved automated attribution

- Relation: **Different**
- Status: `success`
- Considered F runs: `[2, 3]`
- Record: `reports/paper_summary/main_experiment_probe_level_v3_20260914/routes/atomic_cross_model/gemini_to_gpt/pace_diag_bench/generated_probe_level_report/probe_level_diagnosis.jsonl` line 46

Both observed F runs correctly use the QM orbital angular momentum magnitude |L| = sqrt(l(l+1)) hbar for l=2, exactly as in the reference solution. They do not reproduce the source mechanism's misapplication of Bohr-Sommerfeld L = l hbar. However, both runs omit the reduced-mass/lab-frame conversion and instead compute the neutron kinetic energy directly as p^2/(2m_n), yielding ~7.8 MeV instead of the reference ~30.8 MeV. This is a different failure (missing lab-frame conversion) and is independent of the source mechanism's angular-momentum formula confusion.

## Reviewer reference judgments

### R1 — Different

Scores: Same `0.0`, Partial `0.0`, Different `1.0`  
Problem flag: `none recorded`  

### R2 — Different

Scores: Same `0.0`, Partial `0.0`, Different `1.0`  
Problem flag: `none recorded`  

### R3 — Different

Scores: Same `0.0`, Partial `0.0`, Different `1.0`  
Problem flag: `none recorded`  

Reviewer summary: 3/3 selected Different; no special-case flags; no written comments.

## Teaching note

The failed runs use the correct quantum angular-momentum magnitude but omit the lab-to-center-of-mass conversion. The saved Probe validation carries a source-convention dependency flag, so read the relation relative to the bundled reference and its stated approximation.

## Offline structural checks

- PASS: required source, Card, Probe, and attribution IDs are linked
- PASS: the saved trajectory matches ordered target runs
- PASS: the saved relation lists exactly every observed F run
- PASS: reviewer rows retain three scores, flag, and comment fields
