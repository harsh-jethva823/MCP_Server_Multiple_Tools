from __future__ import annotations

from mcp.server.fastmcp import Context

from services.llm_service import LLMService
from server import mcp


llm_service = LLMService()


@mcp.tool()
def generate_text(prompt: str, provider: str | None = None, model: str | None = None) -> dict[str, object]:
    """Generate text using an LLM provider such as Ollama, OpenAI, Gemini, or Claude."""
    service = LLMService(provider=provider, model=model)
    return service.generate(prompt)


@mcp.tool()
def summarize_text(text: str, provider: str | None = None, model: str | None = None) -> dict[str, object]:
    """Summarize provided text using the configured LLM provider."""
    prompt = f"Summarize the following text in a concise, structured way:\n\n{text}"
    service = LLMService(provider=provider, model=model)
    return service.generate(prompt)
