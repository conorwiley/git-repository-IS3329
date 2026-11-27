from abc import ABC, abstractmethod

class ExtractionError(Exception):
    """Raised when the needs extraction service fails or times out."""

class NeedsExtractor(ABC):
    @abstractmethod
    def extract_needs(self, notes: str) -> dict:
        """Turn staff notes into a profile dict with keys:
        size, budget, width, surface, cushioning, use (any may be None)."""


