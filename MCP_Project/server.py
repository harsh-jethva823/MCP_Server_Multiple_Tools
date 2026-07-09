from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from config import configure_logging, settings

logger = configure_logging()

mcp = FastMCP("production-mcp-server")

from tools import (
    calculator_tools,
    calendar_tools,
    document_tools,
    filesystem_tools,
    github_tools,
    gmail_tools,
    llm_tools,
    python_runtime_tools,
    sqlite_memory_tools,
    web_search_tools,
)  # noqa: F401,E402


@mcp.tool()
def health_check() -> str:
    """Return a basic health status for the MCP server."""

    logger.info("Health check requested")
    return "ok"


if __name__ == "__main__":
    logger.info("Starting MCP server on %s:%s", settings.mcp_host, settings.mcp_port)
    mcp.run(transport="stdio")
