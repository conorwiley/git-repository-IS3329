import pytest

from ranking import Ranker, RankingError
from ranking.claude import ClaudeRanker, RankedShoe, Shortlist
from tests.fakes import FakeClient, connection_error, server_error, timeout_error

PRODUCTS = [
    {"id": "A", "brand": "B", "model": "M", "price": 120, "surface": "road", "cushioning": "soft",
     "width": "standard", "use": "long runs", "drop_mm": 8, "weight_g": 280,
     "description": "Soft foam midsole.", "stock": {"9": 2}},
]
PROFILE = {"size": "9", "budget": 150, "surface": "road"}


def shortlist(count):
    return Shortlist(shortlist=[RankedShoe(product_id="A", reason="Soft foam.", trade_off="Heavy.")
                                for _ in range(count)])


def test_claude_ranker_implements_the_interface():
    assert isinstance(ClaudeRanker(client=FakeClient(shortlist(1))), Ranker)


def test_returns_items_in_the_interface_format():
    items = ClaudeRanker(client=FakeClient(shortlist(1))).rank_products(PROFILE, PRODUCTS)
    assert items == [{"product_id": "A", "reason": "Soft foam.", "trade_off": "Heavy."}]


def test_never_returns_more_than_three():
    items = ClaudeRanker(client=FakeClient(shortlist(5))).rank_products(PROFILE, PRODUCTS)
    assert len(items) == 3


def test_stock_numbers_are_not_sent_to_claude():
    client = FakeClient(shortlist(1))
    ClaudeRanker(client=client).rank_products(PROFILE, PRODUCTS)
    assert "stock" not in client.calls[0]["messages"][0]["content"]


def test_no_products_means_no_api_call():
    client = FakeClient(shortlist(1))
    assert ClaudeRanker(client=client).rank_products(PROFILE, []) == []
    assert client.calls == []


@pytest.mark.parametrize("make_error", [timeout_error, connection_error, server_error])
def test_api_failures_become_ranking_error(make_error):
    with pytest.raises(RankingError):
        ClaudeRanker(client=FakeClient(error=make_error())).rank_products(PROFILE, PRODUCTS)


def test_empty_parse_becomes_ranking_error():
    with pytest.raises(RankingError):
        ClaudeRanker(client=FakeClient(None)).rank_products(PROFILE, PRODUCTS)