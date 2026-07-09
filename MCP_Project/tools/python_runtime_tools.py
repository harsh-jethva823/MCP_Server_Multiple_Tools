from __future__ import annotations

from typing import Any

from services.python_runtime_service import PythonRuntimeService
from server import mcp

python_runtime_service = PythonRuntimeService()


@mcp.tool()
def python_execute_code(code: str) -> dict[str, Any]:
    """Execute a Python snippet and return the captured output."""
    return python_runtime_service.execute_code(code)


@mcp.tool()
def python_format_code(code: str) -> str:
    """Format a Python snippet."""
    return python_runtime_service.format_code(code)


@mcp.tool()
def python_explain_code(code: str) -> str:
    """Explain a Python snippet."""
    return python_runtime_service.explain_code(code)


@mcp.tool()
def python_debug_code(code: str) -> dict[str, Any]:
    """Validate a Python snippet and describe any syntax issues."""
    return python_runtime_service.debug_code(code)
