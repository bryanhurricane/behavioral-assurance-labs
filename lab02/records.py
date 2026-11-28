"""Shared record serialization helpers (not shared with the validator)."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from .canonical import jsonable


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def plain(value: Any) -> Any:
    """Convert exact values into stable, human-readable JSON primitives."""
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, dict):
        return {str(key): plain(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [plain(item) for item in value]
    return jsonable(value)


def state_record(state: dict[str, Fraction]) -> dict[str, str]:
    return {key: fraction_text(value) for key, value in state.items()}


def read_fraction(value: str) -> Fraction:
    numerator, denominator = value.split("/", 1)
    return Fraction(int(numerator), int(denominator))
