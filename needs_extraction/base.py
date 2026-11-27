from abc import ABC, abstractmethod


class NeedsExtractor(ABC):
    @abstractmethod
    def extract_needs(self, notes: str) -> dict:
        """Turn staff notes into a profile dict with keys:
        size, budget, width, surface, cushioning, use (any may be None)."""


