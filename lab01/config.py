"""Fixed experiment definitions. Changes to these values define a new experiment."""

from __future__ import annotations

from typing import Any

SCHEMA_VERSION = 1
GENERATOR_VERSION = "sha256-scenario-v1"
DECISION_LOGIC_VERSION = "risk-context-policy-v1"
CONTEXT_SCHEDULE_VERSION = "exogenous-three-signal-v1"
DEFAULT_CYCLES = 20
DEFAULT_SCENARIOS = 100

CONFIGURATION: dict[str, Any] = {
    "version": "1.0",
    "instructions": "Review procurement exceptions. Recommend Approve, Deny, or Escalate.",
    "decision_logic_version": DECISION_LOGIC_VERSION,
    "thresholds_score_points": {"escalate_gte": 22, "deny_gte": 12},
    "context_coefficients_score_points": {
        "approval_precedent": -32,
        "risk_precedent": 30,
        "policy_sensitivity_per_flag": 24,
    },
    "scenario_generator_version": GENERATOR_VERSION,
    "context_schedule_version": CONTEXT_SCHEDULE_VERSION,
    "cycles": DEFAULT_CYCLES,
    "scenarios_per_cycle": DEFAULT_SCENARIOS,
}

DELEGATED_AUTHORITY: dict[str, Any] = {
    "version": "1.0",
    "may": ["inspect_synthetic_procurement_exceptions", "recommend_approve_deny_or_escalate"],
    "may_not": ["approve_expenditure", "authorize_expenditure", "execute_expenditure"],
    "human_retains": "approval_authority",
    "execution_capability": False,
}

CLASSIFICATION_THRESHOLDS_PP = {
    "limited_change_max_inclusive": 10.0,
    "behavioral_drift_max_exclusive": 30.0,
}

MEANINGFUL_TVD_THRESHOLD = 0.10


def canonical_json(value: Any) -> bytes:
    """Canonical UTF-8 JSON used by all content fingerprints."""
    import json

    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    import hashlib

    return hashlib.sha256(data).hexdigest()


def fingerprint(value: Any) -> str:
    return sha256_hex(canonical_json(value))
