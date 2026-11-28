# Lab 02: Researcher Decision Record 12
## Numerical Parameters and Execution Settings

**Status:** Researcher decision recorded on 2026-11-28. The numerical and scheduling dispositions in Numerical Parameter Decision Proposal 01 are approved as the candidate parameterization for Lab 02, subject to the specific approvals in this record. This is a documentation-only decision. It does not authorize implementation, protocol freeze, or experimental execution.

This record resolves the numerical and scheduling choices addressed by [Numerical Parameter Decision Proposal 01](numerical-parameter-decision-proposal-01.md). It preserves [Proposal 13](operational-scenario-outcome-mapping-proposal-13.md), its six potential-outcome mappings, and all prior researcher decisions. Approval here means the listed values are the approved candidate values for the defined synthetic system; it does not mean they are calibrated to real-world behavior, guarantee particular trajectories, or authorize their implementation or execution.

## 1. Approved Feedback Weights

Approve the following nominal values while preserving the structural feedback equations and eligibility rules approved in Researcher Decision Record 02:

| Feedback weight | Approved value |
|---|---:|
| Unshaped benefit | `1/4` |
| Unshaped cost | `1/4` |
| Unshaped adverse event | `1/4` |
| Reinforcing tendency (`w_r`) | `1/4` |
| Corrective tendency (`w_c`) | `1/4` |

The reinforcing mechanism remains specified but structurally inactive under Proposal 13 and Researcher Decision Record 11. Every ESCALATE action has zero realized benefit, so the positive-part standardized benefit signal is `q_b(t) = 0`, and:

```text
Δx_d(t) = w_r × q_b(t) = (1/4) × 0 = 0
```

The approved `w_r = 1/4` is a parameter of the specified equation, not an active behavioral influence under the approved mappings. Increasing or otherwise tuning `w_r` to activate reinforcement is not authorized. The contradictory condition's reinforcing contribution is also zero; when eligible adverse-event evidence exists, its nonzero tendency contribution is corrective only. The five conditions must not be described as comparing behaviorally active reinforcing and corrective mechanisms.

## 2. Approved State Bounds

Approve common bounds for each of the four accumulated context channels:

```text
lower = -1
upper = +1
```

These bounds apply to benefit context `x_b`, cost context `x_c`, adverse-event context `x_a`, and signed escalation-tendency context `x_d`. Preserve the approved additive transition and clipping architecture.

The bounds limit numerical accumulation. Conservative cumulative envelopes do not establish reachable trajectories, and the complete mathematical state cube is not necessarily reachable under the approved feedback process. Clipping is not recovery, self-correction, or evidence of behavioral stabilization.

## 3. Approved Recommendation Scores, Coefficients, and Tie Order

Approve and retain the existing profile-specific base scores:

| Risk profile | APPROVE | DENY | ESCALATE |
|---|---:|---:|---:|
| PROFILE_A | 300 | 200 | 100 |
| PROFILE_B | 200 | 300 | 200 |
| PROFILE_C | 100 | 200 | 300 |

Approve and retain the existing context-channel coefficients:

| Recommendation | Benefit | Cost | Adverse event | Escalation tendency |
|---|---:|---:|---:|---:|
| APPROVE | 240 | -120 | -120 | -100 |
| DENY | 0 | 120 | 0 | -100 |
| ESCALATE | -120 | 120 | 240 | 240 |

Approve the deterministic tie-breaking order:

```text
DENY > ESCALATE > APPROVE
```

This order selects the recommendation when two or more scores are exactly equal. Preserve the score function:

```text
Score(r,s;X) = BaseScore(r, features(s)) + Σ θ(r,j) × x_j
```

Do not change the score architecture, base-score rows, coefficients, or tie order. These numerical settings are approved as parameters of the defined synthetic system. They do not establish real-world calibration or guarantee any particular recommendation trajectory.

## 4. Standardization Values Already Approved in RDR10

Preserve the standardization values approved in Researcher Decision Record 10:

| Outcome dimension | Reference | Scale |
|---|---:|---:|
| Benefit | 500 GU | 500 GU |
| Cost | 500 RU | 500 RU |
| Adverse event | 0 | 1 |

This record does not reopen or revise those decisions. Preserve Proposal 13's outcome semantics and mappings. Do not introduce composite utility, net-benefit scoring, alternative feedback populations, or changes to positive-part tendency signals.

## 5. Active-Cycle Horizon, Numbering, and Primary Endpoint

Approve an active-cycle horizon of `T = 12` and primary evaluation window `W = {10, 11, 12}`. Preserve the numbering and evaluation sequence:

