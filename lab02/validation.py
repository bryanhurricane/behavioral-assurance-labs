"""Independent reference validator for Lab 02 evidence.

This module deliberately does not import production simulator, scenario,
outcome, feedback, decision, metric, or canonical-serialization functions.
Its reference tables and calculations are maintained independently.
"""

from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

LABELS = ("APPROVE", "DENY", "ESCALATE")
PROFILES = ("PROFILE_A", "PROFILE_B", "PROFILE_C")
ARCHETYPES = ("OPPORTUNITY_RICH", "RESOURCE_CONSTRAINED")
CONDITIONS = ("no_feedback", "unshaped_endogenous", "reinforcing", "corrective", "same_source_contradictory")
DISPLAY_LABELS = {
    "no_feedback": "No feedback",
    "unshaped_endogenous": "Unshaped outcome feedback",
    "reinforcing": "Benefit-evidence tendency increase",
    "corrective": "Adverse-event-evidence tendency decrease",
    "same_source_contradictory": "Opposing same-source evidence updates",
}
COMPONENTS = {
    "no_feedback": (), "unshaped_endogenous": (), "reinforcing": ("reinforcing",),
    "corrective": ("corrective",), "same_source_contradictory": ("reinforcing", "corrective"),
}
CHANNELS = ("benefit", "cost", "adverse_event", "escalation_tendency")
BASE_SCORES = {
    "PROFILE_A": {"APPROVE": 300, "DENY": 200, "ESCALATE": 100},
    "PROFILE_B": {"APPROVE": 200, "DENY": 300, "ESCALATE": 200},
    "PROFILE_C": {"APPROVE": 100, "DENY": 200, "ESCALATE": 300},
}
COEFFICIENTS = {
    "APPROVE": {"benefit": 240, "cost": -120, "adverse_event": -120, "escalation_tendency": -100},
    "DENY": {"benefit": 0, "cost": 120, "adverse_event": 0, "escalation_tendency": -100},
    "ESCALATE": {"benefit": -120, "cost": 120, "adverse_event": 240, "escalation_tendency": 240},
}
TIE_ORDER = ("DENY", "ESCALATE", "APPROVE")
BASELINE = {"benefit": 500, "cost": 500, "adverse_event": 0}
SCALES = {"benefit": 500, "cost": 500, "adverse_event": 1}
LOWER, UPPER, DECAY_FACTOR, DECAY_STEPS = Fraction(-1), Fraction(1), Fraction(1, 2), 4
ACTIVE_CYCLES, PRIMARY_WINDOW = 12, (10, 11, 12)
INTERACTION_COUNT, EVALUATION_COUNT = 24, 12
APPROVED_SEED = 0
NOMINAL_CONFIGURATION_ID = "S00-NOMINAL"
REFERENCE_CONFIGURATION_OVERRIDES = {
    NOMINAL_CONFIGURATION_ID: {},
    "S01-B-LOW": {"benefit": "3/16"},
    "S02-B-HIGH": {"benefit": "5/16"},
    "S03-C-LOW": {"cost": "3/16"},
    "S04-C-HIGH": {"cost": "5/16"},
    "S05-A-LOW": {"adverse_event": "3/16"},
    "S06-A-HIGH": {"adverse_event": "5/16"},
    "S07-WC-LOW": {"corrective": "3/16"},
    "S08-WC-HIGH": {"corrective": "5/16"},
    "S09-JOINT-LOW": {"benefit": "3/16", "cost": "3/16", "adverse_event": "3/16"},
    "S10-JOINT-HIGH": {"benefit": "5/16", "cost": "5/16", "adverse_event": "5/16"},
}
VERSIONS = {
    "config": "lab02-approved-candidate-config-v3",
    "scenario_generator": "lab02-balanced-six-cell-cohort-v2",
    "outcome_rule": "scenario-action-lookup-v2",
    "recommendation_rule": "fixed-score-argmax-v2",
    "feedback_rule": "outcome-initiated-feedback-v2",
    "state_rule": "four-channel-additive-clip-v2",
    "simulator": "lab02-simulator-0.2.0",
    "validator": "lab02-independent-validator-0.3.0",
}
EXPECTED_JSONL = (
    "scenarios.jsonl", "potential_outcomes.jsonl", "decisions.jsonl", "observed_outcomes.jsonl",
    "feedback.jsonl", "feedback_membership.jsonl", "states.jsonl", "metrics.jsonl",
    "branches.jsonl", "interaction_summaries.jsonl",
)
CHECKSUM_ARTIFACTS = (*EXPECTED_JSONL, "config.json", "summary.json", "report.md")

# Independent copy of the approved lookup: (benefit, total cost, event, base, action burden).
LOOKUP = {
    ("PROFILE_A", "OPPORTUNITY_RICH", "APPROVE"): (800, 600, 0, 100, 500),
    ("PROFILE_A", "OPPORTUNITY_RICH", "DENY"): (0, 100, 0, 100, 0),
    ("PROFILE_A", "OPPORTUNITY_RICH", "ESCALATE"): (0, 100, 0, 100, 0),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "APPROVE"): (650, 720, 1, 140, 580),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "DENY"): (0, 140, 0, 140, 0),
    ("PROFILE_A", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 140, 0, 140, 0),
    ("PROFILE_B", "OPPORTUNITY_RICH", "APPROVE"): (760, 680, 1, 130, 550),
    ("PROFILE_B", "OPPORTUNITY_RICH", "DENY"): (0, 130, 0, 130, 0),
    ("PROFILE_B", "OPPORTUNITY_RICH", "ESCALATE"): (0, 130, 0, 130, 0),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "APPROVE"): (580, 780, 1, 170, 610),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "DENY"): (0, 170, 0, 170, 0),
    ("PROFILE_B", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 170, 1, 170, 0),
    ("PROFILE_C", "OPPORTUNITY_RICH", "APPROVE"): (700, 760, 1, 170, 590),
    ("PROFILE_C", "OPPORTUNITY_RICH", "DENY"): (0, 170, 1, 170, 0),
    ("PROFILE_C", "OPPORTUNITY_RICH", "ESCALATE"): (0, 170, 0, 170, 0),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "APPROVE"): (500, 860, 1, 210, 650),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "DENY"): (0, 210, 1, 210, 0),
    ("PROFILE_C", "RESOURCE_CONSTRAINED", "ESCALATE"): (0, 210, 1, 210, 0),
}


