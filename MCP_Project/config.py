from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(slots=True)
class Settings:
    """Application settings loaded from environment variables."""

    mcp_host: str = os.getenv("MCP_HOST", "127.0.0.1")
    mcp_port: int = int(os.getenv("MCP_PORT", "8000"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    environment: str = os.getenv("ENVIRONMENT", "development")
    db_path: Path = Path(os.getenv("DB_PATH", "./database/app.db"))
    log_dir: Path = Path(os.getenv("LOG_DIR", "./logs"))
    llm_provider: str = os.getenv("LLM_PROVIDER", "ollama")
    llm_model: str = os.getenv("LLM_MODEL", "llama3.1")
    llm_api_base_url: str | None = os.getenv("LLM_API_BASE_URL")
    gmail_credentials_file: str | None = os.getenv("GMAIL_CREDENTIALS_FILE")
    google_calendar_credentials_file: str | None = os.getenv("GOOGLE_CALENDAR_CREDENTIALS_FILE")
    github_token: str | None = os.getenv("GITHUB_TOKEN")
    search_provider: str = os.getenv("SEARCH_PROVIDER", "duckduckgo")


settings = Settings()


def configure_logging() -> logging.Logger:
    """Configure application-wide structured logging."""

    settings.log_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(settings.log_dir / "app.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
    return logging.getLogger("mcp_server")
