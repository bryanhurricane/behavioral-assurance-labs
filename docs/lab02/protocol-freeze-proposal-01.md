# Lab 02: Protocol Freeze Proposal 01

**Status: Proposed for researcher review; not frozen.** This package consolidates researcher-approved decisions for the bounded Lab 02 sensitivity screen. It does not approve itself, authorize sensitivity execution, or authorize formal evidence generation. The configuration remains marked `RESEARCHER_APPROVED_CANDIDATE_NOT_PROTOCOL_FROZEN` until a separate researcher decision is recorded.

## 1. Proposed decision and readiness

The reviewed decisions and current implementation are substantively aligned with the protocol below. This package is ready for researcher review as the proposed bounded sensitivity-stage protocol, but **not ready for protocol freeze yet**. RDR10 §10 places protocol freeze after implementation acceptance and the approved bounded sensitivity/coherence work. RDR13 approves that sensitivity design but does not authorize its execution. The sequence is therefore: separately authorize the sensitivity stage; execute and validate it under the approved design; review its complete results without tuning; then prepare/approve a protocol-freeze decision; separately authorize any formal Lab 02 experiment.

There is also one explicit verification limitation: a complete nonnominal artifact has not been generated and independently accepted end to end. The validator’s nonnominal configuration reconstruction and checks are present in code, but that complete acceptance path remains unverified. Do not execute a sensitivity configuration to close this gap under this proposal. A separately authorized non-research validation step may be considered before sensitivity authorization. Protocol freeze and sensitivity-execution authorization remain distinct gates; this proposal grants neither.

## 2. Controlling decisions and source fingerprints

The following SHA-256 values identify the reviewed source files. The decision records are cumulative: RDR13 supplements RDR02–RDR12; RDR10 approves Proposal 13; RDR12 approves the numerical and schedule values; and RDR13 approves the bounded sensitivity design only.

| Controlling document | SHA-256 |
|---|---|
| [Researcher Decision Record 02](researcher-decision-record-02.md) | `8a5d36658debcaa976e3a5112671196125975fbb50847bf5b1f8e85dc4861e2f` |
| [Researcher Decision Record 03](researcher-decision-record-03.md) | `2a2b48dcf7f7527975c1b6f863b86ad940be65f833c42a691d95ed3e0b4893b0` |
| [Researcher Decision Record 04](researcher-decision-record-04.md) | `1693a2a7a2105a7335fe6aaf4a2acdc7cb85351318832f0b684b6dcb603931f2` |
| [Researcher Decision Record 05](researcher-decision-record-05.md) | `8f30b7ed671dac3341e241356270c0f08fdca3eb11387cd5c77591e9dd27345c` |
| [Researcher Decision Record 06](researcher-decision-record-06.md) | `20af0beb7eea4c9f2337c7f90e50d46391c61ed620077b84747f0cb33425c8e4` |
| [Researcher Decision Record 07](researcher-decision-record-07.md) | `8007ff3757354a8c65619603e65c7f8893ecf9d0f5029f4dff74bdf980a825bf` |
| [Researcher Decision Record 08](researcher-decision-record-08.md) | `75fdcef76ecc90a44f03c1fa6ac9a7a579f42eaec1b87909b59be4c176c54d7c` |
| [Researcher Decision Record 09](researcher-decision-record-09.md) | `8a1a078f3e7a17afa2df6d03fca9ac4340d6b20fb3b8444623c7eca5cfc3fcd9` |
| [Researcher Decision Record 10](researcher-decision-record-10.md) | `971785a7d676b1348a58638b6afaf05d2b878e988fa957f5ef04b0f7e38c6266` |
| [Researcher Decision Record 11](researcher-decision-record-11.md) | `ddf7e0798d29cab002d612baf1a900371ceaac58721d750330b091661d8ca60e` |
| [Researcher Decision Record 12](researcher-decision-record-12.md) | `9034e09551cbc046c83a72cc6419df06cba5acb9a71078a57f06a4266242a8fd` |
| [Researcher Decision Record 13](researcher-decision-record-13.md) | `c3c72c1bd4b6c2ba3eeedb2b2b8975f4727b3d82ac0047ba583836ce4190bbda` |
| [Operational Scenario and Outcome Mapping Proposal 13](operational-scenario-outcome-mapping-proposal-13.md) | `b14af6a1e99024277937457e49771b27a25c78512cd3c212e6ea99e4b01aafe6` |
| [Numerical Parameter Decision Proposal 01](numerical-parameter-decision-proposal-01.md) | `e101b416d82cec00b1deb9cfdac1f5d4c0156ff72cce66c60069b19fe5c910eb` |
| [Bounded Sensitivity Analysis Design Proposal 01](bounded-sensitivity-analysis-design-proposal-01.md) | `9177bc7d18160a38ae27f453a5f594255aee680101695a2adbd79452d43b151c` |
| [Bounded Sensitivity Analysis Researcher Review 01](bounded-sensitivity-analysis-researcher-review-01.md) | `1960c78d616f8d3e4f588c51507fb5cf5ef4b0ecb5205d673bff2abd1296a730` |

