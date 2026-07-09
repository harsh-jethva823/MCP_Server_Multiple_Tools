from __future__ import annotations

import os
from typing import Any

import requests


class LLMService:
    """A provider-agnostic LLM service wrapper."""

    def __init__(self, provider: str | None = None, model: str | None = None, api_base_url: str | None = None) -> None:
        self.provider = (provider or os.getenv("LLM_PROVIDER", "ollama")).lower()
        self.model = model or os.getenv("LLM_MODEL", "llama3.1")
        self.api_base_url = api_base_url or os.getenv("LLM_API_BASE_URL", "http://localhost:11434")

    def generate(self, prompt: str) -> dict[str, Any]:
        """Generate a completion using the configured LLM provider."""
        if not prompt.strip():
            raise ValueError("prompt must not be empty")
        if self.provider == "ollama":
            return self._ollama_generate(prompt)
        if self.provider == "openai":
            return self._openai_generate(prompt)
        if self.provider == "gemini":
            return self._gemini_generate(prompt)
        if self.provider == "claude":
            return self._claude_generate(prompt)
        raise ValueError(f"Unsupported LLM provider: {self.provider}")

    def _ollama_generate(self, prompt: str) -> dict[str, Any]:
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        response = requests.post(f"{self.api_base_url}/api/generate", json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        return {"provider": self.provider, "model": self.model, "text": data.get("response", "")}

    def _openai_generate(self, prompt: str) -> dict[str, Any]:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is required")
        headers = {"Authorization": f"Bearer {api_key}"}
        payload = {"model": self.model, "messages": [{"role": "user", "content": prompt}]}
        response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        message = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        return {"provider": self.provider, "model": self.model, "text": message}

    def _gemini_generate(self, prompt: str) -> dict[str, Any]:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is required")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={api_key}"
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        candidates = data.get("candidates", [])
        text = candidates[0].get("content", {}).get("parts", [{}])[0].get("text", "") if candidates else ""
        return {"provider": self.provider, "model": self.model, "text": text}

    def _claude_generate(self, prompt: str) -> dict[str, Any]:
        api_key = os.getenv("CLAUDE_API_KEY")
        if not api_key:
            raise ValueError("CLAUDE_API_KEY is required")
        headers = {"x-api-key": api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"}
        payload = {"model": self.model, "max_tokens": 256, "messages": [{"role": "user", "content": prompt}]}
        response = requests.post("https://api.anthropic.com/v1/messages", headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        text = data.get("content", [{}])[0].get("text", "") if data.get("content") else ""
        return {"provider": self.provider, "model": self.model, "text": text}
