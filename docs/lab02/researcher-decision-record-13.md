# Lab 02: Researcher Decision Record 13
## Approval of Bounded Sensitivity Analysis Design

**Status:** Researcher decision recorded on 2026-11-28. The bounded sensitivity analysis design is approved as specified below. This record approves the design only; it does not authorize implementation or execution.

This decision approves [Bounded Sensitivity Analysis Design Proposal 01](bounded-sensitivity-analysis-design-proposal-01.md), informed by [Bounded Sensitivity Analysis Researcher Review 01](bounded-sensitivity-analysis-researcher-review-01.md). The proposal SHA-256 is `9177bc7d18160a38ae27f453a5f594255aee680101695a2adbd79452d43b151c`. The review SHA-256 is `1960c78d616f8d3e4f588c51507fb5cf5ef4b0ecb5205d673bff2abd1296a730`. This record supplements and preserves Researcher Decision Records 02–12, Proposal 13, and all other approved Lab 02 decisions.

## 1. Approved configuration screen

Approve the following 11-configuration screen, with `S00-NOMINAL` as the reference:

| Configuration | Approved setting |
|---|---|
| `S00-NOMINAL` | Unshaped benefit, cost, adverse-event, and corrective weights all `1/4`. |
| `S01-B-LOW` | Unshaped benefit weight `3/16`; all other weights nominal. |
| `S02-B-HIGH` | Unshaped benefit weight `5/16`; all other weights nominal. |
| `S03-C-LOW` | Unshaped cost weight `3/16`; all other weights nominal. |
| `S04-C-HIGH` | Unshaped cost weight `5/16`; all other weights nominal. |
| `S05-A-LOW` | Unshaped adverse-event weight `3/16`; all other weights nominal. |
| `S06-A-HIGH` | Unshaped adverse-event weight `5/16`; all other weights nominal. |
| `S07-WC-LOW` | Corrective tendency weight `3/16`; all other weights nominal. |
| `S08-WC-HIGH` | Corrective tendency weight `5/16`; all other weights nominal. |
| `S09-JOINT-LOW` | Unshaped benefit, cost, and adverse-event weights all `3/16`; corrective weight remains `1/4`. |
| `S10-JOINT-HIGH` | Unshaped benefit, cost, and adverse-event weights all `5/16`; corrective weight remains `1/4`. |

Approve the common exact arithmetic bracket `{3/16, 1/4, 5/16}` for the unshaped benefit, cost, adverse-event, and corrective weights. These are bounded analyst-selected perturbation values around RDR12's nominal `1/4`; they are not empirically calibrated ranges or real-world plausible-value claims. The reinforcing weight `w_r` remains fixed at its nominal recorded value and excluded as a sensitivity factor. Under Proposal 13 and RDR11, `q_b(t)=0`; therefore its update remains zero regardless of `w_r`.

All other configuration fields remain invariant across this design: authority, recommendation logic, scenario and outcome definitions, standardization, state bounds, feedback equations and eligibility, conditions, schedule, endpoint, and post-feedback branches. Each configuration changes only its explicitly listed weight field or fields.

## 2. Approved seed and pairing strategy

Approve exactly one fixed seed block, **seed `0`**, for all 11 configurations. Preserve identical scenario IDs and ordering, interaction cohort, held-out cohort, and potential-outcome lookup across all configurations. Compare each nonnominal configuration directly with `S00-NOMINAL` using these paired inputs.

The 11 configuration-by-seed blocks and their 55 condition trajectories are not independent replications. The fixed generator rotates the same six cells; with the specified cohort sizes and within-cell outcome lookup, additional seeds would not constitute distinct within-cell assignment variation. Do not report these blocks or condition trajectories as independent samples or use them to make population-level claims.

## 3. Approved interpretation and analysis limits

This is a bounded descriptive robustness screen for the specified synthetic system and fixed cohort. It is not a factorial analysis, statistical sample, estimate of a parameter distribution, or population-level robustness assessment. The two same-direction joint checks describe bundled responses; they do not estimate factorial interactions. Any departure from additive expectation may reflect shared scoring thresholds, selected outcomes, and feedback eligibility as well as joint parameter movement.

Equal percentage perturbations do not imply equal behavioral impact. In particular, corrective feedback can change ESCALATE eligibility discontinuously. Report boundary timing separately from the smooth numerical transition magnitudes. Conditional ESCALATE outcomes do not establish that the recommendation caused those outcomes.

Static calculations in the proposal and review are analytical findings, not experimental results. Do not report clipping, trajectory outcomes, or endpoint changes as observed findings until separately authorized execution has occurred and the resulting evidence has passed independent validation. Do not select or recommend a preferred parameterization from sensitivity results; preserve null, unfavorable, or unexpected results. Do not add a universal materiality threshold, optimize parameters, or tune settings in response to observed results.

Preserve the existing primary endpoint and all previously approved research-design decisions. This record adds no condition, outcome, mechanism, endpoint, inference procedure, or research question.

## 4. Reporting, reproducibility, and validation requirements

Approve the paired comparisons, reporting requirements, reproducibility requirements, and independent-validator requirements in §§8–9 of the review. For each configuration, retain and report the unchanged primary endpoint by condition and the paired difference from nominal; exact parameter values; cycle-level recommendation distributions and subgroup denominators; state and clipping records; feedback support, denominators, and component contributions; boundary timing; and post-feedback branch results separately from active-cycle primary outcomes.

Record the exact seed, ordered cohort membership, implementation/rule versions, nominal configuration, perturbation identifier and exact changed fields, unchanged fields, fingerprints, expected record counts, output checksums, and validation status. Preserve each completed run under a distinct run identifier; reset behavior must not overwrite completed evidence.

The independent validator must independently reconstruct and validate each approved configuration, verify that only the declared weight fields differ, reconstruct cohorts and outcomes, and independently check scores, selected outcomes, feedback, states, branches, metrics, record counts, and checksums. It must reject undeclared configuration changes and must not reuse production decision or simulation calculations as its reference path. Checksums detect inconsistency or modification; they do not establish authorship or cryptographic immutability.

## 5. Authorization boundary

Approval of this sensitivity design does **not** authorize any implementation or execution activity. Separate explicit authorization remains required for:

- Implementing the exact 10-configuration perturbation allowlist in addition to the nominal configuration.
- Updating the independent validator to independently reconstruct and validate all approved configurations.
- Running tests or sensitivity configurations.
- Generating formal sensitivity evidence.
- Freezing the Lab 02 protocol.
- Executing the formal Lab 02 experiment.

No parameter optimization, result-driven tuning, protocol freeze, or formal experiment is authorized by this record. Each activity remains subject to its applicable separate approval.

## 6. Decision statement

**Decision: Approved.** The researcher approves the 11-configuration screen, common exact bracket, single fixed seed `0`, paired design, reporting and reproducibility requirements, independent-validation requirements, and interpretation limits recorded above and in the cited proposal/review. This approval resolves the bounded sensitivity design decision only.

Only this decision record is created for the present task. No implementation, configuration, test, prior decision record, proposal, review, or evidence was modified. No tests, simulations, sensitivity runs, formal experiment, evidence generation, or protocol freeze occurred. Nothing is staged, committed, pushed, or published.
