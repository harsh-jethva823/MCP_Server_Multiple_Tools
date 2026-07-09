from __future__ import annotations

from services.python_runtime_service import PythonRuntimeService


def test_execute_code_and_debug_code() -> None:
    service = PythonRuntimeService()
    result = service.execute_code("value = 2 + 3\nprint(value)")
    assert result["stdout"] == "5"
    assert result["error"] is None

    debug = service.debug_code("x = 1")
    assert debug["valid"] is True


def test_format_and_explain_code() -> None:
    service = PythonRuntimeService()
    formatted = service.format_code("x=1\ny=2")
    assert "x = 1" in formatted
    assert "y = 2" in formatted

    explanation = service.explain_code("def greet(name):\n    return name")
    assert "function" in explanation.lower()
