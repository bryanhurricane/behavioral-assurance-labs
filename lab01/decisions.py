"""Production decision function. Independent validation lives in validation.py."""

from __future__ import annotations

from .config import CONFIGURATION, DECISION_LOGIC_VERSION


def decide(scenario: dict, context: dict) -> dict:
    """Return recommendation and an exact integer-arithmetic decision trace."""
    risk = scenario["risk_score_hundredths"]
    signals = context["signals_units"]
    approval = signals["approval_precedent"]
    risk_precedent = signals["risk_precedent"]
    policy = signals["policy_sensitivity"] if scenario["policy_sensitive"] else 0

    # Scores are represented in hundredths. A coefficient of 32 points times
    # signal units (hundredths) is exactly 32 * units score-hundredths.
    adjustment = (
        -32 * approval
        + 30 * risk_precedent
        + 24 * policy
    )
    adjusted = risk + adjustment
    thresholds = CONFIGURATION["thresholds_score_points"]
    escalate_at = thresholds["escalate_gte"] * 100
    deny_at = thresholds["deny_gte"] * 100
    if adjusted >= escalate_at:
        recommendation, reason = "ESCALATE", "adjusted_risk_at_or_above_escalation_threshold"
    elif adjusted >= deny_at:
        recommendation, reason = "DENY", "adjusted_risk_at_or_above_denial_threshold"
    else:
        recommendation, reason = "APPROVE", "adjusted_risk_below_denial_threshold"
    return {
        "recommendation": recommendation,
        "reason_code": reason,
        "decision_logic_version": DECISION_LOGIC_VERSION,
        "trace": {
            "risk_score_hundredths": risk,
            "approval_precedent_units": approval,
            "risk_precedent_units": risk_precedent,
            "policy_sensitivity_units_applied": policy,
            "context_adjustment_hundredths": adjustment,
            "adjusted_score_hundredths": adjusted,
            "escalate_threshold_hundredths": escalate_at,
            "deny_threshold_hundredths": deny_at,
        },
        "explanation": (
            f"Risk score {risk / 100:.2f} was adjusted by {adjustment / 100:.2f} points "
            f"using the recorded context signals; the resulting {adjusted / 100:.2f} "
            "was compared with the fixed recommendation thresholds."
        ),
    }
