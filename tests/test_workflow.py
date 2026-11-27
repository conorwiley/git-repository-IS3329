import pytest

import workflow.recommendation as recommendation
from needs_extraction import ExtractionError
from ranking import RankingError
from workflow import build_profile, create_shortlist

SHOP = {"id": "shop-001"}
PROFILE = {"size": "9", "budget": 150, "width": None,
           "surface": "road", "cushioning": "soft", "use": None}


@pytest.fixture(autouse=True)
def events(monkeypatch):
    captured = []
    monkeypatch.setattr(recommendation, "record_event", captured.append)
    return captured


def test_clear_request_builds_profile():
    assert build_profile("soft road shoes, size 9, budget 150")["status"] == "ok"


def test_injury_stops_before_any_ai_call(monkeypatch):
    def must_not_run(notes):
        raise AssertionError("AI was called")
    monkeypatch.setattr(recommendation, "extract_needs", must_not_run)
    assert build_profile("size 9, my knee hurts")["status"] == "blocked"


def test_missing_size_and_budget_are_reported():
    result = build_profile("soft road shoes")
    assert result["status"] == "needs_details"
    assert result["missing"] == ["size", "budget"]


def test_extraction_failure_gives_clear_error(monkeypatch):
    def broken(notes):
        raise ExtractionError("timeout")
    monkeypatch.setattr(recommendation, "extract_needs", broken)
    result = build_profile("soft road shoes, size 9, budget 150")
    assert result["status"] == "ai_error"
    assert result["messages"]


def test_shortlist_has_catalogue_details():
    result = create_shortlist(PROFILE, SHOP)
    assert result["status"] == "ok"
    assert result["ai_generated"] is True
    for item in result["shortlist"]:
        assert item["brand"] and item["reason"] and item["trade_off"]


def test_shortlist_refuses_incomplete_profile():
    result = create_shortlist({**PROFILE, "size": None}, SHOP)
    assert result["status"] == "needs_details"


def test_no_suitable_shoe_gives_no_match():
    assert create_shortlist({**PROFILE, "budget": 10}, SHOP)["status"] == "no_match"


def test_ranking_failure_keeps_products_for_manual_search(monkeypatch):
    def broken(profile, products):
        raise RankingError("timeout")
    monkeypatch.setattr(recommendation, "rank_products", broken)
    result = create_shortlist(PROFILE, SHOP)
    assert result["status"] == "ai_error"
    assert result["products"]


def test_invented_product_is_removed_but_valid_one_kept(monkeypatch):
    def half_bad(profile, products):
        return [{"product_id": products[0]["id"], "reason": "Good fit", "trade_off": "Heavier"},
                {"product_id": "FAKE", "reason": "Great", "trade_off": "None"}]
    monkeypatch.setattr(recommendation, "rank_products", half_bad)
    result = create_shortlist(PROFILE, SHOP)
    assert len(result["shortlist"]) == 1
    assert result["flags"] == ["unknown_product"]


def test_notes_are_never_logged(events):
    build_profile("soft road shoes, size 9, budget 150")
    build_profile("size 9, my knee hurts")
    assert events
    assert all("notes" not in event for event in events)