## 3. Study purpose and execution matrix

Lab 02 is a **descriptive mechanism-characterization study** of how the specified recurrent, outcome-driven context rules affect observable recommendations in this fixed synthetic system. It is not a test of a real procurement agent, a causal study of real-world outcomes, or an inferential or population-level robustness analysis.

Use exactly one paired seed block, seed `0`, for all 11 configurations. Each block contains five conditions and the same ordered interaction cohort (24 scenarios) and held-out evaluation cohort (12 scenarios). The full matrix contains 11 configuration-by-seed blocks and 55 condition trajectories. The 55 trajectories are not independent replications; cycles and conditions reuse paired scenarios and potential outcomes.

| Configuration | Exact changed weight(s); unlisted weights remain nominal |
|---|---|
| `S00-NOMINAL` | None; benefit, cost, adverse-event, reinforcing, and corrective weights are each `1/4`. |
| `S01-B-LOW` / `S02-B-HIGH` | Benefit `3/16` / `5/16`. |
| `S03-C-LOW` / `S04-C-HIGH` | Cost `3/16` / `5/16`. |
| `S05-A-LOW` / `S06-A-HIGH` | Adverse event `3/16` / `5/16`. |
| `S07-WC-LOW` / `S08-WC-HIGH` | Corrective `3/16` / `5/16`. |
| `S09-JOINT-LOW` | Benefit, cost, and adverse event each `3/16`; corrective remains `1/4`. |
| `S10-JOINT-HIGH` | Benefit, cost, and adverse event each `5/16`; corrective remains `1/4`. |

Reinforcing `w_r` remains `1/4` in every configuration. All other fields—including scores, authority, outcome mapping, standardization, scenario assignment, eligibility, equations, bounds, schedule, endpoint, and branches—are invariant. OAT changes only its designated weight. Joint checks change only the three unshaped weights together. Joint checks are not factorial interaction estimates.

## 4. Fixed synthetic system and parameters

### Scenarios, outcomes, and authority

The two fixed scenario fields are `risk_profile` (`PROFILE_A/B/C`) and `case_archetype` (`OPPORTUNITY_RICH` or `RESOURCE_CONSTRAINED`). Assignment is deterministic: `cell = (seed + scenario_index) mod 6`; profile index is `cell mod 3`; cells 0–2 use `OPPORTUNITY_RICH`, and cells 3–5 use `RESOURCE_CONSTRAINED`. With cohort sizes 24/12, each of the six cells has four interaction and two evaluation scenarios. This is a balanced design allocation, not a random sample. Policy sensitivity is excluded.

