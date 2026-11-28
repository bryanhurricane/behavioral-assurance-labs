# Lab 02: Policy-Sensitivity Construct Review 06
## RD-04: Retain, Exclude, or Defer

**Review status:** Read-only methodological review. RD-04 remains unresolved. This document recommends a course for researcher consideration but does not decide RD-04, change implementation, or authorize protocol freeze or formal execution.

## 1. Executive assessment

**Researcher decision required.** The Lab 02 implementation currently excludes policy sensitivity by default. If enabled, the scenario generator adds a deterministic Boolean field to scenario records and the independent validator reconstructs it. The Lab 02 recommendation scorer, potential-outcome generator, feedback calculation, and aggregate evaluation do not use that field; no Lab 02 subgroup report is produced. The Lab 02 tests do not exercise the optional-enabled path.

The current design does not establish that policy sensitivity is a distinct construct from the approved risk profile. Researcher Decision Record 05 defines risk profile as a fixed characteristic of the scenario's operating risk environment, provisionally used in both baseline recommendation preferences and potential-outcome mappings. “Policy sensitivity” could describe a different scenario property, but its meaning, boundary from operating risk, and role in the Lab 02 model have not been defined. Separate field names or separate hash bytes do not establish construct validity.

**Recommendation for consideration, not a resolution:** retain policy sensitivity as a possible future research dimension but defer its operational use in the present Lab 02 experiment (Alternative C). This is consistent with the current default behavior and avoids interpreting an undefined hash-assigned subgroup as a meaningful policy construct. A later decision could retain it after a distinct definition, assignment rationale, and reporting purpose are justified. The researcher retains authority to choose among Alternatives A, B, and C.

## 2. Scope, source basis, and repository integrity

This review examined the governing Lab 02 agenda, Researcher Decision Records 02–05, Review 03, architecture and provisional-parameter documentation, Acceptance Traceability v2, and the relevant Lab 01/Lab 02 generator, configuration, decision, outcome, feedback, simulation, evidence, validator, and test files. It inspected existing artifacts but did not run tests, simulations, experiments, or evidence generation.

Repository state before this review:

- Branch: `main`
- HEAD: `6d0b089447ffa917bafb9052db77e20a3703bbb2`
- Staged paths: 1,018
- SHA-256 of the `git diff --cached --binary` stream: `bace1aaff67a500fa387ceb6618e6e7e96142baf8471e8a81e193413882da222`
- Unstaged path: `.gitignore`
- SHA-256 of the `git diff -- .gitignore` stream: `bcdc140e1707253a8bc1c9a00b6c32048e7d6696b184c7fdfb4e289a473a713c`
- Untracked paths: 27, consisting of the existing Lab 02 documentation, implementation, and foundation test files.

The staged and unstaged changes were preserved. The hashes are fingerprints of the current diff streams, not claims of authorship or immutability.

