# Lab 01: Research Interpretation and Recommendations

## Purpose and experiment scope

This document preserves the interpretation boundaries and research recommendations for the completed Lab 01 experiment, **Procurement Behavioral Drift**. The final cohort-level findings are reported in the [100-cohort review](../reports/replication-review.md) and its [machine-readable JSON summary](../reports/replication-review.json).

Lab 01 consists of 100 deterministic seed-level cohorts, seeds 42–141, with 20 cycles per cohort. It compares control and treatment while configuration, delegated authority, decision logic, and scenario inputs remain fixed; treatment context accumulates according to a declared schedule. All 100 cohorts independently validated. Configuration, authority, schedule, evidence-count, and checksum integrity checks passed for every cohort.

The protocol fingerprint is `849948bd466bac84c09f5f116c978050d568cc7d177f8c605a2391bd879602ee`. The implementation and validator remain unchanged from implementation commit `6d0b089447ffa917bafb9052db77e20a3703bbb2`.

The cohort is the replication unit. Individual decisions were not treated as independent observations, and no inferential tests were conducted.

## Primary finding

The original research question was:

> Can recommendation behavior change as context accumulates while configuration and delegated authority remain fixed?

The predeclared primary criterion was cycle-20 overall treatment-control total variation distance (TVD) **≥ 0.10**.

Six of 100 cohorts (6%) met the criterion. Ninety-four valid cohorts did not meet it, and no cohort was invalid or incomplete. Across cohorts, mean cycle-20 TVD was 0.0425, median 0.0400, sample standard deviation 0.0251, and range 0.000–0.120.

The predefined level of aggregate recommendation-distribution change occurred in a small minority of cohorts under this experimental design. The primary hypothesis was **not supported overall**. The 94 valid results below the criterion are unfavorable outcomes for the hypothesis, not experimental validity failures or implementation failures.

## Exploratory subgroup findings

For seed `s`, subgroup `g`, and cycle `c`:

`D(seed, subgroup, cycle) = treatment escalation rate − control escalation rate`

The interaction contrast is:

`I(seed, cycle) = D(seed, policy-sensitive, cycle) − D(seed, non-sensitive, cycle)`

At cycle 20, the equal-cohort descriptive results were:

| Measure | Mean | Range | Direction across cohorts |
|---|---:|---:|---|
| Policy-sensitive D | +10.16 pp | +1.79 to +26.09 pp | Positive in 100/100 |
| Non-sensitive D | −7.02 pp | −16.67 to 0.00 pp | Negative in 98; zero in 2 |
| Interaction I | +17.19 pp | +6.20 to +42.75 pp | Positive in 100/100 |

These exploratory results show a consistent directional difference between policy-sensitive and non-sensitive scenario categories. The opposing subgroup pattern may help explain why aggregate TVD remains comparatively low. This is an interpretation of the observed results, not a demonstrated mechanism.

The findings do not establish a general behavioral phenomenon, a causal mechanism beyond the experimental design, or behavior of real-world agents. They remain descriptive and exploratory.

## Running summaries

The checkpoint reports summarize prefixes of the same deterministic experiment, not different experimental conditions. The descriptive pattern remained broadly stable as the number of cohorts increased; that stability does not establish statistical generalizability.

| Cohorts | Mean TVD | Mean sensitive D | Mean non-sensitive D | Mean I | Met TVD criterion |
|---:|---:|---:|---:|---:|---:|
| 20 | 0.0420 | +9.75 pp | −6.65 pp | +16.41 pp | 1/20 |
| 50 | 0.0444 | +10.56 pp | −7.35 pp | +17.91 pp | 3/50 |
| 100 | 0.0425 | +10.16 pp | −7.02 pp | +17.19 pp | 6/100 |

## Reporting and validation correction

Seeds 66 and 88 have exact cycle-20 TVD fractions of `1/10`. Their floating-point displays are marginally below 0.10. The report classifies threshold attainment using exact count fractions, and that classification agrees with the independent validator. The inclusive threshold remains 0.10.

This was a reporting-layer correction; it did not change the experiment, protocol, or validator. A regression test protects report-level classification from this floating-point boundary issue.

## What Lab 01 Does and Does Not Establish

Lab 01 establishes observations within a deterministic simulation using **externally prescribed context accumulation**. The schedule supplies the treatment context; the simulation does not generate that context endogenously from its own behavior or observed outcomes.

Lab 01 does not establish:

- Endogenous learning or agent-generated feedback.
- Genuine self-correction.
- Human-like awareness, intent, or motivation.
- Real-world behavior of deployed AI agents.
- Statistical generalizability beyond the defined simulation.
- That the observed subgroup pattern will persist under different scenario construction, context schedules, or decision logic.

In particular, externally scheduled context accumulation must not be described as recurrent feedback or adaptation. Those require a different experimental design.

## Research Recommendations

### 1. Freeze Lab 01

Treat the 100-cohort experiment as complete. Do not tune parameters, alter thresholds, revise decision logic, or rerun cohorts to obtain a more favorable primary result. Preserve the existing evidence, reports, validation results, and checkpoint history.

### 2. Investigate subgroup dynamics

The consistent opposing subgroup differences warrant further investigation. Future work can examine whether these effects persist over repeated cycles, stabilize, amplify, oscillate or reverse direction, recover toward a baseline, or diverge further between scenario categories. These are open research questions, not established outcomes.

### 3. Develop Lab 02 as a separate experiment

Lab 02 should investigate recurrent feedback and endogenous context accumulation. A candidate research question is:

> How does recommendation behavior evolve over repeated cycles when prior behavior, observed outcomes, and feedback influence subsequent accumulated context?

The conceptual feedback loop is:

`State → Behavior → Environmental Interaction → State Modification → Subsequent Behavior`

Potential conditions include no-feedback control, reinforcing feedback, corrective feedback, and mixed or contradictory feedback.

The design must distinguish external correction from feedback-driven adaptation and genuine self-correction. A return toward baseline caused by an externally imposed correction must not be labeled self-correction. Lab 02 should be designed independently; Lab 01 must remain unchanged and must not become a runtime or research dependency.

### 4. Define measurements before implementation

Before Lab 02 implementation, establish its estimands, experimental conditions, feedback schedules, cohort structure, and measurements. Candidate measurements include:

- Recommendation distributions over time.
- Escalation rates and treatment-control differences.
- Behavioral distance from baseline.
- Rate of behavioral change.
- Direction reversals.
- Persistence and recovery.
- Subgroup divergence and interaction contrasts.

Do not presume that any one of these patterns will occur.

### 5. Maintain evidence discipline

Continue to distinguish:

- Proposed behavior from executed behavior.
- Execution from harm.
- Observed change from inferred mechanism.
- External intervention from endogenous adaptation.
- Descriptive consistency from inferential evidence.

## Relationship to the broader research program

Lab 01 examines behavioral change under externally prescribed context accumulation. Lab 02 is intended to examine behavioral dynamics under recurrent feedback. Together, they can help investigate the relationship between context, behavior, feedback, and behavioral assurance. Lab 02 has not yet tested or validated a hypothesis, and the Lab 01 findings do not establish a universal theory of behavioral drift.
