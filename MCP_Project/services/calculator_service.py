from __future__ import annotations

import math
from statistics import mean, median
from typing import Any


class CalculatorService:
    """A small calculator service that supports arithmetic, statistics, and unit conversions."""

    def add(self, a: float, b: float) -> float:
        """Return the sum of two values."""
        return float(a + b)

    def subtract(self, a: float, b: float) -> float:
        """Return the difference between two values."""
        return float(a - b)

    def multiply(self, a: float, b: float) -> float:
        """Return the product of two values."""
        return float(a * b)

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of two values."""
        if b == 0:
            raise ZeroDivisionError("Division by zero is not supported")
        return float(a / b)

    def percentage(self, value: float, percent: float) -> float:
        """Return the percentage of a value."""
        return float((value * percent) / 100.0)

    def percentage_change(self, old_value: float, new_value: float) -> float:
        """Return the percentage change from old_value to new_value."""
        if old_value == 0:
            raise ValueError("old_value must be non-zero")
        return float(((new_value - old_value) / old_value) * 100.0)

    def statistics(self, values: list[float]) -> dict[str, float]:
        """Return basic statistics for a list of values."""
        if not values:
            raise ValueError("values must not be empty")
        return {
            "count": float(len(values)),
            "sum": float(sum(values)),
            "mean": float(mean(values)),
            "median": float(median(values)),
            "min": float(min(values)),
            "max": float(max(values)),
        }

    def convert_units(self, value: float, from_unit: str, to_unit: str) -> float:
        """Convert between a small set of length and temperature units."""
        conversion_factors: dict[str, float] = {
            "m_to_cm": 100.0,
            "cm_to_m": 0.01,
            "km_to_m": 1000.0,
            "m_to_km": 0.001,
            "c_to_f": 9.0 / 5.0,
            "f_to_c": 5.0 / 9.0,
        }

        if from_unit == "c" and to_unit == "f":
            return float((value * 9.0 / 5.0) + 32.0)
        if from_unit == "f" and to_unit == "c":
            return float((value - 32.0) * 5.0 / 9.0)
        if from_unit == "m" and to_unit == "cm":
            return value * conversion_factors["m_to_cm"]
        if from_unit == "cm" and to_unit == "m":
            return value * conversion_factors["cm_to_m"]
        if from_unit == "km" and to_unit == "m":
            return value * conversion_factors["km_to_m"]
        if from_unit == "m" and to_unit == "km":
            return value * conversion_factors["m_to_km"]
        raise ValueError(f"Unsupported conversion: {from_unit} -> {to_unit}")