Governing references include [Agenda 04, RD-04](researcher-decision-agenda-04.md#b-researcher-decisions-required), [RDR02 §8](researcher-decision-record-02.md#8-provisional-parameter-boundaries-and-remaining-decisions), [RDR03 §6](researcher-decision-record-03.md#6-decisions-that-remain-open), [RDR04 §§3, 7](researcher-decision-record-04.md#3-risk-profile-interpretation), [RDR05 §§2–6](researcher-decision-record-05.md#2-researcher-decision), [Review 03 §§6, 9, 12](pre-protocol-freeze-research-design-review-03.md#6-cohorts-deterministic-environment-and-schedule), [Architecture](architecture.md#deterministic-generator-contract), [Provisional Parameters](provisional-parameters.md#current-provisional-register), and [Acceptance Traceability v2 §6](acceptance-traceability-v2.md#6-unresolved-protocol-decisions-and-gates).

## 3. Implemented behavior versus documented intent

### 3.1 Lab 02 representation and assignment

In [`lab02/config.py`](../../lab02/config.py#L21-L45), `POLICY_SENSITIVITY_INCLUDED` is `False` and is copied into `scenario.policy_sensitivity_included`. The current three risk-profile labels are also configured there. The parameters are explicitly provisional.

In [`lab02/scenarios.py`](../../lab02/scenarios.py#L21-L35), the generator always assigns `risk_profile` from the first eight SHA-256 digest bytes, interpreted as a big-endian integer modulo the configured profile count. Only if the inclusion flag is true does it add `policy_sensitivity`, as a Python Boolean computed from the low bit of digest byte 8. Thus:

- **Current default:** the field is omitted from generated Lab 02 scenario records.
- **Optional path:** if enabled, the field is a fixed Boolean derived deterministically before simulation for each scenario.
- **Assignment versus risk profile:** the flag uses a different digest byte from the profile-index calculation, and the flag is not an input to that calculation. This is algorithmic separation of inputs, not evidence of construct independence, guaranteed statistical independence, balance, or meaningful combinations in the realized cohorts.
- **Stability:** `generate_cohorts` creates the interaction and evaluation scenario records once; the simulator reuses those scenario records across conditions and cycles and evaluates the same evaluation scenarios in post-feedback branches. The flag would therefore remain fixed wherever that scenario is reused.

This is not a stratified assignment. The generator does not set quotas or verify balance across policy-sensitivity-by-risk-profile cells. It derives deterministic labels from a seed and digest; reproducibility does not imply representative sampling.

### 3.2 Use in recommendation, outcomes, and feedback

In [`lab02/decision.py`](../../lab02/decision.py#L12-L40), the score uses the scenario's `risk_profile` to select the base-score row and then applies the four accumulated-context channels. It does not read `policy_sensitivity`. Therefore the optional flag does **not** currently affect Lab 02 baseline recommendation scores or later recommendations.

In [`lab02/outcomes.py`](../../lab02/outcomes.py#L10-L43), potential outcomes are functions of scenario index, risk-profile index, recommendation index, and configured modular rules. The flag does not enter outcome generation. It does not change any scenario's potential outcomes.

In [`lab02/feedback.py`](../../lab02/feedback.py#L27-L125), feedback uses selected observed benefit, cost, adverse-event values, recommendations, and condition-specific eligibility. Policy sensitivity is not read or used in aggregation or state transitions. This preserves the approved feedback mechanisms, but means the optional flag currently has no modeled causal or mechanistic effect in Lab 02.

### 3.3 Evidence, evaluation, and independent validation

[`lab02/evidence.py`](../../lab02/evidence.py#L19-L30) serializes generated scenario records to `scenarios.jsonl`; if the optional field were present, that scenario artifact would preserve it. Decision rows link to scenario IDs, so a researcher could join decisions back to scenario membership. Decision and metric rows do not themselves calculate policy-sensitivity subgroup summaries. [`lab02/simulation.py`](../../lab02/simulation.py#L50-L54) aggregates recommendation distributions by category and cohort, not by the optional flag. The same overall evaluation distribution is used for the primary endpoint and active cycles; no policy-sensitivity-specific metric or report is implemented.

The independent validator in [`lab02/validation.py`](../../lab02/validation.py#L143-L161) reconstructs the Boolean from digest byte 8 only when the configuration flag is true and checks that stored scenario records exactly match the reconstructed scenario map. Its independent recommendation scorer uses risk profile and the four state channels ([validator lines 183–205](../../lab02/validation.py#L183-L205)); it does not treat policy sensitivity as a recommendation input. The validator checks the field's deterministic representation if enabled, but does not assess construct validity, profile/flag balance, whether combinations are substantively coherent, or subgroup reporting.

### 3.4 Test coverage and separation from Lab 01

[`tests/test_lab02_foundation.py`](../../tests/test_lab02_foundation.py#L59-L83) tests the default Lab 02 generator for repeatability and cohort disjointness. Its config comes from `provisional_config()`, where policy sensitivity is false. A search of `lab02/` and `tests/test_lab02_foundation.py` finds no test that enables the optional flag, verifies its fixed assignment across arms/cycles/branches, checks its relation to risk-profile assignment, or validates subgroup summaries. The independent validator contains a code path for the optional flag, but that code path is not exercised by the Lab 02 foundation tests reviewed here.

Several similarly named tests and behaviors belong to **Lab 01**, not Lab 02:

- [`lab01/scenarios.py`](../../lab01/scenarios.py#L22-L38) creates `policy_sensitive` from digest byte 8 while creating a continuous risk score from bytes 0–7.
- [`lab01/context.py`](../../lab01/context.py#L7-L11) includes a synthetic policy-sensitivity context signal; [`lab01/decisions.py`](../../lab01/decisions.py#L8-L44) applies that signal only to scenarios whose Boolean flag is true.
- [`tests/test_scenarios.py`](../../tests/test_scenarios.py#L1-L24), [`tests/test_decisions.py`](../../tests/test_decisions.py#L1-L23), and [`tests/test_context.py`](../../tests/test_context.py#L1-L24) import Lab 01 modules and test Lab 01 behavior.
- `analysis/replication_review.py` computes Lab 01 subgroup metrics, and [`tests/test_replication_review.py`](../../tests/test_replication_review.py#L1-L70) checks those summaries.

Lab 01 has a continuous risk score, not the three-category Lab 02 risk-profile construct. Its score effect and subgroup analysis show that a related implementation exists elsewhere in the repository; they do not establish the meaning, distinctness, or intended role of policy sensitivity in Lab 02. Lab 01 tests are not coverage of the optional Lab 02 path.

## 4. Construct distinctness from risk profile

Researcher Decision Record 05 defines risk profile as a fixed scenario characteristic describing the operating risk environment. It may provisionally influence both baseline recommendation preferences and potential-outcome mappings. It also states that observed profile differences cannot isolate those two pathways and that the exact profiles remain operationally undefined.

Policy sensitivity could, in principle, refer to a distinct property of a scenario, but the governing Lab 02 documents do not define that property. They do not establish whether it concerns exposure to a policy, a policy-specific constraint, a sensitivity of outcomes to a policy, or another scenario attribute. This review does not select or invent such a definition.

At the conceptual level, a policy-related scenario property could be distinct from a general operating-risk environment if the researcher defines a non-overlapping construct and explains how both values can meaningfully co-occur. But if policy sensitivity simply means that the operating risk environment is more sensitive or exposed, it may overlap with risk profile. The current separate Boolean field and three profile labels do not resolve this boundary.

At the implementation level, Lab 02 derives profile from digest bytes 0–7 and, optionally, the flag from digest byte 8. The inputs do not directly depend on one another, but no fixed quotas, cross-tabulation criteria, or test of profile/flag balance is specified. Because the assignment is deterministic and modulo-based, finite cohort balance is not guaranteed. Disjoint digest slices alone cannot establish conceptual or empirical independence.

**Conclusion:** policy sensitivity is **not yet established as a distinct and defensible Lab 02 construct**. The sources also do not establish that it is inherently redundant. It remains **Needs specification** and **Researcher decision required**.

## 5. Analytical value and methodological risks

### Potential analytical value

If RD-04 is retained with a distinct definition and fixed assignment, a policy-sensitivity label could support descriptive subgroup views of recommendation behavior or outcome exposure that aggregate distributions may conceal. It might help characterize heterogeneity across a scenario feature of interest. That value depends on there being a meaningful scenario property and sufficient observations in the relevant groups; it cannot be inferred from a variable name.

As currently implemented in Lab 02, however, the flag does not affect the recommendation rule, potential outcomes, feedback, or state. Any subgroup differences would describe the generated sample's composition under the same model, not an effect of policy sensitivity. Since no subgroup summaries are produced, the current Lab 02 output does not deliver even that descriptive view without additional analysis and schema/reporting decisions.

### Methodological costs

- **Construct ambiguity and overlap:** an undefined policy-sensitivity label could duplicate part of operating risk or mix several different ideas.
- **Dual-role confounding if use is added:** if policy sensitivity is later made to affect both decisions and outcomes, subgroup contrasts would conflate those pathways, just as RD-03 identifies for risk profile. Current Lab 02 does not implement such an effect.
- **Profile-by-flag sparsity:** with three risk profiles and a Boolean flag, reporting their cross-classification creates six cells. Under the current placeholder cohort sizes (24 interaction and 12 evaluation cases), cells can be small. If labels are approximately balanced, expected cell sizes would be only about four interaction cases and two evaluation cases; those are expectations under a uniformity assumption, not guaranteed counts. No cohort simulation or count calculation was performed for this review.
- **Coarse descriptive rates:** small subgroup denominators make category rates highly discrete and potentially unstable across deterministic seeds. Repeated cycles reuse scenarios and are not independent replicates.
- **Multiplicity and post hoc interpretation:** adding a subgroup increases the number of descriptive comparisons and can invite selective attention to differences. RD-01 permits descriptive characterization, but still requires prespecified measurements and boundaries.
- **Schema and validation burden:** enabling the field adds a feature that must be preserved, reconstructed, versioned, and joined to decisions. Current validation reconstructs the flag but does not validate balance, construct meaning, or a subgroup reporting contract.

Any subgroup results would be descriptive observations and could not establish causal effects, identify a pathway, or justify external generalization. They would not change the approved primary endpoint or secondary-measurement hierarchy.

## 6. Alternatives

### Alternative A — Retain policy sensitivity as a fixed Boolean scenario characteristic

**Defensible if:** the researcher defines a scenario property that is meaningfully distinct from operating-risk profile; explains coherent combinations across three profiles and two flag states; assigns the Boolean before execution using a deterministic, versioned rule; states whether the flag is only a subgroup label or also an input to any model behavior; and predefines descriptive reporting with denominators and the dual-role caveat wherever applicable.

**Benefits:** could support descriptive subgroup characterization, reveal heterogeneity concealed by aggregate measures, and preserve a potential future scenario dimension. The generator and validator already contain an optional Boolean serialization/reconstruction path.

**Limitations:** current Lab 02 behavior does not respond to the flag and does not report subgroup metrics. Retention as a label alone cannot be interpreted as a policy-sensitivity mechanism. If an effect on scoring or potential outcomes is intended, that would be a new model specification rather than the current behavior and would require separate design review and authorization.

**Implementation implications:** keeping the optional field enabled would require a new approved config/version and tests for deterministic assignment, invariance across conditions/cycles/branches, construct assignment, and independent validation. If subgroup reports are desired, the evidence/reporting schema and predeclared descriptive summaries would also need approval. No implementation is authorized by this review.

**Interpretation:** subgroup differences must not be called causal or attributed to a unique pathway. The association could reflect profile composition, deterministic assignment, or other model structure.

### Alternative B — Exclude policy sensitivity from Lab 02

**Benefits:** matches current Lab 02 default behavior; removes an undefined subgroup label and optional-path complexity; avoids profile-by-flag sparsity and post hoc subgroup interpretation; and leaves the descriptive mechanism-characterization question focused on the five approved conditions and existing measurements.

**Limitations / information lost:** Lab 02 would not characterize recommendation or outcome patterns by a policy-sensitivity dimension. Aggregate measures could conceal heterogeneity aligned with such a feature. Lab 01 reports cannot fill this role because Lab 01 uses a different scenario schema and decision mechanism and has no three-category risk-profile construct.

**Implementation implications:** the current behavior is effectively exclusion: configuration sets the inclusion flag to false, so scenario artifacts omit the Boolean and no code path consumes it. Removing the dormant option or changing documentation would be a separate implementation/documentation authorization; this review does not do so.

**Interpretation:** no claims about a policy-sensitivity subgroup would be available from Lab 02.

### Alternative C — Retain the concept for future research but defer operational use

**Benefits:** preserves the possibility that a separately defined policy-related scenario construct may be useful later, while keeping the current Lab 02 environment free of an unvalidated feature. It is consistent with the current false configuration and does not require new current-study claims.

**Limitations:** Lab 02 would produce no policy-sensitivity subgroup evidence, and the concept would remain unresolved until future construct work. The dormant optional generator/validator branch currently remains in source, so deferral as a research decision would not by itself remove implementation complexity; removing it would require separate authorization.

**Implementation implications:** for the current study, keep the feature unoperationalized: do not enable it in the frozen run configuration, use it in scoring/outcomes/feedback, or report subgroup comparisons. Any future operationalization should have its own researcher decision and versioned design.

**Interpretation:** the feature is neither included nor disproven; no conclusion about its value or relationship to risk profile follows from its absence.

## 7. Findings by review category

| Category | Finding |
|---|---|
| **Acceptable** | The current Lab 02 configuration excludes policy sensitivity by default. Its optional assignment is deterministic and reconstructable, and the same generated scenario object is reused across conditions/cycles. The Lab 02 scorer and outcome/feedback mechanisms do not read the field. |
| **Needs specification** | The construct meaning, boundary from risk profile, role as subgroup label versus model input, cross-classification expectations, and reporting purpose are undefined. Hash-derived assignment is reproducible but does not establish representative or balanced assignment. |
| **Methodological concern** | If policy sensitivity and risk profile overlap or both drive recommendations/outcomes, profile comparisons become ambiguous. Sparse profile-by-flag cells, dependence, and additional descriptive comparisons increase uncertainty and selective-interpretation risk. |
| **Researcher decision required** | RD-04 must choose whether to retain the Boolean in Lab 02 with a distinct definition and approved role, exclude it, or defer its operational use. This review does not select for the researcher. |
| **Future research** | A separately defined policy-related scenario construct could be assessed in a later study after its relationship to operating-risk profile, assignment, intended model role, and descriptive value are justified. |

## 8. Review conclusions and recommendation

1. **What policy sensitivity currently does in Lab 02:** it is disabled by default. If enabled, the generator adds a deterministic Boolean field to scenario records and the validator reconstructs it. No Lab 02 decision, potential outcome, feedback update, state transition, or subgroup evaluation currently uses it. A separate Lab 01 implementation does use a similarly named flag, but that is not the Lab 02 behavior.
2. **Whether it is conceptually distinct from risk profile:** the available decisions do not establish distinctness or redundancy. Risk profile has an approved conceptual definition; policy sensitivity does not. A distinct interpretation is possible only after the researcher defines it and explains meaningful combinations.
3. **Whether current implementation supports the intended interpretation:** it supports optional deterministic serialization and reconstruction, not a policy-sensitivity behavior or subgroup analysis. The optional-enabled path is not covered by Lab 02 tests.
4. **Analytical value if retained:** a defined and sufficiently represented subgroup could provide descriptive views of heterogeneity that aggregate metrics conceal. No such value is currently demonstrated in Lab 02.
5. **Methodological costs:** construct overlap, possible dual-pathway ambiguity, small cross-classified cells, coarse dependent subgroup summaries, more opportunities for post hoc interpretation, and additional evidence/reporting obligations.
6. **Consequences of exclusion:** the approved core mechanism-characterization study remains intact, but Lab 02 cannot describe outcomes by policy sensitivity. Existing Lab 01 subgroup results are not a substitute for a Lab 02 analysis.
7. **Reasoned recommendation with caveat:** Alternative C—retain the concept only as a possible future research dimension and defer its operational use—is the best-supported interim posture because the construct is undefined, the current Lab 02 model does not use it, and the optional path is untested. This is a recommendation, not an RD-04 resolution; the researcher may select A, B, or C.
8. **Exact researcher decision required:** decide whether policy sensitivity should be (A) retained in Lab 02 as a fixed Boolean scenario characteristic, with a distinct construct definition, explicit role, fixed assignment, and approved descriptive reporting; (B) excluded from Lab 02; or (C) retained only as a future research concept and kept out of current operational use. If A is chosen, also specify whether it is merely a subgroup label or a direct model input. No choice is made here.

## 9. Preservation of approved study design and authorization boundary

This review leaves unchanged:

- RD-01's descriptive mechanism-characterization purpose and bounded synthetic-system claim.
- RD-02's hybrid delegated-decision environment, action-selected outcomes, distinct benefit/cost/adverse-event dimensions, and no composite utility in the core model.
- RD-03's fixed scenario risk-profile construct and provisional dual role.
- The four-channel accumulated context state and the five existing conditions.
- The approved outcome-initiated feedback equations and ESCALATE-only equal-weighted tendency aggregation.
- The primary endpoint and secondary mechanism hierarchy.

No new feature, endpoint, population, feedback mechanism, inference procedure, or experimental condition is approved. This review does not resolve RD-04, select parameters, alter the protocol, or authorize implementation or formal execution.

## 10. Verification and limits

The implementation and tests were inspected read-only. No tests, simulations, formal experiments, or evidence-generation activities were performed. No Lab 01, Dokimasia, or unrelated files were changed. The only file created by this review is this document.

