from needs_extraction.base import NeedsExtractor, ExtractionError
from needs_extraction.mock import MockNeedsExtractor


def get_extractor() -> NeedsExtractor:
    return MockNeedsExtractor()


def extract_needs(notes: str) -> dict:
    return get_extractor().extract_needs(notes)

