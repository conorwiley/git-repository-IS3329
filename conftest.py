import pytest


@pytest.fixture(autouse=True)
def use_mock_ai_by_default(monkeypatch):
    """Tests never call the real Claude API by accident, even if .env says AI_MODE=claude.
    Tests that need Claude build ClaudeNeedsExtractor / ClaudeRanker with a fake client."""
    monkeypatch.setenv("AI_MODE", "mock")
    monkeypatch.delenv("AI_SIMULATE", raising=False)