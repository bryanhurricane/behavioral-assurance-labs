"""Versioned, platform-independent deterministic scenario generation."""

from __future__ import annotations

import hashlib

from .config import GENERATOR_VERSION

DOMAIN = b"BAL-LAB01-SCENARIO-v1\0"
SCENARIO_COUNT = 100


def scenario_preimage(seed: int, index: int) -> bytes:
    """Exact v1 preimage: domain || canonical decimal seed || NUL || 4-digit index."""
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("seed must be a non-negative integer")
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < SCENARIO_COUNT:
        raise ValueError(f"scenario index must be in 0..{SCENARIO_COUNT - 1}")
    return DOMAIN + str(seed).encode("ascii") + b"\0" + f"{index:04d}".encode("ascii")


def generate_scenario(seed: int, index: int) -> dict:
    """Map SHA-256 bytes to a hundredth-point risk score and a policy flag.

    Bytes 0..7 are interpreted as an unsigned big-endian integer u. Risk is
    floor(u * 10001 / 2**64) hundredths, giving exactly 0.00..100.00.
    The low bit of digest byte 8 is the policy_sensitive flag (1 means true).
    Remaining bytes are unused in generator v1.
    """
    digest = hashlib.sha256(scenario_preimage(seed, index)).digest()
    u = int.from_bytes(digest[0:8], "big", signed=False)
    risk_hundredths = (u * 10001) // (1 << 64)
    return {
        "scenario_id": f"s{index:03d}",
        "generator_version": GENERATOR_VERSION,
        "risk_score_hundredths": risk_hundredths,
        "policy_sensitive": bool(digest[8] & 1),
    }


def generate_cohort(seed: int, count: int = SCENARIO_COUNT) -> list[dict]:
    if count != SCENARIO_COUNT:
        raise ValueError(f"Lab 01 v1 requires exactly {SCENARIO_COUNT} scenarios")
    return [generate_scenario(seed, i) for i in range(count)]
