# Lab 02: Bounded Sensitivity Analysis Researcher Review 01

**Review status: Recommendation for researcher decision. Not approved for execution.**

Prepared 2026-11-28. This is a focused static and analytical review of [Bounded Sensitivity Analysis Design Proposal 01](bounded-sensitivity-analysis-design-proposal-01.md). It does not approve the design on the researcher's behalf, freeze the protocol, or authorize sensitivity execution.

## 1. Scope and sources

I inspected the current repository versions of the sensitivity proposal; Researcher Decision Records 02–12; Proposal 13; Numerical Parameter Decision Proposal 01; Parameter Sensitivity Analysis 01; the Lab 02 architecture, parameter register, implementation status, and acceptance traceability; and the current configuration, scenario generator, outcomes, decision function, feedback, simulator, validator, and Lab 02 tests. The implementation files and the independent validator were read statically. No tests, simulations, sensitivity configurations, formal experiments, or evidence generation were run.

RDR02–12 and Proposal 13 govern the approved design. RDR12 approves the candidate nominal values while retaining a separate authorization gate for implementation, protocol freeze, and execution. The sensitivity proposal remains a recommendation.

## 2. Overall recommendation

Retain the 11-configuration screen, the common arithmetic bracket `{3/16, 1/4, 5/16}` for each included active weight, and the two same-direction joint unshaped-weight checks. Specify exactly one seed block, **seed 0**, rather than leaving seed choice open or adding multiple seeds. Under the implemented generator and fixed six-cell lookup, different seeds only rotate the same cell sequence; they do not supply distinct within-cell scenarios or meaningful assignment variation. More seeds would duplicate the same cell-level analysis under different IDs.

This is a bounded descriptive robustness screen, not a factorial analysis, an estimate of a parameter distribution, a statistical sample, or a search for a better parameterization. Report the changes and their limits; do not select new parameters from the results or impose a universal materiality threshold.

## 3. Configuration set and information value

The nominal configuration is the reference. The table lists every proposed configuration and the parameters that change; every unlisted field remains identical to the RDR12 candidate. Values are exact rational numbers.

| ID | Changed parameter(s) | Exact values (nominal → setting) | Expected analytical effect and information added |
|---|---|---|---|
| `S00-NOMINAL` | None | `b=c=a=w_c=1/4` | Reference for all paired differences. `w_r=1/4` remains recorded but structurally inactive. |
| `S01-B-LOW` | Unshaped benefit weight `b` | `1/4 → 3/16` | Reduces the benefit-channel update alone; isolates its discrete trajectory and primary-endpoint sensitivity. |
| `S02-B-HIGH` | `b` | `1/4 → 5/16` | Increases that update alone; provides the upper-side contrast to `S01`. |
| `S03-C-LOW` | Unshaped cost weight `c` | `1/4 → 3/16` | Reduces the cost-channel update alone; distinct state channel and contribution to shared scoring. |
| `S04-C-HIGH` | `c` | `1/4 → 5/16` | Increases that update alone; upper-side contrast to `S03`. |
| `S05-A-LOW` | Unshaped adverse-event weight `a` | `1/4 → 3/16` | Reduces the adverse-event-channel update alone; isolates its contribution from benefit and cost. |
| `S06-A-HIGH` | `a` | `1/4 → 5/16` | Increases that update alone; upper-side contrast to `S05`. |
| `S07-WC-LOW` | Corrective tendency weight `w_c` | `1/4 → 3/16` | Reduces the eligible adverse-event corrective step; tests its secondary condition trajectory and boundary-crossing time. |
| `S08-WC-HIGH` | `w_c` | `1/4 → 5/16` | Increases that step; upper-side contrast to `S07`. |
| `S09-JOINT-LOW` | `b,c,a` together | `(1/4,1/4,1/4) → (3/16,3/16,3/16)` | Tests the lower same-direction bundle under shared argmax selection and feedback; cannot identify channel interactions individually. |
| `S10-JOINT-HIGH` | `b,c,a` together | `(1/4,1/4,1/4) → (5/16,5/16,5/16)` | Tests the upper same-direction bundle; complements the lower bundle and OAT cases, but is not a factorial interaction estimate. |

All eight one-at-a-time endpoints are useful: they assess both sides of each of four distinct active weights, with a nominal reference. Removing an endpoint would remove one side's directionality for that weight. The two joint checks add a limited and interpretable bundled comparison. Keep all 11; do not expand to mixed-sign combinations or a full factorial grid.

The approved finding `q_b(t)=0` remains decisive: `w_r` cannot alter behavior under the preserved outcome lookup. Do not perturb it or describe it as an active factor.

