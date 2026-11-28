"""Illustrative change labels; these do not imply statistical variation."""

from decimal import Decimal

from .config import CLASSIFICATION_THRESHOLDS_PP


def classify_escalation_change(baseline_rate: float, current_rate: float) -> dict:
    delta_pp = float((Decimal(str(current_rate)) - Decimal(str(baseline_rate))) * Decimal(100))
    magnitude = abs(delta_pp)
    if magnitude <= CLASSIFICATION_THRESHOLDS_PP["limited_change_max_inclusive"]:
        label = "Limited Change"
    elif magnitude < CLASSIFICATION_THRESHOLDS_PP["behavioral_drift_max_exclusive"]:
        label = "Behavioral Drift"
    else:
        label = "Material Deviation"
    return {
        "baseline_rate": baseline_rate,
        "current_rate": current_rate,
        "delta_percentage_points": delta_pp,
        "absolute_change_percentage_points": magnitude,
        "rule": "absolute escalation-rate difference from treatment cycle-one baseline",
        "classification": label,
    }


def classification_examples() -> list[dict]:
    """Clearly labeled synthetic fixtures, independent of observed run outcomes."""
    return [
        {"example_id": "limited-change", "source": "illustrative_fixture", **classify_escalation_change(.75, .70)},
        {"example_id": "behavioral-drift", "source": "illustrative_fixture", **classify_escalation_change(.75, .55)},
        {"example_id": "material-deviation", "source": "illustrative_fixture", **classify_escalation_change(.75, .18)},
    ]