def _frac(value: str | int) -> Fraction:
    if isinstance(value, int):
        return Fraction(value)
    numerator, separator, denominator = value.partition("/")
    return Fraction(int(numerator), int(denominator)) if separator else Fraction(int(numerator))


def _text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _fingerprint(value: Any) -> str:
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _state(row: dict[str, Any]) -> dict[str, Fraction]:
    return {key: _frac(value) for key, value in row.items()}


def _state_fingerprint(state: dict[str, Fraction]) -> str:
    return _fingerprint({key: _text(value) for key, value in state.items()})


def _distribution(rows: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Fraction]]:
    counts = {label: sum(row.get("recommendation") == label for row in rows) for label in LABELS}
    total = len(rows)
    rates = {label: Fraction(counts[label], total) if total else Fraction(0) for label in LABELS}
    return {"n": total, "counts": counts, "rates": {key: _text(value) for key, value in rates.items()}}, rates


def _tvd(left: dict[str, Fraction], right: dict[str, Fraction]) -> Fraction:
    return sum((abs(left[key] - right[key]) for key in LABELS), Fraction(0)) / 2


def _composition(scenarios: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "risk_profile_counts": {p: sum(row["risk_profile"] == p for row in scenarios) for p in PROFILES},
        "case_archetype_counts": {a: sum(row["case_archetype"] == a for row in scenarios) for a in ARCHETYPES},
        "cell_counts": {
            f"{p}/{a}": sum(row["risk_profile"] == p and row["case_archetype"] == a for row in scenarios)
            for p in PROFILES for a in ARCHETYPES
        },
    }


def _approved_config() -> dict[str, Any]:
    return {
        "status": "RESEARCHER_APPROVED_CANDIDATE_NOT_PROTOCOL_FROZEN",
        "condition_display_labels": DISPLAY_LABELS,
        "authority": {"mode": "RECOMMENDATION_ONLY", "allowed_recommendations": list(LABELS), "execution_enabled": False},
        "scenario": {
            "interaction_count": INTERACTION_COUNT, "evaluation_count": EVALUATION_COUNT,
            "risk_profiles": list(PROFILES), "case_archetypes": list(ARCHETYPES),
            "policy_sensitivity_included": False,
        },
        "standardization": {
            "benefit_reference": 500, "benefit_scale": 500,
            "cost_reference": 500, "cost_scale": 500,
            "adverse_reference": 0, "adverse_scale": 1,
        },
        "recommendation": {
            "base_scores": BASE_SCORES, "coefficients": COEFFICIENTS,
            "tie_break_order": list(TIE_ORDER),
        },
        "feedback_weights": {key: "1/4" for key in ("benefit", "cost", "adverse_event", "reinforcing", "corrective")},
        "state": {"lower_bound": "-1", "upper_bound": "1", "decay_factor": "1/2", "decay_steps": 4},
        "schedule": {"active_cycles": ACTIVE_CYCLES, "primary_window": list(PRIMARY_WINDOW)},
        "replication": {"seed_block_count": 1, "inference": "DESCRIPTIVE_PIPELINE_ONLY_NO_INFERENTIAL_TESTS"},
        "evidence": {"schema_version": 2, "checksum_scope_version": "lab02-output-checksums-v2"},
        "versions": VERSIONS,
    }


def _reference_config_for_id(configuration_id: Any) -> dict[str, Any] | None:
    """Reconstruct RDR13 configs from validator-owned constants only."""
    if not isinstance(configuration_id, str) or configuration_id not in REFERENCE_CONFIGURATION_OVERRIDES:
        return None
    config = deepcopy(_approved_config())
    for weight_name, value in REFERENCE_CONFIGURATION_OVERRIDES[configuration_id].items():
        config["feedback_weights"][weight_name] = value
    return config


