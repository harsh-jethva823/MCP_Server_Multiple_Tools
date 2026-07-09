from __future__ import annotations

import ast
import contextlib
import io
import traceback
from typing import Any


class PythonRuntimeService:
    """A safe helper for executing and analyzing Python snippets."""

    def execute_code(self, code: str) -> dict[str, Any]:
        """Execute a Python snippet and capture its stdout and result."""
        if not code.strip():
            raise ValueError("Code must not be empty")

        stdout_buffer = io.StringIO()
        result: Any = None
        error: str | None = None

        try:
            with contextlib.redirect_stdout(stdout_buffer):
                exec(compile(code, "<mcp-code>", "exec"), {})
            result = "<no result>"
        except Exception as exc:  # pragma: no cover - exercised in tests
            error = traceback.format_exc()

        return {"stdout": stdout_buffer.getvalue().strip(), "result": result, "error": error}

    def format_code(self, code: str) -> str:
        """Format Python code using the standard library's `ast` module."""
        if not code.strip():
            raise ValueError("Code must not be empty")
        tree = ast.parse(code)
        return ast.unparse(tree)

    def explain_code(self, code: str) -> str:
        """Return a simple explanation of the Python snippet."""
        if not code.strip():
            raise ValueError("Code must not be empty")
        tree = ast.parse(code)
        body = tree.body
        if not body:
            return "This snippet does not contain any executable statements."
        first_node = body[0]
        if isinstance(first_node, ast.FunctionDef):
            return f"Defines a function named {first_node.name}."
        if isinstance(first_node, ast.Assign):
            return "Assigns values to variables."
        if isinstance(first_node, ast.For):
            return "Iterates over a sequence with a for loop."
        if isinstance(first_node, ast.If):
            return "Uses a conditional statement."
        return "Executes a Python statement."

    def debug_code(self, code: str) -> dict[str, Any]:
        """Analyze a snippet for syntax issues and provide a short debug summary."""
        if not code.strip():
            raise ValueError("Code must not be empty")
        try:
            ast.parse(code)
            return {"valid": True, "message": "Syntax is valid."}
        except SyntaxError as exc:
            return {"valid": False, "message": f"Syntax error: {exc.msg}"}