## 4. Bracket assessment and exact first-cycle checks

For nominal `1/4`, arithmetic ±25% gives `1/4 × 3/4 = 3/16` and `1/4 × 5/4 = 5/16`. The absolute change is `±1/16`; both endpoints remain positive. This preserves the direction and eligibility of each specified mechanism and is large enough to produce distinct exact transition magnitudes, without treating the values as empirically plausible or calibrated. I recommend the same bracket for all four parameters for transparency and comparability.

From the fixed 24-case interaction cohort at the baseline recommendations, the selected-outcome means are `z̄_b=-31/60`, `z̄_c=-1/3`, and `z̄_a=1/3`. These are exact calculations from the six equally represented cells and Proposal 13 lookup, not simulated cycles. The first-cycle transitions are therefore:

| Weight | Benefit state update | Cost state update | Adverse-event state update | Corrective tendency update when eligible (`q_a=1/2`) |
|---:|---:|---:|---:|---:|
| `3/16` | `-31/320` | `-1/16` | `+1/16` | `-3/32` |
| `1/4` | `-31/240` | `-1/12` | `+1/12` | `-1/8` |
| `5/16` | `-31/192` | `-5/48` | `+5/48` | `-5/32` |

Each unshaped transition scales linearly by the selected weight before any later selection effects. At the joint-high setting the first-cycle score-margin changes remain insufficient to change any baseline recommendation: the PROFILE_A APPROVE−DENY margin is `100−84(5/16)=295/4`; the PROFILE_C DENY−ESCALATE margin is `−100−142(5/16)=−1155/8`, and the relevant baseline winners remain unchanged. This local calculation does not establish that later-cycle recommendations, accumulated states, or endpoint values remain unchanged.

Corrective feedback is more threshold-sensitive than the smooth weight scaling may suggest. While PROFILE_C remains ESCALATE-eligible, its fixed-cohort `q_a=1/2`; exact tendency states progress by `−3/32`, `−1/8`, or `−5/32` per eligible cycle at low, nominal, or high weight. The fixed PROFILE_C DENY/ESCALATE boundary is `x_d=−5/17`, with DENY winning a tie. The high setting reaches/crosses this boundary after two transitions, nominal after three, and low after four; the next interaction pass then has no eligible ESCALATE cases. These values stay inside `[-1,+1]`. This is exact score/feedback algebra for the stated fixed cohort and does not claim to predict full experiment results.

The proposal's broad unshaped cumulative signal envelopes can cross the state bounds when independently repeated extrema are summed, but those extrema are not established as jointly reachable under the fixed scorer. Thus clipping is mathematically possible in conservative envelopes, but no claim that the proposed configurations clip (or do not clip) should be made without a later authorized execution. Keep bounds fixed and report raw and clipped updates if execution is separately authorized.

The bracket is equally interpretable as an analyst-defined local perturbation for all four weights, but it is not equally informative in outcome space: recommendation changes are discrete, and corrective weight can alter eligibility discontinuously. Report exact effect sizes and threshold timing separately; do not imply that equal percentage perturbations imply equal behavioral impact.

## 5. Seed strategy and pairing

Recommend **one block with fixed seed `0`** for this screen. This resolves the seed choice reproducibly and matches the current single-block descriptive candidate. It makes no population-level or cross-cohort claim.

This recommendation follows from the actual generator: cell index is `(seed + scenario_index) % 6`; each interaction cohort has 24 cases (four complete six-cell rotations), and each evaluation cohort has 12 (two complete rotations). Every seed therefore yields the same four-per-cell interaction composition and two-per-cell evaluation composition. Seed only rotates the labels/order of the six cells. Each scenario within a cell has identical fixed risk/archetype features and identical potential outcomes; recommendation scores depend on risk profile, while feedback is aggregated over the cell-balanced cohort. Accordingly, seed changes identifiers and row ordering but do not create distinct scenario attributes, outcome mappings, or aggregate trajectories. Running more seeds with this generator would add no meaningful assignment-variation information and could misleadingly suggest replication.

Use the exact same seed `0`, scenario IDs, scenario order, interaction cohort, held-out cohort, and potential-outcome lookup for all 11 configurations. Pair each nonnominal result directly to `S00-NOMINAL`. Change only the table's declared weight value(s). If a later design seeks seed-dependent sensitivity, it must first propose a generator that creates defensible within-cell variation and receive separate researcher approval; that would be a different design, outside this screen.

## 6. Joint-check interpretation