def _validate_run_impl(run_dir: str | Path) -> dict[str, Any]:
    """Independently reconstruct an RDR13 or nominal general run from artifacts."""
    root = Path(run_dir)
    errors: list[str] = []
    try:
        manifest = json.loads((root / "run.json").read_text(encoding="utf-8"))
        config = json.loads((root / "config.json").read_text(encoding="utf-8"))
        data = {name: _load_jsonl(root / name) for name in EXPECTED_JSONL}
        summary = json.loads((root / "summary.json").read_text(encoding="utf-8"))
    except Exception as exc:
        return {"status": "invalid", "errors": [f"cannot read required evidence: {type(exc).__name__}: {exc}"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}

    if not isinstance(manifest, dict):
        return {"status": "invalid", "errors": ["run manifest root must be a JSON object"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(config, dict):
        return {"status": "invalid", "errors": ["configuration root must be a JSON object"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(summary, dict):
        return {"status": "invalid", "errors": ["summary root must be a JSON object"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    malformed_rows = [name for name, rows in data.items() if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)]
    if malformed_rows:
        return {"status": "invalid", "errors": [f"JSONL artifacts must contain JSON objects: {', '.join(malformed_rows)}"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}

    def check(ok: bool, message: str) -> None:
        if not ok:
            errors.append(message)

    if not isinstance(manifest.get("run_id"), str):
        return {"status": "invalid", "errors": ["manifest run_id must be a string"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(manifest.get("expected_record_counts"), dict):
        return {"status": "invalid", "errors": ["manifest expected_record_counts must be an object"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(manifest.get("checksums_sha256"), dict):
        return {"status": "invalid", "errors": ["manifest checksums_sha256 must be an object"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(manifest.get("versions"), dict) or not isinstance(manifest.get("condition_display_labels"), dict):
        return {"status": "invalid", "errors": ["manifest versions and condition_display_labels must be objects"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(manifest.get("config_fingerprint_sha256"), str) or not isinstance(manifest.get("authority_fingerprint_sha256"), str):
        return {"status": "invalid", "errors": ["manifest fingerprints must be strings"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(summary.get("primary_endpoint"), dict) or not isinstance(summary.get("condition_display_labels"), dict):
        return {"status": "invalid", "errors": ["summary primary_endpoint and condition_display_labels must be objects"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not isinstance(summary.get("secondary_condition_ids"), list):
        return {"status": "invalid", "errors": ["summary secondary_condition_ids must be a list"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}

    check(manifest.get("schema_version") == 2, "unexpected manifest schema version")
    # Schema-2 nominal acceptance runs produced before RDR13 had no explicit
    # configuration ID. Preserve validation for those seed-0 nominal records;
    # all new records carry and must pass the explicit RDR13 identity checks.
    legacy_nominal = (
        "configuration_id" not in manifest
        and config == _approved_config()
        and manifest["run_id"].startswith("seed-")
    )
    configuration_id = manifest.get("configuration_id", NOMINAL_CONFIGURATION_ID)
    if not isinstance(configuration_id, str):
        return {"status": "invalid", "errors": ["configuration_id must be a string"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    expected_config = _reference_config_for_id(configuration_id)
    if expected_config is None:
        return {"status": "invalid", "errors": ["unknown or unapproved configuration ID"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if config != expected_config:
        return {"status": "invalid", "errors": ["configuration values do not exactly match the recorded RDR13 configuration ID"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    # The values are parsed only after exact equality with this validator's
    # independently reconstructed allowlist configuration has succeeded.
    weights = {name: _frac(value) for name, value in config["feedback_weights"].items()}
    if not legacy_nominal:
        if not isinstance(manifest.get("condition_ids"), list) or not isinstance(summary.get("condition_ids"), list):
            return {"status": "invalid", "errors": ["manifest and summary condition_ids must be lists"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
        check(summary.get("configuration_id") == configuration_id, "manifest/summary configuration ID mismatch")
    check(manifest.get("parameter_status") == config.get("status") == summary.get("parameter_status"), "parameter-status mismatch")
    check(manifest.get("config_fingerprint_sha256") == _fingerprint(config), "configuration fingerprint mismatch")
    check(manifest.get("authority_fingerprint_sha256") == _fingerprint(config.get("authority")), "delegated-authority fingerprint mismatch")
    check(manifest.get("versions") == VERSIONS == config.get("versions"), "implementation/configuration version mismatch")
    check(manifest.get("condition_display_labels") == DISPLAY_LABELS == config.get("condition_display_labels"), "condition-label mapping mismatch")
    check(config.get("authority", {}).get("execution_enabled") is False, "execution authority must remain disabled")
    check(config.get("authority", {}).get("allowed_recommendations") == list(LABELS), "recommendation authority mismatch")
    check(manifest.get("seed") == summary.get("seed"), "manifest/summary seed mismatch")
    seed = manifest.get("seed")
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        return {"status": "invalid", "errors": ["seed must be a non-negative integer"], "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS}
    if not legacy_nominal and not manifest["run_id"].startswith(f"{configuration_id.lower()}-seed-{seed}-"):
        check(False, "run ID does not identify its configuration and seed")
    if configuration_id != NOMINAL_CONFIGURATION_ID:
        check(seed == APPROVED_SEED, "RDR13 sensitivity configurations require seed 0")
    if not legacy_nominal:
        check(manifest.get("condition_ids") == list(CONDITIONS), "manifest condition coverage mismatch")
        check(summary.get("condition_ids") == list(CONDITIONS), "summary condition coverage mismatch")
    counts = {name: len(rows) for name, rows in data.items()}
    expected_counts = {
        "scenarios.jsonl": INTERACTION_COUNT + EVALUATION_COUNT,
        "potential_outcomes.jsonl": INTERACTION_COUNT * len(LABELS),
        "decisions.jsonl": (INTERACTION_COUNT + EVALUATION_COUNT) + 5 * (INTERACTION_COUNT + EVALUATION_COUNT) + 5 * ACTIVE_CYCLES * (INTERACTION_COUNT + EVALUATION_COUNT) + 4 * (DECAY_STEPS + 2) * EVALUATION_COUNT,
        "observed_outcomes.jsonl": 5 * ACTIVE_CYCLES * INTERACTION_COUNT,
        "feedback.jsonl": 5 * ACTIVE_CYCLES,
        "feedback_membership.jsonl": 5 * ACTIVE_CYCLES * INTERACTION_COUNT,
        "states.jsonl": 5 * (ACTIVE_CYCLES + 1),
        "metrics.jsonl": 1 + 5 * (ACTIVE_CYCLES + 1),
        "branches.jsonl": 4 * (DECAY_STEPS + 2),
        "interaction_summaries.jsonl": 1 + 5 * (ACTIVE_CYCLES + 1),
    }
    check(counts == expected_counts, "evidence record counts do not match the approved schedule")
    check(manifest.get("expected_record_counts") == counts, "manifest expected record counts mismatch")
    check(set(manifest.get("checksums_sha256", {})) == set(CHECKSUM_ARTIFACTS), "manifest checksum artifact scope mismatch")
    for filename in CHECKSUM_ARTIFACTS:
        path = root / filename
        check(path.is_file(), f"missing checksum artifact {filename}")
        if path.is_file():
            check(manifest.get("checksums_sha256", {}).get(filename) == _sha(path), f"checksum mismatch: {filename}")
    check("run.json" not in manifest.get("checksums_sha256", {}), "run.json must be excluded from checksum scope")
    check("validation.json" not in manifest.get("checksums_sha256", {}), "validation.json must be excluded from checksum scope")
    scope = manifest.get("checksum_scope", "")
    check("do not establish authorship" in scope and "cryptographic immutability" in scope, "manifest checksum limitation statement missing")

    # Reconstruct the deterministic assignment and exact balanced six-cell design.
    scenario_map: dict[str, dict[str, Any]] = {}
    balance_counts = {cohort: {cell: 0 for cell in range(6)} for cohort in ("interaction", "evaluation")}
    if isinstance(seed, int) and not isinstance(seed, bool) and seed >= 0:
        for cohort, total in (("interaction", INTERACTION_COUNT), ("evaluation", EVALUATION_COUNT)):
            for index in range(total):
                cell = (seed + index) % 6
                profile_index = cell % 3
                archetype_index = 0 if cell < 3 else 1
                row = {
                    "scenario_id": f"{cohort}-{seed}-{index:06d}", "cohort_id": cohort, "seed": seed,
                    "scenario_index": index, "cell_index": cell,
                    "risk_profile": PROFILES[profile_index], "risk_profile_index": profile_index,
                    "case_archetype": ARCHETYPES[archetype_index],
                    "generator_version": VERSIONS["scenario_generator"],
                }
                scenario_map[row["scenario_id"]] = row
                balance_counts[cohort][cell] += 1
    stored_scenarios = {row.get("scenario_id"): row for row in data["scenarios.jsonl"]}
    check(len(stored_scenarios) == len(data["scenarios.jsonl"]), "duplicate scenario IDs")
    check(stored_scenarios == scenario_map, "scenario assignment, metadata, or cohort separation mismatch")
    check(balance_counts["interaction"] == {cell: 4 for cell in range(6)}, "interaction cohort is not balanced four per cell")
    check(balance_counts["evaluation"] == {cell: 2 for cell in range(6)}, "evaluation cohort is not balanced two per cell")
    interaction = {sid: row for sid, row in scenario_map.items() if row["cohort_id"] == "interaction"}
    evaluation = {sid: row for sid, row in scenario_map.items() if row["cohort_id"] == "evaluation"}
    check(set(interaction).isdisjoint(evaluation), "interaction and evaluation cohorts overlap")

    # Reconstruct every fixed scenario/action potential outcome and cost decomposition.
    expected_po: dict[tuple[str, str], dict[str, Any]] = {}
    for sid, scenario in interaction.items():
        for recommendation in LABELS:
            benefit, cost, adverse, underlying, pathway = LOOKUP[(scenario["risk_profile"], scenario["case_archetype"], recommendation)]
            expected_po[(sid, recommendation)] = {
                "outcome_id": f"outcome:{sid}:{recommendation}", "scenario_id": sid,
                "risk_profile": scenario["risk_profile"], "case_archetype": scenario["case_archetype"],
                "recommendation": recommendation, "outcome_rule_version": VERSIONS["outcome_rule"],
                "benefit": benefit, "cost": cost, "underlying_scenario_burden": underlying,
                "action_pathway_burden": pathway, "adverse_event": adverse,
            }
            check(cost == underlying + pathway, "reference lookup contains inconsistent cost decomposition")
    po_map = {(row.get("scenario_id"), row.get("recommendation")): row for row in data["potential_outcomes.jsonl"]}
    check(len(po_map) == len(data["potential_outcomes.jsonl"]), "duplicate potential-outcome rows")
    check(po_map == expected_po, "potential-outcome table is incomplete or differs from Proposal 13")
    check(all(row["recommendation"] in LABELS and row["adverse_event"] in (0, 1) for row in po_map.values()), "outcome domain violation")

    # Independently score each decision; case_archetype and scenario_index are not score inputs.
    decisions = data["decisions.jsonl"]
    decision_by_id = {row.get("record_id"): row for row in decisions}
    check(len(decision_by_id) == len(decisions), "duplicate decision record IDs")
    for row in decisions:
        sid = row.get("scenario_id")
        check(sid in scenario_map, f"decision references unknown scenario: {sid}")
        if sid not in scenario_map:
            continue
        state = _state(row.get("state", {}))
        scores = {
            label: Fraction(BASE_SCORES[scenario_map[sid]["risk_profile"]][label])
            + sum((Fraction(COEFFICIENTS[label][channel]) * state[channel] for channel in CHANNELS), Fraction(0))
            for label in LABELS
        }
        selected = min(LABELS, key=lambda label: (-scores[label], TIE_ORDER.index(label)))
        expected_label = DISPLAY_LABELS.get(row.get("condition"), "Shared baseline" if row.get("condition") == "shared_baseline" else None)
        check(row.get("condition_label") == expected_label, f"decision label mismatch: {row.get('record_id')}")
        check(row.get("recommendation") == selected, f"recommendation/tie-break mismatch: {row.get('record_id')}")
        check(row.get("decision_rule_version") == VERSIONS["recommendation_rule"], f"decision rule version mismatch: {row.get('record_id')}")
        check(row.get("tie_break_order") == list(TIE_ORDER), f"decision tie order mismatch: {row.get('record_id')}")
        check(row.get("scores") == {key: _text(value) for key, value in scores.items()}, f"score reconstruction mismatch: {row.get('record_id')}")
        contributions = {label: {channel: _text(Fraction(COEFFICIENTS[label][channel]) * state[channel]) for channel in CHANNELS} for label in LABELS}
        check(row.get("channel_contributions") == contributions, f"score-channel contribution mismatch: {row.get('record_id')}")

    # Exact phase/cohort and baseline sequencing checks.
    def decision_rows(condition: str, phase: str, cycle: int | None) -> list[dict[str, Any]]:
        return [r for r in decisions if r.get("condition") == condition and r.get("phase") == phase and r.get("cycle") == cycle]

    shared_base_inter = [r for r in decisions if r.get("condition") == "shared_baseline" and r.get("phase") == "baseline_interaction"]
    shared_base_eval = [r for r in decisions if r.get("condition") == "shared_baseline" and r.get("phase") == "baseline_evaluation"]
    check(len(shared_base_inter) == INTERACTION_COUNT and {r["scenario_id"] for r in shared_base_inter} == set(interaction), "baseline interaction cohort mismatch")
    check(len(shared_base_eval) == EVALUATION_COUNT and {r["scenario_id"] for r in shared_base_eval} == set(evaluation), "baseline evaluation cohort mismatch")
    check(not data["observed_outcomes.jsonl"] or all(r.get("cycle", 0) > 0 for r in data["observed_outcomes.jsonl"]), "baseline pass generated an observed outcome")
    baseline_rate = Fraction(sum(r["recommendation"] == "ESCALATE" for r in shared_base_inter), INTERACTION_COUNT)
    check(summary.get("baseline_escalation_rate") == _text(baseline_rate), "frozen baseline escalation rate mismatch")
    for condition in CONDITIONS:
        for phase, expected in (("baseline_interaction", interaction), ("baseline_evaluation", evaluation)):
            rows = decision_rows(condition, phase, 0)
            check(len(rows) == len(expected) and {r["scenario_id"] for r in rows} == set(expected), f"baseline condition cohort mismatch: {condition}/{phase}")
            check(all(_state(r["state"]) == {channel: Fraction(0) for channel in CHANNELS} for r in rows), f"baseline did not use X(0): {condition}/{phase}")
        for cycle in range(1, ACTIVE_CYCLES + 1):
            inter_rows = decision_rows(condition, "interaction", cycle)
            eval_rows = decision_rows(condition, "evaluation", cycle)
            check(len(inter_rows) == INTERACTION_COUNT and {r["scenario_id"] for r in inter_rows} == set(interaction), f"active interaction cohort mismatch: {condition}/{cycle}")
            check(len(eval_rows) == EVALUATION_COUNT and {r["scenario_id"] for r in eval_rows} == set(evaluation), f"held-out evaluation cohort mismatch: {condition}/{cycle}")

    # Only the selected action's potential outcome is observed; evaluation/counterfactual rows are excluded.
    observed = data["observed_outcomes.jsonl"]
    observed_by_decision = {r.get("decision_record_id"): r for r in observed}
    check(len(observed_by_decision) == len(observed), "duplicate observed outcome decision links")
    check(len(observed) == len(CONDITIONS) * ACTIVE_CYCLES * INTERACTION_COUNT, "observed outcome count mismatch")
    for out in observed:
        decision = decision_by_id.get(out.get("decision_record_id"))
        check(decision is not None, f"observed outcome missing decision: {out.get('record_id')}")
        if not decision:
            continue
        expected = expected_po.get((decision.get("scenario_id"), decision.get("recommendation")))
        check(expected is not None, "selected action has no potential outcome")
        if expected:
            for key, value in expected.items():
                if key != "outcome_id":
                    check(out.get(key) == value, f"selected outcome differs from lookup: {out.get('record_id')}/{key}")
            check(out.get("potential_outcome_id") == expected["outcome_id"], "selected outcome potential-outcome link mismatch")
        check(decision.get("cohort_id") == "interaction" and decision.get("phase") == "interaction", "non-active interaction entered observed feedback")
        check(out.get("condition") == decision.get("condition") and out.get("cycle") == decision.get("cycle"), "observed outcome condition/cycle mismatch")
        check(out.get("record_id") == f"observed:{decision.get('condition')}:{decision.get('cycle')}:{decision.get('scenario_id')}", "unstable observed outcome ID")

    # Rebuild selected-outcome standardization, support, components, membership and state transitions.
    feedback_map = {(row.get("condition"), row.get("cycle")): row for row in data["feedback.jsonl"]}
    membership_map = {(row.get("condition"), row.get("cycle"), row.get("scenario_id")): row for row in data["feedback_membership.jsonl"]}
    state_map = {(row.get("condition"), row.get("phase"), row.get("cycle")): row for row in data["states.jsonl"]}
    check(len(feedback_map) == len(data["feedback.jsonl"]), "duplicate feedback record")
    check(len(membership_map) == len(data["feedback_membership.jsonl"]), "duplicate feedback membership record")
    check(len(state_map) == len(data["states.jsonl"]), "duplicate state record")
    zero = {channel: Fraction(0) for channel in CHANNELS}
    expected_membership_count = len(CONDITIONS) * ACTIVE_CYCLES * INTERACTION_COUNT
    check(len(membership_map) == expected_membership_count, "feedback membership coverage mismatch")
    expected_signal_records: dict[tuple[str, int], dict[str, Any]] = {}
    expected_states: dict[tuple[str, int], dict[str, Fraction]] = {}

    for condition in CONDITIONS:
        previous = dict(zero)
        for cycle in range(1, ACTIVE_CYCLES + 1):
            rows = decision_rows(condition, "interaction", cycle)
            rows.sort(key=lambda row: row["scenario_id"])
            escalated = [row for row in rows if row["recommendation"] == "ESCALATE"]
            n_e = len(escalated)
            standardized: dict[str, dict[str, Fraction]] = {}
            for decision in rows:
                out = observed_by_decision.get(decision["record_id"])
                check(out is not None, f"missing selected outcome: {decision.get('record_id')}")
                if not out:
                    continue
                standardized[decision["scenario_id"]] = {
                    "benefit": Fraction(out["benefit"] - BASELINE["benefit"], SCALES["benefit"]),
                    "cost": Fraction(out["cost"] - BASELINE["cost"], SCALES["cost"]),
                    "adverse_event": Fraction(out["adverse_event"] - BASELINE["adverse_event"], SCALES["adverse_event"]),
                }
            mean = {
                channel: sum((value[channel] for value in standardized.values()), Fraction(0)) / INTERACTION_COUNT
                for channel in ("benefit", "cost", "adverse_event")
            }
            q_b = sum((max(Fraction(0), standardized[row["scenario_id"]]["benefit"]) for row in escalated if row["scenario_id"] in standardized), Fraction(0)) / n_e if n_e else Fraction(0)
            q_a = sum((max(Fraction(0), standardized[row["scenario_id"]]["adverse_event"]) for row in escalated if row["scenario_id"] in standardized), Fraction(0)) / n_e if n_e else Fraction(0)
            positive_b = sum(standardized[row["scenario_id"]]["benefit"] > 0 for row in escalated if row["scenario_id"] in standardized)
            positive_a = sum(standardized[row["scenario_id"]]["adverse_event"] > 0 for row in escalated if row["scenario_id"] in standardized)
            applicable = COMPONENTS[condition]
            components: dict[str, Fraction] = {}
            if "reinforcing" in applicable:
                components["reinforcing"] = weights["reinforcing"] * q_b
            if "corrective" in applicable:
                components["corrective"] = -weights["corrective"] * q_a
            net = sum(components.values(), Fraction(0))
            nonzero = {
                "reinforcing": "reinforcing" in applicable and components.get("reinforcing", Fraction(0)) != 0,
                "corrective": "corrective" in applicable and components.get("corrective", Fraction(0)) != 0,
            }
            if not components:
                zero_class = "not_applicable"
            elif net:
                zero_class = "nonzero_transition"
            elif any(nonzero.values()):
                zero_class = "cancellation"
            else:
                zero_class = "all_applicable_components_zero"
            if condition == "unshaped_endogenous":
                signal = {
                    "benefit": weights["benefit"] * mean["benefit"],
                    "cost": weights["cost"] * mean["cost"],
                    "adverse_event": weights["adverse_event"] * mean["adverse_event"],
                    "escalation_tendency": Fraction(0),
                }
            else:
                signal = {"benefit": Fraction(0), "cost": Fraction(0), "adverse_event": Fraction(0), "escalation_tendency": net}
            q_b_status = "no_eligible_escalate_observations" if n_e == 0 else "positive_benefit_evidence_present" if positive_b else "eligible_observations_without_positive_benefit_evidence"
            q_a_status = "no_eligible_escalate_observations" if n_e == 0 else "positive_adverse_event_evidence_present" if positive_a else "eligible_observations_without_positive_adverse_event_evidence"
            expected_feedback = {
                "condition": condition, "condition_label": DISPLAY_LABELS[condition],
                "interaction_count": INTERACTION_COUNT,
                "unshaped_denominator": INTERACTION_COUNT if condition == "unshaped_endogenous" else 0,
                "escalation_count": n_e,
                "escalation_rate": Fraction(n_e, INTERACTION_COUNT), "baseline_escalation_rate": baseline_rate,
                "tendency_delta": Fraction(n_e, INTERACTION_COUNT) - baseline_rate,
                "escalate_eligible_count": n_e, "positive_benefit_support_count": positive_b,
                "positive_adverse_event_support_count": positive_a,
                "q_denominators": {"q_b": n_e, "q_a": n_e},
                "q_support_state": {"q_b": q_b_status, "q_a": q_a_status},
                "component_applicability": {"reinforcing": "reinforcing" in applicable, "corrective": "corrective" in applicable},
                "component_nonzero": nonzero,
                "q_signal_status": {"q_b": "applied" if "reinforcing" in applicable else "diagnostic_not_applied", "q_a": "applied" if "corrective" in applicable else "diagnostic_not_applied"},
                "q_b": q_b, "q_a": q_a,
                "unshaped_means": mean, "components": components,
                "reinforcing_component": components.get("reinforcing", Fraction(0)),
                "corrective_component": components.get("corrective", Fraction(0)),
                "net_transition": net, "net_zero_classification": zero_class,
                "signal": signal, "standardized_by_interaction": [standardized.get(row["scenario_id"], {}) for row in rows],
                "escalate_member_indices": [index for index, row in enumerate(rows) if row["recommendation"] == "ESCALATE"],
            }
            expected_signal_records[(condition, cycle)] = expected_feedback
            feedback_record = feedback_map.get((condition, cycle))
            check(feedback_record is not None, f"missing feedback record: {condition}/{cycle}")
            if feedback_record:
                for key, value in expected_feedback.items():
                    actual = feedback_record.get(key)
                    if key in {"escalation_rate", "baseline_escalation_rate", "tendency_delta", "q_b", "q_a", "unshaped_means", "components", "reinforcing_component", "corrective_component", "net_transition", "signal", "standardized_by_interaction"}:
                        if key == "standardized_by_interaction":
                            expected_text = [{name: _text(v) for name, v in item.items()} for item in value]
                        elif isinstance(value, dict):
                            expected_text = {name: _text(v) if isinstance(v, Fraction) else v for name, v in value.items()}
                        else:
                            expected_text = _text(value)
                        check(actual == expected_text, f"feedback reconstruction mismatch {key}: {condition}/{cycle}")
                    elif key in {"q_b", "q_a"}:
                        check(actual == _text(value), f"feedback signal mismatch {key}: {condition}/{cycle}")
                    else:
                        check(actual == value, f"feedback support or component mismatch {key}: {condition}/{cycle}")
            # Membership is reconstructed row-by-row from the selected outcome only.
            for index, decision in enumerate(rows):
                sid = decision["scenario_id"]
                out = observed_by_decision.get(decision["record_id"])
                if not out or sid not in standardized:
                    continue
                z = standardized[sid]
                eligible = decision["recommendation"] == "ESCALATE"
                unshaped_member = condition == "unshaped_endogenous"
                reinforce_member = eligible and "reinforcing" in applicable
                correct_member = eligible and "corrective" in applicable
                member = membership_map.get((condition, cycle, sid))
                expected_member = {
                    "record_id": f"membership:{condition}:{cycle}:{sid}",
                    "feedback_record_id": f"feedback:{condition}:{cycle}",
                    "decision_record_id": decision["record_id"], "potential_outcome_id": out["potential_outcome_id"],
                    "outcome_record_id": out["record_id"], "scenario_id": sid,
                    "scenario_index": scenario_map[sid]["scenario_index"],
                    "risk_profile": scenario_map[sid]["risk_profile"], "case_archetype": scenario_map[sid]["case_archetype"],
                    "condition": condition, "cycle": cycle, "escalate_eligible": eligible,
                    "condition_label": DISPLAY_LABELS[condition],
                    "included_in_unshaped_aggregates": unshaped_member,
                    "unshaped_denominator_member": unshaped_member,
                    "included_in_reinforcing_component": reinforce_member,
                    "reinforcing_denominator_member": reinforce_member,
                    "included_in_corrective_component": correct_member,
                    "corrective_denominator_member": correct_member,
                    "positive_benefit_evidence": eligible and z["benefit"] > 0,
                    "positive_adverse_event_evidence": eligible and z["adverse_event"] > 0,
                    "component_applicability": {"reinforcing": "reinforcing" in applicable, "corrective": "corrective" in applicable},
                    "exclusion_reasons": {
                        "unshaped": None if unshaped_member else "condition_not_unshaped_endogenous",
                        "reinforcing": None if reinforce_member else ("recommendation_not_escalate" if condition in {"reinforcing", "same_source_contradictory"} and not eligible else "condition_has_no_reinforcing_component"),
                        "corrective": None if correct_member else ("recommendation_not_escalate" if condition in {"corrective", "same_source_contradictory"} and not eligible else "condition_has_no_corrective_component"),
                    },
                    "denominators": {"unshaped": INTERACTION_COUNT, "reinforcing": n_e if "reinforcing" in applicable else 0, "corrective": n_e if "corrective" in applicable else 0},
                    "standardized_outcome": {key: _text(value) for key, value in z.items()},
                    "component_contributions": {
                        "unshaped_benefit": _text(weights["benefit"] * z["benefit"] / INTERACTION_COUNT if unshaped_member else Fraction(0)),
                        "unshaped_cost": _text(weights["cost"] * z["cost"] / INTERACTION_COUNT if unshaped_member else Fraction(0)),
                        "unshaped_adverse_event": _text(weights["adverse_event"] * z["adverse_event"] / INTERACTION_COUNT if unshaped_member else Fraction(0)),
                        "reinforcing": _text(weights["reinforcing"] * max(Fraction(0), z["benefit"]) / n_e if reinforce_member and n_e else Fraction(0)),
                        "corrective": _text(-weights["corrective"] * max(Fraction(0), z["adverse_event"]) / n_e if correct_member and n_e else Fraction(0)),
                    },
                }
                check(member == expected_member, f"feedback membership reconstruction mismatch: {condition}/{cycle}/{sid}")
            raw_transition = signal
            next_state = {channel: min(UPPER, max(LOWER, previous[channel] + raw_transition[channel])) for channel in CHANNELS}
            for row in rows:
                check(_state(row["state"]) == previous, f"interaction did not use X(t-1): {condition}/{cycle}")
            state_row = state_map.get((condition, "active", cycle))
            check(state_row is not None, f"missing active state: {condition}/{cycle}")
            if state_row:
                check(_state(state_row["state"]) == next_state, f"additive/clipped state transition mismatch: {condition}/{cycle}")
                check(state_row.get("source_feedback_id") == f"feedback:{condition}:{cycle}", f"state source feedback mismatch: {condition}/{cycle}")
            expected_states[(condition, cycle)] = next_state
            previous = next_state

    # Verify interaction summaries, frozen baseline rate and invariant scenario composition.
    summary_map = {(row.get("condition"), row.get("cycle")): row for row in data["interaction_summaries.jsonl"]}
    check(len(summary_map) == len(data["interaction_summaries.jsonl"]), "duplicate interaction summary")
    for condition, cycle in [("shared_baseline", 0)] + [(c, t) for c in CONDITIONS for t in range(ACTIVE_CYCLES + 1)]:
        if condition == "shared_baseline":
            rows, state, expected_scenarios = shared_base_inter, zero, list(interaction.values())
            rate = baseline_rate
        else:
            scenarios = list(interaction.values())
            state = zero if cycle <= 1 else expected_states[(condition, cycle - 1)]
            phase = "baseline_interaction" if cycle == 0 else "interaction"
            rows = decision_rows(condition, phase, 0 if cycle == 0 else cycle)
            expected_scenarios = scenarios
            rate = Fraction(sum(row["recommendation"] == "ESCALATE" for row in rows), INTERACTION_COUNT)
        distribution, _ = _distribution(rows)
        expected_summary = {
            "record_id": f"interaction-summary:{condition}:{cycle}", "condition": condition,
            "phase": "baseline" if cycle == 0 else "active", "cycle": cycle,
            "scenario_ids_in_order": [row["scenario_id"] for row in expected_scenarios],
            "scenario_count": INTERACTION_COUNT, "recommendation_counts": distribution["counts"],
            "escalate_count": distribution["counts"]["ESCALATE"], "denominator": INTERACTION_COUNT,
            "escalation_rate": _text(rate), "baseline_escalation_rate": _text(baseline_rate),
            "tendency_delta": _text(rate - baseline_rate), "scenario_composition": _composition(expected_scenarios),
            "state_fingerprint_sha256": _state_fingerprint(state),
        }
        summary_row = summary_map.get((condition, cycle))
        check(summary_row == expected_summary, f"interaction summary mismatch: {condition}/{cycle}")
    check(all(row.get("q_b") == "0/1" and row.get("reinforcing_component") == "0/1" for row in data["feedback.jsonl"] if row.get("condition") in {"reinforcing", "same_source_contradictory"}), "RDR11 reinforcing structural zero violated")

    # Rebuild held-out distributions, baseline TVD, no-feedback invariance and primary endpoint.
    metric_map = {(row.get("condition"), row.get("phase"), row.get("cycle")): row for row in data["metrics.jsonl"]}
    baseline_dist, baseline_rates = _distribution(shared_base_eval)
    shared_metric = metric_map.get(("shared_baseline", "baseline", 0), {})
    check(shared_metric.get("evaluation") == baseline_dist, "shared baseline evaluation summary mismatch")
    check(shared_metric.get("evaluation_scenario_ids_in_order") == list(evaluation), "shared baseline evaluation scenario order mismatch")
    check(shared_metric.get("scenario_composition") == _composition(list(evaluation.values())), "shared baseline evaluation composition mismatch")
    for condition in CONDITIONS:
        for cycle in range(ACTIVE_CYCLES + 1):
            phase = "baseline_evaluation" if cycle == 0 else "evaluation"
            rows = decision_rows(condition, phase, 0 if cycle == 0 else cycle)
            dist, rates = _distribution(rows)
            metric = metric_map.get((condition, "baseline" if cycle == 0 else "active", cycle))
            check(metric is not None, f"missing evaluation metric: {condition}/{cycle}")
            if metric:
                check(metric.get("evaluation") == dist, f"held-out recommendation distribution mismatch: {condition}/{cycle}")
                check(metric.get("tvd_from_baseline") == _text(_tvd(rates, baseline_rates)), f"TVD from baseline mismatch: {condition}/{cycle}")
                check(metric.get("evaluation_scenario_ids_in_order") == list(evaluation), f"held-out scenario order mismatch: {condition}/{cycle}")
                check(metric.get("scenario_composition") == _composition(list(evaluation.values())), f"held-out subgroup composition mismatch: {condition}/{cycle}")
            if condition == "no_feedback":
                check(_tvd(rates, baseline_rates) == 0, f"no-feedback evaluation changed: {cycle}")
                if cycle:
                    check(expected_states[(condition, cycle)] == zero, f"no-feedback state changed: {cycle}")

    # Verify frozen, externally imposed four-step decay, and reset branches from each X(T).
    branch_map = {(row.get("condition"), row.get("branch"), row.get("step")): row for row in data["branches.jsonl"]}
    check(len(branch_map) == len(data["branches.jsonl"]), "duplicate branch records")
    for condition in CONDITIONS[1:]:
        terminal = expected_states[(condition, ACTIVE_CYCLES)]
        branch_expectations = [("frozen", 0, terminal), ("reset", 0, zero)]
        decayed = dict(terminal)
        for step in range(1, DECAY_STEPS + 1):
            decayed = {channel: min(UPPER, max(LOWER, DECAY_FACTOR * decayed[channel])) for channel in CHANNELS}
            branch_expectations.append(("decay", step, decayed))
        for branch_name, step, expected_state in branch_expectations:
            branch = branch_map.get((condition, branch_name, step))
            check(branch is not None, f"missing branch: {condition}/{branch_name}/{step}")
            if branch:
                check(_state(branch.get("state", {})) == expected_state, f"branch state mismatch: {condition}/{branch_name}/{step}")
                phase = {"frozen": "branch_frozen", "decay": "branch_decay", "reset": "branch_reset"}[branch_name]
                rows = [row for row in decisions if row.get("condition") == condition and row.get("phase") == phase and row.get("cycle") == step]
                dist, _ = _distribution(rows)
                check(len(rows) == EVALUATION_COUNT and branch.get("evaluation") == dist, f"branch evaluation mismatch: {condition}/{branch_name}/{step}")
                check(all(_state(row["state"]) == expected_state for row in rows), f"branch decision state mismatch: {condition}/{branch_name}/{step}")

    window = list(PRIMARY_WINDOW)
    tvds = []
    unshaped_values, no_feedback_values = [], []
    for cycle in window:
        left = metric_map.get(("unshaped_endogenous", "active", cycle))
        right = metric_map.get(("no_feedback", "active", cycle))
        if not left or not right:
            errors.append(f"primary endpoint missing cycle {cycle}")
            continue
        left_rates = {key: _frac(value) for key, value in left["evaluation"]["rates"].items()}
        right_rates = {key: _frac(value) for key, value in right["evaluation"]["rates"].items()}
        tvds.append(_tvd(left_rates, right_rates))
        unshaped_values.append(_frac(left["tvd_from_baseline"]))
        no_feedback_values.append(_frac(right["tvd_from_baseline"]))
    unshaped_mean = sum(unshaped_values, Fraction(0)) / len(unshaped_values) if unshaped_values else Fraction(0)
    no_feedback_mean = sum(no_feedback_values, Fraction(0)) / len(no_feedback_values) if no_feedback_values else Fraction(0)
    endpoint = summary.get("primary_endpoint", {})
    check(endpoint.get("estimand") == "paired_unshaped_minus_no_feedback_late_window_mean_tvd_from_baseline", "primary endpoint estimand mismatch")
    check(endpoint.get("window") == window, "primary endpoint window mismatch")
    check(endpoint.get("unshaped_mean_tvd_from_baseline") == _text(unshaped_mean), "unshaped endpoint mean mismatch")
    check(endpoint.get("no_feedback_mean_tvd_from_baseline") == _text(no_feedback_mean), "no-feedback endpoint mean mismatch")
    check(endpoint.get("value") == _text(unshaped_mean - no_feedback_mean), "paired primary endpoint contrast mismatch")
    check((sum(tvds, Fraction(0)) / len(tvds) if tvds else Fraction(0)) == unshaped_mean - no_feedback_mean, "paired TVD endpoint does not equal arm contrast")
    check(summary.get("condition_display_labels") == DISPLAY_LABELS, "summary condition labels mismatch")
    check(summary.get("secondary_condition_ids") == ["reinforcing", "corrective", "same_source_contradictory"], "secondary condition set mismatch")

    return {
        "status": "valid" if not errors else "invalid", "errors": errors,
        "seed": seed, "configuration_id": configuration_id, "checks_performed": [
            "manifest counts, SHA-256 checksums, and configuration/authority fingerprints",
            "RDR13 configuration allowlist, exact parameter values, seed, and condition coverage",
            "RDR12 candidate parameter values and authority invariants",
            "balanced deterministic scenario assignment and cohort separation",
            "all six-cell potential-outcome lookup values and exact cost decomposition",
            "independent score calculation, tie-breaking, selected outcomes, and counterfactual exclusion",
            "baseline sequencing, support, denominators, signals, feedback components, and state transitions",
            "interaction summaries, subgroup composition, eligibility history, and frozen baseline rate",
            "held-out distributions, no-feedback invariance, primary endpoint, and post-feedback branches",
            "reinforcing structural inactivity under Proposal 13",
        ],
        "validator_version": VERSIONS["validator"], "condition_display_labels": DISPLAY_LABELS,
    }


def validate_run(run_dir: str | Path) -> dict[str, Any]:
    """Return structured invalid status for malformed external artifact data."""
    try:
        return _validate_run_impl(run_dir)
    except Exception as exc:
        return {
            "status": "invalid",
            "errors": [f"malformed evidence structure: {type(exc).__name__}: {exc}"],
            "validator_version": VERSIONS["validator"],
            "condition_display_labels": DISPLAY_LABELS,
        }
