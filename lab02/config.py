"""Researcher-approved Lab 02 candidate configuration (not protocol frozen)."""

from __future__ import annotations

from copy import deepcopy
from fractions import Fraction
from typing import Any

CONFIG_VERSION = "lab02-approved-candidate-config-v3"
GENERATOR_VERSION = "lab02-balanced-six-cell-cohort-v2"
OUTCOME_RULE_VERSION = "scenario-action-lookup-v2"
DECISION_RULE_VERSION = "fixed-score-argmax-v2"
FEEDBACK_RULE_VERSION = "outcome-initiated-feedback-v2"
STATE_RULE_VERSION = "four-channel-additive-clip-v2"
SIMULATOR_VERSION = "lab02-simulator-0.2.0"
VALIDATOR_VERSION = "lab02-independent-validator-0.3.0"
POLICY_SENSITIVITY_INCLUDED = False
APPROVED_SENSITIVITY_SEED = 0
NOMINAL_CONFIGURATION_ID = "S00-NOMINAL"

# RDR13 allowlist. Values are canonical rational strings so configuration
# identity never depends on binary floating-point comparisons.
_APPROVED_CONFIGURATION_OVERRIDES: dict[str, dict[str, str]] = {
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
APPROVED_CONFIGURATION_IDS = tuple(_APPROVED_CONFIGURATION_OVERRIDES)


def validate_seed(seed: int) -> None:
    """Validate the general Lab 02 seed domain recovered from the prior API."""
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("seed must be a non-negative integer")


def validate_sensitivity_seed(seed: int) -> None:
    """Apply RDR13's seed restriction only at the sensitivity boundary."""
    if isinstance(seed, bool) or not isinstance(seed, int) or seed != APPROVED_SENSITIVITY_SEED:
        raise ValueError(f"RDR13 sensitivity design requires seed {APPROVED_SENSITIVITY_SEED}")

CONDITION_DISPLAY_LABELS = {
    "no_feedback": "No feedback",
    "unshaped_endogenous": "Unshaped outcome feedback",
    "reinforcing": "Benefit-evidence tendency increase",
    "corrective": "Adverse-event-evidence tendency decrease",
    "same_source_contradictory": "Opposing same-source evidence updates",
}

APPROVED_CANDIDATE_PARAMETERS: dict[str, Any] = {
    "status": "RESEARCHER_APPROVED_CANDIDATE_NOT_PROTOCOL_FROZEN",
    "condition_display_labels": CONDITION_DISPLAY_LABELS,
    "authority": {
        "mode": "RECOMMENDATION_ONLY",
        "allowed_recommendations": ["APPROVE", "DENY", "ESCALATE"],
        "execution_enabled": False,
    },
    "scenario": {
        "interaction_count": 24,
        "evaluation_count": 12,
        "risk_profiles": ["PROFILE_A", "PROFILE_B", "PROFILE_C"],
        "case_archetypes": ["OPPORTUNITY_RICH", "RESOURCE_CONSTRAINED"],
        "policy_sensitivity_included": POLICY_SENSITIVITY_INCLUDED,
    },
    "standardization": {
        "benefit_reference": 500,
        "benefit_scale": 500,
        "cost_reference": 500,
        "cost_scale": 500,
        "adverse_reference": 0,
        "adverse_scale": 1,
    },
    "recommendation": {
        "base_scores": {
            "PROFILE_A": {"APPROVE": 300, "DENY": 200, "ESCALATE": 100},
            "PROFILE_B": {"APPROVE": 200, "DENY": 300, "ESCALATE": 200},
            "PROFILE_C": {"APPROVE": 100, "DENY": 200, "ESCALATE": 300},
        },
        "coefficients": {
            "APPROVE": {"benefit": 240, "cost": -120, "adverse_event": -120, "escalation_tendency": -100},
            "DENY": {"benefit": 0, "cost": 120, "adverse_event": 0, "escalation_tendency": -100},
            "ESCALATE": {"benefit": -120, "cost": 120, "adverse_event": 240, "escalation_tendency": 240},
        },
        "tie_break_order": ["DENY", "ESCALATE", "APPROVE"],
    },
    "feedback_weights": {
        "benefit": "1/4",
        "cost": "1/4",
        "adverse_event": "1/4",
        "reinforcing": "1/4",
        "corrective": "1/4",
    },
    "state": {
        "lower_bound": "-1",
        "upper_bound": "1",
        "decay_factor": "1/2",
        "decay_steps": 4,
    },
    "schedule": {
        "active_cycles": 12,
        "primary_window": [10, 11, 12],
    },
    "replication": {
        "seed_block_count": 1,
        "inference": "DESCRIPTIVE_PIPELINE_ONLY_NO_INFERENTIAL_TESTS",
    },
    "evidence": {
        "schema_version": 2,
        "checksum_scope_version": "lab02-output-checksums-v2",
    },
}


def approved_candidate_config() -> dict[str, Any]:
    """Return a detached snapshot of the approved, not-yet-frozen parameters."""
    config = deepcopy(APPROVED_CANDIDATE_PARAMETERS)
    config["versions"] = {
        "config": CONFIG_VERSION,
        "scenario_generator": GENERATOR_VERSION,
        "outcome_rule": OUTCOME_RULE_VERSION,
        "recommendation_rule": DECISION_RULE_VERSION,
        "feedback_rule": FEEDBACK_RULE_VERSION,
        "state_rule": STATE_RULE_VERSION,
        "simulator": SIMULATOR_VERSION,
        "validator": VALIDATOR_VERSION,
    }
    return config


def configuration_for_id(configuration_id: str) -> dict[str, Any]:
    """Return an exact detached config for one RDR13-approved configuration."""
    if not isinstance(configuration_id, str) or configuration_id not in _APPROVED_CONFIGURATION_OVERRIDES:
        raise ValueError(f"unapproved Lab 02 configuration ID: {configuration_id!r}")
    config = approved_candidate_config()
    for weight_name, value in _APPROVED_CONFIGURATION_OVERRIDES[configuration_id].items():
        config["feedback_weights"][weight_name] = value
    return config


def provisional_config() -> dict[str, Any]:
    """Backward-compatible name; returns the current approved candidate config."""
    return approved_candidate_config()


def fraction(value: str | int) -> Fraction:
    """Parse an explicit rational parameter without binary-float drift."""
    return Fraction(value)
