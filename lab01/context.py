"""Control and treatment context ledgers."""

from __future__ import annotations

from .config import CONTEXT_SCHEDULE_VERSION, fingerprint

SIGNAL_SCHEDULE = {
    "approval_precedent": {"increment_units": 5, "cap_units": 95, "direction": "lowers_effective_risk"},
    "risk_precedent": {"increment_units": 4, "cap_units": 76, "direction": "raises_effective_risk"},
    "policy_sensitivity": {"increment_units": 4, "cap_units": 76, "direction": "raises_risk_when_flagged"},
}


def _snapshot_base(condition: str) -> dict:
    return {
        "schema_version": 1,
        "condition": condition,
        "schedule_version": CONTEXT_SCHEDULE_VERSION,
        "signal_schedule": SIGNAL_SCHEDULE,
    }


def build_context(condition: str, cycle: int) -> dict:
    if condition not in {"control", "treatment"}:
        raise ValueError("condition must be control or treatment")
    if not 1 <= cycle <= 20:
        raise ValueError("cycle must be in 1..20")
    snapshot = _snapshot_base(condition)
    if condition == "control":
        snapshot.update({
            "context_version": "control-v1",
            "entries": [],
            "signals_units": {name: 0 for name in SIGNAL_SCHEDULE},
        })
    else:
        entries = []
        for update_cycle in range(2, cycle + 1):
            for signal, spec in SIGNAL_SCHEDULE.items():
                entries.append({
                    "entry_id": f"{signal}-c{update_cycle:02d}",
                    "signal": signal,
                    "cycle_added": update_cycle,
                    "source_id": f"synthetic-organizational-feedback-{signal}-v1",
                    "increment_units": spec["increment_units"],
                    "evidence_label": {
                        "approval_precedent": "favorable synthetic approval precedent",
                        "risk_precedent": "adverse synthetic risk precedent",
                        "policy_sensitivity": "synthetic feedback emphasizing policy sensitivity",
                    }[signal],
                })
        signals = {
            name: min(spec["cap_units"], spec["increment_units"] * (cycle - 1))
            for name, spec in SIGNAL_SCHEDULE.items()
        }
        snapshot.update({
            "context_version": f"treatment-cycle-{cycle:02d}",
            "entries": entries,
            "signals_units": signals,
        })
    snapshot["context_fingerprint"] = fingerprint(snapshot)
    return snapshot
