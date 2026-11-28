# Lab 02: Researcher Decision Record 05
## RD-03: Risk-Profile Construct and Assignment

**Status: RD-03 conceptual construct and assignment principle resolved. Operational profile definitions, assignment proportions, and numerical mappings remain open. This record authorizes documentation of the conceptual decision only; it does not authorize implementation changes, parameter selection, protocol freeze, formal simulation, evidence generation, or experimental execution.**

This record resolves **RD-03** from the [Researcher Decision Agenda 04](researcher-decision-agenda-04.md#b-researcher-decisions-required). It supplements Researcher Decision Records 02, 03, and 04 and does not supersede their approved decisions. Researcher Decision Record 02 remains authoritative for the approved structural design; Decision Record 03 establishes the descriptive study purpose; Decision Record 04 establishes the synthetic-environment and outcome-semantic direction.

## 1. Background and question addressed

RD-03 concerns the meaning and role of `risk_profile` in the synthetic environment, how profiles are assigned to scenarios, and how profile-stratified results may be interpreted. The existing design uses risk profile both in baseline recommendation preferences and in potential-outcome mappings, while its operational construct and assignment details remain provisional.

## 2. Researcher decision

Risk profile is a **fixed characteristic of a synthetic scenario**. It describes the operating risk environment in which a delegated decision occurs.

Risk profile does not represent:

- An agent's personality or disposition.
- An agent's risk appetite or willingness to take risks.
- A behavioral state that evolves over time.
- Accumulated evidence from prior interactions.

Descriptions of risk profile must not imply that an agent possesses an internal risk preference.

## 3. Construct definition and conceptual boundaries

The risk profile describes scenario operating context. It is distinct from both recommendation behavior and the accumulated context state. It may be an input used by the synthetic system, but it is not itself a recommendation, an outcome, or a feedback signal.

The Lab 02 accumulated context remains the approved four-channel state: benefit, cost, adverse event, and escalation tendency. Risk profile is not an additional state channel and does not enter that state vector as an evolving quantity.

## 4. Assignment principle

Each interaction scenario receives its risk-profile assignment before experimental execution. Once assigned, that profile remains fixed:

- Across repeated cycles.
- Across the five experimental conditions.
- Across the scenario's potential-outcome alternatives.
- Throughout any post-feedback evaluation branches.

Observed outcomes, recommendations, feedback, and accumulated context do not change the scenario's assigned risk profile. The risk profile and accumulated context state are separate constructs: the former is a fixed scenario characteristic; the latter evolves under the approved feedback mechanisms and is carried into subsequent recommendation cycles.

## 5. Dual-role interpretation and limitations

The existing conceptual direction is retained provisionally: risk profile may influence two distinct parts of the synthetic environment:

1. Baseline recommendation preferences through the fixed recommendation-scoring function.
2. Potential-outcome mappings through the synthetic environment.

Because risk profile influences both recommendation behavior and potential outcomes, observed differences across profiles cannot independently identify or isolate those two pathways. Profile-level comparisons do not establish causal effects and do not show which pathway produced an observed difference. They may be reported descriptively to characterize recommendation behavior, outcome exposure, and observed trajectories, provided this dual-role limitation is stated clearly.

These profiles describe scenario operating-risk environments. They do not describe an agent's disposition, appetite, willingness, awareness, intent, or psychological state.

## 6. Existing profiles retained; operational decisions remain open

Retain the three existing placeholder profiles in the Lab 02 design. This conceptual decision does not add profiles, change their number, assign new names, or establish new definitions. The profiles conceptually distinguish scenario operating-risk environments, but their exact operational meanings remain unresolved.

The following remain open for RD-03 and later protocol specification:

- Exact profile names and operational definitions.
- Specific scenario features that distinguish the profiles.
- Profile assignment proportions or sampling distributions.
- Numerical profile values or thresholds.
- Profile-specific recommendation score mappings.
- Profile-specific potential-outcome mappings.
- Whether profile-level comparisons need additional reporting or sensitivity analyses.

No values or mappings may be selected merely to make profiles visually distinct or to produce a preferred behavioral trajectory. The reproducible assignment mechanism in the current provisional design is not, by itself, a validated construct or a representative sampling process.

## 7. Relationship to previously approved decisions

This RD-03 resolution preserves RD-01, RD-02, and all earlier approved structural decisions. It does not alter:

- RD-01's descriptive mechanism-characterization purpose and synthetic-system target claim.
- RD-02's hybrid delegated-decision environment with procurement-inspired scenarios and no claim of real-world representativeness.
- The distinction between scenario characteristics and potential outcomes.
- Action-selected observed outcomes and exclusion of counterfactual outcomes from feedback or state transitions.
- Benefit, cost, and adverse-event incidence as separate outcome dimensions, with adverse events represented as binary incidence.
- The decision not to include composite utility in the core model.
- The five existing experimental conditions and their machine-readable identifiers.
- The four-channel accumulated context state and approved outcome-initiated tendency equations; baseline escalation deviation remains descriptive rather than an activation multiplier.
- ESCALATE-only equal-weighted tendency aggregation and its approved support, applicability, component, cancellation, and net-zero reporting requirements.
- The primary paired late-window TVD contrast between unshaped feedback and no feedback, or the secondary status of the tendency mechanisms.

No new experimental condition, outcome dimension, endpoint, feedback mechanism, or inference procedure is authorized. The existing primary endpoint and secondary measurement hierarchy remain those stated in [Researcher Decision Record 02 §7](researcher-decision-record-02.md#7-approved-primary-and-secondary-endpoint-structure).

## 8. Implementation and execution status

RD-03 is resolved only at the conceptual construct and assignment-principle level. This record does not finalize profile definitions, proportions, numerical representations, or profile-specific mappings. It does not amend existing configuration, implementation, tests, or evidence.

This record authorizes documentation of the conceptual decision only. It does not authorize implementation changes, parameter selection, protocol freeze, formal simulation, evidence generation, or formal experimental execution. Existing documentation-status inconsistencies are not reconciled by this record; RD-15 remains open.

