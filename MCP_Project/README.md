# Production-Ready MCP Server (Python)

This repository provides a modular MCP server for connecting Claude Desktop and other MCP-compatible clients to productivity, automation, and local workflow tools.

## Implemented capabilities

The server currently includes tools for:

- Gmail helpers and message search support
- Calendar scheduling and conflict checking
- Calculator and unit-conversion operations
- Document reading and summarization for text, PDF, DOCX, CSV, and XLSX files
- Safe filesystem operations
- Python snippet execution and debugging helpers
- SQLite-backed memory for preferences and session history
- GitHub repository analysis and basic git operations
- Web search integration with provider-based abstraction
- LLM text generation and summarization via Ollama, OpenAI, Gemini, or Claude

## Project layout

```text
server.py
config.py
requirements.txt
pyproject.toml
README.md
LICENSE
.gitignore
.env.example
tools/
services/
database/
utils/
logs/
tests/
```

## Getting started

1. Create and activate a Python 3.12+ virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
   - or `pip install -e .`
3. Copy `.env.example` to `.env` and adjust the values for your environment.
4. Start the server:
   - `python server.py`

## Configuration

The server reads configuration from environment variables and the `.env` file. Key settings include:

- `MCP_HOST` and `MCP_PORT`
- `LOG_LEVEL`
- `DB_PATH` and `LOG_DIR`
- `LLM_PROVIDER`, `LLM_MODEL`, and `LLM_API_BASE_URL`
- Optional credentials for Gmail, Calendar, GitHub, and search providers

## Testing

Run the test suite with:

```bash
pytest -q
```

## Notes

- Some integrations are optional and require additional packages or provider credentials.
- The server degrades gracefully when optional dependencies are unavailable.
- For real LLM provider access, set the relevant API key environment variable and choose the matching provider.