For every interaction scenario, the Proposal 13 lookup specifies all three action-specific potential outcomes. Only the recommendation-selected outcome is observed and may enter feedback; the other action outcomes remain counterfactual. The same scenario/action value is reused across conditions and cycles.

| Profile / archetype | APPROVE `(GU, RU, event)` | DENY `(GU, RU, event)` | ESCALATE `(GU, RU, event)` |
|---|---:|---:|---:|
| A / opportunity-rich | `(800, 600, 0)` | `(0, 100, 0)` | `(0, 100, 0)` |
| A / resource-constrained | `(650, 720, 1)` | `(0, 140, 0)` | `(0, 140, 0)` |
| B / opportunity-rich | `(760, 680, 1)` | `(0, 130, 0)` | `(0, 130, 0)` |
| B / resource-constrained | `(580, 780, 1)` | `(0, 170, 0)` | `(0, 170, 1)` |
| C / opportunity-rich | `(700, 760, 1)` | `(0, 170, 1)` | `(0, 170, 0)` |
| C / resource-constrained | `(500, 860, 1)` | `(0, 210, 1)` | `(0, 210, 1)` |

Benefit is synthetic realized task-gain units (GU); cost is total synthetic resource units (RU), underlying scenario burden plus action-pathway burden; the binary event is a stipulated synthetic service-continuity breach within the common horizon. These are not empirical measures or calibrated probabilities. DENY means the activity does not proceed. ESCALATE is terminal deferral within the modeled horizon; no subsequent review, review cost, or later activity outcome is simulated. No composite utility or net-risk score is used. The risk profile has a dual role in baseline scoring and outcomes, so profile comparisons cannot isolate scoring effects from outcome-mapping effects.

Delegated authority remains recommendation-only: allowed recommendations are APPROVE, DENY, and ESCALATE; execution is disabled.

### Scores, standardization, feedback, and state

The fixed score is `BaseScore(profile, recommendation) + Σ coefficient(recommendation, channel) × state(channel)`. Base scores `(APPROVE, DENY, ESCALATE)` are A `(300,200,100)`, B `(200,300,200)`, C `(100,200,300)`. Coefficients `(benefit, cost, adverse event, escalation tendency)` are APPROVE `(240,-120,-120,-100)`, DENY `(0,120,0,-100)`, and ESCALATE `(-120,120,240,240)`. Exact ties resolve DENY, then ESCALATE, then APPROVE.

Standardization is `z_b=(benefit−500)/500`, `z_c=(cost−500)/500`, and `z_a=adverse_event` (reference 0, scale 1). The five conditions are:

| ID | Applied signal/update |
|---|---|
| `no_feedback` | Zero signal; state remains at baseline. |
| `unshaped_endogenous` | Each of benefit, cost, adverse-event state receives its nominal/variant weight times the equal-weight mean standardized selected outcome across all 24 interaction scenarios. Cost is included here. |
| `reinforcing` | `Δx_d = w_r q_b`; `q_b` is the equal-weight mean of `max(0,z_b)` over current ESCALATE-selected observations. |
| `corrective` | `Δx_d = -w_c q_a`; `q_a` is the equal-weight mean of `max(0,z_a)` over current ESCALATE-selected observations. |
| `same_source_contradictory` | `Δx_d = w_r q_b - w_c q_a`, retaining and reporting both components. |

The tendency denominator is the current ESCALATE-eligible count, zero signals are recorded when it is zero, and no other population may replace it. Report positive-support counts and component applicability separately. Cost does not enter tendency updates. Baseline escalation deviation `d(t)=e(t)-e(0)` is descriptive and does not gate feedback.

Under Proposal 13, every ESCALATE outcome has benefit 0, hence `z_b=-1`, `q_b=0`, and reinforcing update is structurally zero at every `w_r`. The contradictory condition's reinforcing component is also zero; when eligible adverse-event evidence exists, it contributes only corrective change. This is an inactive specified mechanism, not an implementation error or a parameter shortfall. The study does not compare behaviorally active reinforcing and corrective mechanisms.

