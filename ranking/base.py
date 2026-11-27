from abc import ABC, abstractmethod


class RankingError(Exception):
    """Raised when the ranking service fails or times out."""


class Ranker(ABC):
    @abstractmethod
    def rank_products(self, profile: dict, products: list) -> list:
        """Return [{product_id, reason, trade_off}, ...], best first."""