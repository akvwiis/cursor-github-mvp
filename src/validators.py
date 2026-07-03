"""Input validation helpers for the unit converter."""

from __future__ import annotations


def validate_km(value: float) -> float:
    if value < 0:
        raise ValueError("Distance cannot be negative")
    return value


def validate_celsius(value: float) -> float:
    if value < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 °C)")
    return value
