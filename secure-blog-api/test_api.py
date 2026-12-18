from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to My Blog API"}


def test_create_blog():
    response = client.post(
        "/blogs",
        params={"title": "Deployment", "content": "FastAPI is ready"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Blog created successfully"
    assert body["blog"]["title"] == "Deployment"
    assert body["blog"]["content"] == "FastAPI is ready"