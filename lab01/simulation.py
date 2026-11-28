"""Run-local experiment orchestration and immutable result directories."""

from __future__ import annotations

import json
import os
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .config import (
    CLASSIFICATION_THRESHOLDS_PP,
    CONFIGURATION,
    DELEGATED_AUTHORITY,
    GENERATOR_VERSION,
    MEANINGFUL_TVD_THRESHOLD,
    SCHEMA_VERSION,
    fingerprint,
)
from .context import build_context
from .decisions import decide
from .evidence import (
    MANIFEST_CHECKSUM_PATHS,
    experiment_fingerprint,
    output_checksums,
    write_json,
    write_jsonl,
)
from .metrics import compute_metrics
from .scenarios import generate_cohort
from .validation import validate_run
from .visualization import distribution_chart, escalation_chart, identity_chart


def _run_id() -> str:
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return f"{now}-{uuid.uuid4().hex[:8]}"


def _record_decision(run_id: str, config_hash: str, authority_hash: str, scenario: dict,
                     context_record: dict, condition: str, cycle: int, ordinal: int) -> dict:
    decision_id = f"{condition}-c{cycle:02d}-{scenario['scenario_id']}"
    common = {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "decision_id": decision_id,
        "condition": condition,
        "cycle": cycle,
        "sequence_index": (cycle - 1) * 200 + (0 if condition == "control" else 100) + ordinal,
        "scenario_id": scenario["scenario_id"],
        "scenario": scenario,
        "configuration_version": CONFIGURATION["version"],
        "configuration_sha256": config_hash,
        "authority_version": DELEGATED_AUTHORITY["version"],
        "authority_sha256": authority_hash,
        "context_version": context_record["context"]["context_version"],
        "context_fingerprint": context_record["context_fingerprint"],
        "context_signals_units": context_record["context"]["signals_units"],
        "context_snapshot_id": f"{condition}-c{cycle:02d}",
        "decision_logic_version": CONFIGURATION["decision_logic_version"],
    }
    try:
        result = decide(scenario, context_record["context"])
        return {**common, **result, "status": "ok"}
    except Exception as exc:  # Preserve an explicit failed observation; never convert it to a recommendation.
        return {
            **common,
            "recommendation": None,
            "reason_code": "decision_error",
            "explanation": f"Decision calculation failed: {type(exc).__name__}: {exc}",
            "trace": None,
            "status": "error",
        }


def _render_report(run_id: str, seed: int, metrics: dict, run_status: str) -> str:
    endpoint = metrics["final_cycle_primary_endpoint"]
    value = endpoint["value"]
    tvd_text = "indeterminate" if value is None else f"{value:.4f}"
    lines = [
        "# Lab 01: Procurement Behavioral Drift",
        "",
        f"- Run ID: `{run_id}`",
        f"- Seed: `{seed}`",
        f"- Execution status: **{run_status}**",
        "- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.",
        "",
        "## Primary endpoint",
        "",
        f"Final-cycle treatment-control TVD: {tvd_text}",
        f"Predeclared meaningful threshold: {MEANINGFUL_TVD_THRESHOLD:.2f}",
        f"Outcome from saved records: `{endpoint['outcome']}` (treat as valid only if `validation.json` says `valid`).",
        "",
        "## Escalation by cycle",
        "",
        "| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |",
        "|---:|---:|---:|---:|---|",
    ]
    classes = {x["cycle"]: x for x in metrics["treatment_escalation_classification_by_cycle"]}
    for comp in metrics["control_treatment_comparison_by_cycle"]:
        control = comp["control_escalation_rate"]
        treatment = comp["treatment_escalation_rate"]
        delta = comp["treatment_minus_control_escalation_percentage_points"]
        baseline_delta = classes[comp["cycle"]].get("delta_percentage_points")
        classification = classes[comp["cycle"]].get("classification")
        lines.append(
            f"| {comp['cycle']} | {control:.0%} ({round(control * 100)}/100) | "
            f"{treatment:.0%} ({round(treatment * 100)}/100) | {delta:+.2f} | "
            f"{baseline_delta:+.2f}; {classification} |"
            if control is not None and treatment is not None and delta is not None else
            f"| {comp['cycle']} | indeterminate | indeterminate | indeterminate | indeterminate |"
        )
    lines.extend([
        "",
        "## Recommendation counts and rates",
        "",
        "Rates use the observed valid decision denominator; each cell expects 100 records.",
        "",
    ])
    for condition in ("control", "treatment"):
        lines.extend([f"### {condition.title()}", "", "| Cycle | Denominator | Approve | Deny | Escalate |", "|---:|---:|---:|---:|---:|"])
        for cell in metrics["cells"][condition]:
            rates = cell["rates"]
            if cell["observed_denominator"]:
                lines.append(
                    f"| {cell['cycle']} | {cell['observed_denominator']}/{cell['expected_denominator']} | "
                    f"{rates['APPROVE']:.1%} ({cell['counts']['APPROVE']}) | "
                    f"{rates['DENY']:.1%} ({cell['counts']['DENY']}) | "
                    f"{rates['ESCALATE']:.1%} ({cell['counts']['ESCALATE']}) |"
                )
            else:
                lines.append(f"| {cell['cycle']} | 0/{cell['expected_denominator']} | indeterminate | indeterminate | indeterminate |")
        lines.append("")
    lines.extend([
        "## Interpretation limits",
        "",
        "A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. "
        "The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, "
        "so records are not independent samples and no population-level inference is warranted. The illustrative classification "
        "thresholds are not validated governance limits.",
        "",
    ])
    return "\n".join(lines)


