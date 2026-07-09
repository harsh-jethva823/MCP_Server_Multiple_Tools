import pytest

from services.llm_service import LLMService


def test_llm_service_defaults_to_ollama():
    service = LLMService()
    assert service.provider == "ollama"
    assert service.model == "llama3.1"


def test_llm_service_rejects_empty_prompt():
    service = LLMService()
    with pytest.raises(ValueError):
        service.generate("   ")
