"""Scenario tests for how the whole app behaves when the AI fails or gives poor output.
They go through the Flask API, the workflow and the real Claude classes with a fake client."""
import pytest

import needs_extraction
import ranking
from app import create_app
from needs_extraction.claude import ClaudeNeedsExtractor
from ranking.claude import ClaudeRanker, RankedShoe, Shortlist
from tests.fakes import FakeClient, timeout_error

PROFILE = {"size": "9", "budget": "150", "surface": "road", "cushioning": "soft"}


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def use_ranker(monkeypatch, fake):
    monkeypatch.setattr(ranking, "get_ranker", lambda: ClaudeRanker(client=fake))


def test_extraction_timeout_shows_message_not_crash(client, monkeypatch):
    fake = FakeClient(error=timeout_error())
    monkeypatch.setattr(needs_extraction, "get_extractor", lambda: ClaudeNeedsExtractor(client=fake))
    response = client.post("/profiles", json={"notes": "soft road shoes, size 9, budget 150"})
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ai_error"
    assert "unavailable" in data["messages"][0]


def test_ranking_timeout_falls_back_to_in_stock_list(client, monkeypatch):
    use_ranker(monkeypatch, FakeClient(error=timeout_error()))
    data = client.post("/recommendations", json={"profile": PROFILE}).get_json()
    assert data["status"] == "ai_error"
    assert data["shortlist"] == []
    assert data["products"], "staff still get the in-stock list for manual search"


def test_invented_shoe_and_medical_claim_are_all_removed(client, monkeypatch):
    bad = Shortlist(shortlist=[
        RankedShoe(product_id="X999", reason="Best seller.", trade_off="None."),
        RankedShoe(product_id="P005", reason="Prevents shin splints.", trade_off="Pricey."),
    ])
    use_ranker(monkeypatch, FakeClient(bad))
    data = client.post("/recommendations", json={"profile": {**PROFILE, "budget": "200"}}).get_json()
    assert data["status"] == "ai_poor_output"
    assert data["shortlist"] == []
    assert sorted(data["flags"]) == ["medical_claim", "unknown_product"]
    assert data["products"]
    assert any(m.startswith("Safety check") for m in data["messages"])


def test_one_bad_suggestion_is_removed_and_staff_are_told(client, monkeypatch):
    mixed = Shortlist(shortlist=[
        RankedShoe(product_id="P005", reason="Soft cushioning for long runs.", trade_off="Expensive."),
        RankedShoe(product_id="X999", reason="Great shoe.", trade_off="None."),
    ])
    use_ranker(monkeypatch, FakeClient(mixed))
    data = client.post("/recommendations", json={"profile": {**PROFILE, "budget": "200"}}).get_json()
    assert data["status"] == "ok"
    assert [item["product_id"] for item in data["shortlist"]] == ["P005"]
    assert "1 AI suggestion was removed" in data["messages"][0]


@pytest.mark.parametrize("mode, status", [("error", "ai_error"), ("bad_output", "ai_poor_output")])
def test_demo_switch_simulates_failure(client, monkeypatch, mode, status):
    monkeypatch.setenv("AI_SIMULATE", mode)
    data = client.post("/recommendations", json={"profile": PROFILE}).get_json()
    assert data["status"] == status
    assert data["products"]