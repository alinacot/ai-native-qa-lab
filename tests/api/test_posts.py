import httpx
import pytest


@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_post_by_id(http_client: httpx.Client, post_id: int) -> None:
    response = http_client.get(f"/posts/{post_id}")

    assert response.status_code == 200
    post = response.json()

    assert post["id"] == post_id
    assert isinstance(post["userId"], int)
    assert post["userId"] > 0
    assert isinstance(post["title"], str)
    assert post["title"]
    assert isinstance(post["body"], str)
    assert post["body"]


def test_get_unknown_post_returns_not_found(http_client: httpx.Client) -> None:
    response = http_client.get("/posts/999999")

    assert response.status_code == 404
    assert response.json() == {}


def test_create_post(http_client: httpx.Client) -> None:
    create_post_request = {
        "title": "AI-assisted API testing",
        "body": "Created from the ai-native-qa-lab project.",
        "userId": 1,
    }

    response = http_client.post("/posts", json=create_post_request)

    assert response.status_code == 201
    post = response.json()

    assert isinstance(post["id"], int)
    assert post["id"] > 0
    assert post["title"] == create_post_request["title"]
    assert post["body"] == create_post_request["body"]
    assert post["userId"] == create_post_request["userId"]
