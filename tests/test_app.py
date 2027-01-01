import app as notes_app


def test_health():
    client = notes_app.app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "OK"


def test_empty_note():
    client = notes_app.app.test_client()

    response = client.post("/notes", json={})

    assert response.status_code == 400


def test_missing_content():
    client = notes_app.app.test_client()

    response = client.post(
        "/notes",
        json={"title": "Test Note"}
    )

    assert response.status_code == 400


def test_missing_title():
    client = notes_app.app.test_client()

    response = client.post(
        "/notes",
        json={"content": "Test Content"}
    )

    assert response.status_code == 400