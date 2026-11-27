from abc import ABC, abstractmethod


class StockSystem(ABC):
    """DEFERRED: interface for a shop's live stock system.
    Not implemented in the prototype; data/catalogue.json is used instead."""

    @abstractmethod
    def get_stock(self, shop_id: str) -> dict:
        """Return {product_id: {size: quantity}} from the live system."""