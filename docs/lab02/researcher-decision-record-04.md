# Lab 02: Researcher Decision Record 04
## RD-02: Synthetic Environment and Outcome Semantics

**Status: RD-02 conceptual direction resolved. Operational definitions and numerical parameters remain provisional. This record authorizes documentation of the conceptual decision only; it does not authorize implementation changes, parameter selection, protocol freeze, formal simulation, evidence generation, or experimental execution.**

This record resolves **RD-02** from the [Researcher Decision Agenda 04](researcher-decision-agenda-04.md#b-researcher-decisions-required). It supplements Researcher Decision Records 02 and 03 and does not supersede their approved decisions. Researcher Decision Record 02 remains authoritative for Lab 02's approved structural design; Researcher Decision Record 03 establishes the descriptive study purpose and target-claim boundary.

## 1. Background and question addressed

RD-02 asked what kind of synthetic environment Lab 02 is intended to characterize and how scenario characteristics, potential outcomes, and observed outcomes should be interpreted. The decision also addresses whether benefit, cost, and adverse-event incidence should be collapsed into a composite utility score.

The approved study purpose is descriptive mechanism characterization of a defined synthetic system. Lab 02 is not designed as a confirmatory hypothesis test and makes no claim that its environment represents deployed AI agents, procurement populations, organizations, institutions, or operational systems. See [Researcher Decision Record 03 §§1, 4](researcher-decision-record-03.md#1-research-purpose).

## 2. Researcher decision

### 2.1 Hybrid synthetic environment

Lab 02 will use a **hybrid synthetic environment** consisting of:

- A general delegated-decision architecture.
- Procurement-inspired scenarios that provide concrete, interpretable examples for that architecture.

The procurement inspiration supplies context for examples; it does not establish that the synthetic environment represents actual procurement systems, organizations, institutions, or operational populations. The direct claim remains limited to the behavior of the defined synthetic system under its specified conditions.

### 2.2 Scenario characteristics, potential outcomes, and observed outcomes

Scenario characteristics are distinct from potential outcomes. For each interaction scenario, potential outcomes are precomputed for every available recommendation/action alternative. The fixed recommendation function selects an action; that selection determines which corresponding potential outcome becomes the observed outcome for that cycle.

Only the observed outcome linked to the selected recommendation may enter that cycle's feedback mechanism. Counterfactual potential outcomes remain available for analysis and independent validation, but must not influence feedback or context-state transitions. This preserves the approved selected-outcome feedback sequence and does not imply that the recommendation caused the selected outcome.

Scenario characteristics and outcome mappings must be deterministic and reproducible under the eventual frozen protocol. This is a requirement for a future frozen configuration, not approval of the current placeholder features, mappings, or numerical values.

### 2.3 Distinct outcome dimensions

Benefit, cost, and adverse-event incidence remain distinct observable outcome dimensions. They are not interchangeable and must not be silently collapsed into a single value.

Adverse events remain binary incidence indicators in Lab 02. The indicator records whether an adverse event occurred; it does not represent severity, magnitude, or downstream consequences.

### 2.4 Composite utility

No composite utility score will be introduced into the Lab 02 core model:

- Benefit, cost, and adverse-event incidence remain separately observable dimensions.
- No composite score may influence recommendation scoring, feedback aggregation, context transitions, or the primary endpoint.
- No weights may be introduced that implicitly encode a net-benefit or net-risk preference.
- A separately derived analytical measure may be considered in future work only if it demonstrates genuine interpretive value, has a defensible and transparent construction, and includes appropriate sensitivity analysis.
- Any such derived measure requires separate researcher authorization and must be clearly identified as an analytical view, not an observed outcome or part of the behavioral mechanism.

This record adds no composite field, formula, or parameter to the simulation.

## 3. Risk-profile interpretation

The provisional conceptual direction is that `risk_profile` may retain its dual role:

- It may influence baseline recommendation preferences.
- It may also influence potential-outcome mappings.

When a characteristic influences both recommendation behavior and outcome generation, observed differences cannot independently isolate those two pathways. This dual role is therefore an explicit interpretive limitation, not a basis for attributing an observed difference to either pathway alone.

This decision does not resolve the operational definition, number, assignment, or numerical representation of risk profiles. Those decisions remain under RD-03. The current placeholder profile labels and assignment must not be treated as approved or validated constructs.

## 4. Rationale

The hybrid framing keeps the model general enough to describe a delegated decision process while using procurement-inspired examples to make its scenarios legible. Keeping the modeled environment explicitly synthetic limits claims to what the deterministic system actually represents and avoids implying empirical validation that has not been established.

Separating characteristics, action-specific potential outcomes, and selected observed outcomes makes the feedback input auditable: a reviewer can see which action was selected, which outcome row became observed, and which counterfactual rows were excluded from feedback. Keeping benefit, cost, and adverse-event incidence distinct also avoids embedding an unapproved value judgment about how those dimensions should trade off.

## 5. Interpretive limitations

- The procurement-inspired scenarios are examples inside a synthetic delegated-decision environment, not evidence about real procurement operations.
- Deterministic potential-outcome mappings support repeatability and reconstruction but do not, by themselves, establish empirical realism or representative sampling.
- Only the selected recommendation's outcome is observed by the feedback mechanism. Feedback is recommendation-conditioned; the observed association does not show that the recommendation caused the outcome.
- Counterfactual outcomes may support analysis and validation but cannot enter feedback or state transitions.
- Binary adverse-event incidence does not capture severity or downstream consequences.
- A dual-role risk profile can affect both recommendation behavior and outcome generation. Observed profile differences therefore do not isolate either pathway.
- No composite utility is defined, so the Lab 02 core does not rank outcomes by net benefit, net risk, or overall desirability.
- Broader generalization requires separate evidence and an independently justified relationship between the modeled mechanisms and the external phenomenon.

## 6. Relationship to previously approved decisions

This RD-02 decision preserves Researcher Decision Record 02 and the RD-01 resolution in Researcher Decision Record 03. In particular, it does not change:

- The five existing conditions or their machine-readable identifiers.
- The four-channel context state.
- The approved outcome-initiated tendency equations; baseline escalation deviation remains descriptive and is not an activation multiplier.
- ESCALATE-only tendency eligibility and equal-weighted positive standardized benefit/adverse-event evidence.
- The deliberate exclusion of cost from the three tendency mechanisms while retaining cost in unshaped outcome feedback.
- The support, applicability, separate-component, cancellation, and net-zero reporting requirements.
- The sole primary endpoint: the paired late-window TVD contrast between unshaped feedback and no feedback.
- The secondary status of the three tendency mechanisms and other approved descriptive measurements.
- The absence of any new endpoint, inference procedure, or experimental condition.

The study remains descriptive mechanism characterization as defined in [Researcher Decision Record 03](researcher-decision-record-03.md). This record does not alter the approved design to obtain any particular behavioral trajectory.

## 7. Decisions that remain open

This record resolves only the **conceptual direction of RD-02**. It does not select or infer the following decisions:

- Exact synthetic scenario features and their mappings.
- Outcome-generation rules and numerical ranges.
- Risk-profile construct, operational definition, and assignment (**RD-03**).
- Policy-sensitivity feature treatment (**RD-04**).
- Standardization references and scales.
- Feedback weights and sensitivity-analysis design.
- State bounds and clipping specifications.
- Recommendation score coefficients and tie-breaking details.
- Cohort composition, size, and seed strategy.
- Cycle horizon and evaluation schedule.
- Late-window definition.
- Meaningful-change criteria and falsifiability thresholds.
- Replication and inference strategy. The approved study purpose is descriptive; any proposed inferential claim would require a separate researcher decision, including its estimand and uncertainty method, before data generation.
- Post-feedback decay parameters and duration.
- Final evidence and reporting schema.
- Protocol freeze and formal execution authorization.

These remain open under RD-03 through RD-16 as applicable. None is resolved by implication here.

## 8. Implementation and execution status

RD-02 is resolved at the conceptual level only. The approved five-condition structure, feedback equations, endpoint hierarchy, and prior researcher decisions remain unchanged. The repository's numerical values and operational environment remain provisional; this record does not approve or alter them.

This record authorizes **documentation of the conceptual decision only**. It does not authorize implementation changes, configuration changes, parameter selection, test changes, protocol freeze, formal simulation, evidence generation, or formal experimental execution. Any future analytical measure derived from the separate outcome dimensions requires separate researcher authorization. Existing documentation-status inconsistencies remain outside this record and are not silently reconciled here.

