"""Structured evidence serialization and lightweight run manifest."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable

from .config import canonical_json, fingerprint

MANIFEST_CHECKSUM_PATHS = (
    "scenarios.jsonl",
    "contexts.jsonl",
    "decisions.jsonl",
    "metrics.json",
    "report.md",
    "charts/escalation-rate.svg",
    "charts/recommendation-distribution.svg",
    "charts/identity-over-time.svg",
)


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json(value) + b"\n")


def write_jsonl(path: Path, records: Iterable[dict]) -> None:
    with path.open("wb") as stream:
        for record in records:
            stream.write(canonical_json(record) + b"\n")


def read_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def output_checksums(run_dir: Path) -> dict[str, str]:
    return {rel: file_sha256(run_dir / rel) for rel in MANIFEST_CHECKSUM_PATHS}


def experiment_fingerprint(seed: int, parameters: dict) -> str:
    return fingerprint({"seed": seed, "parameters": parameters})
