from fastapi.testclient import TestClient

from api import app

client = TestClient(app)

PEOPLE = [
    {"name": "Alex", "skill_score": 5, "preferred_role": "Developer"},
    {"name": "Sam", "skill_score": 4, "preferred_role": "Developer"},
    {"name": "Jo", "skill_score": 2, "preferred_role": "Designer"},
    {"name": "Lee", "skill_score": 1, "preferred_role": "Business"},
]


def test_allocate_returns_balanced_teams():
    response = client.post("/allocate?team_size=2", json=PEOPLE)

    assert response.status_code == 200
    assert len(response.json()["teams"]) == 2
    assert response.json()["balance_spread"] == 0


def test_allocate_rejects_invalid_skill():
    bad_person = {"name": "Alex", "skill_score": 9, "preferred_role": "Developer"}

    response = client.post("/allocate", json=[bad_person])

    assert response.status_code == 422


def test_allocate_rejects_empty_list():
    response = client.post("/allocate", json=[])

    assert response.status_code == 400
