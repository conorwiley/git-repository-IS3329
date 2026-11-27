import pytest

from ranking import MockRanker, Ranker, RankingError, get_ranker

PRODUCTS = [
    {"id": "A", "price": 120, "surface": "road", "cushioning": "soft", "use": "long runs",
     "weight_g": 280, "description": "Soft foam midsole."},
    {"id": "B", "price": 90, "surface": "trail", "cushioning": "firm", "use": "racing",
     "weight_g": 250, "description": "Grippy outsole."},
    {"id": "C", "price": 100, "surface": "road", "cushioning": "firm", "use": "racing",
     "weight_g": 220, "description": "Light upper."},
    {"id": "D", "price": 80, "surface": "road", "cushioning": "firm", "use": "racing",
     "weight_g": 230, "description": "Simple trainer."},
]
PROFILE = {"surface": "road", "cushioning": "soft", "use": None}


def ranked_ids():
    return [item["product_id"] for item in MockRanker().rank_products(PROFILE, PRODUCTS)]


def test_best_match_comes_first():
    assert ranked_ids()[0] == "A"


def test_ties_go_to_the_cheaper_shoe():
    assert ranked_ids() == ["A", "D", "C"]


def test_every_item_has_reason_and_trade_off():
    for item in MockRanker().rank_products(PROFILE, PRODUCTS):
        assert item["reason"] and item["trade_off"]


def test_reason_comes_from_catalogue_text():
    first = MockRanker().rank_products(PROFILE, PRODUCTS)[0]
    assert "Soft foam midsole." in first["reason"]


def test_empty_product_list_gives_empty_shortlist():
    assert MockRanker().rank_products(PROFILE, []) == []


def test_failure_raises_ranking_error():
    with pytest.raises(RankingError):
        MockRanker(fail=True).rank_products(PROFILE, PRODUCTS)


def test_get_ranker_returns_the_interface():
    assert isinstance(get_ranker(), Ranker)