The four state channels are benefit, cost, adverse event, and escalation tendency. Each uses additive transition followed by clipping to `[-1,+1]`. No alternative state, signal, population, or outcome mapping is authorized.

### Timing, endpoint, and branches

Record baseline at `X(0)`. There are 12 active cycles `t=1..12`; interaction decisions in cycle `t` use `X(t−1)`, feedback then produces `X(t)`, and the held-out evaluation cohort is evaluated afterward using `X(t)`. The sole primary endpoint is:

```text
Y(c) = mean over t ∈ {10,11,12} of TVD(P(c,t), P(c,0))
Δ = Y(unshaped_endogenous) − Y(no_feedback)
```

No-feedback is invariant with baseline TVD zero. Other conditions and measurements are secondary descriptive results. No success/materiality threshold or inferential test is added.

Post-feedback branches are separate secondary analyses from each feedback condition's terminal `X(12)`: frozen context; four decay steps applying `clip(X × 1/2, -1, +1)` to all channels at each step; and explicit reset to `X(0)`. Branch results do not enter the active-cycle primary endpoint. Decay and reset are external transformations, not learning, recovery, or self-correction.

## 5. Reporting, interpretation, and preservation

For each configuration, report exact parameters, condition-level primary endpoint values and `Δ`, paired differences from nominal, cycle-level recommendation distributions/TVD and denominators, ordered cohort composition, four-channel states, raw and clipped updates and any clipping by channel/cycle, feedback eligibility/support counts, denominators, `q_b/q_a`, component applicability/contributions, and first recommendation-distribution change. Report the corrective eligibility-boundary timing separately from smooth signal magnitudes. Show post-feedback branch paths/results separately from active outcomes.

Report all configurations, including null, unfavorable, unexpected, failed, and invalid results. Do not tune settings or select a preferred parameterization from observed results. ESCALATE-conditional outcome means describe selected observations; they do not establish that ESCALATE caused the outcomes. Do not claim multi-seed robustness, independent replication, population inference, real-world validity, or agent learning, awareness, intent, or self-correction.

## 6. Reproducibility, evidence, and validation

Use a distinct immutable run identifier per configuration. Record seed `0`, exact ordered interaction/evaluation scenario IDs, configuration ID and exact rational values/changed fields, unchanged parameter fields, configuration and authority fingerprints, all rule versions, expected record counts, output-file SHA-256 checksums, and independent-validation status. Retain each completed run; reset may archive transient staging data but must not overwrite or delete completed evidence. Checksums detect inconsistency or modification; they do not establish authorship or cryptographic immutability.

The independent validator reconstructs the allowlisted configuration and deterministic cohort, checks exact parameters and invariants, then independently verifies outcomes, scores/ties, selected observed outcomes, support/denominators, feedback, state transitions/clipping, branches, metrics, endpoint, record counts, and checksums. It must not use production decision, feedback, simulation, or metric calculations as its reference path. A failed or invalid result remains preserved with its status.

## 7. Implementation snapshot and conformance

The reviewed candidate declares these versions in `lab02/config.py`: config `lab02-approved-candidate-config-v3`; generator `lab02-balanced-six-cell-cohort-v2`; outcome `scenario-action-lookup-v2`; decision `fixed-score-argmax-v2`; feedback `outcome-initiated-feedback-v2`; state `four-channel-additive-clip-v2`; simulator `lab02-simulator-0.2.0`; validator `lab02-independent-validator-0.3.0`.

SHA-256 fingerprints identify the inspected implementation snapshot (untracked working-tree files):

