import settings
from ranking.base import Ranker, RankingError
from ranking.mock import MockRanker


def get_ranker() -> Ranker:
    """The one place that decides which ranker the app uses."""
    simulate = settings.ai_simulate()
    if simulate == "error":
        return MockRanker(fail=True)
    if simulate == "bad_output":
        return MockRanker(bad_output=True)
    if settings.ai_mode() == "claude":
        from ranking.claude import ClaudeRanker
        return ClaudeRanker()
    return MockRanker()


def rank_products(profile: dict, products: list) -> list:
    return get_ranker().rank_products(profile, products)
