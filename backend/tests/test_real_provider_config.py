from app.agent.research_agent import build_research_runtime
from app.core.config import get_settings
from app.providers.mock_provider import MockLLMActionDecider, MockSearchProvider
from app.providers.qwen_provider import QwenActionDecider
from app.providers.serpapi_provider import SerpAPISearchProvider


def test_settings_load_real_provider_env(monkeypatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "qwen")
    monkeypatch.setenv("SEARCH_PROVIDER", "serpapi")
    monkeypatch.setenv("DASHSCOPE_API_KEY", "dashscope-test")
    monkeypatch.setenv("SERPAPI_API_KEY", "serpapi-test")
    get_settings.cache_clear()

    settings = get_settings()

    assert settings.llm_provider == "qwen"
    assert settings.search_provider == "serpapi"
    assert settings.dashscope_api_key == "dashscope-test"
    assert settings.serpapi_api_key == "serpapi-test"

    get_settings.cache_clear()


def test_build_research_runtime_falls_back_to_mock_without_real_keys(monkeypatch) -> None:
    monkeypatch.delenv("DASHSCOPE_API_KEY", raising=False)
    monkeypatch.delenv("SERPAPI_API_KEY", raising=False)
    monkeypatch.setenv("LLM_PROVIDER", "qwen")
    monkeypatch.setenv("SEARCH_PROVIDER", "serpapi")
    get_settings.cache_clear()

    runtime = build_research_runtime(get_settings())

    assert isinstance(runtime.decider, MockLLMActionDecider)
    assert isinstance(runtime.search_provider, MockSearchProvider)

    get_settings.cache_clear()


def test_build_research_runtime_uses_real_providers_when_configured(monkeypatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "qwen")
    monkeypatch.setenv("SEARCH_PROVIDER", "serpapi")
    monkeypatch.setenv("DASHSCOPE_API_KEY", "dashscope-test")
    monkeypatch.setenv("SERPAPI_API_KEY", "serpapi-test")
    get_settings.cache_clear()

    runtime = build_research_runtime(get_settings())

    assert isinstance(runtime.decider, QwenActionDecider)
    assert isinstance(runtime.search_provider, SerpAPISearchProvider)

    get_settings.cache_clear()