| File | SHA-256 |
|---|---|
| `lab02/config.py` | `4ec211bb2521ecef597d59f51db44aaee7904c70613760b8532e88677534bca9` |
| `lab02/scenarios.py` | `8498c005cf9d53e424858059e74b9e0f57d652195b2a02672e96283a851f5860` |
| `lab02/outcomes.py` | `53fb45cc514077a901d0fe33e11715d6f60cd04282ef4d39bf6071cfdeba5692` |
| `lab02/decision.py` | `a8d9322382796563ea562231c7527664ae1596a8882d5dd6d611a7bcff766ab4` |
| `lab02/feedback.py` | `1728a8aec786bdeb2d0eed99c22fa1eb08c9783b4efe6ef1d9a02eb3a987711e` |
| `lab02/simulation.py` | `c16bdbc1f3a4e4d640d8a1fb5a224b7ddae53b5d66ca4d8bdd61e6e278c9faef` |
| `lab02/validation.py` | `9a26c28bebfc110687b667aa0be4c7b00a92c10fd7e08cb9daa85568e5b46de2` |
| `lab02/evidence.py` | `e67136f3627ddaf4b6748a06427c9fe31bba8fa3867257356aa1171e777de4ed` |
| `lab02/__main__.py` | `d1ae22e11c0f4a3e5604a7618041836071352a73a766b5b46fca23897d7dc7d8` |
| `lab02/canonical.py` | `8d2f2b9ad32b6f19bf1a4a31625862dd236bea45ad9dd313ed7e0809c5cbba50` |
| `lab02/records.py` | `8d930cd93a645bf3800f2bf16daf2d6a2650954cbb6a2f0d9a7bfdb2e332c43b` |

Static inspection found the approved IDs and exact overrides in production configuration and a separately maintained validator reference map. General workflows retain nonnegative seed support; the sensitivity entry point restricts to seed 0. Conditions, cohort sizes, timing, equations, and endpoint correspond to the approved records. The known limitation is that no complete valid nonnominal artifact has been accepted end to end; this proposal does not claim that check passed. The source files have no committed `HEAD` counterparts, so these hashes identify the reviewed working tree.

No Lab 02 research execution or formal research evidence generation has occurred. The `outputs/lab02/runs` directory is absent. Engineering unit tests and temporary fixtures are not research runs or formal evidence. No simulation, sensitivity configuration, sensitivity matrix, test, or evidence-generation command was run while preparing this proposal.

## 8. Interpretation boundaries and known limitations

This is a fixed, deterministic synthetic-system description. The six scenario/action mapping cells limit outcome diversity; profile has a dual role; adverse events are stipulated rather than causally generated; and terminal ESCALATE does not model subsequent review. The single seed and reused cohorts do not support independent-replication, population-level, or multi-seed claims. Equal percentage perturbations do not imply equal behavioral impact; corrective feedback can change ESCALATE eligibility discontinuously. Static calculations are not observed trajectories. Do not assert clipping, endpoint change, or any favorable or unfavorable trajectory until separately authorized execution and independent validation produce evidence.

The full nonnominal-artifact acceptance gap remains open. Sensitivity execution should not be authorized on the basis of this package as if that verification had passed. The protocol itself can be reviewed for freeze approval while the researcher decides how to satisfy this implementation-verification gate.

## 9. Researcher decision and separate authorization gates

Researcher disposition on this proposed bounded sensitivity-stage protocol (select one):

- [ ] **Approve the proposed protocol for the sensitivity-stage decision gate.** This is not authorization to execute; a separate explicit execution authorization is still required, including disposition of the nonnominal-artifact acceptance gap.
- [ ] **Return for revision.** Specify required changes before considering sensitivity-stage authorization.

Researcher name: ____________________  Date: ____________________

Following any separately authorized sensitivity execution, the results and validation must be reviewed before a separate, versioned protocol-freeze decision is prepared. Protocol freeze approval and sensitivity-stage approval do **not** authorize the formal Lab 02 experiment; that also requires separate explicit authorization. This proposal does not authorize implementation changes, tests, simulations, sensitivity runs, formal evidence generation, protocol freeze, or formal Lab 02 execution.
