from __future__ import annotations

from typing import Any

from services.calculator_service import CalculatorService
from server import mcp

calculator_service = CalculatorService()


@mcp.tool()
def calculator_add(a: float, b: float) -> float:
    """Add two numbers."""
    return calculator_service.add(a, b)


@mcp.tool()
def calculator_subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return calculator_service.subtract(a, b)


@mcp.tool()
def calculator_multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return calculator_service.multiply(a, b)


@mcp.tool()
def calculator_divide(a: float, b: float) -> float:
    """Divide two numbers."""
    return calculator_service.divide(a, b)


@mcp.tool()
def calculator_percentage(value: float, percent: float) -> float:
    """Return the percentage of a value."""
    return calculator_service.percentage(value, percent)


@mcp.tool()
def calculator_percentage_change(old_value: float, new_value: float) -> float:
    """Return the percentage change between two values."""
    return calculator_service.percentage_change(old_value, new_value)


@mcp.tool()
def calculator_statistics(values: list[float]) -> dict[str, float]:
    """Return common statistics for a list of values."""
    return calculator_service.statistics(values)


@mcp.tool()
def calculator_convert_units(value: float, from_unit: str, to_unit: str) -> float:
    """Convert between supported units."""
    return calculator_service.convert_units(value, from_unit, to_unit)
