import settings
from needs_extraction.base import NeedsExtractor, ExtractionError
from needs_extraction.mock import MockNeedsExtractor


def get_extractor() -> NeedsExtractor:
    """The one place that decides which extractor the app uses."""
    if settings.ai_mode() == "claude":
        from needs_extraction.claude import ClaudeNeedsExtractor
        return ClaudeNeedsExtractor()
    return MockNeedsExtractor()


def extract_needs(notes: str) -> dict:
    return get_extractor().extract_needs(notes)

