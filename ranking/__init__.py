from ranking.base import Ranker, RankingError
from ranking.mock import MockRanker


def get_ranker() -> Ranker:
    return MockRanker()


def rank_products(profile: dict, products: list) -> list:
    return get_ranker().rank_products(profile, products)