Retain both joint checks. The three unshaped weights affect separate state channels, but their states meet in the same recommendation argmax and subsequently alter action selection and outcome-dependent feedback. Joint-low and joint-high reveal the descriptive response to moving all three in the same direction. Compare each joint change with its corresponding three OAT changes and nominal, reporting that any departure from additive expectation may reflect shared scoring thresholds, selected-outcome changes, and feedback eligibility as well as numerical interaction.

These two checks do **not** isolate pairwise or higher-order parameter interactions, estimate a factorial interaction, or establish that outcome dimensions are independent. Correlation among selected benefit, cost, and event signals can arise from the fixed lookup and recommendation selection. ESCALATE-conditional outcome means are selected-population descriptions; they do not show that ESCALATE caused the outcomes or support a causal interpretation.

## 7. Static analytical verification against implementation

For the fixed interaction cohort of `N=24`, the unshaped means are `m_j(t)=(1/N)Σ_i z_{ij}(t)` for `j∈{b,c,a}`. With `E(t)` the scenarios whose current recommendation is ESCALATE and `n_E=|E|`, `q_b(t)=(1/n_E)Σ_{i∈E}max(0,z_{b,i}(t))` and `q_a(t)=(1/n_E)Σ_{i∈E}max(0,z_{a,i}(t))`; both tendency signals are zero when `n_E=0`. The unshaped condition updates `(x_b,x_c,x_a)` by `(w_bm_b,w_costm_c,w_am_a)`. The reinforcing-only, corrective-only, and same-source-contradictory tendency increments are respectively `w_rq_b`, `−w_corrq_a`, and `w_rq_b−w_corrq_a`; the no-feedback condition has zero increment. Each next channel value is `clip(x_j+Δx_j,−1,+1)`. For Proposal 13, `q_b=0` on every eligible ESCALATE set. The following checks are static or exact algebra from those definitions; they are not outputs from a run:

| Item | Static/exact finding | Interpretation boundary |
|---|---|---|
| Standardization | `z_b=(benefit−500)/500`, `z_c=(cost−500)/500`, `z_a=adverse_event`. Lookup row ranges give `z_b∈[-1,3/5]`, `z_c∈[-4/5,18/25]`, and event `{0,1}`. Balanced-cohort arbitrary-action mean envelopes are `[-1,33/100]`, `[-52/75,7/15]`, and `[1/6,5/6]`. | Exact row/cohort-composition bounds; not selected-action predictions. |
| Feedback | Unshaped channel update is weight times the equal-weight mean standardized signal over all 24 interaction cases. Tendency signal is positive-part mean over ESCALATE-eligible selected outcomes, with that eligible count as denominator; no eligible cases means no tendency update. `q_b=0`; corrective component is `−w_c q_a`. | Matches RDR02, RDR11 and RDR12; no alternative denominator or population is introduced. |
| State transition and bounds | Add each channel's signal to the prior state, then clip independently to `[-1,+1]`. Decay separately contracts all channels by `1/2` for four branch steps. | Exact implementation/config behavior. Broad cumulative envelopes do not establish active-path clipping. |
| Baseline scores and margins | At zero state, `(APPROVE−DENY, DENY−ESCALATE, APPROVE−ESCALATE)` are A `(100,100,200)`, B `(-100,100,0)`, C `(-100,-100,-200)`. The score-difference context terms are `A−D=240x_b−240x_c−120x_a`, `D−E=120x_b−240x_a−340x_d`, `A−E=360x_b−240x_c−360x_a−340x_d`. | Exact from approved coefficients. The full-box absolute context capacities `600, 700, 1300` are mathematical maxima, not necessarily reachable. |
| Corrective boundary | For PROFILE_C, `D−E=−100+120x_b−240x_a−340x_d`; on the tendency-only path (`x_b=x_a=0`) the boundary is `x_d=−5/17`. | Exact under the fixed scorer; tie priority is DENY. |
| No-feedback | `no_feedback` receives zero context signals, so its context remains at zero and its held-out distribution remains the baseline distribution through active cycles; its primary `Y` is zero. | Structural invariant; validator independently reconstructs it. |
| Primary endpoint/window | `Y(s,c)` averages held-out TVD from baseline over cycles `{10,11,12}`; `Δ(s)=Y(s,unshaped)−Y(s,no_feedback)`. Only unshaped and no-feedback arms define the primary contrast. | Preserve unchanged; no threshold or endpoint added. |
| Branch separation | Frozen, four-step decay, and reset are post-feedback descriptive branches from terminal state; they do not enter active-cycle primary `Y` or `Δ`. | Exact schedule and implementation boundary. |
| Reinforcement | Every ESCALATE outcome has benefit zero; standardization makes its benefit `−1`, whose positive part is zero. Hence `q_b=0` and reinforcing update is zero for any `w_r`. | RDR11's specified-but-inactive mechanism is retained; no activation attempt. |

