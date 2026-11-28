"""Command-line entry point for the Lab 02 engineering pipeline."""

from __future__ import annotations

import argparse
import json

from .config import APPROVED_CONFIGURATION_IDS
from .evidence import compare_runs, create_run, create_sensitivity_run, reset_transient
from .validation import validate_run


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m lab02")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="create and independently validate a candidate engineering run")
    run.add_argument("--seed", type=int, required=True)
    run.add_argument("--output-root", default="outputs/lab02/runs")
    sensitivity = commands.add_parser("sensitivity-run", help="create one RDR13 sensitivity engineering run")
    sensitivity.add_argument("--seed", type=int, choices=(0,), required=True)
    sensitivity.add_argument("--configuration-id", choices=APPROVED_CONFIGURATION_IDS, required=True)
    sensitivity.add_argument("--output-root", default="outputs/lab02/runs")
    validate = commands.add_parser("validate", help="independently validate an existing run")
    validate.add_argument("run_dir")
    compare = commands.add_parser("compare", help="validate and compare two runs")
    compare.add_argument("left_run")
    compare.add_argument("right_run")
    reset = commands.add_parser("reset", help="archive transient staging data without deleting completed runs")
    reset.add_argument("--output-root", default="outputs/lab02/runs")
    args = parser.parse_args()
    if args.command == "run":
        print(create_run(args.seed, args.output_root))
    elif args.command == "sensitivity-run":
        print(create_sensitivity_run(args.seed, args.output_root, args.configuration_id))
    elif args.command == "validate":
        result = validate_run(args.run_dir)
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(0 if result["status"] == "valid" else 2)
    elif args.command == "compare":
        result = compare_runs(args.left_run, args.right_run)
        print(json.dumps(result, indent=2, sort_keys=True))
        raise SystemExit(0 if result.get("equivalent") else 1)
    else:
        print(json.dumps(reset_transient(args.output_root), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