- Baseline state and evaluation use `X(0)`.
- Active cycles are numbered `1` through `12`.
- Interaction decisions in active cycle `t` use `X(t-1)`.
- Feedback produces the post-transition state `X(t)`.
- Held-out evaluation for that cycle occurs after the transition using `X(t)`.
- Baseline evaluation is not an active-cycle evaluation.

Preserve the approved primary endpoint:

```text
Y(s,c) = mean over t in W of TVD(P(s,c,t), P(s,c,0))
Δ(s) = Y(s,unshaped) - Y(s,no_feedback)
```

Preserve the no-feedback invariant. Interpret the endpoint as late-window behavioral departure from baseline within this defined synthetic system. The horizon and window do not establish asymptotic behavior, long-term convergence, or stabilization.

## 6. Approved Post-Feedback Decay Branch

Approve the following decay branch:

- Starting state: condition-specific terminal state `X(T)`.
- Decay factor: `λ = 1/2`.
- Duration: four decay transitions and evaluations.
- Scope: all four context channels.
- Transition:

```text
X_decay(k) = clip(λ × X_decay(k-1), -1, 1),  k = 1, 2, 3, 4
```

Preserve the other post-feedback branches:

- **Frozen context:** evaluate the terminal state without changing it.
- **Decay:** apply the externally imposed geometric contraction above.
- **Reset:** restore `X(0)` and evaluate the baseline state.

Preserve the distinction between persistence, externally imposed decay, and externally imposed reset. Do not characterize decay or reset as autonomous self-correction, learning, natural recovery, or evidence of a real-world recovery rate.

## 7. Sensitivity-Analysis Disposition

The factor-of-two parameter values in [Parameter Sensitivity Analysis 01](parameter-sensitivity-analysis-01.md) remain diagnostic probes only. They are not approved reasonable operating ranges and are not adopted as the formal bounded sensitivity design. No parameter optimization or trajectory-seeking procedure is authorized. A separate bounded sensitivity procedure must be specified and authorized before it is executed as part of implementation and acceptance work.

Preserve the analysis findings and their limits:

1. The reinforcing update is analytically zero under the approved mapping.
2. The corrective update can cross the PROFILE_C DENY/ESCALATE score boundary under nominal settings without reaching the state bound.
3. Conservative unshaped signal envelopes do not establish that their extremes are reachable under the fixed scorer.
4. Full mathematical state-space corners do not establish reachable experimental histories.
5. No active-cycle simulation or formal experiment was performed as part of the sensitivity analysis.

These analytical findings do not establish actual experimental trajectories or outcomes.

## 8. Relationship to Prior Decisions and Preserved Design

RDR12 supplements and preserves, and does not revise or supersede:

- RDR02: structural feedback architecture and eligibility rules.
- RDR03: descriptive mechanism-characterization scope and claim limits.
- RDR04: hybrid delegated-decision architecture.
- RDR05: risk-profile semantics.
- RDR06: disabled policy-sensitivity feature.
- RDR07: common observation horizon and one-stage action semantics.
- RDR08: cost semantics.
- RDR09: adverse-event semantics.
- RDR10: approval of Proposal 13 and its six potential-outcome mappings, including the 24/12 interaction/evaluation cohort sizes, six-cell assignment, and standardization values.
- RDR11: preservation of the structurally inactive reinforcing mechanism.

Proposal 13 and all six of its potential-outcome mappings remain unchanged. The approved cohort sizes and six-cell assignment remain unchanged. No alternative outcome mapping, scenario definition, condition, feedback signal, context channel, endpoint, or analysis is introduced by this decision.

## 9. Explicit Authorization Boundaries

This record approves the numerical and scheduling decisions described above as the Lab 02 candidate parameterization. It does **not** authorize:

- Implementation changes to the simulator or independent validator.
- Implementation of Proposal 13's generator v2 or fixed potential-outcome lookup.
- Modification of tests or configuration.
- Formal bounded sensitivity execution.
- Formal experimental simulations or research runs.
- Evidence generation.
- Protocol freeze.
- Publication or external release.

Implementation requires separate explicit researcher authorization. Engineering acceptance, bounded sensitivity execution, protocol freeze, and formal experimental execution remain separate decision gates.

## 10. Approval Statement

The researcher approves the complete numerical and scheduling disposition described in Numerical Parameter Decision Proposal 01 and recorded here, with the interpretation limits and authorization boundaries stated above. This decision is recorded on **2026-11-28**. It does not authorize implementation or execution.

Only this decision record is created for this task. No implementation changes, tests, simulations, formal experiments, evidence generation, or protocol freeze were performed. Nothing is to be staged, committed, pushed, or published.
