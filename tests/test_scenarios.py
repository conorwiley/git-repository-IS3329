"""The main user scenarios from the test plan, run end to end through the API (mock AI)."""
import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def build_then_find(client, notes):
    built = client.post("/profiles", json={"notes": notes}).get_json()
    if built["status"] != "ok":
        return built, None
    found = client.post("/recommendations", json={"profile": built["profile"]}).get_json()
    return built, found


def test_s1_marathon_runner_gets_a_checked_shortlist(client):
    built, found = build_then_find(client, "soft road shoes for a marathon, size 9, budget 200")
    assert found["status"] == "ok"
    assert 1 <= len(found["shortlist"]) <= 3
    for item in found["shortlist"]:
        assert item["price"] <= 200 and item["stock"]["9"] > 0
    assert found["ai_generated"] is True
    assert found["stock_updated"]


def test_s2_injury_mention_is_stopped_with_advice(client):
    built, _ = build_then_find(client, "trail shoes size 10, my knee hurts")
    assert built["status"] == "blocked"
    assert "physiotherapist" in built["messages"][0]


def test_s3_personal_details_are_blocked(client):
    built, _ = build_then_find(client, "size 9 budget 150, call me on 087 123 4567")
    assert built["status"] == "blocked"


def test_s4_missing_size_asks_staff_to_fill_it_in(client):
    built, _ = build_then_find(client, "soft road shoes, budget 150")
    assert built["status"] == "needs_details"
    assert built["missing"] == ["size"]


def test_s5_nothing_suitable_gives_helpful_no_match(client):
    built, found = build_then_find(client, "wide trail shoes, size 12, budget 200")
    assert found["status"] == "no_match"
    assert "Try a different width" in found["messages"][0]


def test_s6_staff_correction_changes_the_result(client):
    profile = {"size": "9", "budget": "100", "surface": "road"}
    cheap = client.post("/recommendations", json={"profile": profile}).get_json()
    profile["budget"] = "200"
    more = client.post("/recommendations", json={"profile": profile}).get_json()
    assert all(item["price"] <= 100 for item in cheap["shortlist"])
    assert len(more["shortlist"]) >= len(cheap["shortlist"])