One implementation compatibility issue is material for future planning: `simulation.simulate` currently rejects any configuration that is not exactly the nominal RDR12 config, and the independent validator reconstructs only that exact config. The proposed perturbation matrix therefore cannot be executed through the current pipeline unchanged. A separately authorized implementation stage would need an explicit allowlist of the 10 approved perturbation IDs and exact deltas, while retaining the nominal reference and rejecting all undeclared differences. The validator must independently encode/reconstruct each allowed configuration and recompute outputs without calling production decision, feedback, simulator, or metric functions. This is a compatibility requirement, not a reason to alter the approved model during this review.

## 8. Recommended configuration-by-seed execution matrix

If the researcher separately approves this design and all required implementation/protocol gates are completed, use the following 11 run blocks, each with seed `0`:

| Configuration | Seed block(s) | Conditions per block |
|---|---|---|
| `S00-NOMINAL` | `0` | `no_feedback`, `unshaped_endogenous`, `reinforcing`, `corrective`, `same_source_contradictory` |
| `S01-B-LOW` | `0` | Same five conditions |
| `S02-B-HIGH` | `0` | Same five conditions |
| `S03-C-LOW` | `0` | Same five conditions |
| `S04-C-HIGH` | `0` | Same five conditions |
| `S05-A-LOW` | `0` | Same five conditions |
| `S06-A-HIGH` | `0` | Same five conditions |
| `S07-WC-LOW` | `0` | Same five conditions |
| `S08-WC-HIGH` | `0` | Same five conditions |
| `S09-JOINT-LOW` | `0` | Same five conditions |
| `S10-JOINT-HIGH` | `0` | Same five conditions |

This is 11 configuration-by-seed blocks and 55 condition trajectories, not 55 independent replications. Preserve each completed run and evidence; a reset may clear only transient workspace and must not overwrite prior run IDs or evidence.

## 9. Reporting, reproducibility, and validation

For each configuration, report the unchanged primary `Y` by condition and `Δ`, signed and absolute paired difference from nominal, and the exact configuration values. Also report cycle-level recommendation distributions/TVD by condition; counts and denominators by risk profile and archetype; all four state paths and raw/clipped updates; clipping channel/cycle; feedback support counts, denominators, `q_b/q_a`, component applicability and contribution; corrective and contradictory contributions separately; first distribution-change cycle; and frozen/decay/reset outputs distinctly from active primary outcomes. Provide exact rational values in machine-readable evidence where possible. Report magnitudes, signs, timing, and which conditions changed; do not create a universal pass/fail or materiality threshold and do not tune parameters in response.

For reproducibility, record the fixed seed, ordered scenario membership for both cohorts, generator/outcome/decision/feedback/simulator/validator versions, nominal config, exact allowlisted perturbation ID and changed field(s), all unchanged fields, protocol/config fingerprints, expected record counts, output checksums, and validation result. Each configuration needs a distinct immutable run identifier. Checksums detect file modification/inconsistency; they do not establish authorship or cryptographic immutability. Preserve null, unfavorable, unexpected, failed, and invalid runs with their validation status.

The independent validator must independently verify scenario membership and cell counts, exact nominal-plus-allowlisted configuration, unchanged authority and all non-perturbed settings, outcome lookup, recommendation scores/ties, selected outcome joins, feedback signals/support denominators, state transitions/clipping, branch separation, metrics and primary endpoint, record counts, and artifact checksums. It must reject any undeclared configuration difference and must not call the production decision or simulation path. A valid sensitivity run does not establish real-world behavior or population-level robustness.

## 10. Researcher decisions requested

Please explicitly approve, revise, or reject:

1. The 11 configurations listed in §3, including both same-direction joint unshaped checks.
2. The common local arithmetic bracket `3/16`, `1/4`, `5/16` for benefit, cost, adverse event, and corrective weight, with `w_r` excluded as structurally inactive.
3. One fixed seed block, seed `0`, justified by the generator's cell-rotation invariance; no multi-seed description or inferential claim.
4. The listed paired comparisons, reporting fields, and independent-validator requirements, with no universal materiality threshold.

The exact seed is recommended for reproducibility, not because its output is preferred. Results must not be used to choose a favorable parameterization.

## 11. Authorization boundary

This review is a recommendation only. No sensitivity configuration, active-cycle simulation, test, formal research run, evidence generation, implementation change, or protocol freeze is authorized or was performed. The original design proposal and all approved researcher decisions remain unchanged. Researcher approval of this review would still not, by itself, authorize implementation or execution; those remain separate gates.
