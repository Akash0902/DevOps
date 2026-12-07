from app import app


def test_roadmap():
    client = app.test_client()
    assert client.get("/roadmap").status_code == 200


def test_quiz_score_empty():
    client = app.test_client()
    resp = client.post("/api/quiz/score", json={})
    assert resp.status_code == 200
    assert resp.get_json()["percent"] == 0