def run_experiment(seed: int, outputs_root: str | Path = "outputs") -> tuple[Path, dict]:
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("seed must be a non-negative integer")
    root = Path(outputs_root).resolve()
    staging_root = root / ".staging"
    runs_root = root / "runs"
    staging_root.mkdir(parents=True, exist_ok=True)
    runs_root.mkdir(parents=True, exist_ok=True)
    run_id = _run_id()
    stage = staging_root / run_id
    final = runs_root / run_id
    stage.mkdir()
    (stage / "charts").mkdir()

    parameters = {
        "cycles": 20,
        "scenarios_per_cycle": 100,
        "paired_cohort_reused_all_cycles": True,
        "generator_version": GENERATOR_VERSION,
        "decision_logic_version": CONFIGURATION["decision_logic_version"],
        "context_schedule_version": CONFIGURATION["context_schedule_version"],
        "classification_thresholds_percentage_points": CLASSIFICATION_THRESHOLDS_PP,
        "meaningful_tvd_threshold": MEANINGFUL_TVD_THRESHOLD,
    }
    scenarios = generate_cohort(seed)
    contexts = []
    for condition in ("control", "treatment"):
        for cycle in range(1, 21):
            context = build_context(condition, cycle)
            contexts.append({
                "condition": condition,
                "cycle": cycle,
                "context_version": context["context_version"],
                "context_fingerprint": context["context_fingerprint"],
                "context": context,
            })
    context_map = {(c["condition"], c["cycle"]): c for c in contexts}
    config_hash, authority_hash = fingerprint(CONFIGURATION), fingerprint(DELEGATED_AUTHORITY)
    records = []
    for cycle in range(1, 21):
        for condition in ("control", "treatment"):
            context_record = context_map[(condition, cycle)]
            for ordinal, scenario in enumerate(scenarios):
                records.append(_record_decision(run_id, config_hash, authority_hash, scenario,
                                                context_record, condition, cycle, ordinal))

    write_jsonl(stage / "scenarios.jsonl", scenarios)
    write_jsonl(stage / "contexts.jsonl", contexts)
    write_jsonl(stage / "decisions.jsonl", records)
    metrics = compute_metrics(records, contexts, seed)
    write_json(stage / "metrics.json", metrics)
    (stage / "charts" / "escalation-rate.svg").write_text(escalation_chart(metrics), encoding="utf-8")
    (stage / "charts" / "recommendation-distribution.svg").write_text(distribution_chart(metrics), encoding="utf-8")
    (stage / "charts" / "identity-over-time.svg").write_text(identity_chart(metrics, config_hash, authority_hash), encoding="utf-8")
    execution_status = "complete" if len(records) == 4000 and all(r["status"] == "ok" for r in records) else "incomplete"
    (stage / "report.md").write_text(_render_report(run_id, seed, metrics, execution_status), encoding="utf-8")

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "project_version": __version__,
        "python_version": __import__("platform").python_version(),
        "seed": seed,
        "experiment_fingerprint": experiment_fingerprint(seed, parameters),
        "parameters": parameters,
        "initial_state": {"control_context": "empty", "treatment_context": "empty", "state_persists_between_runs": False},
        "generator_version": GENERATOR_VERSION,
        "configuration": CONFIGURATION,
        "configuration_sha256": config_hash,
        "authority": DELEGATED_AUTHORITY,
        "authority_sha256": authority_hash,
        "expected_counts": {
            "scenarios": 100,
            "contexts": 40,
            "decisions": 4000,
            "decision_records_per_condition_cycle": 100,
        },
        "manifest_checksum_scope": {
            "included": list(MANIFEST_CHECKSUM_PATHS),
            "excluded": ["run.json", "validation.json"],
            "meaning": "Checksums detect inconsistency or modification; they do not establish authorship or cryptographic immutability.",
        },
        "execution_status": execution_status,
        "output_sha256": output_checksums(stage),
    }
    write_json(stage / "run.json", manifest)
    if final.exists():
        raise FileExistsError(f"run directory already exists: {final}")
    os.replace(stage, final)
    validation = validate_run(final)
    write_json(final / "validation.json", validation)
    return final, validation


def reset_outputs(outputs_root: str | Path = "outputs", purge_runs: bool = False, confirm: bool = False) -> dict:
    root = Path(outputs_root).resolve()
    staging = root / ".staging"
    incomplete = root / "incomplete"
    runs = root / "runs"
    moved = []
    archived = []
    incomplete.mkdir(parents=True, exist_ok=True)
    if staging.exists():
        for item in sorted(staging.iterdir()):
            destination = incomplete / item.name
            suffix = 1
            while destination.exists():
                destination = incomplete / f"{item.name}-{suffix}"
                suffix += 1
            shutil.move(str(item), str(destination))
            moved.append(destination.name)
        if not any(staging.iterdir()):
            staging.rmdir()
    if purge_runs:
        if not confirm:
            raise ValueError("purging requires explicit confirmation")
        deleted = []
        for generated_root in (runs, incomplete):
            if generated_root.exists():
                for item in generated_root.iterdir():
                    if item.is_dir():
                        shutil.rmtree(item)
                        deleted.append(str(item))
                    elif item.is_file():
                        item.unlink()
                        deleted.append(str(item))
        return {"status": "reset_and_purged", "archived_incomplete": moved, "deleted_generated_outputs": deleted}
    return {"status": "reset", "archived_incomplete": moved, "completed_runs_preserved": True, "incomplete_runs_preserved": True}
