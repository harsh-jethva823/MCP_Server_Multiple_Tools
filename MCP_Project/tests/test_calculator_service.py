from __future__ import annotations

from services.calculator_service import CalculatorService


def test_arithmetic_operations() -> None:
    service = CalculatorService()
    assert service.add(2, 3) == 5.0
    assert service.subtract(10, 4) == 6.0
    assert service.multiply(3, 4) == 12.0
    assert service.divide(8, 2) == 4.0


def test_percentage_and_change() -> None:
    service = CalculatorService()
    assert service.percentage(200, 10) == 20.0
    assert service.percentage_change(100, 120) == 20.0


def test_statistics_and_conversions() -> None:
    service = CalculatorService()
    stats = service.statistics([1, 2, 3, 4])
    assert stats["mean"] == 2.5
    assert service.convert_units(25, "c", "f") == 77.0
    assert service.convert_units(2, "m", "cm") == 200.0
