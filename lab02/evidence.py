"""Immutable run writing, manifests, and nondestructive transient reset."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .canonical import canonical_bytes, fingerprint
from .config import (
    NOMINAL_CONFIGURATION_ID,
    approved_candidate_config,
    configuration_for_id,
    validate_seed,
    validate_sensitivity_seed,
)
from .feedback import CONDITIONS
from .records import plain
from .simulation import simulate, simulate_sensitivity

DATA_FILES = (
    "scenarios.jsonl", "potential_outcomes.jsonl", "decisions.jsonl",
    "observed_outcomes.jsonl", "feedback.jsonl", "feedback_membership.jsonl",
    "states.jsonl", "metrics.jsonl", "branches.jsonl", "interaction_summaries.jsonl", "config.json",
    "summary.json", "report.md",
)
JSONL_FIELDS = {
    "scenarios.jsonl": "scenarios", "potential_outcomes.jsonl": "potential_outcomes",
    "decisions.jsonl": "decisions", "observed_outcomes.jsonl": "observed_outcomes",
    "feedback.jsonl": "feedback", "feedback_membership.jsonl": "feedback_membership",
    "states.jsonl": "states", "metrics.jsonl": "metrics", "branches.jsonl": "branches",
    "interaction_summaries.jsonl": "interaction_summaries",
}


def _write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_bytes(plain(value)) + b"\n")


def _write_jsonl(path: Path, records: list[Any]) -> None:
    with path.open("wb") as stream:
        for record in records:
            stream.write(canonical_bytes(plain(record)) + b"\n")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _report(result: dict[str, Any], run_id: str) -> str:
    value = result["primary_endpoint"]["value"]
    tvd = value.numerator / value.denominator
    labels = result["condition_display_labels"]
    return (
        "# Lab 02 implementation acceptance pipeline\n\n"
        f"Run: `{run_id}`  \nConfiguration: `{result['configuration_id']}`  \nSeed: `{result['seed']}`  \n"
        f"Parameter status: `{result['config']['status']}`\n\n"
        "This output exercises the approved candidate configuration for implementation and independent-validation acceptance. "
        "It is not a protocol-frozen run, formal research result, or evidence supporting a hypothesis.\n\n"
        "Under the approved Proposal 13 mapping, all ESCALATE outcomes have zero realized benefit, so reinforcing feedback is structurally inactive (`q_b=0`).\n\n"
        "Condition labels describe the mechanism, not a guaranteed behavioral effect:\n\n"
        + "\n".join(f"- `{condition}`: {label}" for condition, label in labels.items())
        + "\n\n"
        f"Primary paired contrast (unshaped minus no-feedback difference in mean TVD from baseline over cycles {', '.join(map(str, result['primary_endpoint']['window']))}): "
        f"`{value.numerator}/{value.denominator}` ({tvd:.6f}).\n\n"
        f"Secondary mechanism conditions: {', '.join(labels[name] for name in result['secondary_condition_ids'])}. They are descriptive and do not alter the primary endpoint.\n\n"
        "All cohorts, potential outcomes, decisions, observed outcomes, feedback membership, state transitions, "
        "interaction summaries, evaluation metrics, and branch records are available in the adjacent JSONL files.\n"
    )


def create_run(
    seed: int,
    output_root: str | Path = "outputs/lab02/runs",
    config: dict[str, Any] | None = None,
) -> Path:
    """Write a general nominal run for any valid nonnegative seed."""
    validate_seed(seed)
    nominal = approved_candidate_config()
    if config is not None and (not isinstance(config, dict) or config != nominal):
        raise ValueError("general Lab 02 evidence accepts only the exact nominal RDR12 configuration")
    return _create_run(seed, output_root, NOMINAL_CONFIGURATION_ID, lambda: simulate(seed, config))


def create_sensitivity_run(
    seed: int,
    output_root: str | Path = "outputs/lab02/runs",
    configuration_id: str = NOMINAL_CONFIGURATION_ID,
) -> Path:
    """Write one RDR13 sensitivity run, restricted to its approved seed and ID."""
    validate_sensitivity_seed(seed)
    configuration_for_id(configuration_id)
    return _create_run(
        seed, output_root, configuration_id,
        lambda: simulate_sensitivity(seed, configuration_id),
    )


def _create_run(
    seed: int,
    output_root: str | Path,
    configuration_id: str,
    run_pipeline: Callable[[], dict[str, Any]],
) -> Path:
    root = Path(output_root).resolve()
    staging = root.parent / ".staging"
    incomplete = root.parent / "incomplete"
    root.mkdir(parents=True, exist_ok=True)
    staging.mkdir(parents=True, exist_ok=True)
    incomplete.mkdir(parents=True, exist_ok=True)
    run_id = f"{configuration_id.lower()}-seed-{seed}-{uuid.uuid4().hex[:12]}"
    temp = Path(tempfile.mkdtemp(prefix=f"{run_id}-", dir=staging))
    try:
        result = run_pipeline()
        for filename, field in JSONL_FIELDS.items():
            if filename == "scenarios.jsonl":
                records = result["cohorts"]["interaction"] + result["cohorts"]["evaluation"]
            else:
                records = result[field]
            _write_jsonl(temp / filename, records)
        _write_json(temp / "config.json", result["config"])
        summary = {
            "seed": seed, "configuration_id": configuration_id,
            "condition_ids": list(CONDITIONS),
            "parameter_status": result["config"]["status"],
            "baseline_escalation_rate": result["baseline_escalation_rate"],
            "primary_endpoint": result["primary_endpoint"],
            "condition_display_labels": result["condition_display_labels"],
            "secondary_condition_ids": result["secondary_condition_ids"],
        }
        _write_json(temp / "summary.json", summary)
        (temp / "report.md").write_text(_report(result, run_id), encoding="utf-8")
        checksums = {name: _sha256(temp / name) for name in DATA_FILES}
        counts = {name: len(result[field]) for name, field in JSONL_FIELDS.items() if name != "scenarios.jsonl"}
        counts["scenarios.jsonl"] = len(result["cohorts"]["interaction"]) + len(result["cohorts"]["evaluation"])
        manifest = {
            "schema_version": 2, "run_id": run_id, "seed": seed,
            "configuration_id": configuration_id,
            "condition_ids": list(CONDITIONS),
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "parameter_status": result["config"]["status"],
            "config_fingerprint_sha256": fingerprint(result["config"]),
            "authority_fingerprint_sha256": fingerprint(result["config"]["authority"]),
            "versions": result["config"]["versions"],
            "condition_display_labels": result["condition_display_labels"],
            "expected_record_counts": counts,
            "checksums_sha256": checksums,
            "checksum_scope": "All adjacent run artifacts except run.json and validation.json; checksums detect inconsistency or modification but do not establish authorship or cryptographic immutability.",
        }
        _write_json(temp / "run.json", manifest)
        # Independent validation is a required gate before a directory is considered complete.
        from .validation import validate_run
        validation = validate_run(temp)
        _write_json(temp / "validation.json", validation)
        if validation["status"] != "valid":
            raise RuntimeError(
                "independent validation failed; run preserved in incomplete/: "
                + "; ".join(validation.get("errors", []))
            )
        destination = root / run_id
        if destination.exists():
            raise FileExistsError(destination)
        os.replace(temp, destination)
        return destination
    except Exception:
        if temp.exists():
            target = incomplete / f"{run_id}-{uuid.uuid4().hex[:8]}"
            os.replace(temp, target)
        raise


def reset_transient(output_root: str | Path = "outputs/lab02/runs") -> dict[str, int]:
    """Move abandoned staging directories aside; completed runs are never touched."""
    root = Path(output_root).resolve()
    staging = root.parent / ".staging"
    incomplete = root.parent / "incomplete"
    staging.mkdir(parents=True, exist_ok=True)
    incomplete.mkdir(parents=True, exist_ok=True)
    moved = 0
    for child in list(staging.iterdir()):
        target = incomplete / f"reset-{child.name}-{uuid.uuid4().hex[:8]}"
        os.replace(child, target)
        moved += 1
    completed = sum(1 for child in root.iterdir() if child.is_dir()) if root.exists() else 0
    return {"staging_archived": moved, "completed_runs_preserved": completed}


def verify_checksums(run_dir: str | Path) -> list[str]:
    directory = Path(run_dir)
    manifest = json.loads((directory / "run.json").read_text(encoding="utf-8"))
    problems: list[str] = []
    for name, expected in manifest["checksums_sha256"].items():
        path = directory / name
        if not path.is_file():
            problems.append(f"missing artifact: {name}")
        elif _sha256(path) != expected:
            problems.append(f"checksum mismatch: {name}")
    if "run.json" in manifest["checksums_sha256"] or "validation.json" in manifest["checksums_sha256"]:
        problems.append("manifest checksum scope includes an excluded file")
    return problems


def compare_runs(left_dir: str | Path, right_dir: str | Path) -> dict[str, Any]:
    """Validate both runs and compare deterministic scientific artifacts."""
    from .validation import validate_run

    left, right = Path(left_dir), Path(right_dir)
    left_validation, right_validation = validate_run(left), validate_run(right)
    if left_validation["status"] != "valid" or right_validation["status"] != "valid":
        return {
            "status": "invalid_input_run", "equivalent": False,
            "left_validation": left_validation, "right_validation": right_validation,
        }
    artifacts = [
        "scenarios.jsonl", "potential_outcomes.jsonl", "decisions.jsonl", "observed_outcomes.jsonl",
        "feedback.jsonl", "feedback_membership.jsonl", "states.jsonl", "metrics.jsonl",
        "branches.jsonl", "config.json", "summary.json",
            "interaction_summaries.jsonl",
    ]
    differences = [name for name in artifacts if (left / name).read_bytes() != (right / name).read_bytes()]
    return {
        "status": "compared", "equivalent": not differences,
        "left_run_id": json.loads((left / "run.json").read_text(encoding="utf-8"))["run_id"],
        "right_run_id": json.loads((right / "run.json").read_text(encoding="utf-8"))["run_id"],
        "condition_display_labels": json.loads((left / "config.json").read_text(encoding="utf-8"))["condition_display_labels"],
        "compared_artifacts": artifacts, "differing_artifacts": differences,
        "ignored_execution_metadata": ["run.json", "validation.json", "report.md"],
    }
