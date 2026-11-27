import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Running Shoe Assistant" in response.data


def test_profiles_accepts_valid_notes(client):
    response = client.post("/profiles", json={"notes": "soft road shoes, size 9, budget 150"})
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_profiles_blocks_injury(client):
    response = client.post("/profiles", json={"notes": "size 9, knee pain"})
    assert response.get_json()["status"] == "blocked"


def test_profiles_rejects_missing_notes(client):
    assert client.post("/profiles", json={}).status_code == 400


def test_profiles_rejects_non_json(client):
    assert client.post("/profiles", data="hello").status_code == 400


def test_recommendations_accepts_form_style_values(client):
    profile = {"size": "9", "budget": "150", "surface": "road", "width": ""}
    response = client.post("/recommendations", json={"profile": profile})
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_recommendations_rejects_text_budget(client):
    response = client.post("/recommendations", json={"profile": {"size": "9", "budget": "cheap"}})
    assert response.status_code == 400


def test_recommendations_rejects_missing_profile(client):
    assert client.post("/recommendations", json={}).status_code == 400