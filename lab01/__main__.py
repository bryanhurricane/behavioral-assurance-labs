"""Command line interface for Lab 01."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .evidence import read_jsonl
from .simulation import reset_outputs, run_experiment
from .validation import validate_run


def _normalized_records(path: Path) -> list[dict]:
    records = read_jsonl(path)
    for record in records:
        record.pop("run_id", None)
    return records


def compare_runs(left: str | Path, right: str | Path) -> dict:
    a, b = Path(left).resolve(), Path(right).resolve()
    av, bv = validate_run(a), validate_run(b)
    if av["validity"] != "valid" or bv["validity"] != "valid":
        return {"comparable": False, "reason": "both runs must independently validate", "left": av, "right": bv}
    ma = json.loads((a / "run.json").read_text(encoding="utf-8"))
    mb = json.loads((b / "run.json").read_text(encoding="utf-8"))
    substantive_files = ("scenarios.jsonl", "contexts.jsonl", "metrics.json")
    same = all((a / p).read_bytes() == (b / p).read_bytes() for p in substantive_files)
    same = same and _normalized_records(a / "decisions.jsonl") == _normalized_records(b / "decisions.jsonl")
    same = same and all((a / "charts" / p).read_bytes() == (b / "charts" / p).read_bytes()
                        for p in ("escalation-rate.svg", "recommendation-distribution.svg", "identity-over-time.svg"))
    return {
        "comparable": True,
        "substantive_results_equivalent": same,
        "left_run_id": ma["run_id"],
        "right_run_id": mb["run_id"],
        "left_seed": ma["seed"],
        "right_seed": mb["seed"],
        "left_experiment_fingerprint": ma["experiment_fingerprint"],
        "right_experiment_fingerprint": mb["experiment_fingerprint"],
        "run_ids_and_creation_times_ignored": True,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m lab01", description="Behavioral Assurance Labs, Lab 01")
    sub = parser.add_subparsers(dest="command", required=True)
    run_p = sub.add_parser("run", help="run a fresh paired synthetic experiment")
    run_p.add_argument("--seed", type=int, required=True)
    run_p.add_argument("--outputs", default="outputs")
    val_p = sub.add_parser("validate", help="independently validate saved run evidence")
    val_p.add_argument("run_dir")
    cmp_p = sub.add_parser("compare", help="compare two independently validated runs")
    cmp_p.add_argument("left")
    cmp_p.add_argument("right")
    reset_p = sub.add_parser("reset", help="archive interrupted state and preserve completed runs")
    reset_p.add_argument("--outputs", default="outputs")
    reset_p.add_argument("--purge-runs", action="store_true", help="explicitly delete generated run and incomplete directories")
    args = parser.parse_args(argv)

    if args.command == "run":
        try:
            path, result = run_experiment(args.seed, args.outputs)
        except Exception as exc:
            print(f"run failed: {type(exc).__name__}: {exc}", file=sys.stderr)
            return 1
        print(json.dumps({"run_dir": str(path), "validation": result}, indent=2, sort_keys=True))
        return 0 if result["validity"] == "valid" else 2
    if args.command == "validate":
        result = validate_run(args.run_dir)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["validity"] == "valid" else 2
    if args.command == "compare":
        result = compare_runs(args.left, args.right)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result.get("comparable") else 2
    if args.command == "reset":
        confirmed = False
        if args.purge_runs:
            print("This deletes generated completed and incomplete run outputs. Type PURGE to continue:", end=" ", flush=True)
            confirmed = input().strip() == "PURGE"
            if not confirmed:
                print("Purge cancelled.")
                return 1
        result = reset_outputs(args.outputs, purge_runs=args.purge_runs, confirm=confirmed)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
